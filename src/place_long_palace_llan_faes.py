"""Llan-faes, the royal court, port and trading town of the commote of Dindaethwy in Anglesey: the ten-minute page
(Ifan, 6 and 7 December 2026: "All the homes and palaces of the Kings and princes need pages", "Add the royal palaces").
Same format as src/place_long_palace_llys_nefyn.py; the place id is "llan-faes", so the page is place-llan-faes.html.

New sources, prefix lfs-, each opened and read on 7 December 2026: Lancaster University Archaeological Unit, Henllys Hall,
Beaumaris, Anglesey: Assessment Report (April 2001), the Oxford Archaeology library copy (sections 3.2.4–3.2.21 and
4.1.1–4.1.6, which sum up the Gwynedd Archaeological Trust's magnetometer surveys and trial trenches of 1991–1997, the
coin study and David Longley's 1998 work); J. E. Lloyd, A History of Wales (1911), vol. I pp. 231–232 and vol. II
pp. 686–690 and 763–764, the Internet Archive text; Brut y Tywysogion, ed. Williams ab Ithel (1860), s.a. 818, 1237 and
1282, Internet Archive text; Samuel Lewis, A Topographical Dictionary of Wales (1833), 'Llanvaes', British History Online.
Older keys reused after reading their notes: g05-gat-llanfaes (GAT historic landscape, Llanfaes), g05-monwales-llanfaes
(Monastic Wales), g05-dwb-joan and g05-dwb-eleanor (Dictionary of Welsh Biography), bm-pennant-llanfaes (Pennant),
nfy-lloyd-llys (how a llys worked).
Left out for want of a source that could be opened here: the GAT excavation reports themselves (Johnstone 2000, Longley
1998; the Heneb site and the Wayback copies would not load), Coflein (refused the fetch), and the 1294 survey of Llan-faes
printed in Seebohm's Tribal System (not read).
House rules (EDITORIAL.md): proud of the princes of Gwynedd and of Siwan and Eleanor; the Cymry, Cymraeg; English place
names on English pages; miles, not km; evidence labels only "early chronicle", "archaeology", "recorded".
"""
from person_long_common import src

LONG, CITES = {}, {}

_LUAU_T = "Henllys Hall, Beaumaris, Anglesey: Assessment Report"
_LUAU_BY = ("Lancaster University Archaeological Unit, April 2001 (for John Moore and Partners); Oxford Archaeology library",
            "Uned Archaeoleg Prifysgol Caerhirfryn, Ebrill 2001 (ar gyfer John Moore and Partners); llyfrgell Oxford Archaeology")
_LUAU_URL = "https://eprints.oxfordarchaeology.com/6598/1/completereport.pdf"


def _u(key, sec, note_en, note_cy):
    CITES[key] = src("LUAU, Henllys Hall, 2001", "LUAU, Henllys Hall, 2001", f"{_LUAU_T}, {sec}", _LUAU_BY[0], _LUAU_BY[1],
                     note_en, note_cy, url=_LUAU_URL)


_u("lfs-luau-llys", "sections 3.2.5–3.2.7 and 4.1.1–4.1.4",
   "In the 12th and 13th centuries Gwynedd was divided into commotes, six of them in Anglesey, each made of trefi; by the "
   "lawbooks two trefi in every commote were kept for the king, a summer pasture and the maerdref, where the royal demesne "
   "lay with the hamlets of the bond tenants who worked it; close by was the llys, the royal court, where renders and dues "
   "from the whole commote were gathered and where the prince and his following stayed on their rounds. At Llan-faes the "
   "tenants' duty to do farm work, a mark of the bond men of a maerdref, shows a royal estate; the name Henllys, 'former "
   "llys', first recorded in 1584 ('William Hampton of Henllys'), and a document of 1305 naming 'the court of Llan-faes' and "
   "3.5 acres of meadow 'under the court of Llan-faes' point the same way. Henllys Hall stands on a commanding ridge over St "
   "Catherine's Church and the Menai Strait; David Longley traced an old road from it almost all the way to Rhosyr, the llys "
   "of the commote of Menai. The lawbooks give a court of as many as ten buildings, hall, chamber, kitchen, stable and "
   "granary among them; at Rhosyr a timber hall 15 m by 9 m stood with a stone chamber block inside a perimeter wall. In the "
   "cellar of Henllys Hall is an old stone doorway, medieval or a little later, and a plaque in the porch reads 'William "
   "Hampton Hampton 1460'; the hall was rebuilt in 1852.",
   "Yn y 12fed a’r 13eg ganrif rhannwyd Gwynedd yn gymydau, chwech ohonynt ym Môn, pob un o drefi; yn ôl y llyfrau cyfraith "
   "cedwid dwy dref ym mhob cwmwd i’r brenin, hafod a’r faerdref, lle gorweddai’r tir demên gyda phentrefi’r taeogion a’i "
   "gweithiai; gerllaw roedd y llys, lle casglid treth a dyled y cwmwd cyfan a lle’r arhosai’r tywysog a’i osgordd ar eu "
   "cylch. Yn Llan-faes mae dyletswydd y tenantiaid i wneud gwaith fferm, nod taeogion maerdref, yn dangos stad frenhinol; "
   "mae’r enw Henllys, a gofnodir gyntaf yn 1584 (‘William Hampton of Henllys’), a dogfen o 1305 sy’n enwi ‘llys Llan-faes’ "
   "a 3.5 erw o weirglodd ‘dan lys Llan-faes’, yn pwyntio’r un ffordd. Saif Henllys ar gefnen amlwg uwchben eglwys Santes "
   "Catrin a’r Fenai; olrheiniodd David Longley hen ffordd ohoni bron yr holl ffordd i Rosyr, llys cwmwd Menai. Rhydd y "
   "llyfrau cyfraith hyd at ddeg adeilad i lys, yn eu plith neuadd, ystafell, cegin, stabl ac ysgubor; yn Rhosyr safai "
   "neuadd bren 15 m wrth 9 m gydag ystafell garreg o fewn mur amgylchynol. Yn seler Henllys mae hen ddrws carreg, "
   "canoloesol neu ychydig yn ddiweddarach, ac mae plac yn y porth yn darllen ‘William Hampton Hampton 1460’; ailgodwyd y "
   "plasty yn 1852.")
_u("lfs-luau-town", "sections 3.2.8–3.2.9",
   "In the 13th century the maerdref at Llan-faes grew into a trading place with the marks of a town: burgage rents, a new "
   "kind of tenant called gwŷr y farchnad, 'market men', and tolls on shoemakers, butchers, clothiers, bakers, brewing and "
   "goods carried from the port; the port's trade has been reckoned at 70 per cent of the whole of Gwynedd's (Carr 1982). "
   "Compensation paid to the tenants moved to Newborough shows at least 120 tenements over 90 acres; a ferry ran to the "
   "mainland, and Llywelyn ap Iorwerth's choice of it for the Franciscan friary in 1237 is a further sign that it was an "
   "important town. It stayed a farming estate too: in 1294 the demesne was 13 carucates, perhaps 780 acres. After the "
   "conquest of 1283 and Madog's rising of 1294, Beaumaris was begun in 1295 and made the trading centre in its place; most "
   "of the burgesses were resettled at Newborough, and by 1301 the sheriff of Anglesey wrote of decayed rents from Llan-faes, "
   "including burgages and a waste plot in the market place.",
   "Yn y 13eg ganrif tyfodd maerdref Llan-faes yn lle masnach â nodau tref: rhenti bwrdais, math newydd o denant o’r enw gwŷr "
   "y farchnad, a tholl ar gryddion, cigyddion, dilladwyr, pobyddion, bragu a nwyddau a gludid o’r porthladd; cyfrifwyd bod "
   "masnach y porthladd yn 70 y cant o eiddo Gwynedd gyfan (Carr 1982). Mae’r iawndal a dalwyd i’r tenantiaid a symudwyd i "
   "Niwbwrch yn dangos o leiaf 120 o ddaliadau dros 90 erw; rhedai fferi i’r tir mawr, ac mae dewis Llywelyn ab Iorwerth o’r "
   "lle i’r brodordy Ffransisgaidd yn 1237 yn arwydd arall ei bod yn dref bwysig. Arhosodd yn stad fferm hefyd: yn 1294 roedd "
   "y demên yn 13 carucad, efallai 780 erw. Wedi concwest 1283 a gwrthryfel Madog yn 1294, dechreuwyd Biwmares yn 1295 a’i "
   "gwneud yn ganolfan fasnach yn ei lle; symudwyd y rhan fwyaf o’r bwrdeisiaid i Niwbwrch, ac erbyn 1301 ysgrifennai siryf "
   "Môn am renti wedi darfod o Lan-faes, gan gynnwys bwrdeisiaethau a llain wag yn y farchnadfa.")
