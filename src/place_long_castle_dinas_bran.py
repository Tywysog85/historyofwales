"""Castell Dinas Brân: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its builders, people and wars). Same format as src/place_long.py. The new sources for the whole Dinas Brân
set (the place, Madog ap Gruffudd Maelor, Gruffudd ap Madog and Powys Fadog) are all kept here, prefix db2-.
Every source was opened and read before it went in. The older writers' hard words about the princes of Powys Fadog
(Pennant, Simpson, Borrow) are left out: only their facts, descriptions and the tradition are used (EDITORIAL.md)."""
from person_long_common import src

LONG, CITES = {}, {}

_ARCH = "https://archive.org/stream/"
_BRUT = _ARCH + "brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt"
_LLOYD = "https://archive.org/details/historyofwalesfr02lloyuoft"
_MYV = "https://archive.org/details/myvyrianarchaiol00jone"
_BRUT_BY = ("John Williams ab Ithel (ed. and trans.), Rolls Series (London: Longman, 1860); Internet Archive",
            "John Williams ab Ithel (gol. a chyf.), Rolls Series (Llundain: Longman, 1860); Internet Archive")
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
             "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_MYV_BY = ("Owen Jones, Edward Williams and William Owen Pughe (eds), second edition (Denbigh: Thomas Gee, 1870); Internet Archive",
           "Owen Jones, Edward Williams a William Owen Pughe (gol.), ail argraffiad (Dinbych: Thomas Gee, 1870); Internet Archive")


def _s(short_en, short_cy, title, by, note, url=None):
    return src(short_en, short_cy, title, by[0], by[1], note[0], note[1], url=url)


CITES["db2-brut-maelor"] = _s(
    "Brut y Tywysogion, 1860", "Brut y Tywysogion, 1860",
    "Brut y Tywysogion, or The Chronicle of the Princes, the years 1191–1236, pp. 237, 251, 256–257, 325", _BRUT_BY,
    ("Under 1191: ‘Gruffudd Maelor, king of Powys, died, the most generous of all the princes of Wales, and was honourably "
     "buried in Meivod’ (p. 237). Under 1197: Owain Cyfeiliog died at Ystrad Marchell, ‘the monastery which he himself had founded’, ‘and then died Owain, son of Gruffudd Maelor’ (p. 251). Under 1200: ‘Madog, son of "
     "Gruffudd Maelor, founded the monastery of Llanegwestl, near the old cross, in Yale’; the Welsh text reads ‘manachlawc "
     "Lenegwestyl yn ol yr hen groes yn Ial’ (pp. 256–257). Under 1236: ‘Madog, son of Gruffudd Maelor, the man who surpassed "
     "all in the celebrity of his manners, his generosity, and religion, for he was the special founder of monasteries, and "
     "was the supporter of the needy and poor and indigent, died, and was honourably buried in the monastery of Llanegwestl, "
     "which he had previously founded’ (p. 325).",
     "Dan 1191: bu farw Gruffudd Maelor, brenin Powys, ‘the most generous of all the princes of Wales’, a’i gladdu’n anrhydeddus "
     "ym Meifod (t. 237). Dan 1197: bu farw Owain Cyfeiliog yn Ystrad Marchell, y fynachlog a sefydlasai ef ei hun, ac yna bu farw Owain fab Gruffudd Maelor (t. 251). Dan 1200: sefydlodd Madog fab Gruffudd Maelor "
     "‘manachlawc Lenegwestyl yn ol yr hen groes yn Ial’ (tt. 256–257). Dan 1236: bu farw Madog fab Gruffudd Maelor, ‘the man "
     "who surpassed all in the celebrity of his manners, his generosity, and religion’, sylfaenydd arbennig mynachlogydd a "
     "chynhaliwr yr anghenus, y tlawd a’r rheidus, a’i gladdu’n anrhydeddus ym mynachlog Llanegwestl a sefydlasai (t. 325)."),
    url=_BRUT)

CITES["db2-brut-gruffudd"] = _s(
    "Brut y Tywysogion, 1860", "Brut y Tywysogion, 1860",
    "Brut y Tywysogion, or The Chronicle of the Princes, the years 1257–1269, pp. 345, 355", _BRUT_BY,
    ("Under 1257, after King Henry came with a large army to Degannwy about the feast of St Mary in August and returned to "
     "England in September: ‘Llywelyn, son of Gruffudd, was reconciled to Gruffudd, son of Madog, son of Gruffudd Maelor; and "
     "Gruffudd, son of Gwenwynwyn, was driven from his territory into banishment’. Under 1258: ‘a body of the nobles of Wales "
     "made an oath of fidelity to Llywelyn, son of Gruffudd, under pain of excommunication’ (p. 345). Under 1269: ‘the seventh "
     "day of the month of December, Gruffudd, son of Madog, lord of Maelor, and Madog the Little, his brother, died, and were "
     "buried at Llanegwestl’ (p. 355).",
     "Dan 1257, wedi i’r Brenin Harri ddod â llu mawr i Ddyganwy tua gŵyl Fair yn Awst a dychwelyd i Loegr ym mis Medi: "
     "‘Ac y kymodaod Llywelyn ab Gruffud a Gruffud ab Madaoc [ap Gruffydd Maelor], ac y gyrraod Gruffud ab Gwennwynwyn ar "
     "dehol oe gyfoeth’. Dan 1258 tyngodd cynulleidfa o uchelwyr Cymru ffyddlondeb i Lywelyn ap Gruffudd dan boen ysgymundod "
     "(t. 345). Dan 1269: ar y seithfed dydd o fis Rhagfyr bu farw Gruffudd ap Madog, arglwydd Maelor, a Madog Fychan ei frawd, "
     "a’u claddu yn Llanegwestl (t. 355)."),
    url=_BRUT)

CITES["db2-lloyd-madog"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 493 n., 583 n., 599, 615 n., 663, 683", _LLOYD_BY,
    ("The distinction between Powys Fadog and Powys Wenwynwyn ‘obviously arose about 1200’; the elder Madog (ap Maredudd) held "
     "the whole province, so the two names ‘could not have arisen before 1195’ (pp. 493 n., 583 n.). The Dream of Rhonabwy begins ‘Madawc uab maredud a oed idaw powys yny theruyneu. Sef yw hynny o porford hyt yg gwauan yg gwarthaf arwystli’ (p. 493 n.). In a Valle Crucis charter "
     "of 1202 Madog grants ‘all the pasture of the whole of my land’, namely Maelor Saesneg, Maelor, Iâl, Nanheudwy and "
     "Cynllaith (p. 583 n.). Ystrad Marchell supplied a convent to Northern Powys, ‘which had not yet received one’; on 28 "
     "January 1201 Madog, at the instance of the abbots of Whitland, Strata Florida, Ystrad Marchell and Cwm Hir, established "
     "the monks at Llyn Egwestl in Iâl, ‘in a valley known from the ancient pillar of King Elisedd as Glyn y Groes’, and gave "
     "them lands in Iâl and Glyndyfrdwy and near Wrexham and Chirk; ‘ere long their beautiful church rose upon the spot’ "
     "(p. 599). In 1205 Llywelyn and Madog ap Gruffydd of Northern Powys were expected to meet King John at Worcester (p. 615 n.). "
     "In 1223 Madog was among Llywelyn’s allies when he made peace at Montgomery (p. 663). Chief of Llywelyn’s northern vassals "
     "was Madog, ‘whose lands stretched from the Tanat to the outskirts of Chester, the founder of Valle Crucis, the lord of "
     "Overton Castle, towering on its cliff above the beautiful, sinuous course of the Dee’; until his death in 1236 ‘Madog was "
     "unswervingly faithful to his great chief’, and his fidelity put Llywelyn at his ease about his border (p. 683).",
     "Cododd y gwahaniaeth rhwng Powys Fadog a Phowys Wenwynwyn ‘tua 1200’; daliai’r Madog hŷn (ap Maredudd) y dalaith i gyd, "
     "felly ni allai’r ddau enw fod wedi codi cyn 1195 (tt. 493 n., 583 n.). Mae Breuddwyd Rhonabwy yn dechrau ‘Madawc uab maredud a oed idaw powys yny theruyneu. Sef yw hynny o porford hyt yg gwauan yg gwarthaf arwystli’ (t. 493 n.). Mewn siarter i Lyn y Groes yn 1202 mae Madog yn "
     "rhoi holl borfa ei dir i gyd, sef Maelor Saesneg, Maelor, Iâl, Nanheudwy a Chynllaith (t. 583 n.). Rhoddodd Ystrad "
     "Marchell gwfaint i Ogledd Powys, nad oedd ganddo un eto; ar 28 Ionawr 1201, ar gais abadau Hendy-gwyn, Ystrad Fflur, "
     "Ystrad Marchell a Chwm Hir, gosododd Madog y mynaich yn Llyn Egwestl yn Iâl, mewn cwm a elwid Glyn y Groes oddi wrth hen "
     "golofn y Brenin Elisedd, a rhoi iddynt diroedd yn Iâl a Glyndyfrdwy a ger Wrecsam a’r Waun; cyn hir cododd eu heglwys hardd "
     "ar y fan (t. 599). Yn 1205 disgwylid Llywelyn a Madog ap Gruffudd o Ogledd Powys i gyfarfod y Brenin John yng Nghaerwrangon "
     "(t. 615 n.). Yn 1223 roedd Madog ymhlith cynghreiriaid Llywelyn pan wnaeth heddwch yn Nhrefaldwyn (t. 663). Pennaf o "
     "ddeiliaid gogleddol Llywelyn oedd Madog, yr ymestynnai ei diroedd o Danat hyd gyrion Caer, sylfaenydd Glyn y Groes, "
     "arglwydd castell Overton ar ei glogwyn uwchben Dyfrdwy; hyd ei farw yn 1236 bu’n gwbl ffyddlon i’w bennaeth mawr (t. 683)."),
    url=_LLOYD)

