"""More for the Age of Saints person pages, second group (3-minute pages, Ifan, 17 November 2026). Loaded by src/person_long.py."""
from person_long_common import wp, src

CITES = {}
ADD = {}


def cyw(title, note_en, note_cy):
    """A chip for a Welsh Wikipedia article."""
    return src("Wicipedia", "Wicipedia", title, "Welsh Wikipedia", "Wicipedia Cymraeg", note_en, note_cy,
               url="https://cy.wikipedia.org/wiki/" + title.replace(" ", "_"), lang="cy")


# ---------------------------------------------------------------- Deiniol
CITES["pxs-dei-lib"] = wp("Gladstone’s Library", "Gladstone%27s_Library",
    "Known as St Deiniol’s Library until 2010, when it became Gladstone’s Library; at the age of 85 Gladstone gave £40,000 and much of his own book collection, and with the help of his daughter and his valet moved a selection of his books about three-quarters of a mile from Hawarden Castle to the library, where he unpacked and shelved them himself; the building, designed by John Douglas, was opened on 14 October 1902; a residential library with 26 bedrooms; Britain’s only Prime Ministerial Library; Grade I listed.",
    "Llyfrgell Sant Deiniol oedd ei henw hyd 2010, pan ddaeth yn Llyfrgell Gladstone; yn 85 oed rhoddodd Gladstone £40,000 a llawer o’i gasgliad llyfrau ei hun, a chyda chymorth ei ferch a’i was symudodd ddetholiad o’i lyfrau tua thri chwarter milltir o Gastell Penarlâg i’r llyfrgell, lle y’u dadbaciodd a’u gosod ar y silffoedd ei hun; agorwyd yr adeilad, a gynlluniwyd gan John Douglas, ar 14 Hydref 1902; llyfrgell breswyl â 26 ystafell wely; unig Lyfrgell Prif Weinidog Prydain; rhestredig Gradd I.")
ADD["deiniol"] = dict(en=[
    "## The library that bore his name",
    "At Hawarden, Gladstone’s gift was known for more than a century as St Deiniol’s Library. At eighty-five the old prime minister gave £40,000 and much of his own collection, and with the help of his daughter and his valet he moved his books three-quarters of a mile from Hawarden Castle and shelved them himself. The building, by John Douglas, opened in 1902. Since 2010 it has been called Gladstone’s Library; it is listed at Grade I and has twenty-six bedrooms for readers who come to stay.[[cite:pxs-dei-lib]]",
], cy=[
    "## Y llyfrgell a ddygai ei enw",
    "Ym Mhenarlâg, Llyfrgell Sant Deiniol oedd enw rhodd Gladstone am dros ganrif. Yn bedwar ugain a phump rhoddodd yr hen brif weinidog £40,000 a llawer o’i gasgliad ei hun, a chyda chymorth ei ferch a’i was symudodd ei lyfrau dri chwarter milltir o Gastell Penarlâg a’u gosod ar y silffoedd ei hun. Agorodd yr adeilad, gan John Douglas, yn 1902. Er 2010 fe’i gelwir yn Llyfrgell Gladstone; mae’n rhestredig Gradd I ac mae ganddi chwech ar hugain o ystafelloedd gwely i ddarllenwyr sy’n dod i aros.[[cite:pxs-dei-lib]]",
])

# ---------------------------------------------------------------- Beuno
CITES["pxs-beu-ch"] = wp("St Beuno’s Church, Clynnog Fawr", "St_Beuno%27s_Church,_Clynnog_Fawr",
    "Grade I listed, ‘Church of St Beuno with attached chapel’; the Royal Commission called it ‘one of the most notable [churches] in North Wales’; the chancel and transepts were built about 1480 and finished by 1486, the date on stained glass formerly in the east window; the nave was added about 1500; the vestry, west tower and St Beuno’s Chapel were probably built in the early 16th century, the tower and chapel sharing a style and window tracery with the tower of Bangor Cathedral, completed in 1532; the passage between tower and chapel was probably built in the early 17th century; Beuno’s Well, about 322 metres from the church, is a rectangular pool enclosed by a stone wall.",
    "Rhestredig Gradd I, ‘Eglwys Sant Beuno gyda’r capel ynghlwm’; galwodd y Comisiwn Brenhinol hi yn ‘un o’r [eglwysi] mwyaf nodedig yng Ngogledd Cymru’; codwyd y gangell a’r transeptau tua 1480 a’u gorffen erbyn 1486, y dyddiad ar wydr lliw a fu gynt yn y ffenestr ddwyreiniol; ychwanegwyd corff yr eglwys tua 1500; mae’n debyg i’r festri, y tŵr gorllewinol a Chapel Beuno gael eu codi’n gynnar yn yr 16eg ganrif, gyda’r tŵr a’r capel yn rhannu arddull ac addurn ffenestri â thŵr Cadeirlan Bangor, a orffennwyd yn 1532; mae’n debyg i’r rhodfa rhwng y tŵr a’r capel gael ei chodi’n gynnar yn yr 17eg ganrif; mae Ffynnon Beuno, tua 322 metr o’r eglwys, yn bwll petryal wedi’i amgáu gan wal gerrig.")