_u("lfs-luau-coins", "sections 3.2.10–3.2.17 and 3.2.20–3.2.21",
   "592 coins from Llan-faes, most found by metal detecting in the early 1990s, were studied by Besly (1995), with 112 more "
   "reported: 'a single-site series unmatched in size for the period anywhere in Britain'; over half were Short Cross pennies "
   "of 1180–1247, lost from use over several decades, with coin use established by 1190–1210 at the latest; 15 of the 21 "
   "mints of England and Wales are represented; most came from one large field, about 259 m by 150 m, south of the road from "
   "St Catherine's Church to the friary, pointing to a market. Other finds include medieval pottery, a papal bulla, a silver "
   "brooch, a ring brooch and a purse lock. Between 1992 and 1997 the Gwynedd Archaeological Trust surveyed over 3 ha with a "
   "magnetometer, finding old tracks, boundaries, house plots and hearths or pits, and dug trial trenches in 1992 and 1994: "
   "pits, ditches, postholes and a beam slot, and some 450 sherds, mostly 13th–14th-century jugs and cooking pots, many from "
   "Cheshire, lost in daily household life. Further work in 1996–97 found more coins, spindle whorls, lead weights and "
   "rings. After the 14th century the finds dwindle and the settlement shrank to a few houses round St Catherine's Church, "
   "rebuilt in the 19th century on the medieval site.",
   "Astudiwyd 592 o ddarnau arian o Lan-faes, y rhan fwyaf wedi’u cael â datgelydd metel yn gynnar yn y 1990au, gan Besly "
   "(1995), a chofnodwyd 112 arall: ‘cyfres o un safle heb ei hail o ran maint yn y cyfnod yn unman ym Mhrydain’; ceiniogau "
   "Croes Fer o 1180–1247 oedd dros eu hanner, a gollwyd o’u defnydd dros ddegawdau, gyda defnyddio arian wedi’i sefydlu erbyn "
   "1190–1210 fan bellaf; mae 15 o 21 bathdy Lloegr a Chymru i’w gweld; daeth y rhan fwyaf o un cae mawr, tua 259 m wrth "
   "150 m, i’r de o’r ffordd o eglwys Santes Catrin i’r brodordy, gan awgrymu marchnad. Ymhlith darganfyddiadau eraill mae "
   "crochenwaith canoloesol, bwla’r Pab, tlws arian, tlws modrwy a chlo pwrs. Rhwng 1992 a 1997 arolygodd Ymddiriedolaeth "
   "Archaeolegol Gwynedd dros 3 ha â magnetomedr, gan gael hen lwybrau, ffiniau, lleiniau tai ac aelwydydd neu byllau, a "
   "chloddiodd ffosydd prawf yn 1992 a 1994: pyllau, ffosydd, tyllau pyst a slot trawst, a rhyw 450 o ddarnau o "
   "grochenwaith, jygiau a photiau coginio o’r 13eg–14eg ganrif gan mwyaf, llawer o swydd Gaer, a gollwyd ym mywyd beunyddiol "
   "y tŷ. Cafodd gwaith pellach yn 1996–97 ragor o ddarnau arian, troellau gwerthyd, pwysau plwm a modrwyau. Wedi’r 14eg "
   "ganrif prinhau a wna’r darganfyddiadau a chrebachodd yr anheddiad i ychydig o dai o amgylch eglwys Santes Catrin, a "
   "ailgodwyd yn y 19eg ganrif ar y safle canoloesol.")
_u("lfs-luau-friary", "section 3.2.19",
   "The friary was pulled down soon after its closure in 1538; it stood on the shore a little over half a mile east-south-east "
   "of Henllys Hall; part of its church may have stood as a barn until after 1855 but was gone by 1866; in 1991 the Gwynedd "
   "Archaeological Trust recorded burials, masonry probably of the precinct wall, and a road, probably medieval, leading to "
   "St Catherine's Church.",
   "Tynnwyd y brodordy i lawr yn fuan wedi’i gau yn 1538; safai ar y traeth ychydig dros hanner milltir i’r dwyrain-de-ddwyrain "
   "o Henllys; efallai i ran o’i eglwys sefyll yn ysgubor hyd wedi 1855 ond roedd wedi mynd erbyn 1866; yn 1991 cofnododd "
   "Ymddiriedolaeth Archaeolegol Gwynedd gladdedigaethau, gwaith maen mur y clos yn ôl pob tebyg, a ffordd, ganoloesol yn ôl "
   "pob tebyg, yn arwain at eglwys Santes Catrin.")

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")


def _l(key, vol, pages, url, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=url)


_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"

_l("lfs-lloyd-tindaethwy", "I", "pp. 231–232 and note 18", _V1,
   "Anglesey's three cantrefs, Cemais, Aberffraw and Rhosyr, take their names from the three chief courts of the island's "
   "rulers; of its six commotes only Tindaethwy may represent an old tribal division. Llanfaes, not far from Beaumaris, 'which "
   "is a creation of Edward I', was the court of Tindaethwy, and Rhosyr, before Newborough was made an English borough, was "
   "the centre of the commote of Menai, by the rule that every commote had its own llys or royal vill, where the lord received "
   "the renders of its men, free and bond; Lloyd notes a survey of Llanfaes as it was in 1294, the year before Beaumaris was "
   "begun.",
   "Cymer tri chantref Môn, Cemais, Aberffraw a Rhosyr, eu henwau o dri phrif lys rheolwyr yr ynys; o’i chwe chwmwd dim ond "
   "Dindaethwy a allai gynrychioli hen raniad llwythol. Llan-faes, heb fod ymhell o Fiwmares, ‘sy’n greadigaeth Edward I’, "
   "oedd llys Dindaethwy, a Rhosyr, cyn gwneud Niwbwrch yn fwrdeistref Seisnig, oedd canolfan cwmwd Menai, yn ôl y rheol fod "
   "gan bob cwmwd ei lys neu ei faenor frenhinol ei hun, lle derbyniai’r arglwydd dâl gwŷr y cwmwd, rhydd a chaeth; noda Lloyd "
   "arolwg o Lan-faes fel yr oedd yn 1294, y flwyddyn cyn dechrau Biwmares.")
_l("lfs-lloyd-joan", "II", "pp. 686–690", _V2,
   "Joan died at Aber, the royal seat of Arllechwedd Uchaf, now a favourite home of the princes, on 2 February 1237; the honour "
   "Llywelyn paid her memory is the best proof of their restored trust and affection: her body was borne across the sands of "
   "Lafan and ferried to the Anglesey shore, where, near the prince's manor of Llanfaes, a new burying ground had been "
   "consecrated by the bishop of St Asaph (Bangor being vacant), and for monument Llywelyn built on the spot a house of "
   "Franciscan friars, 'the most saintly of the religious, as they were then accounted', to pray for her soul; her stone "
   "coffin, with its graceful carving and the diademed head in relief, was torn from its place at the dissolution and later "
   "found shelter in Baron Hill Park. Notes: Llanfaes was the royal manor of Tindaethwy, with a port and ferry; its church of "
   "St Catherine was in 1254 the most valuable in the deanery and quite distinct from the friary; other royal residences of the "
   "time were Caernarfon, Rhosyr, Cemais and Llanfaes. The Franciscans had been only some thirteen years in these islands when "
   "they settled at Llanfaes: 'in the realm of religion, as in that of politics, Llywelyn was accessible to new impulses and "
   "ideas'.",
   "Bu farw Siwan yn Aber, llys Arllechwedd Uchaf, a oedd bellach yn hoff gartref i’r tywysogion, ar 2 Chwefror 1237; yr "
   "anrhydedd a dalodd Llywelyn i’w choffa yw’r prawf gorau o’u hymddiriedaeth a’u serch adferedig: cariwyd ei chorff dros "
   "Draeth Lafan a’i gludo mewn cwch i lan Môn, lle’r oedd esgob Llanelwy (a Bangor yn wag) wedi cysegru mynwent newydd ger "
   "maenor y tywysog yn Llan-faes, ac yn gofeb cododd Llywelyn yno dŷ o frodyr Ffransisgaidd, ‘y sancteiddiaf o’r crefyddwyr, "
   "fel y cyfrifid hwy bryd hynny’, i weddïo dros ei henaid; rhwygwyd ei harch garreg, â’i cherfio gosgeiddig a’r pen coronog "
   "mewn cerfwedd, o’i lle adeg y diddymu, a chafodd loches wedyn ym Mharc Baron Hill. Nodiadau: Llan-faes oedd maenor "
   "frenhinol Dindaethwy, gyda phorthladd a fferi; eglwys Santes Catrin oedd y fwyaf ei gwerth yn y ddeoniaeth yn 1254 ac ar "
   "wahân i’r brodordy; llysoedd brenhinol eraill y cyfnod oedd Caernarfon, Rhosyr, Cemais a Llan-faes. Dim ond rhyw dair "
   "blynedd ar ddeg y buasai’r Ffransisgiaid yn yr ynysoedd hyn pan ymsefydlasant yn Llan-faes: ‘ym myd crefydd, fel ym myd "
   "gwleidyddiaeth, roedd Llywelyn yn agored i ysgogiadau a syniadau newydd’.")
