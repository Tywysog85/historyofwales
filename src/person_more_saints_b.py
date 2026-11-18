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
    "At Hawarden, Gladstone’s gift long bore the saint’s name as St Deiniol’s Library. W. E. Gladstone founded it in 1889 as a centre for Christian learning, with his own books, and after his death in 1898 the library wing was raised as part of the national memorial to him, designed by Douglas and Minshull of Chester and built in 1899–1902; it is listed at Grade I. Today, as Gladstone’s Library, it is the only residential library in the United Kingdom, with some 150,000 books and twenty-six bedrooms for readers who come to stay.[[cite:g24-cadw-stdeiniol,g04-bbc-gladstones]]",
], cy=[
    "## Y llyfrgell a ddygai ei enw",
    "Ym Mhenarlâg, bu rhodd Gladstone yn dwyn enw’r sant am amser maith, sef Llyfrgell Sant Deiniol. Sefydlodd W. E. Gladstone hi yn 1889 yn ganolfan dysg Gristnogol, gyda’i lyfrau ei hun, ac wedi ei farw yn 1898 codwyd adain y llyfrgell yn rhan o’r gofeb genedlaethol iddo, a gynlluniwyd gan Douglas a Minshull o Gaer ac a adeiladwyd yn 1899–1902; mae’n rhestredig Gradd I. Heddiw, fel Llyfrgell Gladstone, hi yw’r unig lyfrgell breswyl yn y Deyrnas Unedig, gyda rhyw 150,000 o lyfrau a chwech ar hugain o ystafelloedd gwely i ddarllenwyr sy’n dod i aros.[[cite:g24-cadw-stdeiniol,g04-bbc-gladstones]]",
])

# ---------------------------------------------------------------- Beuno
CITES["pxs-beu-ch"] = wp("St Beuno’s Church, Clynnog Fawr", "St_Beuno%27s_Church,_Clynnog_Fawr",
    "Grade I listed, ‘Church of St Beuno with attached chapel’; the Royal Commission called it ‘one of the most notable [churches] in North Wales’; the chancel and transepts were built about 1480 and finished by 1486, the date on stained glass formerly in the east window; the nave was added about 1500; the vestry, west tower and St Beuno’s Chapel were probably built in the early 16th century, the tower and chapel sharing a style and window tracery with the tower of Bangor Cathedral, completed in 1532; the passage between tower and chapel was probably built in the early 17th century; Beuno’s Well, about 322 metres from the church, is a rectangular pool enclosed by a stone wall.",
    "Rhestredig Gradd I, ‘Eglwys Sant Beuno gyda’r capel ynghlwm’; galwodd y Comisiwn Brenhinol hi yn ‘un o’r [eglwysi] mwyaf nodedig yng Ngogledd Cymru’; codwyd y gangell a’r transeptau tua 1480 a’u gorffen erbyn 1486, y dyddiad ar wydr lliw a fu gynt yn y ffenestr ddwyreiniol; ychwanegwyd corff yr eglwys tua 1500; mae’n debyg i’r festri, y tŵr gorllewinol a Chapel Beuno gael eu codi’n gynnar yn yr 16eg ganrif, gyda’r tŵr a’r capel yn rhannu arddull ac addurn ffenestri â thŵr Cadeirlan Bangor, a orffennwyd yn 1532; mae’n debyg i’r rhodfa rhwng y tŵr a’r capel gael ei chodi’n gynnar yn yr 17eg ganrif; mae Ffynnon Beuno, tua 322 metr o’r eglwys, yn bwll petryal wedi’i amgáu gan wal gerrig.")
