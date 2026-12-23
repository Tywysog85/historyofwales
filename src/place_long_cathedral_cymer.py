"""Abaty Cymer, Cymer Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the
cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "cymer". This text takes
the place of the older LONG["cymer"] (place_long_medieval_c.py), GROW["cymer"] (place_grow_medieval_c.py) and
ADD["place:cymer"] (five_b11b.py), which are folded in here; their CITES stay where they were. Cymer Castle, Uchdryd
ab Edwin's mound of 1116, has its own page (place-cymer-castle.html).

New sources, prefix cym-: Monastic Wales (the site record and its events for 1198 and 1209), Eryri National Park,
the Royal Collection record of the chalice, Museum Wales's record of the paten and Hansard for 13 June 1890 (read
14 Dec 2026). House rules (EDITORIAL.md): the princes' patronage told proudly; Llywelyn ap Gruffudd's death not told
here; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["cym-mw-site"] = src(
    "Monastic Wales: Cymer", "Monastic Wales: Cymer", "Site details: Cymer (Abbey), also Cymmer, Mynachlog Faner",
    "Monastic Wales (Bangor, Cardiff, Lampeter and Swansea universities)",
    "Monastic Wales (prifysgolion Bangor, Caerdydd, Llanbed ac Abertawe)",
    "Cistercian, dedicated to the Virgin Mary, in the diocese of Bangor, affiliated to Cwm-hir; founded under Gruffudd ap "
    "Cynan, prince of north Wales (died 1200), and his brother Maredudd ap Cynan, lord of Meirionnydd (died 1212); "
    "benefactors include Llywelyn ab Iorwerth, Hywel ap Gruffudd and Llywelyn ap Gruffudd; 1241 Henry III had some "
    "buildings burned; 1274 Llywelyn ap Gruffudd lent the abbot £12 for the journey to the general chapter at Cîteaux; "
    "1275 and 1279 his headquarters; 1283 occupied by Edward I, who made it his base in the region; 1284 Edward I offered £80 for war damage; Taxatio of 1291 "
    "net income £28 8s 3d; 1323 Edward II confirmed the charter of 1209; 1379 poll tax of 10s for the abbot and 4d for "
    "each of four monks; taken into royal custody 1443 and 1453; rival claimants to the abbacy 1520; Valor Ecclesiasticus "
    "about 1535 net income £51 13s 4d; probably suppressed in March 1537; site leased in May 1558 to John Powes, a royal "
    "servant; the church a 13th-century rectangle of aisled nave and presbytery, the presbytery keeping a piscina, credence "
    "and sedilia and an east wall of three lancets, an aumbry in the north aisle, a west tower of the 14th century that "
    "may have held a bell; little survives of the cloister ranges to the south; the farmhouse to the west may have been "
    "the guest house or abbot’s lodging; chalice and paten found 1890; owned by Cadw and open to the public.",
    "Sistersaidd, wedi’i gysegru i’r Forwyn Fair, yn esgobaeth Bangor, yn gysylltiedig â Chwm-hir; sefydlwyd dan Ruffudd "
    "ap Cynan, tywysog gogledd Cymru (bu farw 1200), a’i frawd Maredudd ap Cynan, arglwydd Meirionnydd (bu farw 1212); "
    "ymhlith y noddwyr mae Llywelyn ab Iorwerth, Hywel ap Gruffudd a Llywelyn ap Gruffudd; 1241 llosgodd Harri III rai o’r "
    "adeiladau; 1274 rhoes Llywelyn ap Gruffudd fenthyg £12 i’r abad i fynd i’r cabidwl cyffredinol yn Cîteaux; 1275 a "
    "1279 ei bencadlys; 1283 meddiannwyd gan Edward I, a’i gwnaeth yn ganolfan iddo yn yr ardal; 1284 cynigiodd Edward I £80 am ddifrod rhyfel; incwm clir y Taxatio "
    "1291 £28 8s 3c; 1323 cadarnhaodd Edward II siarter 1209; 1379 treth y pen o 10s ar yr abad a 4c ar bob un o bedwar "
    "mynach; yn nwylo’r brenin 1443 a 1453; ymgeiswyr croes am yr abadaeth 1520; incwm clir y Valor Ecclesiasticus tua "
    "1535 £51 13s 4c; ei ddiddymu ym Mawrth 1537 mae’n debyg; prydleswyd y safle ym Mai 1558 i John Powes, gwas i’r "
    "brenin; yr eglwys yn betryal o’r 13eg ganrif, corff ag eiliau a phresbyteri, gyda phisgina, bwrdd credens a sedilia a "
    "mur dwyreiniol o dair ffenestr gul, cwpwrdd yn yr eil ogleddol, tŵr gorllewinol o’r 14eg ganrif a allai fod wedi dal "
    "cloch; ychydig sydd ar ôl o resi’r clwysty i’r de; efallai mai’r ffermdy i’r gorllewin oedd y llety gwesteion neu "
    "lety’r abad; cafwyd y cwpan a’r plât yn 1890; eiddo Cadw ac ar agor i’r cyhoedd.",
    url="https://www.monasticwales.org/site/27")

CITES["cym-mw-1198"] = src(
    "Monastic Wales: Cymer 1198", "Monastic Wales: Cymer 1198", "Event: c.1198, foundation of Cymer",
    "Monastic Wales", "Monastic Wales",
    "The Cistercian General Chapter received a request from ‘Grifini’, prince of north Wales (Gruffudd ap Cynan), to build "
    "an abbey of the order; the prince asked again the next year, preparations began, and the new community was "
    "established under Gruffudd and his brother Maredudd ap Cynan; the foundation charter has not survived, but the "
    "charter of 1209 shows the early endowments.",
    "Derbyniodd Cabidwl Cyffredinol y Sistersiaid gais gan ‘Grifini’, tywysog gogledd Cymru (Gruffudd ap Cynan), i godi "
    "abaty o’r urdd; gofynnodd y tywysog eto’r flwyddyn wedyn, dechreuwyd paratoi, a sefydlwyd y gymuned newydd dan "
    "Ruffudd a’i frawd Maredudd ap Cynan; ni oroesodd y siarter sefydlu, ond mae siarter 1209 yn dangos y gwaddolion "
    "cynnar.",
    url="https://monasticwales.org/event/119")

CITES["cym-mw-1209"] = src(
    "Monastic Wales: Cymer 1209", "Monastic Wales: Cymer 1209", "Event: 1209, royal confirmation of Cymer",
    "Monastic Wales", "Monastic Wales",
    "Llywelyn ab Iorwerth, in full control of Gwynedd from 1199, confirmed all grants and privileges hitherto given to "
    "the abbey and offered the monks his protection; he was a strong supporter and valuable benefactor, and in return he "
    "received two of the monks’ horses each year (citing the Calendar of the Charter Rolls and K. Williams-Jones, "
    "‘Llywelyn’s charter to Cymer Abbey in 1209’).",
    "Cadarnhaodd Llywelyn ab Iorwerth, a oedd â Gwynedd gyfan yn ei law o 1199, yr holl roddion a breintiau a gawsai’r "
    "abaty a chynnig ei nawdd i’r mynaich; bu’n gefnogwr cryf ac yn noddwr gwerthfawr, ac yn dâl câi ddau o geffylau’r "
    "mynaich bob blwyddyn.",
    url="https://monasticwales.org/event/287")

CITES["cym-eryri"] = src(
    "Eryri National Park: Cymer Abbey", "Parc Cenedlaethol Eryri: Abaty Cymer", "Cymer Abbey",
    "Eryri National Park Authority", "Awdurdod Parc Cenedlaethol Eryri",
    "The remains stand near Llanelltyd on the edge of Dolgellau; Brut y Tywysogion gives its founding in 1198; the only "
    "monastery established in Meirionnydd; founded under the brothers Gruffudd and Maredudd ap Cynan, grandsons of Owain "
    "Gwynedd; the abbey used land in Gwynedd and Powys for grazing cattle and breeding horses; often linked with the Nannau "
    "family in history and folklore; dissolved in 1537.",
    "Saif yr olion ger Llanelltyd ar gyrion Dolgellau; mae Brut y Tywysogion yn rhoi ei sefydlu yn 1198; yr unig fynachlog "
    "a sefydlwyd ym Meirionnydd; sefydlwyd dan y brodyr Gruffudd a Maredudd ap Cynan, wyrion Owain Gwynedd; defnyddiai’r "
    "abaty dir yng Ngwynedd a Phowys i bori gwartheg a magu ceffylau; cysylltir ef yn aml â theulu Nannau; diddymwyd yn "
    "1537.",
    url="https://eryri.gov.wales/discover/history-and-heritage/castles-and-historic-sites/cymer-abbey/")

CITES["cym-rct-chalice"] = src(
    "Royal Collection: Dolgellau Chalice", "Casgliad Brenhinol: Cwpan Dolgellau", "The Dolgellau Chalice (RCIN 69048)",
    "Royal Collection Trust", "Royal Collection Trust",
    "Silver gilt, 1230–50, 18.3 cm high; signed under the foot by the silversmith Nicholas of ‘Herford’; found with the "
    "paten (RCIN 69049) on the mountainside of Cwm Mynach near Dolgellau in 1890; bought by Baron Schroder in 1892; after a "
    "belated treasure trove inquest it was bequeathed to the Crown on his death in 1910.",
    "Arian euraid, 1230–50, 18.3 cm o uchder; wedi’i lofnodi dan y droed gan yr eurych Nicholas o ‘Herford’; cafwyd gyda’r "
    "plât (RCIN 69049) ar lechwedd Cwm Mynach ger Dolgellau yn 1890; prynwyd gan y Barwn Schroder yn 1892; wedi cwest "
    "trysor hwyr fe’i cymynroddwyd i’r Goron ar ei farw yn 1910.",
    url="https://col.rct.uk/collection/69048/dolgellau-chalice")

CITES["cym-amgueddfa-paten"] = src(
    "Museum Wales: medieval paten", "Amgueddfa Cymru: plât canoloesol", "Medieval silver gilt paten",
    "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
    "Found on 13 February 1890 by Griffith Griffiths and Ellis Jones while prospecting for manganese on the steep, "
    "boulder-strewn east side of Cwm-mynach above Dolgellau; awarded to the Sovereign after a belated treasure trove "
    "inquest, and placed on loan by King George V in the National Museum; silver gilt, 183 mm across.",
    "Cafwyd ar 13 Chwefror 1890 gan Griffith Griffiths ac Ellis Jones wrth chwilio am fanganîs ar ochr ddwyreiniol serth, "
    "garegog Cwm-mynach uwchben Dolgellau; dyfarnwyd i’r Sofran wedi cwest trysor hwyr, a’i roi ar fenthyg gan y Brenin "
    "Siôr V yn yr Amgueddfa Genedlaethol; arian euraid, 183 mm ar draws.",
    url="https://museum.wales/collections/online/object/1c94c8e2-4aee-3e38-9051-25162ba1195c")

CITES["cym-hansard-1890"] = src(
    "Hansard, 13 June 1890", "Hansard, 13 Mehefin 1890", "Treasure trove in Merionethshire, HC Deb 13 June 1890 vol 345 cc851–2",
    "House of Commons", "Tŷ’r Cyffredin",
    "A member asked about ancient plate found on Crown lands in Merionethshire, who should keep it, and whether it bore on "
    "plans for a National Museum for Wales; the Secretary to the Treasury replied that the Treasury Solicitor was in touch "
    "with the Chief Constable about the Crown’s claim to the chalice and paten as treasure trove, that they were in the "
    "hands of Robert Griffith of Dolgellau, who had been told of the claim, and that he was not aware of any proposals for "
    "a National Museum for Wales.",
    "Holodd aelod am hen lestri a gafwyd ar dir y Goron ym Meirionnydd, pwy a ddylai eu cadw, ac a oedd hyn yn ymwneud â "
    "chynlluniau am Amgueddfa Genedlaethol i Gymru; atebodd Ysgrifennydd y Trysorlys fod Cyfreithiwr y Trysorlys mewn "
    "cysylltiad â’r Prif Gwnstabl ynghylch hawl y Goron i’r cwpan a’r plât fel trysor, eu bod yn nwylo Robert Griffith o "
    "Ddolgellau, a hysbyswyd o’r hawl, ac nad oedd yn gwybod am unrhyw gynllun am Amgueddfa Genedlaethol i Gymru.",
    url="https://api.parliament.uk/historic-hansard/commons/1890/jun/13/treasure-trove-in-merioneth-shire")

CITES["cym-brut"] = src(
    "Brut y Tywysogion, 1198–1202", "Brut y Tywysogion, 1198–1202", "Brut y Tywysogion, or The Chronicle of the Princes, years 1198 to 1202",
    "trans. John Williams ab Ithel (1860), at maryjones.us", "cyf. John Williams ab Ithel (1860), ar maryjones.us",
    "1198: ‘the convent of Cwm Hir removed, to settle at Cymmer, in Nannau of Meirionydd’; 1200: Gruffudd son of Cynan, son "
    "of Owain, died ‘after taking upon him the religious habit, at Aberconway’; 1201: Llywelyn son of Iorwerth subdued "
    "Llŷn; 1202: Meirionnydd passed from Maredudd son of Cynan to Howel son of Gruffudd, his nephew.",
    "1198: symudodd cwfaint Cwm-hir i ymsefydlu yng Nghymer, yn Nannau ym Meirionnydd; 1200: bu farw Gruffudd ap Cynan ab "
    "Owain wedi cymryd abid crefydd yn Aberconwy; 1201: darostyngodd Llywelyn ab Iorwerth Lŷn; 1202: aeth Meirionnydd o "
    "law Maredudd ap Cynan i Hywel ap Gruffudd, ei nai.",
    url="https://maryjones.us/ctexts/brut_y_tywysogion.html")

CITES["cym-dwb-gwrgenau"] = src(
    "DWB: Gruffudd ap Gwrgenau", "Y Bywgraffiadur: Gruffudd ap Gwrgenau", "GRUFFUDD ap GWRGENAU, poet",
    "Dictionary of Welsh Biography (David Myrddin Lloyd, 1959)", "Y Bywgraffiadur Cymreig (David Myrddin Lloyd, 1959)",
    "Only two of his works survive: an elegiac awdl to prince Gruffudd ap Cynan ab Owain Gwynedd, who died a monk in "
    "Aberconwy abbey in 1200, which dwells less on lineage, deeds and generosity than on the prince’s moral and spiritual "
    "life, in the spirit of the Church’s teaching; and englynion naming the friends the poet had lost.",
    "Dim ond dau o’i weithiau sydd ar ôl: awdl farwnad i’r tywysog Gruffudd ap Cynan ab Owain Gwynedd, a fu farw’n fynach "
    "yn abaty Aberconwy yn 1200, sy’n rhoi llai o le i’w dras, ei gampau a’i haelioni nag i’w fywyd moesol ac ysbrydol, yn "
    "ysbryd dysgeidiaeth yr Eglwys; ac englynion yn enwi’r cyfeillion a gollodd y bardd.",
    url="https://biography.wales/article/s-GRUF-APG-1200")

LONG["cymer"] = dict(
    en=[
        "Abaty Cymer, Cymer Abbey, stands where the Wnion meets the Mawddach, near Llanelltyd, on the edge of Dolgellau. It "
        "was a house of the Cymry (the Welsh) from its first day to its last: founded under two grandsons of Owain Gwynedd, "
        "given its charter by Llywelyn the Great, and made his headquarters by Llywelyn ap Gruffudd. It was the only "
        "monastery ever founded in Meirionnydd.[[cite:g78-lloyd2-cymer,lp-cymer-coflein,g23-cadw-cymer,g23-mw-cymer,"
        "cym-eryri]]",
        "|| Founded | 1198, by monks from Cwm-hir[[cite:g23-cadw-cymer,g78-lloyd2-cymer]]",
        "|| Patrons | Gruffudd and Maredudd ap Cynan, grandsons of Owain Gwynedd[[cite:cym-mw-site,lp-cymer-coflein,"
        "cym-eryri]]",
        "|| Dedicated to | The Virgin Mary, in the diocese of Bangor[[cite:cym-mw-site,g23-cadw-cymer]]",
        "|| Mother house | Abaty Cwm-hir[[cite:g23-cadw-cymer,g23-mw-cymer]]",
        "|| Charter | From Llywelyn the Great, 1209[[cite:g23-cadw-cymer,g23-mw-cymer]]",
        "|| Dissolved | 1537[[cite:cym-mw-site,cym-eryri]]",
        "|| Treasure | The chalice and paten, found in 1890[[cite:lp-cymer-monwales,cym-rct-chalice]]",
        "|| Today | Grade I listed, in the care of Cadw[[cite:lp-cymer-coflein,g23-cadw-cymer]]",
        "## The Meeting of the Waters",
        "The name Cymer means the meeting of the waters, for the abbey stands at the joining of the Wnion and the Mawddach. "
        "It was also called Mynachlog Faner.[[cite:g23-mw-cymer,g78-lloyd2-cymer]] The place had belonged to princes before "
        "the monks came. On the hill above stood the castle of Uchtryd ab Edwin, lord of Meirionnydd, the castle mound that "
        "Brut y Tywysogion records him building in the year historians date to 1116.[[cite:g78-lloyd2-cymer,cb27-cadw-cymer]] "
        "Cymer Castle keeps its own page; the abbey was built in the valley below it.",
        "From the meeting of the rivers the Mawddach runs on to the sea at Barmouth, so the abbey stood where the road down "
        "the valley met the way inland to Trawsfynydd and the heart of Gwynedd.[[cite:g23-lewis-barmouth,f11b-lewis-llanelltyd]]",
        "## The Grandsons of Owain Gwynedd",
        "About 1198 the General Chapter of the Cistercians, meeting at Cîteaux, received a request from ‘Grifini’, prince of "
        "north Wales, to build an abbey of the order. This was Gruffudd ap Cynan, grandson of Owain Gwynedd. He asked again "
        "the next year, the work was begun, and the new community was settled under Gruffudd and his brother Maredudd ap "
        "Cynan, lord of Meirionnydd.[[cite:cym-mw-1198,cym-mw-site]] Brut y Tywysogion gives the founding in 1198.[[cite:"
        "cym-eryri]]",
        "The monks came from Cwm-hir, in Maelienydd. In 1198 or 1199 Cwm-hir sent out an offshoot to Meirionnydd, where land "
        "was given, by Maredudd ap Cynan, at the meeting of the rivers.[[cite:g78-lloyd2-cymer]] Cwm-hir was a "
        "great house in its own right: founded in 1143 and founded again in 1176 as a daughter of Whitland, it began an "
        "abbey church that would, if ever finished, have been the largest church in Wales, and it was there that Llywelyn ap "
        "Gruffudd was buried in 1282.[[cite:g05-cadw-cwmhir]] So the monks who first prayed at Cymer came from the heart of "
        "the Welsh Cistercian family.",
        "Brut y Tywysogion, the Chronicle of the Princes, sets down the coming of the monks in a single line under the year "
        "1198: ‘the convent of Cwm Hir removed, to settle at Cymmer, in Nannau of Meirionydd’.[[cite:cym-brut]] The first "
        "charter of the brothers has not survived, but the charter of 1209 shows what they gave.[[cite:cym-mw-1198]]",
        "## The Founder Who Became a Monk",
        "Gruffudd ap Cynan did not live long to see his abbey grow. In 1200, the chronicle records, he died at Aberconwy, "
        "‘after taking upon him the religious habit’: the prince who had asked the Cistercians for an abbey ended his own life "
        "as a Cistercian monk.[[cite:cym-brut,cym-dwb-gwrgenau]] The poet Gruffudd ap Gwrgenau sang his elegy, and the "
        "Dictionary of Welsh Biography notes that the poem dwells less on the prince’s lineage, deeds and generosity than on "
        "his moral and spiritual life, in the spirit of the Church’s teaching on the shortness of life and the need to make "
        "peace with God.[[cite:cym-dwb-gwrgenau]] It is an elegy fit for a founder of monks.",
        "His brother Maredudd lived until 1212.[[cite:cym-mw-site]] In 1202 Meirionnydd passed to Gruffudd’s son, Hywel ap "
        "Gruffudd, and Hywel too is named among the benefactors of Cymer, so the founder’s son kept his father’s abbey under "
        "his hand.[[cite:cym-brut,cym-mw-site]]",
        "## Llywelyn the Great’s Charter",
        "By 1199 Llywelyn ab Iorwerth, Llywelyn the Great, held the whole of Gwynedd, and he took Cymer under his wing. In "
        "1209 he granted the abbey its charter, made out to the first abbot, Esau. He confirmed all the grants and privileges "
        "the abbey had been given and took the monks under his protection.[[cite:g23-cadw-cymer,cym-mw-1209,g23-mw-cymer]] "
        "In return the prince received two of the monks’ horses each year.[[cite:cym-mw-1209]]",
        "The charter shows the abbey’s lands lying chiefly in the parishes of Llanfachreth, Llanelltyd, Llanegryn and "
        "Trawsfynydd, with an important grange at Neigwl in Llŷn.[[cite:g78-lloyd2-cymer]] So well did the charter last "
        "that later kings confirmed it too: Edward I, and then Edward II in 1323.[[cite:g23-cadw-cymer,cym-mw-site]]",
        "## Sheep, Cattle and Horses",
        "The Cistercians were pioneering sheep farmers, and the gifts of Maredudd and his brother gave Cymer many a grassy "
        "vale between Trawsfynydd and Machynlleth, where, as the historian J. E. Lloyd wrote, little but the lowing of its "
        "herds and the bleating of its flocks broke the silence of the mountains.[[cite:g78-lloyd2-cymer]] The abbey used "
        "land in Gwynedd and Powys for grazing cattle and for breeding horses, and the horses it sent each year to Llywelyn "
        "were part of that work.[[cite:cym-eryri,cym-mw-1209]]",
        "Other princes of Gwynedd gave to the house as well: Monastic Wales names Hywel ap Gruffudd and Llywelyn ap Gruffudd "
        "among its benefactors.[[cite:cym-mw-site]]",
        "## The Abbey of the Princes",
        "Cymer shared the fortunes of the princes it served. In 1241, in the war that Henry III made on Dafydd ap Llywelyn, "
        "the king had some of its buildings burned.[[cite:cym-mw-site]] The house recovered, and under Llywelyn ap Gruffudd, "
        "Prince of Wales, it was close to the centre of power. In 1274 Llywelyn lent the abbot £12 to travel to the general "
        "chapter at Cîteaux, and in 1275 and again in 1279 he made the abbey his headquarters.[[cite:g78-lloyd2-cymer,"
        "g23-cadw-cymer,g23-mw-cymer]]",
        "When the prince’s war was lost, the abbey paid for its loyalty. Edward I occupied it in 1283 and made it his base "
        "in the region.[[cite:cym-mw-site]] In 1284 Edward offered the monks "
        "£80 for the damage done in the war.[[cite:cym-mw-site]] When the Church’s wealth was assessed in 1291, Cymer’s net "
        "income was set at £28 8s 3d, a small sum beside the great abbeys of the south.[[cite:cym-mw-site]]",
        "## The Church of Cymer",
        "The church shows the plainness the Cistercians prized. It is a simple rectangle of the thirteenth century, an aisled "
        "nave and an eastern presbytery with no transepts, the monks’ choir and presbytery taken into the nave.[[cite:"
        "cym-mw-site,lp-cymer-coflein]] Coflein calls its considerable remains of church and tower conspicuously plain, "
        "secluded and austere.[[cite:lp-cymer-coflein]]",
        "In the presbytery the piscina, where the vessels of the Mass were washed, survives with a credence table and the "
        "sedilia, the stone seats of the priests, and the east wall keeps its three tall lancet windows. There is an aumbry, a "
        "wall cupboard, in the north aisle.[[cite:cym-mw-site]] A west tower was added in the fourteenth century, and it may "
        "have held a bell.[[cite:g23-cadw-cymer,cym-mw-site]] The foundations of the cloister lie to the south, and to the "
        "west stand the abbot’s lodgings and the abbey farmhouse, much restored, which may once have been the guest house.[[cite:"
        "lp-cymer-coflein,cym-mw-site]]",
        "## The Last Centuries",
        "Cymer was always a small community. In 1379 the poll tax charged 10s on the abbot and 4d on each of four monks.[[cite:"
        "cym-mw-site]] In 1443 and again in 1453 the house was taken into royal keeping, and in 1520 there were rival "
        "claimants to the abbacy.[[cite:cym-mw-site]] About 1535 the king’s valuers set its net income at £51 13s 4d.[[cite:"
        "cym-mw-site]]",
        "## The Dissolution",
        "The abbey was suppressed in March 1537, and it was then counted among the small houses of the "
        "kingdom.[[cite:cym-mw-site,cym-eryri]] Its last abbot, Lewis Thomas, became suffragan bishop of Shrewsbury in "
        "1537.[[cite:g23-cadw-cymer]] After the abbey was dissolved its lands joined the parish of St Illtud at "
        "Llanelltyd, and in May 1558 the site was leased to John Powes, a royal servant.[[cite:lp-cymer-coflein,cym-mw-site]]",
        "## The Hidden Chalice",
        "Before the end the monks hid their finest treasure, a thirteenth-century chalice and paten of silver gilt.[[cite:"
        "lp-cymer-monwales]] They lay hidden for more than three and a half centuries. On 13 February 1890 two men, Griffith "
        "Griffiths and Ellis Jones, prospecting for manganese on the steep, boulder-strewn side of Cwm-y-mynach above "
        "Dolgellau, found them under a stone.[[cite:cym-amgueddfa-paten,lp-cymer-monwales]]",
        "The chalice dates from 1230–50 and stands 18.3 cm high. Under its foot the silversmith signed his name, Nicholas of "
        "‘Herford’.[[cite:cym-rct-chalice]] On 13 June 1890 the find was raised in the House of Commons: the Treasury was "
        "pressing the Crown’s claim to the chalice and paten as treasure trove, and a member asked whether the find bore on plans for "
        "a National Museum for Wales, though no such museum yet existed.[[cite:cym-hansard-1890]] The pieces were bought by "
        "Baron Schroder in 1892 and, after a belated treasure trove inquest, came to the Crown on his death in 1910.[[cite:"
        "cym-rct-chalice]] King George V placed them on loan in the National Museum of Wales, and they are now in Cardiff, "
        "the treasure of Cymer in the very museum that was asked about in 1890.[[cite:cym-amgueddfa-paten,lp-cymer-monwales]]",
        "## Across the River from the Abbey",
        "The monks’ world did not end at the abbey walls. Across the Mawddach, nearly opposite the ruins, stands the church "
        "of Llanelltyd, and in 1841 its parish had 504 people. It stretched for nearly five miles from the church, with fine "
        "meadow and arable land, and an Act of 1809 had enclosed 4,164 acres of its common.[[cite:f11b-lewis-llanelltyd]]",
        "The river was a road as well as a boundary. Vessels of up to twenty tons could come up the Mawddach as far as "
        "Maesygarnedd, a quarter of a mile from the village, and three and a half miles away, near the road to Trawsfynydd, "
        "the falls of Rhaeadr Ddu drew travellers into the hills.[[cite:f11b-lewis-llanelltyd]]",
        "Old families had their houses here, and the abbey is often linked with the Nannau family in history and "
        "lore; the chronicle itself had placed the abbey ‘in Nannau of Meirionydd’.[[cite:cym-eryri,cym-brut]] Dôl-uwch-Eogrŷd was built by one of the Nanney family of Nannau, and when it was rebuilt a "
        "stone from the old house was set in its new front, carved with the words ‘Non Domus Dominum, sed Dominus Domum’: "
        "not the house the master, but the master the house.[[cite:f11b-lewis-llanelltyd]]",
        "## The Library of Hengwrt",
        "Among the houses of the parish Lewis named Hengwrt first, and Hengwrt holds one of the proudest stories in the "
        "history of Welsh learning.[[cite:f11b-lewis-llanelltyd]] Robert Vaughan, born at Gwengraig near Dolgellau about "
        "1592, was the grandson of Edward Owen of Hengwrt, and he made his home there.[[cite:f11b-dwb-rvaughan]]",
        "At Hengwrt he gathered the finest collection of Welsh manuscripts ever brought together by one person. He wrote to "
        "the scholars of his age, from Dr John Davies of Mallwyd to John Selden and Archbishop James Ussher, and in 1658 the "
        "manuscripts of John Jones of Gellilyfdy came into his hands. The poets Rhys and Siôn Cain, whom he owned as his "
        "teachers in the lore of pedigrees, were among his friends, and the catalogue he made of his own library still "
        "survives in the National Library as NLW MS 9095B.[[cite:f11b-dwb-rvaughan]] He copied old texts, studied the early "
        "history of Wales and turned Brut y Tywysogion, the Chronicle of the Princes, into English. In 1662 he published at "
        "Oxford a small book, British Antiquities Revived, with a tract on the Five Royal Tribes of Wales.[[cite:"
        "f11b-dwb-rvaughan]]",
        "The treasures of Hengwrt are the oldest books of the Cymry. The Black Book of Carmarthen, written by one scribe "
        "before and about 1250, lay at Hengwrt before it passed to Peniarth, and in 1904 Sir John Williams bought it for "
        "£5,500.[[cite:nlw-black]] The Book of Taliesin, copied by a single scribe in the first half of the fourteenth "
        "century, was at Hengwrt by 1655.[[cite:nlw-taliesin]] The White Book of Rhydderch, written in the middle of the "
        "fourteenth century by five scribes, at Strata Florida, came to Hengwrt by way of John Jones of "
        "Gellilyfdy.[[cite:nlw-white]] The Book of Aneirin, which holds Y Gododdin, was there too.[[cite:nlw-aneirin]] So was "
        "a copy of the History of Gruffudd ap Cynan written in the second half of the thirteenth century, once Hengwrt MS 406 "
        "and now Peniarth MS 17.[[cite:nlw-pen17]]",
        "The library stayed at Hengwrt, in the abbey’s own parish, until 1859, when it passed by will to W. W. E. Wynne of "
        "Peniarth. In May 1904 Sir John Williams agreed to buy the Hengwrt-Peniarth library for Aberystwyth, and that purchase helped to "
        "decide that the National Library of Wales would be built there.[[cite:f11b-dwb-rvaughan,ms-nlw-peniarth-1904]] Vaughan’s son Howell lived "
        "at Vanner, a house that carries the old name of the abbey itself, Mynachlog Faner, and was sheriff of Meirionnydd in "
        "1671.[[cite:f11b-dwb-rvaughan]]",
        "## Down the Mawddach",
        "The river that flows past the abbey is the Mawddach, or Maw, and Barmouth at its mouth takes its Welsh name, "
        "Aber-Maw, from it. Samuel Lewis praised the ride down the valley between Dolgellau and Barmouth as holding a finer "
        "range of scenery than could be found within the same distance anywhere.[[cite:g23-lewis-barmouth]] Below Dolgellau "
        "the river opens into a wide estuary, where ships were built at Barmouth and timber, copper and lead ore and slates "
        "went out by sea. In 1867 the Cambrian Railways carried their coast line across the mouth on a timber viaduct, the "
        "longest timber estuarine bridge in Britain.[[cite:g23-lewis-barmouth,g23-coflein-barmouthbridge]]",
        "The old railway along the south bank of the estuary is now the Mawddach Trail, 9.5 miles of path for walkers and "
        "cyclists from Dolgellau to Barmouth, ending over the railway bridge across the mouth of the estuary.[[cite:"
        "g73-mawddachtrail]]",
        "## Visiting Cymer",
        "The ruins are Grade I listed and in Cadw’s care, beside the old abbey farmhouse, a short walk from the village of "
        "Llanelltyd.[[cite:lp-cymer-coflein,g23-cadw-cymer,cym-eryri]] Walk the length of the plain church from the west "
        "tower to the three lancets of the east wall, look for the piscina and sedilia in the presbytery, and then look up "
        "at the hill above, where Uchtryd ab Edwin’s castle mound still stands.[[cite:cym-mw-site,cb27-cadw-cymer]]",
        "So the valley where the meeting waters gave the abbey its name holds the whole story of a Welsh house: founded by "
        "the grandsons of Owain Gwynedd, given its charter by Llywelyn the Great, made the headquarters of Llywelyn ap "
        "Gruffudd, and keeping its chalice hidden in the hills until the National Museum of Wales could receive it. Four "
        "centuries after the monks, the same parish became the home of the greatest library of Welsh manuscripts, the "
        "treasure that now lies in the National Library of Wales.[[cite:g78-lloyd2-cymer,g23-mw-cymer,lp-cymer-monwales,"
        "f11b-dwb-rvaughan]]",
        "-> place-cymer-castle.html | Cymer Castle, Uchdryd ab Edwin’s castle of 1116",
        "-> place-cwmhir.html | Abbey Cwm-hir, Cymer’s mother house",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "-> town-dolgellau.html | Dolgellau",
        "-> place-national-museum-cardiff.html | National Museum Cardiff, home of the chalice",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Abaty Cymer lle mae’r Wnion yn cwrdd â’r Fawddach, ger Llanelltyd, ar gyrion Dolgellau. Tŷ Cymreig ydoedd o’r "
        "dydd cyntaf hyd yr olaf: fe’i sefydlwyd dan ddau o wyrion Owain Gwynedd, cafodd ei siarter gan Lywelyn Fawr, a "
        "gwnaeth Llywelyn ap Gruffudd ef yn bencadlys iddo. Hon oedd yr unig fynachlog a sefydlwyd erioed ym Meirionnydd.[[cite:"
        "g78-lloyd2-cymer,lp-cymer-coflein,g23-cadw-cymer,g23-mw-cymer,cym-eryri]]",
        "|| Sefydlwyd | 1198, gan fynaich o Gwm-hir[[cite:g23-cadw-cymer,g78-lloyd2-cymer]]",
        "|| Noddwyr | Gruffudd a Maredudd ap Cynan, wyrion Owain Gwynedd[[cite:cym-mw-site,lp-cymer-coflein,cym-eryri]]",
        "|| Cysegrwyd i | Y Forwyn Fair, yn esgobaeth Bangor[[cite:cym-mw-site,g23-cadw-cymer]]",
        "|| Mam-dŷ | Abaty Cwm-hir[[cite:g23-cadw-cymer,g23-mw-cymer]]",
        "|| Siarter | Gan Lywelyn Fawr, 1209[[cite:g23-cadw-cymer,g23-mw-cymer]]",
        "|| Diddymwyd | 1537[[cite:cym-mw-site,cym-eryri]]",
        "|| Trysor | Y cwpan cymun a’r plât, a gafwyd yn 1890[[cite:lp-cymer-monwales,cym-rct-chalice]]",
        "|| Heddiw | Rhestredig Gradd I, yng ngofal Cadw[[cite:lp-cymer-coflein,g23-cadw-cymer]]",
        "## Cymer y Dyfroedd",
        "Ystyr yr enw Cymer yw cyfarfod y dyfroedd, oherwydd saif yr abaty lle mae’r Wnion a’r Fawddach yn uno. Fe’i gelwid "
        "hefyd Mynachlog Faner.[[cite:g23-mw-cymer,g78-lloyd2-cymer]] Bu’r lle’n eiddo i dywysogion cyn i’r mynaich ddod. Ar y "
        "bryn uwchben safai castell Uchtryd ab Edwin, arglwydd Meirionnydd, y domen y mae Brut y Tywysogion yn cofnodi iddo’i "
        "chodi yn y flwyddyn a ddyddir gan haneswyr i 1116.[[cite:g78-lloyd2-cymer,cb27-cadw-cymer]] Mae gan Gastell Cymer ei "
        "dudalen ei hun; codwyd yr abaty yn y dyffryn islaw iddo.",
        "O gyfarfod yr afonydd llifa’r Fawddach ymlaen i’r môr yn y Bermo, felly safai’r abaty lle cyfarfyddai ffordd y "
        "dyffryn â’r ffordd i’r mewndir tua Thrawsfynydd a chalon Gwynedd.[[cite:g23-lewis-barmouth,f11b-lewis-llanelltyd]]",
        "## Wyrion Owain Gwynedd",
        "Tua 1198 derbyniodd Cabidwl Cyffredinol y Sistersiaid, yn cyfarfod yn Cîteaux, gais gan ‘Grifini’, tywysog gogledd "
        "Cymru, i godi abaty o’r urdd. Gruffudd ap Cynan oedd hwn, ŵyr Owain Gwynedd. Gofynnodd eto’r flwyddyn wedyn, "
        "dechreuwyd y gwaith, a sefydlwyd y gymuned newydd dan Ruffudd a’i frawd Maredudd ap Cynan, arglwydd "
        "Meirionnydd.[[cite:cym-mw-1198,cym-mw-site]] Mae Brut y Tywysogion yn rhoi’r sefydlu yn 1198.[[cite:cym-eryri]]",
        "O Gwm-hir, ym Maelienydd, y daeth y mynaich. Yn 1198 neu 1199 anfonodd Cwm-hir gangen i Feirionnydd, lle rhoddwyd "
        "tir, gan Faredudd ap Cynan, wrth gyfarfod yr afonydd.[[cite:g78-lloyd2-cymer]] Roedd Cwm-hir yn dŷ mawr "
        "ynddo’i hun: fe’i sefydlwyd yn 1143 a’i sefydlu eto yn 1176 yn ferch i Hendy-gwyn, dechreuodd godi eglwys abaty a "
        "fyddai, pe bai wedi’i gorffen, yn eglwys fwyaf Cymru, ac yno y claddwyd Llywelyn ap Gruffudd yn 1282.[[cite:"
        "g05-cadw-cwmhir]] Felly daeth y mynaich a weddïodd gyntaf yng Nghymer o galon teulu Sistersaidd Cymru.",
        "Mae Brut y Tywysogion yn cofnodi dyfodiad y mynaich mewn un llinell dan y flwyddyn 1198: symudodd cwfaint Cwm-hir "
        "i ymsefydlu yng Nghymer, yn Nannau ym Meirionnydd.[[cite:cym-brut]] Ni oroesodd siarter gyntaf y brodyr, ond mae "
        "siarter 1209 yn dangos yr hyn a roesant.[[cite:cym-mw-1198]]",
        "## Y Sylfaenydd a Aeth yn Fynach",
        "Ni chafodd Gruffudd ap Cynan fyw yn hir i weld ei abaty’n tyfu. Yn 1200, medd y cronicl, bu farw yn Aberconwy wedi "
        "cymryd abid crefydd: bu farw’r tywysog a ofynnodd i’r Sistersiaid am abaty yn fynach Sistersaidd ei hun.[[cite:"
        "cym-brut,cym-dwb-gwrgenau]] Canodd y bardd Gruffudd ap Gwrgenau ei farwnad, ac mae’r Bywgraffiadur yn nodi bod y "
        "gerdd yn rhoi llai o le i dras, campau a haelioni’r tywysog nag i’w fywyd moesol ac ysbrydol, yn ysbryd dysgeidiaeth "
        "yr Eglwys am fyrder bywyd a’r angen i gymodi â Duw.[[cite:cym-dwb-gwrgenau]] Marwnad addas i sylfaenydd mynaich yw "
        "hi.",
        "Bu ei frawd Maredudd fyw hyd 1212.[[cite:cym-mw-site]] Yn 1202 aeth Meirionnydd i fab Gruffudd, Hywel ap Gruffudd, "
        "ac enwir Hywel hefyd ymhlith noddwyr Cymer, felly cadwodd mab y sylfaenydd abaty ei dad dan ei law.[[cite:cym-brut,"
        "cym-mw-site]]",
        "## Siarter Llywelyn Fawr",
        "Erbyn 1199 roedd Gwynedd gyfan yn llaw Llywelyn ab Iorwerth, Llywelyn Fawr, a chymerodd Gymer dan ei adain. Yn 1209 "
        "rhoddodd siarter i’r abaty, wedi’i gwneud i’r abad cyntaf, Esau. Cadarnhaodd yr holl roddion a breintiau a gawsai’r "
        "abaty a chymryd y mynaich dan ei nawdd.[[cite:g23-cadw-cymer,cym-mw-1209,g23-mw-cymer]] Yn dâl câi’r tywysog ddau o "
        "geffylau’r mynaich bob blwyddyn.[[cite:cym-mw-1209]]",
        "Mae’r siarter yn dangos tiroedd yr abaty’n gorwedd yn bennaf ym mhlwyfi Llanfachreth, Llanelltyd, Llanegryn a "
        "Thrawsfynydd, gyda maenor bwysig yn Neigwl yn Llŷn.[[cite:g78-lloyd2-cymer]] Cymaint oedd grym y siarter nes i "
        "frenhinoedd diweddarach ei chadarnhau hefyd: Edward I, ac yna Edward II yn 1323.[[cite:g23-cadw-cymer,cym-mw-site]]",
        "## Defaid, Gwartheg a Cheffylau",
        "Roedd y Sistersiaid yn arloeswyr ffermio defaid, a rhoddodd haelioni Maredudd a’i frawd lawer cwm glaswelltog rhwng "
        "Trawsfynydd a Machynlleth i Gymer, lle, chwedl yr hanesydd J. E. Lloyd, nad oedd ond brefu ei wartheg a’i ddefaid yn "
        "torri ar ddistawrwydd y mynyddoedd.[[cite:g78-lloyd2-cymer]] Defnyddiai’r abaty dir yng Ngwynedd a Phowys i bori "
        "gwartheg ac i fagu ceffylau, ac roedd y ceffylau a anfonai bob blwyddyn at Lywelyn yn rhan o’r gwaith hwnnw.[[cite:"
        "cym-eryri,cym-mw-1209]]",
        "Rhoddodd tywysogion eraill Gwynedd i’r tŷ hefyd: mae Monastic Wales yn enwi Hywel ap Gruffudd a Llywelyn ap Gruffudd "
        "ymhlith ei noddwyr.[[cite:cym-mw-site]]",
        "## Abaty’r Tywysogion",
        "Rhannai Cymer ffawd y tywysogion a wasanaethai. Yn 1241, yn y rhyfel a wnaeth Harri III ar Ddafydd ap Llywelyn, "
        "llosgodd y brenin rai o’i adeiladau.[[cite:cym-mw-site]] Daeth y tŷ drwyddi, a than Lywelyn ap Gruffudd, Tywysog "
        "Cymru, roedd yn agos at ganol y grym. Yn 1274 rhoddodd Llywelyn fenthyg £12 i’r abad i deithio i’r cabidwl "
        "cyffredinol yn Cîteaux, ac yn 1275 ac eto yn 1279 gwnaeth yr abaty yn bencadlys iddo.[[cite:g78-lloyd2-cymer,"
        "g23-cadw-cymer,g23-mw-cymer]]",
        "Pan gollwyd rhyfel y tywysog, talodd yr abaty am ei deyrngarwch. Meddiannodd Edward I ef yn 1283 a’i wneud yn "
        "ganolfan iddo yn yr ardal.[[cite:cym-mw-site]] Yn 1284 cynigiodd Edward £80 i’r "
        "mynaich am y difrod a wnaed yn y rhyfel.[[cite:cym-mw-site]] Pan aseswyd cyfoeth yr Eglwys yn 1291, gosodwyd incwm "
        "clir Cymer yn £28 8s 3c, swm bach wrth ymyl abatai mawr y de.[[cite:cym-mw-site]]",
        "## Eglwys Cymer",
        "Mae’r eglwys yn dangos y symlrwydd a drysorai’r Sistersiaid. Petryal syml o’r drydedd ganrif ar ddeg ydyw, corff ag "
        "eiliau a phresbyteri dwyreiniol heb groesau, a chôr y mynaich a’r presbyteri wedi’u cymryd i’r corff.[[cite:"
        "cym-mw-site,lp-cymer-coflein]] Geilw Coflein ei olion sylweddol o eglwys a thŵr yn hynod blaen, yn ddiarffordd ac yn "
        "llym.[[cite:lp-cymer-coflein]]",
        "Yn y presbyteri mae’r pisgina, lle golchid llestri’r Offeren, wedi goroesi gyda bwrdd credens a’r sedilia, seddau "
        "carreg yr offeiriaid, ac mae’r mur dwyreiniol yn cadw ei dair ffenestr gul dal. Mae cwpwrdd yn y mur yn yr eil "
        "ogleddol.[[cite:cym-mw-site]] Ychwanegwyd tŵr gorllewinol yn y bedwaredd ganrif ar ddeg, ac efallai iddo ddal "
        "cloch.[[cite:g23-cadw-cymer,cym-mw-site]] Mae sylfeini’r clwysty i’r de, ac i’r gorllewin saif llety’r abad a "
        "ffermdy’r abaty, wedi’u hadfer yn helaeth, a allai fod unwaith yn llety’r gwesteion.[[cite:lp-cymer-coflein,"
        "cym-mw-site]]",
        "## Y Canrifoedd Olaf",
        "Cymuned fach fu Cymer erioed. Yn 1379 codwyd treth y pen o 10s ar yr abad a 4c ar bob un o bedwar mynach.[[cite:"
        "cym-mw-site]] Yn 1443 ac eto yn 1453 cymerwyd y tŷ i ofal y brenin, ac yn 1520 roedd ymgeiswyr croes am yr "
        "abadaeth.[[cite:cym-mw-site]] Tua 1535 gosododd prisiwyr y brenin ei incwm clir yn £51 13s 4c.[[cite:cym-mw-site]]",
        "## Y Diddymu",
        "Diddymwyd yr abaty ym Mawrth 1537, ac fe’i cyfrifid bryd hynny ymhlith tai bychain y deyrnas.[[cite:"
        "cym-mw-site,cym-eryri]] Daeth ei abad olaf, Lewis Thomas, yn esgob cynorthwyol Amwythig yn 1537.[[cite:"
        "g23-cadw-cymer]] Wedi diddymu’r abaty aeth ei diroedd yn rhan o blwyf Illtud yn Llanelltyd, ac ym Mai 1558 "
        "prydleswyd y safle i John Powes, gwas i’r brenin.[[cite:lp-cymer-coflein,cym-mw-site]]",
        "## Y Cwpan Cudd",
        "Cyn y diwedd cuddiodd y mynaich eu trysor gorau, cwpan cymun a phlât o arian euraid o’r drydedd ganrif ar ddeg.[[cite:"
        "lp-cymer-monwales]] Buont ynghudd am fwy na thair canrif a hanner. Ar 13 Chwefror 1890 cafodd dau ddyn, Griffith "
        "Griffiths ac Ellis Jones, a oedd yn chwilio am fanganîs ar ochr serth, garegog Cwm-y-mynach uwchben Dolgellau, hwy "
        "dan garreg.[[cite:cym-amgueddfa-paten,lp-cymer-monwales]]",
        "Mae’r cwpan yn dyddio o 1230–50 ac yn 18.3 cm o uchder. Dan ei droed llofnododd yr eurych ei enw, Nicholas o "
        "‘Herford’.[[cite:cym-rct-chalice]] Ar 13 Mehefin 1890 codwyd y darganfyddiad yn Nhŷ’r Cyffredin: roedd y Trysorlys yn "
        "pwyso hawl y Goron i’r cwpan a’r plât fel trysor, a gofynnodd aelod a oedd a wnelo’r darganfyddiad â chynlluniau am Amgueddfa Genedlaethol i Gymru, "
        "er nad oedd y fath amgueddfa’n bod eto.[[cite:cym-hansard-1890]] Prynwyd y ddau gan y Barwn Schroder yn 1892 ac, "
        "wedi cwest trysor hwyr, daethant i’r Goron ar ei farw yn 1910.[[cite:cym-rct-chalice]] Rhoddodd y Brenin Siôr V hwy "
        "ar fenthyg yn Amgueddfa Genedlaethol Cymru, ac maent heddiw yng Nghaerdydd, trysor Cymer yn yr union amgueddfa y holwyd "
        "amdani yn 1890.[[cite:cym-amgueddfa-paten,lp-cymer-monwales]]",
        "## Dros yr Afon o’r Abaty",
        "Nid oedd byd y mynaich yn gorffen wrth furiau’r abaty. Dros y Fawddach, bron gyferbyn â’r adfeilion, saif eglwys "
        "Llanelltyd, ac yn 1841 roedd 504 o bobl yn y plwyf. Ymestynnai bron bum milltir o’r eglwys, gyda thir gwair a thir âr "
        "da, ac roedd Deddf 1809 wedi cau 4,164 erw o’i dir comin.[[cite:f11b-lewis-llanelltyd]]",
        "Roedd yr afon yn ffordd yn ogystal â ffin. Gallai llongau hyd at ugain tunnell ddod i fyny’r Fawddach cyn belled â "
        "Maesygarnedd, chwarter milltir o’r pentref, a thair milltir a hanner i ffwrdd, ger y ffordd i Drawsfynydd, denai "
        "Rhaeadr Ddu deithwyr i’r bryniau.[[cite:f11b-lewis-llanelltyd]]",
        "Roedd gan hen deuluoedd eu tai yma, a chysylltir yr abaty’n aml â theulu Nannau; gosodasai’r cronicl ei hun yr abaty yn Nannau ym Meirionnydd.[[cite:cym-eryri,cym-brut]] Codwyd "
        "Dôl-uwch-Eogrŷd gan un o deulu Nanney o Nannau, a phan ailgodwyd ef gosodwyd carreg o’r hen dŷ yn ei ffrynt newydd, "
        "wedi’i cherfio â’r geiriau ‘Non Domus Dominum, sed Dominus Domum’: nid y tŷ sy’n gwneud y meistr, ond y meistr y "
        "tŷ.[[cite:f11b-lewis-llanelltyd]]",
        "## Llyfrgell Hengwrt",
        "Ymhlith tai’r plwyf Hengwrt a enwodd Lewis gyntaf, ac yn Hengwrt mae un o’r hanesion balchaf yn hanes dysg "
        "Cymru.[[cite:f11b-lewis-llanelltyd]] Roedd Robert Vaughan, a aned yng Ngwengraig ger Dolgellau tua 1592, yn ŵyr i "
        "Edward Owen o Hengwrt, a gwnaeth ei gartref yno.[[cite:f11b-dwb-rvaughan]]",
        "Yn Hengwrt casglodd y casgliad gorau o lawysgrifau Cymraeg a ddygwyd ynghyd erioed gan un person. Gohebai ag "
        "ysgolheigion ei oes, o Dr John Davies o Fallwyd hyd John Selden a’r Archesgob James Ussher, ac yn 1658 daeth "
        "llawysgrifau John Jones o Gellilyfdy i’w ddwylo. Roedd y beirdd Rhys a Siôn Cain, a gydnabu’n athrawon iddo yn nysg "
        "yr achau, ymhlith ei gyfeillion, ac mae’r catalog a wnaeth o’i lyfrgell ei hun wedi goroesi yn y Llyfrgell "
        "Genedlaethol fel LlGC 9095B.[[cite:f11b-dwb-rvaughan]] Copïodd hen destunau, astudiodd hanes cynnar Cymru a throi "
        "Brut y Tywysogion i’r Saesneg. Yn 1662 cyhoeddodd yn Rhydychen lyfr bach, British Antiquities Revived, gyda thraethawd "
        "ar Bum Llwyth Brenhinol Cymru.[[cite:f11b-dwb-rvaughan]]",
        "Trysorau Hengwrt yw llyfrau hynaf y Cymry. Bu Llyfr Du Caerfyrddin, a ysgrifennwyd gan un ysgrifydd cyn tua 1250 ac "
        "oddeutu hynny, yn Hengwrt cyn iddo fynd i Beniarth, ac yn 1904 prynodd Syr John Williams ef am £5,500.[[cite:"
        "nlw-black]] Roedd Llyfr Taliesin, a gopïwyd gan un ysgrifydd yn hanner cyntaf y bedwaredd ganrif ar ddeg, yn Hengwrt "
        "erbyn 1655.[[cite:nlw-taliesin]] Daeth Llyfr Gwyn Rhydderch, a ysgrifennwyd yng nghanol y bedwaredd ganrif ar ddeg "
        "gan bum ysgrifydd, yn Ystrad Fflur, i Hengwrt drwy John Jones o Gellilyfdy.[[cite:nlw-white]] Roedd "
        "Llyfr Aneirin, sy’n cynnwys Y Gododdin, yno hefyd.[[cite:nlw-aneirin]] Felly hefyd gopi o Hanes Gruffudd ap Cynan a "
        "ysgrifennwyd yn ail hanner y drydedd ganrif ar ddeg, Llawysgrif Hengwrt 406 gynt a Llawysgrif Peniarth 17 "
        "heddiw.[[cite:nlw-pen17]]",
        "Arhosodd y llyfrgell yn Hengwrt, ym mhlwyf yr abaty ei hun, hyd 1859, pan aeth drwy ewyllys i W. W. E. Wynne o "
        "Beniarth. Ym mis Mai 1904 cytunodd Syr John Williams i brynu llyfrgell Hengwrt-Peniarth i Aberystwyth, a helpodd y pryniant hwnnw "
        "benderfynu mai yno y codid Llyfrgell Genedlaethol Cymru.[[cite:f11b-dwb-rvaughan,ms-nlw-peniarth-1904]] Roedd mab Vaughan, Howell, yn byw "
        "yn y Faner, tŷ sy’n cadw hen enw’r abaty ei hun, Mynachlog Faner, ac roedd yn siryf Meirionnydd yn 1671.[[cite:"
        "f11b-dwb-rvaughan]]",
        "## I Lawr y Fawddach",
        "Yr afon sy’n llifo heibio i’r abaty yw’r Fawddach, neu’r Maw, ac mae’r Bermo wrth ei cheg yn cael ei henw Cymraeg, "
        "Aber-Maw, ganddi. Canmolodd Samuel Lewis y daith i lawr y dyffryn rhwng Dolgellau a’r Bermo am fod ynddi olygfeydd "
        "gwell nag a geid o fewn yr un pellter yn unman.[[cite:g23-lewis-barmouth]] Islaw Dolgellau mae’r afon yn agor yn "
        "aber lydan, lle codid llongau yn y Bermo ac yr âi coed, mwyn copr a phlwm a llechi allan ar y môr. Yn 1867 cariodd "
        "Rheilffyrdd y Cambrian eu lein arfordirol ar draws y geg ar draphont bren, y bont bren hwyaf dros aber ym "
        "Mhrydain.[[cite:g23-lewis-barmouth,g23-coflein-barmouthbridge]]",
        "Mae’r hen reilffordd ar hyd glan ddeheuol yr aber bellach yn Llwybr Mawddach, 9.5 milltir o lwybr i gerddwyr a "
        "beicwyr o Ddolgellau i’r Bermo, sy’n gorffen dros y bont reilffordd ar draws ceg yr aber.[[cite:g73-mawddachtrail]]",
        "## Ymweld â Chymer",
        "Mae’r adfeilion yn rhestredig Gradd I ac yng ngofal Cadw, wrth ymyl hen ffermdy’r abaty, dafliad carreg o bentref "
        "Llanelltyd.[[cite:lp-cymer-coflein,g23-cadw-cymer,cym-eryri]] Cerddwch hyd yr eglwys blaen o’r tŵr gorllewinol at "
        "dair ffenestr y mur dwyreiniol, chwiliwch am y pisgina a’r sedilia yn y presbyteri, ac yna edrychwch i fyny at y "
        "bryn uwchben, lle saif tomen castell Uchtryd ab Edwin o hyd.[[cite:cym-mw-site,cb27-cadw-cymer]]",
        "Felly mae’r dyffryn lle rhoddodd cyfarfod y dyfroedd ei enw i’r abaty yn cadw holl hanes tŷ Cymreig: fe’i sefydlwyd "
        "gan wyrion Owain Gwynedd, cafodd ei siarter gan Lywelyn Fawr, bu’n bencadlys i Lywelyn ap Gruffudd, a chadwodd ei "
        "gwpan ynghudd yn y bryniau nes y gallai Amgueddfa Genedlaethol Cymru ei dderbyn. Bedair canrif ar ôl y mynaich, daeth "
        "yr un plwyf yn gartref i’r llyfrgell fwyaf o lawysgrifau Cymraeg, y trysor sydd heddiw yn Llyfrgell Genedlaethol "
        "Cymru.[[cite:g78-lloyd2-cymer,g23-mw-cymer,lp-cymer-monwales,f11b-dwb-rvaughan]]",
        "-> place-cymer-castle.html | Castell Cymer, castell Uchdryd ab Edwin o 1116",
        "-> place-cwmhir.html | Abaty Cwm-hir, mam-dŷ Cymer",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "-> town-dolgellau.html | Dolgellau",
        "-> place-national-museum-cardiff.html | Amgueddfa Genedlaethol Caerdydd, cartref y cwpan",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