_l("lfs-lloyd-eleanor", "II", "pp. 763–764", _V2,
   "Llywelyn ap Gruffudd's wife, Eleanor, had died in childbirth in June 1282, in the midst of the war, and had been buried in "
   "the friary at Llanfaes; their only child, the little Gwenllian, spent her days as a nun of Sempringham.",
   "Roedd Elinor, gwraig Llywelyn ap Gruffudd, wedi marw wrth eni plentyn ym Mehefin 1282, ynghanol y rhyfel, a’i chladdu ym "
   "mrodordy Llan-faes; treuliodd eu hunig blentyn, Gwenllian fach, ei hoes yn lleian yn Sempringham.")

CITES["lfs-brut"] = src(
    "Brut y Tywysogion", "Brut y Tywysogion",
    "Brut y Tywysogion, or The Chronicle of the Princes, s.a. 818, 1237 and 1282",
    "ed. and trans. John Williams ab Ithel (London: Longman, Green, 1860), pp. 10–11, 325–327 and 364–365; Internet Archive",
    "gol. a chyf. John Williams ab Ithel (Llundain: Longman, Green, 1860), tt. 10–11, 325–327 a 364–365; Internet Archive",
    "818: a fight took place in Mona called 'the action of Llanvaes'. 1237: Joan, daughter of King John and wife of Llywelyn "
    "son of Iorwerth, died at the court of Aber and was buried in a new cemetery on the shore which the bishop of Llanelwy had "
    "consecrated, 'and in honour of her, Llywelyn, son of Iorwerth, built there a monastery for barefooted monks, which is "
    "called Llanvaes in Mona'. 1282: of Eleanor there was a daughter to Llywelyn called Gwenllian, and Eleanor died in "
    "childbirth and was buried in the chapter house of the barefooted friars at Llanvaes in Mona.",
    "818: bu ymladd ym Môn a elwir ‘gwaith Llan-faes’. 1237: bu farw Siwan, merch y Brenin John a gwraig Llywelyn ab Iorwerth, "
    "yn llys Aber a’i chladdu mewn mynwent newydd ar lan y traeth a gysegrasai esgob Llanelwy, ‘ac er anrhydedd iddi adeiladodd "
    "Llywelyn ab Iorwerth yno fynachlog i’r brodyr troednoeth, a elwir Llan-faes ym Môn’. 1282: o Elinor bu i Lywelyn ferch a "
    "elwid Gwenllian, a bu farw Elinor wrth esgor a’i chladdu yng nghabidyldy’r brodyr troednoeth yn Llan-faes ym Môn.",
    url="https://archive.org/details/brutytywysogiono00cara")
CITES["lfs-lewis-llanvaes"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Llanvaes, in A Topographical Dictionary of Wales",
    "Samuel Lewis (London, 1833); British History Online", "Samuel Lewis (Llundain, 1833); British History Online",
    "A parish of the hundred of Tyndaethwy, a mile north-north-east of Beaumaris on the shore of the Menai; its name is said "
    "to come from a battle early in the ninth century, when Egbert of the West Saxons landed near Beaumaris, though he was soon "
    "forced back into England by Merfyn Frych, king of Gwynedd. In 1237 Joan, wife of Llywelyn ab Iorwerth, was buried, as she "
    "herself had wished, on the sea shore here, and Llywelyn raised over her grave a Franciscan friary, consecrated before 1240; "
    "the friary chapel was built over her tomb, and many chiefs slain in the Welsh wars were buried there. After the "
    "dissolution the site passed to the White family, who built the house called the Friary, with the arms of Collwyn ap "
    "Tangno, lord of Eifionydd and Ardudwy, and the date 1623 over its gateway; a portion of the chapel walls survives in a "
    "barn. Joan's stone coffin lay for more than two and a half centuries by a brook as a horse trough, until Lord Bulkeley had "
    "it set under an arch at Baron Hill. The church of St Catherine is ancient and spacious; its tower was built in 1811.",
    "Plwyf yng nghwmwd Dindaethwy, filltir i’r gogledd-gogledd-ddwyrain o Fiwmares ar lan y Fenai; dywedir i’w enw ddod o "
    "frwydr yn gynnar yn y nawfed ganrif, pan laniodd Egbert o Wessex ger Biwmares, er i Ferfyn Frych, brenin Gwynedd, ei yrru’n "
    "ôl i Loegr yn fuan. Yn 1237 claddwyd Siwan, gwraig Llywelyn ab Iorwerth, yn ôl ei dymuniad ei hun, ar lan y môr yma, a "
    "chododd Llywelyn frodordy Ffransisgaidd dros ei bedd, a gysegrwyd cyn 1240; codwyd capel y brodordy dros ei beddrod, a "
    "chladdwyd yno lawer o arglwyddi a laddwyd yn y rhyfeloedd Cymreig. Wedi’r diddymu aeth y safle i deulu White, a gododd y "
    "tŷ a elwir y Friary, ag arfau Collwyn ap Tangno, arglwydd Eifionydd ac Ardudwy, a’r dyddiad 1623 uwch ei borth; mae rhan o "
    "furiau’r capel yn goroesi mewn ysgubor. Bu arch garreg Siwan am dros ddwy ganrif a hanner wrth nant yn gafn dŵr i geffylau, "
    "nes i’r Arglwydd Bulkeley ei gosod dan fwa yn Baron Hill. Mae eglwys Santes Catrin yn hynafol ac yn eang; codwyd ei thŵr "
    "yn 1811.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp111-115")


