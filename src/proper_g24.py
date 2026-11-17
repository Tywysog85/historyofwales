"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g24: src/town_rich_north.py (the Conwy, Denbighshire, Flintshire and Wrexham town pages from Colwyn Bay to Gresford)."""
CITES = {}
LEWIS_BY = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
            "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
CPAT_BY = ("Clwyd-Powys Archaeological Trust, Historic Settlement Survey for Cadw",
           "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Arolwg Aneddiadau Hanesyddol i Cadw")

CITES["g24-cadw-rhuddlan-visit"] = dict(short=("Cadw", "Cadw"), t="Castell Rhuddlan",
    by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
    note=("Cadw’s visitor page: Rhuddlan lay several miles inland, so Edward I had hundreds of ditch-diggers deepen and divert the meandering Clwyd to bring supplies by water; begun in 1277, it was the first of the concentric castles of James of St George, with a diamond-shaped inner stronghold and twin-towered gatehouses; it guarded a new town, whose medieval grid of streets can still be made out in Rhuddlan today.",
          "Tudalen ymwelwyr Cadw: roedd Rhuddlan rai milltiroedd o’r môr, felly parodd Edward I i gannoedd o gloddwyr ddyfnhau a dargyfeirio afon Clwyd droellog er mwyn dod â chyflenwadau ar ddŵr; fe’i dechreuwyd yn 1277, y cyntaf o gestyll consentrig James o St George, gyda chadarnle mewnol ar ffurf diemwnt a phorthdai deudwr; gwarchodai dref newydd, ac mae grid canoloesol ei strydoedd i’w weld yn Rhuddlan heddiw."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-rhuddlan")

CITES["g24-pcw-oak"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="The Oak at the Gate of the Dead",
    by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
    note=("An ancient oak beside Offa’s Dyke, on the site of the Battle of Crogen of 1165, next to the B4500 at Castle Mill below Chirk Castle; believed to be over 1,000 years old and sometimes called the ‘Last Living Witness’ of the battle; named in 2006 by the tree hunter Rob McBride.",
          "Derwen hynafol ger Clawdd Offa, ar safle Brwydr Crogen 1165, wrth ymyl y B4500 ym Melin y Castell islaw Castell y Waun; credir ei bod dros 1,000 oed, a gelwir hi weithiau’n ‘dyst byw olaf’ y frwydr; fe’i henwyd yn 2006 gan yr heliwr coed Rob McBride."),
    url="https://www.peoplescollection.wales/items/26063", lang="en")

CITES["g24-cadw-chirk"] = dict(short=("Cadw listed building 598", "Adeilad rhestredig Cadw 598"), t="Chirk Castle (listed building 598, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("On a bluff over the Ceiriog valley; probably begun soon after 1295 for Roger Mortimer, for the new marcher lordship of Chirkland, perhaps to a plan by Master James of St George; it passed to the earls of Arundel, the Beauforts and Sir William Stanley, was granted in 1563 to Robert Dudley, Earl of Leicester, and in 1595 was bought by the merchant adventurer Thomas Myddelton, whose line has held it since.",
          "Ar glogwyn uwchben Dyffryn Ceiriog; fe’i dechreuwyd mae’n debyg yn fuan ar ôl 1295 i Roger Mortimer, ar gyfer arglwyddiaeth newydd y Waun, efallai ar gynllun Meistr James o St George; aeth i ieirll Arundel, y Beaufortiaid a Syr William Stanley, fe’i rhoddwyd yn 1563 i Robert Dudley, Iarll Caerlŷr, ac yn 1595 fe’i prynwyd gan y masnachwr anturus Thomas Myddelton, y bu ei linach yn ei ddal byth wedyn."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=598", lang="en")

CITES["g24-dhi-basingwerk"] = dict(short=("Cistercians in Wales and the West", "Sistersiaid yng Nghymru a’r Gorllewin"), t="Cistercian Abbeys: Basingwerk",
    by=("Cistercians in Wales and the West project, University of Sheffield, Digital Humanities Institute", "Prosiect Cistercians in Wales and the West, Prifysgol Sheffield, y Digital Humanities Institute"),
    note=("Founded about 1131 by Ranulf de Gernon, earl of Chester, as a house of the order of Savigny; when the Savigniac houses were absorbed by the Cistercians in 1147, Basingwerk became Cistercian; grants came from the Welsh princes and the English nobility; most of the fabric now seen is of the early 13th century; the Book of Aneirin has been ascribed to the abbey, and it is thought to have contributed to Brut y Tywysogyon.",
          "Fe’i sefydlwyd tua 1131 gan Ranulf de Gernon, iarll Caer, yn dŷ i urdd Savigny; pan unwyd tai Savigny â’r Sistersiaid yn 1147, daeth Dinas Basing yn Sistersaidd; daeth rhoddion gan dywysogion Cymru a phendefigion Lloegr; o ddechrau’r 13eg ganrif y mae’r rhan fwyaf o’r adeiladwaith a welir heddiw; priodolwyd Llyfr Aneirin i’r abaty, a chredir iddo gyfrannu at Frut y Tywysogyon."),
    url="https://www.dhi.ac.uk/cistercians/abbeys/basingwerk.php", lang="en")

CITES["g24-cadw-stasaph-cathedral"] = dict(short=("Cadw listed building 1460", "Adeilad rhestredig Cadw 1460"), t="Cathedral Church of St. Asaph (listed building 1460, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("The monastery was founded by St Kentigern of Glasgow about 560 and continued under St Asaph; the see was re-established in 1143; after attacks in 1245 and 1282 Bishop Anian began rebuilding in 1284; the central tower was added in 1391–2; the medieval effigy in the nave is probably of Bishop Anian II (d. 1293); the chancel keeps fine late 15th-century stalls, the only canopied stalls of their kind surviving in Wales, and the Translators Chapel is in the north transept; St Asaph is the smallest cathedral in England and Wales.",
          "Sefydlwyd y fynachlog gan Sant Cyndeyrn o Glasgow tua 560 a’i pharhau dan Sant Asaff; ailsefydlwyd yr esgobaeth yn 1143; ar ôl ymosodiadau yn 1245 ac 1282 dechreuodd yr Esgob Anian ailadeiladu yn 1284; ychwanegwyd y tŵr canol yn 1391–2; mae’r ddelw ganoloesol yng nghorff yr eglwys yn debygol o fod yn ddelw’r Esgob Anian II (bu farw 1293); ceir yn y gangell seddau côr cain o ddiwedd y 15fed ganrif, yr unig seddau canopïog o’u bath sydd wedi goroesi yng Nghymru, ac mae Capel y Cyfieithwyr yn y transept gogleddol; Llanelwy yw’r eglwys gadeiriol leiaf yng Nghymru a Lloegr."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1460", lang="en")

CITES["g24-stasaph-cathedral-site"] = dict(short=("St Asaph Cathedral", "Eglwys Gadeiriol Llanelwy"), t="St Asaph Cathedral",
    by=("St Asaph Cathedral (the cathedral’s own website)", "Eglwys Gadeiriol Llanelwy (gwefan yr eglwys ei hun)"),
    note=("The cathedral’s own page: prayers have been offered here daily for 1,450 years; Llanelwy, the Welsh name of the place, means the sacred enclosure on the banks of the River Elwy; the great age of rebuilding ran from 1284 to 1392, and in 1402 the cathedral was burnt in the rising of Owain Glyndŵr.",
          "Tudalen yr eglwys gadeiriol ei hun: offrymwyd gweddïau yma bob dydd ers 1,450 o flynyddoedd; ystyr Llanelwy, enw Cymraeg y lle, yw’r llan gysegredig ar lannau afon Elwy; rhwng 1284 ac 1392 y bu’r oes fawr o ailadeiladu, ac yn 1402 llosgwyd yr eglwys gadeiriol yng ngwrthryfel Owain Glyndŵr."),
    url="https://stasaphcathedral.wales/en", lang="en")

CITES["g24-catholic-enc-asaph"] = dict(short=("Catholic Encyclopedia", "Catholic Encyclopedia"), t="St. Asaph",
    by=("J. H. Pollen, The Catholic Encyclopedia, vol. 1 (New York, 1907)", "J. H. Pollen, The Catholic Encyclopedia, cyf. 1 (Efrog Newydd, 1907)"),
    note=("Asaph was the first bishop of the see named after him, in the second half of the 6th century; from Jocelyn of Furness’s Life of St Kentigern: Kentigern, in exile in Wales, founded the monastery of Llanelwy (‘the church on the Elwy’), and Asaph was one of his disciples; local tradition keeps his well and church at Ffynnon Asa and Llanasa.",
          "Asaff oedd esgob cyntaf yr esgobaeth a enwyd ar ei ôl, yn ail hanner y 6ed ganrif; o Fuchedd Cyndeyrn gan Jocelyn o Furness: sefydlodd Cyndeyrn, yn alltud yng Nghymru, fynachlog Llanelwy (‘yr eglwys ar afon Elwy’), ac un o’i ddisgyblion oedd Asaff; ceidw traddodiad lleol ei ffynnon a’i eglwys yn Ffynnon Asa a Llanasa."),
    url="https://www.newadvent.org/cathen/01766a.htm", lang="en")

CITES["g24-itb-stasaph"] = dict(short=("Imaging the Bible in Wales", "Delweddu’r Beibl yng Nghymru"), t="St Asaph Cathedral, St Asaph, Denbighshire (Llanelwy)",
    by=("Martin Crampin, Imaging the Bible in Wales database, University of Wales Trinity Saint David, at the National Library of Wales", "Martin Crampin, cronfa ddata Delweddu’r Beibl yng Nghymru, Prifysgol Cymru Y Drindod Dewi Sant, yn Llyfrgell Genedlaethol Cymru"),
    note=("The cathedral church is dedicated to St Asaph and St Cyndeyrn and first attested in 1143; according to medieval tradition Cyndeyrn (Kentigern) was the exiled bishop of Strathclyde who founded churches in Wales.",
          "Mae’r eglwys gadeiriol wedi’i chysegru i Sant Asaff a Sant Cyndeyrn, a cheir sôn amdani gyntaf yn 1143; yn ôl traddodiad canoloesol, Cyndeyrn oedd esgob alltud Ystrad Clud a sefydlodd eglwysi yng Nghymru."),
    url="https://imagingthebible.llgc.org.uk//site/90", lang="en")

CITES["g24-coflein-leicester-church"] = dict(short=("Coflein", "Coflein"), t="St David's Church (Leicester's Church), Denbigh (NPRN 93307)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein"),
    note=("A great new church, the largest of its age, was begun in 1578–9 by Robert Dudley, Earl of Leicester, in the walled upper town of Denbigh, perhaps meant as a new cathedral for the diocese of St Asaph; work stopped in 1584 for lack of money and it was never finished; the first large church begun after the Reformation.",
          "Dechreuwyd eglwys newydd fawr, y fwyaf yn ei hoes, yn 1578–9 gan Robert Dudley, Iarll Caerlŷr, yn nhref uchaf furiog Dinbych, efallai i fod yn eglwys gadeiriol newydd i esgobaeth Llanelwy; ataliwyd y gwaith yn 1584 am nad oedd arian, ac ni orffennwyd hi erioed; hon oedd yr eglwys fawr gyntaf a ddechreuwyd wedi’r Diwygiad."),
    url="https://coflein.gov.uk/en/site/93307/", lang="en")

CITES["g24-museum-caergwrle-bowl"] = dict(short=("Museum Wales", "Amgueddfa Cymru"), t="Caergwrle Bowl (item 12.128)",
    by=("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
    note=("A rare representation of a Bronze Age ship, of shale, tin and gold, with gold showing shields (or perhaps sun-discs), oars, waves and protective ‘eyes’ on the prow and the stern; it was found in 1823 by a workman in a boggy field near Caergwrle Castle, close to the River Alun, and given to the museum on 18 August 1912; about half of the original bowl remains.",
          "Darlun prin o long o Oes yr Efydd, o siâl, alcam ac aur, a’r aur yn dangos tarianau (neu heulddisgiau efallai), rhwyfau, tonnau a ‘llygaid’ gwarchodol ar y pen blaen a’r starn; fe’i cafwyd yn 1823 gan weithiwr mewn cae gwlyb ger Castell Caergwrle, yn agos i afon Alun, a’i rhoi i’r amgueddfa ar 18 Awst 1912; mae tua hanner y fowlen wreiddiol yn aros."),
    url="https://museum.wales/collections/online/object/c6e2c7b0-c297-36c9-b394-8b77a311324b/Caergwrle-Bowl/")

CITES["g24-museum-caergwrle-reconserve"] = dict(short=("National Museum Wales", "Amgueddfa Genedlaethol Cymru"), t="Re-conserving the Caergwrle bowl",
    by=("Mary Davis, National Museum Wales, Archaeology & Numismatics research pages (archived 2012)", "Mary Davis, Amgueddfa Genedlaethol Cymru, tudalennau ymchwil Archaeoleg a Nwmismateg (archif 2012)"),
    note=("A unique votive object of the Middle Bronze Age, of shale, tin and gold, thought to represent a boat; found broken in 1823 by a workman digging a drain in a field below Caergwrle Castle; given to the museum in 1912 and restored in London by British Museum staff, mostly in wax; when that repair grew unstable it was taken down and the bowl re-conserved for the ‘Origins’ gallery at National Museum Cardiff.",
          "Gwrthrych offrwm unigryw o Ganol Oes yr Efydd, o siâl, alcam ac aur, y credir ei fod yn darlunio cwch; fe’i cafwyd yn ddarnau yn 1823 gan weithiwr yn cloddio draen mewn cae islaw Castell Caergwrle; fe’i rhoddwyd i’r amgueddfa yn 1912 a’i adfer yn Llundain gan staff yr Amgueddfa Brydeinig, â chŵyr gan mwyaf; pan aeth yr atgyweiriad hwnnw’n simsan fe’i datodwyd a chadwraethu’r fowlen o’r newydd ar gyfer oriel ‘Gwreiddiau’ Amgueddfa Genedlaethol Caerdydd."),
    url="https://web.archive.org/web/20120306041351/http://www.museumwales.ac.uk/en/1479/", lang="en")

CITES["g24-cadw-caergwrle"] = dict(short=("Cadw", "Cadw"), t="Castell Caergwrle",
    by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
    note=("Built between 1278 and 1282 by Dafydd ap Gruffudd, brother of Llywelyn ap Gruffudd, on lands given him by Edward I and taken from Powys, it was the last castle built by a native Welsh prince; it was Dafydd’s base for his attack on the English garrison at Hawarden in 1282, which began Edward’s second Welsh campaign; work went on under the Crown, but it was probably never finished, was abandoned after a fire and was in ruins by 1335; one of Cadw’s most recent guardianship sites, open all year.",
          "Fe’i codwyd rhwng 1278 ac 1282 gan Ddafydd ap Gruffudd, brawd Llywelyn ap Gruffudd, ar diroedd a roddwyd iddo gan Edward I ac a gymerwyd o Bowys, a hwn oedd y castell olaf a godwyd gan dywysog brodorol o Gymro; o’r fan hon yr ymosododd Dafydd ar warchodlu Seisnig Penarlâg yn 1282, a ddechreuodd ail ymgyrch Edward yng Nghymru; aeth y gwaith yn ei flaen dan y Goron, ond mae’n debyg na orffennwyd ef erioed; fe’i gadawyd wedi tân ac roedd yn adfail erbyn 1335; un o safleoedd gwarcheidiaeth diweddaraf Cadw, ar agor drwy’r flwyddyn."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-caergwrle")

CITES["g24-bbc-caergwrle"] = dict(short=("BBC North East Wales", "BBC Gogledd Ddwyrain Cymru"), t="Caergwrle Castle and the Bronze Age Caergwrle Bowl",
    by=("BBC North East Wales, 23 March 2010", "BBC Gogledd Ddwyrain Cymru, 23 Mawrth 2010"),
    note=("The castle ruins look far over Cheshire; it was a border fortification built by Dafydd ap Gruffudd (built 1278); when Edward I took it over in 1282 he planned a town around it, and 340 carpenters, 600 diggers and 30 masons were employed to start its refurbishment; in ruins by 1335; the Caergwrle bowl, of shale, tin and gold, was found in 1823 by a workman digging a drain in a field below the castle.",
          "Mae adfeilion y castell yn edrych ymhell dros Swydd Gaer; amddiffynfa ar y ffin a godwyd gan Ddafydd ap Gruffudd (1278) ydoedd; pan gymerodd Edward I ef yn 1282 cynlluniodd dref o’i gwmpas, a chyflogwyd 340 o seiri coed, 600 o gloddwyr a 30 o seiri maen i ddechrau ei adnewyddu; adfail erbyn 1335; cafwyd bowlen Caergwrle, o siâl, alcam ac aur, yn 1823 gan weithiwr yn cloddio draen mewn cae islaw’r castell."),
    url="http://news.bbc.co.uk/local/northeastwales/hi/people_and_places/history/newsid_8314000/8314174.stm", lang="en")

CITES["g24-cadw-names"] = dict(short=("Cadw monument names", "Enwau henebion Cadw"), t="Cadw monument names",
    by=("Cadw, Welsh Government, list published 13 October 2024", "Cadw, Llywodraeth Cymru, rhestr a gyhoeddwyd 13 Hydref 2024"),
    note=("The list of the names Cadw uses for its monuments in Welsh and in English: Castell Caergwrle and Castell Ewloe use the Welsh name in both languages, and Flint Castle is Castell y Fflint in Welsh.",
          "Y rhestr o’r enwau a ddefnyddia Cadw am ei henebion yn Gymraeg ac yn Saesneg: mae Castell Caergwrle a Chastell Ewloe yn defnyddio’r enw Cymraeg yn y ddwy iaith, a Chastell y Fflint yw enw Cymraeg Flint Castle."),
    url="https://www.gov.wales/cadw-monument-names-html")

CITES["g24-bbc-brymbo-fossil"] = dict(short=("BBC News", "BBC News"), t="Fossil forest found at steelworks",
    by=("BBC News, North East Wales, 17 March 2006", "BBC News, Gogledd Ddwyrain Cymru, 17 Mawrth 2006"),
    note=("Workers redeveloping the old Brymbo steelworks site near Wrexham uncovered a fossil forest thought to be 300 million years old, of the Carboniferous period, when Wales lay near the equator; the ‘trees’ were giant club mosses; 20 fossil trees had been uncovered so far, and the geologist Dr Jacqui Malpas called the site extraordinary.",
          "Datgelodd gweithwyr a oedd yn ailddatblygu hen safle gwaith dur Brymbo ger Wrecsam fforest ffosil y credir ei bod yn 300 miliwn oed, o’r cyfnod Carbonifferaidd, pan oedd Cymru ger y cyhydedd; cnwp-fwsoglau anferth oedd y ‘coed’; roedd 20 o goed ffosil wedi’u datgelu hyd hynny, a galwodd y daearegydd Dr Jacqui Malpas y safle yn rhyfeddol."),
    url="http://news.bbc.co.uk/2/hi/uk_news/wales/north_east/4816704.stm", lang="en")

CITES["g24-bbc-wilkinson"] = dict(short=("BBC History", "BBC History"), t="John Wilkinson (1728–1808)",
    by=("BBC History, Historic Figures", "BBC History, Historic Figures"),
    note=("In the early 1760s John Wilkinson and his brother William inherited their father’s ironworks at Bersham in north Wales and founded the New Bersham Company, and Bersham soon led the world in iron technology; John later worked with James Watt, Boulton & Watt making their customers buy parts from the Wilkinson foundry; in 1774–5 he invented a cannon-boring machine; he died in 1808 and was buried in an iron coffin.",
          "Ar ddechrau’r 1760au etifeddodd John Wilkinson a’i frawd William waith haearn eu tad ym Mers yng ngogledd Cymru a sefydlu’r New Bersham Company, a chyn hir Bers oedd ar y blaen drwy’r byd mewn technoleg haearn; yn ddiweddarach gweithiodd John gyda James Watt, a mynnai Boulton & Watt fod eu cwsmeriaid yn prynu rhannau o ffowndri Wilkinson; yn 1774–5 dyfeisiodd beiriant turio canonau; bu farw yn 1808 a’i gladdu mewn arch haearn."),
    url="https://www.bbc.co.uk/history/historic_figures/wilkinson_john.shtml", lang="en")

CITES["g24-bbc-brymbo-2018"] = dict(short=("BBC News", "BBC News"), t="Brymbo steelworks site among five £5.4m lottery projects",
    by=("BBC News, Wales, February 2018", "BBC News, Cymru, Chwefror 2018"),
    note=("Steel production stopped at the Brymbo site in 1990; Brymbo Heritage Trust received almost £1.1m from the Big Lottery Fund to turn the 1920s machine shop into a heritage and learning centre.",
          "Daeth cynhyrchu dur i ben ar safle Brymbo yn 1990; cafodd Ymddiriedolaeth Treftadaeth Brymbo bron £1.1m gan Gronfa’r Loteri Fawr i droi gweithdy peiriannau’r 1920au yn ganolfan dreftadaeth a dysgu."),
    url="https://www.bbc.co.uk/news/uk-wales-43057890", lang="en")

CITES["g24-lloyd-degannwy"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"), t="Chapter XI, §3: The Normans in North Wales (pp. 383, 388–391)",
    by=("John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, 2nd ed., Longmans, Green, 1912",
        "John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. II, 2il arg., Longmans, Green, 1912"),
    note=("Robert of Rhuddlan seized Rhos and Rhufoniog and built at Degannwy, on the site of an ancient British fortress, a new castle which was to be the starting-point of the conquest of Gwynedd (p. 383); on 3 July (1093) he was taking his midday sleep in the castle of Degannwy when Welsh ships were beached below the Great Orme, and he was slain on the shore (p. 391).",
          "Cipiodd Robert o Ruddlan Ros a Rhufoniog a chodi yn Negannwy, ar safle hen gaer Frythonig, gastell newydd a fyddai’n fan cychwyn goresgyn Gwynedd (t. 383); ar 3 Gorffennaf (1093) roedd yn cysgu ganol dydd yng nghastell Degannwy pan dynnwyd llongau Cymreig i’r lan islaw’r Gogarth, a lladdwyd ef ar y traeth (t. 391)."),
    url="https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt", lang="en")

COFLEIN_BY = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")

CITES["g24-coflein-stiwt"] = dict(short=("Coflein", "Coflein"), t="Rhos Miners' Institute; Stiwt Theatre (Plas Mwynwyr), Rhosllanerchrugog (NPRN 23393)",
    by=COFLEIN_BY,
    note=("Built 1924–26 to designs by John Owen of Wrexham and F. A. Roberts of Mold, in an inter-war Baroque style of red brick with pale freestone dressings, with a fine galleried auditorium; closed in 1977 but later reopened as a theatre.",
          "Fe’i codwyd yn 1924–26 ar gynllun John Owen o Wrecsam ac F. A. Roberts o’r Wyddgrug, mewn arddull Baróc rhwng y rhyfeloedd, o frics coch â cherrig nadd golau, gydag awditoriwm galerïog gwych; caeodd yn 1977 ond fe’i hailagorwyd wedyn yn theatr."),
    url="https://coflein.gov.uk/en/site/23393/", lang="en")

CITES["g24-coflein-rhos-chapels"] = dict(short=("Coflein", "Coflein"), t="Capel Mawr (NPRN 7866), Bethlehem or Capel Bychan (NPRN 12531) and Penuel (NPRN 7861), Rhosllanerchrugog",
    by=COFLEIN_BY,
    note=("Capel Mawr, the Calvinistic Methodist chapel in Brook Street, was built in 1770 and rebuilt in 1785 and 1876; Bethlehem, the Independent chapel known as Capel Bychan, was built in 1812; Penuel Baptist chapel was built in 1859, listed for the fine terracotta of its front.",
          "Codwyd Capel Mawr, capel y Methodistiaid Calfinaidd yn Stryd y Nant, yn 1770 a’i ailgodi yn 1785 ac 1876; codwyd Bethlehem, capel yr Annibynwyr a elwir Capel Bychan, yn 1812; codwyd capel Bedyddwyr Penuel yn 1859, ac fe’i rhestrwyd am derracota cain ei dalcen."),
    url="https://coflein.gov.uk/en/site/7866/", lang="en")

CITES["g24-chester-holt"] = dict(short=("University of Chester", "Prifysgol Caer"), t="Wrexham dig uncovers Roman settlement and rare thought-to-be early Medieval longhouse",
    by=("University of Chester news, 13 August 2024", "Newyddion Prifysgol Caer, 13 Awst 2024"),
    note=("A team from the University of Chester, Heneb (the Trust for Welsh Archaeology) and the Portable Antiquities Scheme dug near the Holt Roman tile and pottery works, the legionary tileworks, and found a Roman settlement, with a stamped legionary tile, and what is thought to be an early medieval longhouse, very rare in north-east Wales.",
          "Bu tîm o Brifysgol Caer, Heneb (Ymddiriedolaeth Archaeoleg Cymru) a’r Cynllun Henebion Cludadwy yn cloddio ger gwaith teils a chrochenwaith Rhufeinig Holt, gwaith teils y lleng, a chael anheddiad Rhufeinig, gyda theilsen leng wedi’i stampio, a’r hyn y credir ei fod yn dŷ hir o’r Oesoedd Canol cynnar, peth prin iawn yng ngogledd-ddwyrain Cymru."),
    url="https://www.chester.ac.uk/about/news/articles/wrexham-dig-uncovers-roman-settlement-and-rare-thought-to-be-early-medieval-longhouse/", lang="en")

CITES["g24-wrexhamcom-holtcastle"] = dict(short=("Wrexham.com", "Wrexham.com"), t="Holt Castle Re-opens After Four Year Restoration",
    by=("Wrexham.com, local news", "Wrexham.com, newyddion lleol"),
    note=("The castle was built by John de Warenne, earl of Surrey, from around 1282, to an unusual five-sided plan with five high round towers about a five-sided courtyard; after the Civil War it was systematically pulled down, first by Thomas Grosvenor, until little but the courtyard survives; Wrexham Heritage Service conserved it and reopened it to the public after four years’ work.",
          "Codwyd y castell gan John de Warenne, iarll Surrey, o tua 1282, ar gynllun pumochrog anarferol, â phum tŵr crwn uchel o gylch cwrt pumochrog; wedi’r Rhyfel Cartref fe’i tynnwyd i lawr yn drefnus, yn gyntaf gan Thomas Grosvenor, nes nad oes fawr ddim ond y cwrt ar ôl; bu Gwasanaeth Treftadaeth Wrecsam yn ei warchod a’i ailagor i’r cyhoedd ar ôl pedair blynedd o waith."),
    url="https://www.wrexham.com/news/holt-castle-re-opens-after-four-year-restoration-95901.html", lang="en")

CITES["g24-railengineer-hawarden"] = dict(short=("Rail Engineer", "Rail Engineer"), t="Hawarden Swing Bridge",
    by=("Rail Engineer magazine", "Cylchgrawn Rail Engineer"),
    note=("The Hawarden bridge opened in 1889 after two years’ building; its 85-metre opening span, designed by C. A. Hobson, let ships pass upriver to Chester and was then the largest such bridge in the UK, swinging through 90° in 40 seconds; it swung for the last time in 1960 and is now fixed.",
          "Agorwyd pont Penarlâg yn 1889 ar ôl dwy flynedd o adeiladu; roedd ei rhychwant agor 85 metr, a gynlluniwyd gan C. A. Hobson, yn gadael i longau fynd i fyny’r afon i Gaer, a hi oedd y bont fwyaf o’i bath yn y Deyrnas Unedig ar y pryd, yn troi 90° mewn 40 eiliad; trodd am y tro olaf yn 1960 ac mae bellach yn sefydlog."),
    url="https://www.railengineer.co.uk/hawarden-swing-bridge/", lang="en")

CITES["g24-dwb-catherall"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="CATHERALL, JONATHAN (1761-1833), industrialist and philanthropist",
    by=("Mary Gwyneth Lewis, Dictionary of Welsh Biography, National Library of Wales", "Mary Gwyneth Lewis, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Of Buckley, where his family had kept a pottery since the 17th century; he took over the business in 1792 and greatly extended it; he joined the Independents about 1785, helped found their causes at Bagillt, Holywell and Buckley, and in 1811 bought land and built a new chapel at his own expense; he was buried in the Independent chapel yard at Buckley in 1833.",
          "O Fwcle, lle bu crochendy gan ei deulu ers yr 17eg ganrif; cymerodd y busnes drosodd yn 1792 a’i ehangu’n fawr; ymunodd â’r Annibynwyr tua 1785, helpodd i sefydlu eu hachosion ym Magillt, Treffynnon a Bwcle, ac yn 1811 prynodd dir a chodi capel newydd ar ei gost ei hun; fe’i claddwyd ym mynwent capel yr Annibynwyr ym Mwcle yn 1833."),
    url="https://biography.wales/article/s-CATH-JON-1761", url_cy="https://bywgraffiadur.cymru/article/s-CATH-JON-1761")

CITES["g24-cpat-flint"] = dict(short=("Heneb (CPAT)", "Heneb (CPAT)"), t="Flint: the town before 1277",
    by=CPAT_BY,
    note=("The Roman lead-working settlement at Pentre Ffwrndan lay on the shores of the Dee estuary; the region became known to the Welsh as Perfeddwlad, ‘the middle country’, and the cantref in which Flint fell was Tegeingl; Owain Gwynedd took Perfeddwlad about 1150 and turned back Henry II’s forces in 1157, who were ambushed in the woods of Coed Ewloe, which stretched from Hawarden to Coleshill; Llywelyn ap Gruffudd won the territory back for Gwynedd in 1256.",
          "Safai anheddiad gweithio plwm Rhufeinig Pentre Ffwrndan ar lannau aber afon Dyfrdwy; daeth yr ardal yn adnabyddus i’r Cymry fel y Berfeddwlad, a’r cantref y safai’r Fflint ynddo oedd Tegeingl; cipiodd Owain Gwynedd y Berfeddwlad tua 1150 a throi’n ôl luoedd Harri II yn 1157, a ddaliwyd mewn cudd-ymosod yng nghoedwig Coed Ewloe, a ymestynnai o Benarlâg i Gwnsyllt; enillodd Llywelyn ap Gruffudd y diriogaeth yn ôl i Wynedd yn 1256."),
    url="https://heneb.org.uk/archive/cpat/ycom/flint/flipre.htm", lang="en")

CITES["g24-lewis-holywell"] = dict(short=("Samuel Lewis, 1849", "Samuel Lewis, 1849"), t="A Topographical Dictionary of Wales: Holywell",
    by=LEWIS_BY,
    note=("Holywell takes its Welsh name Trêffynnon, ‘the town of the well’, from one of the most powerful springs in the island, dedicated to St Winifred, to which pilgrims of every rank came from all parts of the kingdom; the last pilgrim of royal lineage to visit the shrine was James II; for many ages the stream served only to turn a corn-mill belonging to the abbey of Basingwerk, until in the 18th century cotton mills and copper mills were built on it, and the people of the parish worked chiefly in its coal and lead mines.",
          "Mae Treffynnon yn cael ei henw Cymraeg, ‘tref y ffynnon’, o un o’r ffynhonnau cryfaf yn yr ynys, a gysegrwyd i Wenfrewi, y deuai pererinion o bob gradd ati o bob rhan o’r deyrnas; y pererin olaf o waed brenhinol i ymweld â’r gysegrfa oedd Iago II; am oesoedd ni wnâi’r nant ddim ond troi melin ŷd yn perthyn i abaty Dinas Basing, nes codi melinau cotwm a melinau copr arni yn y 18fed ganrif, a gweithiai pobl y plwyf yn bennaf yn ei phyllau glo a’i mwyngloddiau plwm."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp430-440", lang="en")

CITES["g24-cpat-holywell"] = dict(short=("Heneb (CPAT)", "Heneb (CPAT)"), t="Holywell (Historic Settlement Survey, Flintshire)",
    by=CPAT_BY,
    note=("In the 7th century St Winefride (Gwenfrewi) is reputed to have been martyred and restored to life by St Beuno, her uncle, and a holy well marks the spot; the first recorded reference to her shrine as a place of pilgrimage is of 1115; Cadw calls the well chapel a nationally important late Perpendicular building and a major place of pilgrimage, the only shrine in Britain to have survived the Reformation; Basingwerk Abbey owned mills, among them a corn-mill in the Greenfield Valley; the Middle Ages saw lead mining spread on the plateau to the south.",
          "Yn y 7fed ganrif dywedir i Santes Gwenfrewi gael ei merthyru a’i hadfer yn fyw gan Sant Beuno, ei hewythr, a nodir y fan gan ffynnon sanctaidd; o 1115 y daw’r cyfeiriad cyntaf at ei chysegrfa fel cyrchfan pererinion; dywed Cadw fod capel y ffynnon yn adeilad Perpendicwlar diweddar o bwys cenedlaethol ac yn gyrchfan pererindod fawr, yr unig gysegrfa ym Mhrydain a oroesodd y Diwygiad; roedd melinau gan Abaty Dinas Basing, yn eu plith felin ŷd yn Nyffryn Maes-glas; yn yr Oesoedd Canol lledodd mwyngloddio plwm ar y llwyfandir i’r de."),
    url="https://heneb.org.uk/archive/cpat/ycom/flints/holywell.pdf", lang="en")

CITES["g24-cadw-stdeiniol"] = dict(short=("Cadw listed building 15025", "Adeilad rhestredig Cadw 15025"), t="St Deiniol's Library, Hawarden (listed building 15025, Grade I)",
    by=("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig"),
    note=("Founded by W. E. Gladstone in 1890 as a centre for Christian learning and study, with some 25,000 of his own books; after his death in 1898 the present library wing was built as part of the National Gladstone Memorial, designed by Douglas and Minshull of Chester and put up in 1899–1902, with a residential wing added in 1904–6; listed Grade I for its links with Gladstone.",
          "Fe’i sefydlwyd gan W. E. Gladstone yn 1890 yn ganolfan dysg Gristnogol ac astudio, gyda rhyw 25,000 o’i lyfrau ei hun; wedi ei farw yn 1898 codwyd adain bresennol y llyfrgell yn rhan o Gofeb Genedlaethol Gladstone, ar gynllun Douglas a Minshull o Gaer, yn 1899–1902, ac ychwanegwyd adain breswyl yn 1904–6; rhestredig Gradd I am ei chysylltiad â Gladstone."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=15025", lang="en")

CITES["g24-lewis-llangollen"] = dict(short=("Samuel Lewis, 1849", "Samuel Lewis, 1849"), t="A Topographical Dictionary of Wales: Llangollen",
    by=LEWIS_BY,
    note=("The name comes from the dedication of the church to an ancient British saint named Collen; the town lies in a deep and narrow valley watered by the Dee, below Castell Dinas Brân on its conical hill opposite; Madog ap Gruffudd Maelor, lord of Iâl, founded the abbey of Valle Crucis about 1200 in a dell nearby; the stone bridge over the Dee, of five pointed arches, was built in 1345 by John Trevor, Bishop of St Asaph, and was anciently counted one of the wonders of North Wales; the Ellesmere canal crosses the Dee on Telford’s aqueduct of Pontcysyllte, opened on 26 November 1805.",
          "Daw’r enw o gysegru’r eglwys i hen sant Brythonig o’r enw Collen; gorwedd y dref mewn dyffryn dwfn a chul a ddyfrheir gan afon Dyfrdwy, islaw Castell Dinas Brân ar ei fryn conigol gyferbyn; sefydlodd Madog ap Gruffudd Maelor, arglwydd Iâl, abaty Glyn y Groes tua 1200 mewn pant gerllaw; codwyd y bont garreg dros y Ddyfrdwy, o bum bwa pigfain, yn 1345 gan John Trefor, Esgob Llanelwy, ac fe’i cyfrifid gynt yn un o ryfeddodau Gogledd Cymru; croesa camlas Ellesmere y Ddyfrdwy ar draphont ddŵr Telford ym Mhontcysyllte, a agorwyd ar 26 Tachwedd 1805."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp36-47", lang="en")

CITES["g24-eisteddfod-places"] = dict(short=("National Eisteddfod", "Eisteddfod Genedlaethol"), t="Eisteddfod locations",
    by=("National Eisteddfod of Wales", "Eisteddfod Genedlaethol Cymru"),
    note=("The Eisteddfod’s own list of the places it has visited year by year, among them Corwen 1919, Mold 1923, 1991 and 2007, Wrexham 1888, 1912, 1933, 1977, 2011 and 2025, Denbigh 1882, 1939, 2001 and 2013, Ruthin (Vale of Clwyd) 1973, Rhos 1945 and 1961, Colwyn Bay 1910 and 1947, Llangollen 1908, Rhyl 1892, 1904, 1953 and 1985, and Flint 1969.",
          "Rhestr yr Eisteddfod ei hun o’r lleoedd y bu ynddynt flwyddyn wrth flwyddyn, yn eu plith Corwen 1919, yr Wyddgrug 1923, 1991 a 2007, Wrecsam 1888, 1912, 1933, 1977, 2011 a 2025, Dinbych 1882, 1939, 2001 a 2013, Rhuthun (Dyffryn Clwyd) 1973, Rhos 1945 ac 1961, Bae Colwyn 1910 ac 1947, Llangollen 1908, y Rhyl 1892, 1904, 1953 ac 1985, a’r Fflint 1969."),
    url="https://eisteddfod.wales/node/1428", lang="en")

CITES["g24-cpat-denbigh"] = dict(short=("Heneb (CPAT)", "Heneb (CPAT)"), t="Denbigh (Historic Settlement Survey, Denbighshire)",
    by=CPAT_BY,
    note=("The name is a compound of din and bych, ‘little fort’, first recorded as Dunbeig in 1211 and as Dinbych in 1269; the hilltop had probably been a llys of Dafydd ap Gruffydd, centre of the cantref of Rhufoniog; the castle and walled town were built by Henry de Lacy after Edward I created the lordship in 1282, and with Ruthin it controlled the Vale of Clwyd; the Welsh briefly retook the town in 1294; the Burgess Gate, the main entrance to the town, survives from the later 13th or 14th century; the Earl of Leicester’s church was begun in 1578 and abandoned after his death in 1588.",
          "Cyfuniad o din a bych, ‘caer fechan’, yw’r enw, a gofnodwyd gyntaf fel Dunbeig yn 1211 ac fel Dinbych yn 1269; llys i Ddafydd ap Gruffudd, canolfan cantref Rhufoniog, oedd ar ben y bryn yn ôl pob tebyg; codwyd y castell a’r dref furiog gan Henry de Lacy wedi i Edward I greu’r arglwyddiaeth yn 1282, a chyda Rhuthun rheolai Ddyffryn Clwyd; adfeddiannodd y Cymry’r dref am ysbaid yn 1294; mae Porth y Bwrdeisiaid, prif fynedfa’r dref, wedi goroesi o ddiwedd y 13eg neu’r 14eg ganrif; dechreuwyd eglwys Iarll Caerlŷr yn 1578 a’i gadael wedi ei farw yn 1588."),
    url="https://heneb.org.uk/archive/cpat/ycom/denbigh/denbigh.pdf", lang="en")

CITES["g24-cpat-ruthin"] = dict(short=("Heneb (CPAT)", "Heneb (CPAT)"), t="Ruthin (Historic Settlement Survey, Denbighshire)",
    by=CPAT_BY,
    note=("Dyffryn Clwyd came under Edward I’s control in 1277 and building of Ruthin Castle began at once; the town was returned almost at once to Dafydd, brother of Llywelyn ap Gruffudd, but after the rising of 1282 Dyffryn Clwyd was given to Reginald de Grey, who carried on the castle and laid out the town; St Peter’s Square was the market place from 1295; Glyndŵr sacked the town in 1400; the timber-framed court house in the square is traditionally dated 1401, but its timbers were felled in 1421; the county gaol was built in 1775; Nantclwyd House is a large timber-framed house of several phases, its garden walls perhaps as old as the castle; Maen Huail, a rough flat block of limestone, stands on the west side of the square.",
          "Daeth Dyffryn Clwyd dan reolaeth Edward I yn 1277 a dechreuwyd codi Castell Rhuthun ar unwaith; rhoddwyd y dref yn ôl bron ar unwaith i Ddafydd, brawd Llywelyn ap Gruffudd, ond wedi gwrthryfel 1282 rhoddwyd Dyffryn Clwyd i Reginald de Grey, a aeth ymlaen â’r castell a gosod y dref; Sgwâr San Pedr oedd y farchnadfa o 1295; anrheithiodd Glyndŵr y dref yn 1400; dywed traddodiad mai o 1401 y mae’r llys barn ffrâm bren ar y sgwâr, ond cwympwyd ei goed yn 1421; codwyd carchar y sir yn 1775; mae Nantclwyd y Dre yn dŷ ffrâm bren mawr o sawl cyfnod, a muriau ei ardd efallai cyn hyned â’r castell; saif Maen Huail, talp garw gwastad o galchfaen, ar ochr orllewinol y sgwâr."),
    url="https://heneb.org.uk/archive/cpat/ycom/denbigh/ruthin.pdf", lang="en")

CITES["g24-lewis-ruthin"] = dict(short=("Samuel Lewis, 1849", "Samuel Lewis, 1849"), t="A Topographical Dictionary of Wales: Ruthin",
    by=LEWIS_BY,
    note=("The castle, from the colour of its stone, was called Rhûdd-ddin, ‘the red or brown fortress’, from which the town took its name, or rather from the red sandstone of the parish; the lordship passed to Reginald de Grey; in 1400 Owain Glyndŵr made a sudden attack on the town during its fair.",
          "Galwyd y castell, oherwydd lliw ei gerrig, yn Rhudd-ddin, ‘y gaer goch neu frown’, ac oddi wrtho y cafodd y dref ei henw, neu yn hytrach o’r tywodfaen coch sydd drwy’r plwyf; aeth yr arglwyddiaeth i Reginald de Grey; yn 1400 ymosododd Owain Glyndŵr yn ddirybudd ar y dref yn ystod ei ffair."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp356-368", lang="en")

CITES["g24-cpat-corwen"] = dict(short=("Heneb (CPAT)", "Heneb (CPAT)"), t="Historic Settlement Survey – Denbighshire: Corwen",
    by=CPAT_BY,
    note=("Corwen sits beneath the crags of Creigiau Llangar in the Dee valley; it seems to have grown up round an early medieval ‘mother church’ that controlled the commote of Edeyrnion, still an important church centre with sixteen clerics in the mid-13th century; the name appears as Cornain in 1206 and as Corwen from 1443, perhaps côr and maen, ‘sanctuary stone’; the church of the 6th-century saints Mael and Sulien is first named in 1220 and its fabric may be of the 12th or 13th century, with a 12th-century font, a 14th-century priest’s effigy and early medieval carved stones; a monolith, which Samuel Lewis called Carreg i Big yn y fach rewllyd, is built into the porch wall, presumed a prehistoric standing stone, and tradition says it decided where the church would stand; the six almshouses called the College were founded in 1750; the town was in Merionethshire until 1974 and joined Denbighshire in 1996.",
          "Saif Corwen dan glogwyni Creigiau Llangar yn nyffryn Dyfrdwy; ymddengys iddi dyfu o gwmpas ‘mam-eglwys’ o’r Oesoedd Canol cynnar a reolai gwmwd Edeirnion, ac roedd yn ganolfan eglwysig bwysig gydag un ar bymtheg o glerigwyr yng nghanol y 13eg ganrif; ceir yr enw fel Cornain yn 1206 ac fel Corwen o 1443, efallai côr a maen, ‘maen y noddfa’; enwir eglwys y seintiau Mael a Sulien o’r 6ed ganrif gyntaf yn 1220, ac efallai fod ei hadeiladwaith o’r 12fed neu’r 13eg ganrif, gyda bedyddfaen o’r 12fed ganrif, delw offeiriad o’r 14eg ganrif a meini cerfiedig o’r Oesoedd Canol cynnar; mae maen hir, a alwodd Samuel Lewis yn Garreg i Big yn y fach rewllyd, wedi’i osod ym mur y cyntedd, maen hir cynhanesyddol mae’n debyg, ac yn ôl traddodiad ef a benderfynodd ble y safai’r eglwys; sefydlwyd y chwe elusendy a elwir y Coleg yn 1750; roedd y dref yn sir Feirionnydd hyd 1974 ac ymunodd â sir Ddinbych yn 1996."),
    url="https://heneb.org.uk/archive/cpat/ycom/denbigh/corwen.pdf", lang="en")

CITES["g24-lewis-mold"] = dict(short=("Samuel Lewis, 1849", "Samuel Lewis, 1849"), t="A Topographical Dictionary of Wales: Mold",
    by=LEWIS_BY,
    note=("Mold: the Welsh name Y Wyddgrûg is said to mean ‘a lofty and conspicuous hill’, from the Bailey Hill on the north-west side of the town, and the Norman name Montault is thought to have given ‘Mold’; at Maes Garmon, ‘the field of Germanus’, within a mile of the town, Bishops Germanus and Lupus led the newly baptized people against the pagan Saxons and Picts, who fled at the shout of ‘Alleluiah’, the ‘Victoria Alleluiatica’, marked by a pillar of 1730; though Flint is the county town, the assizes are held at Mold, in a handsome new shire hall; a tumulus near the town held a gold corselet, thought unique, bought for £90 by the trustees of the British Museum; Wilson, the celebrated landscape painter, was buried in the churchyard near the north door of the church.",
          "Yr Wyddgrug: dywedir bod yr enw Cymraeg yn golygu ‘bryn uchel ac amlwg’, o Fryn y Beili ar ochr ogledd-orllewinol y dref, a thybir mai’r enw Normanaidd Montault a roddodd ‘Mold’; ym Maes Garmon, o fewn milltir i’r dref, arweiniodd yr Esgobion Garmon a Lupus y bobl newydd eu bedyddio yn erbyn y Sacsoniaid a’r Pictiaid paganaidd, a ffodd rhag y floedd ‘Alleluiah’, y ‘Victoria Alleluiatica’, a gofir gan golofn o 1730; er mai’r Fflint yw tref y sir, cynhelir y brawdlys yn yr Wyddgrug, mewn neuadd sir hardd newydd; roedd mewn tomen gladdu ger y dref ‘gorsled’ aur, unigryw yn ôl y sôn, a brynwyd am £90 gan ymddiriedolwyr yr Amgueddfa Brydeinig; claddwyd Wilson, yr arlunydd tirluniau enwog, yn y fynwent ger drws gogleddol yr eglwys."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp213-223", lang="en")

CITES["g24-cpat-mold"] = dict(short=("Heneb (CPAT)", "Heneb (CPAT)"), t="Historic Settlement Survey – Flintshire: Mold",
    by=CPAT_BY,
    note=("The circular churchyard suggests an early medieval church; Bede’s ‘Alleluia Victory’ of AD 429, when native forces led by Bishop Germanus drove back the Saxons, may have been in the neighbourhood of Mold; Sir John Lloyd translated Yr Wyddgrug as ‘the burial mound’, while more recent authorities suggest ‘high hill’ or ‘prominent mound’; the Montalts built the earthwork castle, probably in the earlier 12th century, and it is first mentioned in 1146, when Owain Gwynedd captured it; the lords of Moldsdale laid out a town below their castle; Mold is the county town of Flintshire in that the council’s headquarters lie at its edge; the Quarter Sessions came here in 1769, the county hall in 1833 and the county gaol in 1871; St Mary’s church is a fine late Perpendicular rebuilding.",
          "Mae’r fynwent gron yn awgrymu eglwys o’r Oesoedd Canol cynnar; efallai mai yng nghyffiniau’r Wyddgrug y bu ‘Buddugoliaeth Haleliwia’ Beda yn 429 OC, pan yrrodd lluoedd brodorol dan yr Esgob Garmon y Sacsoniaid yn eu hôl; cyfieithodd Syr John Lloyd Yr Wyddgrug fel ‘y twmpath claddu’, ond awgryma awdurdodau mwy diweddar ‘bryn uchel’ neu ‘dwmpath amlwg’; codwyd y castell pridd gan y Montaltiaid, yn gynnar yn y 12fed ganrif mae’n debyg, ac fe’i crybwyllir gyntaf yn 1146, pan gipiodd Owain Gwynedd ef; gosododd arglwyddi Ystrad Alun dref islaw eu castell; yr Wyddgrug yw tref sirol Sir y Fflint gan fod pencadlys y cyngor ar ei chyrion; daeth y Sesiwn Chwarter yma yn 1769, neuadd y sir yn 1833 a charchar y sir yn 1871; mae eglwys y Santes Fair yn ailadeiladwaith Perpendicwlar diweddar cain."),
    url="https://heneb.org.uk/archive/cpat/ycom/flints/mold.pdf", lang="en")