CITES["db2-lloyd-gruffudd"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 709, 715, 723, 732, 735, 746–748, 759", _LLOYD_BY,
    ("Northern Powys was held by the sons of Madog ap Gruffydd, ‘of whom Gruffydd, who had married Emma, a daughter of Henry "
     "Audley, was the senior, ruling over the two Maelors, east and west of the Dee’ (p. 709). In 1256 and January 1257 Llywelyn’s armies overran Powys, burning the little town round Gruffydd ap Gwenwynwyn’s castle at Pool, and he withdrew beyond the Severn (p. 715). In January 1257 Llywelyn took the "
     "field and turned to Powys (p. 715); the king’s invasion of 1257 was ‘the king’s last invasion of Wales and the most unprofitable’; shortly after his withdrawal Gruffydd ap Madog resolved ‘to desert the "
     "English for the Welsh side’, and with this accession of strength Llywelyn completed his conquest of Southern Powys and "
     "brought the whole of North Wales under his power (p. 723). About 1 July 1263 ‘the prince of Wales, aided by Gruffydd ap "
     "Madog’, besieged Diserth, took it by storm on 4 August and utterly destroyed it (p. 732). On 5 January 1265 Henry of "
     "Montfort met Llywelyn and Gruffydd ap Madog at Hawarden and secured peace along the line of the Dee (p. 735). Before 1277 ‘the principality never wore so flourishing an aspect as in the year or two which preceded its reduction by Edward I.’, and Llywelyn’s ‘hold upon Powys was complete until the outbreak of the war’ (pp. 746–747); the Welsh ‘barons’ were those ‘whose homage formed the solid foundation of his titular dignity of “prince of Wales”’ (p. 746); ‘the storm of 1277 was followed by a calm which lasted for four years’ (p. 759). Gruffydd ap "
     "Madog of Maelor, ‘true to the policy of his house, had adhered to the cause of Gwynedd from an early stage in the struggle "
     "with Henry III.’, died in December 1269 and was buried in his father’s foundation of Valle Crucis; Powys Fadog came to his "
     "four sons, except Maelor Saesneg and its castle of Overton, kept for the dowager Emma Audley (in 1278 she resigned it to the "
     "king); Madog, the eldest, had Welsh Maelor or Bromfield, Gruffydd received Iâl (he appears as ‘dominus de Yale’ in February "
     "1278), Llywelyn the region south of the Dee, and Owain Bangor Is-coed, the ‘Bancornaburg’ of Bede; the provision they made for their mother in 1270, "
     "‘by a deed executed at Dinas Brân Castle, was submitted to Llywelyn for his approval’. In an ode by the poet Llygad Gŵr "
     "the son Llywelyn is called ‘dreic y weun’ (the Dragon of Chirk), with his exploits in the Ceiriog valley and against "
     "Whittington and Ellesmere; he held Glyndyfrdwy too, and Llanarmon in Cynllaith (pp. 747–748 and notes).",
     "Deiliaid Gogledd Powys oedd meibion Madog ap Gruffudd, a Gruffudd, a briododd Emma ferch Henry Audley, oedd yr hynaf, yn "
     "rheoli’r ddau Faelor i’r dwyrain ac i’r gorllewin o Ddyfrdwy (t. 709). Yn 1256 ac Ionawr 1257 goresgynnodd byddinoedd Llywelyn Bowys, gan losgi’r dref fechan o gwmpas castell Gruffudd ap Gwenwynwyn yn y Trallwng, a chiliodd yntau y tu hwnt i Hafren (t. 715). Ym mis Ionawr 1257 aeth Llywelyn i’r maes a throi at "
     "Bowys (t. 715); goresgyniad 1257 oedd goresgyniad olaf y brenin ar Gymru a’r mwyaf di-fudd; yn fuan wedi iddo gilio penderfynodd Gruffudd ap Madog ymuno â’r ochr Gymreig, a chyda’r nerth "
     "newydd hwn gorffennodd Llywelyn oresgyn De Powys a dwyn holl Ogledd Cymru dan ei awdurdod (t. 723). Tua 1 Gorffennaf 1263 "
     "gwarchaeodd tywysog Cymru, gyda chymorth Gruffudd ap Madog, ar Ddiserth, a’i gipio drwy ymosod ar 4 Awst a’i ddinistrio’n llwyr "
     "(t. 732). Ar 5 Ionawr 1265 cyfarfu Harri de Montfort â Llywelyn a Gruffudd ap Madog ym Mhenarlâg a sicrhau heddwch ar hyd "
     "llinell Dyfrdwy (t. 735). Cyn 1277 ni bu golwg mor llewyrchus ar y dywysogaeth erioed ag yn y flwyddyn neu ddwy cyn i Edward I ei chwtogi, ac roedd gafael Llywelyn ar Bowys yn gyflawn hyd ddechrau’r rhyfel (tt. 746–747); y ‘barwniaid’ Cymreig oedd y rhai yr oedd eu gwrogaeth yn sylfaen gadarn i’w urddas teitlaidd yn ‘dywysog Cymru’ (t. 746); dilynwyd storm 1277 gan dawelwch a barhaodd bedair blynedd (t. 759). Bu Gruffudd ap Madog o Faelor, ‘yn ffyddlon i bolisi ei dŷ’, yn glynu wrth achos Gwynedd o gyfnod "
     "cynnar; bu farw ym mis Rhagfyr 1269 a’i gladdu yn sefydliad ei dad, Glyn y Groes; daeth Powys Fadog i’w bedwar mab, heblaw "
     "Maelor Saesneg a’i chastell Overton, a gadwyd i’r weddw Emma Audley (yn 1278 ildiodd hi hwy i’r brenin); cafodd Madog, yr "
     "hynaf, Faelor Gymraeg neu Bromfield, Gruffudd Iâl (fe’i gelwir ‘dominus de Yale’ ym mis Chwefror 1278), Llywelyn y wlad i’r "
     "de o Ddyfrdwy, ac Owain Fangor Is-coed, ‘Bancornaburg’ Beda; cyflwynwyd y ddarpariaeth a wnaethant i’w mam yn 1270, mewn gweithred a lofnodwyd "
     "yng nghastell Dinas Brân, i Lywelyn am ei gymeradwyaeth. Mewn awdl gan y bardd Llygad Gŵr gelwir y mab Llywelyn yn ‘dreic y "
     "weun’ (Draig y Waun), a sonnir am ei gampau yn Nyffryn Ceiriog ac yn erbyn Whittington ac Ellesmere; daliai Lyndyfrdwy hefyd, "
     "a Llanarmon yng Nghynllaith (tt. 747–748 a’r nodiadau)."),
    url=_LLOYD)

CITES["db2-morris"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, pp. 122–123, 129, 145, 148, 153, 178",
    ("J. E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
     "J. E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive"),
    ("In the spring of 1277 the earls of Warwick and Lincoln were able to do much before the king’s advance (p. 122); Roger "
     "l’Estrange was ‘entrusted with the ward of Dinas Bran on the middle Dee’ (p. 123); by the summer ‘Bromfield and the middle "
     "Dee, also the country round Hawarden’ were clear, so Edward’s army could advance along the estuary (p. 129). After the war "
     "Rhuddlan and Dinas Bran ‘were held apart as special royal strongholds’, Dinas Bran by Roger l’Estrange at a salary of "
     "£100 (p. 145). In November 1281 the custody of Dinas Bran became vacant ‘and was conferred upon the Earl of Surrey’ (p. 148). "
     "On 21 March 1282 Dafydd ‘swooped down on Hawarden’; ‘Ruthin and Dinas Bran had to be reconquered by the English, and "
     "therefore were now in his hands, though Dinas Bran had been garrisoned by l’Estrange quite recently’ (p. 153). In the first "
     "fortnight of September 1282 Grey occupied Ruthin, Edward and Lincoln overran the land between the Clwyd and the Conwy in September and October, and Denbigh fell in the middle of October, while the Earl of Surrey pushed along the middle Dee; ‘Dinas Bran fell before the Earl of Surrey’; the grants of conquered land were made ‘in acknowledgement of real military service’, and on "
     "7 October ‘the castle of Dinas Bran, with the lands of Yale and Bromfield, but exclusive of Hope, went to the Earl of "
     "Surrey for four knights’ fees’; on 16 October the Earl of Lincoln received Rhos and Rhufoniog with Denbigh, and Reginald de Grey Dyffryn Clwyd with Ruthin (p. 178).",
     "Yng ngwanwyn 1277 llwyddodd ieirll Warwick a Lincoln i wneud llawer cyn i’r brenin symud (t. 122); rhoddwyd i Roger "
     "l’Estrange ofal Dinas Brân ar Ddyfrdwy ganol (t. 123); erbyn yr haf roedd Bromfield a Dyfrdwy ganol, a’r wlad o gwmpas "
     "Penarlâg, yn glir, fel y gallai byddin Edward symud ar hyd yr aber (t. 129). Wedi’r rhyfel cadwyd Rhuddlan a Dinas Brân ar "
     "wahân yn gestyll brenhinol arbennig, Dinas Brân gan Roger l’Estrange am gyflog o £100 (t. 145). Ym mis Tachwedd 1281 aeth "
     "gofal Dinas Brân i Iarll Surrey (t. 148). Ar 21 Mawrth 1282 disgynnodd Dafydd ar Benarlâg; roedd yn rhaid i’r Saeson "
     "ailennill Rhuthun a Dinas Brân, felly roeddent yn ei ddwylo ef yn awr, er bod l’Estrange wedi rhoi garsiwn yn Ninas Brân yn "
     "ddiweddar (t. 153). Ym mhythefnos cyntaf Medi 1282 cipiodd Grey Ruthun, aeth Edward a Lincoln dros y tir rhwng Clwyd a Chonwy ym Medi a Hydref, a syrthiodd Dinbych ganol mis Hydref, tra gwthiai Iarll Surrey ar hyd Dyfrdwy ganol; syrthiodd Dinas Brân iddo; rhoddwyd y tiroedd i gydnabod gwasanaeth milwrol, ac ar 7 Hydref "
     "aeth castell Dinas Brân, gyda thiroedd Iâl a Bromfield ond heb yr Hob, i Iarll Surrey am wasanaeth pedwar marchog; ar 16 Hydref cafodd Iarll Lincoln Ros a Rhufoniog gyda Dinbych, a Reginald de Grey Ddyffryn Clwyd gyda Rhuthun (t. 178)."),
    url="https://archive.org/details/welshwarsofedwar00morr")