ADD["beuno"] = dict(en=[
    "## The great church of Clynnog",
    "The church that stands at Clynnog today was raised in the last years of the Middle Ages. Its chancel and transepts were built about 1480 and finished by 1486, the date once set in the glass of the east window, and the nave was added about 1500. Early in the sixteenth century came the west tower and St Beuno’s Chapel, with windows like those of the tower of Bangor Cathedral, finished in 1532, and later a passage was built to join the chapel to the tower. The Royal Commission called it one of the most notable churches in North Wales, and it is listed at Grade I.[[cite:pxs-beu-ch]]",
    "## Ffynnon Beuno",
    "Some three hundred metres from the church, Beuno’s Well is still there, a rectangular pool enclosed by a wall of stone.[[cite:pxs-beu-ch]]",
], cy=[
    "## Eglwys fawr Clynnog",
    "Codwyd yr eglwys sy’n sefyll yng Nghlynnog heddiw ym mlynyddoedd olaf yr Oesoedd Canol. Codwyd ei changell a’i thranseptau tua 1480 a’u gorffen erbyn 1486, y dyddiad a osodwyd gynt yng ngwydr y ffenestr ddwyreiniol, ac ychwanegwyd corff yr eglwys tua 1500. Yn gynnar yn yr unfed ganrif ar bymtheg daeth y tŵr gorllewinol a Chapel Beuno, â ffenestri tebyg i rai tŵr Cadeirlan Bangor, a orffennwyd yn 1532, ac yn ddiweddarach codwyd rhodfa i uno’r capel â’r tŵr. Galwodd y Comisiwn Brenhinol hi yn un o eglwysi mwyaf nodedig Gogledd Cymru, ac mae’n rhestredig Gradd I.[[cite:pxs-beu-ch]]",
    "## Ffynnon Beuno",
    "Tua thri chan metr o’r eglwys, mae Ffynnon Beuno yno o hyd, pwll petryal wedi’i amgáu gan wal o gerrig.[[cite:pxs-beu-ch]]",
])

# ---------------------------------------------------------------- Melangell
CITES["pxs-mel"] = wp("Saint Melangell", "Saint_Melangell",
    "Her Life, the Historia Divae Monacellae, written in the 15th century, survives in three complete and two incomplete manuscripts, the earliest from the late 16th century, along with one printed copy of a 17th-century manuscript; Melangell and Winefride are the only two Welsh women saints to have Latin Lives.",
    "Mae ei Buchedd, yr Historia Divae Monacellae, a ysgrifennwyd yn y 15fed ganrif, wedi goroesi mewn tair llawysgrif gyflawn a dwy anghyflawn, y gynharaf o ddiwedd yr 16eg ganrif, ynghyd ag un copi printiedig o lawysgrif o’r 17eg ganrif; Melangell a Gwenfrewi yw’r unig ddwy santes Gymreig sydd â Bucheddau Lladin.")
ADD["melangell"] = dict(en=[
    "## A Life in Latin",
    "Melangell and Gwenfrewi are the only two women saints of Wales to have Lives written in Latin. Hers, the Historia Divae Monacellae, survives in three complete copies and two incomplete ones, the earliest from the late sixteenth century.[[cite:pxs-mel]]",
], cy=[
    "## Buchedd mewn Lladin",
    "Melangell a Gwenfrewi yw’r unig ddwy o santesau Cymru y mae Bucheddau wedi’u hysgrifennu iddynt mewn Lladin. Mae ei Buchedd hi, yr Historia Divae Monacellae, wedi goroesi mewn tri chopi cyflawn a dau anghyflawn, y cynharaf o ddiwedd yr unfed ganrif ar bymtheg.[[cite:pxs-mel]]",
])

# ---------------------------------------------------------------- Euddogwy
CITES["pxs-eud-lld"] = wp("Llandogo", "Llandogo",
    "The village takes its name from St Euddogwy (Oudoceus), the third Bishop of Llandaff; the historic form Llaneuddogwy is still occasionally used; the present church of St Oudoceus stands on the site of a 7th- or 8th-century foundation and was wholly rebuilt in 1859–1861 by John Pollard Seddon, one of his ‘most high-spirited small churches’, with mauve and ochre stone and ‘an extraordinarily elaborate belfry’; the bell of The William and Sarah, one of the last Chepstow barges to trade on the river, hangs in the bell tower; Llandogo was renowned for building trows, flat-bottomed river boats used for trade on the Wye until the 19th century; the Llandoger Trow pub in Bristol is named after the boat.",
    "Mae’r pentref yn cymryd ei enw oddi wrth Sant Euddogwy (Oudoceus), trydydd esgob Llandaf; defnyddir yr hen ffurf Llaneuddogwy o bryd i’w gilydd; saif eglwys bresennol Sant Euddogwy ar safle sefydliad o’r 7fed neu’r 8fed ganrif ac fe’i hailgodwyd yn llwyr yn 1859–1861 gan John Pollard Seddon, un o’i ‘eglwysi bychain mwyaf hwyliog’, o garreg borffor ac ocr gyda ‘chlochdy hynod gywrain’; mae cloch y William and Sarah, un o’r cychod olaf o Gas-gwent i fasnachu ar yr afon, yn hongian yn y clochdy; roedd Llandogo yn enwog am adeiladu trows, cychod afon gwaelod gwastad a ddefnyddid i fasnachu ar afon Gwy hyd y 19eg ganrif; enwyd tafarn y Llandoger Trow ym Mryste ar ôl y cwch.")
CITES["pxs-eud-cath"] = wp("Llandaff Cathedral", "Llandaff_Cathedral",
    "The cathedral is dedicated to Saints Peter and Paul, and to Dubricius (Dyfrig), Teilo and Oudoceus (Euddogwy in Welsh); Urban became the first Norman bishop in 1107 and began building in 1120; the 12th-century Book of Llandaff describes the pre-Norman church as no more than 28 feet long, 15 feet wide and 20 feet high.",
    "Mae’r gadeirlan wedi’i chysegru i’r Saint Pedr a Paul, ac i Ddyfrig, Teilo ac Euddogwy; daeth Urban yn esgob Normanaidd cyntaf yn 1107 a dechreuodd adeiladu yn 1120; mae Llyfr Llandaf o’r 12fed ganrif yn disgrifio’r eglwys cyn y Normaniaid fel un heb fod yn fwy na 28 troedfedd o hyd, 15 troedfedd o led ac 20 troedfedd o uchder.")
