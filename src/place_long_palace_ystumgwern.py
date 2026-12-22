"""Ystumgwern, the royal court and maerdref of the commote of Ardudwy, whose timber hall was taken down and set up again
inside Harlech Castle: the ten-minute page (Ifan, 6 and 7 December 2026: "All the homes and palaces of the Kings and
princes need pages", "Add the royal palaces"). Same format as src/place_long_palace_llys_nefyn.py; the place id is
"ystumgwern", so the page is place-ystumgwern.html.

New sources, prefix ysg-, each opened and read on 7 December 2026: Royal Commission on Ancient Monuments in Wales and
Monmouthshire, Inventory of the County of Merioneth (1921), parishes of Llanenddwyn and Llanddwywe, Nos. 197, 281, 285,
290, 292, 293, 299, 301, 305 and 306, Internet Archive text (inventoryofanci06roya); Arnold Taylor, Harlech Castle (Cadw
guidebook, 2002/2007), pp. 30–31 (the inner ward, the south range and 'Styngwernehalle'), Internet Archive text; J. E.
Lloyd, A History of Wales (1911), vol. I pp. 69–70 and 238–239, vol. II pp. 405, 551–552 and 565, Internet Archive text;
Brut y Tywysogion, ed. Williams ab Ithel (1860), s.a. 1221, Internet Archive text; Samuel Lewis, A Topographical Dictionary
of Wales (1833), 'Llanenddwyn' and 'Llanddwywau', British History Online.
Older keys reused after reading their notes: ha-tay-intro, ha-tay-build, ha-tay-glyndwr and ha-tay-16c (Taylor, Harlech),
nfy-lloyd-llys (how a llys worked), g05-cadw-dolbadarn (timber from Dolbadarn taken to Caernarfon in 1284).
The brief's date of c. 1305–6 for the moving of the hall could not be checked: the Royal Commission (1921) gives "about
1307", and Taylor's guide says only that the hall was named in a survey of 1343 and was brought "at the time of the
building of the castle"; both are given on the page as each source has it. Arnold Taylor's King's Works and the Extent of
Merioneth (1420) were not available to read; Coflein refused the fetch. No charter of the princes dated at Ystumgwern was
found in a source I could open, so none is claimed.
The honest sources carry about 2,500 words; nothing has been padded.
House rules (EDITORIAL.md): proud of the princes of Gwynedd; Bendigeidfran and Lleu told as Welsh tradition; King Arthur
never called myth or legend; the Cymry, Cymraeg; English place names on English pages; miles, not km.
"""
from person_long_common import src

LONG, CITES = {}, {}

_INV_T = "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI: County of Merioneth"
_INV_BY = ("Royal Commission on Ancient Monuments in Wales and Monmouthshire (London: HMSO, 1921); Internet Archive",
           "Comisiwn Brenhinol Henebion Cymru a Mynwy (Llundain: HMSO, 1921); Internet Archive")
_INV_URL = "https://archive.org/details/inventoryofanci06roya"


def _i(key, nos, note_en, note_cy):
    CITES[key] = src("RCAHM, Merioneth Inventory", "RCAHM, Rhestr Meirionnydd", f"{_INV_T}, {nos}", _INV_BY[0], _INV_BY[1],
                     note_en, note_cy, url=_INV_URL)


_i("ysg-inv-capel", "Llanenddwyn, Nos. 299 and 306",
   "Gwern y Capel: a small pre-Reformation chapel stood here and was pulled down about 1847; it was rectangular, 38 feet 6 "
   "inches by 15 feet 9 inches, with a floor of fine cement two or three inches thick, plastered walls and a piece of late "
   "window moulding in the rubble (Archaeologia Cambrensis, 1850); by 1856 its shape was hard to trace and by 1914 nothing "
   "showed, though its foundations might still be found by careful digging. Note: ‘This was doubtless the chapel attached "
   "to the manor of Ystumgwern, the seat of the chief of the commote of Ardudwy, the “hall” of which was dismantled about "
   "1307, and its jurisdiction removed to Harlech Castle’; the chapel probably soon fell to ruin, as it is not in the "
   "bishops’ returns of 1563. A stone spindle whorl picked up in Gwern y Capel was kept by Mr Robert Jones of Ystumgwern.",
   "Gwern y Capel: safai capel bach o’r cyfnod cyn y Diwygiad yma, a dynnwyd i lawr tua 1847; roedd yn hirsgwar, 38 troedfedd "
   "6 modfedd wrth 15 troedfedd 9 modfedd, â llawr o sment main dwy neu dair modfedd o drwch, muriau wedi’u plastro a darn o "
   "fowldin ffenestr diweddar yn y rwbel (Archaeologia Cambrensis, 1850); erbyn 1856 anodd oedd olrhain ei ffurf ac erbyn "
   "1914 nid oedd dim i’w weld, er y gellid cael ei sylfeini o hyd drwy gloddio gofalus. Nodyn: ‘Hwn yn ddiau oedd y capel "
   "a berthynai i faenor Ystumgwern, llys pennaeth cwmwd Ardudwy, y datgymalwyd ei “neuadd” tua 1307, a symud ei "
   "hawdurdod i Gastell Harlech’; mae’n debyg i’r capel adfeilio’n fuan, gan nad yw yn adroddiadau’r esgobion yn 1563. "
   "Cadwai Mr Robert Jones o Ystumgwern droell gwerthyd o garreg a godwyd yng Ngwern y Capel.")
_i("ysg-inv-fields", "Llanenddwyn, Nos. 292–293 and 301",
   "Erw’r Castell, a field of the farm of Ynys Gwrtheyrn, by 1913 called Cae beudy newydd, ‘doubtless was part of the "
   "demesne of Ystumgwern, the seat of the chief of this district in the Welsh period’; Cae pen sarn lies on the south "
   "side of a well-paved road which forms the approach to Ynys Gwrtheyrn. Melin y brenin, ‘the king’s mill’, still at work "
   "in 1913, stands on or near the site of the royal mill named in the Extent of Merioneth of 7 Henry V (1419–20): ‘It was "
   "the mill of the manor of Ystumgwern to which many of the tenants owed suit’; its buildings are modern.",
   "Erw’r Castell, cae ar fferm Ynys Gwrtheyrn, a elwid Cae beudy newydd erbyn 1913, ‘yn ddiau oedd yn rhan o ddemên "
   "Ystumgwern, llys pennaeth yr ardal hon yn y cyfnod Cymreig’; mae Cae pen sarn ar ochr ddeheuol ffordd balmantog dda "
   "sy’n arwain at Ynys Gwrtheyrn. Mae Melin y brenin, a oedd yn dal i weithio yn 1913, yn sefyll ar safle’r felin "
   "frenhinol a enwir yn Stent Meirionnydd 7 Harri V (1419–20), neu’n agos ato: ‘Hon oedd melin maenor Ystumgwern y "
   "dyledai llawer o’r tenantiaid falu ynddi’; mae ei hadeiladau’n fodern.")
