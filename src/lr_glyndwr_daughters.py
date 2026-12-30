"""Glyndŵr's Daughters: Richard Monnington, Catherine Scudamore and Owain's Last Years, a ten-minute long read
(story-glyndwrs-daughters.html, /en/long-reads/glyndwrs-daughters, /cy/erthyglau/merched-glyndwr). 14 December 2026,
written to answer a question readers search for: "richard monnington and catherine scudamore".

Read for this page (no Wikipedia): Dictionary of Welsh Biography, Owain Glyndŵr and the Scudamore family (both by
T. Jones Pierce); A. G. Bradley, Owen Glyndwr and the Last Struggle for Welsh Independence (1901), pp. 105-106 and
302-306 (Internet Archive text); the Owain Glyndŵr Society, "Final days of Owain Glyndŵr"; G. W. M[arshall],
"Monumental inscriptions at Sarnesfield", The Genealogist, new series, vol. XII, pp. 7-12 (the Monington pedigree);
F. W. Weaver (ed.), The Visitation of Herefordshire made by Robert Cooke, 1569 (1886), p. 49; Historic England list
entry 1005325 (Monnington Straddle Motte); BBC News 2003 (Catrin); Gruffydd Aled Williams, The Last Days of Owain
Glyndŵr (Y Lolfa, 2017), contents as catalogued.
Catherine Scudamore: two Katherine Scudamores married Richard Moningtons in the sixteenth century (Marshall; the 1569
Visitation for the Sarnesfield one). Not used: a marriage licence date of 1537 seen only in search summaries; the
year of the "secret marriage" of Alys and the 1432 discovery (Wikipedia only).
House rules (EDITORIAL.md): proud middle way; voice "I", no feelings, no "I stood"; traditions told as traditions,
never "myth" or "legend"; English place names on English pages, Welsh forms on Welsh pages; miles.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_PDM = ("Public domain", _C + "publicdomain/mark/1.0/")

_BRAD = "https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt"
_OGS = "https://owain-glyndwr.wales/word_web_pages/GlyndwrFinalDays.htm"
_DWB_O = "https://biography.wales/article/s-OWAI-GLY-1354"
_DWB_S = "https://biography.wales/article/s-SCUD-AMO-1150"
_GEN = "https://archive.org/details/genealogist12selb"
_VIS = "https://archive.org/details/visitationofhere00cookrich"
_HE = "https://historicengland.org.uk/listing/the-list/list-entry/1005325"

_K = "lr-gdau-"


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "gd-kentchurch-1824": _f("Neale(1827) p4.068 - Kentchurch Park, Herefordshire.jpg", "John Preston Neale (British Library)", _PDM,
        "Kentchurch, home of the Scudamores, in J. P. Neale’s Views of the Seats of Noblemen and Gentlemen (1820s)",
        "Llan-gain, cartref y Scudamores, yn Views of the Seats of Noblemen and Gentlemen gan J. P. Neale (1820au)", 1824, 1228),
    "gd-kentchurch": _f("Kentchurch Court (geograph 5839902).jpg", "Stuart Wilding", _SA2,
        "Kentchurch Court on the Monnow, where Alys, Owain’s daughter, lived as the wife of Sir John Scudamore",
        "Llys Llan-gain ar lan Mynwy, lle bu Alys, merch Owain, yn byw yn wraig i Syr John Scudamore", 1000, 665),
    "gd-straddel": _f("Monnington Straddle - geograph.org.uk - 2744846.jpg", "Jonathan Billinger", _SA2,
        "Monnington Straddel in the Golden Valley, where the Scudamore family tradition places Owain’s grave",
        "Monnington Straddel yn y Dyffryn Aur, lle mae traddodiad teulu’r Scudamores yn gosod bedd Owain", 1024, 768),
}


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("dwbo", "Dictionary of Welsh Biography: Owain Glyndŵr", "Y Bywgraffiadur: Owain Glyndŵr",
         "OWAIN GLYNDWR (c. 1354 – 1416), ‘Prince of Wales’", "Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales",
         "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Owain married, perhaps in 1383, Margaret, daughter of David Hanmer of Maelor; there were six sons and several daughters; of the sons only Maredudd appears to have survived his father; his alliance with Mortimer was cemented by marriage with his daughter Catherine; after 1412 he is heard of no more, though he evidently lived on until 1416, spending his last days, it is believed, at Monnington, a secluded spot in Herefordshire, the home of his daughter Alice Scudamore.",
         "Priododd Owain, efallai yn 1383, â Marged, merch Dafydd Hanmer o Faelor; bu iddynt chwe mab a sawl merch; o’r meibion dim ond Maredudd a oroesodd ei dad yn ôl pob golwg; seliwyd ei gynghrair â Mortimer drwy briodas â’i ferch Catrin; wedi 1412 ni chlywir amdano mwy, er iddo fyw hyd 1416 yn ôl pob golwg, gan dreulio’i ddyddiau olaf, credir, ym Monnington, man diarffordd yn swydd Henffordd, cartref ei ferch Alis Scudamore.",
         _DWB_O),
    _src("dwbs", "Dictionary of Welsh Biography: Scudamore family", "Y Bywgraffiadur: teulu Scudamore",
         "SCUDAMORE family, of Herefordshire", "Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales",
         "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Four generations after Sir Alan Scudamore, his great-grandson married Alice, one of the daughters of Owain Glyndŵr; the family grew into two main branches, of Kentchurch and of Holme Lacy, both leading gentry of Herefordshire, the Kentchurch branch for a time closely bound up with Welsh affairs; Sir John Scudamore, Owain’s son-in-law, was at first in royal service and in 1403 held Carreg Cennen castle for the king against Owain’s attacks; Philip Scudamore of Troy died fighting for Owain; a strong tradition, perhaps the most credible of those about Owain’s later years, holds that he died at Monnington Straddel, a Scudamore estate in the Golden Valley.",
         "Bedair cenhedlaeth wedi Syr Alan Scudamore, priododd ei or-ŵyr Alis, un o ferched Owain Glyndŵr; tyfodd y teulu’n ddwy brif gangen, Llan-gain a Holme Lacy, y ddwy ymhlith bonedd blaenaf swydd Henffordd, a changen Llan-gain am gyfnod ynghlwm yn agos wrth faterion Cymru; roedd Syr John Scudamore, mab-yng-nghyfraith Owain, yng ngwasanaeth y brenin ar y dechrau ac yn 1403 daliodd gastell Carreg Cennen dros y brenin yn erbyn ymosodiadau Owain; bu farw Philip Scudamore o Troy yn ymladd dros Owain; mae traddodiad cryf, y mwyaf credadwy efallai o’r rhai am flynyddoedd olaf Owain, iddo farw ym Monnington Straddel, un o ystadau’r Scudamores yn y Dyffryn Aur.",
         _DWB_S),
    _src("bradfam", "Bradley, Owen Glyndwr, 1901, pp. 105–106", "Bradley, Owen Glyndwr, 1901, tt. 105–106",
         "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 105–106: Owen’s family",
         "A. G. Bradley, G. P. Putnam’s Sons, 1901 (Internet Archive)", "A. G. Bradley, G. P. Putnam’s Sons, 1901 (Internet Archive)",
         "Of the daughters more is known than of the sons, and three were married before the war began: the eldest, Isabel, to a Welshman, Adda ab Iorwerth Ddu; the second (named Elizabeth here) to Sir John Scudamore of Kentchurch and Holme Lacy, whose descendants still held the name and Kentchurch; Janet to John Croft of Croft Castle; the youngest, Margaret, named after her mother, to a Herefordshire gentleman of Monnington (named Roger here); and the most celebrated, Jane, to Sir Edmund Mortimer.",
         "Mae mwy yn hysbys am y merched nag am y meibion, ac roedd tair yn briod cyn i’r rhyfel ddechrau: yr hynaf, Isabel, ag Adda ab Iorwerth Ddu, Cymro; yr ail (Elizabeth yma) â Syr John Scudamore o Lan-gain a Holme Lacy, y daliai ei ddisgynyddion yr enw a Llan-gain o hyd; Janet â John Croft o Gastell Croft; yr ieuengaf, Marged, a enwyd ar ôl ei mam, â bonheddwr o swydd Henffordd o Monnington (Roger yma); a’r enwocaf, Jane, â Syr Edmund Mortimer.",
         _BRAD),
    _src("bradlast", "Bradley, Owen Glyndwr, 1901, pp. 302–306", "Bradley, Owen Glyndwr, 1901, tt. 302–306",
         "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 302–306: the last years of Owen’s life",
         "A. G. Bradley, G. P. Putnam’s Sons, 1901 (Internet Archive)", "A. G. Bradley, G. P. Putnam’s Sons, 1901 (Internet Archive)",
         "Carte says Owen came down to Herefordshire disguised as a shepherd and found refuge in his daughter’s house at Monnington; in 1415 Henry V sent Sir Gilbert Talbot of Grafton with an offer of pardon, renewed in February 1416 with Owen’s son Meredith as an envoy; the tradition most generally accepted pictures him at the home of one of his married daughters in Herefordshire, and Monnington and Kentchurch both claim it; at Kentchurch Court, still the family’s, a tower is cherished as his lodging, above the court is the deer park on Garway Hill, and across the Monnow stands Grosmont; a few years after his death, when Parliament softened towards his heirs, Alice Scudamore tried to recover Glyndyfrdwy and Sycharth from the Earl of Somerset; Griffith was long a prisoner in the Tower; Meredith was pardoned in 1421; Gwenllian, wife of Philip ap Rhys of Cenarth, was praised by Lewis Glyn Cothi: ‘Your father was a potent prince, all Wales was in his council.’",
         "Dywed Carte i Owain ddod i lawr i swydd Henffordd yng ngwisg bugail a chael lloches yn nhŷ ei ferch ym Monnington; yn 1415 anfonodd Harri V Syr Gilbert Talbot o Grafton â chynnig pardwn, a’i adnewyddu ym mis Chwefror 1416 gyda Maredudd fab Owain yn gennad; mae’r traddodiad a dderbynnir amlaf yn ei ddarlunio yng nghartref un o’i ferched priod yn swydd Henffordd, ac mae Monnington a Llan-gain ill dau’n ei hawlio; yn Llys Llan-gain, sy’n eiddo i’r teulu o hyd, coleddir tŵr fel ei lety, uwchben y llys mae’r parc ceirw ar Fryn Garway, a thros Fynwy saif y Grysmwnt; ychydig flynyddoedd wedi’i farw, pan feddalodd y senedd tuag at ei etifeddion, ceisiodd Alis Scudamore adennill Glyndyfrdwy a Sycharth gan Iarll Somerset; bu Gruffudd yn garcharor yn y Tŵr am amser hir; cafodd Maredudd bardwn yn 1421; canodd Lewys Glyn Cothi i Wenllian, gwraig Phylip ap Rhys o Genarth: ‘Your father was a potent prince, all Wales was in his council’ (cyfieithiad Bradley).",
         _BRAD),
    _src("ogs", "Owain Glyndŵr Society: Final days of Owain Glyndŵr", "Cymdeithas Owain Glyndŵr: Dyddiau olaf Owain Glyndŵr",
         "Final days of Owain Glyndŵr", "Owain Glyndŵr Society, online", "Cymdeithas Owain Glyndŵr, ar-lein",
         "Alice, Owain’s eldest surviving daughter, married Sir John Scudamore of Kentchurch Court; Margaret married Sir Richard Monnington, who owned Lawton’s Hope and Sarnesfield; Janet married Sir John Croft of Croft Castle; at Kentchurch a tower bears Owain’s name and local tradition says he spent his last days there with a horse kept saddled below his window; John Scudamore of Kentchurch, a direct descendant, told the Society’s president Adrien Jones that the family tradition was that Owain spent his final days in the Golden Valley and was buried at Monnington Straddel, some seven miles away; a geophysical survey of the motte there in 2000 found a rectangular stone building, about 10 by 6 metres, under the surface; Monnington Straddel and Monnington-on-Wye are nine miles apart by road; a manuscript of 1513 says Owain died on Lawton’s Hope hill, between Leominster and Hereford; Pennant gives his death as 20 September 1415.",
         "Priododd Alis, merch hynaf Owain a oroesodd, â Syr John Scudamore o Lys Llan-gain; priododd Marged â Syr Richard Monnington, perchennog Lawton’s Hope a Sarnesfield; priododd Janet â Syr John Croft o Gastell Croft; yn Llan-gain mae tŵr yn dwyn enw Owain ac yn ôl traddodiad lleol treuliodd ei ddyddiau olaf yno gyda cheffyl wedi’i gyfrwyo dan ei ffenest; dywedodd John Scudamore o Lan-gain, un o’i ddisgynyddion uniongyrchol, wrth Adrien Jones, llywydd y Gymdeithas, mai traddodiad y teulu oedd i Owain dreulio’i ddyddiau olaf yn y Dyffryn Aur a’i gladdu ym Monnington Straddel, tua saith milltir i ffwrdd; cafodd arolwg geoffisegol o’r domen yno yn 2000 hyd i adeilad carreg petryal, tua 10 wrth 6 metr, dan yr wyneb; mae Monnington Straddel a Monnington ar Wy naw milltir ar wahân ar y ffordd; dywed llawysgrif o 1513 i Owain farw ar fryn Lawton’s Hope, rhwng Llanllieni a Henffordd; rhydd Pennant ddyddiad ei farw fel 20 Medi 1415.",
         _OGS),
    _src("marshall", "The Genealogist, n.s. XII: Sarnesfield", "The Genealogist, cyfres newydd XII: Sarnesfield",
         "Monumental inscriptions at Sarnesfield, co. Hereford, pp. 7–12 (with the Monington pedigree)",
         "G. W. M[arshall], The Genealogist, new series, vol. XII, George Bell & Sons, London (Internet Archive)",
         "G. W. M[arshall], The Genealogist, cyfres newydd, cyf. XII, George Bell & Sons, Llundain (Internet Archive)",
         "The Moningtons probably took their name from Monnington on Wye; Sarnesfield came to them through Hugh Monington (died 1424–5), who married a daughter and coheir of Sir Nicholas Sarnesfield, Knight of the Garter, and Lawton’s Hope through an earlier Hugh’s marriage to the heir of Sir John Lawton; Sir Richard Monington married as his second wife Janet, widow of Sir John Croft and daughter of Owen Glendower, who married thirdly Sir John Upton; Sir Thomas Monington, knighted at Stoke in 1487, had sons Thomas of Sarnesfield (died 17 January 1551), Richard of Shobdon, who married Katherine, daughter of James Scudamore of Kentchurch, and John of Buttas and Lawton’s Hope; Thomas’s son Richard Monington of Sarnesfield, aged forty at his father’s inquisition in 1551 and lord of the manor of Bridge Sollers in 1552, married Katherine, daughter of John Scudamore of Holme Lacy.",
         "Mae’n debyg i’r Moningtons gymryd eu henw o Monnington ar Wy; daeth Sarnesfield iddynt drwy Hugh Monington (bu farw 1424–5), a briododd ferch a chyd-aeres Syr Nicholas Sarnesfield, Marchog y Gardas, a Lawton’s Hope drwy briodas Hugh cynharach ag aeres Syr John Lawton; priododd Syr Richard Monington yn ail wraig Janet, gweddw Syr John Croft a merch Owain Glyndŵr, a briododd yn drydydd â Syr John Upton; roedd gan Syr Thomas Monington, a urddwyd yn farchog yn Stoke yn 1487, feibion Thomas o Sarnesfield (bu farw 17 Ionawr 1551), Richard o Shobdon, a briododd Katherine, merch James Scudamore o Lan-gain, a John o Buttas a Lawton’s Hope; priododd mab Thomas, Richard Monington o Sarnesfield, deugain oed adeg cwest ei dad yn 1551 ac arglwydd maenor Bridge Sollers yn 1552, Katherine, merch John Scudamore o Holme Lacy.",
         _GEN),
    _src("visit", "Visitation of Herefordshire, 1569, p. 49", "Ymweliad Herodrol swydd Henffordd, 1569, t. 49",
         "The Visitation of Herefordshire made by Robert Cooke, Clarencieux, in 1569, p. 49: Monington of Sarnesfield",
         "F. W. Weaver (ed.), privately printed, Exeter, 1886 (Internet Archive)", "F. W. Weaver (gol.), argraffwyd yn breifat, Caerwysg, 1886 (Internet Archive)",
         "The pedigree of Monington of Sarnesfield, drawn up by the herald Robert Cooke in 1569: Thomas Monington of Sarnesfield (died 17 January 1551) married Anne Tracy of Toddington; their son Richard Monington married Katherin, daughter to John Skidmor [Scudamore] of Holme Lacy; their sons were Thomas, son and heir, John, Richard and William, with daughters Anne, Sybill and Margery.",
         "Ach Monington o Sarnesfield, a luniwyd gan yr herodr Robert Cooke yn 1569: priododd Thomas Monington o Sarnesfield (bu farw 17 Ionawr 1551) ag Anne Tracy o Toddington; priododd eu mab Richard Monington â Katherin, merch John Skidmor [Scudamore] o Holme Lacy; eu meibion oedd Thomas, y mab a’r etifedd, John, Richard a William, a’u merched Anne, Sybill a Margery.",
         _VIS),
    _src("he", "Historic England: Monnington Straddle Motte", "Historic England: Tomen Monnington Straddle",
         "Monnington Straddle Motte, list entry 1005325", "Historic England, National Heritage List for England", "Historic England, Rhestr Treftadaeth Genedlaethol Lloegr",
         "The motte at Monnington Straddle, in the parish of Vowchurch, Herefordshire, is a scheduled monument.",
         "Mae’r domen ym Monnington Straddle, ym mhlwyf Vowchurch, swydd Henffordd, yn heneb gofrestredig.",
         _HE),
    _src("gaw", "Williams, The Last Days of Owain Glyndŵr, 2017", "Williams, The Last Days of Owain Glyndŵr, 2017",
         "The Last Days of Owain Glyndŵr", "Gruffydd Aled Williams, Y Lolfa, Talybont, 2017", "Gruffydd Aled Williams, Y Lolfa, Tal-y-bont, 2017",
         "A full survey of the places named for Owain’s last days, death and burial, weighed against the manuscripts and the ground, with chapters on the Herefordshire places, among them Croft Castle and Kimbolton.",
         "Arolwg llawn o’r mannau a enwir ar gyfer dyddiau olaf, marw a chladdu Owain, wedi’u pwyso yn erbyn y llawysgrifau a’r tir, gyda phenodau ar fannau swydd Henffordd, yn eu plith Castell Croft a Kimbolton.",
         "https://www.ylolfa.com/"),
])

TITLE = "Richard Monnington and Catherine Scudamore: Glyndŵr’s Daughters"
TITLE_CY = "Richard Monnington a Catherine Scudamore: Merched Glyndŵr"

# shared cite keys already in cites.S
_CAT = "[[cite:g46-bradley-catrin,g46-bbc-catrin-2003]]"
_CATB = "[[cite:g46-bbc-catrin-2003]]"


def c(*k):
    return "[[cite:" + ",".join(_K + x for x in k) + "]]"


P_EN = [
    "Richard Monnington and Catherine Scudamore: the two names belong to the families that took in the daughters of Owain Glyndŵr, Prince of Wales. Owain’s daughter Margaret married Sir Richard Monnington of Monnington in Herefordshire, and his daughter Alys married Sir John Scudamore of Kentchurch, just over the border on the river Monnow. A century later the two families were joined again, when a Catherine Scudamore married a Richard Monnington, and the old pedigrees record two such marriages." + c("ogs", "marshall"),
    "Those same Herefordshire homes are where Owain’s story ends. After 1412 the man who had been crowned Prince of Wales, held parliaments at Machynlleth and Harlech and treated with the King of France disappears from the records. He was never captured, and he never asked for a pardon. The tradition of his own descendants is that he spent his last years in the care of his daughters, and that he lies at Monnington Straddel in the Golden Valley." + c("dwbo", "dwbs"),
    "!! gd-kentchurch-1824",
    "|| The question | Who were Richard Monnington and Catherine Scudamore?",
    "|| The short answer | Sir Richard Monnington married Margaret, Owain Glyndŵr’s daughter; Sir John Scudamore of Kentchurch married her sister Alys; in the sixteenth century two Katherine Scudamores, of Holme Lacy and of Kentchurch, married two Richard Moningtons, of Sarnesfield and of Shobdon",
    "|| Owain’s daughters | Isabel, Alys, Janet, Margaret, Catrin and Gwenllian",
    "|| Owain’s last years | Not heard of after 1412; by tradition with his daughters at Kentchurch and Monnington; died about 1415 or 1416",
    "|| His grave | By the Scudamore family tradition, Monnington Straddel in the Golden Valley, Herefordshire",
    "|| How we know | Recorded: the heralds’ pedigrees of Herefordshire, the royal records of 1415, 1416 and 1421, and the traditions kept by the Scudamore family",
    "## Who Were Owain Glyndŵr’s Daughters?",
    "Owain ap Gruffydd, lord of Glyndyfrdwy and Cynllaith, married Margaret, daughter of David Hanmer of Maelor, probably in 1383. They had six sons and several daughters, and they brought them up at Sycharth, the court on the Cynllaith that the poet Iolo Goch praised for its open doors, its fishponds and its welcome." + c("dwbo"),
    "!! place-sycharth",
    "The sons were swept into their father’s war. Gruffudd was taken prisoner and held in the Tower of London, and of the six only Maredudd is known to have outlived his father. Of the daughters more is known. A. G. Bradley, writing in 1901, set out their names from the old pedigrees. The eldest, Isabel, married a Welshman, Adda ab Iorwerth Ddu. Three of her sisters were married into Herefordshire: Alys to Sir John Scudamore of Kentchurch, Janet to John Croft of Croft Castle, and the youngest, Margaret, named after her mother, to a gentleman of the Monnington family. Catrin married Sir Edmund Mortimer." + c("dwbo", "bradfam", "bradlast"),
    "The pedigrees do not always agree on the details. Bradley calls Alys ‘Elizabeth’ and Margaret’s husband ‘Roger’, while the Dictionary of Welsh Biography names Alice Scudamore and the Owain Glyndŵr Society names Sir Richard Monnington. One more daughter is known through poetry: Gwenllian, wife of Philip ap Rhys of Cenarth, to whom the great poet Lewys Glyn Cothi addressed his verse." + c("bradfam", "dwbo", "ogs", "bradlast"),
    "These were marriages made by a great Welsh lord of the March. The Hanmers on Owain’s wife’s side were a family of the border, and Herefordshire lay close to Owain’s own world. Three of his daughters were married before the war began in 1400, and so the Herefordshire houses that later sheltered him were the houses of his own sons-in-law." + c("bradfam"),
    "## Catrin and Edmund Mortimer",
    "The most famous of the daughters was Catrin. In 1402 Owain’s men took Sir Edmund Mortimer prisoner at the battle of Bryn Glas. When Henry IV refused to ransom him, Mortimer joined Owain, and about the end of November 1402 he married Catrin. The monk of Evesham wrote that the wedding was celebrated with the greatest solemnity. The alliance bound one of the greatest families of the March to the cause of Wales." + _CAT,
    "!! place-harlech",
    "From 1404 Owain’s wife and family lived at Harlech, in the castle he had taken, and Catrin was there with her husband and children. Mortimer died during the long siege of 1408 and 1409. When Harlech fell in 1409, Catrin, her children and her mother were taken to London. Her children died in London, Catrin followed them in 1413, and they were buried at St Swithin’s church in the City of London, the only known resting place of any of Owain’s family. In 2001 a sculpture of Gelligaer bluestone was raised to her where St Swithin’s churchyard had been." + _CAT,
    "-> person-catrin-glyndwr.html | Catrin Glyndŵr",
    "## Alys and the Scudamores of Kentchurch",
    "Kentchurch stands in a wooded hollow on the English bank of the Monnow. Across the narrow valley, on the Welsh side, is Grosmont, where Owain’s forces fought Prince Henry’s men in 1405. Behind the court a deer park climbs the steep slopes of Garway Hill, among oaks and yews of great age." + c("bradlast"),
    "!! gd-kentchurch",
    "The Scudamores were an old Herefordshire family who grew into two great branches, of Kentchurch and of Holme Lacy, and for a time the Kentchurch branch was closely bound up with the affairs of Wales. Sir John Scudamore, who married Alys, began the war in the king’s service: in 1403 he held Carreg Cennen castle for Henry IV against Owain’s attacks. Yet his kinsman Philip Scudamore of Troy fought for Owain and died for him." + c("dwbs"),
    "Alys made Kentchurch her home. A tower of the house still bears Owain’s name, and the tradition at Kentchurch is that he spent his last days there, with a horse kept saddled beneath his window in case he had to leave at speed. Bradley, who knew the house, wrote that the tower was still cherished as the lodging of the old prince." + c("ogs", "bradlast"),
    "Kentchurch also keeps an oil portrait of an old man, which the Scudamore family hold to be Siôn Cent, the poet who was close to them. Some have seen Owain himself in the same face. The painting ties the house to the poetry of fifteenth-century Wales." + c("ogs"),
    "After Owain’s death, Alys did not forget her father’s lands. A few years after his death, when Parliament softened towards his heirs, Alice Scudamore made a claim to recover Glyndyfrdwy and Sycharth from the Earl of Somerset, to whom they had been granted." + c("bradlast"),
    "-> person-sion-cent.html | Siôn Cent",
    "## Margaret and Sir Richard Monnington",
    "The Monningtons took their name from Monnington on Wye, a village on the river Wye west of Hereford. By the time of Owain’s war they held land across the west of the county. One Hugh Monington married the heir of Sir John Lawton of Lawton’s Hope, in the parish of Canon Pyon; his son Hugh married a daughter and coheir of Sir Nicholas Sarnesfield, a Knight of the Garter, and so brought Sarnesfield to the family. That younger Hugh died in 1424 or 1425." + c("marshall"),
    "Owain’s youngest daughter, Margaret, married Sir Richard Monnington, owner of Lawton’s Hope and Sarnesfield. One Herefordshire pedigree, printed in The Genealogist, joins Sir Richard to a second of Owain’s daughters as well, Janet, whose story comes next. In the pedigrees the Monnington family was twice joined to Owain’s house." + c("ogs", "marshall"),
    "That matters for the story of Owain’s last years. The Dictionary of Welsh Biography says that Owain spent his last days, it is believed, at Monnington, ‘a secluded spot in Herefordshire’. The historian Thomas Carte, in the eighteenth century, wrote that Owain came down into Herefordshire disguised as a shepherd and found refuge in his daughter’s house at Monnington." + c("dwbo", "bradlast"),
    "-> person-owain-glyndwr.html | Owain Glyndŵr",
    "## Janet and the Crofts of Croft Castle",
    "A third daughter, Janet, married John Croft of Croft Castle, near Leominster in the north of the county. So Owain’s daughters held a chain of Herefordshire houses: Croft in the north, Lawton’s Hope and Sarnesfield in the middle of the county, and Kentchurch and Monnington Straddel in the south-west, close to the Welsh border." + c("bradfam", "ogs", "marshall"),
    "The Owain Glyndŵr Society points out that Lawton’s Hope lies on the way between Croft Castle and Kentchurch, and suggests that Owain may have died there while travelling between the homes of his daughters. After John Croft’s death, by the pedigree in The Genealogist, Janet became the second wife of Sir Richard Monington, and later married Sir John Upton, so that she too became a lady of the Monnington family." + c("ogs", "marshall"),
    "## Who Was Catherine Scudamore?",
    "Readers often search for Richard Monnington and Catherine Scudamore together, and the heralds’ records show why. In 1569 the herald Robert Cooke rode through Herefordshire recording the pedigrees of its gentry, and his pedigree of Monington of Sarnesfield names her. Richard Monington of Sarnesfield married ‘Katherin, doughter to John Skidmor’ of Holme Lacy, Skidmor being the old spelling of Scudamore." + c("visit"),
    "This Richard was the son of Thomas Monington of Sarnesfield, who died on 17 January 1551. Richard was forty at the inquest on his father’s lands that year, so he was born about 1511, and in 1552 he was lord of the manor of Bridge Sollers. He and Katherine had four sons, Thomas, John, Richard and William, and three daughters, Anne, Sybill and Margery. Their son Thomas carried on the line at Sarnesfield." + c("visit", "marshall"),
    "There was a second Catherine Scudamore too. Richard Monington of Shobdon, younger brother of Thomas of Sarnesfield and so uncle of the first Richard, married Katherine, daughter of James Scudamore of Kentchurch. Kentchurch was the house of Alys, Owain’s daughter. So in the sixteenth century a Katherine Scudamore married a Richard Monington twice over, once from each branch of the Scudamores." + c("marshall"),
    "The families that had taken in Owain’s daughters stayed close for generations. Both lived in the west of Herefordshire, on the edge of Wales, and the same names, Richard among the Moningtons and John and James among the Scudamores, ran down their lines. When readers find a Richard Monnington married to a Catherine Scudamore, they are finding the families of Owain’s daughters joined once more.",
    "## What Happened to Owain Glyndŵr After 1412?",
    "By 1409 Owain had lost Aberystwyth and Harlech, and with them his wife, his daughter Catrin and her children. He fought on from the mountains. The last great event of his campaign came in 1412, when his men captured his old enemy Dafydd Gam and released him only when a large ransom had been paid. After that the records fall silent." + c("dwbo", "ogs"),
    "Owain was not forgotten by his enemies. In 1415 Henry V, preparing for his war in France, sent Sir Gilbert Talbot of Grafton to offer Owain a pardon. Nothing came of it. In February 1416 the king renewed the offer, and this time one of the envoys was Owain’s own son, Maredudd. The old prince neither asked for a pardon nor accepted one. In 1421 Maredudd himself was pardoned." + c("bradlast"),
    "!! trea-seal-glyndwr",
    "A chronicler of the time, Adam of Usk, wrote that Owain died in 1415 after four years in hiding, and that his followers buried him by night. Later writers gave the day: Thomas Pennant wrote that he died on 20 September 1415, the eve of St Matthew. The Dictionary of Welsh Biography holds that he lived on until 1416. Either way, the prince of the Cymry (the Welsh) died a free man, never taken by the king." + c("ogs", "dwbo"),
    "Where did he spend those last years? Bradley thought the answer plain: the most generally accepted tradition pictures him at the home of one of his married daughters in Herefordshire, and Monnington and Kentchurch both claim the honour. They lie close together, and he may well have stayed at both. A manuscript of 1513 adds that he died on the top of Lawton’s Hope hill, between Leominster and Hereford; Lawton’s Hope was Monnington land." + c("bradlast", "ogs", "marshall"),
    "## Monnington Straddel: Owain’s Grave?",
    "Monnington Straddel is a farm and a mound in the Golden Valley, in the parish of Vowchurch, about seven miles from Kentchurch. It was a Scudamore estate. The Dictionary of Welsh Biography, writing of the Scudamore family, calls the tradition that Owain died at Monnington Straddel a strong one, perhaps the most credible of all those about his later years." + c("dwbs", "ogs"),
    "!! gd-straddel",
    "For centuries the Scudamores kept that tradition in the family. John Scudamore of Kentchurch, a direct descendant of Sir John Scudamore, told Adrien Jones, president of the Owain Glyndŵr Society, that the family tradition was that Owain spent his final days in the Golden Valley and was buried at Monnington Straddel." + c("ogs"),
    "The mound at Monnington Straddel, near Monnington Court, is a motte, an earthen castle mound, and it is a scheduled monument. In 2000 a geophysical survey of the motte found the outline of a rectangular stone building, about 10 metres by 6, beneath the surface." + c("he", "ogs"),
    "There is a second Monnington in the story. Monnington on Wye, nine miles away by road, also claims Owain’s grave, and Pennant wrote that he was buried in its churchyard. The two Monningtons have long been confused in the records." + c("ogs"),
    "The fullest modern study of the question is Gruffydd Aled Williams’s The Last Days of Owain Glyndŵr (2017), which weighs every place named for Owain’s death and burial against the manuscripts and the ground, Herefordshire places among them. No grave has ever been opened and shown to the world, and that too is part of Owain’s story. The men and women who loved him kept his resting place safe from the king." + c("gaw"),
    "## Owain’s Family After Him",
    "Owain left no prince to follow him, but his blood ran on through his daughters. The Scudamores kept Alys’s house at Kentchurch for centuries, and when Bradley wrote in 1901 the court still belonged to the family. Gwenllian’s family at Cenarth kept his memory in Wales, and Lewys Glyn Cothi reminded them of it in verse: ‘Your father was a potent prince, all Wales was in his council.’" + c("bradfam", "bradlast"),
    "The Moningtons stayed at Sarnesfield until the male line ended with Edward Monington in 1741. Through all those generations the Herefordshire families into which Owain’s daughters married remembered whose blood they carried, and the Scudamores kept the memory of the old prince who came to them at the end of his days." + c("marshall"),
    "## The Daughters Who Kept Owain Safe",
    "The story of Richard Monnington and Catherine Scudamore is, in the end, the story of Owain Glyndŵr’s daughters. Catrin shared her father’s fate and died a prisoner in London. Alys at Kentchurch and Margaret at Monnington gave him what no king could take from him: a home, a family and a hidden grave. Six hundred years later the names in the heralds’ books, a Katherine Scudamore married to a Richard Monington, still show how close those families stayed, and the Golden Valley still keeps the tradition that the last native Prince of Wales lies among his own people.",
    "## Further Reading",
    "The Dictionary of Welsh Biography has the life of Owain Glyndŵr and the history of the Scudamore family, both by Professor T. Jones Pierce. A. G. Bradley’s Owen Glyndwr and the Last Struggle for Welsh Independence (1901) is free on the Internet Archive and tells the family and the last years in full. The Owain Glyndŵr Society’s pages gather the Herefordshire traditions. For Catherine Scudamore and the Moningtons, see Robert Cooke’s Visitation of Herefordshire of 1569, edited by F. W. Weaver, and the Sarnesfield pedigree in The Genealogist. Gruffydd Aled Williams’s The Last Days of Owain Glyndŵr (2017) is the fullest modern study.",
]

P_CY = [
    "Richard Monnington a Catherine Scudamore: mae’r ddau enw’n perthyn i’r teuluoedd a gymerodd ferched Owain Glyndŵr, Tywysog Cymru, atynt. Priododd Marged, merch Owain, â Syr Richard Monnington o Monnington yn swydd Henffordd, a phriododd ei ferch Alis â Syr John Scudamore o Lan-gain, dros y ffin ar afon Mynwy. Ganrif yn ddiweddarach unwyd y ddau deulu eto, pan briododd Catherine Scudamore â Richard Monnington, ac mae’r hen achau’n cofnodi dwy briodas o’r fath." + c("ogs", "marshall"),
    "Yn yr un cartrefi hynny yn swydd Henffordd y daw hanes Owain i ben. Wedi 1412 mae’r gŵr a goronwyd yn Dywysog Cymru, a gynhaliodd seneddau ym Machynlleth a Harlech ac a drafododd â Brenin Ffrainc, yn diflannu o’r cofnodion. Ni ddaliwyd ef byth, ac ni ofynnodd am bardwn erioed. Traddodiad ei ddisgynyddion ei hun yw iddo dreulio’i flynyddoedd olaf yng ngofal ei ferched, a’i fod yn gorwedd ym Monnington Straddel yn y Dyffryn Aur." + c("dwbo", "dwbs"),
    "!! gd-kentchurch-1824",
    "|| Y cwestiwn | Pwy oedd Richard Monnington a Catherine Scudamore?",
    "|| Yr ateb byr | Priododd Syr Richard Monnington â Marged, merch Owain Glyndŵr; priododd Syr John Scudamore o Lan-gain â’i chwaer Alis; yn yr unfed ganrif ar bymtheg priododd dwy Katherine Scudamore, o Holme Lacy ac o Lan-gain, â dau Richard Monington, o Sarnesfield ac o Shobdon",
    "|| Merched Owain | Isabel, Alis, Janet, Marged, Catrin a Gwenllian",
    "|| Blynyddoedd olaf Owain | Ni chlywir amdano wedi 1412; yn ôl traddodiad gyda’i ferched yn Llan-gain a Monnington; bu farw tua 1415 neu 1416",
    "|| Ei fedd | Yn ôl traddodiad teulu’r Scudamores, Monnington Straddel yn y Dyffryn Aur, swydd Henffordd",
    "|| Sut y gwyddom | Wedi’i gofnodi: achau herodron swydd Henffordd, cofnodion brenhinol 1415, 1416 a 1421, a’r traddodiadau a gadwodd teulu’r Scudamores",
    "## Pwy Oedd Merched Owain Glyndŵr?",
    "Priododd Owain ap Gruffudd, arglwydd Glyndyfrdwy a Chynllaith, â Marged, merch Dafydd Hanmer o Faelor, yn 1383 yn ôl pob tebyg. Bu iddynt chwe mab a sawl merch, a’u magu yn Sycharth, y llys ar Gynllaith a ganmolodd y bardd Iolo Goch am ei ddrysau agored, ei byllau pysgod a’i groeso." + c("dwbo"),
    "!! place-sycharth",
    "Sgubwyd y meibion i ryfel eu tad. Daliwyd Gruffudd yn garcharor a’i gadw yn Nhŵr Llundain, ac o’r chwech dim ond Maredudd y gwyddys iddo oroesi ei dad. Mae mwy yn hysbys am y merched. Gosododd A. G. Bradley, yn ysgrifennu yn 1901, eu henwau o’r hen achau. Priododd yr hynaf, Isabel, â Chymro, Adda ab Iorwerth Ddu. Priodwyd tair o’i chwiorydd i swydd Henffordd: Alis â Syr John Scudamore o Lan-gain, Janet â John Croft o Gastell Croft, a’r ieuengaf, Marged, a enwyd ar ôl ei mam, â bonheddwr o deulu Monnington. Priododd Catrin â Syr Edmund Mortimer." + c("dwbo", "bradfam", "bradlast"),
    "Nid yw’r achau bob amser yn cytuno ar y manylion. Mae Bradley yn galw Alis yn ‘Elizabeth’ a gŵr Marged yn ‘Roger’, tra bo’r Bywgraffiadur Cymreig yn enwi Alis Scudamore a Chymdeithas Owain Glyndŵr yn enwi Syr Richard Monnington. Mae un ferch arall yn hysbys drwy farddoniaeth: Gwenllian, gwraig Phylip ap Rhys o Genarth, y canodd y prifardd Lewys Glyn Cothi iddi." + c("bradfam", "dwbo", "ogs", "bradlast"),
    "Priodasau a wnaed gan un o arglwyddi mawr Cymreig y Mers oedd y rhain. Teulu o’r ffin oedd yr Hanmeriaid ar ochr gwraig Owain, ac roedd swydd Henffordd yn agos at fyd Owain ei hun. Roedd tair o’i ferched yn briod cyn i’r rhyfel ddechrau yn 1400, ac felly tai ei feibion-yng-nghyfraith ei hun oedd y tai yn swydd Henffordd a roddodd loches iddo wedyn." + c("bradfam"),
    "## Catrin ac Edmund Mortimer",
    "Yr enwocaf o’r merched oedd Catrin. Yn 1402 daliodd gwŷr Owain Syr Edmund Mortimer yn garcharor ym mrwydr Bryn Glas. Pan wrthododd Harri IV ei bridwerthu, ymunodd Mortimer ag Owain, a thua diwedd Tachwedd 1402 priododd Gatrin. Ysgrifennodd mynach Evesham i’r briodas gael ei dathlu â’r rhwysg mwyaf. Clymodd y gynghrair un o deuluoedd mwyaf y Mers wrth achos Cymru." + _CAT,
    "!! place-harlech",
    "O 1404 roedd gwraig a theulu Owain yn byw yn Harlech, yn y castell a enillodd, ac roedd Catrin yno gyda’i gŵr a’i phlant. Bu farw Mortimer yn ystod gwarchae hir 1408 a 1409. Pan syrthiodd Harlech yn 1409, cludwyd Catrin, ei phlant a’i mam i Lundain. Bu farw ei phlant yn Llundain, dilynodd Catrin hwy yn 1413, a’u claddwyd yn eglwys San Swithin yn Ninas Llundain, yr unig fan claddu hysbys i un o deulu Owain. Yn 2001 codwyd cerflun o garreg las Gelligaer iddi lle bu mynwent San Swithin." + _CAT,
    "-> person-catrin-glyndwr.html | Catrin Glyndŵr",
    "## Alis a Scudamores Llan-gain",
    "Saif Llan-gain mewn pant coediog ar lan Seisnig afon Mynwy. Dros y dyffryn cul, ar yr ochr Gymreig, mae’r Grysmwnt, lle ymladdodd lluoedd Owain yn erbyn gwŷr y Tywysog Harri yn 1405. Y tu ôl i’r llys mae parc ceirw’n dringo llethrau serth Bryn Garway, ymhlith derw ac ywen hen iawn." + c("bradlast"),
    "!! gd-kentchurch",
    "Hen deulu o swydd Henffordd oedd y Scudamores a dyfodd yn ddwy gangen fawr, Llan-gain a Holme Lacy, ac am gyfnod roedd cangen Llan-gain ynghlwm yn agos wrth faterion Cymru. Dechreuodd Syr John Scudamore, a briododd Alis, y rhyfel yng ngwasanaeth y brenin: yn 1403 daliodd gastell Carreg Cennen dros Harri IV yn erbyn ymosodiadau Owain. Eto ymladdodd ei berthynas Philip Scudamore o Troy dros Owain a marw drosto." + c("dwbs"),
    "Gwnaeth Alis Lan-gain yn gartref iddi. Mae tŵr o’r tŷ’n dal i ddwyn enw Owain, a’r traddodiad yn Llan-gain yw iddo dreulio’i ddyddiau olaf yno, gyda cheffyl wedi’i gyfrwyo dan ei ffenest rhag ofn y byddai’n rhaid iddo ffoi ar frys. Ysgrifennodd Bradley, a oedd yn adnabod y tŷ, fod y tŵr yn dal i gael ei goleddu fel llety’r hen dywysog." + c("ogs", "bradlast"),
    "Mae Llan-gain hefyd yn cadw portread olew o hen ŵr, a gred teulu’r Scudamores mai Siôn Cent ydyw, y bardd a fu’n agos atynt. Mae rhai wedi gweld Owain ei hun yn yr un wyneb. Mae’r llun yn clymu’r tŷ wrth farddoniaeth Cymru’r bymthegfed ganrif." + c("ogs"),
    "Wedi marw Owain, nid anghofiodd Alis diroedd ei thad. Ychydig flynyddoedd wedi’i farw, pan feddalodd y senedd tuag at ei etifeddion, hawliodd Alis Scudamore Glyndyfrdwy a Sycharth yn ôl gan Iarll Somerset, y rhoddwyd hwy iddo." + c("bradlast"),
    "-> person-sion-cent.html | Siôn Cent",
    "## Marged a Syr Richard Monnington",
    "Cymerodd y Monningtons eu henw o Monnington ar Wy, pentref ar afon Gwy i’r gorllewin o Henffordd. Erbyn rhyfel Owain daliai’r teulu dir ar draws gorllewin y sir. Priododd un Hugh Monington ag aeres Syr John Lawton o Lawton’s Hope, ym mhlwyf Canon Pyon; priododd ei fab Hugh ferch a chyd-aeres Syr Nicholas Sarnesfield, Marchog y Gardas, a dod â Sarnesfield i’r teulu felly. Bu farw’r Hugh iau hwnnw yn 1424 neu 1425." + c("marshall"),
    "Priododd merch ieuengaf Owain, Marged, â Syr Richard Monnington, perchennog Lawton’s Hope a Sarnesfield. Mae un o achau swydd Henffordd, a argraffwyd yn The Genealogist, yn clymu Syr Richard wrth ail un o ferched Owain hefyd, Janet, y daw ei hanes nesaf. Yn yr achau unwyd teulu Monnington ddwywaith â thŷ Owain." + c("ogs", "marshall"),
    "Mae hynny’n bwysig i hanes blynyddoedd olaf Owain. Dywed y Bywgraffiadur Cymreig i Owain dreulio’i ddyddiau olaf, credir, ym Monnington, ‘man diarffordd yn swydd Henffordd’. Ysgrifennodd yr hanesydd Thomas Carte, yn y ddeunawfed ganrif, i Owain ddod i lawr i swydd Henffordd yng ngwisg bugail a chael lloches yn nhŷ ei ferch ym Monnington." + c("dwbo", "bradlast"),
    "-> person-owain-glyndwr.html | Owain Glyndŵr",
    "## Janet a Chroftiaid Castell Croft",
    "Priododd trydedd ferch, Janet, â John Croft o Gastell Croft, ger Llanllieni yng ngogledd y sir. Felly daliai merched Owain gadwyn o dai yn swydd Henffordd: Croft yn y gogledd, Lawton’s Hope a Sarnesfield yng nghanol y sir, a Llan-gain a Monnington Straddel yn y de-orllewin, yn agos at ffin Cymru." + c("bradfam", "ogs", "marshall"),
    "Mae Cymdeithas Owain Glyndŵr yn nodi bod Lawton’s Hope ar y ffordd rhwng Castell Croft a Llan-gain, ac yn awgrymu y gallai Owain fod wedi marw yno wrth deithio rhwng cartrefi ei ferched. Wedi marw John Croft, yn ôl yr ach yn The Genealogist, daeth Janet yn ail wraig i Syr Richard Monington, a phriododd wedyn â Syr John Upton, fel y daeth hithau’n un o wragedd teulu Monnington." + c("ogs", "marshall"),
    "## Pwy Oedd Catherine Scudamore?",
    "Mae darllenwyr yn aml yn chwilio am Richard Monnington a Catherine Scudamore gyda’i gilydd, ac mae cofnodion yr herodron yn dangos pam. Yn 1569 marchogodd yr herodr Robert Cooke drwy swydd Henffordd yn cofnodi achau ei bonedd, ac mae ei ach o Monington o Sarnesfield yn ei henwi. Priododd Richard Monington o Sarnesfield ‘Katherin, doughter to John Skidmor’ o Holme Lacy, a Skidmor yw’r hen sillafiad ar Scudamore." + c("visit"),
    "Mab Thomas Monington o Sarnesfield oedd y Richard hwn, a fu farw ar 17 Ionawr 1551. Roedd Richard yn ddeugain oed adeg y cwest ar diroedd ei dad y flwyddyn honno, felly fe’i ganed tua 1511, ac yn 1552 roedd yn arglwydd maenor Bridge Sollers. Bu i Richard a Katherine bedwar mab, Thomas, John, Richard a William, a thair merch, Anne, Sybill a Margery. Eu mab Thomas a gariodd y llinach ymlaen yn Sarnesfield." + c("visit", "marshall"),
    "Roedd ail Catherine Scudamore hefyd. Priododd Richard Monington o Shobdon, brawd iau Thomas o Sarnesfield ac felly ewythr y Richard cyntaf, â Katherine, merch James Scudamore o Lan-gain. Llan-gain oedd tŷ Alis, merch Owain. Felly yn yr unfed ganrif ar bymtheg priododd Katherine Scudamore â Richard Monington ddwywaith drosodd, unwaith o bob cangen o’r Scudamores." + c("marshall"),
    "Arhosodd y teuluoedd a gymerodd ferched Owain atynt yn agos am genedlaethau. Roedd y ddau’n byw yng ngorllewin swydd Henffordd, ar gyrion Cymru, a rhedai’r un enwau, Richard ymhlith y Moningtons a John a James ymhlith y Scudamores, i lawr eu llinachau. Pan fo darllenwyr yn dod o hyd i Richard Monnington yn briod â Catherine Scudamore, maen nhw’n dod o hyd i deuluoedd merched Owain wedi’u huno unwaith eto.",
    "## Beth a Ddigwyddodd i Owain Glyndŵr Wedi 1412?",
    "Erbyn 1409 roedd Owain wedi colli Aberystwyth a Harlech, a chyda hwy ei wraig, ei ferch Catrin a’i phlant. Ymladdodd ymlaen o’r mynyddoedd. Daeth digwyddiad mawr olaf ei ymgyrch yn 1412, pan ddaliodd ei wŷr ei hen elyn Dafydd Gam a’i ryddhau dim ond wedi talu pridwerth mawr. Wedi hynny mae’r cofnodion yn tewi." + c("dwbo", "ogs"),
    "Nid anghofiodd ei elynion Owain. Yn 1415 anfonodd Harri V, wrth baratoi ar gyfer ei ryfel yn Ffrainc, Syr Gilbert Talbot o Grafton i gynnig pardwn i Owain. Ni ddaeth dim ohono. Ym mis Chwefror 1416 adnewyddodd y brenin y cynnig, a’r tro hwn un o’r cenhadon oedd mab Owain ei hun, Maredudd. Ni ofynnodd yr hen dywysog am bardwn nac ychwaith ei dderbyn. Yn 1421 cafodd Maredudd ei hun bardwn." + c("bradlast"),
    "!! trea-seal-glyndwr",
    "Ysgrifennodd croniclydd o’r cyfnod, Adda o Frynbuga, i Owain farw yn 1415 wedi pedair blynedd yn cuddio, ac i’w ddilynwyr ei gladdu liw nos. Rhoddodd awduron diweddarach y dydd: ysgrifennodd Thomas Pennant iddo farw ar 20 Medi 1415, noswyl Sant Mathew. Daliai’r Bywgraffiadur Cymreig iddo fyw hyd 1416. Y naill ffordd neu’r llall, bu farw tywysog y Cymry’n ŵr rhydd, heb ei ddal gan y brenin." + c("ogs", "dwbo"),
    "Ble treuliodd y blynyddoedd olaf hynny? Credai Bradley fod yr ateb yn amlwg: mae’r traddodiad a dderbynnir amlaf yn ei ddarlunio yng nghartref un o’i ferched priod yn swydd Henffordd, ac mae Monnington a Llan-gain ill dau’n hawlio’r anrhydedd. Maen nhw’n agos at ei gilydd, ac mae’n ddigon posib iddo aros yn y ddau. Ychwanega llawysgrif o 1513 iddo farw ar ben bryn Lawton’s Hope, rhwng Llanllieni a Henffordd; tir y Monningtons oedd Lawton’s Hope." + c("bradlast", "ogs", "marshall"),
    "## Monnington Straddel: Bedd Owain?",
    "Fferm a thwmpath yn y Dyffryn Aur yw Monnington Straddel, ym mhlwyf Vowchurch, tua saith milltir o Lan-gain. Un o ystadau’r Scudamores ydoedd. Mae’r Bywgraffiadur Cymreig, wrth ysgrifennu am deulu’r Scudamores, yn galw’r traddodiad i Owain farw ym Monnington Straddel yn un cryf, y mwyaf credadwy efallai o’r holl rai am ei flynyddoedd olaf." + c("dwbs", "ogs"),
    "!! gd-straddel",
    "Am ganrifoedd cadwodd y Scudamores y traddodiad hwnnw yn y teulu. Dywedodd John Scudamore o Lan-gain, un o ddisgynyddion uniongyrchol Syr John Scudamore, wrth Adrien Jones, llywydd Cymdeithas Owain Glyndŵr, mai traddodiad y teulu oedd i Owain dreulio’i ddyddiau olaf yn y Dyffryn Aur a’i gladdu ym Monnington Straddel." + c("ogs"),
    "Tomen yw’r twmpath ym Monnington Straddel, ger Monnington Court, sef twmpath castell o bridd, ac mae’n heneb gofrestredig. Yn 2000 cafodd arolwg geoffisegol o’r domen hyd i amlinell adeilad carreg petryal, tua 10 metr wrth 6, dan yr wyneb." + c("he", "ogs"),
    "Mae ail Monnington yn yr hanes. Mae Monnington ar Wy, naw milltir i ffwrdd ar y ffordd, hefyd yn hawlio bedd Owain, ac ysgrifennodd Pennant iddo gael ei gladdu yn ei mynwent. Cymysgwyd y ddau Monnington yn y cofnodion ers amser maith." + c("ogs"),
    "Yr astudiaeth fodern lawnaf o’r cwestiwn yw The Last Days of Owain Glyndŵr (2017) gan Gruffydd Aled Williams, sy’n pwyso pob man a enwir ar gyfer marw a chladdu Owain yn erbyn y llawysgrifau a’r tir, mannau yn swydd Henffordd yn eu plith. Ni agorwyd unrhyw fedd erioed a’i ddangos i’r byd, ac mae hynny hefyd yn rhan o hanes Owain. Cadwodd y gwŷr a’r gwragedd a’i carai ei orffwysfa’n ddiogel rhag y brenin." + c("gaw"),
    "## Teulu Owain Ar Ei Ôl",
    "Ni adawodd Owain dywysog i’w ddilyn, ond rhedodd ei waed ymlaen drwy ei ferched. Cadwodd y Scudamores dŷ Alis yn Llan-gain am ganrifoedd, a phan ysgrifennodd Bradley yn 1901 roedd y llys yn eiddo i’r teulu o hyd. Cadwodd teulu Gwenllian yng Nghenarth ei gof yng Nghymru, ac atgoffodd Lewys Glyn Cothi hwy ohono mewn cerdd: ei dad, meddai, oedd tywysog nerthol, a Chymru gyfan yn ei gyngor." + c("bradfam", "bradlast"),
    "Arhosodd y Moningtons yn Sarnesfield nes i’r llinach wrywaidd ddod i ben gydag Edward Monington yn 1741. Drwy’r holl genedlaethau hynny cofiodd teuluoedd swydd Henffordd y priododd merched Owain iddynt waed pwy a gariant, a chadwodd y Scudamores gof yr hen dywysog a ddaeth atynt ar ddiwedd ei ddyddiau." + c("marshall"),
    "## Y Merched a Gadwodd Owain yn Ddiogel",
    "Yn y pen draw, hanes merched Owain Glyndŵr yw hanes Richard Monnington a Catherine Scudamore. Rhannodd Catrin dynged ei thad a bu farw’n garcharor yn Llundain. Rhoddodd Alis yn Llan-gain a Marged ym Monnington iddo’r hyn na allai unrhyw frenin ei gymryd oddi arno: cartref, teulu a bedd cudd. Chwe chan mlynedd yn ddiweddarach mae’r enwau yn llyfrau’r herodron, Katherine Scudamore yn briod â Richard Monington, yn dal i ddangos mor agos yr arhosodd y teuluoedd hynny, ac mae’r Dyffryn Aur yn dal i gadw’r traddodiad fod Tywysog Cymru brodorol olaf yn gorwedd ymhlith ei bobl ei hun.",
    "## Darllen Pellach",
    "Mae gan y Bywgraffiadur Cymreig fuchedd Owain Glyndŵr a hanes teulu’r Scudamores, y ddau gan yr Athro T. Jones Pierce. Mae Owen Glyndwr and the Last Struggle for Welsh Independence (1901) gan A. G. Bradley am ddim ar yr Internet Archive ac yn adrodd hanes y teulu a’r blynyddoedd olaf yn llawn. Mae tudalennau Cymdeithas Owain Glyndŵr yn casglu traddodiadau swydd Henffordd. Am Catherine Scudamore a’r Moningtons, gweler Ymweliad Herodrol swydd Henffordd Robert Cooke yn 1569, wedi’i olygu gan F. W. Weaver, ac ach Sarnesfield yn The Genealogist. The Last Days of Owain Glyndŵr (2017) gan Gruffydd Aled Williams yw’r astudiaeth fodern lawnaf.",
]

STORY = dict(id="glyndwrs-daughters", era="medieval", art="castle", mins=12, figs=FIGS,
  people=["owain-glyndwr", "catrin-glyndwr", "sion-cent"],
  places=["sycharth", "harlech", "carregcennen"],
  links=[("person-owain-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"),
         ("person-catrin-glyndwr.html", "Catrin Glyndŵr", "Catrin Glyndŵr"), ("person-margaret-hanmer.html", "Margaret Hanmer, their mother", "Marged Hanmer, eu mam"), ("person-edmund-mortimer.html", "Edmund Mortimer", "Edmund Mortimer"),
         ("person-sion-cent.html", "Siôn Cent", "Siôn Cent"),
         ("place-sycharth.html", "Sycharth", "Sycharth"),
         ("place-harlech.html", "Harlech Castle", "Castell Harlech"),
         ("story-glyndwr-war.html", "Owain Glyndŵr’s War", "Rhyfel Owain Glyndŵr"),
         ("story-pennal-letter.html", "The Pennal Letter", "Llythyr Pennal")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Richard Monnington and Catherine Scudamore: the Herefordshire families of Owain Glyndŵr’s daughters. Margaret married Sir Richard Monnington, Alys married Sir John Scudamore of Kentchurch, two Katherine Scudamores later married Richard Moningtons, and family tradition says Owain spent his last years with his daughters and lies at Monnington Straddel.",
  sumCy="Richard Monnington a Catherine Scudamore: teuluoedd merched Owain Glyndŵr yn swydd Henffordd. Priododd Marged â Syr Richard Monnington, Alis â Syr John Scudamore o Lan-gain, priododd dwy Katherine Scudamore â dau Richard Monington wedyn, a thraddodiad y teulu yw i Owain dreulio’i flynyddoedd olaf gyda’i ferched a’i fod yn gorwedd ym Monnington Straddel.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "glyndwrs-daughters": dict(cy_slug="merched-glyndwr", picture="c:Neale(1827) p4.068 - Kentchurch Park, Herefordshire.jpg",
        related=["glyndwr-war", "pennal-letter", "when-did-wales-become-a-country"],
        subjects=["kings", "war"], dwb=[],
        refs=[(_W, "Dictionary of Welsh Biography", "Owain Glyndŵr; the Scudamore family (T. Jones Pierce)", "National Library of Wales",
               "Owain’s family and last days at Monnington; the Scudamores of Kentchurch and the Monnington Straddel tradition.",
               "Teulu Owain a’i ddyddiau olaf ym Monnington; Scudamores Llan-gain a thraddodiad Monnington Straddel.", _DWB_O),
              (_B, "A. G. Bradley", "Owen Glyndwr and the Last Struggle for Welsh Independence", "G. P. Putnam’s Sons, New York and London, 1901",
               "Owain’s daughters and their marriages, and the traditions of his last years at Kentchurch and Monnington.",
               "Merched Owain a’u priodasau, a thraddodiadau ei flynyddoedd olaf yn Llan-gain a Monnington.", "https://archive.org/details/owenglyndwrlasts00brad"),
              (_W, "Owain Glyndŵr Society", "Final days of Owain Glyndŵr", "online",
               "The Herefordshire traditions: Kentchurch, Monnington Straddel, Monnington on Wye and Lawton’s Hope.",
               "Traddodiadau swydd Henffordd: Llan-gain, Monnington Straddel, Monnington ar Wy a Lawton’s Hope.", _OGS),
              (_B, "F. W. Weaver (ed.)", "The Visitation of Herefordshire made by Robert Cooke, Clarencieux, in 1569", "privately printed, Exeter, 1886",
               "The pedigree of Monington of Sarnesfield, with Richard Monington’s marriage to Katherine Scudamore of Holme Lacy.",
               "Ach Monington o Sarnesfield, gyda phriodas Richard Monington â Katherine Scudamore o Holme Lacy.", _VIS),
              (_B, "G. W. M[arshall]", "Monumental inscriptions at Sarnesfield, co. Hereford", "The Genealogist, new series, vol. XII, George Bell & Sons, London",
               "The Monington family of Sarnesfield and Lawton’s Hope, its Scudamore marriages and its link to Owain’s daughter Janet.",
               "Teulu Monington o Sarnesfield a Lawton’s Hope, ei briodasau â’r Scudamores a’i gyswllt â Janet, merch Owain.", _GEN),
              (_B, "Gruffydd Aled Williams", "The Last Days of Owain Glyndŵr", "Y Lolfa, Talybont, 2017",
               "The fullest modern study of where Owain spent his last days and where he may lie.",
               "Yr astudiaeth fodern lawnaf o ble treuliodd Owain ei ddyddiau olaf a ble y gallai orwedd.", "https://www.ylolfa.com/"),
              (_W, "Historic England", "Monnington Straddle Motte, list entry 1005325", "National Heritage List for England",
               "The scheduled castle mound at Monnington Straddel, Vowchurch.", "Y domen gastell gofrestredig ym Monnington Straddel, Vowchurch.", _HE)]),
}
