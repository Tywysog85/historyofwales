"""Glyndyfrdwy, Owain Glyndŵr's court in the Dee valley: the ten-minute page (Ifan, 6 December 2026: "We need Sycharth and
Glyndyfrdwy to have their own pages"). Sycharth already had its ten-minute page (src/place_long_castle_b11.py); until now
Glyndyfrdwy had only Ifan's 3D model (court-glyndyfrdwy.html, src/recon3d.py), which now links here by itself. Same format
as src/place_long.py; the place id is "glyndyfrdwy" (src/places2.py), so the page is place-glyndyfrdwy.html.

New sources, prefix gdw-, each opened and read on 6 December 2026: A. G. Bradley, Owen Glyndwr and the Last Struggle for
Welsh Independence (1901), the Internet Archive text, pages given in each chip; Samuel Lewis, A Topographical Dictionary
of Wales (1849), Llansantffraid Glyn Dyfrdwy; Cadw's scheduled-monument report ME017; Heneb's historic environment
record for Glyndyfrdwy Park (PRN 130095); Llangollen Museum, Glyndŵr's mound and lodge. Older keys reused: ct-* (courts.py),
gl-owain-dwb (event_long_glyndwr.py), g19-bradley-1403 (proper_g19.py).
House rules (EDITORIAL.md): proud of Owain; the Cymry, Cymraeg; English place names on English pages; miles, not km.
"""
from person_long_common import src

LONG, CITES = {}, {}

_BRAD_T = "Owen Glyndwr and the Last Struggle for Welsh Independence"
_BRAD_BY = ("A. G. Bradley, Heroes of the Nations, G. P. Putnam’s Sons, 1901; Internet Archive",
            "A. G. Bradley, Heroes of the Nations, G. P. Putnam’s Sons, 1901; Internet Archive")
_BRAD_URL = "https://archive.org/details/owenglyndwrlasts00brad"


def _b(key, pages, note_en, note_cy):
    CITES[key] = src("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr", f"{_BRAD_T}, {pages}", _BRAD_BY[0], _BRAD_BY[1],
                     note_en, note_cy, url=_BRAD_URL)


_b("gdw-brad-name", "pp. 90–92",
   "In the only signature of Owain known from before he took princely rank he calls himself ‘Oweyn ap Griffith, Dominus de Glyn "
   "D’wfrdwy’; Glyndyfrdwy means the glen of the Dyfrdwy, the Welsh name of the Dee, ‘dwr’ or ‘dwfr’ being water, and the "
   "favoured reading of the end of the word being ‘diw’, sacred or divine, the holy river of the poets from Spenser to Tennyson; "
   "the English chroniclers spelled the name Glendour, Glindor, Glendurdy, Glendowerdy and in many other ways.",
   "Yn yr unig lofnod o eiddo Owain sy’n hysbys o’r cyfnod cyn iddo gymryd urddas tywysog, geilw ei hun yn ‘Oweyn ap Griffith, "
   "Dominus de Glyn D’wfrdwy’; ystyr Glyndyfrdwy yw glyn y Ddyfrdwy, enw Cymraeg afon Dee, gyda ‘dŵr’ neu ‘dwfr’ yn golygu dŵr, "
   "a’r darlleniad a ffefrir o ddiwedd y gair yn ‘dwy’, sanctaidd neu ddwyfol, afon sanctaidd y beirdd o Spenser hyd Tennyson; "
   "sillafodd croniclwyr Lloegr yr enw yn Glendour, Glindor, Glendurdy, Glendowerdy ac mewn llawer ffordd arall.")
_b("gdw-brad-lineage", "pp. 87–88",
   "In 1282 the manors of Glyndyfrdwy on the Dee beyond Llangollen and of Cynllaith a few miles to the south were restored to "
   "Gruffudd, uncle of the two young heirs of Powys Fadog, who was known as Y Barwn Gwyn, ‘the White Baron’, lord of "
   "Glyndyfrdwy, and died about 1300; fourth in direct descent from him was Owain’s father, Gruffudd Fychan, and Owain succeeded "
   "him as eldest son, holding his two manors, like his fathers before him, direct from the king; his mother Elen came from the "
   "royal line of the south.",
   "Yn 1282 adferwyd maenorau Glyndyfrdwy ar lan Dyfrdwy y tu hwnt i Langollen a Chynllaith ychydig filltiroedd i’r de i "
   "Ruffudd, ewythr dau etifedd ifanc Powys Fadog, a adwaenid fel y Barwn Gwyn, arglwydd Glyndyfrdwy, a fu farw tua 1300; y "
   "pedwerydd mewn llinach uniongyrchol oddi wrtho oedd tad Owain, Gruffudd Fychan, a dilynodd Owain ef fel y mab hynaf, gan "
   "ddal ei ddwy faenor, fel ei dadau o’i flaen, yn uniongyrchol oddi wrth y brenin; roedd ei fam Elen o linach frenhinol y de.")
_b("gdw-brad-estates", "pp. 100–104",
   "Owain owned the two estates of Glyndyfrdwy and Sycharth or Cynllaith, with mansions on both; Glyndyfrdwy was the more "
   "important property, though Sycharth was the more imposing house; where the vales of Edeirnion and Llangollen meet among the "
   "woods and sounding gorges of Glyndyfrdwy is ‘that almost matchless gem of Welsh scenery’; a little west of Glyndyfrdwy "
   "station, high above the railway where the Dee bends north, is a green mound crowned by wind-swept firs, called Glyndŵr’s "
   "Mount because the house stood at its foot; traces of the house lay under the turf of the narrow meadow between the Holyhead "
   "Road and the river, and old men of the neighbourhood remembered a good deal of stonework lying about; Glyndyfrdwy was most "
   "certainly his headquarters in war.",
   "Roedd Owain yn berchen ar ddwy ystad Glyndyfrdwy a Sycharth neu Gynllaith, gyda phlasau ar y ddwy; Glyndyfrdwy oedd yr "
   "eiddo pwysicaf, er mai Sycharth oedd y tŷ mwyaf urddasol; lle mae dyffrynnoedd Edeirnion a Llangollen yn cwrdd ymhlith coed "
   "a cheunentydd swnllyd Glyndyfrdwy y mae ‘gem bron yn ddigymar golygfeydd Cymru’; ychydig i’r gorllewin o orsaf "
   "Glyndyfrdwy, yn uchel uwchben y rheilffordd lle mae Dyfrdwy’n troi tua’r gogledd, mae twmpath gwyrdd a choed ffynidwydd "
   "arno, a elwir yn Fwnt Glyndŵr am fod y tŷ wrth ei droed; roedd olion y tŷ dan dywarchen y ddôl gul rhwng Ffordd Caergybi a’r "
   "afon, a chofiai hen wŷr yr ardal weld llawer o waith cerrig ar wasgar yno; Glyndyfrdwy yn sicr oedd ei bencadlys adeg rhyfel.")
_b("gdw-brad-commote", "pp. 104–105",
   "The commote of Glyndyfrdwy lay in the county of Merioneth, wedged in by the Marcher lordships of Chirk, Bromfield and Yale "
   "on the east and touching the lordships of Ruthin and Denbigh to the north; Owain held his estates direct from the king, with "
   "manor courts of his own, going to the assize towns of Dolgellau and Harlech in greater matters; Corwen must have been on his "
   "property, a notable gathering place in time of war; the Cymry did not herd together in towns but lived on homesteads "
   "scattered over the hillsides.",
   "Roedd cwmwd Glyndyfrdwy yn sir Feirionnydd, wedi’i wasgu rhwng arglwyddiaethau’r Mers, y Waun, Maelor Gymraeg ac Iâl, i’r "
   "dwyrain, ac yn cyffwrdd ag arglwyddiaethau Rhuthun a Dinbych i’r gogledd; daliai Owain ei ystadau’n uniongyrchol oddi wrth y "
   "brenin, gyda’i lysoedd maenor ei hun, gan fynd i drefi’r brawdlys, Dolgellau a Harlech, mewn materion mwy; mae’n rhaid bod "
   "Corwen ar ei eiddo, man ymgynnull nodedig adeg rhyfel; nid oedd y Cymry’n tyrru i drefi ond yn byw ar dyddynnod ar wasgar "
   "dros y llethrau.")
