"""Carmarthen Priory, the Augustinian priory of St John the Evangelist and St Teulyddog, Priordy Sant Ioan Efengylydd a
Theulyddog, Caerfyrddin: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the cathedrals,
abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "carmarthen-priory" (a new place: it
still needs its line in src/places2.py, its card in src/churches.py and a picture in src/pictures.py). The town has its
own page, town-carmarthen.html, the castle place-carmarthen-castle.html, and the Black Book its own event page; this page
tells the house of canons that grew out of the old church of Teulyddog and kept the Black Book.

New sources, prefix cmp- (read 1 January 2027): Monastic Wales, sites 43 (Carmarthen, Augustinian) and 18 (Carmarthen,
Benedictine) with their event records 88, 89, 197, 198, 199, 200, 273, 428, 702, 708, 723, 828 and 835; J. E. Lloyd, A
History of Wales, vol. II (1911), pp. 428–432 and 459; Alcwyn C. Evans, "St John's Priory, Caermarthen", Archaeologia
Cambrensis, 4th series, vol. 7 (1876), pp. 96–102; Samuel Lewis, A Topographical Dictionary of Wales (1849),
"Carmarthen"; the Dictionary of Welsh Biography on Bishop Bernard and on Sir John Price. Earlier keys reused:
lt-nlw-black, hywg-nlw, pt1222q-ev-intro, pt1222r-sk-bbnotes, pt1222r-sk-yscolan, sp-teulyddog-lbs, sp-teulyddog-laws.
Middle way: the change from Battle's monks to canons is dated 1125 with Lloyd, the Dictionary of Welsh Biography and
Monastic Wales, and the older date "about 1148" (Lewis, Gwenogvryn Evans) is told as theirs. The closing is dated
17 February 1537 with Monastic Wales. Alcwyn Evans's guesses (Gilbertine canons, a closing in 1539) are left out, and so
is his list of priors. The attack of 1196 is left out; Owain Glyndŵr's taking of the town in 1403 is told plainly."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"

CITES["cmp-mw-site"] = src(
    "Monastic Wales: Carmarthen Priory", "Monastic Wales: Priordy Caerfyrddin",
    "Site details: Carmarthen (Priory), Augustinian Canons",
    _MW_BY[0], _MW_BY[1],
    "Founded by Bishop Bernard of St David’s (1115–48), replacing a Benedictine community that had held the site for only a "
    "few years; the site was originally the ancient clas church of Llandeulyddog. Little survives above ground: part of the "
    "precinct wall on the north side of the park, and the gatehouse, converted into four modern houses but keeping its "
    "arched entrance. Excavations in 1979 in the south-west corner of the park revealed footings of the church, chapter-house "
    "and prior’s lodgings, with glazed tiles and stained glass of the later Middle Ages. Dedicated to St John the Evangelist "
    "and St Theulac (Teulyddog); medieval diocese of St David’s; access: Parc Hinds recreational grounds.",
    "Sefydlwyd gan yr Esgob Bernard o Dyddewi (1115–48), yn lle cymuned Benedictaidd a fu ar y safle am ychydig flynyddoedd "
    "yn unig; clas hynafol Llandeulyddog oedd y safle yn wreiddiol. Ychydig sydd ar ôl uwchben y ddaear: rhan o fur y "
    "clos ar ochr ogleddol y parc, a’r porthdy, a droswyd yn bedwar tŷ modern ond sy’n cadw ei fynedfa fwaog. Datgelodd "
    "cloddio yn 1979 yng nghornel de-orllewinol y parc sylfeini’r eglwys, y cabidyldy a llety’r prior, gyda theils "
    "gwydrog a gwydr lliw o ddiwedd yr Oesoedd Canol. Cysegrwyd i Sant Ioan Efengylydd a Sant Teulyddog; esgobaeth "
    "ganoloesol Tyddewi.",
    url=_MW + "site/43")

CITES["cmp-mw-battle"] = src(
    "Monastic Wales: the Battle cell", "Monastic Wales: cell Battle",
    "Site details: Carmarthen (Priory), Benedictine; events 88 (c. 1110: foundation) and 89 (c. 1125: dissolution)",
    _MW_BY[0], _MW_BY[1],
    "Carmarthen Priory was founded as a cell of Battle Abbey in Sussex by Henry I, who about 1110 granted St Peter’s "
    "chapel, Carmarthen, to the monks of Battle (the Battle chronicle: ‘a church founded in honour of the Holy Apostle Peter "
    "in Wales, in a town called Carmarthen’). The monks were sent home about 1125 and replaced by Augustinian canons at the "
    "instigation of Bishop Bernard of St David’s, the first Norman bishop of the see; the Battle chronicle says he was "
    "‘seduced by the delightfulness of the place’. Henry I compensated Battle with Langrish in Hampshire, worth seventy "
    "shillings. The site page also cites Gerald of Wales: Carmarthen means the town of Merlin.",
    "Sefydlwyd Priordy Caerfyrddin fel cell i Abaty Battle yn Sussex gan Harri I, a roddodd tua 1110 gapel Sant Pedr, "
    "Caerfyrddin, i fynaich Battle. Anfonwyd y mynaich adref tua 1125 a daeth canoniaid Awstinaidd yn eu lle ar gais yr "
    "Esgob Bernard o Dyddewi, esgob Normanaidd cyntaf yr esgobaeth; dywed cronicl Battle iddo gael ei ‘hudo gan "
    "hyfrydwch y lle’. Digolledodd Harri I Battle â Langrish yn Hampshire, gwerth saith deg swllt. Mae tudalen y safle "
    "hefyd yn dyfynnu Gerallt Gymro: ystyr Caerfyrddin yw tref Myrddin.",
    url=_MW + "event/89")

CITES["cmp-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu",
    "Event detail for site: Carmarthen, pre 1127: Foundation (event 197)",
    _MW_BY[0], _MW_BY[1],
    "The site was initially the ancient clas church of Llandeulyddog. From 1110 it was occupied briefly by Benedictine "
    "monks from Battle Abbey, whom Bishop Bernard replaced with a community of Augustinian canons. The priory was initially "
    "dedicated to St John the Evangelist and St Theulac (Teulyddog), but the Evangelist later eclipsed the early medieval saint.",
    "Clas hynafol Llandeulyddog oedd y safle ar y dechrau. O 1110 bu mynaich Benedictaidd o Abaty Battle yno am gyfnod "
    "byr, a rhoddodd yr Esgob Bernard gymuned o ganoniaid Awstinaidd yn eu lle. Cysegrwyd y priordy ar y dechrau i Sant "
    "Ioan Efengylydd a Sant Teulyddog, ond yn ddiweddarach daeth yr Efengylydd i gysgodi’r sant cynnar.",
    url=_MW + "event/197")

CITES["cmp-mw-bbc"] = src(
    "Monastic Wales: the Black Book", "Monastic Wales: y Llyfr Du",
    "Event detail for site: Carmarthen, c. 1250: Source compiled (event 199)",
    _MW_BY[0], _MW_BY[1],
    "The Black Book of Carmarthen was likely written or copied at the priory. It takes its name from the colour of its "
    "binding and its connection with the Augustinian priory of St John the Evangelist and Teulyddog, Carmarthen; it is now "
    "thought to be the work of a single scribe writing at different periods about 1250, one of the earliest surviving "
    "manuscripts written purely in Welsh; in the nineteenth century it was named one of the Four Ancient Books of Wales.",
    "Mae’n debyg mai yn y priordy yr ysgrifennwyd neu y copïwyd Llyfr Du Caerfyrddin. Daw ei enw o liw ei rwymiad ac o’i "
    "gysylltiad â phriordy Awstinaidd Sant Ioan Efengylydd a Theulyddog, Caerfyrddin; credir bellach mai gwaith un copïydd "
    "ydyw, yn ysgrifennu ar wahanol adegau tua 1250, un o’r llawysgrifau cynharaf sydd wedi goroesi yn Gymraeg yn unig; yn "
    "y bedwaredd ganrif ar bymtheg fe’i henwyd yn un o Bedwar Llyfr Hynafol Cymru.",
    url=_MW + "event/199")

CITES["cmp-mw-1208"] = src(
    "Monastic Wales: Prior Cadifor", "Monastic Wales: y Prior Cadifor",
    "Event detail for site: Carmarthen, 1208: Attempted takeover (event 723)",
    _MW_BY[0], _MW_BY[1],
    "The Close Rolls of 1208 record a mandate from King John to William de Londres to render the priory of Carmarthen to "
    "the prior of Llanthony, Gloucester; in a later mandate John instructed the bishop of St David’s to remove the canons of "
    "Llanthony from Carmarthen and to maintain Cadifor, the Welsh prior, in his possession. Cadifor paid the king ten marks "
    "for this privilege.",
    "Cofnoda Rholiau Clos 1208 orchymyn gan y Brenin John i William de Londres drosglwyddo priordy Caerfyrddin i brior "
    "Llanthony, Caerloyw; mewn gorchymyn diweddarach dywedodd John wrth esgob Tyddewi am symud canoniaid "
    "Llanthony o Gaerfyrddin a chadw Cadifor, y prior Cymreig, yn ei swydd. Talodd Cadifor ddeg marc i’r brenin am y "
    "fraint hon.",
    url=_MW + "event/723")

CITES["cmp-mw-1403"] = src(
    "Monastic Wales: 1403", "Monastic Wales: 1403",
    "Event detail for site: Carmarthen, 1403: Destruction (event 200)",
    _MW_BY[0], _MW_BY[1],
    "The house was looted and despoiled during the Owain Glyn Dŵr rebellion.",
    "Ysbeiliwyd y tŷ yn ystod gwrthryfel Owain Glyndŵr.",
    url=_MW + "event/200")

CITES["cmp-mw-wealth"] = src(
    "Monastic Wales: wealth", "Monastic Wales: cyfoeth",
    "Event detail for site: Carmarthen, c. 1291 and c. 1535: Wealth; 1379: Clerical poll tax (events 702, 708, 273)",
    _MW_BY[0], _MW_BY[1],
    "The Taxatio of about 1291 assessed the priory’s net income at £13 6s 2d, all of it from temporalities (event 702). For "
    "the poll tax of 1379 the prior was to pay 30s, according to the value of the priory’s estates in the diocese of St "
    "David’s, 240 marks a year, and eight canons 20d each (event 273). The Valor Ecclesiasticus of about 1535 listed seven chapels belonging to the house (event 708); for the valuation itself see the printed Valor, volume IV, page 409.",
    "Rhoddodd y Taxatio tua 1291 incwm clir y priordy yn £13 6s 2c, y cyfan o eiddo tymhorol (digwyddiad 702). Ar gyfer "
    "treth y pen 1379 roedd y prior i dalu 30s, yn ôl gwerth ystadau’r priordy yn esgobaeth Tyddewi, 240 marc y flwyddyn, "
    "ac wyth canon 20c yr un (digwyddiad 273). Rhestrodd y Valor Ecclesiasticus tua 1535 saith capel yn perthyn i’r tŷ (digwyddiad 708); am y prisiad ei hun, gweler y Valor printiedig, cyfrol IV, tudalen 409.",
    url=_MW + "event/708")

CITES["cmp-valor"] = src(
    "Valor Ecclesiasticus, 1535", "Valor Ecclesiasticus, 1535", "Valor Ecclesiasticus temp. Henr. VIII, volume IV (1821), page 409",
    "Record Commission", "Comisiwn y Cofnodion",
    "The priory of St John the Evangelist, Carmarthen, Prior Griffin: temporalities £34 10s 8d and churches £139 10s, £174 0s 8d in all; allowances £10 0s 4d; clear value £164 0s 4d.",
    "Priordy Sant Ioan Efengylydd, Caerfyrddin, y Prior Griffin: eiddo tymhorol £34 10s 8c ac eglwysi £139 10s, £174 0s 8c i gyd; lwfansau £10 0s 4c; gwerth clir £164 0s 4c.",
    url="https://archive.org/details/valor-ecclesiasticus-vol-4/page/n421/mode/1up")

CITES["cmp-mw-close"] = src(
    "Monastic Wales: the closing", "Monastic Wales: y cau",
    "Event detail for site: Carmarthen, 1534: Act of Supremacy; 1536: Numbers; 1537: Dissolution (events 428, 835, 198)",
    _MW_BY[0], _MW_BY[1],
    "In July 1534 Prior Griffin William(s) acknowledged the royal supremacy, and that July he was granted a pension (event "
    "428). In 1536 there were twelve canons (event 835). The priory was suppressed on 17 February 1537; nothing remains of "
    "it, for the site was used by Lord Cawdor for lead works in the eighteenth century, but excavations in 1979 showed the "
    "church to have been cruciform and about fifty-five metres long; the precinct was entered through a gateway in the "
    "north-west, which survives (event 198).",
    "Ym mis Gorffennaf 1534 cydnabu’r Prior Griffin William(s) oruchafiaeth y brenin, a’r mis hwnnw cafodd bensiwn "
    "(digwyddiad 428). Yn 1536 roedd deuddeg canon (digwyddiad 835). Diddymwyd y priordy ar 17 Chwefror 1537; defnyddiwyd "
    "y safle gan yr Arglwydd Cawdor ar gyfer gwaith plwm yn y ddeunawfed ganrif, ond dangosodd cloddio yn 1979 fod yr "
    "eglwys ar ffurf croes a thua phum deg pum metr o hyd; eid i mewn i’r clos drwy borth yn y gogledd-orllewin, sydd "
    "wedi goroesi (digwyddiad 198).",
    url=_MW + "event/198")

CITES["cmp-mw-friars"] = src(
    "Monastic Wales: the canons and the friars", "Monastic Wales: y canoniaid a’r brodyr",
    "Event detail for site: Carmarthen (Friary), 1391: Burial rights (event 828)",
    _MW_BY[0], _MW_BY[1],
    "The Franciscan friary’s popularity as a burial place, and the gifts and bequests that followed, brought it into "
    "conflict with the Augustinian canons of the town, whose prior controlled the old town; in 1391 John Tyssyngton, "
    "minister of the Franciscan order, helped to resolve the dispute.",
    "Daeth poblogrwydd brodordy’r Ffransisgiaid fel man claddu, a’r rhoddion a’r cymynroddion a ddilynodd, ag ef i "
    "wrthdaro â chanoniaid Awstinaidd y dref, yr oedd eu prior yn rheoli’r hen dref; yn 1391 helpodd John Tyssyngton, "
    "gweinidog yr urdd Ffransisgaidd, i setlo’r ddadl.",
    url=_MW + "event/828")

CITES["cmp-lloyd"] = src(
    "Lloyd, History of Wales, vol. II", "Lloyd, History of Wales, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, chapter XII (pp. 428–432) and p. 459",
    "John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    "The Norman castle of Carmarthen was not built within the walls of the Roman fort, where stood the church of "
    "Llandeulyddog, but on a height close by above the Towy (p. 428). Bledri ap Cydifor, ‘Bleheric the Welshman’, also "
    "styled Blederic Latimer, the Interpreter, gave the priory four carucates at Eglwys Newydd (Newchurch), a gift "
    "confirmed by Henry I in 1129–1134; Alfred Drue gave the chapel of St Cain (Llangain) with land nearby (pp. 428–429 "
    "and notes). Henry I gave Battle Abbey the church of Llandeulyddog, with its venerable associations, the new church of "
    "St Peter and land for a few monks (p. 431); Bishop Bernard, desiring a house of Augustinian canons at Carmarthen, "
    "induced the monks in 1125 to abandon their claims, and the priory became a convent of black canons, enriched by gifts "
    "from Bernard, Bledri ap Cydifor and others (p. 432). At Carmarthen St John the Evangelist was set before Teulyddog "
    "and finally took his place (p. 459).",
    "Nid o fewn muriau’r gaer Rufeinig, lle safai eglwys Llandeulyddog, y codwyd castell Normanaidd Caerfyrddin, ond ar "
    "godiad tir gerllaw uwchlaw Tywi (t. 428). Rhoddodd Bledri ap Cydifor, ‘Bleheric y Cymro’, a elwid hefyd Bledri "
    "Latimer, y Cyfieithydd, bedair carucate yn Eglwys Newydd i’r priordy, rhodd a gadarnhawyd gan Harri I yn 1129–1134; "
    "rhoddodd Alfred Drue gapel Sant Cain (Llangain) gyda thir gerllaw (tt. 428–429 a’r nodiadau). Rhoddodd Harri I eglwys "
    "Llandeulyddog i Abaty Battle, ynghyd ag eglwys newydd Sant Pedr a thir i ychydig fynaich (t. 431); yn 1125 perswadiodd "
    "yr Esgob Bernard y mynaich i ildio’u hawl, a daeth y priordy’n dŷ canoniaid duon, wedi’i gyfoethogi gan roddion "
    "Bernard, Bledri ap Cydifor ac eraill (t. 432). Yng Nghaerfyrddin rhoddwyd Sant Ioan Efengylydd o flaen Teulyddog, "
    "ac yn y diwedd yn ei le (t. 459).",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["cmp-ac1876"] = src(
    "Archaeologia Cambrensis, 1876", "Archaeologia Cambrensis, 1876",
    "Alcwyn C. Evans, ‘St John’s Priory, Caermarthen’ (pp. 96–102)",
    "Archaeologia Cambrensis, 4th series, vol. 7 (1876), read at the Carmarthen meeting of 1875; Internet Archive",
    "Archaeologia Cambrensis, 4edd gyfres, cyf. 7 (1876), a ddarllenwyd yng nghyfarfod Caerfyrddin 1875; Internet Archive",
    "The old town east of the walls was the lordship of the prior; the priory stood in a quadrangle south of Priory Street, "
    "entered from Priory Street, where the arched gateway is still there. Henry II’s charter (1176–1184, by its witnesses) "
    "gave the canons of St John the Evangelist of Carmarthen the old city of Carmarthen, the church of St Peter with the "
    "chapel of the castle, four carucates at Eglwys Newydd of the gift of Bledri Latimer, two carucates at Cwmau of the gift "
    "of Bishop Bernard, a carucate at Llangain with its chapel of the gift of Alfred Drue, and a carucate called Pentewy. "
    "The priory held the churches of St Peter, Abergwili, Abernant, Llanllwni, Llanfihangel-ar-arth, Llanybydder and "
    "Merthyr, and chapels including Cynwyl Elfed, the castle, Llanllwch, Llandeilo Abercywyn, Llanllawddog and Pencader. "
    "The priors claimed in the old town a weekly market on Monday, a yearly fair on 28 and 29 August, a fortnightly hundred "
    "court held in St Peter’s church and a monthly Welsh court. A charter of Henry IV of 16 February 1404 speaks of records "
    "taken by the rebels; a letter of the constable of Dinefwr of 7 July 1403 reports that Owain Glendour, Henri Don, Rhys "
    "Ddu and others ‘hau y won the towne of Kermerdyn’; the priory was rebuilt, and Leland wrote of ‘a Priori of Blake "
    "Chanons, standing in Old Cairmardine, on the river side’. The site was granted in 35 Henry VIII to Richard Andrews "
    "and Nicholas Temple.",
    "Yr hen dref i’r dwyrain o’r muriau oedd arglwyddiaeth y prior; safai’r priordy mewn pedrongl i’r de o Priory Street, "
    "a’r fynedfa o Priory Street, lle mae’r porth bwaog yno o hyd. Rhoddodd siarter Harri II (1176–1184) hen ddinas "
    "Caerfyrddin i ganoniaid Sant Ioan Efengylydd, eglwys Sant Pedr gyda chapel y castell, pedair carucate yn Eglwys Newydd "
    "o rodd Bledri Latimer, dwy yng Nghwmau o rodd yr Esgob Bernard, un yn Llangain gyda’i chapel o rodd Alfred Drue, ac "
    "un o’r enw Pentewy. Daliai’r priordy eglwysi Sant Pedr, Abergwili, Abernant, Llanllwni, Llanfihangel-ar-arth, "
    "Llanybydder a Merthyr, a chapeli gan gynnwys Cynwyl Elfed, y castell, Llanllwch, Llandeilo Abercywyn, Llanllawddog a "
    "Phencader. Hawliai’r priorion yn yr hen dref farchnad bob dydd Llun, ffair flynyddol ar 28 a 29 Awst, llys cantref "
    "bob pythefnos yn eglwys Sant Pedr a llys Cymreig bob mis. Sonia siarter Harri IV, 16 Chwefror 1404, am gofnodion a "
    "gymerwyd gan y gwrthryfelwyr; adrodda llythyr cwnstabl Dinefwr, 7 Gorffennaf 1403, fod Owain Glyndŵr, Henri Don, "
    "Rhys Ddu ac eraill wedi ennill tref Caerfyrddin; ailgodwyd y priordy, ac ysgrifennodd Leland am ‘Briordy o Ganoniaid "
    "Duon, yn sefyll yn Hen Gaerfyrddin, ar lan yr afon’. Rhoddwyd y safle yn 35 Harri VIII i Richard Andrews a Nicholas Temple.",
    url="https://archive.org/details/archaeologiacamb1876unse")

CITES["cmp-lewis"] = src(
    "Lewis, Topographical Dictionary of Wales", "Lewis, Topographical Dictionary of Wales",
    "Carmarthen, in A Topographical Dictionary of Wales (1849)",
    "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
    "There are only inconsiderable remains of the priory of St John or of the Grey Friars in Lammas Street; the former was "
    "founded for Black canons about 1148; its revenue at the Dissolution was £174 8s 8d, and its site was granted in the "
    "35th of Henry VIII to Richard Andrews and Nicholas Temple; the church of the priory was taken down after the "
    "suppression, and several of its ancient monuments were removed into St Peter’s church.",
    "Ychydig iawn sydd ar ôl o briordy Sant Ioan nac o’r Brodyr Llwydion yn Lammas Street; sefydlwyd y "
    "cyntaf i ganoniaid duon tua 1148; ei incwm adeg y Diddymu oedd £174 8s 8c, a rhoddwyd ei safle yn 35 Harri VIII i "
    "Richard Andrews a Nicholas Temple; tynnwyd eglwys y priordy i lawr wedi’r diddymu, a symudwyd nifer o’i henebion "
    "i eglwys Sant Pedr.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp180-202")

CITES["cmp-dwb-bernard"] = src(
    "Dictionary of Welsh Biography: Bernard", "Y Bywgraffiadur Cymreig: Bernard",
    "BERNARD (died 1148), bishop of St Davids",
    "John Edward Lloyd, Dictionary of Welsh Biography", "John Edward Lloyd, Y Bywgraffiadur Cymreig",
    "A Norman cleric, chaplain and then chancellor of Queen Matilda, elected bishop of St Davids in London on 18 September "
    "1115 and consecrated the next day; the chronicle of Battle abbey is good authority for his ejection in 1125 of that "
    "house from the churches of Carmarthen, to make room for a convent of Austin canons of his own foundation.",
    "Clerigwr Normanaidd, caplan ac yna canghellor y Frenhines Matilda, a etholwyd yn esgob Tyddewi yn Llundain ar 18 Medi "
    "1115 a’i gysegru drannoeth; mae cronicl abaty Battle yn dyst da iddo droi’r tŷ hwnnw o eglwysi Caerfyrddin yn 1125 "
    "i wneud lle i gwfaint o ganoniaid Awstin o’i sefydliad ei hun.",
    url="https://biography.wales/article/s-BERN-ARD-1148")

CITES["cmp-dwb-price"] = src(
    "Dictionary of Welsh Biography: Sir John Price", "Y Bywgraffiadur Cymreig: Syr John Prys",
    "PRICE (or PRYS), Sir JOHN (1502?–1555)",
    "Evan David Jones, Dictionary of Welsh Biography", "Evan David Jones, Y Bywgraffiadur Cymreig",
    "Of Brecon; by about 1530 one of Thomas Cromwell’s officials; as notary public and the king’s principal registrar in "
    "causes ecclesiastical he recorded reports of the commissioners and visitors of the monasteries, being himself a "
    "visitor; secretary of the Council in Wales and the Marches from 1540; knighted 1547; died at Hereford 15 October "
    "1555; one of the first collectors of manuscripts of Welsh interest; responsible for Yn y Lhyvyr hwnn (1546/7), the "
    "first Welsh printed book; he defended the Brutus history and the account of Arthur’s empire, published by his son "
    "Richard in 1573 as Historiae Britannicae Defensio.",
    "O Aberhonddu; erbyn tua 1530 roedd yn un o swyddogion Thomas Cromwell; fel notari cyhoeddus a phrif gofrestrydd y "
    "brenin mewn achosion eglwysig cofnododd adroddiadau comisiynwyr ac ymwelwyr y mynachlogydd, ac roedd yn ymwelydd ei "
    "hun; ysgrifennydd Cyngor Cymru a’r Gororau o 1540; urddwyd yn farchog 1547; bu farw yn Henffordd 15 Hydref 1555; un "
    "o’r casglwyr cyntaf o lawysgrifau Cymreig; ef a drefnodd Yn y Lhyvyr hwnn (1546/7), y llyfr Cymraeg printiedig "
    "cyntaf; amddiffynnodd hanes Brutus a’r hanes am ymerodraeth Arthur, a gyhoeddwyd gan ei fab Richard yn 1573 fel "
    "Historiae Britannicae Defensio.",
    url="https://biography.wales/article/s-PRIC-JOH-1502")


CITES["cmp-dwb-williams"] = src(
    "Dictionary of Welsh Biography: Sir John Williams", "Y Bywgraffiadur Cymreig: Syr John Williams",
    "WILLIAMS, Sir JOHN (1840–1926), baronet, court physician, principal founder of the National Library of Wales",
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
    "In 1898 he bought the reversion of the Peniarth manuscripts, meaning to give them to the National Library of Wales; "
    "before the end of January 1909 he transferred the Peniarth manuscripts to the National Library, which had begun its "
    "work on the first day of that month.",
    "Yn 1898 prynodd hawl olyniaeth llawysgrifau Peniarth, gyda’r bwriad o’u rhoi i Lyfrgell Genedlaethol Cymru; cyn "
    "diwedd Ionawr 1909 trosglwyddodd lawysgrifau Peniarth i’r Llyfrgell Genedlaethol, a oedd wedi dechrau ar ei gwaith "
    "ar ddiwrnod cyntaf y mis hwnnw.",
    url="https://biography.wales/article/s-WILL-JOH-1840")


LONG["carmarthen-priory"] = dict(
    en=[
        "On the east side of Carmarthen, along Priory Street and down to the river Towy, stood the priory of St John the "
        "Evangelist and St Teulyddog, a house of Augustinian canons that grew out of the oldest church of the town. For "
        "some four hundred years its prior was lord of Old Carmarthen, with his own market, fair and courts, and its canons "
        "served churches across the lands between the Towy and the Teifi. Its name lives on above all in one book: the "
        "Black Book of Carmarthen, the earliest surviving manuscript written wholly in Cymraeg (Welsh), which takes its "
        "name from its black binding and from this house.[[cite:cmp-mw-site,lt-nlw-black,cmp-ac1876]]",
        "|| Cymraeg name | Priordy Sant Ioan Efengylydd a Theulyddog, Caerfyrddin[[cite:cmp-mw-found]]",
        "|| Founded | Canons in place of Battle Abbey’s monks, 1125, by Bishop Bernard[[cite:cmp-lloyd,cmp-dwb-bernard]]",
        "|| Order | Augustinian canons, the Black Canons[[cite:cmp-mw-site,cmp-lewis]]",
        "|| Treasure | The Black Book of Carmarthen, about 1250 (NLW Peniarth MS 1)[[cite:lt-nlw-black,cmp-mw-bbc]]",
        "|| Closed | 17 February 1537, with twelve canons[[cite:cmp-mw-close]]",
        "|| Today | The gatehouse and part of the precinct wall, Priory Street[[cite:cmp-mw-site,cmp-ac1876]]",
        "## Teulyddog’s Church in the Roman Town",
        "The story begins long before the canons came. Teulyddog was a saint of the sixth century, a disciple of Dyfrig who "
        "joined Teilo when Teilo came home from Brittany after the Yellow Plague, and he founded a church at Carmarthen. "
        "The Book of Llandaff names it Lann Toulidauc, the church of Teulyddog, ‘in Carmarthen’, and it stood within the "
        "walls of Moridunum, the old town of the Romans and Britons.[[cite:sp-teulyddog-lbs]] This was no small chapel. The "
        "Laws of Hywel Dda count Llandeulyddog among the seven bishop-houses of Dyfed, the great mother churches of the "
        "west, and they ask that the abbot of Teulyddog be a man graduated in learning. Before the Normans ever came, it "
        "was a clas, a community of clergy with its own abbot and its own lands.[[cite:sp-teulyddog-laws,cmp-mw-found]]",
        "When the Normans built their castle at Carmarthen, early in the twelfth century, they did not build it inside the "
        "Roman walls where Teulyddog’s church stood, but on a height close by that looked down on the Towy, where light "
        "ships could come up from the sea.[[cite:cmp-lloyd]] So the town grew in two parts. Around the castle rose the "
        "new borough; around the old church lay Old Carmarthen, the town of the saint, and it was this old town, with its "
        "church and its people, that the priory was to hold for four centuries.[[cite:cmp-lloyd,cmp-ac1876]] Gerald of "
        "Wales, writing at the end of the twelfth century, gave the town its most famous meaning: Caerfyrddin, the fort "
        "of Myrddin.[[cite:cmp-mw-battle]]",
        "-> person-teulyddog.html | Teulyddog, the first patron saint of Carmarthen",
        "## Battle Abbey and Bishop Bernard",
        "About 1110 King Henry I gave the church of St Peter at Carmarthen to Battle Abbey in Sussex, the house his father "
        "had raised on the field of Hastings, and with it the church of Llandeulyddog, ‘with its venerable associations’, "
        "and land for a few monks. A small cell of Benedictine monks from Battle settled there.[[cite:cmp-mw-battle,cmp-lloyd]] "
        "The Battle chronicler wrote of the old church as one founded ‘in most ancient "
        "times’ in honour of St Theodore, a Latin name set over Teulyddog’s own.[[cite:cmp-lloyd]]",
        "The monks did not stay long. In 1115 Bernard, a Norman cleric who had been chaplain and chancellor of Queen "
        "Matilda, was made bishop of St Davids, the first Norman bishop of the see. He wanted a house of "
        "Augustinian canons at Carmarthen, and he pressed Battle until, in 1125, the monks gave up their claim and went "
        "home; the king paid Battle for its loss with the manor of Langrish in Hampshire, worth seventy shillings. The Battle "
        "chronicle, still sore at the loss, says the bishop had been ‘seduced by the delightfulness of the "
        "place’.[[cite:cmp-dwb-bernard,cmp-mw-battle,cmp-lloyd]] Monastic Wales, Lloyd and the Dictionary of Welsh "
        "Biography give 1125 for the coming of the canons; Samuel Lewis and Gwenogvryn Evans, writing from the older "
        "books, date the founding to about 1148, the year Bishop Bernard died.[[cite:cmp-lewis,pt1222q-ev-intro]]",
        "The canons followed the Rule of St Augustine. They were priests living together under a prior, in black cassocks "
        "and black cloaks, and so they were called the Black Canons.[[cite:cmp-lewis,pt1222r-sk-yscolan]] Their church was "
        "dedicated to St John the Evangelist and St Teulyddog. In time the Evangelist took the first place, and the "
        "house was known simply as St John’s, but Teulyddog’s name was never lost: the National Library of Wales still "
        "names the Black Book from the priory of St John the Evangelist and Teulyddog.[[cite:cmp-mw-found,cmp-lloyd,lt-nlw-black]]",
        "## Bledri and the Gifts of the Land",
        "The new priory was endowed by the people of the land around it, Welsh as well as Norman. Among its first givers "
        "was Bledri ap Cydifor, known as ‘Bleheric the Welshman’ among the knights of Carmarthen and elsewhere as Bledri "
        "Latimer, the Interpreter, the man who carried the king’s words to his own people. Bledri gave the canons four "
        "ploughlands at Eglwys Newydd, Newchurch, a gift confirmed by Henry I between 1129 and "
        "1134.[[cite:cmp-lloyd]] Bishop Bernard gave two ploughlands at Cwmau, and Alfred Drue gave the chapel of St Cain at "
        "Llangain with a ploughland beside it. A further ploughland, Pentewy near Llansteffan, came back to the canons from "
        "Battle.[[cite:cmp-ac1876,cmp-lloyd]]",
        "Half a century later King Henry II gathered all these gifts into one great charter, which its witnesses date to "
        "between 1176 and 1184. To the church of St John the Evangelist of Carmarthen and its canons he gave, in perpetual "
        "alms, ‘the old city of Carmarthen’ with all that belonged to it, the church of St Peter in the town together with "
        "the chapel of the king’s own castle, and the lands of Bledri, Bernard and Alfred Drue.[[cite:cmp-ac1876]] St "
        "Peter’s, the great parish church of the town, was the canons’ church from then until the end, and it was into St "
        "Peter’s that several of the priory’s monuments were carried at the end.[[cite:cmp-ac1876,cmp-lewis]]",
        "## Lords of Old Carmarthen",
        "The priors ruled their old town as lords. Alcwyn Evans, the Carmarthen historian, set out their rights from the "
        "charters in 1876: a weekly market every Monday, a yearly fair on 28 and 29 August, the assize of bread and ale, a "
        "prison and a pillory, a coroner of their own, a hundred court held every fortnight in St Peter’s church, and a "
        "Welsh court that sat every month. The Welsh court is a sign of who lived in Old Carmarthen: the Cymry (the Welsh) "
        "of the saint’s town, whose cases were heard in their own court under their own custom, beside the English "
        "borough of the castle.[[cite:cmp-ac1876]]",
        "The canons’ churches reached far into the country. They held the churches of St Peter’s, Abergwili, Abernant, "
        "Llanllwni, Llanfihangel-ar-arth, Llanybydder and Merthyr, and chapels at Cynwyl Elfed, Llanllwch, Llandeilo "
        "Abercywyn, Llanllawddog, Pencader and other places, with the castle chapel in the town.[[cite:cmp-ac1876]] The "
        "Taxatio of about 1291 put the priory’s net income at £13 6s 2d, but by 1379 the royal tax-collectors valued its "
        "estates in the diocese of St Davids at 240 marks a year, and on the eve of the closing the Valor Ecclesiasticus listed seven chapels belonging to the house.[[cite:cmp-mw-wealth]]",
        "-> place-talley.html | Talley Abbey, the canons’ neighbours up the Towy valley",
        "## The Black Book of Carmarthen",
        "The greatest thing the priory gave to Wales is a small book of fifty-four leaves of parchment. The Black Book of "
        "Carmarthen, now Peniarth MS 1 in the National Library of Wales, is held to be the earliest surviving manuscript "
        "written wholly in Cymraeg. It is the work of one scribe, writing at different times of his life before and about "
        "1250: large letters on its first twenty leaves, much smaller ones from the twenty-first on. It takes its name from "
        "the colour of its binding and from its link with the priory of St John the Evangelist and Teulyddog, and Monastic "
        "Wales records that it was written or copied at the priory.[[cite:lt-nlw-black,cmp-mw-bbc,pt1222r-sk-bbnotes]]",
        "Gwenogvryn Evans, who printed the book in 1906, wrote that it was made by men of Deheubarth, ‘whose accent may "
        "still be heard in the neighbourhood of its origin’, and that its scribe, by his spelling, was a native of "
        "Carmarthen or of the near neighbourhood of the priory. Its religious poems, hymns and prayers, the Welsh "
        "Benedicite among them, speak of the house where it was written.[[cite:pt1222q-ev-intro]] It opens with the "
        "dialogue of Myrddin and Taliesin, and it keeps the Afallennau, the apple-tree verses in Myrddin’s voice, the "
        "elegy of Geraint at Llongborth, and Pa Gŵr, in which Arthur names his heroes to the porter at a "
        "guarded gate.[[cite:pt1222q-ev-intro,am6-bbc-afallennau,sp-cado-geraint,td2611i-skene-pagur]] W. F. Skene read the poem of Ysgolan, the rider in the black "
        "cope on the black horse, as a picture of a Black Canon, one of the priory’s own.[[cite:pt1222r-sk-yscolan]]",
        "-> event-the-black-book-of-carmarthen.html | The Black Book of Carmarthen",
        "-> text-ymddiddan-myrddin-thaliesin.html | The dialogue of Myrddin and Taliesin, the book’s first poem",
        "## Welsh Canons and a Welsh Prior",
        "The priory was a Welsh house in the heart of a Welsh country, and its canons held it for their own. In 1208 King "
        "John ordered William de Londres to hand the priory over to the prior of Llanthony by Gloucester, and canons from "
        "Gloucester came to Carmarthen to take it. A second order soon followed: the bishop of St Davids was to remove the "
        "Llanthony canons and keep Cadifor, the Welsh prior, in possession of his house. Cadifor paid the king ten marks, "
        "and Carmarthen kept its own prior.[[cite:cmp-mw-1208]]",
        "The canons stood up for their rights against newcomers of every kind. When the Franciscan friars settled outside "
        "the walls in the thirteenth century, the townspeople came to love the friars’ church as a place of burial, and "
        "the gifts and bequests followed the graves. The prior, lord of the old town, would not see his parish drained, "
        "and in 1391 the minister of the Franciscans in England, John Tyssyngton, was called in to settle the matter "
        "between them.[[cite:cmp-mw-friars]] In 1379 the prior was taxed as head of a house of eight canons; in 1536 there "
        "were twelve, and the last prior bore a Welsh name, Griffith Williams.[[cite:cmp-mw-wealth,cmp-mw-close]]",
        "-> place-friaries-of-wales.html | The friars of medieval Wales, the canons’ neighbours in the town",
        "## Owain Glyndŵr’s Summer of 1403",
        "In the summer of 1403 the war of Owain Glyndŵr came to the Towy. On 7 July the constable of Dinefwr wrote in "
        "haste that Owain, with Henry Don, Rhys Ddu and other captains, had ‘won the towne of Kermerdyn’, and that the "
        "castle had been yielded to Owain. The priory lay outside the castle and in the path of the war, and it was "
        "looted, and its charters and records were carried away.[[cite:cmp-ac1876,cmp-mw-1403]] On 16 February 1404 "
        "Henry IV confirmed the canons’ lands afresh, because their charters had been taken by the rebels, and a later "
        "confirmation says plainly that the charters of the priory had been burned.[[cite:cmp-ac1876]]",
        "For the Cymry of the Towy valley the summer of 1403 was a summer of hope, when Owain’s banner flew over Carmarthen "
        "and the old town of Teulyddog was, for a season, in the hands of a Prince of Wales. The canons rebuilt their house "
        "when the war had passed. A hundred years later John Leland, the king’s antiquary, described it as ‘a Priori of "
        "Blake Chanons, standing in Old Cairmardine, on the river side’, still there above the Towy where Teulyddog’s church "
        "had been.[[cite:cmp-ac1876]]",
        "-> battle-owain-takes-carmarthen.html | Owain Glyndŵr takes Carmarthen, 1403",
        "## The Closing of 1537",
        "The end came under Henry VIII. In July 1534 Prior Griffith Williams acknowledged the king as supreme head of the "
        "church, and that same month he was granted a pension.[[cite:cmp-mw-close]] In the Valor Ecclesiasticus of 1535 the king’s commissioners recorded £34 10s 8d a year from the priory’s property and £139 10s from its churches, £174 0s 8d in all, which left £164 0s 4d once the dues on it were paid.[[cite:cmp-valor]] In 1536 twelve canons still lived there.[[cite:cmp-mw-close]] On 17 "
        "February 1537 the priory of St John the Evangelist and St Teulyddog was suppressed. Samuel Lewis gave its revenue "
        "at the closing as £174 8s 8d.[[cite:cmp-mw-close,cmp-lewis]]",
        "The buildings went the way of most of the Welsh houses. The priory church was pulled down after the closing, and "
        "several of its ancient monuments were carried into St Peter’s church in the town. In the thirty-fifth year of "
        "Henry VIII, 1543 to 1544, the site was granted to Richard Andrews and Nicholas Temple.[[cite:cmp-lewis,cmp-ac1876]] "
        "The canons’ rights over Old Carmarthen, the Monday market, the August fair and the monthly Welsh court, passed out "
        "of the hands of the church that had held them since the days of Henry II.[[cite:cmp-ac1876]]",
        "## Sir John Price and the Black Book",
        "The priory’s greatest treasure was saved by a Welshman. Sir John Price of Brecon was one of Thomas Cromwell’s "
        "officials, a notary who recorded the reports of the visitors of the monasteries and was himself a visitor, and he "
        "was also one of the first collectors of Welsh manuscripts.[[cite:cmp-dwb-price]] At the closing of the houses the "
        "treasurer of the church of St Davids gave him a manuscript that had belonged to the priory at Carmarthen, the "
        "Black Book, and Price quoted the last verse of its first poem in his Historiae Britannicae Defensio, his defence "
        "of the British history of Brutus and Arthur.[[cite:pt1222r-sk-bbnotes,cmp-dwb-price]] The same Price gave Wales its first printed book in Cymraeg, Yn y Lhyvyr hwnn, in 1546.[[cite:cmp-dwb-price]]",
        "From Price the book passed to Robert Vaughan of Hengwrt, the great collector of Merioneth, who made a full copy of "
        "it in his own hand; it is listed at Hengwrt in William Maurice’s catalogue of 1658, and Edward Lhuyd was allowed a "
        "hurried look at it in 1696. With the Hengwrt books it went to W. W. E. Wynne of Peniarth. Sir John Williams bought it in 1904, "
        "and in 1909 it came with the Peniarth manuscripts to the National Library of Wales at Aberystwyth, where it is "
        "kept today.[[cite:pt1222r-sk-bbnotes,lt-nlw-black,cmp-dwb-williams]]",
        "-> person-john-price.html | Sir John Price, who saved the Black Book",
        "-> story-hengwrt-library.html | The Hengwrt Library, where the Black Book was kept",
        "## What Is Left Today",
        "Little of the priory stands above ground. In the eighteenth century Lord Cawdor used the site for lead works, and "
        "the last walls came down in the nineteenth.[[cite:cmp-mw-close,cmp-ac1876]] What is left is the priory gatehouse on Priory "
        "Street, the way in from the street since the Middle Ages, now made into four houses but still keeping its arched "
        "entrance, and part of the precinct wall on the north side of the park beside it.[[cite:cmp-mw-site,cmp-ac1876]] "
        "The park, Parc Hinds, is open to all, and it lies over the heart of the canons’ house.[[cite:cmp-mw-site]]",
        "Beneath the grass the priory is still there. Excavations in 1979, in the south-west corner of the park, found the "
        "footings of the church, the chapter-house and the prior’s lodgings, with glazed floor tiles and stained glass of "
        "the later Middle Ages, and showed that the church was built in the shape of a cross, about 180 feet long.[[cite:cmp-mw-site,cmp-mw-close]] "
        "Priory Street itself keeps the name of the house, and it runs through the old Roman town where Teulyddog built "
        "his church fifteen hundred years ago.[[cite:cmp-ac1876,sp-teulyddog-lbs]]",
        "-> town-carmarthen.html | Carmarthen, the town",
        "-> place-carmarthen-castle.html | Carmarthen Castle, on its height above the Towy",
        "The priory of St John the Evangelist and St Teulyddog began as the church of a Welsh saint inside the walls of a "
        "Roman town, one of the seven bishop-houses of Dyfed, and it ended as a house of canons under a prior with a Welsh "
        "name. Between those two days its canons kept the old town of Carmarthen, held their Welsh court every month, "
        "defended their own prior against the king’s men in 1208, and saw Owain Glyndŵr’s banner over the town in 1403. "
        "Above all, in the years before and about 1250, a scribe of Carmarthen wrote into one small black book the poems "
        "of Myrddin and Taliesin, the elegy of Geraint and Arthur at the gate, and that book, saved by Sir John Price "
        "and kept at Hengwrt, is now the oldest manuscript in Cymraeg alone, the first of the Peniarth manuscripts in the "
        "National Library of Wales and the lasting gift of Teulyddog’s town to the nation.[[cite:sp-teulyddog-laws,cmp-ac1876,cmp-mw-1208,lt-nlw-black]]",
        "-> event-the-black-book-of-carmarthen.html | The Black Book of Carmarthen",
        "-> person-teulyddog.html | Teulyddog, the first patron saint of Carmarthen",
        "-> person-teilo.html | Teilo, Teulyddog’s master",
        "-> person-myrddin.html | Myrddin, whose poems the Black Book keeps",
        "-> person-john-price.html | Sir John Price",
        "-> person-robert-vaughan-hengwrt.html | Robert Vaughan of Hengwrt",
        "-> battle-owain-takes-carmarthen.html | Owain Glyndŵr takes Carmarthen, 1403",
        "-> place-friaries-of-wales.html | The friaries of Wales",
        "-> place-whitland-abbey.html | Whitland Abbey",
        "-> place-talley.html | Talley Abbey",
        "-> town-carmarthen.html | Carmarthen",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Ar ochr ddwyreiniol Caerfyrddin, ar hyd Priory Street ac i lawr at afon Tywi, safai priordy Sant Ioan Efengylydd "
        "a Sant Teulyddog, tŷ o ganoniaid Awstinaidd a dyfodd o eglwys hynaf y dref. Am ryw bedwar can mlynedd roedd ei brior "
        "yn arglwydd ar Hen Gaerfyrddin, gyda’i farchnad, ei ffair a’i lysoedd ei hun, a gwasanaethai ei ganoniaid eglwysi "
        "ar draws y tiroedd rhwng Tywi a Theifi. Mae ei enw’n fyw yn fwy na dim mewn un llyfr: Llyfr Du Caerfyrddin, y "
        "llawysgrif gynharaf sydd wedi goroesi a ysgrifennwyd yn gyfan gwbl yn Gymraeg, sy’n cael ei henw o’i rhwymiad du "
        "ac o’r tŷ hwn.[[cite:cmp-mw-site,lt-nlw-black,cmp-ac1876]]",
        "|| Enw Saesneg | Carmarthen Priory, the Priory of St John the Evangelist and St Teulyddog[[cite:cmp-mw-found]]",
        "|| Sefydlwyd | Canoniaid yn lle mynaich Abaty Battle, 1125, gan yr Esgob Bernard[[cite:cmp-lloyd,cmp-dwb-bernard]]",
        "|| Urdd | Canoniaid Awstinaidd, y Canoniaid Duon[[cite:cmp-mw-site,cmp-lewis]]",
        "|| Trysor | Llyfr Du Caerfyrddin, tua 1250 (LlGC Peniarth 1)[[cite:lt-nlw-black,cmp-mw-bbc]]",
        "|| Caewyd | 17 Chwefror 1537, gyda deuddeg canon[[cite:cmp-mw-close]]",
        "|| Heddiw | Y porthdy a rhan o fur y clos, Priory Street[[cite:cmp-mw-site,cmp-ac1876]]",
        "## Eglwys Teulyddog yn y Dref Rufeinig",
        "Mae’r hanes yn dechrau ymhell cyn dyfodiad y canoniaid. Sant o’r chweched ganrif oedd Teulyddog, disgybl i Ddyfrig "
        "a ymunodd â Theilo pan ddaeth Teilo adref o Lydaw wedi’r Fad Felen, a sefydlodd eglwys yng Nghaerfyrddin. Mae "
        "Llyfr Llandaf yn ei henwi’n Lann Toulidauc, eglwys Teulyddog, ‘yng Nghaerfyrddin’, a safai o fewn muriau Moridunum, "
        "hen dref y Rhufeiniaid a’r Brythoniaid.[[cite:sp-teulyddog-lbs]] Nid capel bychan mohono. Mae Cyfraith Hywel Dda "
        "yn cyfrif Llandeulyddog ymysg saith esgobty Dyfed, mameglwysi mawr y gorllewin, ac yn gofyn i abad Teulyddog fod "
        "yn ŵr gradd mewn dysg. Cyn i’r Normaniaid ddod erioed, clas ydoedd, cymuned o glerigwyr gyda’i habad a’i "
        "thiroedd ei hun.[[cite:sp-teulyddog-laws,cmp-mw-found]]",
        "Pan gododd y Normaniaid eu castell yng Nghaerfyrddin, yn gynnar yn y ddeuddegfed ganrif, nid o fewn y muriau "
        "Rhufeinig lle safai eglwys Teulyddog y codwyd ef, ond ar godiad tir gerllaw uwchlaw Tywi, lle gallai llongau "
        "ysgafn ddod i fyny o’r môr.[[cite:cmp-lloyd]] Felly tyfodd y dref yn ddwy ran. O gwmpas y castell cododd y "
        "fwrdeistref newydd; o gwmpas yr hen eglwys gorweddai Hen Gaerfyrddin, tref y sant, a’r hen dref hon, gyda’i heglwys "
        "a’i phobl, a fyddai yn nwylo’r priordy am bedair canrif.[[cite:cmp-lloyd,cmp-ac1876]] Rhoddodd Gerallt Gymro, ar "
        "ddiwedd y ddeuddegfed ganrif, ei ystyr enwocaf i enw’r dref: Caerfyrddin, caer Myrddin.[[cite:cmp-mw-battle]]",
        "-> person-teulyddog.html | Teulyddog, nawddsant cyntaf Caerfyrddin",
        "## Abaty Battle a’r Esgob Bernard",
        "Tua 1110 rhoddodd y Brenin Harri I eglwys Sant Pedr yng Nghaerfyrddin i Abaty Battle yn Sussex, y tŷ a gododd ei "
        "dad ar faes Hastings, a chyda hi eglwys Llandeulyddog, gyda’i hen gysylltiadau parchus, a thir i ychydig "
        "fynaich. Ymsefydlodd cell fechan o fynaich Benedictaidd o Battle yno.[[cite:cmp-mw-battle,cmp-lloyd]] Ysgrifennodd "
        "croniclydd Battle am yr hen eglwys fel un a sefydlwyd ‘yn yr amseroedd hynaf’ er "
        "anrhydedd i Sant Theodore, enw Lladin a osodwyd dros enw Teulyddog ei hun.[[cite:cmp-lloyd]]",
        "Nid arhosodd y mynaich yn hir. Yn 1115 gwnaed Bernard, clerigwr Normanaidd a fuasai’n gaplan ac yn ganghellor i’r "
        "Frenhines Matilda, yn esgob Tyddewi, yr esgob Normanaidd cyntaf ar yr esgobaeth. Roedd arno eisiau tŷ o "
        "ganoniaid Awstinaidd yng Nghaerfyrddin, a phwysodd ar Battle nes i’r mynaich, yn 1125, ildio’u hawl a mynd adref; "
        "talodd y brenin i Battle am ei golled â maenor Langrish yn Hampshire, gwerth saith deg swllt. Dywed cronicl Battle, "
        "yn dal yn chwerw am y golled, i’r esgob gael ei ‘hudo gan hyfrydwch y lle’.[[cite:cmp-dwb-bernard,cmp-mw-battle,cmp-lloyd]] "
        "Mae Monastic Wales, Lloyd a’r Bywgraffiadur Cymreig yn rhoi 1125 am ddyfodiad y canoniaid; mae Samuel Lewis a "
        "Gwenogvryn Evans, gan ddilyn yr hen lyfrau, yn dyddio’r sefydlu i tua 1148, y flwyddyn y bu farw’r Esgob "
        "Bernard.[[cite:cmp-lewis,pt1222q-ev-intro]]",
        "Dilynai’r canoniaid Reol Awstin Sant. Offeiriaid oeddent yn byw gyda’i gilydd dan brior, mewn casogau du a "
        "mentyll du, ac felly fe’u gelwid y Canoniaid Duon.[[cite:cmp-lewis,pt1222r-sk-yscolan]] Cysegrwyd eu heglwys i Sant "
        "Ioan Efengylydd a Sant Teulyddog. Ymhen amser cymerodd yr Efengylydd y lle blaenaf, a gelwid y tŷ’n syml yn Sant "
        "Ioan, ond ni chollwyd enw Teulyddog erioed: mae Llyfrgell Genedlaethol Cymru yn dal i enwi’r Llyfr Du ar ôl "
        "priordy Sant Ioan Efengylydd a Theulyddog.[[cite:cmp-mw-found,cmp-lloyd,lt-nlw-black]]",
        "## Bledri a Rhoddion y Tir",
        "Cafodd y priordy newydd ei waddoli gan bobl y tir o’i gwmpas, yn Gymry yn ogystal â Normaniaid. Ymysg ei roddwyr "
        "cyntaf roedd Bledri ap Cydifor, a adwaenid fel ‘Bleheric y Cymro’ ymysg marchogion Caerfyrddin ac mewn mannau "
        "eraill fel Bledri Latimer, y Cyfieithydd, y gŵr a gludai eiriau’r brenin at ei bobl ei hun. Rhoddodd Bledri bedair "
        "aradr o dir i’r canoniaid yn Eglwys Newydd, rhodd a gadarnhawyd gan Harri I rhwng 1129 a "
        "1134.[[cite:cmp-lloyd]] Rhoddodd yr Esgob Bernard ddwy aradr o dir yng Nghwmau, a rhoddodd Alfred Drue gapel Sant "
        "Cain yn Llangain gydag aradr o dir wrth ei ymyl. Daeth aradr arall, Pentewy ger Llansteffan, yn ôl i’r canoniaid "
        "o Battle.[[cite:cmp-ac1876,cmp-lloyd]]",
        "Hanner canrif yn ddiweddarach casglodd y Brenin Harri II yr holl roddion hyn i un siarter fawr, a ddyddir gan ei "
        "thystion i rhwng 1176 a 1184. I eglwys Sant Ioan Efengylydd Caerfyrddin a’i chanoniaid rhoddodd, yn elusen "
        "dragwyddol, ‘hen ddinas Caerfyrddin’ gyda’r cyfan a berthynai iddi, eglwys Sant Pedr yn y dref ynghyd â chapel "
        "castell y brenin ei hun, a thiroedd Bledri, Bernard ac Alfred Drue.[[cite:cmp-ac1876]] Eglwys Sant Pedr, eglwys "
        "blwyf fawr y dref, oedd eglwys y canoniaid o hynny hyd y diwedd, ac i Sant Pedr y cludwyd nifer o henebion y "
        "priordy ar y diwedd.[[cite:cmp-ac1876,cmp-lewis]]",
        "## Arglwyddi Hen Gaerfyrddin",
        "Llywodraethai’r priorion eu hen dref fel arglwyddi. Yn 1876 gosododd Alcwyn Evans, hanesydd Caerfyrddin, eu "
        "hawliau allan o’r siarteri: marchnad bob dydd Llun, ffair flynyddol ar 28 a 29 Awst, rheolaeth ar fara a chwrw, "
        "carchar a philer cosb, crwner o’u heiddo eu hunain, llys cantref a gynhelid bob pythefnos yn eglwys Sant Pedr, a "
        "llys Cymreig a eisteddai bob mis. Mae’r llys Cymreig yn arwydd o bwy oedd yn byw yn Hen Gaerfyrddin: Cymry tref "
        "y sant, y gwrandewid eu hachosion yn eu llys eu hunain dan eu harfer eu hunain, wrth ymyl bwrdeistref Saesneg y "
        "castell.[[cite:cmp-ac1876]]",
        "Cyrhaeddai eglwysi’r canoniaid ymhell i’r wlad. Daliaent eglwysi Sant Pedr, Abergwili, Abernant, Llanllwni, "
        "Llanfihangel-ar-arth, Llanybydder a Merthyr, a chapeli yng Nghynwyl Elfed, Llanllwch, Llandeilo Abercywyn, "
        "Llanllawddog, Pencader a mannau eraill, gyda chapel y castell yn y dref.[[cite:cmp-ac1876]] Rhoddodd y Taxatio tua "
        "1291 incwm clir y priordy yn £13 6s 2c, ond erbyn 1379 roedd casglwyr treth y brenin yn prisio’i ystadau yn "
        "esgobaeth Tyddewi yn 240 marc y flwyddyn, ac ar drothwy’r cau rhestrodd y Valor Ecclesiasticus saith capel a berthynai i’r tŷ.[[cite:cmp-mw-wealth]]",
        "-> place-talley.html | Abaty Talyllychau, cymdogion y canoniaid i fyny dyffryn Tywi",
        "## Llyfr Du Caerfyrddin",
        "Y peth mwyaf a roddodd y priordy i Gymru yw llyfr bychan o bedair dalen a deugain ar ddeg o femrwn. Credir mai "
        "Llyfr Du Caerfyrddin, Peniarth 1 yn Llyfrgell Genedlaethol Cymru heddiw, yw’r llawysgrif gynharaf sydd wedi "
        "goroesi a ysgrifennwyd yn gyfan gwbl yn Gymraeg. Gwaith un copïydd ydyw, yn ysgrifennu ar wahanol adegau yn ei "
        "fywyd cyn tua 1250 ac o’i gwmpas: llythrennau mawr ar ei ugain dalen gyntaf, rhai llawer llai o’r unfed ar hugain "
        "ymlaen. Daw ei enw o liw ei rwymiad ac o’i gysylltiad â phriordy Sant Ioan Efengylydd a Theulyddog, ac mae "
        "Monastic Wales yn cofnodi mai yn y priordy yr ysgrifennwyd neu y copïwyd ef.[[cite:lt-nlw-black,cmp-mw-bbc,pt1222r-sk-bbnotes]]",
        "Ysgrifennodd Gwenogvryn Evans, a argraffodd y llyfr yn 1906, mai gwŷr o Ddeheubarth a’i lluniodd, a bod eu hacen "
        "i’w chlywed o hyd yng nghyffiniau ei gartref, a bod ei gopïydd, yn ôl ei sillafu, yn frodor o Gaerfyrddin neu o "
        "gyffiniau agos y priordy. Mae ei gerddi crefyddol, ei emynau a’i weddïau, gyda Benedicite y Cymry yn eu plith, "
        "yn llefaru am y tŷ lle’i hysgrifennwyd.[[cite:pt1222q-ev-intro]] Mae’n agor ag ymddiddan Myrddin a Thaliesin, ac "
        "yn cadw’r Afallennau, penillion y coed afalau yn llais Myrddin, marwnad Geraint yn Llongborth, a Pa Gŵr, lle "
        "mae Arthur yn enwi ei arwyr i’r porthor sy’n gwarchod y porth.[[cite:pt1222q-ev-intro,am6-bbc-afallennau,sp-cado-geraint,td2611i-skene-pagur]] Darllenodd W. "
        "F. Skene gerdd Ysgolan, y marchog yn y cop du ar y march du, fel darlun o Ganon Du, un o ganoniaid y priordy ei "
        "hun.[[cite:pt1222r-sk-yscolan]]",
        "-> event-the-black-book-of-carmarthen.html | Llyfr Du Caerfyrddin",
        "-> text-ymddiddan-myrddin-thaliesin.html | Ymddiddan Myrddin a Thaliesin, cerdd gyntaf y llyfr",
        "## Canoniaid Cymreig a Phrior Cymreig",
        "Tŷ Cymreig yng nghanol gwlad Gymreig oedd y priordy, a daliai ei ganoniaid ef fel eu heiddo eu hunain. Yn 1208 "
        "gorchmynnodd y Brenin John i William de Londres drosglwyddo’r priordy i brior Llanthony ger Caerloyw, a "
        "daeth canoniaid o Gaerloyw i Gaerfyrddin i’w gymryd. Daeth ail orchymyn yn fuan wedyn: roedd esgob Tyddewi i "
        "symud canoniaid Llanthony a chadw Cadifor, y prior Cymreig, yn ei dŷ. Talodd Cadifor ddeg marc i’r brenin, a "
        "chadwodd Caerfyrddin ei phrior ei hun.[[cite:cmp-mw-1208]]",
        "Safodd y canoniaid dros eu hawliau yn erbyn newydd-ddyfodiaid o bob math. Pan ymsefydlodd y brodyr Ffransisgaidd "
        "y tu allan i’r muriau yn y drydedd ganrif ar ddeg, daeth pobl y dref i garu eglwys y brodyr fel man claddu, a "
        "dilynodd y rhoddion a’r cymynroddion y beddau. Ni fynnai’r prior, arglwydd yr hen dref, weld ei blwyf yn cael ei "
        "wagio, ac yn 1391 galwyd ar weinidog y Ffransisgiaid yn Lloegr, John Tyssyngton, i setlo’r mater rhyngddynt.[[cite:cmp-mw-friars]] "
        "Yn 1379 trethwyd y prior fel pennaeth tŷ o wyth canon; yn 1536 roedd deuddeg, ac enw Cymreig oedd gan y prior "
        "olaf, Griffith Williams.[[cite:cmp-mw-wealth,cmp-mw-close]]",
        "-> place-friaries-of-wales.html | Brodyr Cymru’r Oesoedd Canol, cymdogion y canoniaid yn y dref",
        "## Haf Owain Glyndŵr, 1403",
        "Yn haf 1403 daeth rhyfel Owain Glyndŵr i Dywi. Ar 7 Gorffennaf ysgrifennodd cwnstabl Dinefwr ar frys fod Owain, "
        "gyda Henri Don, Rhys Ddu a chapteiniaid eraill, wedi ennill tref Caerfyrddin, a bod y castell wedi’i ildio i "
        "Owain. Gorweddai’r priordy y tu allan i’r castell ac yn llwybr y rhyfel, ac fe’i hysbeiliwyd, a chludwyd ei "
        "siarteri a’i gofnodion ymaith.[[cite:cmp-ac1876,cmp-mw-1403]] Ar 16 Chwefror 1404 cadarnhaodd Harri IV diroedd y "
        "canoniaid o’r newydd, am fod eu siarteri wedi’u cymryd gan y gwrthryfelwyr, ac mae cadarnhad diweddarach yn "
        "dweud yn blaen fod siarteri’r priordy wedi’u llosgi.[[cite:cmp-ac1876]]",
        "I Gymry dyffryn Tywi roedd haf 1403 yn haf o obaith, pan chwifiai baner Owain dros Gaerfyrddin a phan oedd hen dref "
        "Teulyddog, am dymor, yn nwylo Tywysog Cymru. Ailgododd y canoniaid eu tŷ wedi i’r rhyfel fynd heibio. Ganrif "
        "yn ddiweddarach disgrifiodd John Leland, hynafiaethydd y brenin, ‘a Priori of Blake Chanons, standing in Old "
        "Cairmardine, on the river side’, priordy o Ganoniaid Duon yn Hen Gaerfyrddin ar lan yr afon, yno o hyd uwchlaw "
        "Tywi lle bu eglwys Teulyddog.[[cite:cmp-ac1876]]",
        "-> battle-owain-takes-carmarthen.html | Owain Glyndŵr yn cipio Caerfyrddin, 1403",
        "## Y Cau yn 1537",
        "Daeth y diwedd dan Harri VIII. Ym mis Gorffennaf 1534 cydnabu’r Prior Griffith Williams y brenin yn ben goruchaf "
        "ar yr eglwys, a’r un mis cafodd bensiwn.[[cite:cmp-mw-close]] Yn y Valor Ecclesiasticus yn 1535 cofnododd comisiynwyr y brenin £34 10s 8c y flwyddyn o eiddo’r priordy a £139 10s o’i eglwysi, £174 0s 8c i gyd, ac roedd £164 0s 4c ar ôl wedi talu’r taliadau arno.[[cite:cmp-valor]] Yn 1536 roedd deuddeg canon yn dal i fyw yno.[[cite:cmp-mw-close]] Ar 17 Chwefror 1537 "
        "diddymwyd priordy Sant Ioan Efengylydd a Sant Teulyddog. Rhoddodd Samuel Lewis ei incwm adeg y cau yn £174 8s "
        "8c.[[cite:cmp-mw-close,cmp-lewis]]",
        "Aeth yr adeiladau’r un ffordd â’r rhan fwyaf o dai Cymru. Tynnwyd eglwys y priordy i lawr wedi’r cau, a chludwyd "
        "nifer o’i henebion hynafol i eglwys Sant Pedr yn y dref. Ym mlwyddyn pymtheg ar hugain Harri VIII, 1543 i 1544, "
        "rhoddwyd y safle i Richard Andrews a Nicholas Temple.[[cite:cmp-lewis,cmp-ac1876]] Aeth hawliau’r canoniaid dros "
        "Hen Gaerfyrddin, marchnad y Llun, ffair Awst a’r llys Cymreig misol, o ddwylo’r eglwys a’u daliasai er dyddiau "
        "Harri II.[[cite:cmp-ac1876]]",
        "## Syr John Prys a’r Llyfr Du",
        "Cymro a achubodd drysor mwyaf y priordy. Roedd Syr John Prys o Aberhonddu yn un o swyddogion Thomas Cromwell, "
        "notari a gofnodai adroddiadau ymwelwyr y mynachlogydd ac a fu’n ymwelydd ei hun, ac roedd hefyd yn un o’r "
        "casglwyr cyntaf o lawysgrifau Cymraeg.[[cite:cmp-dwb-price]] Adeg cau’r tai rhoddodd trysorydd eglwys Tyddewi "
        "iddo lawysgrif a fu’n eiddo i’r priordy yng Nghaerfyrddin, y Llyfr Du, a dyfynnodd Prys bennill olaf ei cherdd "
        "gyntaf yn ei Historiae Britannicae Defensio, ei amddiffyniad o hanes Brutus ac Arthur.[[cite:pt1222r-sk-bbnotes,cmp-dwb-price]] "
        "Yr un Prys a roddodd i Gymru ei llyfr printiedig cyntaf yn Gymraeg, Yn y Lhyvyr hwnn, yn 1546.[[cite:cmp-dwb-price]]",
        "O ddwylo Prys aeth y llyfr i Robert Vaughan o’r Hengwrt, casglwr mawr Meirionnydd, a wnaeth gopi cyflawn ohono "
        "yn ei law ei hun; mae wedi’i restru yn yr Hengwrt yng nghatalog William Maurice yn 1658, a chafodd Edward Lhuyd "
        "olwg frysiog arno yn 1696. Gyda llyfrau’r Hengwrt aeth at W. W. E. Wynne o Beniarth. Prynodd Syr John Williams ef yn 1904, "
        "ac yn 1909 daeth gyda llawysgrifau Peniarth i Lyfrgell Genedlaethol Cymru yn Aberystwyth, lle cedwir ef "
        "heddiw.[[cite:pt1222r-sk-bbnotes,lt-nlw-black,cmp-dwb-williams]]",
        "-> person-john-price.html | Syr John Prys, a achubodd y Llyfr Du",
        "-> story-hengwrt-library.html | Llyfrgell yr Hengwrt, lle cadwyd y Llyfr Du",
        "## Yr Hyn Sydd ar Ôl Heddiw",
        "Ychydig o’r priordy sy’n sefyll uwchben y ddaear. Yn y ddeunawfed ganrif defnyddiodd yr Arglwydd Cawdor y safle "
        "ar gyfer gwaith plwm, a daeth y muriau olaf i lawr yn y bedwaredd ganrif ar bymtheg.[[cite:cmp-mw-close,cmp-ac1876]] Yr hyn "
        "sydd ar ôl yw porthdy’r priordy yn Priory Street, y ffordd i mewn o’r stryd er yr Oesoedd Canol, a wnaed bellach yn "
        "bedwar tŷ ond sy’n cadw’i fynedfa fwaog, a rhan o fur y clos ar ochr ogleddol y parc wrth ei ymyl.[[cite:cmp-mw-site,cmp-ac1876]] "
        "Mae’r parc, Parc Hinds, yn agored i bawb, ac mae’n gorwedd dros galon tŷ’r canoniaid.[[cite:cmp-mw-site]]",
        "Dan y glaswellt mae’r priordy yno o hyd. Yn 1979 daeth cloddio yng nghornel de-orllewinol y parc o hyd i sylfeini’r "
        "eglwys, y cabidyldy a llety’r prior, gyda theils llawr gwydrog a gwydr lliw o ddiwedd yr Oesoedd Canol, a "
        "dangosodd fod yr eglwys wedi’i chodi ar ffurf croes, tua 180 troedfedd o hyd.[[cite:cmp-mw-site,cmp-mw-close]] Mae "
        "Priory Street ei hun yn cadw enw’r tŷ, ac mae’n rhedeg drwy’r hen dref Rufeinig lle cododd Teulyddog ei eglwys "
        "bymtheg can mlynedd yn ôl.[[cite:cmp-ac1876,sp-teulyddog-lbs]]",
        "-> town-carmarthen.html | Caerfyrddin, y dref",
        "-> place-carmarthen-castle.html | Castell Caerfyrddin, ar ei godiad tir uwchlaw Tywi",
        "Dechreuodd priordy Sant Ioan Efengylydd a Sant Teulyddog fel eglwys sant Cymreig o fewn muriau tref Rufeinig, un o "
        "saith esgobty Dyfed, a daeth i ben fel tŷ o ganoniaid dan brior ag enw Cymreig. Rhwng y ddau ddydd hynny cadwodd "
        "ei ganoniaid hen dref Caerfyrddin, cynnal eu llys Cymreig bob mis, amddiffyn eu prior eu hunain yn erbyn gwŷr y "
        "brenin yn 1208, a gweld baner Owain Glyndŵr dros y dref yn 1403. Yn fwy na dim, yn y blynyddoedd cyn tua 1250 ac "
        "o’i gwmpas, ysgrifennodd copïydd o Gaerfyrddin i un llyfr bach du gerddi Myrddin a Thaliesin, marwnad Geraint ac "
        "Arthur wrth y porth, a’r llyfr hwnnw, a achubwyd gan Syr John Prys ac a gadwyd yn yr Hengwrt, yw’r llawysgrif "
        "hynaf yn Gymraeg yn unig heddiw, y cyntaf o lawysgrifau Peniarth yn Llyfrgell Genedlaethol Cymru a rhodd barhaol tref Teulyddog i’r "
        "genedl.[[cite:sp-teulyddog-laws,cmp-ac1876,cmp-mw-1208,lt-nlw-black]]",
        "-> event-the-black-book-of-carmarthen.html | Llyfr Du Caerfyrddin",
        "-> person-teulyddog.html | Teulyddog, nawddsant cyntaf Caerfyrddin",
        "-> person-teilo.html | Teilo, athro Teulyddog",
        "-> person-myrddin.html | Myrddin, y mae’r Llyfr Du yn cadw’i gerddi",
        "-> person-john-price.html | Syr John Prys",
        "-> person-robert-vaughan-hengwrt.html | Robert Vaughan o’r Hengwrt",
        "-> battle-owain-takes-carmarthen.html | Owain Glyndŵr yn cipio Caerfyrddin, 1403",
        "-> place-friaries-of-wales.html | Brodordai Cymru",
        "-> place-whitland-abbey.html | Abaty Hendy-gwyn",
        "-> place-talley.html | Abaty Talyllychau",
        "-> town-carmarthen.html | Caerfyrddin",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