CITES["db2-pennant"] = _s(
    "Pennant, Tours in Wales, vol. I", "Pennant, Tours in Wales, cyf. I",
    "Tours in Wales, vol. I, pp. 265–267, 359–365",
    ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
     "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive"),
    ("Gruffudd ap Madog was ‘commonly called lord of Dinas Bran, because he made that fortress his chief residence’; his four "
     "sons Madog, Llywelyn, Gruffudd and Owain witnessed his settlement on their mother Emma and after his death renewed and "
     "added to it; it is told that the young sons of Madog, the eldest son, given in wardship by Edward I to John earl Warren "
     "and Roger Mortimer, were drowned under Holt bridge (pp. 265–267). Llangollen is ‘seated in a most romantic spot’, and the "
     "mountain ‘whose summit is crowned with the antient castle Bran, is uncommonly grand’; ‘I know no place in North Wales, "
     "where the refined lover of picturesque scenes, the sentimental, or the romantic, can give a fuller indulgence to his "
     "inclination’. The ascent begins near the foot of the bridge; the remains nearly cover the summit of ‘a vast conoid hill, "
     "steeply sloped on every side’, oblong, of the coarse stone of the country with a few free-stone mouldings, the less steep "
     "side defended by deep trenches cut through the solid rock; ‘one of our primitive Welsh castles’, the chief seat of the "
     "lords of Iâl. Pennant would not derive the name from Brennus, nor from bryn or brân, a crow, but from ‘the mountain river "
     "Bran, that runs down its side’. Leland speaks of it as a demolished place, where an eagle built every year in the rocks "
     "near by and a man was lowered in a basket to take the young, with another basket over his head against the old birds. "
     "About 1390 the castle was the home of ‘a celebrated beauty, descended from the house of Tudor Trevor’, Myfanwy Vechan, "
     "who won the heart of the bard Hywel ab Einion Lygliw; Pennant prints an English version of his ode (‘Far from Myfanwy’s "
     "marble tow’rs’, ‘To Bran, upon a stately steed’, ‘O, lovely flow’r of Trevor’s race’), and notes that the original was "
     "found written on parchment in the castle of Dinas Bran (pp. 359–365).",
     "Gelwid Gruffudd ap Madog yn gyffredin yn arglwydd Dinas Brân am mai’r gaer honno oedd ei brif gartref; tystiodd ei bedwar mab, "
     "Madog, Llywelyn, Gruffudd ac Owain, i’r gwaddol a roddodd i’w mam Emma, ac wedi ei farw adnewyddu ac ychwanegu ato; dywedir "
     "i feibion bychain Madog, y mab hynaf, a roddwyd gan Edward I yng ngofal John iarll Warren a Roger Mortimer, gael eu boddi dan "
     "bont Holt (tt. 265–267). Saif Llangollen ‘in a most romantic spot’, ac mae’r mynydd a goronir gan hen gastell Brân ‘uncommonly "
     "grand’; ni wyddai Pennant am unman yng Ngogledd Cymru lle gallai carwr golygfeydd hardd, y teimladwy neu’r rhamantus gael mwy "
     "o’i fodd. Mae’r esgyn yn dechrau ger troed y bont; mae’r olion bron â gorchuddio copa bryn mawr pigfain, serth ar bob ochr, "
     "yn hirsgwar, o garreg arw’r wlad gydag ychydig o fowldiau carreg nadd, a’r ochr leiaf serth wedi’i hamddiffyn gan ffosydd "
     "dwfn wedi’u torri drwy’r graig; un o gestyll cynnar y Cymry, prif sedd arglwyddi Iâl. Ni fynnai Pennant darddu’r enw o "
     "Brennus, nac o ‘bryn’ nac o ‘brân’, ond o’r nant fynydd Brân sy’n rhedeg i lawr ei ochr. Dywed Leland ei fod yn lle wedi’i "
     "ddymchwel, lle nythai eryr bob blwyddyn yn y creigiau gerllaw, a gollyngid dyn i lawr mewn basged i gymryd y cywion, gyda "
     "basged arall dros ei ben rhag yr hen adar. Tua 1390 roedd y castell yn gartref i ferch brydferth enwog o dŷ Tudur Trefor, "
     "Myfanwy Fychan, a enillodd galon y bardd Hywel ab Einion Lygliw; mae Pennant yn argraffu fersiwn Saesneg o’i awdl, ac yn nodi "
     "i’r gwreiddiol gael ei ganfod wedi’i ysgrifennu ar femrwn yng nghastell Dinas Brân (tt. 359–365)."),
    url="https://archive.org/details/toursinwales01penn")

CITES["db2-borrow"] = _s(
    "Borrow, Wild Wales", "Borrow, Wild Wales",
    "Wild Wales: its People, Language, and Scenery, pp. 15–20",
    ("George Borrow (London: John Murray, 1888 edition; first published 1862); Internet Archive",
     "George Borrow (Llundain: John Murray, argraffiad 1888; cyhoeddwyd gyntaf 1862); Internet Archive"),
    ("Between the Dee and the Eglwysig rocks ‘rises a lofty hill, on the top of which are the ruins of Dinas Bran, which bear no "
     "slight resemblance to a crown’ (p. 15). ‘The name is generally supposed to signify Crow Castle, bran being the British word "
     "for crow, and flocks of crows being frequently seen hovering over it. It may, however, mean the castle of Bran or Brennus, "
     "or the castle above the Bran, a brook which flows at its foot’; ‘Dinas Bran was a place quite impregnable in the old "
     "time’. The bard Roger Cyffyn, at the beginning of the seventeenth century, wrote an englyn on it, which Borrow gives in "
     "English: ‘Gone, gone are thy gates, Dinas Bran on the height! / Thy warders are blood-crows and ravens, I trow’ (pp. 16–17). "
     "From the top the view to the west is extensive, reaching on a fine day, some say, to the Wyddfa, the peak of Snowdon "
     "(pp. 19–20).",
     "Rhwng Dyfrdwy a chreigiau Eglwyseg mae bryn uchel, ac ar ei gopa adfeilion Dinas Brân, sy’n debyg iawn i goron (t. 15). "
     "Tybir yn gyffredin fod yr enw’n golygu Castell y Frân, gan fod heidiau o frain i’w gweld yn aml uwch ei ben; ond gall olygu "
     "castell Brân neu Brennus, neu’r castell uwchben y Frân, nant sy’n llifo wrth ei droed; roedd Dinas Brân yn lle cwbl "
     "anorchfygol yn yr hen amser. Canodd y bardd Roger Cyffyn, ar ddechrau’r ail ganrif ar bymtheg, englyn iddo, a rydd Borrow "
     "yn Saesneg: ‘Gone, gone are thy gates, Dinas Bran on the height!’ (tt. 16–17). O’r copa mae’r olygfa tua’r gorllewin yn eang, "
     "gan gyrraedd ar ddiwrnod braf, medd rhai, hyd yr Wyddfa (tt. 19–20)."),
    url="https://archive.org/details/wildwalesitspeop00borr")

CITES["db2-simpson"] = _s(
    "Simpson, History of Llangollen, 1853", "Simpson, History of Llangollen, 1853",
    "History of Llangollen and its Vicinity, pp. 45–57",
    ("W. T. Simpson (Llangollen: Hugh Jones, 1853); Internet Archive",
     "W. T. Simpson (Llangollen: Hugh Jones, 1853); Internet Archive"),
    ("Simpson gives the account of the building of Castell Dinas Brân from ‘the fragment of an old Welch book’ lent him by "
     "Edward Morris of Rhisgog: the Duke of Cornwall left his kingdom to his twin sons, Beli the firstborn and Bran the younger; "
     "when they were about to fight, their mother, the old Queen Corwena, knelt between them and begged them to make peace; they "
     "embraced and dismissed their armies, and ‘Beli went to New Troy, and Bran took up his residence at a strong fortress, which "
     "he had built near Llan-collen, and called Dinas Bran, after his own name’, while the queen built a small town on her own "
     "land and named it after herself, Corwen. He gives a second version from the Brut: ‘Beli and Bran were the sons of Dyfnwal’, "
     "reconciled by their mother. Simpson himself held the name to mean ‘The Castle of the City of Bran’, from a British king of "
     "that name, rather than from the stream or from the crow. The castle seemed about a hundred yards long by fifty wide; a "
     "room had been built on the top for the shelter of visitors, the key kept at a little white cottage half way up the hill by "
     "a woman named Parry, who guided visitors and gave them tea; eagles and hawks used to breed in the Eglwyseg rocks; in 1853 "
     "the castle belonged to Mrs Myddelton Biddulph of Chirk Castle (pp. 45–57).",
     "Mae Simpson yn rhoi’r hanes am godi Castell Dinas Brân o ddarn o hen lyfr Cymraeg a fenthyciodd Edward Morris o Rhisgog "
     "iddo: gadawodd Dug Cernyw ei deyrnas i’w efeilliaid, Beli’r cyntafanedig a Brân yr ieuengaf; pan oeddent ar fin ymladd, "
     "penliniodd eu mam, yr hen Frenhines Corwena, rhyngddynt ac erfyn arnynt i gymodi; cofleidiodd y ddau a gollwng eu byddinoedd, "
     "ac aeth Beli i Droea Newydd, a chartrefodd Brân mewn caer gadarn a gododd ger Llangollen a’i galw’n Ddinas Brân ar ei enw ei "
     "hun, tra cododd y frenhines dref fechan ar ei thir ei hun a’i henwi ar ei hôl ei hun, Corwen. Rhydd ail fersiwn o’r Brut: "
     "meibion Dyfnwal oedd Beli a Brân, a gymodwyd gan eu mam. Credai Simpson ei hun mai ‘Castell Dinas Brân’ yw castell dinas "
     "Brân, ar ôl brenin Brythonig o’r enw hwnnw, yn hytrach nag ar ôl y nant na’r frân. Roedd y castell tua chan llath o hyd a "
     "hanner can llath o led; codwyd ystafell ar y copa i gysgodi ymwelwyr, a’r allwedd yn cael ei chadw mewn bwthyn bach gwyn "
     "hanner ffordd i fyny’r bryn gan wraig o’r enw Parry, a dywysai ymwelwyr a rhoi te iddynt; arferai eryrod a hebogiaid fridio "
     "yng nghreigiau Eglwyseg; yn 1853 roedd y castell yn eiddo i Mrs Myddelton Biddulph o Gastell y Waun (tt. 45–57)."),
    url="https://archive.org/details/historyllangoll00simpgoog")