ADD["euddogwy"] = dict(en=[
    "## St Oudoceus, Llandogo",
    "Llandogo, Llaneuddogwy, the third bishop of Llandaf’s own village, has a church that stands on the site of a foundation of the seventh or eighth century. It was rebuilt in 1859–61 by John Pollard Seddon, in mauve and ochre stone with an extraordinarily elaborate belfry, one of his most high-spirited small churches. In its tower hangs the bell of the William and Sarah, one of the last Chepstow barges to trade on the river, for Llandogo was famous for building trows, the flat-bottomed boats of the Wye trade, and the Llandoger Trow inn in Bristol is named after them.[[cite:pxs-eud-lld]]",
    "## The church of three saints",
    "Llandaf Cathedral is dedicated to Saints Peter and Paul and to Dyfrig, Teilo and Euddogwy. The Book of Llandaf describes the church before the Normans as a small one, no more than twenty-eight feet long, fifteen wide and twenty high. Urban, the first Norman bishop, began the great new cathedral in 1120.[[cite:pxs-eud-cath]]",
], cy=[
    "## Eglwys Euddogwy, Llandogo",
    "Mae gan Landogo, Llaneuddogwy, pentref trydydd esgob Llandaf ei hun, eglwys sy’n sefyll ar safle sefydliad o’r seithfed neu’r wythfed ganrif. Fe’i hailgodwyd yn 1859–61 gan John Pollard Seddon, o garreg borffor ac ocr gyda chlochdy hynod gywrain, un o’i eglwysi bychain mwyaf hwyliog. Yn ei thŵr hongia cloch y William and Sarah, un o’r cychod olaf o Gas-gwent i fasnachu ar yr afon, oherwydd roedd Llandogo yn enwog am adeiladu trows, cychod gwaelod gwastad masnach afon Gwy, ac enwyd tafarn y Llandoger Trow ym Mryste ar eu hôl.[[cite:pxs-eud-lld]]",
    "## Eglwys y tri sant",
    "Mae Cadeirlan Llandaf wedi’i chysegru i’r Saint Pedr a Paul ac i Ddyfrig, Teilo ac Euddogwy. Mae Llyfr Llandaf yn disgrifio’r eglwys cyn y Normaniaid fel un fechan, heb fod yn fwy nag wyth troedfedd ar hugain o hyd, pymtheg o led ac ugain o uchder. Dechreuodd Urban, yr esgob Normanaidd cyntaf, y gadeirlan fawr newydd yn 1120.[[cite:pxs-eud-cath]]",
])

# ---------------------------------------------------------------- Gwladys
CITES["pxs-gwl"] = wp("Gwladys", "Gwladys",
    "Saint Gwladys or St Gladys (Latin: Gladusa); the Lady’s Well at Tredegar may also have been dedicated to her, and so, it has been suggested, once was St Basil’s, Bassaleg; there are also sites at the abandoned settlement of Pencarn itself and the nearby area of Coedkernew that could be significant.",
    "Santes Gwladys neu St Gladys (Lladin: Gladusa); efallai fod Ffynnon yr Arglwyddes yn Nhredegar wedi’i chysegru iddi hefyd, ac awgrymwyd mai felly yr oedd eglwys Sant Basil, Basaleg, ar un adeg; mae safleoedd hefyd yn anheddiad gwag Pencarn ei hun ac yn ardal Coedcernyw gerllaw a allai fod yn arwyddocaol.")
CITES["pxs-gwl-cy"] = cyw("Santes Gwladys",
    "Capel Gwladys stands about 3 miles along the Roman road, a mile from Bargoed; the foundations are medieval and a modern wall has been laid to show their outline.",
    "Saif Capel Gwladys oddeutu 3 milltir ar hyd y ffordd Rufeinig, filltir o Fargod; i’r Oesoedd Canol y mae’r seiliau’n perthyn a gosodwyd wal fodern i ddangos eu hamlinell.")
ADD["gwladys"] = dict(en=[
    "## Gladys of Gwent",
    "In English she is often called St Gladys, and in Latin Gladusa. Around Newport her name may lie behind more places than one. The Lady’s Well at Tredegar may once have been hers, and it has been suggested that St Basil’s at Bassaleg was first dedicated to her too; the deserted settlement of Pencarn and the nearby fields of Coedkernew may also keep her memory.[[cite:pxs-gwl]]",
    "## On the Roman road",
    "Capel Gwladys stands about three miles along the old Roman road, a mile from Bargoed. Its foundations belong to the Middle Ages, and a modern wall now shows their outline.[[cite:pxs-gwl-cy]]",
], cy=[
    "## Gladys Gwent",
    "Yn Saesneg fe’i gelwir yn aml yn St Gladys, ac yn Lladin Gladusa. O gwmpas Casnewydd efallai fod ei henw y tu ôl i fwy nag un lle. Efallai fod Ffynnon yr Arglwyddes yn Nhredegar yn eiddo iddi gynt, ac awgrymwyd mai iddi hi y cysegrwyd eglwys Sant Basil ym Masaleg yn gyntaf hefyd; efallai fod anheddiad gwag Pencarn a chaeau Coedcernyw gerllaw yn cadw’r cof amdani hefyd.[[cite:pxs-gwl]]",
    "## Ar y ffordd Rufeinig",
    "Saif Capel Gwladys tua thair milltir ar hyd yr hen ffordd Rufeinig, filltir o Fargod. I’r Oesoedd Canol y perthyn ei seiliau, ac mae wal fodern bellach yn dangos eu hamlinell.[[cite:pxs-gwl-cy]]",
])

# ---------------------------------------------------------------- Cyndeyrn
CITES["pxs-cyn"] = wp("Saint Mungo", "Saint_Mungo",
    "The Tron Steeple in Glasgow has a statue of St Mungo which emerges every hour, and depicts the saint with representations of his four miracles; Glasgow Fire Brigade named their fireboat St. Mungo, which served around the Clyde from 1959 to 1975; the steam locomotive 60145 was named Saint Mungo, entering service with British Railways in 1949.",
    "Ar Dŵr y Tron yn Glasgow mae cerflun o Sant Mungo sy’n dod i’r golwg bob awr, ac yn dangos y sant gyda lluniau o’i bedair gwyrth; enwodd Brigâd Dân Glasgow eu cwch tân yn St. Mungo, a fu’n gwasanaethu ar afon Clud o 1959 hyd 1975; enwyd yr injan stêm 60145 yn Saint Mungo, a ddechreuodd wasanaethu ar British Railways yn 1949.")