ADD["beuno"] = dict(en=[
    "## The great church of Clynnog",
    "The church that stands at Clynnog today was raised in the last years of the Middle Ages. Its eastern crossing was built about 1480–86, the nave was lengthened some twenty years later, and the west tower came early in the sixteenth century. St Beuno’s Chapel was rebuilt about 1500–10 as a shrine chapel, and in the early seventeenth century a vaulted passage joined it to the church. Inside are a rood screen of 1531 and fine choir stalls of about 1500. Standing on the main pilgrim road to Enlli, Clynnog grew rich, one of the two great clas communities of Arfon.[[cite:g25-lb-clynnog,lp-clynnog-coflein]]",
    "## Ffynnon Beuno",
    "At the south-west end of the village Ffynnon Beuno is still there, a square well lined with stone, with a stone bench round it and recesses in its walls, probably for the bathers’ clothes, and its water still flows. It was famed for curing epilepsy: the sick would bathe in the well and then sleep the night on a bed of rushes laid on the saint’s tomb in his chapel.[[cite:g70-cadw-lb-ffynnonbeuno,ps-beuno]]",
], cy=[
    "## Eglwys fawr Clynnog",
    "Codwyd yr eglwys sy’n sefyll yng Nghlynnog heddiw ym mlynyddoedd olaf yr Oesoedd Canol. Adeiladwyd ei chroesfa ddwyreiniol tua 1480–86, estynnwyd corff yr eglwys ryw ugain mlynedd yn ddiweddarach, a daeth y tŵr gorllewinol yn gynnar yn yr unfed ganrif ar bymtheg. Ailgodwyd Capel Beuno tua 1500–10 yn gapel creirfa, ac yn gynnar yn yr ail ganrif ar bymtheg cysylltwyd ef â’r eglwys gan dramwyfa fwaog. Ynddi mae croglen o 1531 a seddau côr gwych o tua 1500. Ar y brif ffordd bererindod i Enlli, tyfodd Clynnog yn gyfoethog, yn un o ddwy gymuned clas fawr Arfon.[[cite:g25-lb-clynnog,lp-clynnog-coflein]]",
    "## Ffynnon Beuno",
    "Ym mhen de-orllewinol y pentref mae Ffynnon Beuno yno o hyd, ffynnon sgwâr wedi’i leinio â cherrig, â mainc garreg o’i chwmpas a chilfachau yn ei muriau, yn ôl pob tebyg ar gyfer dillad yr ymdrochwyr, ac mae ei dŵr yn dal i lifo. Roedd yn enwog am wella’r clwyf digwydd: byddai’r cleifion yn ymdrochi yn y ffynnon ac yna’n cysgu’r nos ar wely o frwyn ar fedd y sant yn ei gapel.[[cite:g70-cadw-lb-ffynnonbeuno,ps-beuno]]",
])

# ---------------------------------------------------------------- Melangell
CITES["pxs-mel"] = wp("Saint Melangell", "Saint_Melangell",
    "Her Life, the Historia Divae Monacellae, written in the 15th century, survives in three complete and two incomplete manuscripts, the earliest from the late 16th century, along with one printed copy of a 17th-century manuscript; Melangell and Winefride are the only two Welsh women saints to have Latin Lives.",
    "Mae ei Buchedd, yr Historia Divae Monacellae, a ysgrifennwyd yn y 15fed ganrif, wedi goroesi mewn tair llawysgrif gyflawn a dwy anghyflawn, y gynharaf o ddiwedd yr 16eg ganrif, ynghyd ag un copi printiedig o lawysgrif o’r 17eg ganrif; Melangell a Gwenfrewi yw’r unig ddwy santes Gymreig sydd â Bucheddau Lladin.")