CITES["db2-myv-myfanwy"] = _s(
    "Myvyrian Archaiology, 1870", "Myvyrian Archaiology, 1870",
    "The Myvyrian Archaiology of Wales, pp. 339–340: ‘Awdl i Fefanwy Fechan o Gastell Dinas Bran’", _MYV_BY,
    ("The awdl to Myfanwy Fychan of Castell Dinas Brân, signed ‘Hwyel ap Eingion Lygliw ai cant’. It opens ‘Neud wyf ddihynwyf "
     "hoen Creirwy hoywged, / A’m hudodd fal Garwy’, and speaks of ‘mynor gaer Fefanwy’ (Myfanwy’s marble fortress). The poet "
     "rides to ‘eurllŷs Fran’ (the golden court of Brân), ‘brenhinblas Bran’ (the royal palace of Brân) and ‘ucheldir Bran’ "
     "(the highland of Brân), and calls her ‘Lliw eiry cymmar pen Aran’ (the colour of the snow on the top of Aran) and ‘Lloer "
     "bryd … o lŷs Fran’ (a moon of beauty from the court of Brân); it names Trystan, and ends ‘O’r wenllys ger din-brain’ "
     "(from the white court by the fort of the crows). A note from Dr John Davies says this Hywel was uncle of Gruffudd Llwyd "
     "ap Dafydd ab Einion Lygliw.",
     "Yr awdl i Fyfanwy Fechan o Gastell Dinas Brân, dan yr enw ‘Hwyel ap Eingion Lygliw ai cant’. Mae’n agor ‘Neud wyf ddihynwyf "
     "hoen Creirwy hoywged, / A’m hudodd fal Garwy’, ac yn sôn am ‘mynor gaer Fefanwy’. Mae’r bardd yn marchogaeth i ‘eurllŷs Fran’, "
     "‘brenhinblas Bran’ ac ‘ucheldir Bran’, ac yn ei galw’n ‘Lliw eiry cymmar pen Aran’ ac yn ‘Lloer bryd lwys fryd o lŷs Fran’; "
     "mae’n enwi Trystan, ac yn gorffen ‘O’r wenllys ger din-brain’. Dywed nodyn gan Dr John Davies mai ewythr Gruffudd Llwyd ap "
     "Dafydd ab Einion Lygliw oedd y Hywel hwn."),
    url=_MYV)

CITES["db2-myv-llygadgwr"] = _s(
    "Myvyrian Archaiology, 1870", "Myvyrian Archaiology, 1870",
    "The Myvyrian Archaiology of Wales, pp. 238–239: Llygad Gŵr’s poems to the house of Powys Fadog", _MYV_BY,
    ("Llygad Gŵr’s ode ‘Y Lywelyn M. Gruffut. M. Ma. ap Gr. Maelor’ opens ‘Hanbych well o bell bwyll ardderchawc’, names "
     "‘Llywelyn lluyt ueirch aruawc’, his fame ‘am geiryawc ddyffrynt’ (about the Ceiriog valley), calls him ‘ddreic y weun’ and "
     "tells of ‘drewen yn boeth’ (Whittington burning) and ‘elsmer’ (Ellesmere), and says ‘Ef a dyf gorofyn hyd gaer efrawc’ (the dread of him will grow as far as York), ‘Mab gruffut … o hil madawc’ (son of Gruffudd, of the line of Madog). His three awdlau (‘teirawdl’) ‘y Ruffut uab "
     "Madawc’ open ‘Hanbych well ruffut ueirt uut uydked’, calling him ‘Hyneuyt powys’ (elder of Powys), ‘Post prydein’ (pillar "
     "of Britain) and ‘Pennyadur llafyndur llaw egored’ (chief with a steel blade and an open hand), and pray ‘Gruffut ged ddilut a "
     "dalyo powys’ (may Gruffudd of the unstinting gift hold Powys).",
     "Mae awdl Llygad Gŵr ‘Y Lywelyn M. Gruffut. M. Ma. ap Gr. Maelor’ yn agor ‘Hanbych well o bell bwyll ardderchawc’, yn enwi "
     "‘Llywelyn lluyt ueirch aruawc’, ei glod ‘am geiryawc ddyffrynt’, yn ei alw’n ‘ddreic y weun’ ac yn sôn am ‘drewen yn boeth’ ac "
     "‘elsmer’, ac yn dweud ‘Ef a dyf gorofyn hyd gaer efrawc’, ‘Mab gruffut … o hil madawc’. Mae ei deirawdl ‘y Ruffut uab Madawc’ yn agor ‘Hanbych well ruffut ueirt uut uydked’, gan ei alw’n ‘Hyneuyt powys’, "
     "‘Post prydein’ a ‘Pennyadur llafyndur llaw egored’, ac yn gweddïo ‘Gruffut ged ddilut a dalyo powys’."),
    url=_MYV)

CITES["db2-myv-madog"] = _s(
    "Myvyrian Archaiology, 1870", "Myvyrian Archaiology, 1870",
    "The Myvyrian Archaiology of Wales, pp. 209, 233: Prydydd y Moch and Einion Wan to Madog ap Gruffudd Maelor", _MYV_BY,
    ("Prydydd y Moch’s poem ‘y Vadawc ap Gruffut o Vaelawr’ prays to God ‘a ddigawn yach o glaf’ (who can make the sick well) "
     "for ‘Madawc law ddeawc lary naf’ (Madog, generous lord of the bountiful hand), ‘Greit eryr milwyr maylawr’ (fierce eagle of "
     "the soldiers of Maelor) and ‘Rwyf powys’ (ruler of Powys) (p. 209). Einion Wan’s ‘Marwnad Fadawg ap Gruffudd Maelor’ opens "
     "‘Neud rhaid am Fadawg trengi ciwdodoedd / Gwalch cadoedd cadrfalch ri’, says ‘Ef oedd aerllew arllwybr cad / Ef oedd arlleng "
     "pymthengwlad’ (he was the lion of the path of battle, he was the host of fifteen lands), that he lies ‘yn llawr llynn "
     "Egwestl’, and says ‘Gwae ei fro ai frodyr maeth’ and ‘Aerwr oreu pei canmlwydd’, the next verse opening ‘Canmlwydd’, and ends with ‘Traws maws Madawg mab Gruffudd’. His englynion ‘i Fadawg ap Gruffudd’ say ‘Nid rhyw i’m ner rhoddi "
     "nag’ (it is not my lord’s nature to say no) and ‘Rhwydd glyw tra fo byw Bowys’ (p. 233).",
     "Mae cerdd Prydydd y Moch ‘y Vadawc ap Gruffut o Vaelawr’ yn gweddïo ar Dduw ‘a ddigawn yach o glaf’ dros ‘Madawc law ddeawc "
     "lary naf’, ‘Greit eryr milwyr maylawr’ a ‘Rwyf powys’ (t. 209). Mae ‘Marwnad Fadawg ap Gruffudd Maelor’ gan Einion Wan yn agor "
     "‘Neud rhaid am Fadawg trengi ciwdodoedd / Gwalch cadoedd cadrfalch ri’, yn dweud ‘Ef oedd aerllew arllwybr cad / Ef oedd "
     "arlleng pymthengwlad’, ei fod yn gorwedd ‘yn llawr llynn Egwestl’, yn dweud ‘Gwae ei fro ai frodyr maeth’ ac ‘Aerwr oreu pei canmlwydd’, a’r pennill nesaf yn agor ‘Canmlwydd’, ac yn gorffen â ‘Traws maws Madawg mab Gruffudd’. Mae ei "
     "englynion ‘i Fadawg ap Gruffudd’ yn dweud ‘Nid rhyw i’m ner rhoddi nag’ a ‘Rhwydd glyw tra fo byw Bowys’ (t. 233)."),
    url=_MYV)