ADD["cyndeyrn"] = dict(en=[
    "## Still in the city",
    "Glasgow keeps him close. On the Tron Steeple a figure of St Mungo comes out every hour, with the signs of his four miracles. The city’s fireboat on the Clyde from 1959 to 1975 was the St Mungo, and so was a steam locomotive, number 60145, which went into service in 1949.[[cite:pxs-cyn]]",
], cy=[
    "## Yn y ddinas o hyd",
    "Mae Glasgow yn ei gadw’n agos. Ar Dŵr y Tron daw delw o Sant Mungo allan bob awr, gydag arwyddion ei bedair gwyrth. St Mungo oedd enw cwch tân y ddinas ar afon Clud o 1959 hyd 1975, ac felly hefyd injan stêm, rhif 60145, a ddechreuodd ar ei gwaith yn 1949.[[cite:pxs-cyn]]",
])

# ---------------------------------------------------------------- Asa
CITES["pxs-asa"] = wp("Asaph (saint)", "Asaph_(saint)",
    "In the 2004 Roman Martyrology he is listed under 1 May as ‘bishop and abbot of Elvae (Elwy) in Wales, after whom the see is named’; there are streets named in his honour in Brockley, South East London; Christchurch, New Zealand; Bala Cynwyd, Pennsylvania; Alexandria, Virginia; and Leominster, Massachusetts; the hymn tune St Asaph was first published in 1825 in a collection by the Edinburgh musician Robert Archibald Smith.",
    "Yn y Martyroleg Rufeinig, argraffiad 2004, fe’i rhestrir dan 1 Mai fel ‘esgob ac abad Elvae (Elwy) yng Nghymru, a enwir yr esgobaeth ar ei ôl’; mae strydoedd wedi’u henwi er anrhydedd iddo yn Brockley, de-ddwyrain Llundain; Christchurch, Seland Newydd; Bala Cynwyd, Pennsylvania; Alexandria, Virginia; a Leominster, Massachusetts; cyhoeddwyd yr emyn-dôn St Asaph gyntaf yn 1825 mewn casgliad gan y cerddor o Gaeredin Robert Archibald Smith.")
CITES["pxs-asa-cath"] = wp("St Asaph Cathedral", "St_Asaph_Cathedral",
    "Officially the Cathedral Church of Saints Asaph and Cyndeyrn, Eglwys Gadeiriol Llanelwy; the building was completed in the mid-13th century; the present building was largely built in the reign of Henry Tudor and greatly restored in the 19th century; William Morgan, Bishop of St Asaph and of Llandaff, was the first to translate the whole Bible into Welsh from Greek and Hebrew, and his Bible is on public display in the cathedral; A. G. Edwards, appointed Bishop of St Asaph in 1889, became the first Archbishop of Wales.",
    "Yn swyddogol Eglwys Gadeiriol y Saint Asaph a Chyndeyrn, Eglwys Gadeiriol Llanelwy; cwblhawyd yr adeilad yng nghanol y 13eg ganrif; codwyd yr adeilad presennol yn bennaf yn nheyrnasiad Harri Tudur a’i adfer yn helaeth yn y 19eg ganrif; William Morgan, esgob Llanelwy a Llandaf, oedd y cyntaf i gyfieithu’r Beibl cyfan i’r Gymraeg o’r Roeg a’r Hebraeg, ac mae ei Feibl i’w weld yn gyhoeddus yn y gadeirlan; daeth A. G. Edwards, a benodwyd yn esgob Llanelwy yn 1889, yn Archesgob cyntaf Cymru.")
ADD["asa"] = dict(en=[
    "## The cathedral of Asa and Cyndeyrn",
    "The cathedral at Llanelwy is properly the Cathedral Church of Saints Asaph and Cyndeyrn, master and pupil side by side. The building was first completed in the middle of the thirteenth century, largely raised again in the reign of Harri Tudur, and greatly restored in the nineteenth century. Its treasures include the Bible of William Morgan, bishop of St Asaph, the first to put the whole Bible into Welsh from the Greek and Hebrew, which is on show for all to see. Another of Asa’s successors, A. G. Edwards, made bishop in 1889, became the first Archbishop of Wales.[[cite:pxs-asa-cath]]",
    "## His name around the world",
    "The Roman Martyrology names him as bishop and abbot of the Elwy in Wales, after whom the see is named. Streets bear his name in Brockley in London, in Christchurch in New Zealand, and in Pennsylvania, Virginia and Massachusetts, and the hymn tune St Asaph was first published in Edinburgh in 1825.[[cite:pxs-asa]]",
], cy=[
    "## Cadeirlan Asa a Chyndeyrn",
    "Enw cywir y gadeirlan yn Llanelwy yw Eglwys Gadeiriol y Saint Asaph a Chyndeyrn, yr athro a’r disgybl ochr yn ochr. Cwblhawyd yr adeilad gyntaf yng nghanol y drydedd ganrif ar ddeg, fe’i codwyd eto i raddau helaeth yn nheyrnasiad Harri Tudur, a’i adfer yn helaeth yn y bedwaredd ganrif ar bymtheg. Ymhlith ei thrysorau mae Beibl William Morgan, esgob Llanelwy, y cyntaf i drosi’r Beibl cyfan i’r Gymraeg o’r Roeg a’r Hebraeg, sydd i’w weld gan bawb. Daeth un arall o olynwyr Asa, A. G. Edwards, a wnaed yn esgob yn 1889, yn Archesgob cyntaf Cymru.[[cite:pxs-asa-cath]]",
    "## Ei enw ledled y byd",
    "Mae’r Martyroleg Rufeinig yn ei enwi fel esgob ac abad yr Elwy yng Nghymru, a enwir yr esgobaeth ar ei ôl. Mae strydoedd yn dwyn ei enw yn Brockley yn Llundain, yn Christchurch yn Seland Newydd, ac yn Pennsylvania, Virginia a Massachusetts, a chyhoeddwyd yr emyn-dôn St Asaph gyntaf yng Nghaeredin yn 1825.[[cite:pxs-asa]]",
])