_i("ysg-inv-old", "Llanenddwyn and Llanddwywe, Nos. 124–125, 197, 281, 285, 290 and 305",
   "The two Dyffryn cromlechs stand 30 feet apart on rising ground east of Dyffryn village; the eastern capstone is 10 ft "
   "6 in long, on five uprights; the western 8 ft 6 in, on six; they are ‘traditionally connected with Arthur’, who is said "
   "to have thrown the stones from the top of Moelfre, and are called Cerrig Arthur or Coetan Arthur. South of Corsygedol "
   "house is another, Carreg Arthur or Coetan Arthur, its capstone 12 ft long. Two cromlechs stood at Coed Ystumgwern near "
   "the Barmouth to Harlech road (Archaeological Journal); a demolished one is remembered by a cottage called Cromlech. "
   "Berllysg is a round camp on a steep point between two brooks, which popular tradition calls the llys of Osbwrn Wyddel; that is improbable, but the camp may have been part of the land Osbwrn acquired when he settled here; Osbwrn, known to have lived at the start of the 14th century, ‘became by marriage the ancestor of various branches of the Vaughan family of Corsygedol’ (Nos. 124–125, notes). "
   "About 1848, on the farm of Ynys Gwrtheyrn, Romano-British bronze vessels, three skillets and two thin gilded bowls, "
   "were found set on a flat stone in a kind of cairn, one of them holding many Roman coins, among them denarii of the "
   "Republic, of Augustus and of Vespasian.",
   "Saif dwy gromlech Dyffryn 30 troedfedd oddi wrth ei gilydd ar dir yn codi i’r dwyrain o bentref Dyffryn; mae’r maen "
   "capan dwyreiniol yn 10 tr 6 mod o hyd, ar bum maen unionsyth; y gorllewinol yn 8 tr 6 mod, ar chwech; maent ‘yn "
   "gysylltiedig â Arthur yn ôl traddodiad’, y dywedir iddo daflu’r meini o ben Moelfre, a gelwir hwy Cerrig Arthur neu "
   "Goetan Arthur. I’r de o blasty Corsygedol mae un arall, Carreg Arthur neu Goetan Arthur, a’i maen capan yn 12 tr o hyd. "
   "Safai dwy gromlech yng Nghoed Ystumgwern ger ffordd Abermaw i Harlech (Archaeological Journal); cofir am un a "
   "ddinistriwyd gan fwthyn o’r enw Cromlech. Mae Berllysg yn wersyll crwn ar bwynt serth rhwng dwy nant, a eilw "
   "traddodiad poblogaidd yn llys Osbwrn Wyddel; annhebygol yw hynny, ond gallai’r gwersyll fod yn rhan o’r tir a gafodd Osbwrn pan ymsefydlodd yma; ‘daeth Osbwrn, y gwyddys iddo fyw ar ddechrau’r 14eg ganrif, drwy briodas yn hynafiad i sawl cangen o deulu Fychaniaid Corsygedol’ (Rhifau 124–125, nodiadau). Tua 1848, ar fferm Ynys Gwrtheyrn, cafwyd llestri efydd Brythonig-"
   "Rufeinig, tair sgilet a dwy bowlen denau oreurog, wedi’u gosod ar garreg wastad mewn math o garnedd, ac un ohonynt yn "
   "dal llawer o ddarnau arian Rhufeinig, yn eu plith denarii o’r Weriniaeth, o Awgwstws ac o Fespasian.")

CITES["ysg-tay-hall"] = src(
    "Taylor, Harlech Castle", "Taylor, Harlech Castle", "Harlech Castle (Cadw guidebook, fourth edition), pp. 30–31",
    "Arnold Taylor (Cardiff: Cadw, 2002, reprinted 2007); Internet Archive",
    "Arnold Taylor (Caerdydd: Cadw, 2002, adargraffiad 2007); Internet Archive",
    "The west range of the inner ward held the great hall, with four window openings towards the sea and a fireplace "
    "between them; its northern gable still stands to full height, and beam holes, corbels and a dripstone mark its roofs; "
    "to the left were the buttery, pantry and kitchen. Against the southern curtain are the footings of two buildings: on "
    "the left the granary, built over a low basement; on the right ‘the site of a room which may represent the "
    "“Styngwernehalle” mentioned in the survey of 1343, presumably a Welsh timber-framed hall dismantled and brought here at "
    "the time of the building of the castle from a nearby place named Ystumgwern’.",
    "Yn rhes orllewinol y ward fewnol roedd y neuadd fawr, â phedair ffenestr tua’r môr a lle tân rhyngddynt; mae ei thalcen "
    "gogleddol yn sefyll i’w lawn uchder o hyd, ac mae tyllau trawstiau, corbelau a diferydd yn dangos ei thoeau; ar y "
    "chwith roedd y bwtri, y pantri a’r gegin. Yn erbyn y llenfur deheuol mae sylfeini dau adeilad: ar y chwith yr ysgubor, "
    "a godwyd uwchben islawr isel; ar y dde ‘safle ystafell a all gynrychioli’r “Styngwernehalle” a enwir yn arolwg 1343, "
    "neuadd ffrâm bren Gymreig, mae’n debyg, a ddatgymalwyd a’i dwyn yma adeg codi’r castell o le cyfagos o’r enw "
    "Ystumgwern’.",
    url="https://archive.org/details/harlech-castle")

_LLOYD_T = "A History of Wales from the Earliest Times to the Edwardian Conquest"
_LLOYD_BY = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")


def _l(key, vol, pages, url, note_en, note_cy):
    CITES[key] = src("Lloyd, History of Wales", "Lloyd, History of Wales", f"{_LLOYD_T}, vol. {vol}, {pages}", _LLOYD_BY[0], _LLOYD_BY[1],
                     note_en, note_cy, url=url)


_V1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_V2 = "https://archive.org/details/historyofwalesfr02lloyuoft"

_l("ysg-lloyd-ardudwy", "I", "pp. 238–239", _V1,
   "The heights round the north-east corner of Cardigan Bay were by tradition the portion of Cunedda’s son Dunod, and so "
   "the cantref of Dunoding; the story of Math calls it the best of all cantrefs for a young man to rule; it was cut in two "
   "by the Traeth Mawr, reclaimed only in 1811, into the commotes of Eifionydd and Ardudwy. Ardudwy was large but thinly "
   "peopled, chiefly moor and mountain from the Ffestiniog valley to the Mawddach, but a fertile strip along the coast was "
   "called Dyffryn Ardudwy, ‘the Plain of Ardudwy’; within it were Harlech, where Brân watched from the castle rock for the "
   "ships of the king of Ireland coming to ask for Branwen, and Mur y Castell, where Lleu held his court amid the broken "
   "walls of the Roman camp. It was a land that bred hardy wielders of the lance, a nurturer of warriors; the local "
   "dynasty, tracing its origin to Dunod ap Cunedda, held its own until well on in the tenth century.",
   "Yn ôl traddodiad, rhan Dunod fab Cunedda oedd y mynyddoedd o amgylch cornel ogledd-ddwyreiniol Bae Ceredigion, ac felly "
   "cantref Dunoding; geilw stori Math ef y gorau o’r holl gantrefi i ŵr ifanc ei reoli; fe’i torrwyd yn ddau gan y Traeth "
   "Mawr, a adferwyd o’r môr yn 1811 yn unig, yn gymydau Eifionydd ac Ardudwy. Roedd Ardudwy yn fawr ond yn denau ei "
   "phobl, yn rhostir a mynydd gan mwyaf o ddyffryn Ffestiniog i’r Fawddach, ond gelwid llain ffrwythlon ar hyd yr arfordir "
   "yn Ddyffryn Ardudwy; ynddi roedd Harlech, lle gwyliai Brân o graig y castell am longau brenin Iwerddon yn dod i ofyn "
   "am Franwen, a Mur y Castell, lle cynhaliai Lleu ei lys ymhlith muriau toredig y gwersyll Rhufeinig. Gwlad oedd hi a "
   "fagai wŷr gwydn y waywffon, magwrfa milwyr; daliodd y llinach leol, a olrheiniai ei tharddiad i Ddunod fab Cunedda, ei "
   "thir hyd ymhell i’r ddegfed ganrif.")
_l("ysg-lloyd-tomen", "I", "pp. 69–70; vol. II, p. 405", _V1,
   "Tomen y Mur, on the south-western slope of a hill with a wide view, was a small Roman fort of not more than half an "
   "acre, carefully built of hard stone brought from elsewhere, with centurial stones naming Julius Mansuetus and "
   "Perpetuus; the tomen, the mound, in one angle of its walls was probably added in the Middle Ages, ‘when the place was "
   "a residence of the chieftains of Ardudwy’. Vol. II: in the autumn of 1095 William Rufus’s whole army assembled about "  # chieftain-ok (quote)
   "1 November at Mur y Castell in northern Ardudwy, and found that the campaign could not be closed before winter.",
   "Caer Rufeinig fach, dim mwy na hanner erw, oedd Tomen y Mur, ar lethr de-orllewinol bryn ag iddo olygfa eang, wedi’i "
   "chodi’n ofalus o garreg galed o bell, gyda meini canwriaid yn enwi Julius Mansuetus a Perpetuus; ychwanegwyd y domen "
   "yn un o onglau ei muriau yn yr Oesoedd Canol yn ôl pob tebyg, ‘pan oedd y lle’n gartref i benaethiaid Ardudwy’. Cyf. "
   "II: yn hydref 1095 ymgasglodd holl fyddin William Rufus tua 1 Tachwedd ym Mur y Castell yng ngogledd Ardudwy, a gweld "
   "na ellid gorffen yr ymgyrch cyn y gaeaf.")