_b("gdw-brad-croesau", "pp. 111–112",
   "On the upland between the Dee valley and the Clwyd lay the common of Croesau, which had belonged to Owain’s estate of "
   "Glyndyfrdwy; Lord Grey of Ruthin had seized it in Richard II’s time; Owain took the case peacefully to the king’s court in "
   "London, won his suit, and Grey had to withdraw; under the new king Grey drove Owain’s people off it again, and Owain, still "
   "keeping the law, laid his suit before Henry IV’s Parliament in the spring of 1400, which would not hear it.",
   "Ar yr ucheldir rhwng dyffryn Dyfrdwy a’r Clwyd roedd comin Croesau, a berthynai i ystad Owain yng Nglyndyfrdwy; roedd yr "
   "Arglwydd Grey o Ruthun wedi’i gipio yn amser Rhisiart II; aeth Owain â’r achos yn heddychlon i lys y brenin yn Llundain, "
   "enillodd ei achos, a bu’n rhaid i Grey dynnu’n ôl; dan y brenin newydd gyrrodd Grey bobl Owain oddi arno eto, a gosododd "
   "Owain, gan barchu’r gyfraith o hyd, ei achos gerbron Senedd Harri IV yng ngwanwyn 1400, na fynnai ei wrando.")
_b("gdw-brad-standard", "pp. 122–124",
   "His standard, the ancient red dragon of Wales on a white ground, was raised at or near Glyndyfrdwy; to it came men in great "
   "part well armed and well clad, from the vales of Edeirnion and Llangollen, the uplands of Yale and Bryneglwys, the banks of "
   "the Ceiriog and the sources of the Clwyd and the far shores of Bala Lake; in the van came the bards, carrying their harps "
   "and the bent bow, symbol of war, who saw in Owain of Glyndyfrdwy the fulfilment of the old prophecies.",
   "Codwyd ei faner, hen ddraig goch Cymru ar gefndir gwyn, yng Nglyndyfrdwy neu’n agos ato; daeth ati wŷr, y rhan fwyaf ohonynt "
   "wedi’u harfogi a’u dilladu’n dda, o ddyffrynnoedd Edeirnion a Llangollen, ucheldiroedd Iâl a Bryneglwys, glannau Ceiriog a "
   "tharddiad Clwyd a glannau pell Llyn Tegid; ar y blaen daeth y beirdd, yn cario eu telynau a’r bwa plyg, arwydd rhyfel, a "
   "welai yn Owain o Lyndyfrdwy gyflawni’r hen broffwydoliaethau.")
_b("gdw-brad-winter", "pp. 128–131 and 155",
   "At Worcester in the autumn of 1400 Henry IV declared Owain’s estates forfeit and gave them to his half-brother Beaufort, Earl "
   "of Somerset, little thinking how many years would pass before any English nobleman could take possession of Sycharth or "
   "Glyndyfrdwy; that winter Owain held high festival at Glyndyfrdwy and kept up something of princely state; in the winter of "
   "1401 he went with his captains and his bards into winter quarters at Glyndyfrdwy, where song and revelry sounded above the "
   "Dee, within sight of Dinas Brân and not a dozen miles from Chirk.",
   "Yng Nghaerwrangon yn hydref 1400 cyhoeddodd Harri IV fod ystadau Owain wedi’u fforffedu a’u rhoi i’w hanner brawd Beaufort, "
   "Iarll Somerset, heb feddwl faint o flynyddoedd a âi heibio cyn y gallai unrhyw uchelwr o Sais feddiannu Sycharth neu "
   "Lyndyfrdwy; y gaeaf hwnnw cynhaliodd Owain wledd fawr yng Nglyndyfrdwy a chadw rhywfaint o urddas tywysog; yng ngaeaf 1401 "
   "aeth gyda’i gapteiniaid a’i feirdd i’w lety gaeaf yng Nglyndyfrdwy, lle seiniai cân a gloddest uwchben Dyfrdwy, o fewn golwg "
   "Dinas Brân a llai na dwsin o filltiroedd o’r Waun.")
_b("gdw-brad-prison", "pp. 171 and 219",
   "Edmund Mortimer, taken in 1402, may have been sent to Owain’s small prison at Llansantffraid in Glyndyfrdwy, which still "
   "stood on the banks of the Dee in 1901; whether he lay at Dolbadarn, Harlech or the prison house, Carchardy Owain, at "
   "Llansantffraid Glyndyfrdwy, is not recorded.",
   "Efallai i Edmund Mortimer, a ddaliwyd yn 1402, gael ei anfon i garchar bach Owain yn Llansantffraid Glyndyfrdwy, a safai o "
   "hyd ar lan Dyfrdwy yn 1901; ni chofnodwyd ai yn Nolbadarn, Harlech neu’r carchardy, Carchardy Owain, yn Llansantffraid "
   "Glyndyfrdwy y gorweddai.")
_b("gdw-brad-rhagatt", "pp. 189–190",
   "Rhagatt, then the seat of the Lloyds, was certainly Owain’s property, on his Glyndyfrdwy estate less than two miles up the "
   "Dee from his Glyndyfrdwy house; Prince Henry’s short campaign of 1403, as he described it himself, took Sycharth, "
   "Glyndyfrdwy and the vale of Edeirnion in that order.",
   "Roedd Rhagatt, sedd teulu Lloyd erbyn hynny, yn sicr yn eiddo i Owain, ar ei ystad yng Nglyndyfrdwy lai na dwy filltir i "
   "fyny Dyfrdwy o’i dŷ yng Nglyndyfrdwy; aeth ymgyrch fer y Tywysog Harri yn 1403, fel y’i disgrifiodd ef ei hun, â Sycharth, "
   "Glyndyfrdwy a dyffryn Edeirnion yn y drefn honno.")
_b("gdw-brad-after", "pp. 305–306",
   "Owain’s estates had long been forfeited and granted to John, Earl of Somerset; soon after his death Glyndyfrdwy was sold to "
   "the Salusburys of Bachymbyd and of Rug near Corwen; a few years after Owain’s death Parliament, softening towards his memory, "
   "passed a law allowing his heirs to keep or recover part of the estates, and his daughter Alice Scudamore tried to recover "
   "Glyndyfrdwy and Sycharth; in 1421 the rolls of Henry V record the ‘Pardon of Meredith son of Owynus de Glendordy’.",
   "Roedd ystadau Owain wedi’u fforffedu ers tro a’u rhoi i John, Iarll Somerset; yn fuan wedi ei farw gwerthwyd Glyndyfrdwy i "
   "deulu Salbri Bachymbyd a’r Rhug ger Corwen; ychydig flynyddoedd wedi marw Owain pasiodd y Senedd, gan dyneru tuag at ei goffa, "
   "gyfraith yn caniatáu i’w etifeddion gadw neu adennill rhan o’r ystadau, a cheisiodd ei ferch Alis Scudamore adennill "
   "Glyndyfrdwy a Sycharth; yn 1421 mae rholiau Harri V yn cofnodi ‘Pardwn Maredudd fab Owynus de Glendordy’.")

CITES["gdw-lewis-llansantffraid"] = src(
    "Samuel Lewis, 1849", "Samuel Lewis, 1849", "A Topographical Dictionary of Wales: Llansaintfraid-Glyn-Dyvrdwy, pp. 85–98",
    "Samuel Lewis (London, 1849), via British History Online", "Samuel Lewis (Llundain, 1849), drwy British History Online",
    "A small parish on the Dee in Merioneth, once a chapel of ease to Corwen, with a church of St Bride; in the village a small "
    "building, then a dwelling house, called Carchardy Owain Glyndŵr, ‘Owain Glyndwr’s prison house’, in which the prince is "
    "said to have kept the captives he took in battle.",
    "Plwyf bach ar lan Dyfrdwy ym Meirionnydd, a fu gynt yn gapel anwes i Gorwen, gydag eglwys Sant Ffraid; yn y pentref adeilad "
    "bach, tŷ annedd erbyn hynny, o’r enw Carchardy Owain Glyndŵr, lle dywedir i’r tywysog gadw’r carcharorion a ddaliai mewn "
    "brwydr.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp85-98")