# ---------------------------------------------------------------- Tudno
CITES["pxs-tud-orme"] = wp("Great Orme", "Great_Orme",
    "Large-scale copper mining began about 4,000 years ago, in the Bronze Age; up to 1,760 tonnes of copper were mined in that period; the mine was most productive between 1700 BC and 1400 BC; over five miles (eight kilometres) of prehistoric tunnels have been found since excavation began in 1987; the 3,500-year-old Great Cavern can be visited; the headland is home to about 200 Kashmir goats, roaming the Orme since the mid-19th century, descended from a pair given by the Shah of Persia to Queen Victoria; open-air services are held at St Tudno’s every Sunday morning in summer; the Great Orme Tramway was built in 1902; parts of the Orme are a nature reserve and Country Park.",
    "Dechreuodd cloddio copr ar raddfa fawr tua 4,000 o flynyddoedd yn ôl, yn Oes yr Efydd; cloddiwyd hyd at 1,760 tunnell o gopr yn y cyfnod hwnnw; roedd y gwaith ar ei anterth rhwng 1700 CC a 1400 CC; cafwyd dros bum milltir (wyth cilometr) o dwneli cynhanesyddol er pan ddechreuwyd cloddio yn 1987; gellir ymweld â’r Ogof Fawr, sy’n 3,500 o flynyddoedd oed; mae tua 200 o eifr Kashmir yn byw ar y pentir, wedi crwydro’r Gogarth ers canol y 19eg ganrif, yn disgyn o bâr a roddwyd gan Shah Persia i’r Frenhines Victoria; cynhelir gwasanaethau awyr agored yn eglwys Tudno bob bore Sul yn yr haf; adeiladwyd Tramffordd y Gogarth yn 1902; mae rhannau o’r Gogarth yn warchodfa natur ac yn Barc Gwledig.")
CITES["pxs-tud-cy"] = cyw("Tudno",
    "Two ships were named after the saint, the USS Tudno and the St Tudno.",
    "Enwyd dwy long ar ôl y sant, sef yr USS Tudno a’r St Tudno.")
ADD["tudno"] = dict(en=[
    "## Sunday mornings on the Orme",
    "St Tudno’s is still a living church. On every Sunday morning in summer, services are held in the open air beside it, high on the headland, and the Great Orme Tramway, built in 1902, still climbs the Orme.[[cite:pxs-tud-orme]]",
    "## The copper mines",
    "Tudno’s headland was already famous long before him. About four thousand years ago, in the Bronze Age, people began to mine copper on the Orme on a great scale, and between 1700 and 1400 BC it was at its busiest; up to 1,760 tonnes of copper came out of it. Since digging began in 1987 more than five miles of prehistoric tunnels have been found, and visitors can walk into the Great Cavern, cut out three and a half thousand years ago.[[cite:pxs-tud-orme]]",
    "## The goats of the Gogarth",
    "Today the Orme is a Country Park and a nature reserve, and about two hundred Kashmir goats roam its slopes. They have lived there since the middle of the nineteenth century, descended from a pair given by the Shah of Persia to Queen Victoria.[[cite:pxs-tud-orme]]",
    "## Ships named for him",
    "Two ships have carried his name, the USS Tudno and the St Tudno.[[cite:pxs-tud-cy]]",
], cy=[
    "## Boreau Sul ar y Gogarth",
    "Mae eglwys Tudno yn eglwys fyw o hyd. Bob bore Sul yn yr haf cynhelir gwasanaethau yn yr awyr agored wrth ei hymyl, yn uchel ar y pentir, ac mae Tramffordd y Gogarth, a adeiladwyd yn 1902, yn dal i ddringo’r Gogarth.[[cite:pxs-tud-orme]]",
    "## Y mwyngloddiau copr",
    "Roedd pentir Tudno yn enwog ymhell cyn ei amser ef. Tua phedair mil o flynyddoedd yn ôl, yn Oes yr Efydd, dechreuodd pobl gloddio copr ar y Gogarth ar raddfa fawr, a rhwng 1700 a 1400 CC roedd ar ei brysuraf; daeth hyd at 1,760 tunnell o gopr ohono. Er pan ddechreuwyd cloddio yn 1987 cafwyd dros bum milltir o dwneli cynhanesyddol, a gall ymwelwyr gerdded i’r Ogof Fawr, a naddwyd dair mil a hanner o flynyddoedd yn ôl.[[cite:pxs-tud-orme]]",
    "## Geifr y Gogarth",
    "Heddiw mae’r Gogarth yn Barc Gwledig ac yn warchodfa natur, ac mae tua dau gant o eifr Kashmir yn crwydro’i lethrau. Maen nhw wedi byw yno ers canol y bedwaredd ganrif ar bymtheg, yn disgyn o bâr a roddwyd gan Shah Persia i’r Frenhines Victoria.[[cite:pxs-tud-orme]]",
    "## Llongau a enwyd ar ei ôl",
    "Mae dwy long wedi dwyn ei enw, yr USS Tudno a’r St Tudno.[[cite:pxs-tud-cy]]",
])