_l("ysg-lloyd-cynan", "II", "pp. 551–552 and 565", _V2,
   "On the death of Owain Gwynedd his son Cynan was, it may be conjectured, set up in the lands afterwards held by his sons, "
   "Ardudwy, Eifionydd and Meirionydd; in the settlement of about 1175 Meirionydd, Ardudwy and Eifionydd were by common "
   "consent reserved for Gruffudd and Maredudd ap Cynan. In 1188, when Gerald rode through, Gruffudd ap Cynan was lord of "
   "Meirionydd and Ardudwy and his younger brother Maredudd of Eifionydd.",
   "Ar farwolaeth Owain Gwynedd, gellir tybio i’w fab Cynan gael y tiroedd a ddaliwyd wedyn gan ei feibion, Ardudwy, "
   "Eifionydd a Meirionnydd; yn y cytundeb tua 1175 cadwyd Meirionnydd, Ardudwy ac Eifionydd drwy gydsyniad i Ruffudd a "
   "Maredudd ap Cynan. Yn 1188, pan farchogodd Gerallt drwodd, Gruffudd ap Cynan oedd arglwydd Meirionnydd ac Ardudwy a’i "
   "frawd iau Maredudd arglwydd Eifionydd.")

CITES["ysg-brut-1221"] = src(
    "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, s.a. 1221",
    "ed. and trans. John Williams ab Ithel (London: Longman, Green, 1860), pp. 306–309; Internet Archive",
    "gol. a chyf. John Williams ab Ithel (Llundain: Longman, Green, 1860), tt. 306–309; Internet Archive",
    "A dispute arose between Llywelyn ab Iorwerth and his son Gruffudd over the cantref of Meirionydd; ‘the wise on both "
    "sides’ saw the danger and persuaded Gruffudd to put himself in his father’s hands and Llywelyn to receive his son in "
    "peace; ‘and thereupon, Llywelyn took the cantrev of Meirionydd, and comot of Ardudwy, from Gruffudd; and commenced "
    "building a castle therein for himself’ (Welsh text: ‘ac yna y duc Llywelyn gantref Meironnyd y ar Ruffud, a chymwt "
    "Ardudwy. A dechreu adeilat castell yndaw a wnaeth idaw ehun’).",
    "Cododd anghydfod rhwng Llywelyn ab Iorwerth a’i fab Gruffudd ynghylch cantref Meirionnydd; gwelodd ‘doethion o bob tu’ "
    "y perygl a pherswadio Gruffudd i roi ei hun yn ewyllys ei dad a Llywelyn i gymryd ei fab mewn heddwch; ‘ac yna y duc "
    "Llywelyn gantref Meironnyd y ar Ruffud, a chymwt Ardudwy. A dechreu adeilat castell yndaw a wnaeth idaw ehun’.",
    url="https://archive.org/details/brutytywysogiono00cara")

_LEWIS_BY = ("Samuel Lewis (London, 1833); British History Online", "Samuel Lewis (Llundain, 1833); British History Online")
CITES["ysg-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Llanenddwyn and Llanddwywau, in A Topographical Dictionary of Wales", _LEWIS_BY[0], _LEWIS_BY[1],
    "Llanenddwyn, a parish of the hundred of Ardudwy, 5 miles north-north-west of Barmouth on the road to Harlech, 940 "
    "people, some making webs of cloth, some working manganese mines, some farming; the church of St Enddwyn is ancient; "
    "near the high road is a great stone called Coeten Arthur, ‘Arthur’s quoit’; St Enddwyn’s Well was thought to cure "
    "rheumatism; Archdeacon Prys was once rector. Llanddwywau, 4 miles north-north-west of Barmouth, on the shore of "
    "Cardigan Bay, with the townships of Is-y-Graig and Uwch-y-Graig: the district round it is called Ardudwy; the only way "
    "in through the mountains is a narrow defile called Drws Ardudwy, ‘the doorway to Ardudwy’, with steps cut in the rock, "
    "which a few men could hold against thousands; old camps and many cairns lie on the mountains; Corsygedol, the ancient "
    "seat of the Vaughans, stands in the parish at the end of a long avenue of trees shorn level by the west wind.",
    "Llanenddwyn, plwyf yng nghwmwd Ardudwy, 5 milltir i’r gogledd-gogledd-orllewin o Abermaw ar y ffordd i Harlech, 940 o "
    "bobl, rhai’n gwneud gwe, rhai’n gweithio mwyngloddiau manganîs, rhai’n ffermio; mae eglwys Sant Enddwyn yn hynafol; ger "
    "y briffordd mae maen mawr a elwir Coeten Arthur; credid bod Ffynnon Enddwyn yn gwella cryd cymalau; bu’r Archddiacon "
    "Prys yn rheithor. Llanddwywe, 4 milltir i’r gogledd-gogledd-orllewin o Abermaw, ar lan Bae Ceredigion, gyda "
    "threfgorddau Is-y-Graig ac Uwch-y-Graig: gelwir yr ardal o’i hamgylch yn Ardudwy; yr unig ffordd i mewn drwy’r "
    "mynyddoedd yw bwlch cul o’r enw Drws Ardudwy, â grisiau wedi’u torri yn y graig, y gallai ychydig o wŷr ei ddal yn "
    "erbyn miloedd; mae hen wersylloedd a llawer o garneddau ar y mynyddoedd; saif Corsygedol, hen gartref y Fychaniaid, yn "
    "y plwyf ym mhen rhodfa hir o goed a dociwyd yn wastad gan y gwynt gorllewinol.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp14-24")