ADD["melangell"] = dict(en=[
    "## A Life in Latin",
    "Her Latin legend, the Historia Divae Monacellae, was printed in 1848 from a copy made in 1640 of a manuscript of at least the sixteenth century, and it is also in Edward Lhuyd’s Parochialia. Its Latin name for her may have been shaped by someone who wished to bring in monacha, a nun.[[cite:g29-lbs-melangell]]",
], cy=[
    "## Buchedd mewn Lladin",
    "Argraffwyd ei chwedl Ladin, yr Historia Divae Monacellae, yn 1848 o gopi a wnaed yn 1640 o lawysgrif o’r unfed ganrif ar bymtheg o leiaf, ac mae hefyd ym Mharochialia Edward Lhuyd. Efallai i’w henw Lladin arni gael ei lunio gan rywun a fynnai ddwyn i mewn y gair monacha, lleian.[[cite:g29-lbs-melangell]]",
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
    "Llandogo, Llaneuddogwy, the third bishop of Llandaf’s own village, was an important monastic site of the early Middle Ages. By his Life, King Einion of Glywysing was hunting a stag on the Wye when it escaped the hounds by lying on Euddogwy’s cloak, and the king gave the land to the see of Llandaf, where the saint built a house and an oratory; the Llandaf charters name the place from about 625, and a synod was held there about 942. The church was rebuilt in 1859–61 by John Pollard Seddon, and it is listed at Grade II*.[[cite:g70-ggat-llandogo,g63-lbs-oudoceus]]",
    "## The church of three saints",
    "Llandaf Cathedral is dedicated to Saint Peter and to Dyfrig, Teilo and Euddogwy. Before the Normans there was a monastic church on the site, and Urban, consecrated bishop in 1107, began to rebuild his little cathedral on a far greater scale in 1120.[[cite:g28-bg-dyfrig,g04-cadw-llandaf,g07-lloyd-urban]]",
], cy=[
    "## Eglwys Euddogwy, Llandogo",
    "Roedd Llandogo, Llaneuddogwy, pentref trydydd esgob Llandaf ei hun, yn safle mynachaidd pwysig yn yr Oesoedd Canol cynnar. Yn ôl ei Fuchedd, roedd y brenin Einion o Glywysing yn hela hydd ar afon Gwy pan ddihangodd rhag y cŵn drwy orwedd ar fantell Euddogwy, a rhoddodd y brenin y tir i esgobaeth Llandaf, lle cododd y sant dŷ a chapel gweddi; mae siarteri Llandaf yn enwi’r lle o tua 625, a chynhaliwyd synod yno tua 942. Ailgodwyd yr eglwys yn 1859–61 gan John Pollard Seddon, ac mae’n rhestredig Gradd II*.[[cite:g70-ggat-llandogo,g63-lbs-oudoceus]]",
    "## Eglwys y tri sant",
    "Mae Eglwys Gadeiriol Llandaf wedi’i chysegru i Sant Pedr ac i Ddyfrig, Teilo ac Euddogwy. Cyn y Normaniaid roedd eglwys fynachaidd ar y safle, a dechreuodd Urban, a gysegrwyd yn esgob yn 1107, ailgodi ei gadeirlan fechan ar raddfa lawer mwy yn 1120.[[cite:g28-bg-dyfrig,g04-cadw-llandaf,g07-lloyd-urban]]",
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
    "Around Newport her name lies behind more places than one. She built a church at Pencarnou, probably Pencarn in Bassaleg, on a cliff above the Ebbw. In Tredegar Park a spring of very cold water, over which a bath-house was built in 1719, was always called the Lady’s Well, and C. O. S. Morgan took the name to come from Gwladys’ Well, and the ground nearby to be the site of her hermitage.[[cite:g63-lbs-gwladys,g63-lbs-ladywell,g63-wcd-gwladus]]",
    "## On Gelli-gaer mountain",
    "Eglwys Wladus, or Capel Gwladys, stands on Gelli-gaer mountain. A medieval slab carved with a ring cross was taken from it to the south porch of Gelligaer church.[[cite:g63-wcd-gwladus,g63-coflein-301370]]",
], cy=[
    "## Gladys Gwent",
    "O gwmpas Casnewydd mae ei henw y tu ôl i fwy nag un lle. Cododd eglwys ym Mhencarnou, Pencarn ym Masaleg yn ôl pob tebyg, ar glogwyn uwchben Ebwy. Ym Mharc Tredegar gelwid ffynnon o ddŵr oer iawn, y codwyd baddondy drosti yn 1719, erioed yn Lady’s Well, a chredai C. O. S. Morgan mai o Ffynnon Wladys y daw’r enw, ac mai’r tir gerllaw oedd safle ei meudwyfa.[[cite:g63-lbs-gwladys,g63-lbs-ladywell,g63-wcd-gwladus]]",
    "## Ar fynydd Gelli-gaer",
    "Saif Eglwys Wladus, neu Gapel Gwladys, ar fynydd Gelli-gaer. Aed â slab canoloesol wedi’i gerfio â chroes gylch oddi yno i borth deheuol eglwys Gelligaer.[[cite:g63-wcd-gwladus,g63-coflein-301370]]",
])