# ---------------------------------------------------------------- Tudwal
CITES["pxs-tdw-isl"] = wp("St Tudwal’s Islands", "St_Tudwal%27s_Islands",
    "South of Abersoch at the western end of Tremadog Bay; in the early 19th century they were called the ‘Studwells’; St Tudwal’s Island West (Ynys Tudwal Fawr) is 650 m long and 167 m wide at its widest, reaching 44 m, and has St Tudwal’s Lighthouse; St Tudwal’s Island East (Ynys Tudwal Fach) is grass-covered and kidney-shaped, about 500 m long and 200 m wide, with its highest point 38 m above sea level, and on its eastern side the remains of a priory referred to in the 1291 tax rolls; part of the Llŷn Area of Outstanding Natural Beauty; wildlife includes razorbills, guillemots and choughs, and the islands are a breeding site for grey seals; small ships from Abersoch carry passengers to view the wildlife.",
    "I’r de o Abersoch ym mhen gorllewinol Bae Tremadog; ar ddechrau’r 19eg ganrif fe’u gelwid yn ‘Studwells’; mae Ynys Tudwal Fawr yn 650 m o hyd a 167 m o led ar ei lletaf, yn codi i 44 m, ac arni mae Goleudy Ynys Tudwal; mae Ynys Tudwal Fach yn laswelltog ac ar ffurf aren, tua 500 m o hyd a 200 m o led, a’i man uchaf 38 m uwchlaw’r môr, ac ar ei hochr ddwyreiniol olion priordy a enwir yn rholiau trethi 1291; rhan o Ardal o Harddwch Naturiol Eithriadol Llŷn; ymhlith yr adar mae llurs, gwylogod a brain coesgoch, ac mae’r ynysoedd yn fan magu i forloi llwyd; mae cychod bach o Abersoch yn cludo teithwyr i weld y bywyd gwyllt.")
CITES["pxs-tdw-cath"] = wp("Tréguier Cathedral", "Tr%C3%A9guier_Cathedral",
    "Dedicated to Saint Tugdual (Tudwal), a Welshman, who about 532 founded a monastery called Landreguer; Gothic; in the 9th century Bishop Gorennan fled with Tugdual’s body, which was moved to Chartres; the Gothic cathedral was begun in 1339 under Bishop Richard de Poirier; the Tour Hastings, a three-storey Romanesque tower of the 12th century, is the only surviving part of the Romanesque cathedral; the spire on the Tour Neuve was erected in 1787; the cloister has 46 bays; 46 carved stalls of about 1508; 75 m long; made a minor basilica in 1946; it holds the tomb of Saint Yves, whose Pardon is held each year on 19 May.",
    "Wedi’i chysegru i Sant Tugdual (Tudwal), Cymro, a sefydlodd tua 532 fynachlog o’r enw Landreguer; Gothig; yn y 9fed ganrif ffodd yr Esgob Gorennan â chorff Tugdual, a symudwyd i Chartres; dechreuwyd y gadeirlan Gothig yn 1339 dan yr Esgob Richard de Poirier; y Tour Hastings, tŵr Romanésg tri llawr o’r 12fed ganrif, yw’r unig ran o’r gadeirlan Romanésg sydd wedi goroesi; codwyd y meindwr ar y Tour Neuve yn 1787; mae gan y clwystr 46 bae; 46 o seddau cerfiedig o tua 1508; 75 m o hyd; fe’i gwnaed yn fasilica yn 1946; ynddi mae bedd Sant Erwan (Yves), y cynhelir ei Bardwn bob blwyddyn ar 19 Mai.")
ADD["tudwal"] = dict(en=[
    "## Ynys Tudwal Fach and Ynys Tudwal Fawr",
    "His islands lie south of Abersoch at the western end of Tremadog Bay. The eastern island, Ynys Tudwal Fach, is grassy and shaped like a kidney, about five hundred metres long, and on its eastern side stand the remains of the priory named in the tax rolls of 1291. The western island, Ynys Tudwal Fawr, is the higher of the two and carries St Tudwal’s Lighthouse. Both are part of the Llŷn Area of Outstanding Natural Beauty: razorbills, guillemots and choughs live there, grey seals breed on their shores, and boats from Abersoch carry visitors out to see them.[[cite:pxs-tdw-isl]]",
    "## The cathedral of Tréguier",
    "The cathedral of Tréguier is dedicated to Saint Tugdual, the Welshman, as the Bretons call him. The Gothic church was begun in 1339, but its Tour Hastings, a Romanesque tower of the twelfth century, survives from the church before it. It is seventy-five metres long, with a cloister of forty-six bays and forty-six carved stalls of about 1508, and in 1946 it was made a basilica. Here too lies Saint Yves, whose Pardon is held every year on 19 May.[[cite:pxs-tdw-cath]]",
], cy=[
    "## Ynys Tudwal Fach ac Ynys Tudwal Fawr",
    "Mae ei ynysoedd i’r de o Abersoch ym mhen gorllewinol Bae Tremadog. Mae’r ynys ddwyreiniol, Ynys Tudwal Fach, yn laswelltog ac ar ffurf aren, tua phum can metr o hyd, ac ar ei hochr ddwyreiniol saif olion y priordy a enwir yn rholiau trethi 1291. Yr ynys orllewinol, Ynys Tudwal Fawr, yw’r uchaf o’r ddwy ac arni mae Goleudy Ynys Tudwal. Mae’r ddwy yn rhan o Ardal o Harddwch Naturiol Eithriadol Llŷn: mae llurs, gwylogod a brain coesgoch yn byw yno, mae morloi llwyd yn magu ar eu glannau, ac mae cychod o Abersoch yn cludo ymwelwyr allan i’w gweld.[[cite:pxs-tdw-isl]]",
    "## Cadeirlan Tréguier",
    "Mae cadeirlan Tréguier wedi’i chysegru i Sant Tugdual, y Cymro, fel y geilw’r Llydawyr ef. Dechreuwyd yr eglwys Gothig yn 1339, ond mae ei Tour Hastings, tŵr Romanésg o’r ddeuddegfed ganrif, wedi goroesi o’r eglwys o’i blaen. Mae’n saith deg pump metr o hyd, gyda chlwystr o chwe bae a deugain a chwe sedd gerfiedig a deugain o tua 1508, ac yn 1946 fe’i gwnaed yn fasilica. Yma hefyd y gorwedd Sant Erwan, y cynhelir ei Bardwn bob blwyddyn ar 19 Mai.[[cite:pxs-tdw-cath]]",
])