_P = [
    ("Castell Dinas Brân stands on the crown of a great cone of a hill high above Llangollen and the valley of the Dee, and from the town below it looks like a broken crown of stone against the sky. It was the castle of the princes of Powys Fadog, the chief home of a line of Welsh princes, and a building that seems to have been magnificent and sumptuous, as befitted a prince. Its own garrison set it on fire in 1277 rather than let it be of use to an English army, and yet the English earl who took it wrote that there was no stronger castle in all Wales.[[cite:lp-dinasbran-coflein,g73-coflein-dinasbran,g77-cc-dinasbran]]",
     "Saif Castell Dinas Brân ar gopa bryn mawr pigfain yn uchel uwchben Llangollen a dyffryn Dyfrdwy, ac o’r dref islaw mae’n edrych fel coron o garreg ddrylliedig yn erbyn yr awyr. Castell tywysogion Powys Fadog ydoedd, prif gartref llinach o dywysogion Cymreig, ac adeilad a oedd, mae’n ymddangos, yn odidog a moethus, fel y gweddai i dywysog. Rhoddodd ei warchodlu ei hun ef ar dân yn 1277 yn hytrach na’i adael o werth i fyddin Seisnig, ac eto ysgrifennodd yr iarll Seisnig a’i cipiodd nad oedd castell cadarnach yng Nghymru gyfan.[[cite:lp-dinasbran-coflein,g73-coflein-dinasbran,g77-cc-dinasbran]]"),
    ("|| Princes | Powys Fadog: Madog ap Gruffudd Maelor and his son Gruffudd ap Madog[[cite:g04-dwb-madoggm,db2-lloyd-gruffudd]]",
     "|| Tywysogion | Powys Fadog: Madog ap Gruffudd Maelor a’i fab Gruffudd ap Madog[[cite:g04-dwb-madoggm,db2-lloyd-gruffudd]]"),
    ("|| Built in stone | About 1260 to 1270, probably by Gruffudd ap Madog[[cite:g73-coflein-dinasbran,g77-cc-dinasbran]]",
     "|| Codi mewn carreg | Tua 1260 i 1270, gan Ruffudd ap Madog mae’n debyg[[cite:g73-coflein-dinasbran,g77-cc-dinasbran]]"),
    ("|| Court | About 82 by 35 metres, within a rock-cut ditch[[cite:lp-dinasbran-coflein]]",
     "|| Cwrt | Tua 82 wrth 35 metr, o fewn ffos wedi’i thorri yn y graig[[cite:lp-dinasbran-coflein]]"),
    ("|| Burned | 1277, by its own Welsh defenders[[cite:lp-dinasbran-coflein,g70-cpat-dinasbran]]",
     "|| Llosgi | 1277, gan ei amddiffynwyr Cymreig ei hun[[cite:lp-dinasbran-coflein,g70-cpat-dinasbran]]"),
    ("|| Poem | Hywel ab Einion Lygliw’s awdl to Myfanwy Fychan[[cite:db2-myv-myfanwy]]",
     "|| Cerdd | Awdl Hywel ab Einion Lygliw i Fyfanwy Fychan[[cite:db2-myv-myfanwy]]"),
    ("|| Care | Denbighshire County Council, with help from Cadw[[cite:g73-coflein-dinasbran]]",
     "|| Gofal | Cyngor Sir Ddinbych, gyda chymorth Cadw[[cite:g73-coflein-dinasbran]]"),
    ("## The hill above the Dee",
     "## Y bryn uwchben Dyfrdwy"),
    ("The north side of the vale of Llangollen is a wall of limestone cliffs, the Eglwyseg rocks. Between them and the river rises a lone, steep hill, and on its top are the ruins of the castle. George Borrow wrote in Wild Wales that the ruins ‘bear no slight resemblance to a crown’. Thomas Pennant, a century earlier, called the mountain ‘uncommonly grand’.[[cite:db2-borrow,db2-pennant]]",
     "Ochr ogleddol dyffryn Llangollen yw mur o glogwyni calchfaen, creigiau Eglwyseg. Rhyngddynt a’r afon cyfyd bryn unig, serth, ac ar ei gopa mae adfeilion y castell. Ysgrifennodd George Borrow yn Wild Wales fod yr adfeilion yn debyg iawn i goron. Ganrif ynghynt, galwodd Thomas Pennant y mynydd yn ‘uncommonly grand’.[[cite:db2-borrow,db2-pennant]]"),
    ("People held this summit long before any prince built here. An Iron Age hillfort crowns the hill: a single bank and ditch around about one and a half hectares, up to 8 metres high on the south and west, with its entrance in the south-west corner. On the north side the crags fall away so sharply that no rampart was needed at all. The medieval castle was built inside these old earthworks, so the princes of Powys were heirs to a stronghold already ancient in their own day.[[cite:g70-cpat-dinasbran,lp-dinasbran-coflein]]",
     "Roedd pobl yn dal y copa hwn ymhell cyn i’r un tywysog godi yma. Mae bryngaer o Oes yr Haearn yn coroni’r bryn: clawdd a ffos sengl o gwmpas tua hectar a hanner, hyd at 8 metr o uchder ar y de a’r gorllewin, a’i mynedfa yn y gornel dde-orllewinol. Ar yr ochr ogleddol mae’r creigiau’n disgyn mor serth fel nad oedd angen rhagfur o gwbl. Codwyd y castell canoloesol o fewn yr hen wrthgloddiau hyn, felly etifeddodd tywysogion Powys gadarnle a oedd eisoes yn hen yn eu dyddiau hwy.[[cite:g70-cpat-dinasbran,lp-dinasbran-coflein]]"),
    ("Not far away, in the next valley, stands the Pillar of Eliseg, raised in the ninth century by King Cyngen of Powys in honour of his great-grandfather Elisedd, who had freed Powys from the English. It has even been suggested that the hill of Dinas Brân held the court of Eliseg himself, though nothing yet proves it.[[cite:pk-cyngen-dwb,g77-cc-dinasbran]]",
     "Heb fod ymhell, yn y cwm nesaf, saif Colofn Eliseg, a godwyd yn y nawfed ganrif gan y Brenin Cyngen o Bowys er cof am ei hen daid Elisedd, a ryddhaodd Bowys o afael y Saeson. Awgrymwyd hyd yn oed mai ar fryn Dinas Brân yr oedd llys Eliseg ei hun, er nad oes dim yn profi hynny eto.[[cite:pk-cyngen-dwb,g77-cc-dinasbran]]"),
    ("-> place-eliseg.html | The Pillar of Eliseg",
     "-> place-eliseg.html | Colofn Eliseg"),
    ("## The name of Brân",
     "## Enw Brân"),
    ("Whose fort was this? Welsh tradition holds that it was the fort of Brân, a king of the Britons. An old Welsh book, which W. T. Simpson of Llangollen had in his hands in the nineteenth century, told how the king of Cornwall left his kingdom to his twin sons, Beli the firstborn and Brân the younger. When they quarrelled and their armies stood ready for battle, their mother, the old Queen Corwena, knelt between them and begged them not to shed the blood of their friends.[[cite:db2-simpson]]",
     "Caer pwy oedd hon? Mae traddodiad Cymru’n dweud mai caer Brân ydoedd, brenin ar y Brythoniaid. Adroddai hen lyfr Cymraeg, a fu yn nwylo W. T. Simpson o Langollen yn y bedwaredd ganrif ar bymtheg, sut y gadawodd brenin Cernyw ei deyrnas i’w efeilliaid, Beli’r cyntafanedig a Brân yr ieuengaf. Pan ffraeodd y ddau a’u byddinoedd yn barod i’r frwydr, penliniodd eu mam, yr hen Frenhines Corwena, rhyngddynt ac erfyn arnynt i beidio â thywallt gwaed eu cyfeillion.[[cite:db2-simpson]]"),
    ("> Beli went to New Troy, and Bran took up his residence at a strong fortress, which he had built near Llan-collen, and called Dinas Bran, after his own name. | The old Welsh book, in W. T. Simpson’s History of Llangollen (1853)",
     "> Beli went to New Troy, and Bran took up his residence at a strong fortress, which he had built near Llan-collen, and called Dinas Bran, after his own name. | Yr hen lyfr Cymraeg, yn History of Llangollen W. T. Simpson (1853)"),
    ("The queen, the book goes on, went back to her own land and built a little town there, and named it after herself: Corwen. In the Brut the two brothers are the sons of Dyfnwal, and it is their mother again who brings them to peace. The same Brân, son of Dyfnwal, appears in the romance of Fulk FitzWarin, written in French in the thirteenth century, as the king who rebuilt the town at ‘Chastiel Bran’.[[cite:db2-simpson,g73-kempwelch-fulk,g73-dwb-fitzwarin]]",
     "Aeth y frenhines, medd y llyfr, yn ôl i’w thir ei hun a chodi tref fechan yno, a’i henwi ar ei hôl ei hun: Corwen. Yn y Brut meibion Dyfnwal yw’r ddau frawd, a’u mam unwaith eto sy’n dod â hwy i heddwch. Mae’r un Brân fab Dyfnwal yn ymddangos yn rhamant Fulk FitzWarin, a ysgrifennwyd yn Ffrangeg yn y drydedd ganrif ar ddeg, fel y brenin a ailgododd y dref yn ‘Chastiel Bran’.[[cite:db2-simpson,g73-kempwelch-fulk,g73-dwb-fitzwarin]]"),
    ("The poets of the castle knew the name too. In the fourteenth century Hywel ab Einion Lygliw, singing to the lady of the castle, rode to ‘eurllys Brân’, the golden court of Brân, to ‘brenhinblas Brân’, the royal palace of Brân, and to ‘ucheldir Brân’, the highland of Brân. In his last line he calls it ‘din-brain’, the fort of the crows, for brân is also the Welsh word for a crow.[[cite:db2-myv-myfanwy]]",
     "Roedd beirdd y castell yn gwybod yr enw hefyd. Yn y bedwaredd ganrif ar ddeg marchogodd Hywel ab Einion Lygliw, wrth ganu i arglwyddes y castell, i ‘eurllŷs Fran’, i ‘brenhinblas Bran’ ac i ‘ucheldir Bran’. Yn ei linell olaf mae’n ei alw’n ‘din-brain’, caer y brain, oherwydd brân hefyd yw’r gair Cymraeg am yr aderyn.[[cite:db2-myv-myfanwy]]"),
    ("So the name has always carried more than one meaning. Borrow heard it explained as Crow Castle, because flocks of crows hover over the hill, and Pennant thought it came from the little mountain stream called the Brân that runs down its side. But the oldest voices of the place itself, the old book and the poet, speak of Brân the king.[[cite:db2-borrow,db2-pennant,db2-simpson,db2-myv-myfanwy]]",
     "Felly mae mwy nag un ystyr i’r enw erioed. Clywodd Borrow ei esbonio fel Castell y Frân, gan fod heidiau o frain yn hofran uwch y bryn, a chredai Pennant mai o’r nant fynydd fechan o’r enw Brân sy’n rhedeg i lawr ei ochr y daeth. Ond mae lleisiau hynaf y lle ei hun, yr hen lyfr a’r bardd, yn sôn am Frân y brenin.[[cite:db2-borrow,db2-pennant,db2-simpson,db2-myv-myfanwy]]"),
    ("## The princes of Powys Fadog",
     "## Tywysogion Powys Fadog"),
    ("The castle’s real history begins with a great family. Gruffudd Maelor, king of Powys, died in 1191, and the chronicle of the princes remembered him as ‘the most generous of all the princes of Wales’. His wife was Angharad, daughter of Owain Gwynedd, and his father was Madog ap Maredudd, the last king of all Powys.[[cite:db2-brut-maelor,g04-dwb-madoggm,g50-dwb-glyndwr-line]]",
     "Mae hanes go iawn y castell yn dechrau gyda theulu mawr. Bu farw Gruffudd Maelor, brenin Powys, yn 1191, a chofiai cronicl y tywysogion amdano fel y mwyaf hael o holl dywysogion Cymru. Ei wraig oedd Angharad, merch Owain Gwynedd, a’i dad oedd Madog ap Maredudd, brenin olaf Powys gyfan.[[cite:db2-brut-maelor,g04-dwb-madoggm,g50-dwb-glyndwr-line]]"),
    ("His son Madog ap Gruffudd Maelor ruled northern Powys from 1191 to 1236, and after his brother Owain died in 1197 he ruled it alone. His lands stretched from the Tanat to the outskirts of Chester. Because of him the land took a new name, Powys Fadog, the Powys of Madog, while the south became Powys Wenwynwyn. It was the princes of northern Powys who first raised a timber castle on the hill late in the twelfth century.[[cite:g04-dwb-madoggm,db2-lloyd-madog,db2-brut-maelor,g73-coflein-dinasbran]]",
     "Rheolodd ei fab Madog ap Gruffudd Maelor ogledd Powys o 1191 hyd 1236, ac wedi marw ei frawd Owain yn 1197 rheolodd ef ar ei ben ei hun. Ymestynnai ei diroedd o Danat hyd gyrion Caer. O’i achos ef cafodd y wlad enw newydd, Powys Fadog, Powys Madog, tra daeth y de yn Bowys Wenwynwyn. Tywysogion gogledd Powys a gododd gastell pren ar y bryn gyntaf yn niwedd y ddeuddegfed ganrif.[[cite:g04-dwb-madoggm,db2-lloyd-madog,db2-brut-maelor,g73-coflein-dinasbran]]"),
    ("Madog was a cousin of Llywelyn the Great, and from 1215 he was his chief ally in the north. Sir John Edward Lloyd wrote that until his death Madog ‘was unswervingly faithful to his great chief’. Within sight of Dinas Brân he founded the abbey of Glyn y Groes, Valle Crucis, on 28 January 1201, in a valley named from the old Pillar of Eliseg. The chronicle says simply that he founded the monastery of Llanegwestl ‘near the old cross, in Yale’.[[cite:db2-lloyd-madog,g50-lloyd2-madoggm,db2-brut-maelor]]",
     "Roedd Madog yn gefnder i Lywelyn Fawr, ac o 1215 ef oedd ei brif gynghreiriad yn y gogledd. Ysgrifennodd Syr John Edward Lloyd fod Madog, hyd ei farw, yn gwbl ffyddlon i’w bennaeth mawr. O fewn golwg i Ddinas Brân sefydlodd abaty Glyn y Groes ar 28 Ionawr 1201, mewn cwm a enwyd ar ôl hen Golofn Eliseg. Dywed y cronicl yn syml iddo sefydlu ‘manachlawc Lenegwestyl yn ol yr hen groes yn Ial’.[[cite:db2-lloyd-madog,g50-lloyd2-madoggm,db2-brut-maelor]]"),
    ("When he died in 1236 the chronicle gave him one of its warmest farewells: he ‘surpassed all in the celebrity of his manners, his generosity, and religion’, the founder of monasteries and the friend of the poor. He was buried in his own abbey, and the poet Einion Wan mourned him as ‘the lion of the path of battle’ and the host of fifteen lands.[[cite:db2-brut-maelor,db2-myv-madog]]",
     "Pan fu farw yn 1236 rhoddodd y cronicl un o’i ffarweliau cynhesaf iddo: rhagorai ar bawb yn enwogrwydd ei foesau, ei haelioni a’i grefydd, sylfaenydd mynachlogydd a chyfaill y tlawd. Fe’i claddwyd yn ei abaty ei hun, a galarodd y bardd Einion Wan amdano: ‘Ef oedd aerllew arllwybr cad / Ef oedd arlleng pymthengwlad’.[[cite:db2-brut-maelor,db2-myv-madog]]"),
    ("-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, founder of Valle Crucis",
     "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, sylfaenydd Glyn y Groes"),
    ("-> place-vallecrucis.html | Valle Crucis Abbey, Glyn y Groes",
     "-> place-vallecrucis.html | Abaty Glyn y Groes"),
    ("## Gruffudd ap Madog builds in stone",
     "## Gruffudd ap Madog yn codi mewn carreg"),
    ("Madog’s lands were shared among his sons, and the senior of them, Gruffudd ap Madog, ruled the two Maelors on either side of the Dee. He married Emma, daughter of Henry Audley. Pennant wrote that he was ‘commonly called lord of Dinas Bran, because he made that fortress his chief residence’.[[cite:db2-lloyd-gruffudd,db2-pennant]]",
     "Rhannwyd tiroedd Madog rhwng ei feibion, a’r hynaf ohonynt, Gruffudd ap Madog, a reolai’r ddau Faelor bob ochr i Ddyfrdwy. Priododd Emma, merch Henry Audley. Ysgrifennodd Pennant y gelwid ef yn gyffredin yn arglwydd Dinas Brân, am mai’r gaer honno a wnaeth yn brif gartref iddo.[[cite:db2-lloyd-gruffudd,db2-pennant]]"),
    ("It was Gruffudd who rebuilt the castle in stone, in the 1260s or about 1270, to a Welsh design. He laid out a long court, about 82 metres by 35, within a stone curtain wall. On the east, where the hill is least steep, a massive ditch was cut deep into the rock, with a bank beyond it. On the north no ditch was needed, for there the slopes fall headlong.[[cite:g73-coflein-dinasbran,g77-cc-dinasbran,lp-dinasbran-coflein]]",
     "Gruffudd a ailgododd y castell mewn carreg, yn yr 1260au neu tua 1270, i gynllun Cymreig. Gosododd gwrt hir, tua 82 metr wrth 35, o fewn llenfur carreg. Ar y dwyrain, lle mae’r bryn leiaf serth, torrwyd ffos anferth yn ddwfn i’r graig, a chlawdd y tu hwnt iddi. Ar y gogledd nid oedd angen ffos, oherwydd yno mae’r llethrau’n disgyn yn syth i lawr.[[cite:g73-coflein-dinasbran,g77-cc-dinasbran,lp-dinasbran-coflein]]"),
    ("A great rectangular tower stood at the east end, cut off by its own ditch, as a last stronghold. Beside it was an ornate gatehouse with twin towers. Midway along the south side stood a D-shaped tower, and next to it the great hall, whose tall windows looked south over the valley to the Berwyn. Pennant saw that the walls were of the coarse stone of the country, with here and there a few mouldings of finer dressed stone.[[cite:lp-dinasbran-coflein,g73-coflein-dinasbran,db2-pennant]]",
     "Safai tŵr petryal mawr ym mhen dwyreiniol y castell, wedi’i dorri ymaith gan ei ffos ei hun, yn gadarnle olaf. Wrth ei ochr roedd porthdy addurnedig â dau dŵr. Hanner ffordd ar hyd yr ochr ddeheuol safai tŵr ar ffurf D, a’r neuadd fawr wrth ei ymyl, a’i ffenestri tal yn edrych tua’r de dros y dyffryn at y Berwyn. Gwelodd Pennant mai o garreg arw’r wlad yr oedd y muriau, gydag ambell fowld o garreg nadd fanach yma a thraw.[[cite:lp-dinasbran-coflein,g73-coflein-dinasbran,db2-pennant]]"),
    ("How fine it was we learned for certain only in August 2021, when the Clwyd-Powys Archaeological Trust made the first dig ever at the castle. At the southern gatehouse they found a medieval trodden floor, a sherd of medieval pottery, a ledge with the slot for a portcullis, and the base of a stone pillar, finely carved.[[cite:g77-heneb-dinasbran]]",
     "Dim ond ym mis Awst 2021 y cawsom wybod yn sicr pa mor gain ydoedd, pan wnaeth Ymddiriedolaeth Archaeolegol Clwyd-Powys y cloddio cyntaf erioed yn y castell. Wrth y porthdy deheuol cawsant lawr canoloesol wedi’i sathru, darn o grochenwaith canoloesol, silff gyda’r slot ar gyfer porthcwlis, a gwaelod colofn garreg wedi’i gerfio’n gain.[[cite:g77-heneb-dinasbran]]"),
    ("## A prince of Llywelyn’s Wales",
     "## Tywysog yng Nghymru Llywelyn"),
    ("Gruffudd lived in the years when Llywelyn ap Gruffudd made himself Prince of Wales. In 1257, after King Henry III had marched to Degannwy and gone home again, Gruffudd threw in his lot with Llywelyn, and the chronicle records that the two were reconciled. With Powys Fadog beside him, Llywelyn brought the whole of North Wales under his power.[[cite:db2-brut-gruffudd,db2-lloyd-gruffudd]]",
     "Roedd Gruffudd yn byw yn y blynyddoedd pan wnaeth Llywelyn ap Gruffudd ei hun yn Dywysog Cymru. Yn 1257, wedi i’r Brenin Harri III ymdeithio i Ddyganwy a mynd adref eto, taflodd Gruffudd ei goelbren gyda Llywelyn, ac mae’r cronicl yn cofnodi i’r ddau gymodi. Gyda Phowys Fadog wrth ei ochr, dygodd Llywelyn holl Ogledd Cymru dan ei awdurdod.[[cite:db2-brut-gruffudd,db2-lloyd-gruffudd]]"),
    ("From then on Gruffudd fought at the prince’s side. In the summer of 1263 he helped Llywelyn besiege the royal castle of Diserth, which they took by storm on 4 August and pulled down. In January 1265 Llywelyn and Gruffudd met Henry de Montfort at Hawarden and won peace along the whole line of the Dee. Lloyd wrote that Gruffudd, ‘true to the policy of his house’, held to the cause of Gwynedd to the end.[[cite:db2-lloyd-gruffudd]]",
     "O hynny ymlaen ymladdodd Gruffudd wrth ochr y tywysog. Yn haf 1263 helpodd Lywelyn i warchae ar gastell brenhinol Diserth, a gipiwyd ganddynt drwy ymosod ar 4 Awst a’i dynnu i lawr. Ym mis Ionawr 1265 cyfarfu Llywelyn a Gruffudd â Harri de Montfort ym Mhenarlâg ac ennill heddwch ar hyd holl linell Dyfrdwy. Ysgrifennodd Lloyd fod Gruffudd, yn ffyddlon i bolisi ei dŷ, wedi glynu wrth achos Gwynedd hyd y diwedd.[[cite:db2-lloyd-gruffudd]]"),
    ("His court had its poets. Llygad Gŵr sang three awdlau to him, greeting him as the elder of Powys, ‘Post prydein’, the pillar of Britain, a chief with a steel blade and an open hand, and praying that Gruffudd of the unstinting gift might hold Powys.[[cite:db2-myv-llygadgwr]]",
     "Roedd beirdd yn ei lys. Canodd Llygad Gŵr dair awdl iddo, gan ei gyfarch fel ‘Hyneuyt powys’, ‘Post prydein’, ‘Pennyadur llafyndur llaw egored’, a gweddïo ‘Gruffut ged ddilut a dalyo powys’.[[cite:db2-myv-llygadgwr]]"),
    ("-> text-llygad-gwr-deirawdl.html | Llygad Gŵr’s three awdlau to Gruffudd ap Madog",
     "-> text-llygad-gwr-deirawdl.html | Deirawdl Llygad Gŵr i Ruffudd ap Madog"),
    ("-> person-gruffudd-ap-madog.html | Gruffudd ap Madog, lord of Dinas Brân",
     "-> person-gruffudd-ap-madog.html | Gruffudd ap Madog, arglwydd Dinas Brân"),
    ("Gruffudd ap Madog died on 7 December 1269, with his brother Madog Fychan, and both were buried at Llanegwestl, his father’s abbey of Valle Crucis.[[cite:db2-brut-gruffudd,db2-lloyd-gruffudd]]",
     "Bu farw Gruffudd ap Madog ar 7 Rhagfyr 1269, gyda’i frawd Madog Fychan, a chladdwyd y ddau yn Llanegwestl, abaty ei dad yng Nglyn y Groes.[[cite:db2-brut-gruffudd,db2-lloyd-gruffudd]]"),
    ("## The four sons",
     "## Y pedwar mab"),
    ("Powys Fadog passed to Gruffudd’s four sons. Madog, the eldest, had Bromfield, Welsh Maelor. Gruffudd had Iâl. Llywelyn had the land south of the Dee, and Owain had Bangor Is-coed. Their mother Emma kept Maelor Saesneg and the castle of Overton for her lifetime. In 1270 the four brothers met at Dinas Brân and signed there a deed to provide for her, and they sent it to Llywelyn, Prince of Wales, for his approval.[[cite:db2-lloyd-gruffudd,g70-cpat-dinasbran,db2-pennant]]",
     "Aeth Powys Fadog i bedwar mab Gruffudd. Cafodd Madog, yr hynaf, Bromfield, sef Maelor Gymraeg. Cafodd Gruffudd Iâl. Cafodd Llywelyn y wlad i’r de o Ddyfrdwy, ac Owain Fangor Is-coed. Cadwodd eu mam Emma Faelor Saesneg a chastell Overton am ei hoes. Yn 1270 cyfarfu’r pedwar brawd yn Ninas Brân a llofnodi gweithred yno i’w chynnal, a’i hanfon at Lywelyn, Tywysog Cymru, am ei gymeradwyaeth.[[cite:db2-lloyd-gruffudd,g70-cpat-dinasbran,db2-pennant]]"),
    ("The brothers were bold men. Llygad Gŵr called Llywelyn ‘the Dragon of Chirk’, and sang of his fame in the Ceiriog valley, of Whittington in flames and of his raid on Ellesmere. Llywelyn held Glyndyfrdwy too, the land that would one day give its name to Owain Glyndŵr.[[cite:db2-lloyd-gruffudd,db2-myv-llygadgwr]]",
     "Gwŷr dewr oedd y brodyr. Galwodd Llygad Gŵr Lywelyn yn ‘ddreic y weun’, Draig y Waun, a chanu am ei glod yn Nyffryn Ceiriog, am Whittington yn fflamau ac am ei gyrch ar Ellesmere. Daliai Llywelyn Lyndyfrdwy hefyd, y tir a fyddai un dydd yn rhoi ei enw i Owain Glyndŵr.[[cite:db2-lloyd-gruffudd,db2-myv-llygadgwr]]"),
    ("-> event-gruffudd-ap-madog-and-powys-fadog.html | Gruffudd ap Madog and Powys Fadog, 1257–1282",
     "-> event-gruffudd-ap-madog-and-powys-fadog.html | Gruffudd ap Madog a Phowys Fadog, 1257–1282"),
    ("## Burned rather than surrendered, 1277",
     "## Ei losgi yn hytrach na’i ildio, 1277"),
    ("In 1277 King Edward I made war on Llywelyn, and his armies came into Wales on every side before the king himself arrived. In the north-east the Earl of Lincoln, Henry de Lacy, came against Dinas Brân. The Welsh defenders did not wait to be starved out or to hand over their prince’s castle. They set fire to it themselves, so that the English could make no use of it.[[cite:db2-morris,g73-coflein-dinasbran,g70-cpat-dinasbran]]",
     "Yn 1277 aeth y Brenin Edward I i ryfel yn erbyn Llywelyn, a daeth ei fyddinoedd i Gymru o bob cyfeiriad cyn i’r brenin ei hun gyrraedd. Yn y gogledd-ddwyrain daeth Iarll Lincoln, Henry de Lacy, yn erbyn Dinas Brân. Ni arhosodd yr amddiffynwyr Cymreig i gael eu newynu na rhoi castell eu tywysog i fyny. Rhoesant ef ar dân eu hunain, fel na allai’r Saeson wneud defnydd ohono.[[cite:db2-morris,g73-coflein-dinasbran,g70-cpat-dinasbran]]"),
    ("The damage was not great. When de Lacy came into the castle he wrote to the king that it was still so good and so strong: the finest praise the castle ever had, and from an enemy.[[cite:g73-coflein-dinasbran,g77-cc-dinasbran]]",
     "Nid oedd y difrod yn fawr. Pan ddaeth de Lacy i mewn i’r castell ysgrifennodd at y brenin ei fod mor dda ac mor gadarn o hyd: y clod gorau a gafodd y castell erioed, ac o enau gelyn.[[cite:g73-coflein-dinasbran,g77-cc-dinasbran]]"),
    ("> For there is no stronger castle in all Wales, nor has England a greater. | Henry de Lacy, Earl of Lincoln, to Edward I, 1277",
     "> Canys nid oes castell cadarnach yng Nghymru gyfan, ac nid oes gan Loegr un mwy. | Henry de Lacy, Iarll Lincoln, at Edward I, 1277"),
    ("Edward kept Dinas Brân apart as one of his special royal strongholds, and put it in the care of Roger l’Estrange at a salary of a hundred pounds.[[cite:db2-morris]]",
     "Cadwodd Edward Ddinas Brân ar wahân yn un o’i gestyll brenhinol arbennig, a’i roi yng ngofal Roger l’Estrange am gyflog o gan punt.[[cite:db2-morris]]"),
    ("## 1282 and the lordship of Bromfield and Yale",
     "## 1282 ac arglwyddiaeth Bromfield ac Iâl"),
    ("Five years later Wales rose again. On 21 March 1282 Dafydd ap Gruffudd fell upon Hawarden by night, and Wales went to war again. Dinas Brân was in Welsh hands once more, though l’Estrange had garrisoned it only a little before.[[cite:db2-morris]]",
     "Bum mlynedd yn ddiweddarach cododd Cymru eto. Ar 21 Mawrth 1282 disgynnodd Dafydd ap Gruffudd ar Benarlâg liw nos, ac aeth Cymru i ryfel unwaith eto. Roedd Dinas Brân yn nwylo’r Cymry unwaith eto, er bod l’Estrange wedi rhoi garsiwn ynddo ychydig ynghynt.[[cite:db2-morris]]"),
    ("It held until the autumn. Then John de Warenne, Earl of Surrey, pushed along the middle Dee and took it, and on 7 October 1282 the king granted him the castle of Dinas Brân with the lands of Iâl and Bromfield, for the service of four knights. So the princes’ land became the lordship of Bromfield and Yale, and from the Warennes it passed by marriage to the Fitzalans, earls of Arundel.[[cite:db2-morris,db2-pennant]]",
     "Daliodd hyd yr hydref. Yna gwthiodd John de Warenne, Iarll Surrey, ar hyd Dyfrdwy ganol a’i gipio, ac ar 7 Hydref 1282 rhoddodd y brenin iddo gastell Dinas Brân gyda thiroedd Iâl a Bromfield, am wasanaeth pedwar marchog. Felly daeth tir y tywysogion yn arglwyddiaeth Bromfield ac Iâl, ac o’r Warreniaid aeth drwy briodas i’r Fitzalaniaid, ieirll Arundel.[[cite:db2-morris,db2-pennant]]"),
    ("The new lords built a new castle at Holt, down on the Dee, as the centre of the lordship. Dinas Brân was never repaired, and the princes’ castle was left to the crows.[[cite:g73-coflein-dinasbran,g19-coflein-dinasbran]]",
     "Cododd yr arglwyddi newydd gastell newydd yn Holt, i lawr ar Ddyfrdwy, yn ganolfan i’r arglwyddiaeth. Ni chafodd Dinas Brân ei drwsio byth, a gadawyd castell y tywysogion i’r brain.[[cite:g73-coflein-dinasbran,g19-coflein-dinasbran]]"),
    ("A sad story was told in the country afterwards. Madog, the eldest of the four brothers, died and left two small sons, and Edward I gave them as wards to the Earl of Warenne and to Roger Mortimer. Pennant writes that the boys were drowned under Holt bridge, so that their guardians could keep their lands.[[cite:db2-pennant]]",
     "Adroddid stori drist yn y wlad wedyn. Bu farw Madog, yr hynaf o’r pedwar brawd, a gadael dau fab bach, a rhoddodd Edward I hwy dan warchodaeth Iarll Warenne a Roger Mortimer. Mae Pennant yn adrodd i’r bechgyn gael eu boddi dan bont Holt, fel y gallai eu gwarcheidwaid gadw eu tiroedd.[[cite:db2-pennant]]"),
    ("## Myfanwy Fychan",
     "## Myfanwy Fychan"),
    ("Yet the castle’s best-loved story came after the princes. About 1390, Pennant wrote, Dinas Brân was the home of a famous beauty, Myfanwy Fychan, of the house of Tudur Trefor. The poet Hywel ab Einion Lygliw loved her, and made an awdl for her that is still in print. The original, it was said, was found written on parchment in the castle itself.[[cite:db2-pennant,db2-myv-myfanwy]]",
     "Ac eto daeth stori fwyaf annwyl y castell ar ôl y tywysogion. Tua 1390, ysgrifennodd Pennant, roedd Dinas Brân yn gartref i ferch brydferth enwog, Myfanwy Fychan, o dŷ Tudur Trefor. Carodd y bardd Hywel ab Einion Lygliw hi, a lluniodd awdl iddi sydd mewn print o hyd. Dywedid i’r gwreiddiol gael ei ganfod wedi’i ysgrifennu ar femrwn yn y castell ei hun.[[cite:db2-pennant,db2-myv-myfanwy]]"),
    ("> Neud wyf ddihynwyf hoen Creirwy hoywged, / A’m hudodd fal Garwy | Hywel ab Einion Lygliw, Awdl i Fyfanwy Fechan o Gastell Dinas Brân",
     "> Neud wyf ddihynwyf hoen Creirwy hoywged, / A’m hudodd fal Garwy | Hywel ab Einion Lygliw, Awdl i Fyfanwy Fechan o Gastell Dinas Brân"),
    ("He is without joy, he sings, for one as lovely as Creirwy, and she has bewitched him as Garwy was bewitched. He longs for Myfanwy’s ‘marble fortress’, rides sad as Trystan up the steep hill to the court of Brân, and calls her the colour of the snow on the top of Aran. An English friend of Pennant’s turned the ode into English verse: ‘Far from Myfanwy’s marble tow’rs, I pass my solitary hours’.[[cite:db2-myv-myfanwy,db2-pennant]]",
     "Mae heb lawenydd, medd ef, am un mor hardd â Chreirwy, ac mae hi wedi’i hudo fel yr hudwyd Garwy. Mae’n hiraethu am ‘mynor gaer Fefanwy’, yn marchogaeth yn drist fel Trystan i fyny’r bryn serth i lys Brân, ac yn ei galw’n ‘Lliw eiry cymmar pen Aran’. Trodd cyfaill i Pennant yr awdl yn bennill Saesneg: ‘Far from Myfanwy’s marble tow’rs, I pass my solitary hours’.[[cite:db2-myv-myfanwy,db2-pennant]]"),
    ("Five centuries later the story moved Wales again. At the great Llangollen Eisteddfod of 1858 Ceiriog won the prize with his love poem ‘Myfanwy Fychan of Dinas Brân’, and the Welsh fell in love with Myfanwy overnight. Her name may lie behind the words Mynyddog wrote for Joseph Parry’s song ‘Myfanwy’, first published in 1875.[[cite:g41-mw-bluebooks,g77-coflein-dinasbran,g42-cm-myfanwy]]",
     "Bum canrif yn ddiweddarach cyffyrddodd y stori â Chymru eto. Yn Eisteddfod fawr Llangollen 1858 enillodd Ceiriog y wobr am ei gerdd serch ‘Myfanwy Fychan o Ddinas Brân’, a syrthiodd y Cymry mewn cariad â Myfanwy dros nos. Efallai mai ei henw hi sydd y tu ôl i’r geiriau a ysgrifennodd Mynyddog i gân Joseph Parry, ‘Myfanwy’, a gyhoeddwyd gyntaf yn 1875.[[cite:g41-mw-bluebooks,g77-coflein-dinasbran,g42-cm-myfanwy]]"),
    ("-> event-myfanwy.html | Joseph Parry’s Myfanwy",
     "-> event-myfanwy.html | Myfanwy Joseph Parry"),
    ("## The line of Owain Glyndŵr",
     "## Llinach Owain Glyndŵr"),
    ("The princes of Dinas Brân did not vanish from history. From Gruffudd ap Madog’s son Gruffudd Fychan came the barons of Glyndyfrdwy and Cynllaith, and their heir, a century after the fire of 1277, was Owain Glyndŵr. Through Gruffudd Maelor and Madog ap Maredudd, Owain was a descendant of the last king of all Powys, and the heir of the line that had held this hill.[[cite:g50-dwb-glyndwr-line,db2-lloyd-gruffudd]]",
     "Ni ddiflannodd tywysogion Dinas Brân o’r hanes. O fab Gruffudd ap Madog, Gruffudd Fychan, y daeth barwniaid Glyndyfrdwy a Chynllaith, a’u hetifedd, ganrif wedi tân 1277, oedd Owain Glyndŵr. Trwy Ruffudd Maelor a Madog ap Maredudd roedd Owain yn ddisgynnydd i frenin olaf Powys gyfan, ac yn etifedd y llinach a fu’n dal y bryn hwn.[[cite:g50-dwb-glyndwr-line,db2-lloyd-gruffudd]]"),
    ("## The ruin and the Romantics",
     "## Yr adfail a’r Rhamantwyr"),
    ("By the time the antiquary John Leland saw it, Dinas Brân was a demolished place. He was told that an eagle nested every year in the rocks nearby, and that a man was let down in a basket to take the young birds, with a second basket over his head to keep off the angry parents. In the early seventeenth century the bard Roger Cyffyn wrote an englyn on the empty walls, which Borrow put into English: ‘Gone, gone are thy gates, Dinas Bran on the height! Thy warders are blood-crows and ravens’.[[cite:db2-pennant,db2-borrow]]",
     "Erbyn i’r hynafiaethydd John Leland ei weld, roedd Dinas Brân yn lle wedi’i ddymchwel. Dywedwyd wrtho fod eryr yn nythu bob blwyddyn yn y creigiau gerllaw, ac y gollyngid dyn i lawr mewn basged i gymryd y cywion, gydag ail fasged dros ei ben i gadw’r rhieni dig draw. Yn gynnar yn yr ail ganrif ar bymtheg canodd y bardd Roger Cyffyn englyn i’r muriau gwag, a roddodd Borrow yn Saesneg: ‘Gone, gone are thy gates, Dinas Bran on the height! Thy warders are blood-crows and ravens’.[[cite:db2-pennant,db2-borrow]]"),
    ("Then the travellers came. The ruin stood close to the main road through north Wales, and with the dawn of tourism it appeared in many travellers’ descriptions and drawings. The painter Richard Wilson painted Dinas Brân above Llangollen in 1770–71. Pennant wrote that he knew no place where ‘the refined lover of picturesque scenes, the sentimental, or the romantic, can give a fuller indulgence to his inclination’.[[cite:g77-coflein-dinasbran,g77-cc-dinasbran,db2-pennant]]",
     "Yna daeth y teithwyr. Safai’r adfail yn agos at y brif ffordd drwy ogledd Cymru, a chyda gwawr twristiaeth ymddangosodd yn nisgrifiadau a darluniau llawer o deithwyr. Peintiodd yr arlunydd Richard Wilson Ddinas Brân uwchben Llangollen yn 1770–71. Ysgrifennodd Pennant na wyddai am unman lle gallai carwr golygfeydd hardd, y teimladwy neu’r rhamantus gael mwy o’i fodd.[[cite:g77-coflein-dinasbran,g77-cc-dinasbran,db2-pennant]]"),
    ("By the 1850s a little room had been built on the summit to shelter visitors. Its key was kept at a white cottage half way up the hill by a Mrs Parry, who would guide you to the top and make you tea. George Borrow climbed it more than once, followed by a crowd of Llangollen children who danced and sang on the grass at the top.[[cite:db2-simpson,db2-borrow]]",
     "Erbyn yr 1850au roedd ystafell fechan wedi’i chodi ar y copa i gysgodi ymwelwyr. Cedwid ei hallwedd mewn bwthyn gwyn hanner ffordd i fyny’r bryn gan Mrs Parry, a’ch tywysai i’r copa a gwneud te i chi. Dringodd George Borrow ef fwy nag unwaith, gyda thyrfa o blant Llangollen yn ei ddilyn ac yn dawnsio a chanu ar y glaswellt ar y copa.[[cite:db2-simpson,db2-borrow]]"),
    ("## Visiting today",
     "## Ymweld heddiw"),
    ("Dinas Brân is cared for by Denbighshire County Council with help from Cadw, and it is open to all. The path starts in Llangollen near the old bridge, as it did in Pennant’s day, and the steep climb to the top takes fifteen to twenty-five minutes.[[cite:g73-coflein-dinasbran,g70-cpat-dinasbran,db2-pennant]]",
     "Cyngor Sir Ddinbych sy’n gofalu am Ddinas Brân gyda chymorth Cadw, ac mae ar agor i bawb. Mae’r llwybr yn dechrau yn Llangollen ger yr hen bont, fel yn nyddiau Pennant, ac mae’r dringo serth i’r copa’n cymryd rhwng pymtheg a phum munud ar hugain.[[cite:g73-coflein-dinasbran,g70-cpat-dinasbran,db2-pennant]]"),
    ("At the top you walk in through the gatehouse where the portcullis once dropped, past the deep ditch cut in the rock, to the stump of the great tower. From the walls the whole vale lies below: the town and the Dee, the Berwyn to the south, the white cliffs of Eglwyseg behind you, and to the west, some say, on a clear day, Yr Wyddfa itself.[[cite:lp-dinasbran-coflein,g77-heneb-dinasbran,db2-borrow]]",
     "Ar y copa rydych yn cerdded i mewn drwy’r porthdy lle disgynnai’r porthcwlis gynt, heibio’r ffos ddofn yn y graig, at fonyn y tŵr mawr. O’r muriau mae’r dyffryn cyfan oddi tanoch: y dref a Dyfrdwy, y Berwyn i’r de, clogwyni gwyn Eglwyseg y tu ôl i chi, a thua’r gorllewin, medd rhai, ar ddiwrnod clir, yr Wyddfa ei hun.[[cite:lp-dinasbran-coflein,g77-heneb-dinasbran,db2-borrow]]"),
    ("Stand in the hall where the windows of Gruffudd ap Madog looked south, and you stand where the princes of Powys Fadog held their court, where Myfanwy was sung, and where the men of 1277 chose fire rather than surrender.[[cite:lp-dinasbran-coflein,db2-myv-myfanwy,g73-coflein-dinasbran]]",
     "Safwch yn y neuadd lle edrychai ffenestri Gruffudd ap Madog tua’r de, a byddwch yn sefyll lle cynhaliai tywysogion Powys Fadog eu llys, lle canwyd i Fyfanwy, a lle dewisodd gwŷr 1277 dân yn hytrach nag ildio.[[cite:lp-dinasbran-coflein,db2-myv-myfanwy,g73-coflein-dinasbran]]"),
    ("## More on Dinas Brân",
     "## Rhagor am Ddinas Brân"),
    ("-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, prince of Powys Fadog",
     "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, tywysog Powys Fadog"),
    ("-> event-gruffudd-ap-madog-and-powys-fadog.html | Gruffudd ap Madog and Powys Fadog in the wars of 1257–1282",
     "-> event-gruffudd-ap-madog-and-powys-fadog.html | Gruffudd ap Madog a Phowys Fadog yn rhyfeloedd 1257–1282"),
    ("-> town-llangollen.html | Llangollen, the town below the castle",
     "-> town-llangollen.html | Llangollen, y dref dan y castell"),
]

LONG["dinasbran"] = dict(en=[a for a, b in _P], cy=[b for a, b in _P])