# ---------------------------------------------------------------- Cyndeyrn
CITES["pxs-cyn"] = wp("Saint Mungo", "Saint_Mungo",
    "The Tron Steeple in Glasgow has a statue of St Mungo which emerges every hour, and depicts the saint with representations of his four miracles; Glasgow Fire Brigade named their fireboat St. Mungo, which served around the Clyde from 1959 to 1975; the steam locomotive 60145 was named Saint Mungo, entering service with British Railways in 1949.",
    "Ar Dŵr y Tron yn Glasgow mae cerflun o Sant Mungo sy’n dod i’r golwg bob awr, ac yn dangos y sant gyda lluniau o’i bedair gwyrth; enwodd Brigâd Dân Glasgow eu cwch tân yn St. Mungo, a fu’n gwasanaethu ar afon Clud o 1959 hyd 1975; enwyd yr injan stêm 60145 yn Saint Mungo, a ddechreuodd wasanaethu ar British Railways yn 1949.")
ADD["cyndeyrn"] = dict(en=[
    "## His name lives on",
    "Scotland keeps him close. Only one medieval church there, St Kentigern’s at Lanark, bears his proper name, and tradition says he founded it himself shortly before he died in 603; many more are dedicated to him as St Mungo. In London the homelessness charity St Mungo’s, set up in 1969 by the Glasgow-born Harry Stone to help those sleeping rough on the city’s streets, carries his name too.[[cite:g70-clydesdale-lanark,g70-guardian-stmungos]]",
], cy=[
    "## Mae ei enw’n fyw",
    "Mae’r Alban yn ei gadw’n agos. Dim ond un eglwys ganoloesol yno, St Kentigern’s yn Lanark, sy’n dwyn ei enw priod, ac yn ôl traddodiad ef ei hun a’i sefydlodd ychydig cyn iddo farw yn 603; mae llawer mwy wedi’u cysegru iddo fel Sant Mungo. Yn Llundain mae’r elusen ddigartrefedd St Mungo’s, a sefydlwyd yn 1969 gan Harry Stone, a aned yn Glasgow, i helpu’r rhai a gysgai allan ar strydoedd y ddinas, yn dwyn ei enw hefyd.[[cite:g70-clydesdale-lanark,g70-guardian-stmungos]]",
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
    "The cathedral at Llanelwy is dedicated to Saints Asaph and Cyndeyrn, master and pupil side by side, and it is first named in 1143. After attacks in 1245 and 1282 Bishop Anian began to rebuild it in 1284, and the central tower was added in 1391–2. Its chancel keeps fine stalls of the late fifteenth century, the only canopied stalls of their kind left in Wales, and in the north transept is the Translators’ Chapel, in memory of William Morgan, bishop of St Asaph, who first put the whole Bible into Welsh, and of those who worked with him. It is the smallest cathedral in England and Wales, and when the Church in Wales became a province of its own in 1920, it was A. G. Edwards, bishop of St Asaph, who was elected its first archbishop.[[cite:g24-itb-stasaph,g24-cadw-stasaph-cathedral,g24-stasaph-history,pt-morgan-dwb,g35-watkin-disestablishment]]",
    "## His name in the land",
    "Asa was the first bishop of the see that bears his name, and his memory lingers chiefly in Tegeingl, where he was very probably born: in Llanasa, Pantasa, Ffynnon Asa, his well, and Onen Asa, his ash tree. His feast falls on 1 May, and by Jocelyn’s Life the north door by which Cyndeyrn left Llanelwy was opened only on that day.[[cite:g24-catholic-enc-asaph,g24-stasaph-history,g29-lbs-asaph,g29-jocelyn-kentigern]]",
], cy=[
    "## Cadeirlan Asa a Chyndeyrn",
    "Mae’r gadeirlan yn Llanelwy wedi’i chysegru i Asa a Chyndeyrn, athro a disgybl ochr yn ochr, ac fe’i henwir gyntaf yn 1143. Wedi ymosodiadau yn 1245 a 1282 dechreuodd yr Esgob Anian ei hailgodi yn 1284, ac ychwanegwyd y tŵr canol yn 1391–2. Mae ei changell yn cadw seddau gwych o ddiwedd y bymthegfed ganrif, yr unig seddau canopïog o’u bath sydd ar ôl yng Nghymru, ac yn y croesfa ogleddol mae Capel y Cyfieithwyr, er cof am William Morgan, esgob Llanelwy, a roddodd y Beibl cyfan yn Gymraeg gyntaf, ac am y rhai a fu’n cydweithio ag ef. Hi yw’r gadeirlan leiaf yng Nghymru a Lloegr, a phan ddaeth yr Eglwys yng Nghymru yn dalaith ei hun yn 1920, A. G. Edwards, esgob Llanelwy, a etholwyd yn archesgob cyntaf iddi.[[cite:g24-itb-stasaph,g24-cadw-stasaph-cathedral,g24-stasaph-history,pt-morgan-dwb,g35-watkin-disestablishment]]",
    "## Ei enw yn y tir",
    "Asa oedd esgob cyntaf yr esgobaeth sy’n dwyn ei enw, ac yn Nhegeingl, lle’i ganed yn ôl pob tebyg, y mae ei goffa’n aros fwyaf: yn Llanasa, Pantasa, Ffynnon Asa, ei ffynnon, ac Onen Asa, ei onnen. Ar 1 Mai y mae ei ŵyl, ac yn ôl Buchedd Jocelyn dim ond ar y dydd hwnnw yr agorid y drws gogleddol y gadawodd Cyndeyrn Lanelwy drwyddo.[[cite:g24-catholic-enc-asaph,g24-stasaph-history,g29-lbs-asaph,g29-jocelyn-kentigern]]",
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
    "St Tudno’s is still a living church. On summer Sunday mornings, from the last Sunday in May to the end of September, services are held in the open air in its churchyard, high on the headland, and the Great Orme Tramway, opened in 1902, still climbs the Orme, the only cable-hauled tramway still working on Britain’s public roads.[[cite:g70-greatorme-tudno,g23-visitwales-tramway]]",
    "## The copper mines",
    "Tudno’s headland was famous long before him. About four thousand years ago, in the Bronze Age, people began to mine copper on the Orme, and in its golden age, about 1600 to 1400 BC, it gave enough copper to dominate Britain’s metal supply for some two centuries. Since the mines were uncovered in 1987 at least eight kilometres of tunnels have been found, and visitors can walk into the Great Cavern, the largest prehistoric underground excavation in the world.[[cite:g40-gom-site,orme-liverpool,orme-guinness,orme-visitwales]]",
    "## The goats of the Gogarth",
    "Today the Orme is a country park, and wild Kashmiri goats roam its slopes, coming down into the streets of Llandudno in search of food when it is scarce in spring.[[cite:g70-bbc-ormegoats]]",
], cy=[
    "## Boreau Sul ar y Gogarth",
    "Mae eglwys Tudno yn dal yn eglwys fyw. Ar foreau Sul yr haf, o Sul olaf Mai hyd ddiwedd Medi, cynhelir gwasanaethau yn yr awyr agored yn ei mynwent, yn uchel ar y pentir, ac mae Tramffordd y Gogarth, a agorwyd yn 1902, yn dal i ddringo’r Gogarth, yr unig dramffordd a dynnir gan gebl sy’n dal i weithio ar ffyrdd cyhoeddus Prydain.[[cite:g70-greatorme-tudno,g23-visitwales-tramway]]",
    "## Y mwyngloddiau copr",
    "Roedd pentir Tudno yn enwog ymhell cyn ei amser ef. Tua phedair mil o flynyddoedd yn ôl, yn Oes yr Efydd, dechreuodd pobl gloddio copr ar y Gogarth, ac yn ei oes aur, tua 1600 hyd 1400 CC, rhoddodd ddigon o gopr i reoli cyflenwad metel Prydain am ryw ddwy ganrif. Er pan ddadorchuddiwyd y mwyngloddiau yn 1987 cafwyd o leiaf wyth cilomedr o dwneli, a gall ymwelwyr gerdded i mewn i’r Ogof Fawr, y cloddiad tanddaearol cynhanesyddol mwyaf yn y byd.[[cite:g40-gom-site,orme-liverpool,orme-guinness,orme-visitwales]]",
    "## Geifr y Gogarth",
    "Heddiw mae’r Gogarth yn barc gwledig, ac mae geifr Kashmir gwyllt yn crwydro ei lethrau, gan ddod i lawr i strydoedd Llandudno i chwilio am fwyd pan fydd yn brin yn y gwanwyn.[[cite:g70-bbc-ormegoats]]",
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
    "His islands lie about a kilometre off the southern tip of Llŷn, near Abersoch, in an area of outstanding natural beauty, and they are believed to take their name from the eastern island, which gave Tudwal a hermitage in the sixth century. On that island an Augustinian priory is recorded from 1291 to 1509–11, and excavations from 1959 to 1963 found an early thirteenth-century church beneath the later buildings. The western island, 650 metres long, carries St Tudwal’s Lighthouse, first lit in 1877. Grey seals breed there, and razorbills, guillemots and the rare chough make their home on the islands.[[cite:g70-trinityhouse-tudwal,g70-coflein-tudwaleast]]",
    "## The cathedral of Tréguier",
    "The cathedral of Tréguier is dedicated to Saint Tugdual, the Welshman, as the Bretons call him. The Gothic church was begun in 1339, but its Tour Hastings, a Romanesque tower of the twelfth century, survives from the church before it. It is seventy-five metres long, with a cloister of forty-six bays and forty-six carved stalls of about 1508, and in 1946 it was made a basilica. Here too lies Saint Yves, whose Pardon is held every year on 19 May.[[cite:pxs-tdw-cath]]",
], cy=[
    "## Ynys Tudwal Fach ac Ynys Tudwal Fawr",
    "Mae ei ynysoedd tua chilomedr oddi ar ben deheuol Llŷn, ger Abersoch, mewn ardal o harddwch naturiol eithriadol, a chredir eu bod yn cymryd eu henw oddi wrth yr ynys ddwyreiniol, a roddodd feudwyfa i Dudwal yn y chweched ganrif. Ar yr ynys honno cofnodir priordy Awstinaidd o 1291 hyd 1509–11, a chafodd cloddiadau o 1959 hyd 1963 eglwys o ddechrau’r drydedd ganrif ar ddeg dan yr adeiladau diweddarach. Ar yr ynys orllewinol, 650 metr o hyd, saif Goleudy Tudwal, a oleuwyd gyntaf yn 1877. Mae morloi llwyd yn bridio yno, ac mae llursod, gwylogod a’r frân goesgoch brin yn gwneud eu cartref ar yr ynysoedd.[[cite:g70-trinityhouse-tudwal,g70-coflein-tudwaleast]]",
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
    "Landévennec was Gwenole’s abbey, and the abbey of Saint-Guénolé there is a living house still: a community of Benedictine monks keeps the daily round of Lauds, Mass and Vespers, so that monks pray again where Gwenole prayed.[[cite:g28-bg-fracan,g70-abbaye-landevennec]]",
    "## Gunwalloe",
    "In Cornwall his church at Gunwalloe, Pluw Wynnwalow in Cornish, began as the church of the king’s manor of Winnianton, the first Cornish place named in the Domesday Book. It was rebuilt in the fourteenth and fifteenth centuries, but its tower stands apart from it, an older building of perhaps the thirteenth century that belonged to the church before.[[cite:pxs-gwe-gun]]",
], cy=[
    "## Landévennec heddiw",
    "Landévennec oedd abaty Gwenole, ac mae abaty Saint-Guénolé yno yn dŷ byw o hyd: mae cymuned o fynaich Benedictaidd yn cadw cylch beunyddiol y Foliant, yr Offeren a’r Gosber, fel bod mynaich yn gweddïo eto lle gweddïodd Gwenole.[[cite:g28-bg-fracan,g70-abbaye-landevennec]]",
    "## Gunwalloe",
    "Yng Nghernyw, dechreuodd ei eglwys yn Gunwalloe, Pluw Wynnwalow yn Gernyweg, fel eglwys maenor y brenin yn Winnianton, y lle Cernywaidd cyntaf a enwir yn Llyfr Domesday. Fe’i hailgodwyd yn y bedwaredd a’r bymthegfed ganrif, ond saif ei thŵr ar wahân iddi, adeilad hŷn o’r drydedd ganrif ar ddeg efallai a berthynai i’r eglwys o’i blaen.[[cite:pxs-gwe-gun]]",
])

