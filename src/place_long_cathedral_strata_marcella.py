"""Abaty Ystrad Marchell, Strata Marcella Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026:
"add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is
"strata-marcella" (a new place, its line in src/places2.py). The founder has his own page, person-owain-cyfeiliog.html
(WOVEN["person:owain-cyfeiliog"], woven_n03.py), and so does his son, person-gwenwynwyn.html.

New sources, prefix stm- (read 15 Dec 2026): the Monastic Wales database entries for Strata Marcella (site 33 and the
events of 1328-1330 and 1536); Morris C. Jones, "Excavations on the Site of Strata Marcella Abbey", and Stephen W.
Williams, "Report on Excavations at Strata Marcella Abbey", Montgomeryshire Collections 25 (1891), pp. 149-174, on
archive.org; the Dictionary of Welsh Biography on Stephen William Williams; Samuel Lewis's Topographical Dictionary of
Wales (1849), Welshpool. Keys already in the repo are reused: td2711a-lloyd2-whitland, td2711a-lloyd2-abbots,
f34b-lloyd2-cyfeiliog, dwb-owain-cyfeiliog, u0712a-dwb-owain, u0712a-dwb-gwen, u0712a-gerald-powys, db2-brut-maelor,
db2-lloyd-madog, n037-dwb-dafydd, n037-mw-dafydd, g02-cadw-powis, g83-evans-hirlas. House rules (EDITORIAL.md): Owain
Cyfeiliog and Gwenwynwyn told proudly; never "Celts". Left out on purpose: the excavators' guesses about later
scandal and about Glyndŵr destroying the nave (guesses, not findings)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Lampeter universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd a Llanbed)")
_MC25 = "https://archive.org/details/collectionshisto25powyuoft"
_MC25_BY = ("Collections Historical and Archaeological relating to Montgomeryshire, vol. XXV (Powys-land Club, 1891); Internet Archive",
            "Collections Historical and Archaeological relating to Montgomeryshire, cyf. XXV (Clwb Powys-land, 1891); Internet Archive")

CITES["stm-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Strata Marcella (Abbey), also known as Ystrad Marchell",
    _MW_BY[0], _MW_BY[1],
    "Cistercian; founded by Owain Cyfeiliog, prince of southern Powys; dedicated to the Virgin Mary; diocese of St Asaph; "
    "mother houses Whitland and (later) Buildwas; daughter houses Valle Crucis, the nunnery of Llanllugan and "
    "Llansanffraid; 1170, the community first settled on lands on the west bank of the Severn and moved to the present "
    "site several years later; 1170x1190, Llanllugan nunnery founded under its care; 1197, Owain Cyfeiliog died and was "
    "buried there; about 1201, Valle Crucis founded as its daughter; 1282–1283, extensive damage in the Edwardian wars, "
    "and in 1284 £43 compensation; 1328–1330, English monks from Buildwas replaced the Welsh community; 1369, Lewis "
    "Charlton, bishop of Hereford, left 20 marks towards the fabric of the church; 1420, Edward Charlton confirmed the "
    "abbey's rights and added new privileges; by the 1530s ruinous and in debt; about 1535 an income of £64; dissolved "
    "1536; Enoch was the founding abbot, and Gruffudd ap Gwenwynwyn (patron), Owain Brogyntyn (benefactor), Dafydd ab "
    "Owain (abbot) and Tudur Aled are associated with it; today there are no visible remains and the site is farmland, "
    "its layout known from earthworks and from the excavations of the late nineteenth century; the printed sources "
    "include G. C. G. Thomas, The Charters of the Abbey of Ystrad Marchell (Aberystwyth, 1997), and N. W. Jones and "
    "R. Hankinson, ‘Excavations at the Cistercian Abbey of Strata Marcella’, Archaeology in Wales 52 (2013).",
    "Sistersaidd; sefydlwyd gan Owain Cyfeiliog, tywysog de Powys; cysegrwyd i’r Forwyn Fair; esgobaeth Llanelwy; "
    "mam-dai Hendy-gwyn a (wedyn) Buildwas; merch-dai Glyn y Groes, lleiandy Llanllugan a Llansanffraid; 1170, "
    "ymsefydlodd y gymuned gyntaf ar diroedd ar lan orllewinol Hafren a symud i’r safle presennol rai blynyddoedd wedyn; "
    "1170x1190, sefydlu lleiandy Llanllugan dan ei ofal; 1197, bu farw Owain Cyfeiliog a’i gladdu yno; tua 1201, sefydlu "
    "Glyn y Groes yn ferch iddo; 1282–1283, difrod mawr yn rhyfeloedd Edward, ac yn 1284 iawndal o £43; 1328–1330, daeth "
    "mynaich Seisnig o Buildwas yn lle’r gymuned Gymreig; 1369, gadawodd Lewis Charlton, esgob Henffordd, 20 marc at "
    "adeiladwaith yr eglwys; 1420, cadarnhaodd Edward Charlton hawliau’r abaty ac ychwanegu breintiau newydd; erbyn y "
    "1530au yn adfeiliedig ac mewn dyled; tua 1535 incwm o £64; diddymwyd 1536; Enoch oedd yr abad cyntaf, ac mae "
    "Gruffudd ap Gwenwynwyn (noddwr), Owain Brogyntyn (cymwynaswr), Dafydd ab Owain (abad) a Thudur Aled yn gysylltiedig "
    "ag ef; heddiw nid oes olion i’w gweld a thir fferm yw’r safle, a’i gynllun yn hysbys o’r gwrthgloddiau ac o "
    "gloddiadau diwedd y bedwaredd ganrif ar bymtheg; ymhlith y ffynonellau printiedig mae G. C. G. Thomas, The Charters "
    "of the Abbey of Ystrad Marchell (Aberystwyth, 1997), ac N. W. Jones ac R. Hankinson, ‘Excavations at the Cistercian "
    "Abbey of Strata Marcella’, Archaeology in Wales 52 (2013).",
    url="https://www.monasticwales.org/site/33")

CITES["stm-mw-1330"] = src(
    "Monastic Wales", "Monastic Wales", "Strata Marcella, 1328–1330: Welsh community replaced (event record)", _MW_BY[0], _MW_BY[1],
    "John de Cherleton, lord of Powys (died 1353), sought to replace the Welsh community with English monks; about 1328 "
    "he complained of the abbey to Edward III, saying that its numbers had fallen from sixty to eight; the king wrote to "
    "the abbot of Clairvaux asking that custody and visitation of the house pass from the Welsh house of Whitland to the "
    "English abbey of Buildwas; the Welsh community was dispersed and replaced by English monks.",
    "Ceisiodd John de Cherleton, arglwydd Powys (bu farw 1353), roi mynaich Seisnig yn lle’r gymuned Gymreig; tua 1328 "
    "cwynodd am yr abaty wrth Edward III, gan ddweud bod ei niferoedd wedi syrthio o drigain i wyth; ysgrifennodd y brenin "
    "at abad Clairvaux yn gofyn i warchodaeth a hawl ymweld y tŷ fynd oddi wrth dŷ Cymreig Hendy-gwyn i abaty Seisnig "
    "Buildwas; gwasgarwyd y gymuned Gymreig a daeth mynaich Seisnig yn ei lle.",
    url="https://www.monasticwales.org/event/159")

CITES["stm-mw-1536"] = src(
    "Monastic Wales", "Monastic Wales", "Strata Marcella, 1536: Dissolution (event record)", _MW_BY[0], _MW_BY[1],
    "Before its dissolution in the spring of 1536 Strata Marcella was in a ruinous state; after the suppression the site "
    "was bought by Edward Grey, lord of Powis, who complained that the monks had stripped the site, leaving only what "
    "could not be moved.",
    "Cyn ei ddiddymu yng ngwanwyn 1536 roedd Ystrad Marchell mewn cyflwr adfeiliedig; wedi’r diddymu prynwyd y safle gan "
    "Edward Grey, arglwydd Powys, a gwynodd fod y mynaich wedi gwacáu’r safle gan adael dim ond yr hyn na ellid ei symud.",
    url="https://www.monasticwales.org/event/156")

CITES["stm-jones-1891"] = src(
    "Jones, 1891", "Jones, 1891", "Morris C. Jones, ‘Excavations on the Site of Strata Marcella Abbey’, pp. 149–160",
    _MC25_BY[0], _MC25_BY[1],
    "In May 1890 Stephen W. Williams inspected the site with Morris C. Jones and judged it well worth excavating; the Earl "
    "of Powis, owner of the land, gave leave and lent half a dozen workmen for a week's trial; a committee was formed and "
    "a fund raised by subscription (£75 14s 6d, the Earl of Powis giving £20); the main excavation ran from 14 August to "
    "8 October 1890, eight weeks or forty-eight working days, with Edward Matthews as foreman; the trenches traced the north "
    "and south walls and showed the church to be about 270 feet long from the east end to the west wall, ‘equal to, or "
    "exceed that of any abbey in Wales except one’; the base of a clustered pier, encaustic tiles, two of them with the "
    "Le Strange arms, moulded stones and a grave of flagstones were found; on 7 and 8 October Worthington G. Smith drew the "
    "remains; the Earl of Powis had a fence put round the principal remains and an iron fence round the grave; crowds "
    "came in the evenings and on Sundays to see the site.",
    "Ym mis Mai 1890 archwiliodd Stephen W. Williams y safle gyda Morris C. Jones a barnu ei fod yn werth ei gloddio; "
    "rhoddodd Iarll Powis, perchennog y tir, ganiatâd a benthyg hanner dwsin o weithwyr am wythnos o brawf; ffurfiwyd "
    "pwyllgor a chodi cronfa drwy danysgrifiadau (£75 14s 6c, a Iarll Powis yn rhoi £20); parhaodd y prif gloddio o 14 "
    "Awst hyd 8 Hydref 1890, wyth wythnos neu ddeugain ac wyth o ddiwrnodau gwaith, gydag Edward Matthews yn fforman; "
    "olrheiniodd y ffosydd furiau gogleddol a deheuol yr eglwys a dangos ei bod tua 270 troedfedd o hyd o’r pen "
    "dwyreiniol i’r mur gorllewinol, cyfuwch â hyd unrhyw abaty yng Nghymru ond un, neu’n hwy; cafwyd troed piler "
    "clwstwr, teils addurnedig, dwy ag arfau Le Strange, cerrig nadd a bedd o lechfeini; ar 7 ac 8 Hydref tynnodd "
    "Worthington G. Smith luniau o’r olion; codwyd ffens gan Iarll Powis o amgylch y prif olion a ffens haearn o amgylch y "
    "bedd; deuai tyrfaoedd gyda’r nos ac ar y Suliau i weld y safle.",
    url=_MC25)

CITES["stm-williams-1891"] = src(
    "Williams, 1891", "Williams, 1891", "Stephen W. Williams, ‘Report on Excavations at Strata Marcella Abbey, near Welshpool’, pp. 161–174",
    _MC25_BY[0], _MC25_BY[1],
    "The site lies on the north bank of the Severn a short distance above Pool Quay weir, near the road from Welshpool to "
    "Oswestry; ‘an off-shoot of Whitland, and founded by Owen Cyfeiliog, A.D. 1170’; nothing stood above ground, the "
    "field was called ‘Abbey Bank’, and a farmhouse built on part of the site earlier in the century had gone too; in the "
    "ruins of the old weir were moulded stones, at Pool Quay vicarage a fine Early English capital, and the font of "
    "Buttington church is an Early English capital from the abbey, showing that here, as at Strata Florida, the "
    "workmanship was ‘in no way inferior to that in the finest English abbeys of the same period’; the church stood on "
    "the north side of the cloister; the pulpitum base was found in place; the tiles, of about the middle of the "
    "fourteenth century, match those of Strata Florida and were made in Shropshire, one with the arms of Le Strange of "
    "Knockin; the walls were of local stone from the Rhallt, and all the dressed stone was red or white Grinshill stone, "
    "brought with the tiles by barge up the Severn, navigable to Pool Quay; the walls were plastered and whitewashed "
    "inside; fragments of stained glass, one with lettering of the thirteenth century, were found; a grave of flagstones "
    "lay in the monks' burial ground, as at Strata Florida; masons' marks match those at Strata Florida, ‘Rhys ap "
    "Gruffydd refounding Strata Florida in 1164, and Owen Cyfeiliog founding Strata Marcella in 1170’.",
    "Saif y safle ar lan ogleddol Hafren ychydig uwchlaw cored Pool Quay, ger y ffordd o’r Trallwng i Groesoswallt; "
    "‘cangen o Hendy-gwyn, a sefydlwyd gan Owain Cyfeiliog, O.C. 1170’; nid oedd dim yn sefyll uwchlaw’r ddaear, enw’r cae "
    "oedd ‘Abbey Bank’, ac roedd ffermdy a godwyd ar ran o’r safle’n gynharach yn y ganrif wedi mynd hefyd; yn adfeilion yr "
    "hen gored roedd cerrig nadd, yn ficerdy Pool Quay gapan Seisnig Cynnar cain, ac mae bedyddfaen eglwys Buttington yn "
    "gapan Seisnig Cynnar o’r abaty, gan ddangos nad oedd y crefftwaith yma, fel yn Ystrad Fflur, ‘mewn dim yn israddol i "
    "un abatai gorau Lloegr o’r un cyfnod’; safai’r eglwys ar ochr ogleddol y clwysty; cafwyd sylfaen y pulpitum yn ei lle; "
    "mae’r teils, o tua chanol y bedwaredd ganrif ar ddeg, yn cyfateb i rai Ystrad Fflur ac fe’u gwnaed yn Swydd "
    "Amwythig, un ag arfau Le Strange o Knockin; roedd y muriau o garreg leol o’r Rhallt, a’r holl garreg nadd o garreg "
    "goch neu wen Grinshill, a ddygwyd gyda’r teils mewn badau i fyny Hafren, a oedd yn fordwyol hyd Pool Quay; plastrwyd "
    "a gwyngalchwyd y muriau o’r tu mewn; cafwyd darnau o wydr lliw, un â llythrennau o’r drydedd ganrif ar ddeg; roedd "
    "bedd o lechfeini ym mynwent y mynaich, fel yn Ystrad Fflur; mae nodau’r seiri maen yn cyfateb i rai Ystrad Fflur, "
    "‘Rhys ap Gruffudd yn ailsefydlu Ystrad Fflur yn 1164, ac Owain Cyfeiliog yn sefydlu Ystrad Marchell yn 1170’.",
    url=_MC25)

CITES["stm-dwb-williams"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
    "WILLIAMS, STEPHEN WILLIAM (1837–1899), engineer, architect, and antiquary, by R. T. Jenkins (1959)",
    "Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "Born 7 June 1837 at Mellington Hall, Churchstoke, Montgomeryshire; worked with Benjamin Piercy on the Cambrian "
    "railways; from 1862 surveyor, estate agent and architect at Rhayader, later county surveyor, repairing many old "
    "mansions and churches; wrote a long series of papers in Archaeologia Cambrensis from 1870; became a considerable "
    "authority on the old Welsh monasteries, Talley, Strata Marcella, Cwm Hir and above all Strata Florida, the subject "
    "of his book The Cistercian Abbey of Strata Florida (1889); died 11 December 1899, in his year as high sheriff of "
    "Radnorshire.",
    "Ganed 7 Mehefin 1837 ym Mellington Hall, yr Ystog, Sir Drefaldwyn; bu’n gweithio gyda Benjamin Piercy ar "
    "reilffyrdd y Cambrian; o 1862 yn syrfëwr, asiant ystad a phensaer yn Rhaeadr Gwy, yn ddiweddarach yn syrfëwr y sir, "
    "gan drwsio llawer o hen blastai ac eglwysi; ysgrifennodd gyfres hir o bapurau yn Archaeologia Cambrensis o 1870; "
    "daeth yn awdurdod pwysig ar hen fynachlogydd Cymru, Talyllychau, Ystrad Marchell, Cwm-hir ac yn anad dim Ystrad "
    "Fflur, testun ei lyfr The Cistercian Abbey of Strata Florida (1889); bu farw 11 Rhagfyr 1899, yn ei flwyddyn yn uchel "
    "siryf Sir Faesyfed.",
    url="https://biography.wales/article/s-WILL-WIL-1837")

CITES["stm-lewis-pool"] = src(
    "Lewis, 1849", "Lewis, 1849", "Pool, or Welshpool (Trallwng), in A Topographical Dictionary of Wales",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849); British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849); British History Online",
    "At a short distance from the town was the ancient monastery called Monachlog Ystrad Marchell, or Strata Marcella, "
    "founded in 1170 by Owain Cyfeiliog, son of Gruffudd, for monks of the Cistercian order; early in the reign of Edward "
    "III the Welsh monks were removed to England and English ones brought in, the house being made subject to the abbey "
    "of Buildwas, and it lasted until the Dissolution, when its revenue was £64 14s 2d according to Dugdale; there are no "
    "remains of the building, and the only memorial of it is the site, which is still pointed out.",
    "Yn agos at y dref roedd yr hen fynachlog a elwid Mynachlog Ystrad Marchell, neu Strata Marcella, a sefydlwyd yn 1170 "
    "gan Owain Cyfeiliog fab Gruffudd i fynaich o’r urdd Sistersaidd; yn gynnar yn nheyrnasiad Edward III symudwyd y "
    "mynaich Cymreig i Loegr a dod â rhai Seisnig i mewn, a gwnaed y tŷ’n ddarostyngedig i abaty Buildwas, a pharhaodd "
    "hyd y Diddymu, pan oedd ei incwm yn £64 14s 2c yn ôl Dugdale; nid oes olion o’r adeilad, a’r unig gof amdano yw’r "
    "safle, a ddangosir o hyd.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp419-438")

LONG["strata-marcella"] = dict(
    en=[
        "Abaty Ystrad Marchell, Strata Marcella Abbey, stood in the broad meadows of the Severn about two miles north-east of "
        "Welshpool, the abbey of the princes of southern Powys. Owain Cyfeiliog, prince and poet, brought the white monks "
        "here from Whitland in 1170, ended his own days among them and lies buried in their church. Nothing stands above "
        "the grass today, yet the abbey’s charters, its daughter at Valle Crucis and the poems of its founder keep it alive "
        "in the story of the Cymry (the Welsh).[[cite:stm-mw-site,td2711a-lloyd2-whitland,dwb-owain-cyfeiliog]]",
        "|| Founded | 22 July 1170, by Owain Cyfeiliog[[cite:td2711a-lloyd2-whitland,stm-mw-site]]",
        "|| Mother house | Whitland[[cite:td2711a-lloyd2-whitland,stm-williams-1891]]",
        "|| Dedicated | To St Mary[[cite:stm-mw-site]]",
        "|| Founder buried | Owain Cyfeiliog, 1197[[cite:db2-brut-maelor,stm-mw-site]]",
        "|| Daughter houses | Valle Crucis and Llanllugan[[cite:stm-mw-site]]",
        "|| Closed | 1536[[cite:stm-mw-1536]]",
        "## The Prince Who Founded It",
        "Owain Cyfeiliog was one of the great men of twelfth-century Wales. He took his name from the commote of Cyfeiliog, "
        "which his uncle Madog ap Maredudd, the last king of all Powys, gave him in 1149, and from 1160 he ruled southern "
        "Powys in his own right.[[cite:dwb-owain-cyfeiliog,u0712a-dwb-owain]] He fought beside Owain Gwynedd against Henry II "
        "in 1165, and Gerald of Wales named him among the three princes of his time most famous for justice, wisdom and "
        "princely moderation, a man more eloquent than any prince of his day and conspicuous for the good rule of his land.[[cite:dwb-owain-cyfeiliog,u0712a-gerald-powys]]",
        "He was a poet as well as a prince. The Red Book of Hergest heads the poem Hirlas Owain, the drinking horn of Owain, "
        "with the words ‘Owain Cyfeiliog himself sang it’, and in it the prince calls on his cupbearer to carry the long blue "
        "horn to each of his warriors in turn and praises every man for his part in the fight.[[cite:g83-evans-hirlas,dwb-owain-cyfeiliog]] "
        "J. E. Lloyd counted him among the singers of the age, a prince of Powys standing beside Hywel ab Owain Gwynedd as "
        "the poet-princes of their time.[[cite:f34b-lloyd2-cyfeiliog]] It was this man who gave the white monks their home "
        "beside the Severn.",
        "## The Monks Come from Whitland",
        "On 22 July 1170 a colony of Cistercian monks from Whitland, the mother house of the Welsh Cistercians on the river "
        "Gronw in Carmarthenshire, settled on land that Owain gave them in the commote of Ystrad Marchell.[[cite:td2711a-lloyd2-whitland,f34b-lloyd2-cyfeiliog]] "
        "Their first abbot was Enoch.[[cite:stm-mw-site]] The community first settled on the west bank of the Severn, and "
        "some years later moved to the site it kept for the rest of its life, beside the river a little above Pool Quay.[[cite:stm-mw-site,stm-williams-1891]]",
        "The abbey had many names. In the old records it is Ystrad Marchell, Strata Marcella, Alba Domus de Stratmargel, "
        "the White House of Stratmargel, and Pola, and it stood between Guilsfield and Welshpool. The Tudor antiquary John "
        "Leland named Owain Cyfeiliog, prince of Powys, as its founder.[[cite:u0712a-gerald-powys]] Samuel Lewis, writing in "
        "1849, gave it its Welsh title, Monachlog Ystrad Marchell, the monastery of Ystrad Marchell, founded in 1170 by "
        "Owain Cyfeiliog, son of Gruffudd, for monks of the Cistercian order.[[cite:stm-lewis-pool]] Like every Cistercian "
        "church, it was dedicated to St Mary, and it lay in the diocese of St Asaph.[[cite:stm-mw-site]]",
        "The new house was the second daughter of Whitland, after Strata Florida, and the two were built in the same years. "
        "When Stephen W. Williams studied the stones of both abbeys in 1890, he found masons’ marks at Strata Marcella that "
        "match those on the dressed stone of Strata Florida, and judged that the same men worked at both places, while the "
        "Lord Rhys raised Strata Florida in the south and Owain Cyfeiliog raised Strata Marcella in Powys.[[cite:stm-williams-1891,td2711a-lloyd2-whitland]]",
        "## Lands in the Hills",
        "Owain and his family gave the monks wide lands. Lloyd records that Strata Marcella received grants in Penllyn, in "
        "Edeirnion and in Cyfeiliog, where its grange of Talerddig was set in the midst of the broad grazing grounds around "
        "the head waters of the Severn.[[cite:td2711a-lloyd2-whitland,f34b-lloyd2-cyfeiliog]] Upland pastures of this kind "
        "were what the Cistercians wanted above all, for the white monks were great farmers of sheep and cattle, and their "
        "lay brothers worked the granges far out in the hills.[[cite:td2711a-lloyd2-whitland]]",
        "The river mattered too. Among the gifts recorded in the abbey’s charters is an agreement about the fishery in "
        "Cyfeiliog, the commote that had given Owain his name.[[cite:u0712a-dwb-gwen]] Other benefactors joined the princes of "
        "the house of Owain: Monastic Wales counts Owain Brogyntyn among the abbey’s givers.[[cite:stm-mw-site]]",
        "## A Prince Among the Monks",
        "About 1195 Owain laid down the rule of southern Powys and handed it to his son Gwenwynwyn. Then he went to live "
        "among the monks of the abbey he had founded.[[cite:u0712a-dwb-owain,dwb-owain-cyfeiliog]] He died there in 1197, and "
        "the Welsh chronicle records that Owain Cyfeiliog died at Ystrad Marchell, ‘the monastery which he himself had "
        "founded’.[[cite:db2-brut-maelor]] He was buried in its church, in the land he had ruled for more than thirty years.[[cite:stm-mw-site,u0712a-dwb-owain]]",
        "So the founder became the abbey’s first great grave. A prince who had fought at Corwen, drawn the border of "
        "Mochnant and sung of his war band in Hirlas Owain lay among the white monks he had brought to the Severn.[[cite:u0712a-dwb-owain,g83-evans-hirlas]]",
        "## Gwenwynwyn and the Charters",
        "Owain’s son kept faith with his father’s house. The monks kept their title deeds with great care, and the charters "
        "that Gwenwynwyn granted them survive in the National Library of Wales, among the Wynnstay records. The first is a "
        "gift dated 9 May 1185, made while his father still ruled. Others follow through his whole life: a gift of 22 "
        "February 1191, a sale of 1199, gifts of 1200 and of 4 March 1201, a grant of 1201, a gift of 12 February 1205 and "
        "others after 1206, and a sale of 1207.[[cite:u0712a-dwb-gwen]]",
        "On 11 April 1200 King John confirmed the abbey’s possessions, and more than two centuries later, on 1 August 1420, "
        "Edward de Cherleton, lord of Powys, looked over the old charters and confirmed them again, adding new privileges of "
        "his own.[[cite:u0712a-dwb-gwen,stm-mw-site]] The whole collection, the charters of the abbey of Ystrad Marchell, was "
        "edited by Graham C. G. Thomas and published in 1997.[[cite:stm-mw-site]] Through them the gifts of Owain Cyfeiliog "
        "and his son can still be read, field by field, more than eight hundred years later.[[cite:u0712a-dwb-gwen,stm-mw-site]]",
        "Gwenwynwyn’s son Gruffudd kept up the link in his turn: Monastic Wales names Gruffudd ap Gwenwynwyn, lord of upper "
        "Powys, as a patron of the abbey.[[cite:stm-mw-site]] Not far away, on its ridge above Welshpool, stands Powis "
        "Castle, which Cadw counts a Welsh stronghold of Owain Cyfeiliog and his heirs from about 1170, the same years in "
        "which the monks came to the Severn meadows.[[cite:g02-cadw-powis]]",
        "## Daughters of Ystrad Marchell",
        "Strata Marcella grew strong enough to send out monks of its own. Between 1170 and 1190 the nunnery of Llanllugan, "
        "in the hills of Powys, was founded under its care.[[cite:stm-mw-site]] Its greatest daughter came next. Northern "
        "Powys still had no Cistercian house, and on 28 January 1201, at the asking of the abbots of Whitland, Strata Florida, "
        "Strata Marcella and Cwmhir, Madog ap Gruffudd Maelor settled monks from Strata Marcella at Llyn Egwestl in Iâl, in "
        "the valley named Glyn y Groes after the ancient pillar of King Elisedd.[[cite:td2711a-lloyd2-whitland,db2-lloyd-madog,stm-mw-site]] "
        "Cadw records the same descent: the monks of Valle Crucis came from the daughter of Whitland near Welshpool. So the "
        "great abbey of northern Powys began with a convent from Owain’s house.[[cite:g70-cadw-lb-vallecrucis]]",
        "## The Abbots and the Prince of Wales",
        "Like the other Welsh Cistercians, the monks of Strata Marcella stood beside the princes. In 1274, when the bishop "
        "of St Asaph, in whose diocese their abbey lay, brought charges against Llywelyn ap Gruffudd, the abbots of "
        "Whitland, Strata Florida, Cwmhir, Strata Marcella, Aberconwy, Cymer and Valle Crucis joined in his defence and "
        "assured the pope that the prince was a prominent and vigorous champion of their order.[[cite:td2711a-lloyd2-abbots]]",
        "The wars of 1282 and 1283, which ended the rule of the princes, fell hard on the abbey. Monastic Wales records "
        "extensive damage in those years, and in 1284 the community was granted £43 in compensation.[[cite:stm-mw-site]]",
        "## Welsh Monks and English Lords",
        "The next blow came from the new lords of Powys. John de Cherleton wanted the Welsh community gone. About 1328 he "
        "complained of the abbey to Edward III, claiming that its numbers had fallen from sixty monks to eight, and the king "
        "wrote to the abbot of Clairvaux asking that the oversight of the house be taken from Whitland, the Welsh mother "
        "house, and given to the English abbey of Buildwas in Shropshire.[[cite:stm-mw-1330]] The Welsh monks were scattered "
        "and English monks put in their place. Samuel Lewis recorded the same thing in his own words: early in the reign of "
        "Edward III the Welsh monks were removed to England and English ones brought in.[[cite:stm-mw-1330,stm-lewis-pool]]",
        "The abbey went on. In 1369 Lewis Charlton, bishop of Hereford, left 20 marks towards the fabric of its church, and "
        "in 1420 Edward Charlton confirmed its rights and holdings.[[cite:stm-mw-site]]",
        "## Abbot Dafydd ab Owain and the Poets",
        "In the fifteenth century Strata Marcella had a Welsh abbot whom the poets loved. Dafydd ab Owain, a native of "
        "Glasgoed in Meifod, studied canon and civil law at Oxford and was abbot in turn of Strata Marcella, Strata Florida "
        "and Aberconwy, and from 1503 bishop of St Asaph.[[cite:n037-dwb-dafydd]] Twenty-three poems by thirteen poets are known "
        "to have been addressed to him, nine of them by Tudur Aled, and the poet Wiliam Egwad praised him, as abbot of "
        "Strata Marcella, as a fine preacher and Latinist with a cellar of foreign wines.[[cite:n037-mw-dafydd]] The house "
        "of Owain Cyfeiliog had come back into the circle of the Welsh poets.",
        "## The Dissolution",
        "By the 1530s the abbey was in a ruinous state and deep in debt.[[cite:stm-mw-site]] About 1535 its income was put "
        "at £64, and in the spring of 1536 it was dissolved under the act that closed the smaller houses.[[cite:stm-mw-site,stm-mw-1536]] "
        "The site was bought by Edward Grey, lord of Powis, who complained that the monks had stripped it, leaving only what "
        "could not be moved.[[cite:stm-mw-1536]] Over the following centuries the stone was carried away, and in Lewis’s day "
        "there were no remains of the building at all, only the site, which people still pointed out.[[cite:stm-lewis-pool]]",
        "## Found Again, 1890",
        "The abbey was brought back to light by two men of Montgomeryshire. In May 1890 Morris C. Jones, secretary of the "
        "Powys-land Club, walked the site with Stephen W. Williams, an architect and antiquary from Rhayader who knew the "
        "Welsh abbeys better than anyone of his day.[[cite:stm-jones-1891,stm-dwb-williams]] Williams was a considerable "
        "authority on Talley, Strata Marcella, Cwmhir and above all Strata Florida, whose abbey he had excavated and "
        "described in a book of 1889.[[cite:stm-dwb-williams]]",
        "There was nothing to see. The field was called Abbey Bank, a farmhouse that had stood on part of the site earlier "
        "in the century had gone as well, and only low ridges in the grass and a heavy crop of nettles showed where "
        "buildings had been.[[cite:stm-williams-1891]] Williams judged it well worth digging. The Earl of Powis, who owned "
        "the land, gave his leave and lent six workmen for a week’s trial, and a fund was raised by subscription among the "
        "members of the Powys-land Club and others, the earl himself giving £20.[[cite:stm-jones-1891]]",
        "The main excavation ran from 14 August to 8 October 1890, eight weeks without a day’s break, with Edward Matthews "
        "as foreman. The diggers traced the north and south walls of the church, found the base of a clustered pier of the "
        "nave, the base of the stone screen before the monks’ choir still in place, the steps up to the presbytery, a mass of "
        "broken tiles and many carved and moulded stones.[[cite:stm-jones-1891,stm-williams-1891]] In the evenings and on "
        "Sundays crowds came out from the town to see the work.[[cite:stm-jones-1891]]",
        "## What the Diggers Found",
        "The church was found to be about 270 feet long from its east end to its west wall. Morris Jones wrote that its "
        "length equalled or exceeded that of any abbey in Wales except one.[[cite:stm-jones-1891]] The prince’s abbey on the "
        "Severn had been one of the largest churches in Wales.",
        "It was built with care. The walls were of local stone, from the Rhallt, the wooded ridge near the site, and "
        "plastered and whitewashed inside, while all the dressed stone of the piers, arches, windows and capitals was red "
        "or white Grinshill sandstone, brought with the floor tiles by barge up the Severn, which was navigable as far as "
        "Pool Quay.[[cite:stm-williams-1891]] The tiles, of about the middle of the fourteenth century, match those of Strata "
        "Florida, and one bears the arms of the Le Strange family of Knockin.[[cite:stm-williams-1891]] Pieces of stained "
        "glass were found as well, one with lettering of the thirteenth century.[[cite:stm-williams-1891]]",
        "Some of the abbey’s best carving had already been found nearby. A fine Early English capital lay in the ruins of "
        "the old weir in the river, and the font of Buttington church is itself a capital from the abbey, carved with stiff "
        "upright stems and curling foliage. Williams judged that the work at Strata Marcella, as at Strata Florida, was in no "
        "way inferior to that of the finest English abbeys of the same period.[[cite:stm-williams-1891]]",
        "In the monks’ burial ground lay a grave built of flagstones set on edge, in the same place beside the church as the "
        "monks’ graves at Strata Florida. The Earl of Powis had a fence put round the principal remains and an iron fence "
        "round the grave, and Worthington G. Smith drew the finds for the report, published in the Montgomeryshire "
        "Collections in 1891.[[cite:stm-jones-1891,stm-williams-1891]]",
        "## Strata Marcella Today",
        "Today there are no visible remains of the abbey, and the site is farmland. Its layout is known from the earthworks "
        "in the field and from the excavations of 1890, and new excavations on the site were reported in 2013.[[cite:stm-mw-site]] "
        "A carved capital from the abbey now serves as the font in Buttington church, Powis Castle still looks down over the valley, and the charters "
        "of the monks are kept at the National Library of Wales.[[cite:stm-williams-1891,g02-cadw-powis,u0712a-dwb-gwen]]",
        "From the day in July 1170 when the monks of Whitland came to the Severn, to the spring of 1536 when the last of "
        "them left, Ystrad Marchell was the abbey of the princes of southern Powys. Owain Cyfeiliog founded it and lies in "
        "it, Gwenwynwyn filled its chest with charters, its monks planted Valle Crucis, and its abbots stood beside Llywelyn "
        "and drew the praise of the poets. Its walls are gone, but its prince, its poems and its parchments remain.",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog, the founder, prince and poet",
        "-> person-gwenwynwyn.html | Gwenwynwyn, his son and the abbey’s giver",
        "-> place-whitland-abbey.html | Whitland Abbey, the mother house",
        "-> place-vallecrucis.html | Valle Crucis, the abbey’s daughter",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, founder of Valle Crucis",
        "-> place-powis.html | Powis Castle, above Welshpool",
        "-> town-welshpool.html | Welshpool",
        "-> person-tudur-aled.html | Tudur Aled, poet of Abbot Dafydd ab Owain",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Safai Abaty Ystrad Marchell yn nolydd llydan Hafren tua dwy filltir i’r gogledd-ddwyrain o’r Trallwng, abaty "
        "tywysogion de Powys. Daeth Owain Cyfeiliog, tywysog a bardd, â’r mynaich gwynion yma o Hendy-gwyn yn 1170, treuliodd "
        "ei ddyddiau olaf yn eu plith ac mae’n gorwedd yn eu heglwys. Nid oes dim yn sefyll uwchlaw’r glaswellt heddiw, ac eto "
        "mae siarteri’r abaty, ei ferch yng Nglyn y Groes a cherddi ei sylfaenydd yn ei gadw’n fyw yn hanes y Cymry.[[cite:stm-mw-site,td2711a-lloyd2-whitland,dwb-owain-cyfeiliog]]",
        "|| Sefydlu | 22 Gorffennaf 1170, gan Owain Cyfeiliog[[cite:td2711a-lloyd2-whitland,stm-mw-site]]",
        "|| Mam-dŷ | Hendy-gwyn[[cite:td2711a-lloyd2-whitland,stm-williams-1891]]",
        "|| Cysegriad | I’r Santes Fair[[cite:stm-mw-site]]",
        "|| Claddu’r sylfaenydd | Owain Cyfeiliog, 1197[[cite:db2-brut-maelor,stm-mw-site]]",
        "|| Merch-dai | Glyn y Groes a Llanllugan[[cite:stm-mw-site]]",
        "|| Cau | 1536[[cite:stm-mw-1536]]",
        "## Y Tywysog a’i Sefydlodd",
        "Roedd Owain Cyfeiliog yn un o wŷr mawr Cymru’r ddeuddegfed ganrif. Cafodd ei enw o gwmwd Cyfeiliog, a roddodd ei "
        "ewythr Madog ap Maredudd, brenin olaf Powys gyfan, iddo yn 1149, ac o 1160 rheolodd dde Powys yn ei hawl ei hun.[[cite:dwb-owain-cyfeiliog,u0712a-dwb-owain]] "
        "Ymladdodd wrth ochr Owain Gwynedd yn erbyn Harri II yn 1165, ac enwodd Gerallt Gymro ef ymhlith tri thywysog enwocaf "
        "ei oes am gyfiawnder, doethineb a chymedroldeb tywysogaidd, gŵr huotlach na’r un tywysog o’i gyfoeswyr ac amlwg am "
        "reoli’i wlad yn dda.[[cite:dwb-owain-cyfeiliog,u0712a-gerald-powys]]",
        "Roedd yn fardd yn ogystal â thywysog. Mae Llyfr Coch Hergest yn rhoi uwchben y gerdd Hirlas Owain y geiriau ‘Owain "
        "Cyfeiliog ei hun a’i canodd’, ac ynddi mae’r tywysog yn galw ar ei drulliad i gludo’r corn hir glas at bob un o’i "
        "ryfelwyr yn ei dro ac yn canmol pob gŵr am ei ran yn yr ymladd.[[cite:g83-evans-hirlas,dwb-owain-cyfeiliog]] Cyfrifai "
        "J. E. Lloyd ef ymhlith cantorion yr oes, tywysog o Bowys yn sefyll wrth ochr Hywel ab Owain Gwynedd fel "
        "tywysog-feirdd eu cyfnod.[[cite:f34b-lloyd2-cyfeiliog]] Y gŵr hwn a roddodd i’r mynaich gwynion eu cartref ar lan Hafren.",
        "## Y Mynaich yn Dod o Hendy-gwyn",
        "Ar 22 Gorffennaf 1170 ymsefydlodd trefedigaeth o fynaich Sistersaidd o Hendy-gwyn, mam-dŷ Sistersiaid Cymru ar lan "
        "afon Gronw yn Sir Gaerfyrddin, ar dir a roddodd Owain iddynt yng nghwmwd Ystrad Marchell.[[cite:td2711a-lloyd2-whitland,f34b-lloyd2-cyfeiliog]] "
        "Enoch oedd eu habad cyntaf.[[cite:stm-mw-site]] Ymsefydlodd y gymuned gyntaf ar lan orllewinol Hafren, a rai "
        "blynyddoedd wedyn symudodd i’r safle a gadwodd weddill ei hoes, ar lan yr afon ychydig uwchlaw Pool Quay.[[cite:stm-mw-site,stm-williams-1891]]",
        "Roedd gan yr abaty lawer o enwau. Yn yr hen gofnodion Ystrad Marchell yw, Strata Marcella, Alba Domus de Stratmargel, "
        "Tŷ Gwyn Stratmargel, a Pola, a safai rhwng Cegidfa a’r Trallwng. Enwodd yr hynafiaethydd Tuduraidd John Leland Owain "
        "Cyfeiliog, tywysog Powys, yn sylfaenydd iddo.[[cite:u0712a-gerald-powys]] Rhoddodd Samuel Lewis, gan ysgrifennu yn "
        "1849, ei deitl Cymraeg iddo, Mynachlog Ystrad Marchell, a sefydlwyd yn 1170 gan Owain Cyfeiliog fab Gruffudd i "
        "fynaich o’r urdd Sistersaidd.[[cite:stm-lewis-pool]] Fel pob eglwys Sistersaidd, fe’i cysegrwyd i’r Santes Fair, ac "
        "roedd yn esgobaeth Llanelwy.[[cite:stm-mw-site]]",
        "Y tŷ newydd oedd ail ferch Hendy-gwyn, wedi Ystrad Fflur, a chodwyd y ddau yn yr un blynyddoedd. Pan astudiodd Stephen "
        "W. Williams gerrig y ddau abaty yn 1890, cafodd nodau seiri maen yn Ystrad Marchell sy’n cyfateb i’r rhai ar garreg "
        "nadd Ystrad Fflur, a barnodd mai’r un dynion a weithiai yn y ddau le, tra codai’r Arglwydd Rhys Ystrad Fflur yn y de "
        "ac Owain Cyfeiliog Ystrad Marchell ym Mhowys.[[cite:stm-williams-1891,td2711a-lloyd2-whitland]]",
        "## Tiroedd yn y Bryniau",
        "Rhoddodd Owain a’i deulu diroedd eang i’r mynaich. Mae Lloyd yn cofnodi i Ystrad Marchell gael tiroedd ym Mhenllyn, "
        "yn Edeirnion ac yng Nghyfeiliog, lle gosodwyd ei maenor yn Nhalerddig yng nghanol y tiroedd pori eang o amgylch "
        "blaenddyfroedd Hafren.[[cite:td2711a-lloyd2-whitland,f34b-lloyd2-cyfeiliog]] Porfeydd mynydd o’r fath a chwenychai’r "
        "Sistersiaid yn anad dim, oherwydd roedd y mynaich gwynion yn ffermwyr defaid a gwartheg mawr, a’u brodyr lleyg yn "
        "gweithio’r maenorau ymhell allan yn y bryniau.[[cite:td2711a-lloyd2-whitland]]",
        "Roedd yr afon yn bwysig hefyd. Ymhlith y rhoddion a gofnodir yn siarteri’r abaty mae cytundeb am y bysgodfa yng "
        "Nghyfeiliog, y cwmwd a roddodd ei enw i Owain.[[cite:u0712a-dwb-gwen]] Ymunodd cymwynaswyr eraill â thywysogion tŷ "
        "Owain: mae Monastic Wales yn cyfrif Owain Brogyntyn ymhlith rhoddwyr yr abaty.[[cite:stm-mw-site]]",
        "## Tywysog Ymysg y Mynaich",
        "Tua 1195 rhoes Owain y gorau i reoli de Powys a’i drosglwyddo i’w fab Gwenwynwyn. Yna aeth i fyw ymysg mynaich yr "
        "abaty a sefydlodd.[[cite:u0712a-dwb-owain,dwb-owain-cyfeiliog]] Bu farw yno yn 1197, ac mae’r Brut yn cofnodi i Owain "
        "Cyfeiliog farw yn Ystrad Marchell, y fynachlog a sefydlasai ef ei hun.[[cite:db2-brut-maelor]] Fe’i claddwyd yn ei "
        "heglwys, yn y wlad a reolodd am fwy na deng mlynedd ar hugain.[[cite:stm-mw-site,u0712a-dwb-owain]]",
        "Felly daeth y sylfaenydd yn fedd mawr cyntaf yr abaty. Gorweddai tywysog a ymladdodd yng Nghorwen, a dynnodd ffin "
        "Mochnant ac a ganodd am ei osgordd yn Hirlas Owain ymhlith y mynaich gwynion a ddygasai at Hafren.[[cite:u0712a-dwb-owain,g83-evans-hirlas]]",
        "## Gwenwynwyn a’r Siarteri",
        "Cadwodd mab Owain ffydd â thŷ ei dad. Cadwai’r mynaich eu gweithredoedd yn ofalus iawn, ac mae’r siarteri a roddodd "
        "Gwenwynwyn iddynt wedi goroesi yn Llyfrgell Genedlaethol Cymru, ymhlith cofnodion Wynnstay. Rhodd dyddiedig 9 Mai 1185 "
        "yw’r gyntaf, a wnaed pan oedd ei dad yn rheoli o hyd. Daw eraill drwy gydol ei oes: rhodd 22 Chwefror 1191, gwerthiant "
        "1199, rhoddion 1200 a 4 Mawrth 1201, grant 1201, rhodd 12 Chwefror 1205 ac eraill wedi 1206, a gwerthiant 1207.[[cite:u0712a-dwb-gwen]]",
        "Ar 11 Ebrill 1200 cadarnhaodd y Brenin John feddiannau’r abaty, a mwy na dwy ganrif yn ddiweddarach, ar 1 Awst 1420, "
        "edrychodd Edward de Cherleton, arglwydd Powys, dros yr hen siarteri a’u cadarnhau eto, gan ychwanegu breintiau newydd "
        "ei hun.[[cite:u0712a-dwb-gwen,stm-mw-site]] Golygwyd y casgliad cyfan, siarteri abaty Ystrad Marchell, gan Graham C. G. "
        "Thomas a’i gyhoeddi yn 1997.[[cite:stm-mw-site]] Drwyddynt gellir darllen rhoddion Owain Cyfeiliog a’i fab, fesul "
        "cae, fwy nag wyth can mlynedd yn ddiweddarach.[[cite:u0712a-dwb-gwen,stm-mw-site]]",
        "Cadwodd Gruffudd fab Gwenwynwyn y cysylltiad yn ei dro: mae Monastic Wales yn enwi Gruffudd ap Gwenwynwyn, arglwydd "
        "Powys uchaf, yn noddwr i’r abaty.[[cite:stm-mw-site]] Heb fod ymhell, ar ei grib uwchben y Trallwng, saif Castell "
        "Powys, y mae Cadw yn ei gyfrif yn gadarnle Cymreig Owain Cyfeiliog a’i etifeddion o tua 1170, yr union flynyddoedd y "
        "daeth y mynaich i ddolydd Hafren.[[cite:g02-cadw-powis]]",
        "## Merched Ystrad Marchell",
        "Tyfodd Ystrad Marchell yn ddigon cryf i anfon mynaich ei hun allan. Rhwng 1170 a 1190 sefydlwyd lleiandy Llanllugan, "
        "ym mryniau Powys, dan ei ofal.[[cite:stm-mw-site]] Daeth ei ferch fwyaf wedyn. Nid oedd gan ogledd Powys dŷ Sistersaidd "
        "eto, ac ar 28 Ionawr 1201, ar gais abadau Hendy-gwyn, Ystrad Fflur, Ystrad Marchell a Chwm-hir, gosododd Madog ap "
        "Gruffudd Maelor fynaich o Ystrad Marchell yn Llyn Egwestl yn Iâl, yn y cwm a elwid Glyn y Groes ar ôl hen golofn y "
        "Brenin Elisedd.[[cite:td2711a-lloyd2-whitland,db2-lloyd-madog,stm-mw-site]] Mae Cadw yn cofnodi’r un llinach: daeth mynaich Glyn y Groes o ferch Hendy-gwyn ger y Trallwng. Felly "
        "dechreuodd abaty mawr gogledd Powys gyda chwfaint o dŷ Owain.[[cite:g70-cadw-lb-vallecrucis]]",
        "## Yr Abadau a Thywysog Cymru",
        "Fel Sistersiaid eraill Cymru, safai mynaich Ystrad Marchell wrth ochr y tywysogion. Yn 1274, pan ddygodd esgob "
        "Llanelwy, yr oedd eu habaty yn ei esgobaeth, gyhuddiadau yn erbyn Llywelyn ap Gruffudd, ymunodd abadau Hendy-gwyn, "
        "Ystrad Fflur, Cwm-hir, Ystrad Marchell, Aberconwy, Cymer a Glyn y Groes i’w amddiffyn a sicrhau’r pab fod y tywysog "
        "yn bencampwr amlwg ac egnïol i’w hurdd.[[cite:td2711a-lloyd2-abbots]]",
        "Disgynnodd rhyfeloedd 1282 a 1283, a ddaeth â rheolaeth y tywysogion i ben, yn drwm ar yr abaty. Mae Monastic Wales "
        "yn cofnodi difrod mawr yn y blynyddoedd hynny, ac yn 1284 cafodd y gymuned £43 o iawndal.[[cite:stm-mw-site]]",
        "## Mynaich Cymreig ac Arglwyddi Seisnig",
        "Daeth yr ergyd nesaf gan arglwyddi newydd Powys. Roedd John de Cherleton am weld y gymuned Gymreig yn mynd. Tua 1328 "
        "cwynodd am yr abaty wrth Edward III, gan honni bod ei niferoedd wedi syrthio o drigain mynach i wyth, ac ysgrifennodd y "
        "brenin at abad Clairvaux yn gofyn i oruchwyliaeth y tŷ gael ei chymryd oddi ar Hendy-gwyn, y mam-dŷ Cymreig, a’i "
        "rhoi i abaty Seisnig Buildwas yn Swydd Amwythig.[[cite:stm-mw-1330]] Gwasgarwyd y mynaich Cymreig a rhoi mynaich "
        "Seisnig yn eu lle. Cofnododd Samuel Lewis yr un peth yn ei eiriau ei hun: yn gynnar yn nheyrnasiad Edward III "
        "symudwyd y mynaich Cymreig i Loegr a dod â rhai Seisnig i mewn.[[cite:stm-mw-1330,stm-lewis-pool]]",
        "Parhaodd yr abaty. Yn 1369 gadawodd Lewis Charlton, esgob Henffordd, 20 marc at adeiladwaith ei eglwys, ac yn 1420 "
        "cadarnhaodd Edward Charlton ei hawliau a’i ddaliadau.[[cite:stm-mw-site]]",
        "## Yr Abad Dafydd ab Owain a’r Beirdd",
        "Yn y bymthegfed ganrif roedd gan Ystrad Marchell abad Cymreig a garai’r beirdd. Brodor o Lasgoed ym Meifod oedd "
        "Dafydd ab Owain; astudiodd gyfraith ganon a sifil yn Rhydychen a bu’n abad Ystrad Marchell, Ystrad Fflur ac "
        "Aberconwy yn eu tro, ac o 1503 yn esgob Llanelwy.[[cite:n037-dwb-dafydd]] Gwyddys am dair cerdd ar hugain gan dri ar "
        "ddeg o feirdd iddo, naw ohonynt gan Dudur Aled, a chanmolodd y bardd Wiliam Egwad ef, fel abad Ystrad Marchell, yn "
        "bregethwr ac yn Lladinwr gwych â seler o winoedd tramor.[[cite:n037-mw-dafydd]] Roedd tŷ Owain Cyfeiliog wedi dod yn ôl "
        "i gylch beirdd Cymru.",
        "## Y Diddymu",
        "Erbyn y 1530au roedd yr abaty mewn cyflwr adfeiliedig ac mewn dyled drom.[[cite:stm-mw-site]] Tua 1535 rhoddwyd ei incwm "
        "yn £64, ac yng ngwanwyn 1536 fe’i diddymwyd dan y ddeddf a gaeodd y tai llai.[[cite:stm-mw-site,stm-mw-1536]] Prynwyd y "
        "safle gan Edward Grey, arglwydd Powys, a gwynodd fod y mynaich wedi’i wacáu, gan adael dim ond yr hyn na ellid ei "
        "symud.[[cite:stm-mw-1536]] Dros y canrifoedd wedyn cludwyd y cerrig i ffwrdd, ac yn nyddiau Lewis nid oedd olion o’r "
        "adeilad o gwbl, dim ond y safle, a ddangosai pobl o hyd.[[cite:stm-lewis-pool]]",
        "## Ei Ddarganfod Eto, 1890",
        "Dau ŵr o Sir Drefaldwyn a ddaeth â’r abaty’n ôl i’r golwg. Ym mis Mai 1890 cerddodd Morris C. Jones, ysgrifennydd Clwb "
        "Powys-land, y safle gyda Stephen W. Williams, pensaer a hynafiaethydd o Raeadr Gwy a adwaenai abatai Cymru’n well na "
        "neb yn ei ddydd.[[cite:stm-jones-1891,stm-dwb-williams]] Roedd Williams yn awdurdod pwysig ar Dalyllychau, Ystrad "
        "Marchell, Cwm-hir ac yn anad dim Ystrad Fflur, y cloddiodd ei abaty a’i ddisgrifio mewn llyfr yn 1889.[[cite:stm-dwb-williams]]",
        "Nid oedd dim i’w weld. Abbey Bank oedd enw’r cae, roedd ffermdy a safai ar ran o’r safle’n gynharach yn y ganrif wedi "
        "mynd hefyd, a dim ond cefnau isel yn y glaswellt a chnwd trwm o ddanadl a ddangosai lle bu adeiladau.[[cite:stm-williams-1891]] "
        "Barnodd Williams ei fod yn werth ei gloddio. Rhoddodd Iarll Powis, perchennog y tir, ei ganiatâd a benthyg chwe "
        "gweithiwr am wythnos o brawf, a chodwyd cronfa drwy danysgrifiadau ymhlith aelodau Clwb Powys-land ac eraill, a’r "
        "iarll ei hun yn rhoi £20.[[cite:stm-jones-1891]]",
        "Parhaodd y prif gloddio o 14 Awst hyd 8 Hydref 1890, wyth wythnos heb seibiant, gydag Edward Matthews yn fforman. "
        "Olrheiniodd y cloddwyr furiau gogleddol a deheuol yr eglwys, a chael troed piler clwstwr o gorff yr eglwys, sylfaen "
        "y sgrin garreg o flaen côr y mynaich yn ei lle o hyd, y grisiau i fyny i’r presbyteri, pentwr o deils toredig a "
        "llawer o gerrig cerfiedig a nadd.[[cite:stm-jones-1891,stm-williams-1891]] Gyda’r nos ac ar y Suliau deuai tyrfaoedd o’r "
        "dref i weld y gwaith.[[cite:stm-jones-1891]]",
        "## Yr Hyn a Gafodd y Cloddwyr",
        "Cafwyd bod yr eglwys tua 270 troedfedd o hyd o’i phen dwyreiniol i’w mur gorllewinol. Ysgrifennodd Morris Jones fod ei "
        "hyd yn gyfuwch â hyd unrhyw abaty yng Nghymru ond un, neu’n hwy.[[cite:stm-jones-1891]] Roedd abaty’r tywysog ar lan "
        "Hafren wedi bod yn un o eglwysi mwyaf Cymru.",
        "Fe’i codwyd yn ofalus. Roedd y muriau o garreg leol, o’r Rhallt, y grib goediog ger y safle, wedi’u plastro a’u "
        "gwyngalchu o’r tu mewn, tra oedd holl garreg nadd y pileri, y bwâu, y ffenestri a’r capanau o dywodfaen coch neu wyn "
        "Grinshill, a ddygwyd gyda theils y llawr mewn badau i fyny Hafren, a oedd yn fordwyol hyd Pool Quay.[[cite:stm-williams-1891]] "
        "Mae’r teils, o tua chanol y bedwaredd ganrif ar ddeg, yn cyfateb i rai Ystrad Fflur, ac mae arfau teulu Le Strange o "
        "Knockin ar un ohonynt.[[cite:stm-williams-1891]] Cafwyd darnau o wydr lliw hefyd, un â llythrennau o’r drydedd ganrif "
        "ar ddeg.[[cite:stm-williams-1891]]",
        "Roedd peth o gerfio gorau’r abaty eisoes wedi’i ganfod gerllaw. Gorweddai capan Seisnig Cynnar cain yn adfeilion yr "
        "hen gored yn yr afon, ac mae bedyddfaen eglwys Buttington ei hun yn gapan o’r abaty, wedi’i gerfio â choesau syth a "
        "dail cyrliog. Barnodd Williams nad oedd y gwaith yn Ystrad Marchell, fel yn Ystrad Fflur, mewn dim yn israddol i "
        "waith abatai gorau Lloegr o’r un cyfnod.[[cite:stm-williams-1891]]",
        "Ym mynwent y mynaich gorweddai bedd wedi’i godi o lechfeini ar eu hymyl, yn yr un lle wrth ochr yr eglwys â beddau’r "
        "mynaich yn Ystrad Fflur. Cododd Iarll Powis ffens o amgylch y prif olion a ffens haearn o amgylch y bedd, a thynnodd "
        "Worthington G. Smith luniau o’r darganfyddiadau ar gyfer yr adroddiad, a gyhoeddwyd yng nghylchgrawn Montgomeryshire "
        "Collections yn 1891.[[cite:stm-jones-1891,stm-williams-1891]]",
        "## Ystrad Marchell Heddiw",
        "Heddiw nid oes olion o’r abaty i’w gweld, a thir fferm yw’r safle. Mae ei gynllun yn hysbys o’r gwrthgloddiau yn y "
        "cae ac o gloddio 1890, a chyhoeddwyd adroddiad ar gloddio newydd ar y safle yn 2013.[[cite:stm-mw-site]] Mae capan cerfiedig o’r "
        "abaty’n fedyddfaen yn eglwys Buttington, mae Castell Powys yn dal i edrych i lawr dros y dyffryn, a chedwir "
        "siarteri’r mynaich yn Llyfrgell Genedlaethol Cymru.[[cite:stm-williams-1891,g02-cadw-powis,u0712a-dwb-gwen]]",
        "O’r diwrnod ym mis Gorffennaf 1170 pan ddaeth mynaich Hendy-gwyn at Hafren, hyd wanwyn 1536 pan adawodd yr olaf "
        "ohonynt, Ystrad Marchell oedd abaty tywysogion de Powys. Owain Cyfeiliog a’i sefydlodd ac sy’n gorwedd ynddo, llanwodd "
        "Gwenwynwyn ei gist â siarteri, plannodd ei fynaich Lyn y Groes, a safodd ei abadau wrth ochr Llywelyn ac ennill clod y "
        "beirdd. Mae ei furiau wedi mynd, ond erys ei dywysog, ei gerddi a’i femrynau.",
        "-> person-owain-cyfeiliog.html | Owain Cyfeiliog, y sylfaenydd, tywysog a bardd",
        "-> person-gwenwynwyn.html | Gwenwynwyn, ei fab a rhoddwr yr abaty",
        "-> place-whitland-abbey.html | Abaty Hendy-gwyn, y mam-dŷ",
        "-> place-vallecrucis.html | Glyn y Groes, merch yr abaty",
        "-> person-madog-ap-gruffudd-maelor.html | Madog ap Gruffudd Maelor, sylfaenydd Glyn y Groes",
        "-> place-powis.html | Castell Powys, uwchben y Trallwng",
        "-> town-welshpool.html | Y Trallwng",
        "-> person-tudur-aled.html | Tudur Aled, bardd yr Abad Dafydd ab Owain",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