# ---------------------------------------------------------------- Gwenole
CITES["pxs-gwe-ab"] = wp("Landévennec Abbey", "Land%C3%A9vennec_Abbey",
    "A Benedictine monastery in Finistère; the present monastery is a modern foundation on the site of an early medieval monastery, of which only ruins survive; traditionally founded by Saint Winwaloe (Guénolé); it became a Benedictine house in the eighth century; it was suppressed in 1793 during the French Revolution; in 1950 the site was bought by the Benedictine community of Kerbénéat, which built new premises.",
    "Mynachlog Fenedictaidd yn Finistère; sefydliad modern yw’r fynachlog bresennol ar safle mynachlog o’r Oesoedd Canol cynnar, nad oes ond adfeilion ohoni ar ôl; yn ôl traddodiad fe’i sefydlwyd gan Sant Gwenole (Guénolé); daeth yn dŷ Benedictaidd yn yr wythfed ganrif; fe’i diddymwyd yn 1793 yn ystod y Chwyldro Ffrengig; yn 1950 prynwyd y safle gan gymuned Fenedictaidd Kerbénéat, a gododd adeiladau newydd.")
CITES["pxs-gwe-gun"] = wp("Gunwalloe", "Gunwalloe",
    "The Church of Saint Winwaloe; the parish’s Cornish name is Pluw Wynnwalow; the parish is considered the first Cornish entry in the Domesday Book, through the King’s manor of Winnianton, and the church was originally the manorial church of that manor; it was rebuilt in the 14th to 15th century; the tower was a separate, older building belonging to the earlier church, perhaps 13th century.",
    "Eglwys Sant Gwenole; enw Cernyweg y plwyf yw Pluw Wynnwalow; ystyrir y plwyf yn gofnod Cernywaidd cyntaf Llyfr Domesday, drwy faenor y Brenin yn Winnianton, ac eglwys y faenor honno oedd yr eglwys yn wreiddiol; fe’i hailgodwyd yn y 14eg a’r 15fed ganrif; adeilad ar wahân, hŷn, yn perthyn i’r eglwys gynharach oedd y tŵr, o’r 13eg ganrif efallai.")
ADD["gwenole"] = dict(en=[
    "## Landévennec today",
    "Landévennec became a Benedictine house in the eighth century and kept its monks until 1793, when the Revolution closed it. Only ruins of the early abbey remain, but in 1950 the Benedictine community of Kerbénéat bought the site and built a new monastery beside them, so that monks pray again where Gwenole prayed.[[cite:pxs-gwe-ab]]",
    "## Gunwalloe",
    "In Cornwall his church at Gunwalloe, Pluw Wynnwalow in Cornish, began as the church of the king’s manor of Winnianton, the first Cornish place named in the Domesday Book. It was rebuilt in the fourteenth and fifteenth centuries, but its tower stands apart from it, an older building of perhaps the thirteenth century that belonged to the church before.[[cite:pxs-gwe-gun]]",
], cy=[
    "## Landévennec heddiw",
    "Daeth Landévennec yn dŷ Benedictaidd yn yr wythfed ganrif a chadwodd ei mynachod hyd 1793, pan gaewyd hi gan y Chwyldro. Dim ond adfeilion o’r abaty cynnar sydd ar ôl, ond yn 1950 prynodd cymuned Fenedictaidd Kerbénéat y safle a chodi mynachlog newydd wrth eu hymyl, fel bod mynachod yn gweddïo eto lle gweddïodd Gwenole.[[cite:pxs-gwe-ab]]",
    "## Gunwalloe",
    "Yng Nghernyw, dechreuodd ei eglwys yn Gunwalloe, Pluw Wynnwalow yn Gernyweg, fel eglwys maenor y brenin yn Winnianton, y lle Cernywaidd cyntaf a enwir yn Llyfr Domesday. Fe’i hailgodwyd yn y bedwaredd a’r bymthegfed ganrif, ond saif ei thŵr ar wahân iddi, adeilad hŷn o’r drydedd ganrif ar ddeg efallai a berthynai i’r eglwys o’i blaen.[[cite:pxs-gwe-gun]]",
])

# ---------------------------------------------------------------- Meurig ap Tewdrig
CITES["pxs-meu"] = wp("Mathern", "Mathern",
    "St Tewdric’s Church is the supposed resting place of St Tewdric; a tablet on the north wall of the chancel was installed in the 17th century by Francis Godwin, Bishop of Llandaff 1601–1617, who claimed to have found the saint’s stone coffin while repairing the church; St Tewdric’s Well, near the church, is mentioned by Nennius in the 8th or 9th century; the church has been Grade I listed since 1955; Mathern Palace was by 1333 one of three medieval Llandaff palaces; the Mathern estate was traditionally given to the bishops of Llandaff by King Meurig.",
    "Eglwys Sant Tewdrig yw man gorffwys tybiedig Sant Tewdrig; gosodwyd llechen ar fur gogleddol y gangell yn yr 17eg ganrif gan Francis Godwin, esgob Llandaf 1601–1617, a honnodd iddo ddod o hyd i arch garreg y sant wrth atgyweirio’r eglwys; crybwyllir Ffynnon Tewdrig, ger yr eglwys, gan Nennius yn yr 8fed neu’r 9fed ganrif; mae’r eglwys yn rhestredig Gradd I er 1955; erbyn 1333 roedd Plas Mathern yn un o dri phlas canoloesol esgobion Llandaf; yn ôl traddodiad rhoddwyd ystâd Mathern i esgobion Llandaf gan y Brenin Meurig.")