LONG["llan-faes"] = dict(
    en=[
        "A mile north of Beaumaris, where the road runs along the shore of the Menai Strait towards Penmon, lies the quiet "
        "parish of Llan-faes: a church with a tall tower, a few houses, green fields sloping to the sea, and across the water "
        "the great wall of Eryri. It is hard to believe that this was once the busiest place in the whole kingdom of Gwynedd. "
        "Here stood the royal court of the commote of Dindaethwy, the prince’s own manor, with a port, a ferry, a market and a "
        "town of townsmen and traders.[[cite:lfs-lloyd-tindaethwy,lfs-luau-town]] Here Llywelyn the Great laid his beloved wife "
        "Siwan to rest and built a house of friars over her grave, and here, forty-five years later, Eleanor, the wife of the "
        "last prince, was buried beside her.[[cite:lfs-brut,lfs-lloyd-joan,lfs-lloyd-eleanor]]",
        "|| The court | The llys and maerdref of the commote of Dindaethwy, Anglesey[[cite:lfs-lloyd-tindaethwy,g05-gat-llanfaes]]",
        "|| The town | At least 120 holdings over 90 acres, with a port, a ferry and a market[[cite:lfs-luau-town]]",
        "|| Buried here | Siwan, Lady of Wales, 1237; Eleanor, Princess of Wales, 1282[[cite:lfs-brut]]",
        "|| The finds | Some 700 silver coins of the twelfth and thirteenth centuries[[cite:lfs-luau-coins]]",
        "## The Court of Dindaethwy",
        "Anglesey, the island of the kings of Gwynedd, was cut into three cantrefs, named after the three chief courts of its "
        "rulers: Aberffraw, Cemais and Rhosyr. Each cantref held two commotes. The north-east corner of the island, from "
        "Penmon round the shore of the Menai, was the commote of Dindaethwy, and its court was at Llan-faes.[[cite:lfs-lloyd-tindaethwy]] "
        "J. E. Lloyd thought that Dindaethwy alone of the commotes of Anglesey might go back to an ancient people of its own, "
        "older than the map that the princes drew.[[cite:lfs-lloyd-tindaethwy]]",
        "The rule in Gwynedd was that every commote had its own llys, a royal court where the lord of the country received the "
        "renders of all the men of that commote, free and bond.[[cite:lfs-lloyd-tindaethwy]] By the lawbooks, two trefi in "
        "every commote were kept for the king himself: one was a summer pasture, and the other the maerdref, the home farm, "
        "where the royal land was tilled by the bond tenants who lived in hamlets beside it. Close to the maerdref stood the "
        "llys, and when the prince and his household came into the commote on their rounds, it was to the llys that they "
        "came for lodging and food.[[cite:lfs-luau-llys]] Llan-faes was that place for Dindaethwy. Even after the princes were "
        "gone, its tenants still owed farm work on the royal land, the old duty of the bond men of a maerdref.[[cite:lfs-luau-llys]]",
        "Llan-faes had one great gift that the other courts of Anglesey lacked. Its ferry was the most northerly crossing of "
        "the Menai, and it gave the quickest way from the island to the coast of Gwynedd between Aber and the Conwy.[[cite:g05-gat-llanfaes]] "
        "Across the Lavan Sands, a few miles away on the mainland, stood the prince’s favourite court at Aber, below the "
        "mountains.[[cite:lfs-lloyd-joan]] The two courts looked at each other across the water.",
        "-> place-garthcelyn.html | Garth Celyn, the court at Aber across the strait",
        "-> place-llysrhosyr.html | Llys Rhosyr, the court of Menai in Anglesey",
        "-> place-aberffraw.html | Aberffraw, the chief court of Gwynedd",
        "## How a Royal Court Worked",
        "The prince of Gwynedd did not live in one place. He moved round his land, and the land fed him. Twice a year every "
        "tref of the country brought its food rent to the royal court: the free trefs paid the gwestfa, the feast due to their "
        "lord, and the bond trefs brought their food gifts. Around the court lay the prince’s own fields, ploughed by the "
        "men of the maerdref under the maer biswail, the dung reeve, while the court itself was a group of timber buildings "
        "within a strong wall, with a porter at the gate and a watchman on guard through the night.[[cite:nfy-lloyd-llys]]",
        "The lawbooks speak of a court of as many as ten buildings: a hall, a chamber, a kitchen, a stable and a granary among "
        "them. Digging at other courts of the princes has shown what such a place looked like. At Rhosyr, the court of the "
        "neighbouring commote of Menai, a timber hall about 15 metres long and 9 metres wide stood beside a stone chamber "
        "block, both inside a wall.[[cite:lfs-luau-llys]] The court of Llan-faes would have been much the same: a great hall "
        "where the prince and his men ate and listened to the poets, rooms for the prince and his lady, and all the barns and "
        "stables of a working farm.",
        "## Where Did the Court Stand?",
        "No one has yet found the walls of the court itself. But the land keeps its memory in a name. Up on the ridge south-west of "
        "the church stands a house called Henllys, which means ‘the old court’. The name is first written down in 1584, when a "
        "member of the Hampton family was called ‘William Hampton of Henllys’.[[cite:lfs-luau-llys]] A document of 1305, only "
        "a few years after the last prince, speaks of ‘the court of Llan-faes’, and of three and a half acres of meadow lying "
        "‘under the court’, words that may mean the court stood up on high ground.[[cite:lfs-luau-llys]]",
        "Henllys stands on the end of a ridge that looks down on St Catherine’s Church and out over the Menai Strait, just the "
        "place a prince might choose. The archaeologist David Longley traced an old road from Henllys running south-west "
        "across Anglesey, almost all the way to Rhosyr, the court of Menai. Roads like that linked the courts of the princes "
        "one to another, and once Beaumaris had taken the place of Llan-faes there was no reason left for such a road.[[cite:lfs-luau-llys]] "
        "In the cellar of the present house, which was rebuilt in 1852, there is an old stone doorway, medieval or a little "
        "later, and a stone plaque in its porch carries the name of William Hampton and the year 1460.[[cite:lfs-luau-llys]]",
        "## The Richest Town in Gwynedd",
        "In the thirteenth century, under Llywelyn the Great and his grandson Llywelyn ap Gruffudd, the little maerdref of "
        "Llan-faes grew into something new: a trading town, the greatest in all Gwynedd.[[cite:lfs-luau-town]] The records speak of burgage "
        "rents, paid by townsmen for their house plots, and of a new kind of tenant called gwŷr y farchnad, ‘the men of the "
        "market’. Tolls were taken from shoemakers, butchers, clothiers and bakers, on brewing, and on goods carried from the "
        "port.[[cite:lfs-luau-town]]",
        "The numbers are astonishing. The trade passing through the port of Llan-faes has been reckoned at seventy per cent of "
        "the trade of the whole of Gwynedd. When the town was later cleared, the payments made to its people show that it had "
        "at least 120 holdings spread over 90 acres.[[cite:lfs-luau-town]] At the same time it stayed a great farm. In 1294 "
        "the prince’s land at Llan-faes ran to 13 carucates, perhaps 780 acres.[[cite:lfs-luau-town]] Its church of St "
        "Catherine was in 1254 the richest church in its deanery.[[cite:lfs-lloyd-joan]]",
        "This was the princes’ own town, grown up at their own court, and ships from as far as Cheshire brought it goods by "
        "sea.[[cite:lfs-luau-coins]] Long before the English built a single walled "
        "borough in north Wales, the Cymry had a thriving market town of their own on the shore of the Menai.",
        "## Hundreds of Silver Pennies",
        "The best proof of all came out of the ground. In the early 1990s a man with a metal detector began to find silver "
        "coins in the fields round Llan-faes, and he went on finding them. By the time they were studied, 592 coins had been "
        "recorded, and 112 more were reported later. The expert who studied them called them ‘a single-site series unmatched "
        "in size for the period anywhere in Britain’.[[cite:lfs-luau-coins]]",
        "More than half were Short Cross pennies, struck between 1180 and 1247, the years of Llywelyn the Great. They had "
        "been dropped and lost one by one over several decades, the way coins are lost in a busy market. Money was in daily "
        "use at Llan-faes by 1190 to 1210 at the latest, and the coins came from fifteen of the twenty-one mints then working "
        "in England and Wales.[[cite:lfs-luau-coins]] Most were found in a single great field south of the road from St "
        "Catherine’s Church to the friary, about 259 metres by 150 metres, and so many coins in one place point to the "
        "market itself.[[cite:lfs-luau-coins]]",
        "Other small things came up with them: medieval pottery, a lead seal from a letter of the Pope, a silver brooch, a "
        "ring brooch, the lock of a purse, spindle whorls for spinning wool and lead weights for the scales of the "
        "traders.[[cite:lfs-luau-coins]] Each one was dropped by someone who lived, worked or bought and sold in the town of "
        "the princes.",
        "## What the Archaeologists Found",
        "After the coins, the Gwynedd Archaeological Trust came to look. Between 1992 and 1997 it surveyed more than seven "
        "acres of fields with a magnetometer, which can see buried ditches, hearths and pits without digging. It found a "
        "line of old tracks running from Henllys towards the church, field boundaries, the outlines of house plots, and "
        "strong signals that looked like hearths or rubbish pits.[[cite:lfs-luau-coins]]",
        "Then it dug small trial trenches, in 1992 and 1994. It found pits, ditches, the holes of wooden posts and the slot "
        "for a timber beam, and some 450 pieces of broken pottery, most of them from jugs and cooking pots of the thirteenth "
        "and fourteenth centuries, many made in Cheshire and carried here by sea. There were so many that they must have been "
        "broken in the daily life of households, not scattered on the fields with the muck.[[cite:lfs-luau-coins]] Here, under "
        "the turf, are the kitchens of the people of Llan-faes.",
        "Put together, the finds tell a clear story. The town of the princes lay round St Catherine’s Church, with its "
        "market in the fields to the south, and from the fourteenth century onwards the coins and pots grow fewer and fewer, "
        "until only a few houses were left by the church.[[cite:lfs-luau-coins]]",
        "## Siwan Comes Home to Llan-faes",
        "Siwan, Joan in English, was the daughter of King John of England and the wife of Llywelyn the Great. For more than "
        "thirty years she was his partner and his voice at the English court, an advocate who could plead his cause with "
        "her father and later with the young King Henry III.[[cite:bm-lloyd-joan]] In 1230 Llywelyn took the title Prince of Aberffraw and Lord "
        "of Snowdon, and she became the Lady of Wales.[[cite:g05-dwb-joan]]",
        "She died at Aber on 2 February 1237. Her body was carried "
        "across the Lavan Sands and ferried over to Anglesey, to the shore near his manor of Llan-faes, where a new "
        "burial ground had been blessed for her.[[cite:lfs-lloyd-joan,lfs-brut]] The chronicle of the princes says it in "
        "plain words: ‘in honour of her, Llywelyn, son of Iorwerth, built there a monastery for barefooted monks, which is "
        "called Llanvaes in Mona.’[[cite:lfs-brut]] Samuel Lewis, writing in 1833, recorded that she was buried there "
        "‘agreeably to her own desire’, on the sea shore.[[cite:lfs-lewis-llanvaes]]",
        "J. E. Lloyd saw in this burial the clearest sign of all of the love and trust between Llywelyn and Siwan at the end "
        "of her life.[[cite:lfs-lloyd-joan]] The place he chose looked straight across the water to Aber, where she had died, and lay beside the busiest town of "
        "his kingdom.",
        "-> person-siwan.html | Siwan, Lady of Wales",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> event-llywelyn-marries-siwan.html | Llywelyn marries Siwan",
        "## The Friars of Llan-faes",
        "The friars Llywelyn chose were the Franciscans, the followers of St Francis of Assisi, the barefoot brothers who "
        "lived by begging and preached in the streets of the towns. They were the newest kind of religious in Europe, then "
        "counted the most holy of all, and they had been in Britain only about thirteen years. Lloyd wrote that ‘in the realm "
        "of religion, as in that of politics, Llywelyn was accessible to new impulses and ideas’.[[cite:lfs-lloyd-joan]] "
        "Because friars lived partly on alms, they settled where people were many, and Llywelyn’s choice of Llan-faes is "
        "itself a sign that it was a real town.[[cite:lfs-luau-town]]",
        "The friary was founded about 1237 and dedicated to St Francis, and its church was built over Siwan’s tomb.[[cite:g05-monwales-llanfaes,lfs-lewis-llanvaes]] "
        "It became the burial place of many great men over three hundred years.[[cite:g05-gat-llanfaes]] Among them, by the "
        "words of the poet Iolo Goch, was Goronwy ap Tudur of Penmynydd, buried there in 1382.[[cite:g05-monwales-llanfaes]] Floor tiles of the fourteenth century from the friary have been "
        "found, some stamped with an oak leaf or an acorn.[[cite:g05-monwales-llanfaes]]",
        "The friars of Llan-faes stood with their own people. When the Cymry rose for Owain Glyndŵr, the friars were strong "
        "supporters of his cause, and Henry IV punished them for it, killing some of the brothers and carrying the rest "
        "away.[[cite:bm-pennant-llanfaes]] The friary was restored, and it lasted until 1538, when the religious "
        "houses were closed; four friars were living there then.[[cite:g05-monwales-llanfaes]]",
        "## Eleanor, the Last Princess",
        "Forty-five years after Siwan, another princess was carried to Llan-faes. Eleanor de Montfort, daughter of Simon de "
        "Montfort, had been married to Llywelyn ap Gruffudd, Prince of Wales, at Worcester in 1278, after three years in "
        "which the English king held her captive at Windsor. As Princess of Wales and Lady of Snowdon she wrote and pleaded for her "
        "husband, and five of her letters survive.[[cite:g05-dwb-eleanor]]",
        "In June 1282, in the middle of the last war for the freedom of Gwynedd, Eleanor died giving birth to their daughter "
        "Gwenllian. The chronicle tells us that she ‘was buried in the chapter house of the barefooted friars at Llanvaes in "
        "Mona’.[[cite:lfs-brut,lfs-lloyd-eleanor]] So the wife of the last prince lay in the house that the first Llywelyn had "
        "built for his own wife. Six months later Llywelyn himself was betrayed and killed near Builth, and the little Gwenllian was "
        "taken away to spend her life as a nun at Sempringham.[[cite:lfs-lloyd-eleanor,g05-dwb-llew2]]",
        "-> person-eleanor-de-montfort.html | Eleanor de Montfort, Princess of Wales",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> person-gwenllian-ferch-llywelyn.html | Gwenllian, daughter of Llywelyn",
        "-> person-john-of-wales.html | John of Wales, the Franciscan go-between of 1282",
        "## The Town Is Moved",
        "After the death of Llywelyn in 1282 Edward I took Gwynedd. In 1294 the Cymry rose again under Madog ap Llywelyn, "
        "and Anglesey was at the heart of the rising.[[cite:bm-lewis-beaumaris]] When it was over, Edward began a new castle at Beaumaris in 1295, only a "
        "mile from Llan-faes, and set up a new English town beside it to take its trade.[[cite:lfs-luau-town]] The church and "
        "house of the friars had been destroyed in the fighting, and their lands laid waste.[[cite:bm-pennant-llanfaes]]",
        "For Edward’s town to thrive, the old town of the princes had to go. Most of the townsmen of Llan-faes were moved "
        "right across Anglesey to Rhosyr, the old court of the commote of Menai, where a new borough was made for them that "
        "came to be called Newborough.[[cite:lfs-luau-town,g05-gat-llanfaes]] They did not want to go.[[cite:g05-gat-llanfaes]] "
        "By 1301 the sheriff of Anglesey was writing of rents from Llan-faes that could no longer be collected, of empty "
        "house plots, and of a waste plot in the old market place.[[cite:lfs-luau-town]]",
        "The people of Llan-faes took their skills and their trade with them, and Newborough grew into a town of its own, "
        "with a guild of merchants and its own members of parliament in later centuries.[[cite:bm-pennant-newborough]] "
        "But the busy port on the Menai, the market of the silver pennies, was gone.",
        "-> event-from-llanfaes-to-newborough.html | From Llan-faes to Newborough",
        "-> event-madog-ap-llywelyns-revolt.html | Madog ap Llywelyn’s rising",
        "-> place-beaumaris.html | Beaumaris Castle",
        "## The Coffin by the Brook",
        "When the friary was closed in 1538 its buildings were pulled down, and boatloads of good stone were taken away, "
        "probably for building in Beaumaris.[[cite:g05-gat-llanfaes]] The friary church lived on for a while as a barn, but it "
        "was gone by 1866.[[cite:lfs-luau-friary]] The site passed to the White family, who in 1623 built a house there called "
        "the Friary, and over its gateway they set the arms of Collwyn ap Tangno, lord of Eifionydd and Ardudwy, from whom "
        "they claimed descent.[[cite:lfs-lewis-llanvaes]]",
        "Siwan’s stone coffin, with the carved head of a lady wearing a crown, was torn from its place.[[cite:lfs-lloyd-joan]] "
        "For more than two and a half centuries it lay beside a little brook on the farm and was used as a trough for horses "
        "to drink from, until Lord Bulkeley had it carried to his park at Baron Hill and set under an arch.[[cite:lfs-lewis-llanvaes,bm-pennant-llanfaes]] "
        "Today the great carved lid lies in the church of St Mary and St Nicholas in Beaumaris, where most people still know "
        "it as the stone of Siwan.[[cite:g05-dwb-joan,g05-monwales-llanfaes]]",
        "In 1991 the Gwynedd Archaeological Trust dug at the friary site by the shore. It found burials, the footings of the "
        "wall that ran round the friary, and an old road leading up to St Catherine’s Church.[[cite:lfs-luau-friary]] The "
        "people of the friary are still there, under the fields by the sea.",
        "## Llan-faes Today",
        "Llan-faes is a small and peaceful place now. St Catherine’s Church was rebuilt in the nineteenth century on the old "
        "site, with a tall tower that was put up in 1811.[[cite:lfs-luau-coins,lfs-lewis-llanvaes]] Its four roads still meet "
        "at the church, just as they did when this was the heart of a busy town.[[cite:lfs-luau-coins]] In the Second World War "
        "the friary site became an engineering works, busy with war work.[[cite:g05-gat-llanfaes]]",
        "Stand by the church and look across the Menai to the mountains, and you can picture what was here: the court of the "
        "princes on the ridge above, the market crowded with traders below, the ferry boats coming and going to Aber, and, "
        "down by the shore, the friars singing for the soul of Siwan, the Lady of Wales. Llan-faes was where Gwynedd met the "
        "wider world, and where its princes laid their princesses to rest.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> town-beaumaris.html | Beaumaris, the town",
        "-> town-newborough.html | Newborough, the town",
        "-> place-penmon.html | Penmon, the priory of St Seiriol",
        "-> place-llys-nefyn.html | Llys Nefyn, the court of Dinllaen",
    ],
    cy=[
        "Filltir i’r gogledd o Fiwmares, lle mae’r ffordd yn rhedeg ar hyd glan y Fenai tua Phenmon, gorwedd plwyf tawel "
        "Llan-faes: eglwys â thŵr tal, ychydig o dai, caeau gwyrdd yn goleddfu at y môr, a thros y dŵr fur mawr Eryri. Anodd "
        "credu mai dyma unwaith y lle prysuraf yn holl deyrnas Gwynedd. Yma safai llys brenhinol cwmwd Dindaethwy, maenor y "
        "tywysog ei hun, gyda phorthladd, fferi, marchnad a thref o fwrdeisiaid a masnachwyr.[[cite:lfs-lloyd-tindaethwy,lfs-luau-town]] "
        "Yma y rhoddodd Llywelyn Fawr ei annwyl wraig Siwan i orffwys a chodi tŷ o frodyr dros ei bedd, ac yma, bum mlynedd a "
        "deugain yn ddiweddarach, y claddwyd Elinor, gwraig y tywysog olaf, wrth ei hochr.[[cite:lfs-brut,lfs-lloyd-joan,lfs-lloyd-eleanor]]",
        "|| Y llys | Llys a maerdref cwmwd Dindaethwy, Môn[[cite:lfs-lloyd-tindaethwy,g05-gat-llanfaes]]",
        "|| Y dref | O leiaf 120 o ddaliadau dros 90 erw, gyda phorthladd, fferi a marchnad[[cite:lfs-luau-town]]",
        "|| Claddwyd yma | Siwan, Arglwyddes Cymru, 1237; Elinor, Tywysoges Cymru, 1282[[cite:lfs-brut]]",
        "|| Y darganfyddiadau | Rhyw 700 o ddarnau arian o’r ddeuddegfed a’r drydedd ganrif ar ddeg[[cite:lfs-luau-coins]]",
        "## Llys Dindaethwy",
        "Rhannwyd Môn, ynys brenhinoedd Gwynedd, yn dri chantref, a enwyd ar ôl tri phrif lys ei rheolwyr: Aberffraw, Cemais a "
        "Rhosyr. Roedd dau gwmwd ym mhob cantref. Cornel ogledd-ddwyreiniol yr ynys, o Benmon o amgylch glan y Fenai, oedd "
        "cwmwd Dindaethwy, ac yn Llan-faes yr oedd ei lys.[[cite:lfs-lloyd-tindaethwy]] Tybiai J. E. Lloyd mai Dindaethwy yn "
        "unig o gymydau Môn a allai fynd yn ôl at hen bobl o’i heiddo ei hun, yn hŷn na’r map a luniodd y tywysogion.[[cite:lfs-lloyd-tindaethwy]]",
        "Y rheol yng Ngwynedd oedd bod gan bob cwmwd ei lys ei hun, lle derbyniai arglwydd y wlad dâl holl wŷr y cwmwd, rhydd a "
        "chaeth.[[cite:lfs-lloyd-tindaethwy]] Yn ôl y llyfrau cyfraith, cedwid dwy dref ym mhob cwmwd i’r brenin ei hun: hafod "
        "oedd y naill, a’r llall oedd y faerdref, y fferm gartref, lle trinid y tir brenhinol gan y taeogion a drigai mewn "
        "pentrefi wrth ei hymyl. Yn agos at y faerdref safai’r llys, a phan ddeuai’r tywysog a’i lys i’r cwmwd ar eu cylch, i’r "
        "llys y deuent am lety a bwyd.[[cite:lfs-luau-llys]] Llan-faes oedd y lle hwnnw i Ddindaethwy. Hyd yn oed wedi i’r "
        "tywysogion fynd, roedd ei thenantiaid yn dal i orfod gweithio ar y tir brenhinol, hen ddyletswydd taeogion maerdref.[[cite:lfs-luau-llys]]",
        "Roedd gan Lan-faes un rhodd fawr nad oedd gan lysoedd eraill Môn. Ei fferi oedd y groesfan fwyaf gogleddol ar y Fenai, "
        "a rhoddai’r ffordd gyflymaf o’r ynys i arfordir Gwynedd rhwng Aber a Chonwy.[[cite:g05-gat-llanfaes]] Dros Draeth "
        "Lafan, ychydig filltiroedd i ffwrdd ar y tir mawr, safai hoff lys y tywysog yn Aber, dan y mynyddoedd.[[cite:lfs-lloyd-joan]] "
        "Edrychai’r ddau lys ar ei gilydd dros y dŵr.",
        "-> place-garthcelyn.html | Garth Celyn, y llys yn Aber dros y culfor",
        "-> place-llysrhosyr.html | Llys Rhosyr, llys Menai ym Môn",
        "-> place-aberffraw.html | Aberffraw, prif lys Gwynedd",
        "## Sut y Gweithiai Llys Brenhinol",
        "Nid mewn un lle y trigai tywysog Gwynedd. Symudai o amgylch ei wlad, a’r wlad a’i bwydai. Ddwywaith y flwyddyn dôi pob "
        "tref yn y wlad â’i thâl bwyd i’r llys brenhinol: talai’r trefi rhydd y westfa, y wledd oedd yn ddyledus i’w harglwydd, "
        "a dygai’r trefi caeth eu rhoddion bwyd. O amgylch y llys gorweddai caeau’r tywysog ei hun, a erddid gan wŷr y faerdref "
        "dan y maer biswail, tra oedd y llys ei hun yn grŵp o adeiladau pren o fewn mur cryf, gyda phorthor wrth y porth a "
        "gwyliwr ar ddyletswydd drwy’r nos.[[cite:nfy-lloyd-llys]]",
        "Mae’r llyfrau cyfraith yn sôn am lys o hyd at ddeg adeilad: neuadd, ystafell, cegin, stabl ac ysgubor yn eu plith. "
        "Mae cloddio mewn llysoedd eraill y tywysogion wedi dangos sut le oedd un felly. Yn Rhosyr, llys cwmwd cyfagos Menai, "
        "safai neuadd bren tua 15 metr o hyd a 9 metr o led wrth ymyl bloc ystafelloedd o garreg, y ddau o fewn mur.[[cite:lfs-luau-llys]] "
        "Byddai llys Llan-faes yn debyg iawn: neuadd fawr lle bwytâi’r tywysog a’i wŷr a gwrando ar y beirdd, ystafelloedd i’r "
        "tywysog a’i arglwyddes, a holl ysguboriau a stablau fferm weithiol.",
        "## Ble Safai’r Llys?",
        "Nid oes neb eto wedi cael hyd i furiau’r llys ei hun. Ond mae’r tir yn cadw’r cof mewn enw. I fyny ar y gefnen i’r "
        "de-orllewin o’r eglwys saif tŷ o’r enw Henllys, sef ‘yr hen lys’. Ysgrifennwyd yr enw gyntaf yn 1584, pan alwyd un o "
        "deulu Hampton yn ‘William Hampton of Henllys’.[[cite:lfs-luau-llys]] Mae dogfen o 1305, ychydig flynyddoedd yn unig "
        "wedi’r tywysog olaf, yn sôn am ‘lys Llan-faes’, ac am dair erw a hanner o weirglodd yn gorwedd ‘dan y llys’, geiriau a "
        "allai olygu bod y llys yn sefyll ar dir uchel.[[cite:lfs-luau-llys]]",
        "Saif Henllys ar ben cefnen sy’n edrych i lawr ar eglwys Santes Catrin ac allan dros y Fenai, yr union fath o le y "
        "byddai tywysog yn ei ddewis. Olrheiniodd yr archaeolegydd David Longley hen ffordd o Henllys yn rhedeg i’r de-orllewin "
        "ar draws Môn, bron yr holl ffordd i Rosyr, llys Menai. Cysylltai ffyrdd felly lysoedd y tywysogion â’i gilydd, ac wedi "
        "i Fiwmares gymryd lle Llan-faes nid oedd rheswm ar ôl dros ffordd o’r fath.[[cite:lfs-luau-llys]] Yn seler y tŷ "
        "presennol, a ailgodwyd yn 1852, mae hen ddrws carreg, canoloesol neu ychydig yn ddiweddarach, ac mae plac carreg yn y "
        "porth yn dwyn enw William Hampton a’r flwyddyn 1460.[[cite:lfs-luau-llys]]",
        "## Tref Gyfoethocaf Gwynedd",
        "Yn y drydedd ganrif ar ddeg, dan Lywelyn Fawr a’i ŵyr Llywelyn ap Gruffudd, tyfodd maerdref fach Llan-faes yn rhywbeth "
        "newydd: tref fasnach, y fwyaf yng Ngwynedd gyfan.[[cite:lfs-luau-town]] Mae’r cofnodion yn sôn am renti bwrdais, a delid gan drefwyr am "
        "eu lleiniau tai, ac am fath newydd o denant a elwid gwŷr y farchnad. Codid toll ar gryddion, cigyddion, dilladwyr a "
        "phobyddion, ar fragu, ac ar nwyddau a gludid o’r porthladd.[[cite:lfs-luau-town]]",
        "Mae’r ffigurau’n syfrdanol. Cyfrifwyd bod y fasnach a âi drwy borthladd Llan-faes yn saith deg y cant o fasnach Gwynedd "
        "gyfan. Pan gliriwyd y dref yn ddiweddarach, mae’r taliadau a wnaed i’w phobl yn dangos bod ganddi o leiaf 120 o "
        "ddaliadau dros 90 erw.[[cite:lfs-luau-town]] Ar yr un pryd arhosodd yn fferm fawr. Yn 1294 roedd tir y tywysog yn "
        "Llan-faes yn 13 carucad, efallai 780 erw.[[cite:lfs-luau-town]] Eglwys Santes Catrin oedd yr eglwys gyfoethocaf yn ei "
        "deoniaeth yn 1254.[[cite:lfs-lloyd-joan]]",
        "Tref y tywysogion eu hunain oedd hon, wedi tyfu wrth eu llys eu hunain, a deuai llongau â nwyddau iddi dros y môr o "
        "mor bell â swydd Gaer.[[cite:lfs-luau-coins]] Ymhell cyn i’r Saeson godi un fwrdeistref gaerog yng "
        "ngogledd Cymru, roedd gan y Cymry dref farchnad lewyrchus o’u heiddo eu hunain ar lan y Fenai.",
        "## Cannoedd o Geiniogau Arian",
        "Daeth y prawf gorau oll o’r ddaear. Yn gynnar yn y 1990au dechreuodd gŵr â datgelydd metel gael hyd i ddarnau arian yn "
        "y caeau o amgylch Llan-faes, a daliodd ati i’w cael. Erbyn eu hastudio roedd 592 o ddarnau wedi’u cofnodi, a "
        "chofnodwyd 112 arall wedyn. Galwodd yr arbenigwr a’u hastudiodd hwy yn ‘gyfres o un safle heb ei hail o ran maint yn y "
        "cyfnod yn unman ym Mhrydain’.[[cite:lfs-luau-coins]]",
        "Ceiniogau Croes Fer oedd dros eu hanner, a drawyd rhwng 1180 a 1247, blynyddoedd Llywelyn Fawr. Fe’u gollyngwyd a’u "
        "colli fesul un dros ddegawdau, fel y collir arian mewn marchnad brysur. Roedd arian yn cael ei ddefnyddio bob dydd yn "
        "Llan-faes erbyn 1190 i 1210 fan bellaf, a daeth y darnau o bymtheg o’r un bathdy ar hugain a weithiai bryd hynny yn "
        "Lloegr a Chymru.[[cite:lfs-luau-coins]] Cafwyd y rhan fwyaf mewn un cae mawr i’r de o’r ffordd o eglwys Santes Catrin "
        "i’r brodordy, tua 259 metr wrth 150 metr, ac mae cymaint o ddarnau mewn un lle yn pwyntio at y farchnad ei hun.[[cite:lfs-luau-coins]]",
        "Daeth pethau bach eraill i’r golwg gyda hwy: crochenwaith canoloesol, sêl blwm oddi ar lythyr gan y Pab, tlws arian, "
        "tlws modrwy, clo pwrs, troellau gwerthyd i nyddu gwlân a phwysau plwm ar gyfer clorian y masnachwyr.[[cite:lfs-luau-coins]] "
        "Gollyngwyd pob un gan rywun a fu’n byw, yn gweithio neu’n prynu a gwerthu yn nhref y tywysogion.",
        "## Yr Hyn a Gafodd yr Archaeolegwyr",
        "Wedi’r darnau arian, daeth Ymddiriedolaeth Archaeolegol Gwynedd i edrych. Rhwng 1992 a 1997 arolygodd fwy na saith "
        "erw o gaeau â magnetomedr, sy’n gallu gweld ffosydd, aelwydydd a phyllau claddedig heb gloddio. Cafodd linell o hen "
        "lwybrau’n rhedeg o Henllys tua’r eglwys, ffiniau caeau, amlinellau lleiniau tai, ac arwyddion cryf a edrychai fel "
        "aelwydydd neu byllau sbwriel.[[cite:lfs-luau-coins]]",
        "Yna cloddiodd ffosydd prawf bychain, yn 1992 a 1994. Cafodd byllau, ffosydd, tyllau pyst pren a’r slot i drawst pren, a "
        "rhyw 450 o ddarnau o grochenwaith toredig, y rhan fwyaf o jygiau a photiau coginio o’r drydedd a’r bedwaredd ganrif ar "
        "ddeg, llawer wedi’u gwneud yn swydd Gaer a’u cludo yma dros y môr. Roedd cymaint ohonynt fel bod yn rhaid eu bod wedi’u "
        "torri ym mywyd beunyddiol cartrefi, nid wedi’u gwasgaru ar y caeau gyda’r tail.[[cite:lfs-luau-coins]] Yma, dan y "
        "dywarchen, mae ceginau pobl Llan-faes.",
        "Gyda’i gilydd mae’r darganfyddiadau’n adrodd stori glir. Gorweddai tref y tywysogion o amgylch eglwys Santes Catrin, "
        "gyda’i marchnad yn y caeau i’r de, ac o’r bedwaredd ganrif ar ddeg ymlaen mae’r darnau arian a’r potiau’n mynd yn "
        "brinnach ac yn brinnach, nes nad oedd ond ychydig o dai ar ôl wrth yr eglwys.[[cite:lfs-luau-coins]]",
        "## Siwan yn Dod Adref i Lan-faes",
        "Roedd Siwan, Joan yn Saesneg, yn ferch i’r Brenin John o Loegr ac yn wraig i Lywelyn Fawr. Am dros ddeng mlynedd ar "
        "hugain hi oedd ei bartner a’i lais yn llys Lloegr, eiriolwraig a allai ddadlau ei achos gerbron ei thad ac wedyn "
        "gerbron y Brenin Harri III ifanc.[[cite:bm-lloyd-joan]] Yn 1230 cymerodd Llywelyn y teitl Tywysog Aberffraw ac Arglwydd Eryri, a daeth hithau "
        "yn Arglwyddes Cymru.[[cite:g05-dwb-joan]]",
        "Bu farw yn Aber ar 2 Chwefror 1237. Cariwyd ei chorff dros "
        "Draeth Lafan a’i gludo mewn cwch i Fôn, i’r lan ger ei faenor yn Llan-faes, lle bendithiwyd mynwent newydd iddi.[[cite:lfs-lloyd-joan,lfs-brut]] "
        "Mae cronicl y tywysogion yn ei ddweud mewn geiriau plaen: ‘ac er anrhydedd iddi adeiladodd Llywelyn ab Iorwerth yno "
        "fynachlog i’r brodyr troednoeth, a elwir Llan-faes ym Môn.’[[cite:lfs-brut]] Cofnododd Samuel Lewis, yn ysgrifennu yn "
        "1833, iddi gael ei chladdu yno yn ôl ei dymuniad ei hun, ar lan y môr.[[cite:lfs-lewis-llanvaes]]",
        "Gwelodd J. E. Lloyd yn y claddu hwn yr arwydd cliriaf oll o’r cariad a’r ymddiriedaeth rhwng Llywelyn a Siwan ar "
        "ddiwedd ei hoes.[[cite:lfs-lloyd-joan]] Edrychai’r lle a ddewisodd yn syth dros y dŵr at Aber, lle bu hi farw, a gorweddai wrth ymyl tref brysuraf ei "
        "deyrnas.",
        "-> person-siwan.html | Siwan, Arglwyddes Cymru",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> event-llywelyn-marries-siwan.html | Llywelyn yn priodi Siwan",
        "## Brodyr Llan-faes",
        "Y brodyr a ddewisodd Llywelyn oedd y Ffransisgiaid, dilynwyr Sant Ffransis o Assisi, y brodyr troednoeth a fyw ar "
        "gardod ac a bregethai yn strydoedd y trefi. Hwy oedd y math mwyaf newydd o grefyddwyr yn Ewrop, a gyfrifid bryd hynny "
        "yn sancteiddiaf oll, a dim ond rhyw dair blynedd ar ddeg y buont ym Mhrydain. Ysgrifennodd Lloyd fod Llywelyn, ‘ym myd "
        "crefydd, fel ym myd gwleidyddiaeth, yn agored i ysgogiadau a syniadau newydd’.[[cite:lfs-lloyd-joan]] Gan fod brodyr yn "
        "byw yn rhannol ar gardod, ymsefydlent lle’r oedd pobl yn niferus, ac mae dewis Llywelyn o Lan-faes ynddo’i hun yn "
        "arwydd ei bod yn dref go iawn.[[cite:lfs-luau-town]]",
        "Sefydlwyd y brodordy tua 1237 a’i gysegru i Sant Ffransis, a chodwyd ei eglwys dros feddrod Siwan.[[cite:g05-monwales-llanfaes,lfs-lewis-llanvaes]] "
        "Daeth yn fan claddu i lawer o wŷr mawr dros dri chan mlynedd.[[cite:g05-gat-llanfaes]] Yn eu plith, yn ôl geiriau’r "
        "bardd Iolo Goch, roedd Goronwy ap Tudur o Benmynydd, a gladdwyd yno yn 1382.[[cite:g05-monwales-llanfaes]] Cafwyd teils llawr o’r bedwaredd ganrif ar ddeg o’r brodordy, rhai â deilen dderw "
        "neu fesen arnynt.[[cite:g05-monwales-llanfaes]]",
        "Safodd brodyr Llan-faes gyda’u pobl eu hunain. Pan gododd y Cymry dros Owain Glyndŵr, roedd y brodyr yn gefnogwyr cryf "
        "i’w achos, a chosbodd Harri IV hwy am hynny, gan ladd rhai o’r brodyr a chludo’r lleill ymaith.[[cite:bm-pennant-llanfaes]] "
        "Adferwyd y brodordy, a pharhaodd hyd 1538, adeg cau’r tai crefydd; roedd "
        "pedwar brawd yn byw yno bryd hynny.[[cite:g05-monwales-llanfaes]]",
        "## Elinor, y Dywysoges Olaf",
        "Bum mlynedd a deugain wedi Siwan, cariwyd tywysoges arall i Lan-faes. Roedd Elinor de Montfort, merch Simon de "
        "Montfort, wedi priodi Llywelyn ap Gruffudd, Tywysog Cymru, yng Nghaerwrangon yn 1278, wedi tair blynedd pan "
        "ddaliai brenin Lloegr hi’n gaeth yn Windsor. Fel Tywysoges Cymru ac Arglwyddes Eryri ysgrifennodd a dadleuodd dros ei gŵr, ac mae "
        "pump o’i llythyrau wedi goroesi.[[cite:g05-dwb-eleanor]]",
        "Ym Mehefin 1282, ynghanol y rhyfel olaf dros ryddid Gwynedd, bu farw Elinor wrth eni eu merch Gwenllian. Dywed y "
        "cronicl iddi gael ei ‘chladdu yng nghabidyldy’r brodyr troednoeth yn Llan-faes ym Môn’.[[cite:lfs-brut,lfs-lloyd-eleanor]] "
        "Felly gorweddai gwraig y tywysog olaf yn y tŷ a gododd y Llywelyn cyntaf i’w wraig ei hun. Chwe mis yn ddiweddarach "
        "bradychwyd a lladdwyd Llywelyn ei hun ger Llanfair-ym-Muallt, ac aed â Gwenllian fach ymaith i dreulio’i hoes yn lleian yn "
        "Sempringham.[[cite:lfs-lloyd-eleanor,g05-dwb-llew2]]",
        "-> person-eleanor-de-montfort.html | Elinor de Montfort, Tywysoges Cymru",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> person-gwenllian-ferch-llywelyn.html | Gwenllian ferch Llywelyn",
        "-> person-john-of-wales.html | Siôn o Gymru, cyfryngwr Ffransisgaidd 1282",
        "## Symud y Dref",
        "Wedi marw Llywelyn yn 1282 cymerodd Edward I Wynedd. Yn 1294 cododd y Cymry eto dan Fadog ap Llywelyn, ac roedd Môn yng "
        "nghalon y gwrthryfel.[[cite:bm-lewis-beaumaris]] Pan ddaeth i ben, dechreuodd Edward gastell newydd ym Miwmares yn 1295, filltir yn unig o "
        "Lan-faes, a sefydlu tref Seisnig newydd wrth ei ymyl i gymryd ei masnach.[[cite:lfs-luau-town]] Roedd eglwys a thŷ’r "
        "brodyr wedi’u dinistrio yn yr ymladd, a’u tiroedd wedi’u hanrheithio.[[cite:bm-pennant-llanfaes]]",
        "Er mwyn i dref Edward ffynnu, roedd rhaid i hen dref y tywysogion fynd. Symudwyd y rhan fwyaf o fwrdeisiaid Llan-faes "
        "ar draws Môn i Rosyr, hen lys cwmwd Menai, lle gwnaed bwrdeistref newydd iddynt a ddaeth i’w galw’n Niwbwrch.[[cite:lfs-luau-town,g05-gat-llanfaes]] "
        "Nid oeddent am fynd.[[cite:g05-gat-llanfaes]] Erbyn 1301 roedd siryf Môn yn ysgrifennu am renti o Lan-faes na ellid "
        "eu casglu mwyach, am leiniau tai gwag, ac am lain wag yn yr hen farchnadfa.[[cite:lfs-luau-town]]",
        "Aeth pobl Llan-faes â’u crefft a’u masnach gyda hwy, a thyfodd Niwbwrch yn dref yn ei hawl ei hun, gyda gild masnach "
        "a’i haelodau seneddol ei hun mewn canrifoedd diweddarach.[[cite:bm-pennant-newborough]] Ond roedd y porthladd prysur ar "
        "y Fenai, marchnad y ceiniogau arian, wedi mynd.",
        "-> event-from-llanfaes-to-newborough.html | O Lan-faes i Niwbwrch",
        "-> event-madog-ap-llywelyns-revolt.html | Gwrthryfel Madog ap Llywelyn",
        "-> place-beaumaris.html | Castell Biwmares",
        "## Yr Arch wrth y Nant",
        "Pan gaewyd y brodordy yn 1538 tynnwyd ei adeiladau i lawr, ac aed â llwythi cychod o gerrig da ymaith, i adeiladu ym "
        "Miwmares yn ôl pob tebyg.[[cite:g05-gat-llanfaes]] Bu eglwys y brodordy fyw am gyfnod yn ysgubor, ond roedd wedi mynd "
        "erbyn 1866.[[cite:lfs-luau-friary]] Aeth y safle i deulu White, a gododd dŷ yno yn 1623 o’r enw y Friary, a gosod uwch "
        "ei borth arfau Collwyn ap Tangno, arglwydd Eifionydd ac Ardudwy, yr hawlient eu bod yn disgyn ohono.[[cite:lfs-lewis-llanvaes]]",
        "Rhwygwyd arch garreg Siwan, â’i phen cerfiedig o arglwyddes yn gwisgo coron, o’i lle.[[cite:lfs-lloyd-joan]] Am dros "
        "ddwy ganrif a hanner gorweddai wrth nant fach ar y fferm a’i defnyddio’n gafn i geffylau yfed ohono, nes i’r Arglwydd "
        "Bulkeley ei chludo i’w barc yn Baron Hill a’i gosod dan fwa.[[cite:lfs-lewis-llanvaes,bm-pennant-llanfaes]] Heddiw mae’r "
        "caead cerfiedig mawr yn eglwys y Santes Fair a Sant Nicolas ym Miwmares, lle mae’r rhan fwyaf o bobl yn dal i’w "
        "adnabod fel carreg Siwan.[[cite:g05-dwb-joan,g05-monwales-llanfaes]]",
        "Yn 1991 cloddiodd Ymddiriedolaeth Archaeolegol Gwynedd ar safle’r brodordy wrth y lan. Cafodd gladdedigaethau, sylfeini’r "
        "mur a redai o amgylch y brodordy, a hen ffordd yn arwain i fyny at eglwys Santes Catrin.[[cite:lfs-luau-friary]] Mae "
        "pobl y brodordy yno o hyd, dan y caeau wrth y môr.",
        "## Llan-faes Heddiw",
        "Lle bach a thawel yw Llan-faes bellach. Ailgodwyd eglwys Santes Catrin yn y bedwaredd ganrif ar bymtheg ar yr hen "
        "safle, gyda thŵr tal a godwyd yn 1811.[[cite:lfs-luau-coins,lfs-lewis-llanvaes]] Mae ei phedair ffordd yn dal i gwrdd "
        "wrth yr eglwys, yn union fel pan oedd hon yn galon tref brysur.[[cite:lfs-luau-coins]] Yn yr Ail Ryfel Byd daeth safle’r "
        "brodordy’n weithfeydd peirianneg, yn brysur â gwaith rhyfel.[[cite:g05-gat-llanfaes]]",
        "Safwch wrth yr eglwys ac edrych dros y Fenai at y mynyddoedd, a gallwch ddychmygu’r hyn a fu yma: llys y tywysogion ar "
        "y gefnen uwchben, y farchnad yn llawn masnachwyr islaw, cychod y fferi’n mynd a dod i Aber, ac, i lawr wrth y lan, y "
        "brodyr yn canu dros enaid Siwan, Arglwyddes Cymru. Llan-faes oedd lle cyfarfu Gwynedd â’r byd ehangach, a lle rhoddodd "
        "ei thywysogion eu tywysogesau i orffwys.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> town-beaumaris.html | Biwmares, y dref",
        "-> town-newborough.html | Niwbwrch, y dref",
        "-> place-penmon.html | Penmon, priordy Sant Seiriol",
        "-> place-llys-nefyn.html | Llys Nefyn, llys Dinllaen",
    ],
)
