"""Proper sources replacing the old Wikipedia chips (Ifan, 17 Nov 2026), group g06: src/village_rich_mid.py."""
CITES = {}

_CADW = ("Cadw", "Cadw")
_CADW_BY = ("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru")
_LB_BY = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_COF = ("Coflein", "Coflein")
_COF_BY = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein")
_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")


def _dwb(author):
    return (f"{author}, Dictionary of Welsh Biography, National Library of Wales", f"{author}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")


# ---------- Abermule: Dolforwyn ----------
CITES["g06-cadw-dolforwyn"] = dict(short=_CADW, t="Castell Dolforwyn", by=_CADW_BY,
    note=("Cadw’s page on the castle: built by Llywelyn ap Gruffydd in 1273 on a hill above the Severn valley; when Edward I heard of it he wrote to forbid the building, and Llywelyn answered that he did not need the king’s permission to build on his own land; Roger Mortimer took the castle in 1277 after a two-week siege; it was abandoned in the 14th century; open all year, in Cadw’s care.",
          "Tudalen Cadw am y castell: codwyd gan Lywelyn ap Gruffudd yn 1273 ar fryn uwchben dyffryn Hafren; pan glywodd Edward I amdano ysgrifennodd i wahardd y gwaith, ac atebodd Llywelyn nad oedd angen caniatâd y brenin arno i godi ar ei dir ei hun; cipiodd Roger Mortimer y castell yn 1277 ar ôl gwarchae pythefnos; fe’i gadawyd yn y 14g; ar agor drwy’r flwyddyn, yng ngofal Cadw."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-dolforwyn", lang="en")
CITES["g06-cadw-lb-dolforwyn"] = dict(short=_CADW, t="Dolforwyn Castle (listed building 7550, Grade I)", by=_LB_BY,
    note=("The castle stands on a sharp ridge above the Severn valley, roughly rectangular, with a rectangular keep at the west end and a round tower at the east; its stone was quarried on the site; earthworks of the medieval town lie on the flat land beyond; the keep was probably built by Llywelyn ap Gruffudd in 1273–77; Roger Mortimer took it in 1277, the king held it in 1321–22 and its contents were inventoried, and by 1398 it was ruinous; excavated by Lawrence Butler from 1981; listed Grade I as an important Welsh princes’ castle.",
          "Saif y castell ar grib serth uwchben dyffryn Hafren, bron yn betryal, gyda gorthwr petryal yn y pen gorllewinol a thŵr crwn yn y dwyrain; cloddiwyd ei gerrig yn y fan a’r lle; mae olion y dref ganoloesol ar y tir gwastad y tu hwnt; codwyd y gorthwr gan Lywelyn ap Gruffudd, mae’n debyg, yn 1273–77; cipiodd Roger Mortimer ef yn 1277, roedd yn nwylo’r brenin yn 1321–22 pan restrwyd ei gynnwys, ac erbyn 1398 roedd yn adfail; cloddiwyd gan Lawrence Butler o 1981; rhestredig Gradd I fel castell pwysig gan dywysogion Cymru."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=7550", lang="en")

# ---------- Tregynon: Gregynog ----------
CITES["g06-nct-tregynon"] = dict(short=("National Churches Trust", "National Churches Trust"), t="Tregynon St Cynon",
    by=("National Churches Trust, from information provided by the church", "National Churches Trust, o wybodaeth gan yr eglwys"),
    note=("St Cynon’s stands on the hill above Tregynon; there may have been a place of worship here for 1,500 years, but nothing survives of the first church except its dedication and its raised, round churchyard; after the Reformation the right to appoint its clergy passed to the lords of the manor at Gregynog, the Blayney family, and Arthur Blayney, the last of the Blayney squires (died 1795), remodelled the church; it keeps its exposed 15th-century roof beams and was restored in 1893–94.",
          "Saif eglwys Sant Cynon ar y bryn uwchben Tregynon; efallai bod addoldy yma ers 1,500 o flynyddoedd, ond nid oes dim o’r eglwys gyntaf ar ôl ond ei chysegriad a’i mynwent gron, uchel; wedi’r Diwygiad aeth yr hawl i benodi ei chlerigwyr i arglwyddi’r faenor yng Ngregynog, teulu Blayney, ac ailwampiodd Arthur Blayney, yr olaf o sgweieriaid y teulu (bu farw 1795), yr eglwys; mae’n cadw trawstiau to o’r 15g ac fe’i hadferwyd yn 1893–94."),
    url="https://www.nationalchurchestrust.org/church/st-cynon-tregynon", lang="en")
CITES["g06-cadw-pg-gregynog"] = dict(short=_CADW, t="Gregynog (Registered Historic Park and Garden PGW(Po)33(POW), Grade I)",
    by=("Cadw, Register of Parks and Gardens of Special Historic Interest in Wales", "Cadw, Cofrestr Parciau a Gerddi o Ddiddordeb Hanesyddol Arbennig yng Nghymru"),
    note=("Registered at Grade I as one of the most important parks and gardens in Powys, dating from at least 1500, with part of the ancient Great Wood of Tregynon; the first great improvements came under Arthur Blayney in the late 18th century, who had William Emes propose changes in 1774; in 1920 Gregynog became the home of the artistic patrons Gwendoline and Margaret Davies; in 1972 the University of Wales commissioned Dame Sylvia Crowe to report on the gardens.",
          "Cofrestrwyd ar Radd I fel un o barciau a gerddi pwysicaf Powys, yn dyddio o 1500 o leiaf, gyda rhan o hen Goed Mawr Tregynon; daeth y gwelliannau mawr cyntaf dan Arthur Blayney ddiwedd y 18g, a gomisiynodd William Emes i gynnig newidiadau yn 1774; yn 1920 daeth Gregynog yn gartref i’r noddwyr celf Gwendoline a Margaret Davies; yn 1972 comisiynodd Prifysgol Cymru y Fonesig Sylvia Crowe i adrodd ar y gerddi."),
    url="https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=347", lang="en")

# ---------- Meifod ----------
CITES["g06-castlewales-mathrafal"] = dict(short=("Castles of Wales", "Castles of Wales"), t="Mathrafal Castle",
    by=("Daniel Mersey, with Mike Salter (1991), The Castles of Wales website, ed. Jeffrey L. Thomas", "Daniel Mersey, gyda Mike Salter (1991), gwefan The Castles of Wales, gol. Jeffrey L. Thomas"),
    note=("Mathrafal, 6 miles west-north-west of Welshpool, was an original capital of the rulers of Powys, ranked with Aberffraw and Dinefwr as one of the three royal seats of Wales; its ramparts and ditches, enclosing a square of about 100 m beside the west bank of the Banwy, may be of the 10th or 11th century; the motte was built about 1170 or 1212, and in 1212, when Llywelyn ab Iorwerth and the princes besieged it, King John burned the castle himself (Brut y Tywysogion).",
          "Roedd Mathrafal, 6 milltir i’r gorllewin-ogledd-orllewin o’r Trallwng, yn un o brif lysoedd gwreiddiol rheolwyr Powys, wedi’i rhestru gydag Aberffraw a Dinefwr yn un o dri llys brenhinol Cymru; gall ei rhagfuriau a’i ffosydd, sy’n amgáu sgwâr o tua 100 m ar lan orllewinol Banw, fod o’r 10g neu’r 11g; codwyd y domen tua 1170 neu 1212, ac yn 1212, pan oedd Llywelyn ab Iorwerth a’r tywysogion yn gwarchae arno, llosgodd y Brenin John y castell ei hun (Brut y Tywysogion)."),
    url="https://www.castlewales.com/mathrafl.html", lang="en")

# ---------- Llanfihangel-yng-Ngwynfa: Ann Griffiths ----------
CITES["g06-cardiff-ann-home"] = dict(short=("Cardiff University", "Prifysgol Caerdydd"), t="Ann Griffiths (1776–1805): Gwefan Ddigidol Ann Griffiths Digital Website",
    by=("ed. E. Wyn James, Cardiff University, 2003–05", "gol. E. Wyn James, Prifysgol Caerdydd, 2003–05"),
    note=("The university’s Ann Griffiths website opens with what writers have said of her: Saunders Lewis, ‘Un o glasuron mawr ein llenyddiaeth’ (one of the great classics of our literature); Tony Conran, ‘The greatest of Welsh women poets’; A. M. Allchin, ‘A central figure in the Christian tradition of vision and song’.",
          "Mae gwefan y brifysgol am Ann Griffiths yn agor â’r hyn a ddywedodd awduron amdani: Saunders Lewis, ‘Un o glasuron mawr ein llenyddiaeth’; Tony Conran, ‘The greatest of Welsh women poets’; A. M. Allchin, ‘A central figure in the Christian tradition of vision and song’."),
    url="https://www.anngriffiths.cardiff.ac.uk/")
CITES["g06-cardiff-ann"] = dict(short=("Cardiff University", "Prifysgol Caerdydd"), t="Introduction to the life and work of Ann Griffiths",
    by=("E. Wyn James, Ann Griffiths Digital Website, Cardiff University", "E. Wyn James, Gwefan Ddigidol Ann Griffiths, Prifysgol Caerdydd"),
    note=("Ann Griffiths, a tenant farmer’s daughter, was born Ann Thomas in the spring of 1776 at Dolwar Fach in the parish of Llanfihangel-yng-Ngwynfa and christened in its church on 21 April 1776; she lived all her short life in the same farmhouse and was buried at the parish church, where she had been christened and married; she died in August 1805 aged 29, leaving just over 70 stanzas; an English translation of one of her hymns was included in the service of enthronement of Rowan Williams as Archbishop of Canterbury in February 2003.",
          "Ganed Ann Griffiths, merch i ffermwr tenant, yn Ann Thomas yng ngwanwyn 1776 yn Nolwar Fach ym mhlwyf Llanfihangel-yng-Ngwynfa a’i bedyddio yn yr eglwys ar 21 Ebrill 1776; bu fyw ar hyd ei hoes fer yn yr un ffermdy ac fe’i claddwyd yn eglwys y plwyf, lle y’i bedyddiwyd ac y’i priodwyd; bu farw ym mis Awst 1805 yn 29 oed, gan adael ychydig dros 70 o benillion; roedd cyfieithiad Saesneg o un o’i hemynau yng ngwasanaeth gorseddu Rowan Williams yn Archesgob Caergaint ym mis Chwefror 2003."),
    url="https://www.anngriffiths.cardiff.ac.uk/introduction.html", lang="en")
CITES["g06-bbc-anng"] = dict(short=("BBC News", "BBC News"), t="Cwm Rhondda: Sale of church where writer is buried postponed",
    by=("Georgia Ferda, BBC News, 9 April 2024", "Georgia Ferda, BBC News, 9 Ebrill 2024"),
    note=("Ann Griffiths, whose words were used in the Welsh-language hymn Cwm Rhondda, is buried at St Michael’s Church in Llanfihangel-yng-Ngwynfa, where she was baptised, married and buried; the Church in Wales postponed its sale for a year after more than 1,000 people signed a petition.",
          "Mae Ann Griffiths, y defnyddiwyd ei geiriau yn yr emyn Cymraeg Cwm Rhondda, wedi’i chladdu yn eglwys Sant Mihangel, Llanfihangel-yng-Ngwynfa, lle y’i bedyddiwyd, y’i priodwyd ac y’i claddwyd; gohiriodd yr Eglwys yng Nghymru werthu’r eglwys am flwyddyn wedi i fwy na 1,000 o bobl lofnodi deiseb."),
    url="https://www.bbc.co.uk/news/articles/c1rv70795ego", lang="en")

# ---------- Borth ----------
CITES["g06-bbc-borth"] = dict(short=("BBC News", "BBC News"), t="Storm Hannah uncovers Borth ‘sunken’ underwater forest",
    by=("BBC News", "BBC News"),
    note=("Storm Hannah uncovered a prehistoric forest, buried under water and sand more than 4,500 years ago, between Ynyslas and Borth; the trees are preserved in the local peat and shown by low tides and high winds; the forest is linked with Cantre’r Gwaelod, the Sunken Hundred, said to have been fertile land protected by floodgates, reaching some 20 miles west into what is now Cardigan Bay.",
          "Dinoethodd Storm Hannah goedwig gynhanesyddol, a gladdwyd dan ddŵr a thywod fwy na 4,500 o flynyddoedd yn ôl, rhwng Ynys-las a’r Borth; cedwir y coed yn y mawn lleol a daw’r llanw isel a’r gwyntoedd cryfion â nhw i’r golwg; cysylltir y goedwig â Chantre’r Gwaelod, y tir ffrwythlon a warchodid gan lifddorau, a ymestynnai tua 20 milltir i’r gorllewin i’r hyn sy’n Fae Ceredigion heddiw."),
    url="https://www.bbc.co.uk/news/uk-wales-48407795", lang="en")

# ---------- Llanddewi Brefi ----------
CITES["g06-lewis-brefi"] = dict(short=("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary"), t="Llandewy-Brevi (Llan-Ddewi-Brefi)",
    by=("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online", "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online"),
    note=("The parish takes its name from the dedication of its church to St David; here a synod of the church, dated by Lewis to 519, met against the Pelagian heresy, presided over by David, to whom Dubricius (Dyfrig), archbishop of Caerleon, who was at the meeting, resigned his see before withdrawing to Bardsey; the church stands on a rise said to be the spot where David stood to preach; Bishop Thomas Beck founded a college here in 1187.",
          "Mae’r plwyf yn cael ei enw o gysegru’r eglwys i Ddewi Sant; yma cyfarfu synod o’r eglwys, a ddyddiwyd gan Lewis i 519, yn erbyn heresi Pelagius, dan lywyddiaeth Dewi, ac iddo ef y rhoddodd Dyfrig, archesgob Caerllion, a oedd yn y cyfarfod, ei esgobaeth cyn cilio i Ynys Enlli; saif yr eglwys ar godiad tir y dywedir mai yno y safodd Dewi i bregethu; sefydlodd yr Esgob Thomas Beck goleg yma yn 1187."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp524-536", lang="en")
CITES["g06-heneb-bremia"] = dict(short=("Heneb HER", "Cofnod Heneb"), t="Llanio (Bremia); Loventium (PRN 5998)",
    by=("Heneb Historic Environment Record (Dyfed)", "Cofnod Amgylchedd Hanesyddol Heneb (Dyfed)"),
    note=("The site of a Roman auxiliary fort at Llanio, possibly the ‘Bremia’ of the Ravenna Cosmography, a scheduled monument; aerial photographs show its ditches and streets, and excavation has shown a fort of about AD 75, later reduced, and a fortlet of perhaps AD 100–120.",
          "Safle caer gynorthwyol Rufeinig yn Llanio, efallai ‘Bremia’ Cosmograffi Ravenna, heneb gofrestredig; dengys awyrluniau ei ffosydd a’i strydoedd, a dangosodd cloddio gaer o tua 75 OC, a leihawyd yn ddiweddarach, a chaerfa o tua 100–120 OC efallai."),
    url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=DAT5998", lang="en")
CITES["g06-dwb-gwynfardd"] = dict(short=_DWB, t="GWYNFARDD BRYCHEINIOG (fl. c. 1180), un o’r Gogynfeirdd",
    by=_dwb("John Ellis Caerwyn Williams"),
    note=("Only two poems of his survive, ‘Canu y Dewi’ and ‘Awdyl yr Arglwydd Rys’, in the Hendregadredd manuscript; his poem to Dewi Sant was probably prompted, like Rhygyfarch’s Life of Dewi, by the fight for the rights of St Davids, and it holds material not found in the Life.",
          "Dim ond dwy gerdd o’i waith a gadwyd, ‘Canu y Dewi’ ac ‘Awdyl yr Arglwydd Rys’, yn Llawysgrif Hendregadredd; mae’n debyg mai’r frwydr dros hawliau Tyddewi a symbylodd ei gân i Ddewi Sant, fel Buchedd Dewi gan Rygyfarch, ac mae ynddi ddeunydd nas ceir yn y Fuchedd."),
    url="https://bywgraffiadur.cymru/article/c-GWYN-BRY-1180")

# ---------- Pontrhydfendigaid: Strata Florida ----------
CITES["g06-cadw-strata"] = dict(short=_CADW, t="Strata Florida Abbey", by=_CADW_BY,
    note=("Cadw’s page: the Cistercian abbey of Strata Florida, ‘Vale of Flowers’, has stood beside the Teifi since 1184; it soon became the most famous church in Wales after St Davids; its best-preserved feature is the richly decorated west doorway; it is the resting place of generations of medieval Welsh princes; the poet Dafydd ap Gwilym is said to be buried under a yew in the churchyard, and there is a memorial to him in the north transept.",
          "Tudalen Cadw: mae abaty Sistersaidd Ystrad Fflur wedi sefyll ar lan Teifi ers 1184; buan y daeth yn eglwys enwocaf Cymru ar ôl Tyddewi; ei nodwedd orau yw drws gorllewinol cyfoethog ei addurn; yma y gorwedd cenedlaethau o dywysogion Cymru’r Oesoedd Canol; dywedir bod y bardd Dafydd ap Gwilym wedi’i gladdu dan ywen yn y fynwent, ac mae cofeb iddo yn y transept gogleddol."),
    url="https://cadw.gov.wales/visit/places-to-visit/strata-florida-abbey?lang=en", lang="en")
CITES["g06-cadw-lb-strata"] = dict(short=_CADW, t="Strata Florida Abbey (listed building 9913)", by=_LB_BY,
    note=("The remains of the Cistercian abbey, about 0.9 miles east of Pontrhydfendigaid; first founded with monks from Whitland in 1164 by Robert Fitz Stephen, it was seen as a foundation of the Lord Rhys, who confirmed his grants in a charter of 1184; in the 13th century it became the burial place of his heirs and of the poet Dafydd ap Gwilym; in 1238 Llywelyn the Great summoned the Welsh magnates here to swear loyalty to his son Dafydd, and the abbey was probably the scriptorium of the royal annals.",
          "Olion yr abaty Sistersaidd, tua 0.9 milltir i’r dwyrain o Bontrhydfendigaid; fe’i sefydlwyd gyntaf gyda mynaich o Hendy-gwyn yn 1164 gan Robert Fitz Stephen, ond fe’i gwelid fel sefydliad yr Arglwydd Rhys, a gadarnhaodd ei roddion mewn siarter yn 1184; yn y 13g daeth yn fan claddu i’w etifeddion ac i’r bardd Dafydd ap Gwilym; yn 1238 galwodd Llywelyn Fawr wŷr mawr Cymru yma i dyngu teyrngarwch i’w fab Dafydd, ac mae’n debyg mai yma yr ysgrifennwyd y croniclau brenhinol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=9913", lang="en")
CITES["g06-dhi-strata"] = dict(short=("Cistercian Abbeys", "Abatai Sistersaidd"), t="Cistercian Abbeys: Strata Florida",
    by=("Cistercian Abbeys, Digital Humanities Institute (dhi.ac.uk)", "Cistercian Abbeys, Digital Humanities Institute (dhi.ac.uk)"),
    note=("Founded in 1164 by Robert fitz Stephen on the banks of the River Fflur, with monks from Whitland; the next year the Lord Rhys overran his lands and took the abbey under his patronage; the community later moved two miles north-east, and building was well under way by 1184, when Rhys’s charter said he had ‘begun to build the venerable abbey entitled Stratflur’; in 1238 Llywelyn the Great called the native princes of Wales here to swear allegiance to his son Dafydd; the national annals of Wales, Brut y Tywysogion, were written here; Dafydd ap Gwilym was buried here.",
          "Sefydlwyd yn 1164 gan Robert fitz Stephen ar lan Afon Fflur, gyda mynaich o Hendy-gwyn; y flwyddyn wedyn goresgynnodd yr Arglwydd Rhys ei diroedd a chymryd yr abaty dan ei nawdd; symudodd y gymuned yn ddiweddarach ddwy filltir i’r gogledd-ddwyrain, ac roedd yr adeiladu ar y gweill erbyn 1184, pan ddywedai siarter Rhys ei fod wedi ‘dechrau adeiladu’r abaty hybarch a elwir Stratflur’; yn 1238 galwodd Llywelyn Fawr dywysogion Cymru yma i dyngu llw i’w fab Dafydd; yma yr ysgrifennwyd Brut y Tywysogion; claddwyd Dafydd ap Gwilym yma."),
    url="https://www.dhi.ac.uk/cistercians/abbeys/strata_florida.php", lang="en")

# ---------- Llangrannog: Cranogwen ----------
CITES["g06-bbc-cran2018"] = dict(short=("BBC News", "BBC News"), t="Hidden Heroine: Could Cranogwen win statue?",
    by=("Carolyn Hitt, BBC News", "Carolyn Hitt, BBC News"),
    note=("Cranogwen persuaded her sea-captain father to take her on board ship, worked for two years as a sailor on cargo ships between Wales and France, furthered her nautical education in London and Liverpool and gained her master mariner’s certificate; back in west Wales she became a head teacher at 21 and taught navigation and seamanship to local young men; in 1865 she was the first woman to win a poetry prize at the National Eisteddfod, beating Islwyn and Ceiriog; she edited Y Frythones, and in 1901 founded Undeb Dirwestol Merched y De.",
          "Perswadiodd Cranogwen ei thad, capten llong, i’w chymryd ar fwrdd ei long, gweithiodd am ddwy flynedd yn forwr ar longau cargo rhwng Cymru a Ffrainc, aeth ymlaen â’i haddysg forwrol yn Llundain a Lerpwl ac enillodd ei thystysgrif meistr morwr; yn ôl yng ngorllewin Cymru daeth yn brifathrawes yn 21 oed a dysgodd forwriaeth i ddynion ifanc lleol; yn 1865 hi oedd y fenyw gyntaf i ennill gwobr farddoniaeth yn yr Eisteddfod Genedlaethol, gan guro Islwyn a Cheiriog; golygodd Y Frythones, ac yn 1901 sefydlodd Undeb Dirwestol Merched y De."),
    url="https://www.bbc.co.uk/news/uk-wales-46508397", lang="en")
CITES["g06-bbc-cran2023"] = dict(short=("BBC News", "BBC News"), t="Swashbuckling poet Cranogwen is third woman in Wales to get statue",
    by=("BBC News", "BBC News"),
    note=("A statue of Cranogwen by the sculptor Sebastien Boyesen was unveiled in Llangrannog, only the third sculpture in Wales of a real woman, part of Monumental Welsh Women’s plan for five statues of Welsh women in five years; more than £75,000 was raised to pay for it.",
          "Dadorchuddiwyd cerflun o Cranogwen gan y cerflunydd Sebastien Boyesen yn Llangrannog, dim ond y trydydd cerflun yng Nghymru o fenyw go iawn, yn rhan o gynllun Monumental Welsh Women i godi pum cerflun o fenywod Cymru mewn pum mlynedd; codwyd mwy na £75,000 i dalu amdano."),
    url="https://www.bbc.co.uk/news/uk-wales-65867326", lang="en")
CITES["g06-citypop-llangrannog"] = dict(short=("Census (ONS)", "Cyfrifiad (SYG)"), t="Llangrannog (Community): population statistics",
    by=("City Population, from UK Office for National Statistics census figures", "City Population, o ffigurau cyfrifiad y Swyddfa Ystadegau Gwladol"),
    note=("Llangrannog community: 796 people at the 2001 census, 775 in 2011 and 703 in 2021.",
          "Cymuned Llangrannog: 796 o bobl yng nghyfrifiad 2001, 775 yn 2011 a 703 yn 2021."),
    url="https://www.citypopulation.de/en/uk/wales/admin/ceredigion/W04000382__llangrannog/", lang="en")

# ---------- Pencader ----------
CITES["g06-castlewales-pencader"] = dict(short=("Castles of Wales", "Castles of Wales"), t="Pencader Castle",
    by=("Adrian Pettifer, Welsh Castles (Boydell, 2000), on The Castles of Wales website", "Adrian Pettifer, Welsh Castles (Boydell, 2000), ar wefan The Castles of Wales"),
    note=("Pencader Castle is an imposing motte above the meeting of two streams; it is probably the castle of Mabudryd raised in 1145 by Gilbert de Clare, earl of Pembroke, when he pushed deep into Deheubarth; the Welsh soon won it back, and in 1162 Henry II came to Pencader to receive the homage of the Lord Rhys, and was told by an old man that the Welsh would still be here to answer in their own tongue on the Day of Judgement.",
          "Tomen drawiadol uwchben cymer dwy nant yw castell Pencader; mae’n debyg mai castell Mabudryd ydyw, a godwyd yn 1145 gan Gilbert de Clare, iarll Penfro, pan wthiodd yn ddwfn i Ddeheubarth; buan yr enillodd y Cymry ef yn ôl, ac yn 1162 daeth Harri II i Bencader i dderbyn gwrogaeth yr Arglwydd Rhys, a dywedodd hen ŵr wrtho y byddai’r Cymry yma o hyd i ateb yn eu hiaith eu hunain ar Ddydd y Farn."),
    url="https://www.castlewales.com/pencader.html", lang="en")
CITES["g06-dwb-gruffudd"] = dict(short=_DWB, t="GRUFFUDD ap LLYWELYN (died 1064), king of Gwynedd and overlord of all the Welsh",
    by=_dwb("Benjamin Hudson"),
    note=("Gruffudd first appears in Annales Cambriae winning the battle of Rhyd-y-groes on the Severn in 1039; he drove Hywel ab Edwin from Deheubarth, and when Hywel returned two years later Gruffudd defeated him at the battle of Pencader in Carmarthenshire, where he also captured Hywel’s wife.",
          "Mae Gruffudd yn ymddangos gyntaf yn Annales Cambriae yn ennill brwydr Rhyd-y-groes ar Hafren yn 1039; gyrrodd Hywel ab Edwin o Ddeheubarth, a phan ddychwelodd Hywel ddwy flynedd yn ddiweddarach trechodd Gruffudd ef ym mrwydr Pencader yn sir Gaerfyrddin, lle cipiodd hefyd wraig Hywel."),
    url="https://biography.wales/article/s12-GRUF-APL-1063", url_cy="https://bywgraffiadur.cymru/article/s12-GRUF-APL-1063")
CITES["g06-dwb-gerald"] = dict(short=_DWB, t="GIRALDUS CAMBRENSIS (‘Gerald of Wales’, Gerald de Barri) (1146? - 1223), archdeacon of Brecon and mediaeval Latin writer",
    by=_dwb("Thomas Jones"),
    note=("Born between 1145 and 1147 at Manorbier, Pembrokeshire, youngest son of William de Barri and Angharad, daughter of Gerald de Windsor and Nest, daughter of Rhys ap Tewdwr; in 1188 he went with Archbishop Baldwin through Wales, told in his Itinerarium Kambriae, and early in 1194 he completed his Descriptio Kambriae.",
          "Ganed rhwng 1145 a 1147 ym Maenorbŷr, sir Benfro, mab ieuengaf William de Barri ac Angharad, merch Gerald de Windsor a Nest, merch Rhys ap Tewdwr; yn 1188 aeth gyda’r Archesgob Baldwin drwy Gymru, hanes a adroddir yn ei Itinerarium Kambriae, a dechrau 1194 cwblhaodd ei Descriptio Kambriae."),
    url="https://biography.wales/article/s-GIRA-CAM-1146", url_cy="https://bywgraffiadur.cymru/article/s-GIRA-CAM-1146")

# ---------- Myddfai ----------
CITES["g06-lb-myddfai"] = dict(short=_CADW, t="Church of St Michael, Myddfai (listed building 10957, Grade I)",
    by=("Cadw listing 10957, as given by British Listed Buildings", "Rhestriad Cadw 10957, fel y’i rhoddir gan British Listed Buildings"),
    note=("A medieval double-naved parish church, listed Grade I in 1966; its large south porch holds a carved memorial to David Jones (died 1719) and John Jones (died 1739), famous physicians of Myddfai.",
          "Eglwys blwyf ganoloesol â dau gorff, rhestredig Gradd I yn 1966; yn ei phorth deheuol mawr mae cofeb gerfiedig i David Jones (bu farw 1719) a John Jones (bu farw 1739), meddygon enwog Myddfai."),
    url="https://britishlistedbuildings.co.uk/300010957-church-of-st-michael-myddfai", lang="en")

# ---------- Talley ----------
CITES["g06-cadw-lb-talley"] = dict(short=_CADW, t="Ruin of Talley Abbey (listed building 15767, Grade II)",
    by=_LB_BY,
    note=("Established 1184–1189 by the Lord Rhys for the Premonstratensian canons; in royal hands from 1278; until 1773 the presbytery and choir were used as a parish church, and after that it became a quarry for local builders; in 1933 the ruins were entrusted to the Commissioners of H.M. Works. An ambitious abbey was planned, a 73 m Latin cross, with transepts each having three eastern chapels; the north and east walls of the crossing tower stand to a height of 24 m.",
          "Fe’i sefydlwyd 1184–1189 gan yr Arglwydd Rhys i’r canoniaid Premonstratensaidd; yn nwylo’r brenin o 1278; hyd 1773 defnyddid y gangell a’r côr yn eglwys blwyf, ac wedi hynny aeth yn chwarel i adeiladwyr lleol; yn 1933 rhoddwyd yr adfeilion yng ngofal Comisiynwyr Gweithfeydd EM. Cynlluniwyd abaty uchelgeisiol, croes Ladin 73 m, a thri chapel dwyreiniol ar bob croesfa; mae waliau gogleddol a dwyreiniol tŵr y groesfa’n sefyll 24 m o uchder."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15767", lang="en")
CITES["g06-coflein-talley"] = dict(short=_COF, t="Talley Abbey; Abbey of the Blessed Virgin and St John the Baptist, Talley (NPRN 92750)",
    by=_COF_BY,
    note=("The tower rises above the southern end of the Talley Lakes; the abbey was founded for Premonstratensian or White Canons in 1184–9 and dissolved in 1536; the choir and presbytery served as a parish church after 1536 until the present church of St Michael was built in 1772–3; clearance and consolidation followed from 1933, when the remains were taken into state care.",
          "Cwyd y tŵr uwchben pen deheuol Llynnoedd Talyllychau; sefydlwyd yr abaty i’r Premonstratensiaid neu’r Canoniaid Gwynion yn 1184–9 a’i ddiddymu yn 1536; bu’r côr a’r gangell yn eglwys blwyf wedi 1536 hyd nes codi eglwys bresennol Sant Mihangel yn 1772–3; cliriwyd a chyfnerthwyd yr olion o 1933, pan ddaethant i ofal y wladwriaeth."),
    url="https://coflein.gov.uk/en/site/92750/", lang="en")
CITES["g06-castlewales-talley"] = dict(short=("Castles of Wales", "Castles of Wales"), t="Talley Abbey",
    by=("Jeffrey L. Thomas, The Castles of Wales website", "Jeffrey L. Thomas, gwefan The Castles of Wales"),
    note=("Talley Abbey, 5½ miles north of Llandeilo, is set in beautiful hills at the head of the Talley Lakes, the two lakes from which the village takes its name; it is unique in Wales in being founded for the Premonstratensians, or White Canons, by the Lord Rhys in the late 1180s, and no other house of the order was ever founded in Wales; the princely descendants of the Lord Rhys continued to support the abbey, and his great-grandson Rhys Fychan was buried there in 1271.",
          "Saif abaty Talyllychau, 5½ milltir i’r gogledd o Landeilo, mewn bryniau hardd ym mhen Llynnoedd Talyllychau, y ddau lyn sy’n rhoi ei enw i’r pentref; mae’n unigryw yng Nghymru am iddo gael ei sefydlu i’r Premonstratensiaid, neu’r Canoniaid Gwynion, gan yr Arglwydd Rhys ddiwedd yr 1180au, ac ni sefydlwyd yr un tŷ arall o’r urdd yng Nghymru; parhaodd disgynyddion tywysogaidd yr Arglwydd Rhys i gefnogi’r abaty, a chladdwyd ei or-ŵyr Rhys Fychan yno yn 1271."),
    url="https://www.castlewales.com/talley.html", lang="en")

# ---------- Llanarthne ----------
CITES["g06-bbc-botanic20"] = dict(short=("BBC News", "BBC News"), t="National Botanic Gardens of Wales is blooming at 20",
    by=("BBC News", "BBC News"),
    note=("Built at a cost of £43m, the 568-acre garden at Llanarthne in Carmarthenshire opened its doors in May 2000; it attracted 240,000 visitors in its first year, and its seed bank now holds over two million specimens of vulnerable plant species.",
          "Wedi’i chodi am £43m, agorodd yr ardd 568 erw yn Llanarthne, sir Gaerfyrddin, ei drysau ym mis Mai 2000; denodd 240,000 o ymwelwyr yn ei blwyddyn gyntaf, ac mae ei banc hadau bellach yn dal dros ddwy filiwn o samplau o rywogaethau planhigion bregus."),
    url="https://www.bbc.co.uk/news/uk-wales-52754291", lang="en")
CITES["g06-cadw-lb-paxton"] = dict(short=_CADW, t="The Nelson Monument (also known as Paxton’s Tower) (listed building 9384, Grade II*)",
    by=_LB_BY,
    note=("On the summit of a high hill 0.6 miles south-east of Llanarthney village, a landmark for miles around; built shortly after 1805 for Sir William Paxton of Middleton Hall by the architect Samuel Pepys Cockerell, who had completed the Hall about ten years before; it commemorates Nelson’s victories, notably Trafalgar, with inscriptions in English, Latin and Welsh; it is now in the care of the National Trust.",
          "Ar gopa bryn uchel 0.6 milltir i’r de-ddwyrain o bentref Llanarthne, nod tir am filltiroedd o gwmpas; fe’i codwyd yn fuan wedi 1805 i Syr William Paxton o Neuadd Middleton gan y pensaer Samuel Pepys Cockerell, a orffennodd y Neuadd ryw ddeng mlynedd ynghynt; mae’n coffáu buddugoliaethau Nelson, yn enwedig Trafalgar, gydag arysgrifau yn Saesneg, Lladin a Chymraeg; mae bellach yng ngofal yr Ymddiriedolaeth Genedlaethol."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=9384", lang="en")
CITES["g06-cadw-pg-paxton"] = dict(short=_CADW, t="Paxton’s Tower (Registered Historic Park and Garden PGW(Dy)49(CAM), Grade II*)",
    by=("Cadw, Register of Parks and Gardens of Special Historic Interest in Wales", "Cadw, Cofrestr Parciau a Gerddi o Ddiddordeb Hanesyddol Arbennig yng Nghymru"),
    note=("A folly tower built in 1805–09 for Sir William Paxton (1744–1824) of Middleton Hall by Samuel Pepys Cockerell, also known as Nelson’s Tower; it is dedicated to Lord Nelson and his victories, and forms a spectacular landmark over the Tywi valley.",
          "Tŵr ffoli a godwyd yn 1805–09 i Syr William Paxton (1744–1824) o Neuadd Middleton gan Samuel Pepys Cockerell, a elwir hefyd yn Dŵr Nelson; fe’i cyflwynwyd i’r Arglwydd Nelson a’i fuddugoliaethau, ac mae’n nod tir trawiadol uwchben dyffryn Tywi."),
    url="https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?lang=en&id=112", lang="en")
CITES["g06-walesonline-paxton"] = dict(short=("WalesOnline", "WalesOnline"), t="Welsh History Month: Paxton’s Tower, the grand neo-classical mansion in Carmarthenshire",
    by=("Chris Pyke, WalesOnline, 2 October 2014", "Chris Pyke, WalesOnline, 2 Hydref 2014"),
    note=("With money made in India, William Paxton bought the Middleton Hall estate in Carmarthenshire around 1789 and built a grand neo-classical mansion; both mansion and tower, built 1806–09 in memory of Nelson, were designed by Samuel Pepys Cockerell; from the tower there are fine views of the Tywi valley and nearby Dryslwyn Castle; the tower is in the care of the National Trust, and Paxton’s former estate is now the site of the National Botanic Garden of Wales.",
          "Ag arian a wnaed yn India, prynodd William Paxton ystâd Neuadd Middleton yn sir Gaerfyrddin tua 1789 a chodi plasty neo-glasurol mawreddog; cynlluniwyd y plasty a’r tŵr, a godwyd 1806–09 er cof am Nelson, gan Samuel Pepys Cockerell; o’r tŵr ceir golygfeydd gwych o ddyffryn Tywi a chastell Dryslwyn gerllaw; mae’r tŵr yng ngofal yr Ymddiriedolaeth Genedlaethol, ac ar hen ystâd Paxton y mae Gardd Fotaneg Genedlaethol Cymru heddiw."),
    url="https://www.walesonline.co.uk/lifestyle/nostalgia/welsh-history-month-paxtons-tower-7869543", lang="en")
CITES["g06-cadw-lb-dryslwyn"] = dict(short=_CADW, t="Dryslwyn Castle (listed building 10934, Grade I)",
    by=_LB_BY,
    note=("Built in the 1220s by Rhys Grug, a son of the Lord Rhys, who was given Ystrad Tywi in 1216; it passed to Maredudd ap Rhys in 1233 and to Rhys ap Maredudd in 1271, and was the largest castle in Wales built by a Welsh lord; listed Grade I as one of the most important medieval castles built for a Welsh lord, in a spectacular setting overlooking the Tywi valley, on the north side of the river.",
          "Fe’i codwyd yn yr 1220au gan Rhys Gryg, un o feibion yr Arglwydd Rhys, a gafodd Ystrad Tywi yn 1216; aeth i Faredudd ap Rhys yn 1233 ac i Rys ap Maredudd yn 1271, a dyma’r castell mwyaf yng Nghymru a godwyd gan arglwydd Cymreig; rhestredig Gradd I fel un o’r cestyll canoloesol pwysicaf a godwyd i arglwydd Cymreig, mewn safle trawiadol uwchben dyffryn Tywi, ar ochr ogleddol yr afon."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=10934", lang="en")

# ---------- St Dogmaels ----------
CITES["g06-heneb-cippyn"] = dict(short=("Heneb (Dyfed Archaeological Trust)", "Heneb (Ymddiriedolaeth Archaeolegol Dyfed)"), t="Historic Landscape Characterisation, Lower Teifi Valley: Cippyn",
    by=("Dyfed Archaeological Trust, now Heneb", "Ymddiriedolaeth Archaeolegol Dyfed, Heneb bellach"),
    note=("The Cippyn area lies between the cliffs of Cemaes Head and the Teifi estuary in the parish of St Dogmaels, formally established after about 1100, whose manor was held by the abbots of St Dogmaels; Poppit Sands, at the mouth of Cwm yr Esgyr, has a scenic estuary setting with extensive sands, very popular with visitors; the Pembrokeshire Coast Path, designated in 1952, runs along the cliff-top here.",
          "Mae ardal Cippyn rhwng clogwyni Pen Cemaes ac aber Teifi ym mhlwyf Llandudoch, a sefydlwyd yn ffurfiol wedi tua 1100, a’i faenor yn eiddo i abadau Llandudoch; mae gan Draeth Poppit, wrth geg Cwm yr Esgyr, leoliad hardd ar yr aber a thraethau helaeth, poblogaidd iawn gydag ymwelwyr; mae Llwybr Arfordir Penfro, a ddynodwyd yn 1952, yn rhedeg ar hyd pen y clogwyni yma."),
    url="https://heneb.org.uk/archive/dyfed/HLC/lowerteifivalley/cippyn.htm", lang="en")
CITES["g06-bbc-coastlink"] = dict(short=("BBC News", "BBC News"), t="All-Wales coast path moves a step closer at St Dogmaels",
    by=("BBC News", "BBC News"),
    note=("Environment Minister Jane Davidson opened a new half-mile route at St Dogmaels linking the Pembrokeshire and Ceredigion coast paths into a 250-mile section from Amroth, near Tenby, to Ynyslas, north of Aberystwyth, a big step towards an all-Wales coastal path.",
          "Agorodd Gweinidog yr Amgylchedd Jane Davidson lwybr newydd hanner milltir yn Llandudoch yn cysylltu llwybrau arfordir Penfro a Cheredigion yn rhan 250 milltir o Amroth, ger Dinbych-y-pysgod, i Ynyslas, i’r gogledd o Aberystwyth, cam mawr tuag at lwybr arfordir Cymru gyfan."),
    url="https://www.bbc.co.uk/news/uk-wales-south-west-wales-12521787", lang="en")

# ---------- Carew ----------
CITES["g06-cadw-lb-carewcross"] = dict(short=_CADW, t="The Carew Cross (listed building 5938, Grade I)",
    by=_LB_BY,
    note=("Believed to commemorate Maredudd ap Edwin, joint ruler of Deheubarth with his brother Hywel from 1033, slain in 1035; it is of two stones, the top of Carmarthenshire sandstone and the lower part an igneous stone from Preseli; it was removed for safety during the 1939–45 war and stored in a basement in the castle; the inscription is read as Margiteut Rex Edg[uin] Filius; listed Grade I on 14 May 1970 as a characteristically Welsh composite cross and one of the finest early Christian monuments in the Principality.",
          "Credir ei bod yn coffáu Maredudd ab Edwin, cyd-reolwr y Deheubarth gyda’i frawd Hywel o 1033, a laddwyd yn 1035; mae o ddwy garreg, y rhan uchaf o dywodfaen sir Gaerfyrddin a’r rhan isaf o garreg igneaidd o’r Preseli; fe’i symudwyd er diogelwch yn rhyfel 1939–45 a’i chadw mewn seler yn y castell; darllenir yr arysgrif Margiteut Rex Edg[uin] Filius; rhestrwyd yn Radd I ar 14 Mai 1970 fel croes gyfansawdd nodweddiadol Gymreig ac un o henebion Cristnogol cynnar gorau’r Dywysogaeth."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5938", lang="en")
CITES["g06-cadw-carewcross"] = dict(short=_CADW, t="Carew Cross", by=_CADW_BY,
    note=("Standing 13 ft (4 m) high, the intricately carved cross is believed to be a memorial to a fallen Welsh king: its Latin inscription, ‘the Cross of Margiteut son of Etguin’, is thought to refer to Maredudd, a descendant of Hywel Dda, who ruled Deheubarth and died in battle in 1035; it inspired the Cadw logo.",
          "A hithau’n 13 troedfedd (4 m) o uchder, credir bod y groes gerfiedig hon yn gofeb i un o frenhinoedd syrthiedig Cymru: credir bod ei harysgrif Ladin, ‘Croes Margiteut fab Etguin’, yn cyfeirio at Faredudd, un o ddisgynyddion Hywel Dda, a reolodd y Deheubarth ac a fu farw mewn brwydr yn 1035; ysbrydolodd logo Cadw."),
    url="https://cadw.gov.wales/visit/places-to-visit/carew-cross", url_cy="https://cadw.llyw.cymru/ymweld/lleoedd-i-ymweld/croes-caeriw")
CITES["g06-coflein-carewcastle"] = dict(short=_COF, t="Carew Castle (NPRN 92709)", by=_COF_BY,
    note=("A ruined palatial stronghold, centre of a great medieval lordship; the present castle is of the late 13th and early 14th centuries, with three towered ranges about a grand courtyard; it was remodelled in the late 15th and early 16th centuries and again in the late 16th century, when the grand Tudor north range was added, making a great mansion fit for the entertainment of princes; a great tournament was held in 1507.",
          "Cadarnle palasaidd adfeiliedig, canolfan arglwyddiaeth ganoloesol fawr; mae’r castell presennol o ddiwedd y 13g a dechrau’r 14g, gyda thair rhes o dyrau o gwmpas cwrt mawreddog; fe’i hailwampiwyd ddiwedd y 15g a dechrau’r 16g ac eto ddiwedd yr 16g, pan ychwanegwyd yr adain ogleddol Duduraidd fawreddog, gan greu plasty mawr addas i ddiddanu tywysogion; cynhaliwyd twrnamaint mawr yn 1507."),
    url="https://coflein.gov.uk/en/site/92709", lang="en")
CITES["g06-pcnp-carew"] = dict(short=("Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"), t="Carew Castle and Tidal Mill",
    by=("Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro"),
    note=("The National Park’s page for Carew Castle and Tidal Mill, with the opening times of the castle, the tidal mill and the Nest Tearoom.",
          "Tudalen y Parc Cenedlaethol ar gyfer Castell a Melin Lanw Caeriw, gydag amseroedd agor y castell, y felin lanw ac Ystafell De Nest."),
    url="https://www.pembrokeshirecoast.wales/carew-castle/", lang="en")

# ---------- Manorbier ----------
CITES["g06-castlewales-manorbier"] = dict(short=("Castles of Wales", "Castles of Wales"), t="Manorbier Castle",
    by=("Lise Hull, The Castles of Wales website", "Lise Hull, gwefan The Castles of Wales"),
    note=("Manorbier, 5 miles south-west of Tenby, lies in the countryside Gerald of Wales called “the pleasantest spot in Wales”, having been born at Manorbier in the 12th century; the castle sits in a narrow valley above Manorbier Bay, with the church of St James on the opposite ridge; its main domestic wing, the hall-block, was built in the 12th century by William de Barri, Gerald’s father.",
          "Mae Maenorbŷr, 5 milltir i’r de-orllewin o Ddinbych-y-pysgod, yn y wlad a alwodd Gerallt Gymro yn “llecyn hyfrytaf Cymru”, gan iddo gael ei eni ym Maenorbŷr yn y 12g; saif y castell mewn cwm cul uwchben Bae Maenorbŷr, gydag eglwys Sant Iago ar y grib gyferbyn; codwyd ei brif adain fyw, bloc y neuadd, yn y 12g gan William de Barri, tad Gerallt."),
    url="https://www.castlewales.com/manor.html", lang="en")

# ---------- Myddfai: the physicians ----------
CITES["g06-nbgw-myddfai"] = dict(short=("National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru"), t="The Physicians of Myddfai revisited",
    by=("National Botanic Garden of Wales, 11 July 2016", "Gardd Fotaneg Genedlaethol Cymru, 11 Gorffennaf 2016"),
    note=("The first of the physicians, Rhiwallon, practised at Myddfai, and his descendants are said to have carried on his work in an unbroken hereditary line until the 18th century; with his sons Cadwgan, Gruffydd and Einion he was appointed court physician to Rhys Grug of the House of Dinefwr, third son of Rhys ap Gruffydd; in the 14th century some five hundred of their remedies were written into the Red Book of Hergest.",
          "Ym Myddfai yr ymarferai’r cyntaf o’r meddygon, Rhiwallon, a dywedir i’w ddisgynyddion barhau â’i waith mewn llinach ddi-dor hyd y 18g; gyda’i feibion Cadwgan, Gruffudd ac Einion fe’i penodwyd yn feddyg llys i Rys Gryg o Dŷ Dinefwr, trydydd mab Rhys ap Gruffudd; yn y 14g ysgrifennwyd rhyw bum cant o’u meddyginiaethau yn Llyfr Coch Hergest."),
    url="https://botanicgarden.wales/2016/07/physicians-myddfai-revisited/", lang="en")

# ---------- Guilsfield ----------
CITES["g06-cpat-guilsfield"] = dict(short=("Clwyd-Powys Archaeological Trust", "Ymddiriedolaeth Archaeolegol Clwyd-Powys"), t="Montgomeryshire Churches Survey: Church of St Aelhaiarn, Guilsfield",
    by=("Clwyd-Powys Archaeological Trust (now Heneb), funded by Cadw", "Ymddiriedolaeth Archaeolegol Clwyd-Powys (Heneb bellach), wedi’i ariannu gan Cadw"),
    note=("The church of St Aelhaiarn, less than 3 miles north of Welshpool, is a large medieval church with aisles, a two-storey porch and clerestory windows; its dedication to a late 6th-century saint points to an early medieval foundation; it was recorded as ‘Cap’lla de Kegidua’ in the Norwich Taxation of 1254; the large western tower was added supposedly in the early 15th century, though conceivably a little earlier; inside are a 15th-century arch-braced roof and a Tudor panelled ceiling over the chancel; about 22 mature yews stand around the churchyard.",
          "Mae eglwys Sant Aelhaearn, lai na 3 milltir i’r gogledd o’r Trallwng, yn eglwys ganoloesol fawr gydag eiliau, porth deulawr a ffenestri clerestori; mae ei chysegriad i sant o ddiwedd y 6g yn awgrymu sefydliad cynnar; fe’i cofnodwyd fel ‘Cap’lla de Kegidua’ yn Nhrethiant Norwich 1254; ychwanegwyd y tŵr gorllewinol mawr, meddir, ddechrau’r 15g, er y gallai fod ychydig yn gynharach; y tu mewn mae to bwa-gyplau o’r 15g a nenfwd paneli Tuduraidd dros y gangell; saif tua 22 o ywennod aeddfed o gwmpas y fynwent."),
    url="https://heneb.org.uk/archive/cpat/Archive/churches/montgom/16786.htm", lang="en")
CITES["g06-coflein-guilsfieldhoard"] = dict(short=_COF, t="Guilsfield Hoard (NPRN 407377)", by=_COF_BY,
    note=("A late Bronze Age hoard found in October 1862 by labourers digging a drain beside Crowther’s Camp near Guilsfield; one of the largest and best-known hoards in Wales, with some 120 pieces of metalwork, among them palstaves, socketed axes, spearheads, swords and chapes; thought to have been deposited about 750–700 BC, and some of it may have been made at Guilsfield.",
          "Celc o ddiwedd Oes yr Efydd a ddarganfuwyd ym mis Hydref 1862 gan labrwyr yn cloddio draen wrth Crowther’s Camp ger Cegidfa; un o’r celciau mwyaf a mwyaf adnabyddus yng Nghymru, gyda rhyw 120 o ddarnau metel, yn eu plith bwyelli, gwaywffyn a chleddyfau; credir iddo gael ei gladdu tua 750–700 CC, ac efallai i rai ohonynt gael eu gwneud yng Nghegidfa."),
    url="https://coflein.gov.uk/en/site/407377", lang="en")
CITES["g06-dwb-aelhaearn"] = dict(short=_DWB, t="AELHAEARN (7th century), patron saint",
    by=_dwb("John Edward Lloyd"),
    note=("Son of Hygarfael, son of Cyndrwyn of Llystin Wennan in Llangadfan; the reputed founder of Guilsfield and Llanaelhaearn; his day is 1 November, and the dedications support the statement that he was a follower of Beuno.",
          "Mab Hygarfael fab Cyndrwyn o Lystin Wennan yn Llangadfan; sefydlydd tybiedig Cegidfa a Llanaelhaearn; ei ŵyl yw 1 Tachwedd, ac mae’r cysegriadau’n cefnogi’r honiad ei fod yn ddilynwr i Feuno."),
    url="https://biography.wales/article/s-AELH-AEA-0600", url_cy="https://bywgraffiadur.cymru/article/s-AELH-AEA-0600")
CITES["g06-hpn-guilsfield"] = dict(short=("Historic Place Names of Wales", "Enwau Lleoedd Hanesyddol Cymru"), t="Guilsfield / Cegidfa (head name)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales, List of Historic Place Names", "Comisiwn Brenhinol Henebion Cymru, Rhestr o Enwau Lleoedd Hanesyddol"),
    note=("Head name Guilsfield / Cegidfa, in Montgomeryshire; the Welsh name is from Davies’s Rhestr o Enwau Lleoedd (1957).",
          "Prif enw Guilsfield / Cegidfa, yn sir Drefaldwyn; daw’r enw Cymraeg o Restr o Enwau Lleoedd Davies (1957)."),
    url="https://historicplacenames.rcahmw.gov.uk/placenames/headname/683b7068-c19d-4d13-a1fc-c345a38e008d", lang="en")

# ---------- Llanymynech ----------
CITES["g06-atlas-llanymynech"] = dict(short=("Atlas of Hillforts", "Atlas of Hillforts"), t="Llanymynech Hill, Montgomeryshire (WA0071)",
    by=("Gary Lock and Ian Ralston, Atlas of Hillforts of Britain and Ireland, University of Oxford", "Gary Lock ac Ian Ralston, Atlas of Hillforts of Britain and Ireland, Prifysgol Rhydychen"),
    note=("A very large contour hillfort, at about 57 ha one of the largest in Britain, straddling the England–Wales border; an important copper source from the Iron Age to the Roman period, with evidence that ores were mined from the later Bronze Age onwards; the cave called the Ogof inside the hillfort was probably a Roman mine, and a hoard of 33 coins dating between 30 BC and AD 161 came from it; the single rampart on the south and west was later taken into Offa’s Dyke.",
          "Bryngaer gyfuchlin fawr iawn, tua 57 ha, un o’r mwyaf ym Mhrydain, ar draws y ffin rhwng Cymru a Lloegr; ffynhonnell gopr bwysig o Oes yr Haearn hyd y cyfnod Rhufeinig, gyda thystiolaeth i fwynau gael eu cloddio o ddiwedd Oes yr Efydd ymlaen; mwynglawdd Rhufeinig oedd yr ogof a elwir yr Ogof y tu mewn i’r fryngaer, mae’n debyg, a daeth celc o 33 o ddarnau arian rhwng 30 CC a 161 OC ohoni; ymgorfforwyd y rhagfur sengl ar y de a’r gorllewin yn ddiweddarach yng Nghlawdd Offa."),
    url="https://hillforts.arch.ox.ac.uk/records/WA0071.html", lang="en")
CITES["g06-coflein-ogof"] = dict(short=_COF, t="Ogof, Llanymynech Hill, Alleged Roman Copper Mine (NPRN 307004)", by=_COF_BY,
    note=("Much Romano-British material has been found in the copper workings, with their chambers, galleries and shafts, including coin hoards and burials of the 2nd to 4th centuries AD; excavations in 1981 showed metalworking from a local source from about 200 BC.",
          "Cafwyd llawer o ddeunydd Brythonig-Rufeinig yn y gweithfeydd copr, gyda’u siambrau, eu horielau a’u siafftiau, gan gynnwys celciau o ddarnau arian a chladdedigaethau o’r 2il i’r 4edd ganrif OC; dangosodd cloddio yn 1981 waith metel o ffynhonnell leol o tua 200 CC."),
    url="https://coflein.gov.uk/en/site/307004", lang="en")
CITES["g06-swt-llanymynech"] = dict(short=("Shropshire Wildlife Trust", "Ymddiriedolaeth Natur Swydd Amwythig"), t="Llanymynech Rocks",
    by=("Shropshire Wildlife Trust", "Ymddiriedolaeth Natur Swydd Amwythig"),
    note=("Old quarries in a limestone outcrop at the start of the Oswestry uplands; mining and quarrying were carried on here on a small scale for more than 2,000 years, until the First World War; the old quarries were made a nature reserve in 1972, and bee and pyramidal orchids, rock rose, thyme, marjoram and wild basil grow beneath the cliff.",
          "Hen chwareli mewn brigiad calchfaen ar ddechrau ucheldir Croesoswallt; bu mwyngloddio a chwarela ar raddfa fach yma am fwy na 2,000 o flynyddoedd, hyd y Rhyfel Byd Cyntaf; gwnaed yr hen chwareli’n warchodfa natur yn 1972, ac mae tegeirian y wenynen, tegeirian bera, cor-rosyn, teim, mintys y graig a brenhinllys gwyllt yn tyfu dan y clogwyn."),
    url="https://www.shropshirewildlifetrust.org.uk/nature-reserves/llanymynech-rocks", lang="en")
CITES["g06-bbc-llanymynech"] = dict(short=("BBC News", "BBC News"), t="Half in, half out: Lockdown on the Anglo-Welsh border",
    by=("Riyah Collins, BBC News", "Riyah Collins, BBC News"),
    note=("Llanymynech straddles the border between England and Wales, split between Shropshire and Powys; just over 1,600 people live in the village; its church of St Agatha is in England, while the war memorial is in Wales.",
          "Mae Llanymynech ar draws y ffin rhwng Cymru a Lloegr, wedi’i rhannu rhwng Swydd Amwythig a Phowys; mae ychydig dros 1,600 o bobl yn byw yn y pentref; mae ei heglwys, Santes Agatha, yn Lloegr, a’r gofeb ryfel yng Nghymru."),
    url="https://www.bbc.co.uk/news/uk-england-shropshire-54786232", lang="en")

# ---------- Abermule: Dolforwyn (Coflein) ----------
CITES["g06-coflein-dolforwyn"] = dict(short=_COF, t="Castell Dolforwyn; Dolforwyn Castle, Abermule (NPRN 300392)", by=_COF_BY,
    note=("The castle and borough founded by Llywelyn ap Gruffudd in 1273 occupy the summit of a scarped and terraced ridge, with a round and a rectangular great tower in a walled enclosure about 70 m by 30 m; the castle was unfinished in 1277 when the English besieged and took it; in the early 14th century the Mortimer family adapted it, adding several new buildings, a hall, stores, a bakehouse and a brewhouse; between 1981 and 2002 it was cleared, excavated and consolidated for public display.",
          "Saif y castell a’r fwrdeistref a sefydlodd Llywelyn ap Gruffudd yn 1273 ar gopa crib serth â therasau, gyda thŵr mawr crwn a thŵr mawr petryal mewn clostir caerog tua 70 m wrth 30 m; nid oedd y castell wedi’i orffen yn 1277 pan warchaeodd y Saeson arno a’i gipio; ddechrau’r 14g addasodd teulu Mortimer ef, gan ychwanegu sawl adeilad newydd, neuadd, storfeydd, popty a bragdy; rhwng 1981 a 2002 fe’i cliriwyd, ei gloddio a’i gyfnerthu i’r cyhoedd."),
    url="https://coflein.gov.uk/en/site/300392", lang="en")

# ---------- Llanwddyn: Lake Vyrnwy ----------
CITES["g06-cadw-lb-vyrnwydam"] = dict(short=_CADW, t="Lake Vyrnwy Dam (listed building 15621, Grade I)", by=_LB_BY,
    note=("Built between 1881 and 1890, the first large masonry dam in Britain, designed by George Frederick Deacon and Thomas Hawksley; the reservoir was the largest in Europe when completed and supplied Liverpool through an aqueduct 68 miles long, opened in 1892; a masonry gravity dam 358 m long and 44 m high, topped by a carriageway on 31 arches; listed Grade I as an outstanding achievement of Victorian water engineering and one of the most impressive examples of industrial architecture in Wales.",
          "Fe’i codwyd rhwng 1881 a 1890, yr argae maen mawr cyntaf ym Mhrydain, wedi’i gynllunio gan George Frederick Deacon a Thomas Hawksley; y gronfa oedd y fwyaf yn Ewrop pan orffennwyd hi, a chyflenwai Lerpwl drwy draphont ddŵr 68 milltir o hyd a agorwyd yn 1892; argae disgyrchiant maen 358 m o hyd a 44 m o uchder, gyda ffordd ar 31 o fwâu ar ei ben; rhestredig Gradd I fel camp eithriadol ym mheirianneg ddŵr Oes Victoria ac un o enghreifftiau mwyaf trawiadol pensaernïaeth ddiwydiannol Cymru."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15621", lang="en")
CITES["g06-cadw-lb-vyrnwytower"] = dict(short=_CADW, t="Lake Vyrnwy Straining Tower and approach bridge (listed building 15622, Grade I)", by=_LB_BY,
    note=("Built between 1881 and 1892 to the designs of George Frederick Deacon, the tower stands in the lake to draw and strain the water at the start of the 68-mile aqueduct to Liverpool, which first received its water in 1892; said to be modelled on the castle of Chillon on Lake Geneva, it is 52 m high, about 35 m of it normally above the water.",
          "Fe’i codwyd rhwng 1881 a 1892 i gynllun George Frederick Deacon, ac mae’r tŵr yn sefyll yn y llyn i dynnu a hidlo’r dŵr ar ddechrau’r draphont ddŵr 68 milltir i Lerpwl, a gafodd ei dŵr gyntaf yn 1892; dywedir iddo gael ei fodelu ar gastell Chillon ar Lyn Genefa; mae’n 52 m o uchder, a thua 35 m ohono uwchben y dŵr fel arfer."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15622", lang="en")
CITES["g06-pcw-reservoirs"] = dict(short=("People’s Collection Wales", "Casgliad y Werin Cymru"), t="Reservoirs of Wales",
    by=("Claire Parry, Royal Commission on the Ancient and Historical Monuments of Wales, People’s Collection Wales, 2011", "Claire Parry, Comisiwn Brenhinol Henebion Cymru, Casgliad y Werin Cymru, 2011"),
    note=("The loss of Welsh-speaking farming communities, when valleys were flooded for Liverpool and the Midlands between 1880 and the 1960s, became linked with the Welsh national movement; for Vyrnwy, Liverpool Corporation bought ten farms and the village of Llanwddyn, which had a church, two chapels, three pubs, shops, a post office and about 37 houses, and its people were moved to the new village below the dam; the dam, 358 m long and 44 m high, was built 1881–1888; the site is managed by the RSPB and Severn Trent Water.",
          "Daeth colli cymunedau ffermio Cymraeg, pan foddwyd cymoedd i Lerpwl a Chanolbarth Lloegr rhwng 1880 a’r 1960au, yn rhan o achos y mudiad cenedlaethol; ar gyfer Efyrnwy prynodd Corfforaeth Lerpwl ddeg fferm a phentref Llanwddyn, a oedd ag eglwys, dau gapel, tair tafarn, siopau, swyddfa bost a thua 37 o dai, a symudwyd ei bobl i’r pentref newydd islaw’r argae; codwyd yr argae, 358 m o hyd a 44 m o uchder, 1881–1888; mae’r safle yng ngofal yr RSPB a Severn Trent Water."),
    url="https://www.peoplescollection.wales/content/reservoirs-wales", lang="en")
CITES["g06-rspb-vyrnwy"] = dict(short=("RSPB", "RSPB"), t="Lake Vyrnwy Nature Reserve, Powys",
    by=("Royal Society for the Protection of Birds", "Y Gymdeithas Frenhinol er Gwarchod Adar"),
    note=("A reservoir that has supplied Liverpool since 1891, set against the Berwyn mountains; the RSPB manages about 5,000 hectares of the estate, with wood warblers, willow tits, dippers, goosanders, peregrines, black grouse, pied flycatchers and redstarts, and one of the largest areas of blanket bog in Wales.",
          "Cronfa sydd wedi cyflenwi Lerpwl ers 1891, dan lethrau’r Berwyn; mae’r RSPB yn rheoli tua 5,000 hectar o’r ystâd, gyda’r telor coed, titw’r helyg, bronwen y dŵr, hwyaden ddanheddog, hebog tramor, grugiar ddu, gwybedog brith a thingoch, ac un o’r ardaloedd mwyaf o orgors yng Nghymru."),
    url="https://www.rspb.org.uk/days-out/reserves/lake-vyrnwy", lang="en")

# ---------- Meifod ----------
CITES["g06-cadw-lb-meifod"] = dict(short=_CADW, t="Parish Church of St Tysilio and St Mary, Meifod (listed building 7646, Grade I)", by=_LB_BY,
    note=("Meifod was a centre of early Christianity in mid Wales, linked about 550 with St Gwyddfarch and later, by a tradition told by the 12th-century poet Cynddelw, with St Tysilio, son of Brochwel Ysgithrog, prince of Powys, whose royal seat of Mathrafal lay close by; the first foundation was probably a clas; a church of St Mary was built in the 12th century, reputedly by Prince Madog ap Maredudd, and Brut y Tywysogion records its consecration in 1156; the early arrangement may have been a line of small churches in what became the unusually large churchyard of 3.6 ha (9 acres), which is said to hold the royal tombs of Madog ap Maredudd and Gruffudd Maelor; at the west end of the south aisle is an important tomb slab of about the 9th century, found in the 19th century in the foundations of the chancel arch, perhaps for a princely grave; listed Grade I.",
          "Roedd Meifod yn ganolfan Gristnogaeth gynnar yng nghanolbarth Cymru, yn gysylltiedig tua 550 â Sant Gwyddfarch ac yn ddiweddarach, yn ôl traddodiad a adroddwyd gan y bardd Cynddelw yn y 12g, â Sant Tysilio, mab Brochwel Ysgithrog, tywysog Powys, yr oedd ei lys brenhinol, Mathrafal, gerllaw; clas oedd y sefydliad cyntaf mae’n debyg; codwyd eglwys y Santes Fair yn y 12g, gan y Tywysog Madog ap Maredudd yn ôl y sôn, ac mae Brut y Tywysogion yn cofnodi ei chysegru yn 1156; efallai mai rhes o eglwysi bychain oedd yno gynt yn y fynwent anarferol o fawr, 3.6 ha (9 erw), y dywedir bod beddau brenhinol Madog ap Maredudd a Gruffudd Maelor ynddi; ym mhen gorllewinol yr eil ddeheuol mae maen bedd pwysig o tua’r 9g, a gafwyd yn y 19g yn sylfeini bwa’r gangell, i fedd tywysog efallai; rhestredig Gradd I."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=7646", lang="en")
CITES["g06-dailypost-eist2015"] = dict(short=("Daily Post", "Daily Post"), t="Everything you need to know about the National Eisteddfod 2015",
    by=("Blake Welton, Daily Post (North Wales Live), 31 July 2015", "Blake Welton, Daily Post (North Wales Live), 31 Gorffennaf 2015"),
    note=("The National Eisteddfod of 2015 was held at Meifod, a few miles north-west of Welshpool, from 31 July to 8 August, the festival’s fifth visit to Montgomeryshire.",
          "Cynhaliwyd Eisteddfod Genedlaethol 2015 ym Meifod, ychydig filltiroedd i’r gogledd-orllewin o’r Trallwng, rhwng 31 Gorffennaf ac 8 Awst, pumed ymweliad yr ŵyl â sir Drefaldwyn."),
    url="https://www.dailypost.co.uk/whats-on/whats-on-news/national-eisteddfod-2015-essential-information-9763195", lang="en")

# ---------- Borth ----------
CITES["g06-borthmuseum"] = dict(short=("Borth Station Museum", "Amgueddfa Gorsaf y Borth"), t="Heritage Museum | Borth Station Museum",
    by=("Borth Station Museum, Cambrian Terrace, Borth", "Amgueddfa Gorsaf y Borth, Cambrian Terrace, y Borth"),
    note=("A community heritage centre in the old railway station of the small seaside town of Borth, opened in 2011 by a team of volunteers; its collection traces the railway and the fishing and coastal shipping, lead mining, farming and tourism of Borth and the area around it.",
          "Canolfan dreftadaeth gymunedol yn hen orsaf reilffordd tref fach glan môr y Borth, a agorwyd yn 2011 gan dîm o wirfoddolwyr; mae ei chasgliad yn olrhain y rheilffordd a physgota a llongau’r glannau, mwyngloddio plwm, ffermio a thwristiaeth y Borth a’r cylch."),
    url="https://www.borthstationmuseum.co.uk/", lang="en")

# ---------- Pontrhydfendigaid: Eisteddfod Pantyfedwen ----------
CITES["g06-dwb-djjames"] = dict(short=_DWB, t="JAMES, Sir DAVID JOHN (1887 - 1967), businessman and philanthropist",
    by=_dwb("Richard Harding Morgan"),
    note=("Born in London in 1887, he grew up in the old family home at Pantyfedwen, Pontrhydfendigaid; owner of thirteen London cinemas and a generous giver to Welsh causes and to the village; late in the 1950s Pantyfedwen Eisteddfodau were established in Pontrhydfendigaid (the James Family Eisteddfod), Cardigan and Lampeter, to give competitors a standard between the local eisteddfodau and the National; knighted in 1959, he died in 1967 and was buried in Strata Florida cemetery.",
          "Fe’i ganed yn Llundain yn 1887 a’i fagu yn hen gartref y teulu ym Mhantyfedwen, Pontrhydfendigaid; perchennog tri ar ddeg o sinemâu yn Llundain a rhoddwr hael i achosion Cymreig ac i’r pentref; ddiwedd y 1950au sefydlwyd Eisteddfodau Pantyfedwen ym Mhontrhydfendigaid (Eisteddfod Teulu James), Aberteifi a Llanbedr Pont Steffan, i roi i gystadleuwyr safon rhwng eisteddfodau lleol a’r Genedlaethol; fe’i hurddwyd yn farchog yn 1959, bu farw yn 1967 a’i gladdu ym mynwent Ystrad Fflur."),
    url="https://biography.wales/article/s2-JAME-JOH-1887", url_cy="https://bywgraffiadur.cymru/article/s2-JAME-JOH-1887")

# ---------- Llangrannog: Carreg Bica ----------
CITES["g06-hpn-carregbica"] = dict(short=("Historic Place Names of Wales", "Enwau Lleoedd Hanesyddol Cymru"), t="Carreg Bica (recorded name)",
    by=("Royal Commission on the Ancient and Historical Monuments of Wales, List of Historic Place Names", "Comisiwn Brenhinol Henebion Cymru, Rhestr o Enwau Lleoedd Hanesyddol"),
    note=("Carreg Bica, a maritime topographic feature at Llangrannog (SN 30884 54334), recorded in 2019 from the Llangrannog Topographical Map.",
          "Carreg Bica, nodwedd dopograffig forol yn Llangrannog (SN 30884 54334), a gofnodwyd yn 2019 o Fap Topograffig Llangrannog."),
    url="https://historicplacenames.rcahmw.gov.uk/placenames/recordedname/c142a5f2-b864-4532-a059-c4b598ea03c5", lang="en")

# ---------- Llangeitho ----------
CITES["g06-cadw-lb-gwynfil"] = dict(short=_CADW, t="Capel Gwynfil, Llangeitho (listed building 9917, Grade II*)", by=_LB_BY,
    note=("Calvinistic Methodist chapel of 1813–15, remodelled 1861–3, one of the historic centres of Welsh Methodism; Daniel Rowland built his first chapel, said to be of clom and thatch, in 1760 while still curate of Llangeitho, and his second, 45 feet square, in 1764 when ejected from the curacy; in his long lifetime the village became the centre of a religious movement of extraordinary power; listed Grade II* for its connection with Rowland.",
          "Capel Methodistiaid Calfinaidd o 1813–15, a ailwampiwyd 1861–3, un o ganolfannau hanesyddol Methodistiaeth Cymru; cododd Daniel Rowland ei gapel cyntaf, o glom a gwellt yn ôl y sôn, yn 1760 tra oedd yn dal yn gurad Llangeitho, a’i ail, 45 troedfedd bob ochr, yn 1764 pan drowyd ef o’r guradiaeth; yn ystod ei oes hir daeth y pentref yn ganolfan mudiad crefyddol o rym eithriadol; rhestredig Gradd II* am ei gysylltiad â Rowland."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=9917", lang="en")
CITES["g06-tci-1762"] = dict(short=("Thomas Charles Institute", "Sefydliad Thomas Charles"), t="The Revival of 1762 and William Williams of Pantycelyn",
    by=("R. Geraint Gruffydd, lecture published by the Thomas Charles Institute", "R. Geraint Gruffydd, darlith a gyhoeddwyd gan Sefydliad Thomas Charles"),
    note=("Following Robert Jones of Rhos-lan’s Drych yr Amseroedd, the revival broke out in 1762 on the day William Williams brought his new hymn book, Caniadau y rhai sydd ar y Môr o Wydr, to Llangeitho; it was marked by singing, rejoicing and ‘leaping for joy’, and whole nights were spent in praise; Williams defended it in two pamphlets, the Llythyr Martha Philopur (1762) and the Atteb Philo-Evangelius (1763), and Daniel Rowland substantially agreed with him.",
          "Yn ôl Drych yr Amseroedd Robert Jones, Rhos-lan, torrodd y diwygiad allan yn 1762 ar y diwrnod y daeth William Williams â’i lyfr emynau newydd, Caniadau y rhai sydd ar y Môr o Wydr, i Langeitho; fe’i nodweddid gan ganu, gorfoledd a ‘llamu o lawenydd’, a threulid nosweithiau cyfan mewn mawl; amddiffynnodd Williams ef mewn dau bamffled, Llythyr Martha Philopur (1762) ac Atteb Philo-Evangelius (1763), ac roedd Daniel Rowland yn cytuno ag ef yn y bôn."),
    url="https://thomascharlesinstitute.com/styled-5/code-4/", lang="en")
CITES["g06-aber-ysbrydcanu"] = dict(short=("Aberystwyth University", "Prifysgol Aberystwyth"), t="“Yr Ysbryd Canu”: Diwygiad Llangeitho, Williams Pantycelyn a’r Emyn",
    by=("Eryn Mant White, Y Traethodydd, October 2013 (Aberystwyth University research portal)", "Eryn Mant White, Y Traethodydd, Hydref 2013 (porth ymchwil Prifysgol Aberystwyth)"),
    note=("The 1762 Llangeitho revival was an important milestone in the revivalist tradition in Wales: it established the long association between the power of hymn-singing and religious revival, and set the model that later revivals sought to recreate.",
          "Roedd diwygiad Llangeitho 1762 yn garreg filltir bwysig yn nhraddodiad y diwygiadau yng Nghymru: sefydlodd y cysylltiad hir rhwng grym canu emynau a diwygiad crefyddol, a gosododd y patrwm y ceisiodd diwygiadau diweddarach ei ail-greu."),
    url="https://research.aber.ac.uk/en/publications/yr-ysbryd-canu-diwygiad-llangeitho-williams-pantycelyn-ar-emyn/", lang="cy")

# ---------- Llansteffan ----------
CITES["g06-cadw-llansteffan"] = dict(short=_CADW, t="Castell Llansteffan", by=_CADW_BY,
    note=("A headland castle overlooking the Tywi estuary and Carmarthen Bay, in one of the most stunning settings in Wales; it controlled an important river crossing on a site defended since prehistoric times, and its stone walls of the late 12th century enclose an Iron Age promontory fort occupied in 600 BC; its massive twin-towered gatehouse was built about 1280.",
          "Castell ar bentir uwchben aber Tywi a Bae Caerfyrddin, yn un o leoliadau mwyaf trawiadol Cymru; rheolai groesfan bwysig ar yr afon ar safle a amddiffynnwyd ers cyn hanes, ac mae ei furiau cerrig o ddiwedd y 12g yn amgáu caer bentir o Oes yr Haearn y bu pobl yn byw ynddi yn 600 CC; codwyd ei borthdy mawr â dau dŵr tua 1280."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-llansteffan", lang="en")
CITES["g06-cadw-lb-ystyffan"] = dict(short=_CADW, t="Church of St Ystyffan, Llansteffan (listed building 9404, Grade II*)", by=_LB_BY,
    note=("The first church here was probably founded about 650, possibly by St Ystyffan; the Normans rebuilt it soon after about 1112; the present nave is of the 13th century and the transepts of the 15th; listed Grade II* as an exceptionally good restored medieval church.",
          "Sefydlwyd yr eglwys gyntaf yma tua 650 mae’n debyg, gan Sant Ystyffan efallai; ailgododd y Normaniaid hi yn fuan wedi tua 1112; mae’r corff presennol o’r 13g a’r croesfeydd o’r 15g; rhestredig Gradd II* fel eglwys ganoloesol eithriadol o dda wedi’i hadfer."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=9404", lang="en")
CITES["g06-cadw-lb-plasllansteffan"] = dict(short=_CADW, t="Y Plas, Llansteffan (listed building 9385, Grade II*)", by=_LB_BY,
    note=("A gentry house of 1788 built for Hugh Mears, on a site probably first settled by Jenkin Lloyd Fychan about 1450; listed Grade II* as a late Georgian gentry house of exceptional quality for the area, with fine 18th-century interior features.",
          "Plasty bonedd o 1788 a godwyd i Hugh Mears, ar safle y bu Jenkin Lloyd Fychan yn byw arno gyntaf tua 1450 mae’n debyg; rhestredig Gradd II* fel plasty bonedd Sioraidd diweddar o ansawdd eithriadol i’r ardal, gyda nodweddion mewnol cain o’r 18g."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=9385", lang="en")
CITES["g06-bbc-llansteffanferry"] = dict(short=("BBC News", "BBC News"), t="007-like ferry takes to water at Ferryside and Llansteffan",
    by=("BBC News", "BBC News"),
    note=("An amphibious boat is to carry people across the Tywi estuary between Ferryside and Llansteffan; the last ferry ceased in the 1950s; the crossing dates back 1,000 years and was popular with tourists from the south Wales valleys in the 19th and early 20th centuries.",
          "Mae cwch amffibaidd i gludo pobl dros aber Tywi rhwng Glan-y-fferi a Llansteffan; daeth y fferi olaf i ben yn y 1950au; mae’r groesfan yn dyddio’n ôl 1,000 o flynyddoedd ac roedd yn boblogaidd gydag ymwelwyr o gymoedd y de yn y 19g a dechrau’r 20g."),
    url="https://www.bbc.co.uk/news/uk-wales-45132027", lang="en")

# ---------- Manorbier ----------
CITES["g06-gerald-manorbier"] = dict(short=("Gerald of Wales", "Gerallt Gymro"), t="The Itinerary through Wales, book I, chapter 12 (Everyman edition, translated by Sir Richard Colt Hoare)",
    by=("Gerald of Wales; Internet Archive full text", "Gerallt Gymro; testun llawn yr Internet Archive"),
    note=("“The castle called Maenor Pyrr, that is, the mansion of Pyrrus”, about three miles from Pembroke, well defended by turrets and bulwarks, with a fish-pond, an orchard, a vineyard and a wood; Gerald concludes that “Maenor Pirr is the pleasantest spot in Wales”. Hoare’s note adds that it was the property of the Barri family and the birthplace of Giraldus.",
          "“Y castell a elwir Maenor Pyrr, sef plasty Pyrrus”, rhyw dair milltir o Benfro, wedi’i amddiffyn yn dda gan dyrau a gwrthgloddiau, gyda phwll pysgod, perllan, gwinllan a choedwig; daw Gerallt i’r casgliad mai “Maenor Pirr yw’r llecyn hyfrytaf yng Nghymru”. Ychwanega nodyn Hoare mai eiddo teulu Barri ydoedd a man geni Gerallt."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")
CITES["g06-cadw-lb-manorbier"] = dict(short=_CADW, t="St James’ Church, Manorbier (listed building 5975, Grade I)", by=_LB_BY,
    note=("The church dates from the 12th century, and Giraldus Cambrensis, of the de Barri family of Manorbier Castle, tells how he took refuge there in 1153; the nave is the earliest part, and the church was greatly enlarged in the following century; it holds a 14th-century de Barri effigy; listed Grade I as one of the most interesting medieval churches in south-west Wales (Dyfed).",
          "Mae’r eglwys o’r 12g, ac mae Gerallt Gymro, o deulu de Barri castell Maenorbŷr, yn adrodd sut y llochesodd yno yn 1153; y corff yw’r rhan gynharaf, a helaethwyd yr eglwys yn fawr yn y ganrif ddilynol; ynddi mae delw de Barri o’r 14g; rhestredig Gradd I fel un o eglwysi canoloesol mwyaf diddorol de-orllewin Cymru (Dyfed)."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=5975", lang="en")

# ---------- Llanarthne: Wallace Garden ----------
CITES["g06-nbgw-wallace"] = dict(short=("National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru"), t="Wallace Garden",
    by=("National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru"),
    note=("The Wallace Garden, laid out with curving paths like the DNA double helix, shows how plant breeding has made many cultivated varieties from wild species; it is named in honour of the Usk-born naturalist Alfred Russel Wallace (1823–1913), whose own work on evolution by natural selection prompted Charles Darwin to publish On the Origin of Species.",
          "Mae Gardd Wallace, a’i llwybrau crwm fel helics dwbl DNA, yn dangos sut y mae bridio planhigion wedi creu llu o fathau o rywogaethau gwyllt; fe’i henwyd er anrhydedd i’r naturiaethwr Alfred Russel Wallace (1823–1913) o Frynbuga, y sbardunodd ei waith ar esblygiad drwy ddethol naturiol Charles Darwin i gyhoeddi On the Origin of Species."),
    url="https://botanicgarden.wales/garden-areas/wallace-garden/", lang="en")

# ---------- Carew: the mill and the castle's history ----------
CITES["g06-cadw-lb-carewmill"] = dict(short=_CADW, t="French Mill and Tidal Barrier, Carew (listed building 6038, Grade II*)", by=_LB_BY,
    note=("The first mention of mills here is in 1541, and of a causeway with floodgates in 1615; the north wheel carries the date 1801, and the main three-storey building may date from 1872–4; it was mainly a corn mill and ceased production in 1937; two undershot wheels each drove three pairs of stones; the mill is the only remaining tidal mill in Wales, managed by the National Park and opened to the public in 1985 after restoration; the tidal barrier, about 150 m long, impounded a pool of over 9 hectares.",
          "Daw’r sôn cyntaf am felinau yma yn 1541, ac am sarn â llifddorau yn 1615; mae’r dyddiad 1801 ar yr olwyn ogleddol, ac efallai fod y prif adeilad tri llawr o 1872–4; melin ŷd oedd hi’n bennaf, a pheidiodd â malu yn 1937; gyrrai dwy olwyn isddwr dri phâr o feini yr un; dyma’r unig felin lanw sy’n weddill yng Nghymru, yng ngofal y Parc Cenedlaethol ac ar agor i’r cyhoedd ers ei hadfer yn 1985; cronnai’r argae llanw, tua 150 m o hyd, bwll o dros 9 hectar."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=6038", lang="en")
CITES["g06-coflein-carewmill"] = dict(short=_COF, t="Carew Tide Mill; French Mill, and Causeway (NPRN 40230)", by=_COF_BY,
    note=("A stately 19th-century corn mill set on a causeway across a tidal creek below Carew Castle; a mill is mentioned in 1541 and the causeway and floodgates in 1615, probably made as both millpond and ornamental lake; two undershot wheels drove six pairs of stones.",
          "Melin ŷd urddasol o’r 19g ar sarn ar draws cilfach lanw islaw castell Caeriw; sonnir am felin yn 1541 ac am y sarn a’r llifddorau yn 1615, a wnaed yn bwll melin ac yn llyn addurnol mae’n debyg; gyrrai dwy olwyn isddwr chwe phâr o feini."),
    url="https://coflein.gov.uk/en/site/40230", lang="en")
CITES["g06-pcnp-carewhistory"] = dict(short=("Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"), t="Castle and Mill History",
    by=("Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro"),
    note=("Gerald de Windsor built the first fortification on the Carew River; much of the present castle is the work of Sir Nicholas de Carew (died 1311); in the late 15th century Sir Rhys ap Thomas (1449–1525) greatly improved and extended it, and was said ‘to rule this corner of Wales like a King’; Sir John Perrot (1530–1592) built the great northern range, with its huge windows overlooking the millpond.",
          "Gerald de Windsor a gododd yr amddiffynfa gyntaf ar afon Caeriw; gwaith Syr Nicholas de Carew (bu farw 1311) yw llawer o’r castell presennol; ddiwedd y 15g gwellodd ac estynnodd Syr Rhys ap Thomas (1449–1525) ef yn fawr, a dywedid ei fod ‘yn rheoli’r gornel hon o Gymru fel brenin’; cododd Syr John Perrot (1530–1592) yr adain ogleddol fawr, a’i ffenestri enfawr yn edrych dros bwll y felin."),
    url="https://www.pembrokeshirecoast.wales/carew-castle/carew-castle-history/", lang="en")

# ---------- Nevern ----------
CITES["g06-cadw-lb-nevern"] = dict(short=_CADW, t="Church of St Brynach, Nevern (listed building 12746, Grade II*)", by=_LB_BY,
    note=("A 15th-century parish church with an earlier tower, much restored in 1864 by R. J. Withers; the broad tower has a battered plinth and a corbelled embattled parapet; the south aisle, once the Trewern-Henllys chapel, is unusually of two storeys with a priest’s chamber in the loft, and its stone rib vaulting is unique in north Pembrokeshire; a cross-inscribed stone with unusual knotting is reused in a south aisle window sill, and another inscribed stone, in Latin and Ogham, is on the adjoining sill, both found in the wall by the stair to the priest’s chamber.",
          "Eglwys blwyf o’r 15g gyda thŵr cynharach, a adferwyd yn helaeth yn 1864 gan R. J. Withers; mae gan y tŵr llydan blinth goleddf a pharapet bylchog ar gorbelau; mae’r eil ddeheuol, capel Trewern-Henllys gynt, yn anarferol o ddeulawr gydag ystafell offeiriad yn y llofft, ac mae ei chromen asennog garreg yn unigryw yng ngogledd sir Benfro; mae carreg â chroes a chlymwaith anarferol wedi’i hailddefnyddio yn sil ffenestr yr eil ddeheuol, a charreg arysgrifedig arall, yn Lladin ac Ogam, ar y sil nesaf, y ddwy wedi’u cael yn y wal wrth y grisiau i ystafell yr offeiriad."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=12746", lang="en")
CITES["g06-coflein-nevernchurch"] = dict(short=_COF, t="St Brynach’s Church, Nevern (NPRN 300317)", by=_COF_BY,
    note=("Thought to be an early medieval clas site: 15th-century documents call its glebe ‘clastir’ and name a sanctuary, the noddfa of St Brynach; in the post-Conquest period the church was an important cult and pilgrimage centre of St Brynach, with eight chapels on the pilgrimage route within the parish; a pilgrimage cross is hewn into natural rock, with a kneeling ledge below; the church houses three early medieval inscribed and incised stones; a 15th-century church with a 12th-century tower with spiral stair and crenellated parapet, restored in 1864.",
          "Credir mai safle clas o’r Oesoedd Canol cynnar ydyw: mae dogfennau o’r 15g yn galw ei thir yn ‘clastir’ ac yn enwi noddfa Sant Brynach; wedi’r Goresgyniad roedd yr eglwys yn ganolfan bwysig i gwlt Brynach ac i bererindod, gydag wyth capel ar lwybr y pererinion o fewn y plwyf; mae croes bererindod wedi’i naddu yn y graig, gyda silff i benlinio oddi tani; yn yr eglwys mae tair carreg arysgrifedig neu gerfiedig o’r Oesoedd Canol cynnar; eglwys o’r 15g gyda thŵr o’r 12g, grisiau tro a pharapet bylchog, a adferwyd yn 1864."),
    url="https://coflein.gov.uk/en/site/300317", lang="en")
CITES["g06-nevernchurch"] = dict(short=("St Brynach’s Church, Nevern", "Eglwys Sant Brynach, Nanhyfer"), t="Ancient & Modern",
    by=("St Brynach’s Church, Nevern (parish website)", "Eglwys Sant Brynach, Nanhyfer (gwefan y plwyf)"),
    note=("Brynach founded this church around AD 540 and founded other churches in west Wales; the early churches were small monasteries, or clas, peopled by monks; the Pilgrims’ Cross above the village is where pilgrims to St Davids prayed for the next stage of their journey.",
          "Sefydlodd Brynach yr eglwys hon tua 540 OC, a sefydlodd eglwysi eraill yng ngorllewin Cymru; mynachlogydd bychain, neu glasau, a mynachod ynddynt oedd yr eglwysi cynnar; wrth Groes y Pererinion uwchben y pentref y gweddïai pererinion i Dyddewi am gam nesaf eu taith."),
    url="https://www.nevern-church.org.uk/ancient-modern/", lang="en")
CITES["g06-dwb-georgeowen"] = dict(short=_DWB, t="OWEN, GEORGE (c. 1552 - 1613), historian, antiquary, and genealogist",
    by=_dwb("Bertie George Charles"),
    note=("Born about 1552 at Henllys in the parish of Nevern, he became lord of Cemais and the most influential squire in north Pembrokeshire, a patron of the Welsh bards and author of The Description of Penbrockshire (1603); he died on 26 August 1613 and lies buried at Nevern.",
          "Fe’i ganed tua 1552 yn Henllys ym mhlwyf Nanhyfer, a daeth yn arglwydd Cemais ac yn sgweier mwyaf dylanwadol gogledd Penfro, yn noddwr i feirdd Cymru ac yn awdur The Description of Penbrockshire (1603); bu farw ar 26 Awst 1613 ac mae’n gorwedd yn Nanhyfer."),
    url="https://biography.wales/article/s-OWEN-GEO-1552", url_cy="https://bywgraffiadur.cymru/article/s-OWEN-GEO-1552")
CITES["g06-geograph-pilgrims"] = dict(short=("Geograph", "Geograph"), t="Pilgrims’ cross, Nevern",
    by=("Natasha Ceridwen de Chroustchoff, Geograph Britain and Ireland, 2005", "Natasha Ceridwen de Chroustchoff, Geograph Britain and Ireland, 2005"),
    note=("A bas-relief cross on an exposed rock face on the Pilgrims’ Way footpath to and from Newport, just outside Nevern; coins are still pushed into the crevices around it.",
          "Croes boglynnog ar wyneb craig agored ar lwybr y Pererinion i Drefdraeth ac oddi yno, ychydig y tu allan i Nanhyfer; mae ceiniogau’n dal i gael eu gwthio i’r holltau o’i chwmpas."),
    url="https://www.geograph.org.uk/photo/204779", lang="en")

# ---------- St Dogmaels ----------
CITES["g06-cadw-lb-stdogabbey"] = dict(short=_CADW, t="Ruins of Abbey of St Mary, St Dogmaels (listed building 13102, Grade I)", by=_LB_BY,
    note=("Founded in 1115 by the FitzMartin family, lords of Cemais, for the Order of Tiron; first built in the earlier 12th century, remodelled in the 13th, altered in the early 14th, and in the early 16th the north transept was given fan vaulting; the walls survive to a good height at the west end, the north wall and the north transept, and several incised stones are collected in the ruins.",
          "Fe’i sefydlwyd yn 1115 gan deulu FitzMartin, arglwyddi Cemais, i Urdd Tiron; fe’i codwyd gyntaf ddechrau’r 12g, ei hailwampio yn y 13g a’i newid ddechrau’r 14g, a dechrau’r 16g cafodd y transept gogleddol gromen wyntyll; mae’r muriau’n sefyll yn uchel yn y pen gorllewinol, y mur gogleddol a’r transept gogleddol, a chasglwyd sawl carreg gerfiedig yn yr adfeilion."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13102", lang="en")
CITES["g06-cadw-lb-stthomas"] = dict(short=_CADW, t="Church of Saint Thomas, St Dogmaels (listed building 13086, Grade II)", by=_LB_BY,
    note=("Parish church of 1848–52 by A. Ashpitel, north of the abbey ruins; at its west end stands the Sagranus stone, of the 5th or 6th century, inscribed in Latin and in Ogham; its brass lectern alludes to the marine and estuary traditions of the people of St Dogmaels.",
          "Eglwys blwyf o 1848–52 gan A. Ashpitel, i’r gogledd o adfeilion yr abaty; yn ei phen gorllewinol saif carreg Sagranus, o’r 5g neu’r 6g, ag arysgrif yn Lladin ac mewn Ogam; mae ei darllenfa bres yn cyfeirio at draddodiadau morol pobl Llandudoch."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13086", lang="en")
CITES["g06-cadw-lb-yfelin"] = dict(short=_CADW, t="Y Felin, St Dogmaels (listed building 13096, Grade II*)", by=_LB_BY,
    note=("Possibly the site of the medieval abbey mill, about 100 m from the abbey ruins; an early 19th-century flour mill, rebuilt in 1825 and fully restored in 1981, with a 16-foot overshot wheel and a full set of working machinery said to date from 1819; listed Grade II* as one of the best surviving water mills in Dyfed.",
          "Efallai ar safle melin ganoloesol yr abaty, tua 100 m o’r adfeilion; melin flawd o ddechrau’r 19g, a ailgodwyd yn 1825 ac a adferwyd yn llawn yn 1981, gydag olwyn ddŵr bargod 16 troedfedd a set lawn o beiriannau gweithio y dywedir eu bod o 1819; rhestredig Gradd II* fel un o’r melinau dŵr gorau sydd wedi goroesi yn Nyfed."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=13096", lang="en")
CITES["g06-gerald-brefi"] = dict(short=("Gerald of Wales", "Gerallt Gymro"), t="The Itinerary through Wales, book II, chapter 4 (Everyman edition, translated by Sir Richard Colt Hoare)",
    by=("Gerald of Wales; Internet Archive full text", "Gerallt Gymro; testun llawn yr Internet Archive"),
    note=("Gerald passed through “Landewi Brevi, that is, the church of David of Brevi, situated on the summit of that hill which had formerly risen up under his feet whilst preaching, during the period of that celebrated synod, when all the bishops, abbots, and clergy of Wales, and many other persons, were collected thither on account of the Pelagian heresy”.",
          "Aeth Gerallt drwy “Landewi Brevi, sef eglwys Dewi ym Mrefi, ar ben y bryn a gododd gynt dan ei draed wrth iddo bregethu, adeg y synod enwog honno, pan gasglwyd yno holl esgobion, abadau a chlerigwyr Cymru, a llawer eraill, oherwydd heresi Pelagius”."),
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt", lang="en")