# ---------------------------------------------------------------- Meurig ap Tewdrig
CITES["pxs-meu"] = wp("Mathern", "Mathern",
    "St Tewdric’s Church is the supposed resting place of St Tewdric; a tablet on the north wall of the chancel was installed in the 17th century by Francis Godwin, Bishop of Llandaff 1601–1617, who claimed to have found the saint’s stone coffin while repairing the church; St Tewdric’s Well, near the church, is mentioned by Nennius in the 8th or 9th century; the church has been Grade I listed since 1955; Mathern Palace was by 1333 one of three medieval Llandaff palaces; the Mathern estate was traditionally given to the bishops of Llandaff by King Meurig.",
    "Eglwys Sant Tewdrig yw man gorffwys tybiedig Sant Tewdrig; gosodwyd llechen ar fur gogleddol y gangell yn yr 17eg ganrif gan Francis Godwin, esgob Llandaf 1601–1617, a honnodd iddo ddod o hyd i arch garreg y sant wrth atgyweirio’r eglwys; crybwyllir Ffynnon Tewdrig, ger yr eglwys, gan Nennius yn yr 8fed neu’r 9fed ganrif; mae’r eglwys yn rhestredig Gradd I er 1955; erbyn 1333 roedd Plas Mathern yn un o dri phlas canoloesol esgobion Llandaf; yn ôl traddodiad rhoddwyd ystâd Mathern i esgobion Llandaf gan y Brenin Meurig.")