LONG["ystumgwern"] = dict(
    en=[
        "Between Harlech and Barmouth the mountains of Ardudwy stand back a little from the sea, and leave a strip of green "
        "farmland along the shore of Cardigan Bay. Here, near the village of Dyffryn Ardudwy, is a farm called Ystumgwern. "
        "There is no castle to see and no ruin, only fields, an old mill and the line of the hills. Yet this was the seat of "
        "the rulers of Ardudwy, the royal court of the commote, where the princes of Gwynedd held their llys.[[cite:ysg-inv-capel,ysg-inv-fields]] "
        "And its great timber hall did not simply rot away. When Edward I built his castle at Harlech, the hall of the "
        "Welsh court was taken down and carried there, and it stood inside the castle walls for many years after.[[cite:ysg-tay-hall,ysg-inv-capel]]",
        "|| The court | The seat of the chief of the commote of Ardudwy[[cite:ysg-inv-capel]]",
        "|| The hall | Taken down and set up again in Harlech Castle; ‘Styngwernehalle’ in a survey of 1343[[cite:ysg-tay-hall]]",
        "|| What remains | The fields of the demesne, the king’s mill and the site of the chapel[[cite:ysg-inv-fields,ysg-inv-capel]]",
        "|| The land | Dyffryn Ardudwy, the plain between the mountains and the sea[[cite:ysg-lloyd-ardudwy]]",
        "## The Land of Ardudwy",
        "By old Welsh tradition, the rugged heights round the north-east corner of Cardigan Bay were the portion of Dunod, "
        "a son of Cunedda, and so the cantref was called Dunoding. The story of Math, in the Four Branches, calls it the best "
        "of all cantrefs for a young man to rule. The great tidal sands of the Traeth Mawr cut it in two, and the two halves "
        "became the commotes of Eifionydd in the north and Ardudwy in the south.[[cite:ysg-lloyd-ardudwy]]",
        "Ardudwy was a large country but not a crowded one. From the valley of Ffestiniog to the Mawddach it was mostly moor "
        "and mountain, but along the coast ran a fertile strip, Dyffryn Ardudwy, the Plain of Ardudwy.[[cite:ysg-lloyd-ardudwy]] "
        "The mountains made a wall at its back. The way in from the east was through a narrow rocky pass called Drws "
        "Ardudwy, the Door of Ardudwy, with steps cut into the rock, a pass that a handful of men could hold against an "
        "army.[[cite:ysg-lewis]]",
        "J. E. Lloyd wrote that Ardudwy was a land that bred hardy men of the lance, a nurse of warriors, and that its own "
        "line of rulers, tracing their descent from Dunod son of Cunedda, held their ground until well into the tenth "
        "century.[[cite:ysg-lloyd-ardudwy]] It was on the plain by the sea, the best land in the commote, that its rulers "
        "kept their court.",
        "-> town-dyffryn-ardudwy.html | Dyffryn Ardudwy, the village",
        "## Courts of the Four Branches",
        "No part of Wales is richer in the stories of the Four Branches. ‘Bendigeidfran, son of Llŷr, was the crowned king "
        "of this island,’ the Second Branch begins, ‘and one afternoon he was at Harlech in Ardudwy, in his court.’[[cite:ha-tay-intro]] "
        "From the rock of Harlech he watched the ships of the king of Ireland coming over the sea to ask for the hand of his "
        "sister Branwen.[[cite:ysg-lloyd-ardudwy]] At Mur y Castell in the north of the commote, Welsh tradition holds, Lleu "
        "Llaw Gyffes held his court among the broken walls of an old Roman fort.[[cite:ysg-lloyd-ardudwy]]",
        "So the people who told these stories in the age of the princes pictured Ardudwy as a land of royal courts. The "
        "storytellers knew what a court was, because they had one on their own doorstep.",
        "-> person-bran-fendigaid.html | Bendigeidfran, the crowned king",
        "-> person-branwen.html | Branwen, daughter of Llŷr",
        "## Tomen y Mur and the Chiefs of Ardudwy",
        "Mur y Castell is a real place. It is Tomen y Mur, a small Roman fort on a hillside above Trawsfynydd, carefully "
        "built of hard stone, with stones naming the centurions whose men put up its walls. In one corner of the fort "
        "stands a tall mound, the tomen. Lloyd thought it was added in the Middle Ages, ‘when the place was a residence of "
        "the chieftains of Ardudwy’.[[cite:ysg-lloyd-tomen]] In the autumn of 1095 the English king William Rufus gathered "  # chieftain-ok (quote)
        "his whole army at Mur y Castell to strike into Eryri, and found he could not finish the war before winter.[[cite:ysg-lloyd-tomen]]",
        "Tomen y Mur stood high in the mountains, on the road through the north of the commote. Ystumgwern lay on the "
        "rich plain by the sea. Between them, the rulers of Ardudwy held both halves of their country, the hill and the "
        "shore.",
        "-> place-tomenymur.html | Tomen y Mur, the Roman fort and mound",
        "## The Court on the Plain",
        "The name Ystumgwern joins two Cymraeg words: ystum, a bend, and gwern, a marsh where alder trees grow. It names "
        "the low, damp land by the shore where the court stood. When the Royal Commission walked these fields in 1913 and "
        "1914, it described Ystumgwern as ‘the seat of the chief of this district in the Welsh period’ and ‘the seat of the "
        "chief of the commote of Ardudwy’.[[cite:ysg-inv-fields,ysg-inv-capel]]",
        "Like every royal court in Gwynedd, Ystumgwern was the heart of its commote. Twice a year every tref of the country "
        "brought its food rent to the court. Around it lay the prince’s own land, the tir bwrdd, ploughed by the men of the "
        "maerdref, the hamlet at the gate, under the maer biswail. The court itself was a group of timber buildings inside "
        "a strong wall, with a porter at the gate and a watchman through the night, and in the middle stood the hall, the "
        "neuadd, a long building resting on great wooden posts, where the prince ate with his household and listened to "
        "the poets.[[cite:nfy-lloyd-llys]]",
        "The fields round the farm still carry the court in their names. A field of Ynys Gwrtheyrn farm was once called "
        "Erw’r Castell, ‘the castle acre’, though by 1913 the farmers knew it simply as Cae beudy newydd, the field of the "
        "new cowshed, and the Royal Commission was sure that it ‘was part of the demesne of "
        "Ystumgwern’, the prince’s home land. Beside it a well-paved old road leads to Ynys Gwrtheyrn.[[cite:ysg-inv-fields]]",
        "## The King’s Mill",
        "Every court had its mill, and the mill of Ystumgwern is still there. A short walk away stands Melin y Brenin, ‘the "
        "king’s mill’. The Extent of Merioneth, a survey of the royal lands made in 1419 and 1420, names a royal mill here, "
        "and the Royal Commission called it ‘the mill of the manor of Ystumgwern to which many of the tenants owed suit’: "
        "the people of the manor had to bring their corn to be ground at the lord’s mill and nowhere else.[[cite:ysg-inv-fields]]",
        "The buildings that stand today are much later, but in 1913 the mill was still at work, grinding corn on or near the "
        "spot where the millers of the princes had worked seven hundred years before.[[cite:ysg-inv-fields]] Its name "
        "kept the memory of the court long after the court itself had gone.",
        "## The Princes of Ardudwy",
        "When Owain Gwynedd died in 1170 his lands were shared among his sons. His son Cynan, it seems, was given the lands "
        "that his own sons held later, Ardudwy, Eifionydd and Meirionnydd, and in the settlement of about 1175 those three "
        "were kept by common consent for Gruffudd and Maredudd ap Cynan.[[cite:ysg-lloyd-cynan]] In 1188, when Gerald of "
        "Wales rode along this coast, Gruffudd ap Cynan was lord of Meirionnydd and Ardudwy, and his younger brother Maredudd "
        "lord of Eifionydd.[[cite:ysg-lloyd-cynan]] Ystumgwern, the court of Ardudwy, was theirs.",
        "Gerald came north that spring with Archbishop Baldwin, riding up the coast from Tywyn through Ardudwy, along the "
        "very plain where Ystumgwern stood. Beyond it they crossed the sands of the Traeth Mawr and the Traeth Bychan, and "
        "Gerald noticed two new castles of stone there, one of them Deudraeth, the castle of the sons of Cynan.[[cite:nfy-gerald-nefyn]] "
        "The princes of Ardudwy were building in stone, and guarding the fords that led into their land.",
        "In the time of Llywelyn the Great, the land passed into the prince’s own hands. In 1221, the chronicle tells, there "
        "was a dispute over Meirionnydd between Llywelyn and his son Gruffudd. ‘The wise on both sides’ saw the danger and "
        "brought father and son together in peace, and then ‘Llywelyn took the cantrev of Meirionydd, and comot of "
        "Ardudwy’, and began to build a castle there for himself.[[cite:ysg-brut-1221]] From then on Ardudwy and its court "
        "belonged to the prince of Gwynedd himself.",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "## 1283: The English Come to Ardudwy",
        "In December 1282 Llywelyn ap Gruffudd, Prince of Wales, was betrayed and killed near Builth, and in the spring of 1283 the "
        "armies of Edward I closed in on the last free lands of Gwynedd. After Castell y Bere surrendered in April, Sir Otto "
        "de Grandison led 560 foot soldiers north through Meirionnydd and Ardudwy, along the coast past Ystumgwern, to the "
        "rock of Harlech.[[cite:ha-tay-build]]",
        "Work on a great new castle began at once. In May 1283 two baskets holding £100 in coin were carried under guard "
        "from the abbey of Cymer to pay for the works, and soon masons and quarriers were walking over the mountains from "
        "Conwy with a packhorse for their tools. By the summer of 1286 nearly 950 men were at work on the rock.[[cite:ha-tay-build]] "
        "The castle on the crag took the place of the court on the plain. The power that had sat at Ystumgwern for "
        "centuries moved four miles up the coast to Harlech.",
        "The Cymry did not forget their own lords. When they rose under Madog ap Llywelyn in 1294, Harlech was cut off "
        "by land, and its garrison could only be fed by ships from Ireland.[[cite:ha-tay-later]] The country round "
        "Ystumgwern was still Welsh in heart.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-ybere.html | Castell y Bere",
        "-> place-cymer.html | Cymer Abbey",
        "## The Hall That Moved to Harlech",
        "Then something remarkable happened. The hall of Ystumgwern was taken down and carried to Harlech, and set up again "
        "inside the new castle. The Royal Commission wrote in 1921 that the hall of the manor of Ystumgwern ‘was dismantled "
        "about 1307, and its jurisdiction removed to Harlech Castle’.[[cite:ysg-inv-capel]] Arnold Taylor, the historian "
        "of Edward’s castles, thought it was brought ‘at the time of the building of "
        "the castle’.[[cite:ysg-tay-hall]]",
        "Its name lived on inside the castle. A survey of Harlech made in 1343 speaks of the ‘Styngwernehalle’, the "
        "Ystumgwern hall: an English clerk’s way of writing a Welsh name. In the inner ward, against the south wall, beside "
        "the footings of the granary, is the site of a room that Taylor believed may be that hall, ‘presumably a Welsh "
        "timber-framed hall dismantled and brought here’.[[cite:ysg-tay-hall]]",
        "A timber-framed hall could be moved because it was built like a great wooden frame, its posts and beams pegged "
        "together, and the frame could be taken apart, carried and raised again. Ystumgwern was not the only court of the "
        "princes treated this way: when Edward’s men partly took apart Llywelyn’s castle at Dolbadarn, some of its timber "
        "was carried to Caernarfon in 1284 for the new royal castle there.[[cite:g05-cadw-dolbadarn]] The halls of the "
        "princes were fine buildings, and the conquerors valued them.",
        "There was more to it than timber. The hall was where the lord of the commote sat in judgement, and with the hall "
        "went the court’s authority, its ‘jurisdiction’, to Harlech.[[cite:ysg-inv-capel]] The people of Ardudwy who had "
        "come for centuries to the court at Ystumgwern now had to climb to the castle instead.",
        "-> place-harlech.html | Harlech Castle",
        "-> court-harlech.html | My 3D Harlech of about 1325, with the hall from Ystumgwern",
        "## The Chapel in the Alder Marsh",
        "The court had a chapel, and its site is known. In a field called Gwern y Capel, ‘the alder marsh of the chapel’, "
        "a small chapel stood until about 1847. It was a plain rectangle about 38 feet long and 16 feet wide, with walls "
        "of plaster and a floor of fine cement two or three inches thick. When it was pulled down, a piece of carved window "
        "moulding was picked out of the rubble. Nine years later its shape was already hard to trace on the ground.[[cite:ysg-inv-capel]]",
        "The Royal Commission had no doubt that ‘this was the chapel attached to the manor of Ystumgwern’. Once the hall "
        "and the court had gone to Harlech, the chapel lost its purpose and slowly fell to ruin, and it no longer appears "
        "in the bishops’ list of churches in use in 1563.[[cite:ysg-inv-capel]] By 1914 nothing could be seen above ground, "
        "but the Commission believed that its foundations, and perhaps its whole plan, could still be found by careful "
        "digging.[[cite:ysg-inv-capel]] A stone spindle whorl, the weight from a spindle for spinning wool, was picked up "
        "in the field by Robert Jones of Ystumgwern farm.[[cite:ysg-inv-capel]]",
        "## Older Than the Princes",
        "The plain round Ystumgwern was a place of power long before the princes. East of Dyffryn, on rising ground, stand "
        "two great stone tombs, thirty feet apart, far older than any court. Welsh tradition gives them to "
        "Arthur: they are called Cerrig Arthur or Coetan Arthur, ‘Arthur’s quoits’, and it is told that he threw the stones "
        "from the top of Moelfre.[[cite:ysg-inv-old]] Another, Carreg Arthur, lies south of Corsygedol, and two more once "
        "stood in the wood of Coed Ystumgwern itself, beside the road from Barmouth to Harlech.[[cite:ysg-inv-old]]",
        "About 1848, on the farm of Ynys Gwrtheyrn, right beside the court’s old fields, a farmer found a set of bronze "
        "vessels of the Roman age, three skillets and two thin gilded bowls, laid on a flat stone under a heap of stones. "
        "One of them was full of Roman silver coins, among them coins of Augustus and of Vespasian.[[cite:ysg-inv-old]] "
        "Even the farm’s name, Ynys Gwrtheyrn, carries the name of Gwrtheyrn, a king of the Britons of long ago.",
        "-> place-dyffryn-ardudwy-chambered-tomb.html | Dyffryn Ardudwy chambered tomb",
        "## New Families on the Old Land",
        "When the court had gone, new families rose on the plain. On a steep point between two brooks near Ystumgwern is a "
        "round earthwork called Berllysg, which local tradition calls the llys of Osbwrn Wyddel, Osbwrn the Irishman. The "
        "Royal Commission doubted that, but thought the camp may well have been part of the lands Osbwrn won when he settled "
        "in this district, early in the fourteenth century. By marriage he became the forefather of the Vaughans of "
        "Corsygedol.[[cite:ysg-inv-old]] Their house still stands at the end of its long avenue of trees, shorn flat by the "
        "west wind.[[cite:ysg-lewis]]",
        "The old church of St Enddwyn, the parish church of Ystumgwern, is close by, and in the parish is St Enddwyn’s Well, "
        "whose water was thought to ease the aches of rheumatism. The learned Archdeacon Prys was rector here for some "
        "years.[[cite:ysg-lewis]]",
        "## Harlech After the Princes",
        "Up on the rock, Harlech became the centre of Merioneth. Under Elizabeth I the county courts were held there.[[cite:ha-tay-16c]] "
        "In its inner ward the great stone hall of the castle had four windows looking out to sea and a fireplace between "
        "them, and its northern gable still stands to its full height today.[[cite:ysg-tay-hall]]",
        "And the court of Ardudwy came back into Welsh hands. In the closing months of 1404 the men of Owain Glyndŵr took "
        "Harlech, and it became the home of Owain’s own court and family.[[cite:ha-tay-glyndwr]] The hall from Ystumgwern "
        "had still been standing in 1343,[[cite:ysg-tay-hall]] and it may well have been standing still when a Prince of "
        "Wales once more held his court in Ardudwy.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## Ystumgwern Today",
        "Today Ystumgwern is a farm on the coast between Dyffryn Ardudwy and Llanenddwyn. The church of "
        "St Enddwyn stands nearby, and near the main road is the great stone called Coeten Arthur.[[cite:ysg-lewis]] The "
        "fields of the demesne, the paved road to Ynys Gwrtheyrn, the king’s mill and the site of the chapel all lie within "
        "a mile or so of one another.[[cite:ysg-inv-fields,ysg-inv-capel]]",
        "Stand on the plain and look north, and on a clear day you can see Harlech Castle on its rock, with the mountains "
        "of Eryri behind. Somewhere inside its walls the hall of Ystumgwern once stood. Look east to the hills, and the "
        "old tombs of Arthur’s quoits. The court of Ardudwy has no walls to show, but its story runs from the Four Branches "
        "to the princes of Gwynedd and on to Owain Glyndŵr, and it is written in the names of the fields.",
        "## Read More",
        "-> royal-palaces.html | The royal palaces and courts of Wales",
        "-> town-harlech.html | Harlech, the town",
        "-> place-llys-nefyn.html | Llys Nefyn, the court of Dinllaen",
        "-> place-dolwyddelan.html | Dolwyddelan Castle",
        "-> person-james-of-st-george.html | Master James of St George, who built Harlech",
    ],
    cy=[
        "Rhwng Harlech ac Abermaw mae mynyddoedd Ardudwy yn sefyll ychydig yn ôl o’r môr, gan adael llain o dir fferm gwyrdd "
        "ar hyd glan Bae Ceredigion. Yma, ger pentref Dyffryn Ardudwy, mae fferm o’r enw Ystumgwern. Nid oes castell i’w weld "
        "na murddun, dim ond caeau, hen felin a llinell y bryniau. Ond dyma lys rheolwyr Ardudwy, llys brenhinol y cwmwd, "
        "lle cynhaliai tywysogion Gwynedd eu llys.[[cite:ysg-inv-capel,ysg-inv-fields]] Ac ni phydrodd ei neuadd bren fawr "
        "yn unig. Pan gododd Edward I ei gastell yn Harlech, tynnwyd neuadd y llys Cymreig i lawr a’i chludo yno, a safodd "
        "o fewn muriau’r castell am flynyddoedd lawer wedyn.[[cite:ysg-tay-hall,ysg-inv-capel]]",
        "|| Y llys | Llys pennaeth cwmwd Ardudwy[[cite:ysg-inv-capel]]",
        "|| Y neuadd | Fe’i tynnwyd i lawr a’i chodi eto yng Nghastell Harlech; ‘Styngwernehalle’ mewn arolwg o 1343[[cite:ysg-tay-hall]]",
        "|| Yr hyn sy’n aros | Caeau’r demên, melin y brenin a safle’r capel[[cite:ysg-inv-fields,ysg-inv-capel]]",
        "|| Y tir | Dyffryn Ardudwy, y gwastadedd rhwng y mynyddoedd a’r môr[[cite:ysg-lloyd-ardudwy]]",
        "## Gwlad Ardudwy",
        "Yn ôl hen draddodiad Cymreig, rhan Dunod, un o feibion Cunedda, oedd y mynyddoedd geirwon o amgylch cornel "
        "ogledd-ddwyreiniol Bae Ceredigion, ac felly galwyd y cantref yn Ddunoding. Mae stori Math, ym Mhedair Cainc y "
        "Mabinogi, yn ei alw’r gorau o’r holl gantrefi i ŵr ifanc ei reoli. Torrodd tywod llanw mawr y Traeth Mawr ef yn "
        "ddau, a daeth y ddau hanner yn gymydau Eifionydd yn y gogledd ac Ardudwy yn y de.[[cite:ysg-lloyd-ardudwy]]",
        "Gwlad fawr oedd Ardudwy ond nid un boblog. O ddyffryn Ffestiniog i’r Fawddach roedd yn rhostir a mynydd gan mwyaf, "
        "ond ar hyd yr arfordir rhedai llain ffrwythlon, Dyffryn Ardudwy.[[cite:ysg-lloyd-ardudwy]] Gwnâi’r mynyddoedd fur "
        "y tu ôl iddi. Y ffordd i mewn o’r dwyrain oedd drwy fwlch creigiog cul o’r enw Drws Ardudwy, â grisiau wedi’u torri "
        "yn y graig, bwlch y gallai llond llaw o wŷr ei ddal yn erbyn byddin.[[cite:ysg-lewis]]",
        "Ysgrifennodd J. E. Lloyd fod Ardudwy yn wlad a fagai wŷr gwydn y waywffon, yn fagwrfa milwyr, a bod ei llinach ei "
        "hun o reolwyr, a olrheiniai eu tras i Ddunod fab Cunedda, wedi dal eu tir hyd ymhell i’r ddegfed ganrif.[[cite:ysg-lloyd-ardudwy]] "
        "Ar y gwastadedd wrth y môr, tir gorau’r cwmwd, y cadwai ei rheolwyr eu llys.",
        "-> town-dyffryn-ardudwy.html | Dyffryn Ardudwy, y pentref",
        "## Llysoedd y Pedair Cainc",
        "Nid oes rhan o Gymru gyfoethocach yn straeon y Pedair Cainc. ‘Bendigeidfran fab Llŷr oedd frenin coronog ar yr ynys "
        "hon,’ medd dechrau’r Ail Gainc, ‘ac un prynhawn roedd yn Harlech yn Ardudwy, yn ei lys.’[[cite:ha-tay-intro]] O "
        "graig Harlech gwyliodd longau brenin Iwerddon yn dod dros y môr i ofyn am law ei chwaer Branwen.[[cite:ysg-lloyd-ardudwy]] "
        "Ym Mur y Castell yng ngogledd y cwmwd, yn ôl traddodiad Cymreig, cynhaliai Lleu Llaw Gyffes ei lys ymhlith muriau "
        "toredig hen gaer Rufeinig.[[cite:ysg-lloyd-ardudwy]]",
        "Felly roedd y bobl a adroddai’r straeon hyn yn oes y tywysogion yn darlunio Ardudwy fel gwlad o lysoedd brenhinol. "
        "Gwyddai’r cyfarwyddiaid beth oedd llys, am fod un ganddynt ar garreg eu drws.",
        "-> person-bran-fendigaid.html | Bendigeidfran, y brenin coronog",
        "-> person-branwen.html | Branwen ferch Llŷr",
        "## Tomen y Mur a Thywysogion Ardudwy",
        "Mae Mur y Castell yn lle go iawn. Tomen y Mur ydyw, caer Rufeinig fach ar lethr uwchben Trawsfynydd, wedi’i chodi’n "
        "ofalus o garreg galed, gyda meini’n enwi’r canwriaid y cododd eu gwŷr ei muriau. Yn un gornel o’r gaer saif tomen "
        "uchel. Tybiai Lloyd iddi gael ei hychwanegu yn yr Oesoedd Canol, ‘pan oedd y lle’n gartref i benaethiaid Ardudwy’.[[cite:ysg-lloyd-tomen]] "
        "Yn hydref 1095 casglodd William Rufus, brenin Lloegr, ei holl fyddin ym Mur y Castell i daro i mewn i Eryri, a "
        "chanfod na allai orffen y rhyfel cyn y gaeaf.[[cite:ysg-lloyd-tomen]]",
        "Safai Tomen y Mur yn uchel yn y mynyddoedd, ar y ffordd drwy ogledd y cwmwd. Gorweddai Ystumgwern ar y gwastadedd "
        "bras wrth y môr. Rhyngddynt, daliai rheolwyr Ardudwy ddau hanner eu gwlad, y bryn a’r glannau.",
        "-> place-tomenymur.html | Tomen y Mur, y gaer Rufeinig a’r domen",
        "## Y Llys ar y Gwastadedd",
        "Mae’r enw Ystumgwern yn uno dau air Cymraeg: ystum, tro, a gwern, cors lle tyf coed gwern. Mae’n enwi’r tir isel, "
        "llaith wrth y lan lle safai’r llys. Pan gerddodd y Comisiwn Brenhinol y caeau hyn yn 1913 a 1914, disgrifiodd "
        "Ystumgwern fel ‘llys pennaeth yr ardal hon yn y cyfnod Cymreig’ a ‘llys pennaeth cwmwd Ardudwy’.[[cite:ysg-inv-fields,ysg-inv-capel]]",
        "Fel pob llys brenhinol yng Ngwynedd, Ystumgwern oedd calon ei chwmwd. Ddwywaith y flwyddyn dôi pob tref yn y wlad "
        "â’i thâl bwyd i’r llys. O’i amgylch gorweddai tir y tywysog ei hun, y tir bwrdd, a erddid gan wŷr y faerdref, y "
        "pentref wrth y porth, dan y maer biswail. Grŵp o adeiladau pren o fewn mur cryf oedd y llys ei hun, gyda phorthor "
        "wrth y porth a gwyliwr drwy’r nos, ac yn y canol safai’r neuadd, adeilad hir yn gorffwys ar byst pren mawr, lle "
        "bwytâi’r tywysog gyda’i lys ac y gwrandawai ar y beirdd.[[cite:nfy-lloyd-llys]]",
        "Mae’r caeau o amgylch y fferm yn dal i gario’r llys yn eu henwau. Galwyd un o gaeau fferm Ynys Gwrtheyrn unwaith yn "
        "Erw’r Castell, er mai Cae beudy newydd oedd ei enw i’r ffermwyr erbyn 1913, ac roedd y Comisiwn Brenhinol yn sicr ei fod ‘yn rhan o ddemên Ystumgwern’, tir cartref y tywysog. "
        "Wrth ei ymyl mae hen ffordd balmantog dda yn arwain at Ynys Gwrtheyrn.[[cite:ysg-inv-fields]]",
        "## Melin y Brenin",
        "Roedd gan bob llys ei felin, ac mae melin Ystumgwern yno o hyd. Ychydig i ffwrdd saif Melin y Brenin. Mae Stent "
        "Meirionnydd, arolwg o’r tiroedd brenhinol a wnaed yn 1419 a 1420, yn enwi melin frenhinol yma, a galwodd y Comisiwn "
        "Brenhinol hi’n ‘felin maenor Ystumgwern y dyledai llawer o’r tenantiaid falu ynddi’: roedd rhaid i bobl y faenor "
        "ddod â’u hŷd i’w falu ym melin yr arglwydd ac nid yn unman arall.[[cite:ysg-inv-fields]]",
        "Mae’r adeiladau sy’n sefyll heddiw yn llawer diweddarach, ond yn 1913 roedd y felin yn dal i weithio, yn malu ŷd ar "
        "y fan lle bu melinwyr y tywysogion yn gweithio saith gan mlynedd ynghynt, neu’n agos ati.[[cite:ysg-inv-fields]] "
        "Cadwodd ei henw gof y llys ymhell wedi i’r llys ei hun fynd.",
        "## Tywysogion Ardudwy",
        "Pan fu farw Owain Gwynedd yn 1170 rhannwyd ei diroedd rhwng ei feibion. Mae’n ymddangos i’w fab Cynan gael y tiroedd "
        "a ddaliodd ei feibion ei hun wedyn, Ardudwy, Eifionydd a Meirionnydd, ac yn y cytundeb tua 1175 cadwyd y tair drwy "
        "gydsyniad i Ruffudd a Maredudd ap Cynan.[[cite:ysg-lloyd-cynan]] Yn 1188, pan farchogodd Gerallt Gymro ar hyd yr "
        "arfordir hwn, Gruffudd ap Cynan oedd arglwydd Meirionnydd ac Ardudwy, a’i frawd iau Maredudd yn arglwydd "
        "Eifionydd.[[cite:ysg-lloyd-cynan]] Eiddo iddynt hwy oedd Ystumgwern, llys Ardudwy.",
        "Daeth Gerallt i’r gogledd y gwanwyn hwnnw gyda’r Archesgob Baldwin, gan farchogaeth i fyny’r arfordir o Dywyn drwy "
        "Ardudwy, ar hyd yr union wastadedd lle safai Ystumgwern. Y tu hwnt iddo croesasant dywod y Traeth Mawr a’r Traeth "
        "Bychan, a sylwodd Gerallt ar ddau gastell carreg newydd yno, un ohonynt yn Ddeudraeth, castell meibion Cynan.[[cite:nfy-gerald-nefyn]] "
        "Roedd tywysogion Ardudwy yn codi mewn carreg, ac yn gwarchod y rhydau a arweiniai i’w gwlad.",
        "Yn oes Llywelyn Fawr, aeth y tir i ddwylo’r tywysog ei hun. Yn 1221, medd y cronicl, bu anghydfod ynghylch "
        "Meirionnydd rhwng Llywelyn a’i fab Gruffudd. Gwelodd ‘doethion o bob tu’ y perygl a dwyn tad a mab ynghyd mewn "
        "heddwch, ac yna ‘y duc Llywelyn gantref Meironnyd y ar Ruffud, a chymwt Ardudwy’, a dechrau codi castell yno iddo’i "
        "hun.[[cite:ysg-brut-1221]] O hynny ymlaen roedd Ardudwy a’i llys yn eiddo i dywysog Gwynedd ei "
        "hun.",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn",
        "-> person-owain-gwynedd.html | Owain Gwynedd",
        "## 1283: Y Saeson yn Dod i Ardudwy",
        "Ym mis Rhagfyr 1282 bradychwyd a lladdwyd Llywelyn ap Gruffudd, Tywysog Cymru, ger Llanfair-ym-Muallt, ac yng ngwanwyn 1283 caeodd "
        "byddinoedd Edward I am diroedd rhydd olaf Gwynedd. Wedi i Gastell y Bere ildio ym mis Ebrill, arweiniodd Syr Otto de "
        "Grandison 560 o wŷr traed i’r gogledd drwy Feirionnydd ac Ardudwy, ar hyd yr arfordir heibio i Ystumgwern, at graig "
        "Harlech.[[cite:ha-tay-build]]",
        "Dechreuwyd gwaith ar gastell newydd mawr ar unwaith. Ym mis Mai 1283 cariwyd dau gawell yn dal £100 mewn arian dan "
        "warchod o abaty Cymer i dalu am y gwaith, ac yn fuan roedd seiri maen a chwarelwyr yn cerdded dros y mynyddoedd o "
        "Gonwy gyda cheffyl pwn i gario’u hoffer. Erbyn haf 1286 roedd bron i 950 o ddynion yn gweithio ar y graig.[[cite:ha-tay-build]] "
        "Cymerodd y castell ar y graig le’r llys ar y gwastadedd. Symudodd y grym a fu yn Ystumgwern am ganrifoedd bedair "
        "milltir i fyny’r arfordir i Harlech.",
        "Nid anghofiodd y Cymry eu harglwyddi eu hunain. Pan godasant dan Fadog ap Llywelyn yn 1294, torrwyd Harlech i "
        "ffwrdd ar y tir, a dim ond llongau o Iwerddon a allai fwydo’i garsiwn.[[cite:ha-tay-later]] Roedd y wlad o amgylch "
        "Ystumgwern yn Gymreig ei chalon o hyd.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-ybere.html | Castell y Bere",
        "-> place-cymer.html | Abaty Cymer",
        "## Y Neuadd a Symudodd i Harlech",
        "Yna digwyddodd rhywbeth rhyfeddol. Tynnwyd neuadd Ystumgwern i lawr, ei chludo i Harlech, a’i chodi eto o fewn y "
        "castell newydd. Ysgrifennodd y Comisiwn Brenhinol yn 1921 i neuadd maenor Ystumgwern gael ei ‘datgymalu tua 1307, a "
        "symud ei hawdurdod i Gastell Harlech’.[[cite:ysg-inv-capel]] Tybiai Arnold Taylor, hanesydd "
        "cestyll Edward, iddi gael ei dwyn yno ‘adeg codi’r castell’.[[cite:ysg-tay-hall]]",
        "Bu ei henw fyw o fewn y castell. Mae arolwg o Harlech a wnaed yn 1343 yn sôn am y ‘Styngwernehalle’, neuadd "
        "Ystumgwern: ffordd clerc o Sais o ysgrifennu enw Cymraeg. Yn y ward fewnol, yn erbyn y mur deheuol, wrth sylfeini’r "
        "ysgubor, mae safle ystafell y credai Taylor y gallai fod y neuadd honno, ‘neuadd ffrâm bren Gymreig, mae’n debyg, a "
        "ddatgymalwyd a’i dwyn yma’.[[cite:ysg-tay-hall]]",
        "Gellid symud neuadd ffrâm bren am ei bod wedi’i chodi fel ffrâm bren fawr, a’i physt a’i thrawstiau wedi’u hoelio "
        "ynghyd â phegiau, a gellid tynnu’r ffrâm yn ddarnau, ei chario a’i chodi eto. Nid Ystumgwern oedd yr unig lys i’r "
        "tywysogion a gafodd y driniaeth hon: pan ddatgymalodd gwŷr Edward gastell Llywelyn yn Nolbadarn yn rhannol, cludwyd "
        "peth o’i goed i Gaernarfon yn 1284 ar gyfer y castell brenhinol newydd yno.[[cite:g05-cadw-dolbadarn]] Roedd "
        "neuaddau’r tywysogion yn adeiladau gwych, a’r concwerwyr yn eu prisio.",
        "Roedd mwy iddi na choed. Yn y neuadd yr eisteddai arglwydd y cwmwd mewn barn, a chyda’r neuadd aeth awdurdod y llys "
        "i Harlech.[[cite:ysg-inv-capel]] Bellach roedd rhaid i bobl Ardudwy, a fu’n dod am ganrifoedd i’r llys yn "
        "Ystumgwern, ddringo i’r castell yn lle hynny.",
        "-> place-harlech.html | Castell Harlech",
        "-> court-harlech.html | Fy Harlech 3D tua 1325, gyda’r neuadd o Ystumgwern",
        "## Y Capel yn y Wern",
        "Roedd gan y llys gapel, a gwyddys ble’r oedd. Mewn cae o’r enw Gwern y Capel safai capel bach hyd tua 1847. Hirsgwar "
        "plaen ydoedd, tua 38 troedfedd o hyd ac 16 troedfedd o led, â muriau wedi’u plastro a llawr o sment main dwy neu dair "
        "modfedd o drwch. Pan dynnwyd ef i lawr, codwyd darn o fowldin ffenestr gerfiedig o’r rwbel. Naw mlynedd yn ddiweddarach roedd yn anodd olrhain ei ffurf ar y ddaear eisoes.[[cite:ysg-inv-capel]]",
        "Nid oedd gan y Comisiwn Brenhinol amheuaeth mai ‘hwn oedd y capel a berthynai i faenor Ystumgwern’. Wedi i’r neuadd "
        "a’r llys fynd i Harlech, collodd y capel ei bwrpas ac adfeilio’n araf, ac nid yw’n ymddangos mwyach yn rhestr yr "
        "esgobion o eglwysi a ddefnyddid yn 1563.[[cite:ysg-inv-capel]] Erbyn 1914 nid oedd dim i’w weld uwchben y ddaear, "
        "ond credai’r Comisiwn y gellid cael hyd i’w sylfeini, ac efallai ei gynllun cyfan, drwy gloddio gofalus.[[cite:ysg-inv-capel]] "
        "Codwyd troell gwerthyd o garreg, y pwysau oddi ar werthyd i nyddu gwlân, yn y cae gan Robert Jones o fferm "
        "Ystumgwern.[[cite:ysg-inv-capel]]",
        "## Hŷn na’r Tywysogion",
        "Roedd y gwastadedd o amgylch Ystumgwern yn lle o rym ymhell cyn y tywysogion. I’r dwyrain o Ddyffryn, ar dir yn "
        "codi, saif dwy gromlech fawr, deg llath ar hugain oddi wrth ei gilydd, yn llawer hŷn nag unrhyw lys. Mae "
        "traddodiad Cymreig yn eu rhoi i Arthur: fe’u gelwir Cerrig Arthur neu Goetan Arthur, a dywedir iddo daflu’r meini o "
        "ben Moelfre.[[cite:ysg-inv-old]] Gorwedd un arall, Carreg Arthur, i’r de o Gorsygedol, a safai dwy arall unwaith "
        "yng Nghoed Ystumgwern ei hun, wrth y ffordd o Abermaw i Harlech.[[cite:ysg-inv-old]]",
        "Tua 1848, ar fferm Ynys Gwrtheyrn, yn union wrth hen gaeau’r llys, cafodd ffermwr set o lestri efydd o’r oes "
        "Rufeinig, tair sgilet a dwy bowlen denau oreurog, wedi’u gosod ar garreg wastad dan bentwr o gerrig. Roedd un "
        "ohonynt yn llawn o ddarnau arian Rhufeinig, yn eu plith ddarnau Awgwstws a Fespasian.[[cite:ysg-inv-old]] Mae hyd "
        "yn oed enw’r fferm, Ynys Gwrtheyrn, yn cario enw Gwrtheyrn, un o hen frenhinoedd y Brythoniaid.",
        "-> place-dyffryn-ardudwy-chambered-tomb.html | Siambr gladdu Dyffryn Ardudwy",
        "## Teuluoedd Newydd ar yr Hen Dir",
        "Wedi i’r llys fynd, cododd teuluoedd newydd ar y gwastadedd. Ar bwynt serth rhwng dwy nant ger Ystumgwern mae "
        "gwrthglawdd crwn o’r enw Berllysg, a eilw traddodiad lleol yn llys Osbwrn Wyddel. Amheuai’r Comisiwn Brenhinol "
        "hynny, ond tybiai y gallai’r gwersyll fod yn rhan o’r tiroedd a enillodd Osbwrn pan ymsefydlodd yn yr ardal hon, "
        "yn gynnar yn y bedwaredd ganrif ar ddeg. Drwy briodas daeth yn hynafiad Fychaniaid Corsygedol.[[cite:ysg-inv-old]] "
        "Mae eu plasty’n sefyll o hyd ym mhen ei rodfa hir o goed, wedi’u tocio’n wastad gan y gwynt gorllewinol.[[cite:ysg-lewis]]",
        "Mae hen eglwys Sant Enddwyn, eglwys blwyf Ystumgwern, gerllaw, ac yn y plwyf mae Ffynnon Enddwyn, y credid bod ei "
        "dŵr yn lleddfu poenau cryd cymalau. Bu’r Archddiacon Prys dysgedig yn rheithor yma am rai blynyddoedd.[[cite:ysg-lewis]]",
        "## Harlech wedi’r Tywysogion",
        "I fyny ar y graig, daeth Harlech yn ganolfan Meirionnydd. Dan Elisabeth I cynhelid llysoedd y sir yno.[[cite:ha-tay-16c]] "
        "Yn ei ward fewnol roedd gan neuadd garreg fawr y castell bedair ffenestr yn edrych allan i’r môr a lle tân "
        "rhyngddynt, ac mae ei thalcen gogleddol yn sefyll i’w lawn uchder heddiw.[[cite:ysg-tay-hall]]",
        "A daeth llys Ardudwy yn ôl i ddwylo Cymreig. Ym misoedd olaf 1404 cipiodd gwŷr Owain Glyndŵr Harlech, a daeth yn "
        "gartref i lys a theulu Owain ei hun.[[cite:ha-tay-glyndwr]] Roedd y neuadd o Ystumgwern yn dal i sefyll yn 1343,[[cite:ysg-tay-hall]] "
        "ac mae’n ddigon posibl ei bod yn dal i sefyll pan gynhaliodd Tywysog Cymru ei lys unwaith eto yn Ardudwy.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Ystumgwern Heddiw",
        "Heddiw mae Ystumgwern yn fferm ar yr arfordir rhwng Dyffryn Ardudwy a Llanenddwyn. Saif eglwys "
        "Sant Enddwyn gerllaw, a ger y briffordd mae’r maen mawr a elwir Coeten Arthur.[[cite:ysg-lewis]] Mae caeau’r "
        "demên, y ffordd balmantog i Ynys Gwrtheyrn, melin y brenin a safle’r capel i gyd o fewn rhyw filltir i’w gilydd.[[cite:ysg-inv-fields,ysg-inv-capel]]",
        "Safwch ar y gwastadedd ac edrych tua’r gogledd, ac ar ddiwrnod clir gallwch weld Castell Harlech ar ei graig, a "
        "mynyddoedd Eryri y tu ôl. Rywle o fewn ei furiau safai neuadd Ystumgwern unwaith. Edrychwch tua’r dwyrain at y "
        "bryniau, a hen feddau Coetan Arthur. Nid oes gan lys Ardudwy furiau i’w dangos, ond mae ei hanes yn rhedeg o’r "
        "Pedair Cainc at dywysogion Gwynedd ac ymlaen at Owain Glyndŵr, ac mae wedi’i ysgrifennu yn enwau’r caeau.",
        "## Rhagor i’w Ddarllen",
        "-> royal-palaces.html | Palasau a llysoedd brenhinol Cymru",
        "-> town-harlech.html | Harlech, y dref",
        "-> place-llys-nefyn.html | Llys Nefyn, llys Dinllaen",
        "-> place-dolwyddelan.html | Castell Dolwyddelan",
        "-> person-james-of-st-george.html | Meistr James o St George, a gododd Harlech",
    ],
)