ADD["meurig-ap-tewdrig"] = dict(en=[
    "## Mathern today",
    "St Tewdric’s Church at Mathern, listed at Grade I, still keeps the memory of Meurig’s father. In the seventeenth century Francis Godwin, bishop of Llandaf, set up a tablet in the chancel recording that he had found the saint’s stone coffin while repairing the church, and St Tewdric’s Well nearby is named by Nennius in the eighth or ninth century. Meurig’s gift of the land made Mathern a home of the bishops of Llandaf, and by 1333 their palace there was one of three they held.[[cite:pxs-meu]]",
], cy=[
    "## Mathern heddiw",
    "Mae Eglwys Sant Tewdrig ym Mathern, sy’n rhestredig Gradd I, yn dal i gadw’r cof am dad Meurig. Yn yr ail ganrif ar bymtheg gosododd Francis Godwin, esgob Llandaf, lechen yn y gangell yn cofnodi iddo ddod o hyd i arch garreg y sant wrth atgyweirio’r eglwys, ac enwir Ffynnon Tewdrig gerllaw gan Nennius yn yr wythfed neu’r nawfed ganrif. Gwnaeth rhodd Meurig o’r tir Fathern yn gartref i esgobion Llandaf, ac erbyn 1333 roedd eu plas yno yn un o dri a feddent.[[cite:pxs-meu]]",
])

# ---------------------------------------------------------------- Morgan Mwynfawr
CITES["pxs-mor-tt"] = wp("Thirteen Treasures of the Island of Britain", "Thirteen_Treasures_of_the_Island_of_Britain",
    "The list includes the sword of Rhydderch Hael, the hamper of Gwyddno Garanhir, the chariot of Morgan Mwynfawr, the halter of Clydno Eiddyn, the chessboard of Gwenddoleu ap Ceidio and the mantle of Arthur in Cornwall; the oldest copy, Peniarth 51, of about 1460, is in the hand of Gwilym Tew; Myrddin gathered the treasures and took them to the Glass House, Tŷ Gwydr, where they would remain for ever; some manuscripts place the Glass House on Ynys Enlli; of the chariot: if a man went in it, ‘he might wish to be wherever he would, and he would be there quickly’.",
    "Mae’r rhestr yn cynnwys cleddyf Rhydderch Hael, mwys Gwyddno Garanhir, car Morgan Mwynfawr, cebystr Clydno Eiddyn, gwyddbwyll Gwenddolau ap Ceidio a llen Arthur yng Nghernyw; mae’r copi hynaf, Peniarth 51, o tua 1460, yn llaw Gwilym Tew; casglodd Myrddin y trysorau a’u cludo i’r Tŷ Gwydr, lle byddent yn aros am byth; mae rhai llawysgrifau’n gosod y Tŷ Gwydr ar Ynys Enlli; am y car: os âi dyn ynddo, ‘gallai ddymuno bod lle y mynnai, a byddai yno’n fuan’.")
CITES["pxs-mor-ll"] = wp("Llandaff Cathedral", "Llandaff_Cathedral",
    "The 12th-century Book of Llandaff describes the pre-Norman church as no more than 28 feet long, 15 feet wide and 20 feet high; the cathedral is dedicated to Saints Peter and Paul, and to Dyfrig, Teilo and Euddogwy.",
    "Mae Llyfr Llandaf o’r 12fed ganrif yn disgrifio’r eglwys cyn y Normaniaid fel un heb fod yn fwy na 28 troedfedd o hyd, 15 troedfedd o led ac 20 troedfedd o uchder; mae’r gadeirlan wedi’i chysegru i’r Saint Pedr a Paul, ac i Ddyfrig, Teilo ac Euddogwy.")
ADD["morgan-mwynfawr"] = dict(en=[
    "## In good company",
    "The chariot of Morgan Mwynfawr keeps fine company in the list of the Thirteen Treasures. Beside it stand the sword of Rhydderch Hael, the hamper of Gwyddno Garanhir, the halter of Clydno Eiddyn, the chessboard of Gwenddolau ap Ceidio and the mantle of Arthur in Cornwall. The oldest copy of the list, written about 1460 in the hand of Gwilym Tew, is Peniarth 51. Later copies tell that Myrddin gathered all the treasures together and carried them to Tŷ Gwydr, the House of Glass, where they would stay for ever, and some of them place the House of Glass on Ynys Enlli.[[cite:pxs-mor-tt]]",
    "## The church he enriched",
    "The church of Llandaf that Morgan’s gifts enriched was, by the account of the Book of Llandaf, a small one before the Normans came, no more than twenty-eight feet long, fifteen wide and twenty high. The cathedral that grew there is dedicated to Peter and Paul and to the three saints of Llandaf, Dyfrig, Teilo and Euddogwy.[[cite:pxs-mor-ll]]",
], cy=[
    "## Mewn cwmni da",
    "Mae car Morgan Mwynfawr mewn cwmni da yn rhestr y Tri Thlws ar Ddeg. Wrth ei ymyl saif cleddyf Rhydderch Hael, mwys Gwyddno Garanhir, cebystr Clydno Eiddyn, gwyddbwyll Gwenddolau ap Ceidio a llen Arthur yng Nghernyw. Peniarth 51 yw’r copi hynaf o’r rhestr, a ysgrifennwyd tua 1460 yn llaw Gwilym Tew. Mae copïau diweddarach yn adrodd i Fyrddin gasglu’r holl drysorau ynghyd a’u cludo i’r Tŷ Gwydr, lle byddent yn aros am byth, ac mae rhai ohonynt yn gosod y Tŷ Gwydr ar Ynys Enlli.[[cite:pxs-mor-tt]]",
    "## Yr eglwys a gyfoethogodd",
    "Roedd eglwys Llandaf a gyfoethogwyd gan roddion Morgan, yn ôl Llyfr Llandaf, yn un fechan cyn i’r Normaniaid ddod, heb fod yn fwy nag wyth troedfedd ar hugain o hyd, pymtheg o led ac ugain o uchder. Mae’r gadeirlan a dyfodd yno wedi’i chysegru i Bedr a Paul ac i dri sant Llandaf, Dyfrig, Teilo ac Euddogwy.[[cite:pxs-mor-ll]]",
])