ADD["meurig-ap-tewdrig"] = dict(en=[
    "## Mathern today",
    "St Tewdric’s Church at Mathern, listed at Grade I, still keeps the memory of Meurig’s father, and the place was once Merthyr Tewdrig, his martyrium. Bishop Godwin of Llandaf set up a tablet to him in the chancel, and digging there found a stone coffin holding a skeleton with a broken skull, and when the chancel was restored in 1881 the coffin and bones were found again beneath the tablet. Meurig’s gift of the land made Mathern one of the rich manors of the bishops of Llandaf, and their palace there, built in the early fifteenth century by Bishop John de la Zouch, stayed in the church’s use until 1763.[[cite:g70-cadw-mathernchurch,g38-bg-tewdrig,g29-lloyd-tewdrig,g70-cadw-mathernpalace]]",
], cy=[
    "## Mathern heddiw",
    "Mae Eglwys Tewdrig ym Mathern, sy’n rhestredig Gradd I, yn dal i gadw cof am dad Meurig, a Merthyr Tewdrig, ei ferthyrfa, oedd y lle gynt. Gosododd yr Esgob Godwin o Landaf lechen iddo yn y gangell, a chan gloddio yno cafodd arch garreg yn dal ysgerbwd â phenglog doredig, a phan adferwyd y gangell yn 1881 cafwyd yr arch a’r esgyrn eto dan y llechen. Gwnaeth rhodd Meurig o’r tir Fathern yn un o faenorau cyfoethog esgobion Llandaf, a bu eu plas yno, a godwyd ar ddechrau’r bymthegfed ganrif gan yr Esgob John de la Zouch, mewn defnydd eglwysig hyd 1763.[[cite:g70-cadw-mathernchurch,g38-bg-tewdrig,g29-lloyd-tewdrig,g70-cadw-mathernpalace]]",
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
    "The chariot of Morgan Mwynfawr keeps fine company in the list of the Thirteen Treasures of the Island of Britain, which were in the North: whoever went in it might wish to be wherever he would, and he would be there quickly. Beside it stand the sword of Rhydderch Hael, the hamper of Gwyddno Garanhir, the halter of Clydno Eiddyn, the chessboard of Gwenddolau son of Ceidio and the mantle of Arthur in Cornwall. The earliest manuscript gives only their names, and a note in one copy tells how Myrddin gathered all the treasures and went with them to the Glass House, where they remain for ever.[[cite:g43-mj-treasures]]",
    "## The church he enriched",
    "The church of Llandaf that Morgan’s gifts enriched was a monastic church before the Normans came, and Bishop Urban began to rebuild his little cathedral on a greater scale in 1120. The cathedral that grew there is dedicated to Saint Peter and to the three saints of Llandaf, Dyfrig, Teilo and Euddogwy.[[cite:g04-cadw-llandaf,g07-lloyd-urban,g28-bg-dyfrig]]",
], cy=[
    "## Mewn cwmni da",
    "Mae cerbyd Morgan Mwynfawr mewn cwmni da yn rhestr Tri Thlws ar Ddeg Ynys Prydain, a oedd yn y Gogledd: a âi ynddo a allai ddymuno bod lle y mynnai, ac fe fyddai yno’n fuan. Wrth ei ochr saif cleddyf Rhydderch Hael, mwys Gwyddno Garanhir, cebystr Clydno Eiddyn, gwyddbwyll Gwenddolau fab Ceidio a llen Arthur yng Nghernyw. Dim ond eu henwau a rydd y llawysgrif gynharaf, ac mae nodyn mewn un copi yn adrodd sut y casglodd Myrddin y tlysau i gyd a mynd â hwy i’r Tŷ Gwydr, lle y maent hyd byth.[[cite:g43-mj-treasures]]",
    "## Yr eglwys a gyfoethogodd",
    "Eglwys fynachaidd oedd eglwys Llandaf, a gyfoethogwyd gan roddion Morgan, cyn i’r Normaniaid ddod, a dechreuodd yr Esgob Urban ailgodi ei gadeirlan fechan ar raddfa fwy yn 1120. Mae’r gadeirlan a dyfodd yno wedi’i chysegru i Sant Pedr ac i dri sant Llandaf, Dyfrig, Teilo ac Euddogwy.[[cite:g04-cadw-llandaf,g07-lloyd-urban,g28-bg-dyfrig]]",
])