CITES["gdw-cadw-me017"] = src(
    "Cadw", "Cadw", "Owain Glyndŵr’s Mount (scheduled monument ME017), full report",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Two parts: a well-preserved motte on the edge of a steep slope above the Dee valley, about 6.5 m high with an oval summit "
    "about 12 m across, perhaps raised in the 12th century to control the route along the valley; and about 180 m to the east a "
    "wet ditch round a platform about 40 m square where a medieval manor house stood, assumed to be the site of Owain Glyndŵr’s "
    "timber mansion destroyed by English forces in 1403; linked with his proclamation as Prince of Wales at Glyndyfrdwy in 1400; "
    "of national importance, with high potential for buried archaeological evidence.",
    "Dwy ran: mwnt wedi’i gadw’n dda ar ymyl llethr serth uwchben dyffryn Dyfrdwy, tua 6.5 m o uchder gyda chopa hirgrwn tua 12 m "
    "ar draws, a godwyd efallai yn y 12fed ganrif i reoli’r ffordd ar hyd y dyffryn; a thua 180 m i’r dwyrain ffos wlyb o gwmpas "
    "llwyfan tua 40 m wrth 40 m lle safai maenordy canoloesol, safle plasty pren Owain Glyndŵr yn ôl y dybiaeth, a ddinistriwyd gan "
    "luoedd Lloegr yn 1403; yn gysylltiedig â’i gyhoeddi’n Dywysog Cymru yng Nglyndyfrdwy yn 1400; o bwys cenedlaethol, gyda "
    "photensial uchel i dystiolaeth archaeolegol gladdedig.",
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3665")
CITES["gdw-heneb-park"] = src(
    "Heneb", "Heneb", "Glyndyfrdwy Park (PRN 130095), historic environment record",
    "Heneb, the Trust for Welsh Archaeology (Clwyd-Powys), after Silvester and Hankinson (2014)",
    "Heneb, Ymddiriedolaeth Archaeoleg Cymru (Clwyd-Powys), ar sail Silvester a Hankinson (2014)",
    "A park on the south bank of the Dee between Corwen and Glyndyfrdwy, round Owain Glyndŵr’s Mount and the moated site; "
    "Llidiart y Parc, ‘the park gate’, about 600 m west of the motte, the wood called Parc across the A5, and the farm of "
    "Pen-y-parc about 1,200 m to the south-east, said to mark its south-eastern corner; its bounds seem to follow streams in an "
    "almost complete circuit; a deed of 1640 names ‘Glyndyfrdwy Parke’; Edward Lhuyd, late in the 17th century, knew it as a "
    "large wood.",
    "Parc ar lan ddeheuol Dyfrdwy rhwng Corwen a Glyndyfrdwy, o gwmpas Mwnt Owain Glyndŵr a’r safle ffosog; Llidiart y Parc, tua "
    "600 m i’r gorllewin o’r mwnt, y coed a elwir Parc dros yr A5, a fferm Pen-y-parc tua 1,200 m i’r de-ddwyrain, y dywedir ei "
    "bod yn nodi ei gornel dde-ddwyreiniol; ymddengys fod ei ffiniau’n dilyn nentydd mewn cylch bron yn gyflawn; mae gweithred o "
    "1640 yn enwi ‘Glyndyfrdwy Parke’; roedd Edward Lhuyd, ar ddiwedd yr 17eg ganrif, yn ei adnabod fel coedwig fawr.",
    url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=CPAT130095")
CITES["gdw-llmuseum"] = src(
    "Llangollen Museum", "Amgueddfa Llangollen", "Glyndŵr’s mound and lodge",
    "Llangollen Museum", "Amgueddfa Llangollen",
    "In 1400 Reginald de Grey, lord of Ruthin, claimed some of Owain’s land and the king took Grey’s side; Owain appealed to "
    "Parliament; on 16 September 1400 his supporters proclaimed him Prince of Wales, by tradition on the mound between Llangollen "
    "and Corwen still called Glyndŵr’s Mound; Prince Henry wrote that he came to ‘Glyndourdy’ and burned ‘a fine lodge in his "
    "park’; a moated site is clearly shown on the tithe map in the field next to the mound, possibly the site of the lodge and "
    "Owain’s ancestral home.",
    "Yn 1400 hawliodd Reginald de Grey, arglwydd Rhuthun, rywfaint o dir Owain, ac ochrodd y brenin â Grey; apeliodd Owain at y "
    "Senedd; ar 16 Medi 1400 cyhoeddodd ei gefnogwyr ef yn Dywysog Cymru, yn ôl traddodiad ar y twmpath rhwng Llangollen a Chorwen "
    "a elwir o hyd yn Fwnt Glyndŵr; ysgrifennodd y Tywysog Harri iddo ddod i ‘Glyndourdy’ a llosgi ‘porthordy hardd yn ei barc’; "
    "dangosir safle ffosog yn glir ar fap y degwm yn y cae nesaf at y mwnt, safle’r porthordy a chartref hynafol Owain efallai.",
    url="https://llangollenmuseum.org.uk/glyndwrs-mound-and-lodge/")

LONG["glyndyfrdwy"] = dict(
    en=[
        "Glyndyfrdwy is the glen of the Dee, the stretch of the valley between Corwen and Llangollen where the river runs fast "
        "between wooded hills. It was the land of Owain Glyndŵr’s fathers, and he took his name from it. Here, beside the "
        "old mound by the road, stood his house in its moat, and here on 16 September 1400 his people proclaimed him Prince "
        "of Wales. No place in the whole story of Wales has a better claim to be called the cradle of Owain’s war.[[cite:gdw-cadw-me017,ct-castlewales-glyn,gl-owain-dwb]]",
        "|| The mound | About 6.5 metres high, with a level top about 12 metres across[[cite:ct-coflein-glyn-mount,gdw-cadw-me017]]",
        "|| The moat | Round a platform about 40 metres across, about 180 metres east of the mound[[cite:gdw-cadw-me017,ct-coflein-glyn-moat]]",
        "|| Proclaimed | 16 September 1400, Owain Glyndŵr made Prince of Wales[[cite:ct-castlewales-glyn,ct-nation-llys]]",
        "|| Burned | May 1403, by Prince Henry, the future Henry V[[cite:g19-bradley-1403]]",
        "## The Glen of the Holy River",
        "Dyfrdwy is the Cymraeg name of the river Dee, and Glyndyfrdwy is simply its glen. The first part of the river’s name is "
        "dŵr or dwfr, water. The end of it has been read in more than one way, but the reading most favoured in Owain’s "
        "biographer A. G. Bradley’s day was dwy, holy or divine. The poets agreed. From Spenser to Tennyson the Dee has been "
        "called the holy river, ‘by Britons long ygone’, as Spenser put it.[[cite:gdw-brad-name]]",
        "Owain wrote the name himself. In the only signature of his that is known from the years before he took the rank of "
        "prince, he calls himself ‘Oweyn ap Griffith, Dominus de Glyn D’wfrdwy’, Owain ap Gruffudd, lord of Glyndyfrdwy. From "
        "that title came the name by which all Wales has known him ever since: Glyndŵr, of the glen of the water.[[cite:gdw-brad-name,gl-owain-dwb]]",
        "His enemies never learned to say it. The English chroniclers wrote him down as Glendour, Glindor, Glendurdy, "
        "Glendowerdy and in a dozen other ways, and Shakespeare’s Glendower comes from them. In the Dee valley the people said "
        "it their own way, quickly, and the clerks in London did their best.[[cite:gdw-brad-name]]",
        "## The Lords of Glyndyfrdwy",
        "Owain’s family were the old royal house of Powys. Through his father he came down from Madog ap Maredudd, the last king "
        "of all Powys, who died in 1160. When Powys was divided after Madog’s death, the northern half, Powys Fadog, went to his "
        "line, with its fortress at Dinas Brân above Llangollen and its abbey at Valle Crucis, and Glyndyfrdwy was part of it.[[cite:gl-owain-dwb]]",
        "Through his mother, Elen, Owain came of the royal house of Deheubarth. She was co-heiress of the senior line of the royal "
        "house of the south, and she brought him lands in Ceredigion. So the man who rose in 1400 carried in his own blood the claims of two of "
        "the old kingdoms of Wales, and through more distant marriages he could count Owain Gwynedd and Gruffudd ap Cynan among "
        "his forefathers too.[[cite:gl-owain-dwb]]",
        "The princes of Powys Fadog lost much in the war of 1282, but they did not lose everything. Glyndyfrdwy on the Dee and "
        "Cynllaith a few miles to the south were restored to Gruffudd, the uncle of the two young heirs of Powys Fadog. He was "
        "remembered as Y Barwn Gwyn, the White Baron, lord of Glyndyfrdwy, and he died about 1300. His family held their two "
        "lordships straight from the king, with no Marcher lord above them. Fourth in direct line from the White Baron came "
        "Gruffudd Fychan, Owain’s father, and when Gruffudd Fychan died, shortly before 1370, Owain, his eldest son, became lord "
        "of Glyndyfrdwy and Cynllaith in his turn.[[cite:gdw-brad-lineage,gl-owain-dwb]]",
        "## A Welsh Lordship Among the Marches",
        "The commote of Glyndyfrdwy lay in the county of Merioneth, at its eastern edge. On the east it was hemmed in by the "
        "Marcher lordships of Chirk, Bromfield and Yale, and to the north it touched the lordships of Ruthin and Denbigh in the "
        "Vale of Clwyd. All around it were great English lords. Yet Glyndyfrdwy was still a Welsh lordship, held by a Welsh lord "
        "of the old royal line, with manor courts of his own.[[cite:gdw-brad-commote]]",
        "Corwen, where the valleys meet, must have stood on Owain’s own land. It was a small place, without a charter or a "
        "borough, but it was a notable gathering place in time of war, and on the hill above it the old stone fort of Caer "
        "Drewyn looked down on the whole valley. In 1165 the princes of Wales had gathered at Corwen in one great host and "
        "turned back King Henry II on the Berwyn.[[cite:gdw-brad-commote,g81-brut-corwen,g75-lewis-corwen]]",
        "The people of the lordship did not live in towns. Each family had its homestead on the hillside or in a clearing cut "
        "from the woods, with cattle on the meadows by the river and sheep on the hills above. It was a country of free Welsh "
        "families, and it looked to the lord at Glyndyfrdwy as its own.[[cite:gdw-brad-commote]]",
        "## Owain’s Two Homes",
        "Owain had two chief houses. One was Sycharth, in Cynllaith over the hills to the south-east, the timber court on its "
        "mound that Iolo Goch praised in his famous poem. The other was here. The Dictionary of Welsh Biography says simply "
        "that he lived at Carrog and Sycharth, Carrog being the village of Llansantffraid Glyndyfrdwy a short way down the "
        "river.[[cite:gl-owain-dwb,gdw-brad-estates]]",
        "Bradley thought Sycharth the finer house, but Glyndyfrdwy the more important estate. He also thought it the finer "
        "country. Sycharth, he wrote, was charming, but it could not compare with ‘that almost matchless gem of Welsh scenery’ "
        "where the vales of Edeirnion and Llangollen meet among the woods and sounding gorges of Glyndyfrdwy. It struck him as "
        "a fitting cradle for the most romantic figure in the history of Wales.[[cite:gdw-brad-estates]]",
        "The young lord of Glyndyfrdwy was no backwoods lord. He spent time in London at the Inns of Court, learning the "
        "law and the ways of the court. He married Margaret, daughter of Sir David Hanmer of Maelor, a judge of the King’s "
        "Bench, about 1383, and two years later he rode with the king’s army to Scotland. In his own country he was famous for "
        "his welcome, and the poets were always at his table.[[cite:gl-owain-dwb,gdw-brad-estates]]",
        "## The Mount and the Moat",
        "Two things are left of Owain’s court in the Dee valley, and both can be seen today. The first is the mound beside the "
        "A5, known for as long as anyone remembers as Owain Glyndŵr’s Mount. It rises about 6.5 metres from the field, on a "
        "hillock above the river cliff of the Dee, with a level oval top about 12 metres across.[[cite:ct-coflein-glyn-mount,gdw-cadw-me017]]",
        "It is a motte, the mound of an early castle. Cadw thinks it was raised in the 1100s to command the road along the "
        "valley, and no bailey has ever been found beside it. By Owain’s day it was already old, the castle of his forefathers, "
        "the lords of this glen, and from its top a watchman could see anyone coming along the valley from Corwen or from "
        "Llangollen.[[cite:gdw-cadw-me017,ct-coflein-glyn-mount,ct-am-glyn]]",
        "The second is the moat. About 180 metres east of the mound, in a hollow out of sight of the road, a broad ditch runs "
        "round a level platform about 40 metres across. It is 10 to 15 metres wide, and on its north-east side, where a stream "
        "fed it, it still holds water. This platform is held to be the site of Owain’s house, a timber mansion destroyed in "
        "1403. The plaque that Cadw put up at the mound says the manor was defended by a water-filled moat, a palisade and a "
        "gate.[[cite:gdw-cadw-me017,ct-coflein-glyn-moat,ct-castlewales-glyn]]",
        "The moat is clearly drawn on the tithe map, in the field next to the mound.[[cite:gdw-llmuseum]] In 1901 Bradley could "
        "still make out faint traces of the house under the turf, in the narrow meadow between the Holyhead Road and the "
        "river, and a friend of his had been told by old men of the neighbourhood that in their youth a good deal of stonework "
        "lay about there.[[cite:gdw-brad-estates]] No one has yet dug the platform, and Cadw counts it of national importance "
        "for what may still lie beneath the grass.[[cite:gdw-cadw-me017]]",
        "## Owain’s Park",
        "The lord of Glyndyfrdwy had a park, a great stretch of wood and pasture closed with a pale, with a lodge in it. It is known "
        "from his enemy. In May 1403 Prince Henry wrote to his father that at Glyndyfrdwy he had burned ‘a fine lodge in his "
        "park’.[[cite:g19-bradley-1403,gdw-llmuseum]]",
        "The land still remembers it. About 600 metres west of the mound is Llidiart y Parc, the park gate. Across the A5 is "
        "a wood still called Parc, and the farm of Pen-y-parc, the head of the park, is said to mark its south-eastern corner. "
        "Its bounds seem to have followed the streams round the hillside in an almost complete circle. A deed of 1640 still "
        "names ‘Glyndyfrdwy Parke’, and at the end of the 1600s the scholar Edward Lhuyd knew it as a great wood.[[cite:gdw-heneb-park]]",
        "Owain’s land ran on up the valley, too. Rhagatt, less than two miles up the Dee towards Corwen, was on his Glyndyfrdwy "
        "estate, and Corwen itself beyond it.[[cite:gdw-brad-rhagatt,gdw-brad-commote]] From the mound to the edge of Corwen, "
        "this whole reach of the Dee valley was Owain’s country.",
        "## The Common of Croesau",
        "The war began with a quarrel over a piece of hill. On the high ground between the Dee and the Clwyd lay the common of "
        "Croesau, which belonged to Owain’s lordship of Glyndyfrdwy. His neighbour to the north was Reginald Grey, lord of "
        "Ruthin, and in King Richard II’s time Grey simply took it, on the excuse that it bordered his own land.[[cite:gdw-brad-croesau]]",
        "Owain did what a lawyer of the Inns of Court would do. He took the case to the king’s court in London, and he won it. "
        "Grey had to withdraw his men from the common, and he never forgave the Welshman who had beaten him in an English court "
        "before the eyes of the world.[[cite:gdw-brad-croesau]]",
        "Then a new king came to the throne. In 1399 Henry of Bolingbroke took the crown from Richard, and Grey, a friend of the "
        "new king, drove Owain’s people off Croesau once more. Still Owain kept the law. In the spring of 1400 he laid his case "
        "before Henry IV’s first Parliament. It would not hear him. The lords and the king took Grey’s side, and the lord of "
        "Glyndyfrdwy came home to the Dee knowing that there was no justice for him in England.[[cite:gdw-brad-croesau,gdw-llmuseum]]",
        "## Prince of Wales, 16 September 1400",
        "On 16 September 1400 the leading men of the country gathered here at Owain’s manor of Glyndyfrdwy and proclaimed him "
        "Prince of Wales. One account names fifteen of them, among them Hywel Cyffin, Dean of St Asaph, and Owain’s "
        "brothers-in-law Gruffudd and Philip Hanmer. Together they resolved to begin the rising.[[cite:ct-castlewales-glyn,ct-nation-llys]] Iolo Goch, the poet who had sung of "
        "Sycharth, stood at Owain’s side.[[cite:g19-bradley-1400]]",
        "Owain’s standard was raised at or near Glyndyfrdwy: the ancient red dragon of Wales on a white ground. To it came men "
        "from the vales of Edeirnion and Llangollen, from the uplands of Yale and Bryneglwys, from the banks of the Ceiriog and "
        "the head of the Clwyd and the far shore of Bala Lake. They were not the ragged rabble of the English chronicles. Most "
        "came well armed and well clad, a people used to war at home and abroad.[[cite:gdw-brad-standard]]",
        "In the van came the bards, carrying their harps and the bent bow, the sign of war. For a hundred years the bards had "
        "kept alive the memory of the princes and the old prophecy that a prince of the Cymry would wear the crown of Britain "
        "again. In Owain of Glyndyfrdwy they saw the prophecy come true, and it was the bards, more than anyone, who carried his "
        "name through every part of Wales.[[cite:gdw-brad-standard]]",
        "Two days later, on 18 September, Owain and his men fell on Ruthin, Grey’s own town, on its fair day. Attacks on the "
        "other English boroughs of the north-east followed one after another, and the war for Wales had begun.[[cite:g19-bradley-1400]]",
        "## Winters at Glyndyfrdwy",
        "King Henry answered from far away. In the autumn of 1400, at Worcester, he declared all Owain’s lands forfeit and "
        "gave them to his own half-brother, John Beaufort, Earl of Somerset. It was an empty gift. As Bradley wrote, the king "
        "little thought how many years would pass before any English lord could set foot on Sycharth or Glyndyfrdwy to take "
        "possession.[[cite:gdw-brad-winter]]",
        "That winter Owain held high festival at Glyndyfrdwy, and kept something of the state of a prince. In the winter of "
        "1401 he came back again with his captains and his bards, and through the short days and long nights the sound of song "
        "and feasting rang out above the Dee. The great castle of Chirk was not a dozen miles away and Dinas Brân stood in "
        "plain sight down the valley, yet no one came to drive the Prince of Wales from his own hall.[[cite:gdw-brad-winter]]",
        "Down the river at Llansantffraid Glyndyfrdwy, the village now called Carrog, stood a small stone building known as "
        "Carchardy Owain Glyndŵr, Owain Glyndŵr’s prison house. Samuel Lewis wrote in 1849 that tradition said the prince kept "
        "there the captives he took in battle.[[cite:gdw-lewis-llansantffraid]] In 1402 Owain took two great prisoners, Reginald "
        "Grey himself and Sir Edmund Mortimer, and Bradley wondered whether Mortimer had been held for a time at the little "
        "prison by the Dee, which still stood, in great decay, in his day.[[cite:gl-owain-dwb,gdw-brad-prison]]",
        "## The Fire of May 1403",
        "By 1403 Owain held most of Wales, and the English could reach him only by striking at his homes. In May of that year "
        "Henry, the king’s eldest son, the future Henry V, marched up from Shrewsbury with an army. He came first to Sycharth "
        "and burned it, with the houses of Owain’s tenants around it. Then he went on to Glyndyfrdwy, Owain’s other place, to "
        "look for him there.[[cite:g19-bradley-1403,gdw-brad-rhagatt]]",
        "Owain was not there. The prince burned the fine lodge in the park and laid waste the vale of Edeirnion, and the house "
        "in its moat was destroyed the same year.[[cite:g19-bradley-1403,gdw-cadw-me017]] Then he wrote proudly to his father of "
        "what he had done.",
        "He had burned timber and thatch, but he had not touched the war. Within weeks Owain was in the south, marching down "
        "the Tywi valley, where Llandovery and Carmarthen fell to him. The houses on the Dee and the Cynllaith were never "
        "rebuilt, and their lord was never taken.[[cite:g19-bradley-1403,gl-owain-dwb]]",
        "## After the War",
        "The grant to the Earl of Somerset stood on paper, and when the fighting was over Glyndyfrdwy at last passed into "
        "English hands. Some years after Owain’s death, Parliament softened towards his memory and passed a law that allowed his "
        "heirs to keep or win back part of his lands. His daughter Alice Scudamore tried to recover Glyndyfrdwy and Sycharth, "
        "but the Dee valley lordship was soon sold to the Salusburys of Bachymbyd and of Rug, near Corwen.[[cite:gdw-brad-after]]",
        "One of Owain’s sons, Maredudd, lived on. In 1421 the rolls of Henry V record the ‘Pardon of Meredith son of Owynus de "
        "Glendordy’. Even in the king’s own records, the family of the Prince of Wales was still the family of Glyndyfrdwy.[[cite:gdw-brad-after,gl-owain-dwb]]",
        "## Glyndyfrdwy Today",
        "The mound stands in a field beside the A5, between Corwen and the village of Glyndyfrdwy, with a small lay-by across "
        "the road and a stile into the field. Cadw’s board beside it tells its story. The moat lies across the same field, out "
        "of sight of the road, still wet on its north-east side. Both are scheduled monuments, protected by law, and are on "
        "private land, so please look from the stile and the roadside.[[cite:ct-castlewales-glyn,gdw-cadw-me017]]",
        "The village of Glyndyfrdwy grew up along Telford’s Holyhead Road, and the old railway along the river, now the "
        "Llangollen Railway, still has its station there. A walk down the valley brings you to Carrog, the old "
        "Llansantffraid Glyndyfrdwy, with its church of St Bride and its old bridge over the Dee.[[cite:gdw-brad-estates,gdw-lewis-llansantffraid]]",
        "Every year on 16 September, Owain Glyndŵr Day, people all over Wales remember the morning when the lord of this glen "
        "was made Prince of Wales. There is no better place to remember it than here, on the old mound above the Dee, looking "
        "down the valley that gave Owain his name.",
        "I have made my own 3D reconstruction of Glyndyfrdwy as it may have looked on 16 September 1400. You can walk through "
        "it further down this page, from the moated manor to Owain’s mound.",
        "## More to Read",
        "-> court-glyndyfrdwy.html | Walk through Glyndyfrdwy in 3D",
        "-> place-sycharth.html | Sycharth, Owain’s other court",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "-> person-mared-ferch-gruffudd.html | Mared, who claimed half of Glyndyfrdwy in 1277",
        "-> event-glyndwrs-rising.html | The rising of Owain Glyndŵr",
        "-> battle-ruthin.html | Ruthin, 18 September 1400: the first blow",
        "-> place-caerdrewyn.html | Caer Drewyn, above Corwen",
        "-> town-corwen.html | Corwen",
        "-> place-dinasbran.html | Dinas Brân",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, last king of all Powys",
        "-> ride-glyndwr.html | Ride with Glyndŵr, 1400",
    ],
    cy=[
        "Glyndyfrdwy yw glyn Dyfrdwy, y darn o’r dyffryn rhwng Corwen a Llangollen lle mae’r afon yn rhedeg yn gyflym rhwng "
        "bryniau coediog. Hwn oedd tir tadau Owain Glyndŵr, ac oddi wrtho y cymerodd ei enw. Yma, wrth yr hen domen ar fin y "
        "ffordd, y safai ei dŷ yn ei ffos, ac yma ar 16 Medi 1400 y cyhoeddodd ei bobl ef yn Dywysog Cymru. Nid oes lle yn holl "
        "hanes Cymru â gwell hawl i’w alw’n grud rhyfel Owain.[[cite:gdw-cadw-me017,ct-castlewales-glyn,gl-owain-dwb]]",
        "|| Y domen | Tua 6.5 metr o uchder, â chopa gwastad tua 12 metr ar draws[[cite:ct-coflein-glyn-mount,gdw-cadw-me017]]",
        "|| Y ffos | O gwmpas llwyfan tua 40 metr ar draws, tua 180 metr i’r dwyrain o’r domen[[cite:gdw-cadw-me017,ct-coflein-glyn-moat]]",
        "|| Cyhoeddi | 16 Medi 1400, gwneud Owain Glyndŵr yn Dywysog Cymru[[cite:ct-castlewales-glyn,ct-nation-llys]]",
        "|| Llosgi | Mai 1403, gan y Tywysog Harri, Harri V wedyn[[cite:g19-bradley-1403]]",
        "## Glyn yr Afon Sanctaidd",
        "Dyfrdwy yw enw Cymraeg afon Dee, a Glyndyfrdwy yn syml yw ei glyn. Rhan gyntaf enw’r afon yw dŵr neu dwfr. Darllenwyd "
        "ei diwedd mewn mwy nag un ffordd, ond y darlleniad a ffefrid yn nyddiau A. G. Bradley, cofiannydd Owain, oedd dwy, "
        "sanctaidd neu ddwyfol. Cytunai’r beirdd. O Spenser hyd Tennyson galwyd Dyfrdwy yn afon sanctaidd, ‘gan Frythoniaid "
        "gynt’, chwedl Spenser.[[cite:gdw-brad-name]]",
        "Ysgrifennodd Owain yr enw ei hun. Yn yr unig lofnod o’i eiddo sy’n hysbys o’r blynyddoedd cyn iddo gymryd urddas "
        "tywysog, geilw ei hun yn ‘Oweyn ap Griffith, Dominus de Glyn D’wfrdwy’, Owain ap Gruffudd, arglwydd Glyndyfrdwy. O’r "
        "teitl hwnnw y daeth yr enw y mae Cymru gyfan wedi’i adnabod wrtho byth oddi ar hynny: Glyndŵr, o lyn y dŵr.[[cite:gdw-brad-name,gl-owain-dwb]]",
        "Ni ddysgodd ei elynion erioed ei ddweud. Ysgrifennodd croniclwyr Lloegr ef yn Glendour, Glindor, Glendurdy, "
        "Glendowerdy a dwsin o ffyrdd eraill, ac oddi wrthynt hwy y daw Glendower Shakespeare. Yn nyffryn Dyfrdwy dywedai’r "
        "bobl ef yn eu ffordd eu hunain, yn gyflym, a gwnâi’r clercod yn Llundain eu gorau.[[cite:gdw-brad-name]]",
        "## Arglwyddi Glyndyfrdwy",
        "Teulu Owain oedd hen deulu brenhinol Powys. Drwy ei dad disgynnai o Fadog ap Maredudd, brenin olaf Powys gyfan, a fu "
        "farw yn 1160. Pan rannwyd Powys wedi marw Madog, aeth yr hanner gogleddol, Powys Fadog, i’w linach ef, gyda’i chaer yn "
        "Ninas Brân uwchben Llangollen a’i habaty yng Nglyn y Groes, ac roedd Glyndyfrdwy yn rhan ohoni.[[cite:gl-owain-dwb]]",
        "Drwy ei fam, Elen, deuai Owain o deulu brenhinol Deheubarth. Roedd hi’n gyd-aeres llinach hynaf teulu brenhinol y de, a "
        "daeth â thiroedd yng Ngheredigion iddo. Felly roedd y gŵr a gododd yn 1400 yn cario yn ei waed ei hun hawliau dwy o hen "
        "deyrnasoedd Cymru, a thrwy briodasau pellach gallai gyfrif Owain Gwynedd a Gruffudd ap Cynan ymhlith ei hynafiaid "
        "hefyd.[[cite:gl-owain-dwb]]",
        "Collodd tywysogion Powys Fadog lawer yn rhyfel 1282, ond ni chollasant bopeth. Adferwyd Glyndyfrdwy ar lan Dyfrdwy a "
        "Chynllaith ychydig filltiroedd i’r de i Ruffudd, ewythr dau etifedd ifanc Powys Fadog. Fe’i cofid fel y Barwn Gwyn, "
        "arglwydd Glyndyfrdwy, a bu farw tua 1300. Daliai ei deulu eu dwy arglwyddiaeth yn syth oddi wrth y brenin, heb "
        "arglwydd o’r Mers uwch eu pennau. Y pedwerydd mewn llinach uniongyrchol o’r Barwn Gwyn oedd Gruffudd Fychan, tad Owain, "
        "a phan fu farw Gruffudd Fychan, ychydig cyn 1370, daeth Owain, ei fab hynaf, yn arglwydd Glyndyfrdwy a Chynllaith yn ei "
        "dro.[[cite:gdw-brad-lineage,gl-owain-dwb]]",
        "## Arglwyddiaeth Gymreig Ymhlith y Mers",
        "Roedd cwmwd Glyndyfrdwy yn sir Feirionnydd, ar ei hymyl ddwyreiniol. I’r dwyrain roedd arglwyddiaethau’r Mers, y Waun, "
        "Maelor Gymraeg ac Iâl, yn cau amdano, ac i’r gogledd cyffyrddai ag arglwyddiaethau Rhuthun a Dinbych yn Nyffryn Clwyd. "
        "Arglwyddi mawr o Saeson oedd o’i gwmpas ym mhob man. Eto i gyd arglwyddiaeth Gymreig oedd Glyndyfrdwy o hyd, yn nwylo "
        "arglwydd o Gymro o’r hen linach frenhinol, gyda’i lysoedd maenor ei hun.[[cite:gdw-brad-commote]]",
        "Mae’n rhaid bod Corwen, lle mae’r dyffrynnoedd yn cwrdd, ar dir Owain ei hun. Lle bach ydoedd, heb siarter na "
        "bwrdeistref, ond roedd yn fan ymgynnull nodedig adeg rhyfel, ac ar y bryn uwch ei ben edrychai hen gaer gerrig Caer "
        "Drewyn i lawr ar y dyffryn i gyd. Yn 1165 roedd tywysogion Cymru wedi ymgynnull yng Nghorwen yn un llu mawr a throi’r "
        "Brenin Harri II yn ôl ar y Berwyn.[[cite:gdw-brad-commote,g81-brut-corwen,g75-lewis-corwen]]",
        "Nid mewn trefi y trigai pobl yr arglwyddiaeth. Roedd gan bob teulu ei dyddyn ar y llethr neu mewn llannerch a dorrwyd o’r "
        "coed, â gwartheg ar y dolydd wrth yr afon a defaid ar y bryniau uwchlaw. Gwlad o deuluoedd Cymreig rhydd oedd hi, ac "
        "edrychai at yr arglwydd yng Nglyndyfrdwy fel ei harglwydd ei hun.[[cite:gdw-brad-commote]]",
        "## Dau Gartref Owain",
        "Roedd gan Owain ddau brif dŷ. Un oedd Sycharth, yng Nghynllaith dros y bryniau i’r de-ddwyrain, y llys pren ar ei domen "
        "a ganmolodd Iolo Goch yn ei gywydd enwog. Roedd y llall yma. Dywed y Bywgraffiadur Cymreig yn syml ei fod yn byw yng "
        "Ngharrog a Sycharth, Carrog yn bentref Llansantffraid Glyndyfrdwy ychydig i lawr yr afon.[[cite:gl-owain-dwb,gdw-brad-estates]]",
        "Tybiai Bradley mai Sycharth oedd y tŷ gorau, ond mai Glyndyfrdwy oedd yr ystad bwysicaf. Tybiai hefyd mai hi oedd y "
        "wlad harddaf. Roedd Sycharth yn hyfryd, meddai, ond ni ellid ei chymharu â ‘gem bron yn ddigymar golygfeydd Cymru’, "
        "lle mae dyffrynnoedd Edeirnion a Llangollen yn cwrdd ymhlith coed a cheunentydd swnllyd Glyndyfrdwy. Gwelai hi’n grud "
        "addas i’r ffigur mwyaf rhamantus yn hanes Cymru.[[cite:gdw-brad-estates]]",
        "Nid pennaeth o gefn gwlad oedd arglwydd ifanc Glyndyfrdwy. Treuliodd amser yn Llundain yn Ysbytai’r Frawdlys, yn dysgu’r "
        "gyfraith a ffyrdd y llys. Priododd Marged, merch Syr Dafydd Hanmer o Faelor, barnwr Mainc y Brenin, tua 1383, a "
        "dwy flynedd yn ddiweddarach marchogodd gyda byddin y brenin i’r Alban. Yn ei wlad ei hun roedd yn enwog am ei groeso, "
        "ac roedd y beirdd wrth ei fwrdd bob amser.[[cite:gl-owain-dwb,gdw-brad-estates]]",
        "## Y Mwnt a’r Ffos",
        "Mae dau beth ar ôl o lys Owain yn nyffryn Dyfrdwy, a gellir gweld y ddau heddiw. Y cyntaf yw’r domen wrth ymyl yr A5, "
        "a elwir ers cyn cof yn Fwnt Owain Glyndŵr. Mae’n codi tua 6.5 metr o’r cae, ar fryncyn uwchben clogwyn afon Dyfrdwy, "
        "â chopa hirgrwn gwastad tua 12 metr ar draws.[[cite:ct-coflein-glyn-mount,gdw-cadw-me017]]",
        "Mwnt yw hi, tomen castell cynnar. Cred Cadw iddi gael ei chodi yn y 1100au i reoli’r ffordd ar hyd y dyffryn, ac ni "
        "chafwyd beili wrth ei hymyl erioed. Erbyn dyddiau Owain roedd hi eisoes yn hen, castell ei hynafiaid, arglwyddi’r glyn "
        "hwn, ac o’i chopa gallai gwyliwr weld unrhyw un yn dod ar hyd y dyffryn o Gorwen neu o Langollen.[[cite:gdw-cadw-me017,ct-coflein-glyn-mount,ct-am-glyn]]",
        "Yr ail yw’r ffos. Tua 180 metr i’r dwyrain o’r domen, mewn pant o’r golwg o’r ffordd, mae ffos lydan yn rhedeg o gwmpas "
        "llwyfan gwastad tua 40 metr ar draws. Mae rhwng 10 a 15 metr o led, ac ar ei hochr ogledd-ddwyreiniol, lle bwydai nant "
        "hi, mae’n dal dŵr o hyd. Credir mai’r llwyfan hwn yw safle tŷ Owain, plasty pren a ddinistriwyd yn 1403. Dywed y plac a "
        "osododd Cadw wrth y domen fod y faenor wedi’i hamddiffyn gan ffos o ddŵr, palis a phorth.[[cite:gdw-cadw-me017,ct-coflein-glyn-moat,ct-castlewales-glyn]]",
        "Dangosir y ffos yn glir ar fap y degwm, yn y cae nesaf at y domen.[[cite:gdw-llmuseum]] Yn 1901 gallai Bradley weld olion "
        "gwan y tŷ dan y dywarchen o hyd, yn y ddôl gul rhwng Ffordd Caergybi a’r afon, a dywedasai hen wŷr yr ardal wrth gyfaill "
        "iddo fod llawer o waith cerrig ar wasgar yno yn eu hieuenctid.[[cite:gdw-brad-estates]] Nid oes neb wedi cloddio’r "
        "llwyfan eto, ac mae Cadw yn ei gyfrif o bwys cenedlaethol am yr hyn a all fod o dan y glaswellt o hyd.[[cite:gdw-cadw-me017]]",
        "## Parc Owain",
        "Roedd gan arglwydd Glyndyfrdwy barc, darn mawr o goed a phorfa wedi’i gau â pheilon, a phorthordy ynddo. Fe wyddom "
        "amdano gan ei elyn. Ym Mai 1403 ysgrifennodd y Tywysog Harri at ei dad ei fod wedi llosgi ‘porthordy hardd yn ei barc’ "
        "yng Nglyndyfrdwy.[[cite:g19-bradley-1403,gdw-llmuseum]]",
        "Mae’r tir yn ei gofio o hyd. Tua 600 metr i’r gorllewin o’r domen mae Llidiart y Parc. Dros yr A5 mae coed a elwir o "
        "hyd yn Parc, a dywedir bod fferm Pen-y-parc yn nodi ei gornel dde-ddwyreiniol. Ymddengys fod ei ffiniau’n dilyn y "
        "nentydd o gwmpas y llethr mewn cylch bron yn gyflawn. Mae gweithred o 1640 yn dal i enwi ‘Glyndyfrdwy Parke’, ac ar "
        "ddiwedd y 1600au roedd yr ysgolhaig Edward Lhuyd yn ei adnabod fel coedwig fawr.[[cite:gdw-heneb-park]]",
        "Âi tir Owain ymlaen i fyny’r dyffryn hefyd. Roedd Rhagatt, lai na dwy filltir i fyny Dyfrdwy tua Chorwen, ar ei ystad "
        "yng Nglyndyfrdwy, a Chorwen ei hun y tu hwnt iddo.[[cite:gdw-brad-rhagatt,gdw-brad-commote]] O’r domen hyd at gyrion "
        "Corwen, gwlad Owain oedd y darn hwn i gyd o ddyffryn Dyfrdwy.",
        "## Comin Croesau",
        "Dechreuodd y rhyfel â chweryl am ddarn o fryn. Ar y tir uchel rhwng Dyfrdwy a Chlwyd roedd comin Croesau, a berthynai "
        "i arglwyddiaeth Owain yng Nglyndyfrdwy. Ei gymydog i’r gogledd oedd Reginald Grey, arglwydd Rhuthun, ac yn amser y "
        "Brenin Rhisiart II cymerodd Grey ef yn syml, ar yr esgus ei fod yn ffinio â’i dir ei hun.[[cite:gdw-brad-croesau]]",
        "Gwnaeth Owain yr hyn a wnâi cyfreithiwr o Ysbytai’r Frawdlys. Aeth â’r achos i lys y brenin yn Llundain, ac enillodd. "
        "Bu’n rhaid i Grey dynnu ei wŷr yn ôl o’r comin, ac ni faddeuodd byth i’r Cymro a’i curodd mewn llys yn Lloegr gerbron "
        "llygaid y byd.[[cite:gdw-brad-croesau]]",
        "Yna daeth brenin newydd i’r orsedd. Yn 1399 cymerodd Harri o Bolingbroke y goron oddi ar Risiart, a gyrrodd Grey, "
        "cyfaill i’r brenin newydd, bobl Owain oddi ar Groesau unwaith eto. Parchai Owain y gyfraith o hyd. Yng ngwanwyn 1400 "
        "gosododd ei achos gerbron Senedd gyntaf Harri IV. Ni fynnai ei wrando. Ochrodd yr arglwyddi a’r brenin â Grey, a daeth "
        "arglwydd Glyndyfrdwy adref at Ddyfrdwy gan wybod nad oedd cyfiawnder iddo yn Lloegr.[[cite:gdw-brad-croesau,gdw-llmuseum]]",
        "## Tywysog Cymru, 16 Medi 1400",
        "Ar 16 Medi 1400 daeth gwŷr blaenllaw’r wlad ynghyd yma ym maenor Owain yng Nglyndyfrdwy a’i gyhoeddi’n Dywysog Cymru. "
        "Mae un hanes yn enwi pymtheg ohonynt, yn eu plith Hywel Cyffin, Deon Llanelwy, a brodyr yng nghyfraith Owain, Gruffudd "
        "a Philip Hanmer. Gyda’i gilydd penderfynasant gychwyn y gwrthryfel.[[cite:ct-castlewales-glyn,ct-nation-llys]] Safai Iolo Goch, y bardd a "
        "ganodd i Sycharth, wrth ochr Owain.[[cite:g19-bradley-1400]]",
        "Codwyd baner Owain yng Nglyndyfrdwy neu’n agos ato: hen ddraig goch Cymru ar gefndir gwyn. Ati daeth gwŷr o "
        "ddyffrynnoedd Edeirnion a Llangollen, o ucheldiroedd Iâl a Bryneglwys, o lannau Ceiriog a blaenau Clwyd a glan bellaf "
        "Llyn Tegid. Nid y giwed garpiog yng nghronicl y Saeson oeddent. Daeth y rhan fwyaf wedi’u harfogi a’u dilladu’n dda, "
        "pobl a oedd yn hen gyfarwydd â rhyfel gartref a thramor.[[cite:gdw-brad-standard]]",
        "Ar y blaen daeth y beirdd, yn cario eu telynau a’r bwa plyg, arwydd rhyfel. Am gan mlynedd roedd y beirdd wedi cadw’n "
        "fyw y cof am y tywysogion a’r hen broffwydoliaeth y gwisgai tywysog o’r Cymry goron Prydain eto. Yn Owain o Lyndyfrdwy "
        "gwelsant y broffwydoliaeth yn dod yn wir, a’r beirdd, yn fwy na neb, a gariodd ei enw drwy bob rhan o Gymru.[[cite:gdw-brad-standard]]",
        "Ddeuddydd yn ddiweddarach, ar 18 Medi, ymosododd Owain a’i wŷr ar Ruthun, tref Grey ei hun, ar ddiwrnod ei ffair. "
        "Dilynodd ymosodiadau ar fwrdeistrefi Seisnig eraill y gogledd-ddwyrain y naill ar ôl y llall, ac roedd y rhyfel dros "
        "Gymru wedi dechrau.[[cite:g19-bradley-1400]]",
        "## Gaeafau yng Nglyndyfrdwy",
        "Atebodd y Brenin Harri o bell. Yn hydref 1400, yng Nghaerwrangon, cyhoeddodd fod holl diroedd Owain wedi’u fforffedu "
        "a’u rhoi i’w hanner brawd ei hun, John Beaufort, Iarll Somerset. Rhodd wag ydoedd. Fel yr ysgrifennodd Bradley, ychydig "
        "a feddyliai’r brenin faint o flynyddoedd a âi heibio cyn y gallai unrhyw arglwydd o Sais roi troed ar Sycharth neu "
        "Lyndyfrdwy i’w meddiannu.[[cite:gdw-brad-winter]]",
        "Y gaeaf hwnnw cynhaliodd Owain wledd fawr yng Nglyndyfrdwy, a chadw rhywfaint o urddas tywysog. Yng ngaeaf 1401 daeth "
        "yn ôl eto gyda’i gapteiniaid a’i feirdd, a thrwy’r dyddiau byr a’r nosweithiau hir seiniai cân a gwledda uwchben "
        "Dyfrdwy. Nid oedd castell mawr y Waun ddwsin o filltiroedd i ffwrdd, a safai Dinas Brân yn amlwg i lawr y dyffryn, ac "
        "eto ni ddaeth neb i yrru Tywysog Cymru o’i neuadd ei hun.[[cite:gdw-brad-winter]]",
        "I lawr yr afon yn Llansantffraid Glyndyfrdwy, y pentref a elwir yn Garrog heddiw, safai adeilad carreg bach a elwid "
        "yn Garchardy Owain Glyndŵr. Ysgrifennodd Samuel Lewis yn 1849 fod traddodiad yn dweud mai yno y cadwai’r tywysog y "
        "carcharorion a ddaliai mewn brwydr.[[cite:gdw-lewis-llansantffraid]] Yn 1402 daliodd Owain ddau garcharor mawr, Reginald "
        "Grey ei hun a Syr Edmund Mortimer, a holai Bradley a gadwyd Mortimer am gyfnod yn y carchar bach wrth Ddyfrdwy, a "
        "safai o hyd, yn adfail mawr, yn ei ddydd ef.[[cite:gl-owain-dwb,gdw-brad-prison]]",
        "## Tân Mai 1403",
        "Erbyn 1403 daliai Owain y rhan fwyaf o Gymru, ac ni allai’r Saeson ei gyrraedd ond drwy daro ei gartrefi. Ym Mai y "
        "flwyddyn honno gorymdeithiodd Harri, mab hynaf y brenin, Harri V wedyn, i fyny o Amwythig â byddin. Daeth yn gyntaf i "
        "Sycharth a’i llosgi, gyda thai deiliaid Owain o’i chwmpas. Yna aeth ymlaen i Lyndyfrdwy, lle arall Owain, i chwilio "
        "amdano yno.[[cite:g19-bradley-1403,gdw-brad-rhagatt]]",
        "Nid oedd Owain yno. Llosgodd y tywysog y porthordy hardd yn y parc a diffeithio dyffryn Edeirnion, a dinistriwyd y tŷ yn "
        "ei ffos yr un flwyddyn.[[cite:g19-bradley-1403,gdw-cadw-me017]] Yna ysgrifennodd yn falch at ei dad am yr hyn a wnaethai.",
        "Roedd wedi llosgi coed a gwellt, ond nid oedd wedi cyffwrdd â’r rhyfel. O fewn wythnosau roedd Owain yn y de, yn "
        "gorymdeithio i lawr Dyffryn Tywi, lle syrthiodd Llanymddyfri a Chaerfyrddin iddo. Ni chodwyd y tai ar lan Dyfrdwy a "
        "Chynllaith byth eto, ac ni ddaliwyd eu harglwydd erioed.[[cite:g19-bradley-1403,gl-owain-dwb]]",
        "## Wedi’r Rhyfel",
        "Safai’r rhodd i Iarll Somerset ar bapur, a phan ddaeth yr ymladd i ben aeth Glyndyfrdwy o’r diwedd i ddwylo Saeson. "
        "Rai blynyddoedd wedi marw Owain, tynerodd y Senedd tuag at ei goffa a phasio cyfraith a ganiatâi i’w etifeddion gadw "
        "neu ennill yn ôl ran o’i diroedd. Ceisiodd ei ferch Alis Scudamore adennill Glyndyfrdwy a Sycharth, ond gwerthwyd "
        "arglwyddiaeth dyffryn Dyfrdwy yn fuan i deulu Salbri Bachymbyd a’r Rhug, ger Corwen.[[cite:gdw-brad-after]]",
        "Bu un o feibion Owain, Maredudd, fyw ar ei ôl. Yn 1421 mae rholiau Harri V yn cofnodi ‘Pardwn Maredudd fab Owynus de "
        "Glendordy’. Hyd yn oed yng nghofnodion y brenin ei hun, teulu Glyndyfrdwy oedd teulu Tywysog Cymru o hyd.[[cite:gdw-brad-after,gl-owain-dwb]]",
        "## Glyndyfrdwy Heddiw",
        "Saif y domen mewn cae wrth ymyl yr A5, rhwng Corwen a phentref Glyndyfrdwy, â chilfan fach dros y ffordd a sticil i’r "
        "cae. Mae bwrdd Cadw wrth ei hymyl yn adrodd ei hanes. Mae’r ffos ar draws yr un cae, o’r golwg o’r ffordd, yn wlyb o "
        "hyd ar ei hochr ogledd-ddwyreiniol. Mae’r ddwy’n henebion cofrestredig, wedi’u diogelu gan y gyfraith, ac ar dir "
        "preifat, felly edrychwch o’r sticil ac o fin y ffordd.[[cite:ct-castlewales-glyn,gdw-cadw-me017]]",
        "Tyfodd pentref Glyndyfrdwy ar hyd Ffordd Caergybi Telford, ac mae gan yr hen reilffordd ar hyd yr afon, Rheilffordd "
        "Llangollen heddiw, ei gorsaf yno o hyd. Daw taith i lawr y dyffryn â chi i Garrog, hen Lansantffraid Glyndyfrdwy, gyda’i "
        "heglwys Sant Ffraid a’i hen bont dros Ddyfrdwy.[[cite:gdw-brad-estates,gdw-lewis-llansantffraid]]",
        "Bob blwyddyn ar 16 Medi, Diwrnod Owain Glyndŵr, mae pobl ledled Cymru’n cofio’r bore pan wnaed arglwydd y glyn hwn yn "
        "Dywysog Cymru. Nid oes lle gwell i’w gofio nag yma, ar yr hen domen uwchben Dyfrdwy, yn edrych i lawr y dyffryn a roes "
        "ei enw i Owain.",
        "Rwyf wedi gwneud fy ailgread 3D fy hun o Lyndyfrdwy fel y gallai fod wedi edrych ar 16 Medi 1400. Gallwch gerdded drwyddo "
        "yn is ar y dudalen hon, o’r faenor yn ei ffos at domen Owain.",
        "## Rhagor i’w Ddarllen",
        "-> court-glyndyfrdwy.html | Cerdded drwy Lyndyfrdwy mewn 3D",
        "-> place-sycharth.html | Sycharth, llys arall Owain",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "-> person-mared-ferch-gruffudd.html | Mared, a hawliodd hanner Glyndyfrdwy yn 1277",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "-> battle-ruthin.html | Rhuthun, 18 Medi 1400: yr ergyd gyntaf",
        "-> place-caerdrewyn.html | Caer Drewyn, uwchben Corwen",
        "-> town-corwen.html | Corwen",
        "-> place-dinasbran.html | Dinas Brân",
        "-> person-madog-ap-maredudd.html | Madog ap Maredudd, brenin olaf Powys gyfan",
        "-> ride-glyndwr.html | Marchogaeth gyda Glyndŵr, 1400",
    ],
)
