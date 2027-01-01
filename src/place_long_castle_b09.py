"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b09:
Gwydir Castle (new place "gwydir-castle"), Hawarden Old Castle (new place "hawarden-old-castle"), Loughor Castle (new
place "loughor-castle") and Neath Castle (new place "neath-castle"). Same format as src/place_long.py. None of the four
had a place, LONG, GROW or five-minute entry before, so nothing old was taken out. The 1282 attack on Hawarden has its
own page (LONG["hawarden1282"], battle-hawarden.html); this page links it and tells it only briefly.

New sources, prefix cb09-, each opened and read on 1 December 2026: Samuel Lewis, A Topographical Dictionary of Wales
(1849, British History Online: Hawarden, Llanrwst, Loughor, Neath); Thomas Pennant, Tours in Wales (1883 edition), vol. I
(Hawarden) and vol. II (Gwydir and Llanrwst); J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874),
vol. I; G. T. Clark, Mediaeval Military Architecture in England (1884), vol. I, and The Land of Morgan (1883); J. E.
Lloyd, A History of Wales (1911), vol. II; Brut y Tywysogion, ed. John Williams ab Ithel (Rolls Series, 1860); Gerald of
Wales, The Itinerary through Wales (Everyman, 1908); Cadw's visitor page for Loughor Castle. Older keys (gh-, e8a-, dw-,
cr-, pt-, b3g-, g05-, g07-, g24-, g31-, t3a-, kw-, cp-, pi-) are reused for what their notes say.

Pictures: Gwydir and Hawarden use files already in photo_files.json. Loughor and Neath have no file there and no
gallery id, so they have no PHOTOS entry; the Commons files to fetch are in PHOTOS_WANTED below (not read by the build).
Loughor's page is shorter than ten minutes: the sources that open from here hold no more about it.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_PEN = ("Thomas Pennant, ed. John Rhys (Caernarvon: H. Humphreys, 1883; first published 1778–83); Internet Archive",
        "Thomas Pennant, gol. John Rhys (Caernarfon: H. Humphreys, 1883; cyhoeddwyd gyntaf 1778–83); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_BRUT = ("ed. John Williams ab Ithel (London: Longman, 1860, Rolls Series); Internet Archive",
         "gol. John Williams ab Ithel (Llundain: Longman, 1860, Cyfres y Rolls); Internet Archive")
_CLM = ("G. T. Clark (London: Smith, Elder, 1883); Internet Archive", "G. T. Clark (Llundain: Smith, Elder, 1883); Internet Archive")
_GER = ("Gerald of Wales, 1191; translated by Sir Richard Colt Hoare, Everyman’s Library (Dent, 1908); Internet Archive",
        "Gerallt Gymro, 1191; cyfieithiad Syr Richard Colt Hoare, Everyman’s Library (Dent, 1908); Internet Archive")

# ---------- Gwydir ----------
_s("cb09-lewis-llanrwst", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Llanrwst", *_LEWIS,
   "The Carnarvonshire part of Llanrwst parish is the township of Gwydir; in 952 Llanrwst saw a battle between the sons of "
   "Hywel Dda and the sons of Idwal Foel; the old mansion of Gwydir stands among oak woods on the rocks between the Conwy and "
   "the Llugwy, at the foot of the precipice of Carreg y Gwalch, ‘the rock of the falcon’, built by John Wynn ap Maredudd "
   "in 1555 by the initials and date over the gateway, an irregular quadrangular pile with an inner and an outer court; it "
   "was taken down in 1816 and a smaller house built, a portion of the old mansion being kept and fitted up; above it stood "
   "Upper Gwydir, built in 1604 by Sir John Wynn and lately pulled down; the bridge of three arches was built about 1636 "
   "under an order of the privy council of Charles I from a plan by Inigo Jones, the third arch rebuilt in 1703; the Gwydir "
   "chapel beside the church was built by Sir Richard Wynn as the family’s burial place, from a design by Inigo Jones, with "
   "brasses of the family, a carved roof said to have come from Maenan Abbey about three miles away, and a marble tablet "
   "tracing the pedigree to Owain Gwynedd; near it lies the armed effigy of Hywel Coetmor, grandson of Dafydd, brother of "
   "Llywelyn ap Gruffudd, owner of the Gwydir estate, which one of his descendants sold to the Wynns.",
   "Trefgordd Gwydir yw rhan Sir Gaernarfon o blwyf Llanrwst; yn 952 bu brwydr yn Llanrwst rhwng meibion Hywel Dda a meibion "
   "Idwal Foel; saif hen blasty Gwydir ymysg coed derw ar y creigiau rhwng Conwy a Llugwy, wrth droed clogwyn Carreg y "
   "Gwalch, a godwyd gan John Wynn ap Maredudd yn 1555 yn ôl y llythrennau a’r dyddiad uwchben y porth, adeilad afreolaidd "
   "o amgylch cwrt mewnol a chwrt allanol; tynnwyd ef i lawr yn 1816 a chodwyd tŷ llai, gan gadw a thrwsio rhan o’r hen "
   "blasty; uwch ei ben safai Gwydir Uchaf, a godwyd yn 1604 gan Syr John Wynn ac a dynnwyd i lawr yn ddiweddar; codwyd y "
   "bont dri bwa tua 1636 ar orchymyn cyfrin gyngor Siarl I o gynllun gan Inigo Jones, a’r trydydd bwa wedi’i ailgodi yn "
   "1703; codwyd capel Gwydir wrth yr eglwys gan Syr Richard Wynn yn fan claddu i’r teulu, o gynllun gan Inigo Jones, gyda "
   "phresau’r teulu, to cerfiedig y dywedir iddo ddod o Abaty Maenan tua thair milltir i ffwrdd, a llechen farmor yn olrhain "
   "yr ach i Owain Gwynedd; gerllaw gorwedd delw arfog Hywel Coetmor, ŵyr Dafydd, brawd Llywelyn ap Gruffudd, perchennog "
   "ystad Gwydir, a werthwyd gan un o’i ddisgynyddion i’r Wyniaid.",
   _BHO + "pp85-98")
_s("cb09-pennant-gwydir", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru",
   "Tours in Wales, vol. II, pp. 296–300 and 303–305: Gwedir and Llanrwst", *_PEN,
   "Beneath the wooded rock of Carreg y Gwalch, the Rock of the Falcon, the retreat of Dafydd ap Siencyn, a famous partisan of "
   "the house of Lancaster, who hid in a cave still called Ogof Dafydd ap Siencyn, and where the noblest oaks in all Wales grew within "
   "memory, stands the ancient house of Gwedir, built round a greater and a lesser court; over the gateway is the date 1555 "
   "with I. W., for John Wynn ap Maredudd, grandfather of Sir John; Pennant guessed the name came from gwaed-dir, ‘the bloody "
   "land’, after old battles, and his editor John Rhys wrote that the name is pronounced Gwydir and its meaning uncertain; "
   "the story that it was the first house in Wales with glass windows is not well founded, for an older Welsh poet, whom "
   "Pennant took to be Cynddelw Brydydd Mawr, already wrote of glass windows; on a rock above stood Upper Gwedir, a kind of "
   "summer-house built by Sir John Wynn in 1604, its walls covered with inscriptions, with a Welsh englyn over the door "
   "calling it ‘a second paradise … a palace of royalty’; it had lately been pulled down, but the family chapel near the "
   "old house was kept and service held there every Sunday evening; Sir John was sent to London to study law in 1574 and "
   "made a baronet in June 1611; Gwedir passed in 1678 by the marriage of Mary, daughter of Sir Richard Wynn, to Robert, "
   "Marquis of Lindsey, later of the Dukes of Ancaster; the Llanrwst bridge, the boasted plan of Inigo Jones, has three arches, "
   "the middle one fifty-nine feet wide, the third rebuilt in 1703; in the Gwydir chapel are brasses of Sir John Wynn and of "
   "his wife Sidney by Sylvanus Crue, and a half-length of Dame Sarah Wynn, wife of Sir Richard, by William Vaughan, ‘the most "
   "beautiful piece of engraving I ever saw’; Sir Richard was groom of the bedchamber to Charles I when Prince of Wales, went "
   "with him to Spain in 1623 and wrote an account of the journey; the armed stone figure of Hywel Coetmor, grandson of the "
   "knight at Betws, who owned Gwedir; the stone coffin of Llywelyn the Great, brought from Conwy abbey at the Dissolution.",
   "Dan graig goediog Carreg y Gwalch, lloches Dafydd ap Siencyn, cefnogwr enwog i dŷ Lancaster, a ymguddiai mewn "
   "ogof a elwir o hyd yn Ogof Dafydd ap Siencyn, a lle tyfai’r derw gorau yng Nghymru o fewn cof, saif hen dŷ Gwedir, wedi’i godi o "
   "amgylch cwrt mawr a chwrt llai; uwchben y porth mae’r dyddiad 1555 gydag I. W., am John Wynn ap Maredudd, taid Syr John; "
   "tybiai Pennant mai o gwaed-dir y daeth yr enw, ar ôl hen frwydrau, ac ysgrifennodd ei olygydd John Rhys mai Gwydir yw’r "
   "ynganiad a bod yr ystyr yn ansicr; nid oes sail i’r stori mai hwn oedd y tŷ cyntaf yng Nghymru â ffenestri gwydr, gan "
   "fod bardd hŷn, Cynddelw Brydydd Mawr ym marn Pennant, eisoes yn sôn am ffenestri gwydr; ar graig uwchlaw safai Gwedir "
   "Uchaf, math o dŷ haf a godwyd gan Syr John Wynn yn 1604, a’i furiau’n llawn arysgrifau, gydag englyn Cymraeg uwchben y "
   "drws yn ei alw’n ‘ail nef … brenhinlle’; roedd wedi’i dynnu i lawr yn ddiweddar, ond cadwyd capel y teulu ger yr hen dŷ, "
   "a chynhelid gwasanaeth yno bob nos Sul; anfonwyd Syr John i Lundain i astudio’r gyfraith yn 1574 a’i wneud yn farwnig ym "
   "Mehefin 1611; aeth Gwedir yn 1678 drwy briodas Mary, merch Syr Richard Wynn, â Robert, Ardalydd Lindsey, wedyn yn eiddo i "
   "Ddugiaid Ancaster; mae gan bont Llanrwst, cynllun enwog Inigo Jones, dri bwa, a’r un canol yn hanner can troedfedd a naw "
   "o led, a’r trydydd wedi’i ailgodi yn 1703; yng nghapel Gwydir mae presau Syr John Wynn a’i wraig Sidney gan Sylvanus "
   "Crue, a hanner llun o’r Fonesig Sarah Wynn, gwraig Syr Richard, gan William Vaughan, ‘y darn harddaf o engrafiad a welais "
   "erioed’; roedd Syr Richard yn was ystafell wely i Siarl I pan oedd yn Dywysog Cymru, aeth gydag ef i Sbaen yn 1623 ac "
   "ysgrifennu hanes y daith; delw garreg arfog Hywel Coetmor, ŵyr y marchog ym Metws, a fu’n berchen ar Wedir; arch garreg "
   "Llywelyn Fawr, a ddygwyd o abaty Conwy adeg y Diddymu.",
   _AO + "toursinwales02penn")

# ---------- Hawarden ----------
_s("cb09-lewis-hawarden", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Hawarden (the castle)", *_LEWIS,
   "Hawarden passed with the earldom of Chester to Hugh Lupus; the castle was built soon after and held by Roger Fitz "
   "Valerine, then by the Montalts, barons of Mold, stewards of the palatinate, who made it their chief residence; it stood "
   "in the only part of the March by which the English could reach the heart of North Wales; in 1277 Edward I camped his army on Saltney marsh in the parish while his pioneers "
   "cut roads through the forest, until Flint was built and Rhuddlan strengthened; in 1737 a new channel of the Dee from "
   "Chester through Saltney marsh was finished under an act of 1734, and over 3,000 acres north of the Dee were enclosed "
   "between 1754 and 1790, now the township of Sealand; in 1280 it is named ‘Castrum "
   "Regis’; on the death of Robert, last baron of Montalt, in the first year of Edward III, it went to Queen Isabella and then "
   "the crown; Edward III granted it in 1337 to William Montacute, Earl of Salisbury, whose grand-nephew John was beheaded at "
   "Cirencester in 1400; Henry IV gave it to his son Thomas, Duke of Clarence; it came to the Stanleys, and Henry VII spent "
   "time there with his mother, Margaret, Countess of Richmond, wife of Thomas Stanley, Earl of Derby, to hunt and to "
   "reconcile the earl after the execution of his brother Sir William Stanley; the Earls of Derby held it till 1651; in the "
   "Civil War it was betrayed by its governor to Parliament, retaken by royalists under Lieutenant-Colonel Marrow after a "
   "fortnight, besieged by Major-General Mytton after Chester fell, and surrendered on honourable terms on the king’s orders; "
   "towards the close of that year Parliament voted it dismantled with four other castles; Serjeant Glynne bought it from "
   "the sequestrators; the ruins stand on an artificial eminence at the east end of the town, in the park, with wide and "
   "deep trenches filled with trees; the plan was five-sided, with a strong gateway on the west and a barbican; the keep, a "
   "round tower in one angle, is nearly entire, with fragments of walls and underground chambers used as dungeons; Hawarden "
   "Castle, the seat of Sir Stephen Glynne, is a stately castellated mansion in a wide park.",
   "Aeth Penarlâg gydag iarllaeth Caer i Huw Lupus; codwyd y castell yn fuan wedyn a’i ddal gan Roger Fitz Valerine, yna "
   "gan y Montaltiaid, barwniaid yr Wyddgrug, stiwardiaid y balatiniaeth, a’i gwnaeth yn brif gartref iddynt; safai yn yr "
   "unig ran o’r Mers y gallai’r Saeson gyrraedd calon Gogledd Cymru drwyddi; yn 1277 gwersyllodd Edward I ei fyddin ar gors Saltney yn y plwyf tra torrai ei arloeswyr ffyrdd "
   "trwy’r goedwig, nes codi’r Fflint a chryfhau Rhuddlan; yn 1737 gorffennwyd sianel newydd i Ddyfrdwy o Gaer drwy gors "
   "Saltney dan ddeddf 1734, ac amgaewyd dros 3,000 erw i’r gogledd o Ddyfrdwy rhwng 1754 a 1790, trefgordd Sealand "
   "heddiw; yn 1280 fe’i gelwir yn ‘Castrum Regis’; wedi "
   "marw Robert, barwn olaf Montalt, ym mlwyddyn gyntaf Edward III, aeth i’r Frenhines Isabella ac wedyn i’r Goron; rhoddodd "
   "Edward III ef yn 1337 i William Montacute, Iarll Salisbury, a dorrwyd pen ei or-nai John yn Cirencester yn 1400; "
   "rhoddodd Harri IV ef i’w fab Thomas, Dug Clarence; daeth i’r Stanleys, a threuliodd Harri VII amser yno gyda’i fam, "
   "Margaret, Iarlles Richmond, gwraig Thomas Stanley, Iarll Derby, i hela ac i gymodi â’r iarll wedi dienyddio ei frawd Syr "
   "William Stanley; daliodd Ieirll Derby ef hyd 1651; yn y Rhyfel Cartref bradychwyd ef gan ei lywodraethwr i’r Senedd, "
   "adenillwyd ef gan y Brenhinwyr dan yr Is-gyrnol Marrow wedi pythefnos, gwarchaewyd arno gan yr Uwchfrigadydd Mytton wedi "
   "cwymp Caer, ac fe’i hildiwyd ar delerau anrhydeddus ar orchymyn y brenin; tua diwedd y flwyddyn honno pleidleisiodd y "
   "Senedd i’w ddatgymalu gyda phedwar castell arall; prynodd y Sarsiant Glynne ef gan y sawl a atafaelodd yr ystadau; saif "
   "yr adfeilion ar godiad tir artiffisial ym mhen dwyreiniol y dref, yn y parc, gyda ffosydd llydan a dwfn yn llawn coed; "
   "roedd y cynllun yn bumochrog, gyda phorth cryf ar y gorllewin a barbican; mae’r gorthwr, tŵr crwn mewn un gornel, bron yn "
   "gyfan, gyda darnau o furiau a siambrau tanddaearol a ddefnyddid yn gelloedd; plasty castellog urddasol mewn parc eang yw "
   "Castell Penarlâg, cartref Syr Stephen Glynne.",
   _BHO + "pp396-411")
_s("cb09-pennant-hawarden", "Pennant, Tours in Wales", "Pennant, Teithiau yng Nghymru",
   "Tours in Wales, vol. I, pp. 116–133: Hawarden", *_PEN,
   "The castle ‘forms a most picturesque object, soaring above the woods’; the Welsh name Penardd Halawg, perhaps from Pen y "
   "Llwch, the headland above the lake, for Saltney and the marshes below were once under the sea, with John Rhys’s note "
   "that Hawarden may translate Penardd, the high enclosure; Domesday has ‘Haordine’, with a church, a wood two leagues long, "
   "four villeins, six boors and four slaves, valued at forty shillings; old camps at Truman’s Hill and Connah’s Hill; "
   "before the Conquest the chief manor of the hundred of Atiscros, held by Edwin; granted to Hugh Lupus, then held by the "
   "barons of Montalt as stewards of the earls of Chester, who made it their home; in 1264 Llywelyn, prince of Wales, met "
   "Simon de Montfort here and they made peace between Cheshire and Wales; on 22 June 1265 Montfort made his captive king "
   "cede to the Welsh prince this fortress and the sovereignty of Wales and the homage of its barons; in 1267 Llywelyn agreed "
   "to restore Robert de Montalt’s lands and bound him not to build a castle there for thirty years; by 1280 it was ‘Castrum "
   "Regis’; David surprised it on Palm Sunday, 22 March, in a stormy night, and took Roger de Clifford; in 1327 the last "
   "baron of Montalt passed it to Queen Isabella; in 1337 it went to William Montacute, Earl of Salisbury, who paid Isabella "
   "six hundred marks to give up her life interest; in 1411 Henry IV gave it to his son Thomas, Duke of Clarence; in 1454 it "
   "was settled on Thomas Stanley; in 1495 Henry VII visited, hunting the stag, to soothe the earl after the execution of "
   "Sir William Stanley; it stayed with the Earls of Derby until the execution of Earl James in 1651, then was bought by "
   "Serjeant Glynne; in the Civil War it was betrayed to Parliament by its governor, Ravenscroft; in November 1643 troops "
   "landed from Ireland at Mostyn besieged its garrison of 120 men of Sir Thomas Myddelton’s regiment, and the commanders "
   "answered Lieutenant-Colonel Marrow ‘We can keep our allegiance and the castle too’; Captain Thomas Sandford of the "
   "Firelocks wrote from Broad Lane Hall on 28 November 1643, ‘I am no bread-and-cheese rogue, but, as ever, a loyalist’; after a fortnight, short of food, the garrison surrendered to "
   "Sir Michael Earnley, to march out with half arms and two pairs of colours to Wem or Nantwich; the royalists held it until "
   "after Chester fell, when Major-General Mytton took it on 17 March 1645 (old style) after a month’s siege, the governor "
   "Sir William Neal waiting for the king’s leave; on 22 December Parliament ordered it dismantled with four other castles "
   "of North Wales; further destruction was by the owner, Sir William Glynne, between 1665 and 1678; the remains are a fine "
   "round keep on a mount, a few walls and the foundations of rooms laid open by Sir John Glynne; a long flight of steps "
   "leads to a door and a former drawbridge over a deep chasm faced with freestone, to small rooms probably used to hold "
   "prisoners; the castle was built at different times and ringed by deep fosses now full of trees; the mansion was built "
   "by Sir John Glynne in 1752; Chief Justice John Glynne came of the house of Glynllifon, descended from Cilmin Droed-ddu, "
   "one of the fifteen tribes; the editor adds that Sir Stephen Glynne took the old castle into his pleasure grounds.",
   "Mae’r castell ‘yn olygfa hardd iawn, yn esgyn uwchben y coed’; yr enw Cymraeg Penardd Halawg, efallai o Pen y Llwch, y "
   "pentir uwchben y llyn, gan fod Saltney a’r corsydd islaw dan y môr unwaith, gyda nodyn John Rhys y gall Hawarden fod yn "
   "gyfieithiad o Penardd, y lloc uchel; mae ‘Haordine’ yn Llyfr Domesday, gydag eglwys, coedwig ddwy gynghrair o hyd, "
   "pedwar taeog, chwe bordar a phedwar caethwas, gwerth deugain swllt; hen wersylloedd ar Truman’s Hill a Connah’s Hill; "
   "cyn y Goncwest prif faenor cantref Atiscros, a ddelid gan Edwin; fe’i rhoddwyd i Huw Lupus, yna fe’i daliwyd gan "
   "farwniaid Montalt yn stiwardiaid i ieirll Caer, a’i gwnaeth yn gartref; yn 1264 cyfarfu Llywelyn, tywysog Cymru, â "
   "Simon de Montfort yma a gwneud heddwch rhwng Swydd Gaer a Chymru; ar 22 Mehefin 1265 gorfododd Montfort ei frenin caeth i "
   "drosglwyddo i’r tywysog Cymreig y gaer hon a sofraniaeth Cymru a gwrogaeth ei barwniaid; yn 1267 cytunodd Llywelyn i "
   "adfer tiroedd Robert de Montalt a’i rwymo i beidio â chodi castell yno am ddeng mlynedd ar hugain; erbyn 1280 roedd yn "
   "‘Castrum Regis’; cipiodd Dafydd ef ar Sul y Blodau, 22 Mawrth, ar noson stormus, a chymryd Roger de Clifford; yn 1327 "
   "trosglwyddodd barwn olaf Montalt ef i’r Frenhines Isabella; yn 1337 aeth i William Montacute, Iarll Salisbury, a dalodd "
   "chwe chan marc i Isabella am ildio’i hawl am ei hoes; yn 1411 rhoddodd Harri IV ef i’w fab Thomas, Dug Clarence; yn 1454 "
   "fe’i setlwyd ar Thomas Stanley; yn 1495 ymwelodd Harri VII, gan hela’r carw, i leddfu’r iarll wedi dienyddio Syr William "
   "Stanley; arhosodd gydag Ieirll Derby hyd ddienyddio’r Iarll James yn 1651, ac wedyn fe’i prynwyd gan y Sarsiant Glynne; "
   "yn y Rhyfel Cartref bradychwyd ef i’r Senedd gan ei lywodraethwr, Ravenscroft; ym mis Tachwedd 1643 gwarchaeodd milwyr a "
   "laniodd o Iwerddon ym Mostyn ar ei osgordd o 120 o wŷr catrawd Syr Thomas Myddelton, ac atebodd y capteiniaid yr "
   "Is-gyrnol Marrow ‘Gallwn gadw ein teyrngarwch a’r castell hefyd’; ysgrifennodd y Capten Thomas Sandford o’r Firelocks o "
   "Broad Lane Hall ar 28 Tachwedd 1643, ‘nid wyf yn walch bara a chaws, ond yn deyrngarwr fel erioed’; wedi pythefnos, yn brin o fwyd, ildiodd yr osgordd i Syr Michael Earnley, i "
   "ymdeithio allan gyda hanner eu harfau a dau bâr o luman i Wem neu Nantwich; daliodd y Brenhinwyr ef hyd wedi cwymp Caer, "
   "pan gipiodd yr Uwchfrigadydd Mytton ef ar 17 Mawrth 1645 (hen arddull) wedi mis o warchae, a’r llywodraethwr Syr William "
   "Neal yn aros am ganiatâd y brenin; ar 22 Rhagfyr gorchmynnodd y Senedd ei ddatgymalu gyda phedwar castell arall yng "
   "Ngogledd Cymru; y perchennog, Syr William Glynne, a’i dinistriodd ymhellach rhwng 1665 a 1678; yr hyn sydd ar ôl yw "
   "gorthwr crwn hardd ar fwnt, ychydig furiau a sylfeini ystafelloedd a ddatgelwyd gan Syr John Glynne; mae grisiau hir yn "
   "arwain at ddrws a hen bont godi dros hollt ddofn wedi’i hwynebu â thywodfaen, at ystafelloedd bychain a ddefnyddid i "
   "gadw carcharorion mae’n debyg; codwyd y castell ar wahanol adegau ac mae ffosydd dwfn, yn llawn coed bellach, o’i "
   "amgylch; codwyd y plasty gan Syr John Glynne yn 1752; roedd y Prif Ustus John Glynne o dŷ Glynllifon, yn disgyn o Gilmin "
   "Droed-ddu, un o’r pymtheg llwyth; ychwanega’r golygydd fod Syr Stephen Glynne wedi cymryd yr hen gastell i’w erddi.",
   _AO + "toursinwales01penn")
_s("cb09-phil-hawarden", "Phillips, Civil War in Wales", "Phillips, y Rhyfel Cartref yng Nghymru",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 182–187 and 343–345", *(
       "John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
       "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive"),
   "In November 1643 Hawarden Castle fell to Parliament’s forces ‘without a blow’, through the treachery, the royalists said, "
   "of Colonel Ravenscroft of Bretton, whom the king had placed in command; Brereton and Myddelton left a garrison of some "
   "120 men under Captain Elliot and a minister named Ince; the troops newly landed from Ireland set down before Hawarden "
   "the day after landing, and ‘the little garrison, though a mere handful, showed great courage, and stood out very "
   "bravely’; Brereton and Myddelton retreated to Nantwich without relieving it; the siege was left to Captain Sandford of the "
   "Firelocks with about 500 Welshmen under Captain Mostyn and Captain Davies; Hawarden held out obstinately for a fortnight, even when Lord Capel came from Shrewsbury "
   "with a large force to help the attackers, and the garrison surrendered on honourable terms only when sure that no relief "
   "could come from Wrexham; in late 1645, as Chester starved, Hawarden "
   "Castle also fell into the hands of Parliament.",
   "Ym mis Tachwedd 1643 syrthiodd Castell Penarlâg i luoedd y Senedd ‘heb ergyd’, drwy frad, meddai’r Brenhinwyr, y "
   "Cyrnol Ravenscroft o Bretton, a osodwyd yn ben gan y brenin; gadawodd Brereton a Myddelton osgordd o tua 120 o wŷr dan y "
   "Capten Elliot a gweinidog o’r enw Ince; gwarchaeodd y milwyr newydd o Iwerddon ar Benarlâg y diwrnod wedi glanio, a "
   "‘dangosodd yr osgordd fechan, er mai dyrnaid oeddynt, ddewrder mawr, a sefyll yn ddewr iawn’; enciliodd Brereton a "
   "Myddelton i Nantwich heb ei achub; gadawyd y gwarchae i’r Capten Sandford o’r Firelocks gyda thua 500 o Gymry dan y Capten "
   "Mostyn a’r Capten Davies; daliodd Penarlâg allan yn ystyfnig am bythefnos, hyd yn oed pan ddaeth yr Arglwydd Capel o "
   "Amwythig gyda llu mawr i helpu’r ymosodwyr, ac ildiodd yr osgordd ar delerau anrhydeddus dim ond pan oeddynt yn sicr na "
   "ddeuai cymorth o Wrecsam; ddiwedd 1645, a Chaer yn newynu, syrthiodd Castell Penarlâg hefyd i ddwylo’r Senedd.",
   _AO + "memoirsofcivilwa01philiala")
_s("cb09-clark-hawarden", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 99–100", *(
       "G. T. Clark (London: Wyman, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman, 1884); Internet Archive"),
   "Beyond the estuary of the Dee, in advance of Chester, were the castles of Hawarden, Ewloe, Halkyn, Flint, Dyserth, "
   "Rhuddlan and Deganwy; most are mere ruins or Edwardian additions, but ‘Hawarden, however, has a tolerably perfect "
   "circular keep, with a small mural oratory, and an exceedingly complex but later arrangement for defending the approach’.",
   "Y tu hwnt i aber Dyfrdwy, o flaen Caer, roedd cestyll Penarlâg, Ewlo, Helygain, y Fflint, Dyserth, Rhuddlan a Degannwy; "
   "adfeilion yn unig yw’r rhan fwyaf, neu ychwanegiadau Edwardaidd, ond ‘mae gan Benarlâg, fodd bynnag, orthwr crwn go "
   "gyflawn, gydag oratori fechan yn y mur, a threfn gymhleth iawn ond diweddarach i amddiffyn y fynedfa’.",
   _AO + "mediaevalmilitar01claruoft")

# ---------- Loughor ----------
_s("cb09-lewis-loughor", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Loughor (Castell Llychwr)", *_LEWIS,
   "Loughor, a borough and parish 7 miles west-north-west of Swansea, takes its names from the river Llychwr, the Welsh name "
   "meaning ‘the fortification on the Llychwr’; many suppose it the Leucarum of the Antonine Itinerary, and a coin of Trajan "
   "was found in the river bed about 200 yards west of the town; the Roman road from Nidum at Neath ran west through it; "
   "near it is a field called Cadle, thought to mark a battle; it was anciently called Tref Afanc from the beavers of the "
   "rivers, afanc being the old Welsh name of the beaver; the castle is said to have been built by Henry Beaumont, Earl of "
   "Warwick, who entered Gower about 1099 and built it with Swansea, Penrice and Llanrhidian; in 1150 Maredudd and Rhys, "
   "sons of Gruffudd ap Rhys, laid waste Gower and took the town and castle of Aberllychwr, levelling the town and "
   "dismantling the castle; Edward II granted the castle to Hugh le Despenser, who is supposed to have rebuilt it; the river "
   "is fordable two hours either side of low water; the borough is governed by a portreeve, aldermen and burgesses; it was "
   "one of the boroughs that with Cardiff returned a member to Parliament, and from 1832 one of the Swansea district; the "
   "freedom passes to all sons of a freeman; the church of St Michael stands on an eminence with a wide view; the remains of "
   "the castle are chiefly a square tower thought to be the keep, on an artificial mount ringed by a double entrenchment, "
   "with an old watercourse, thought Roman, bringing water from the small river Llyw; the river from the bridge to "
   "its mouth, twelve miles, is called Burry River and takes vessels of 200 tons at high tide; the Spitty copper works stand "
   "across the river; the corporation may hold a court of record every third Monday, a right recognised by statutes of "
   "Henry VIII.",
   "Mae Casllwchwr, bwrdeistref a phlwyf 7 milltir i’r gorllewin-gogledd-orllewin o Abertawe, yn cymryd ei enwau o afon "
   "Llwchwr, a’r enw Cymraeg yn golygu ‘yr amddiffynfa ar Lwchwr’; tybia llawer mai Leucarum Teithlyfr Antoninus ydoedd, a "
   "chafwyd darn arian Trajan yng ngwely’r afon tua 200 llath i’r gorllewin o’r dref; rhedai’r ffordd Rufeinig o Nidum yng "
   "Nghastell-nedd tua’r gorllewin drwyddi; gerllaw mae cae o’r enw Cadle, y tybir ei fod yn nodi brwydr; ei hen enw oedd "
   "Tref Afanc o achos afancod yr afonydd, afanc yn hen enw Cymraeg ar yr anifail; dywedir i’r castell gael ei godi gan "
   "Henry Beaumont, Iarll Warwick, a ddaeth i Ŵyr tua 1099 a’i godi gydag Abertawe, Pen-rhys a Llanrhidian; yn 1150 "
   "anrheithiodd Maredudd a Rhys, meibion Gruffudd ap Rhys, Ŵyr a chipio tref a chastell Aberllwchwr, gan wastatáu’r dref a "
   "datgymalu’r castell; rhoddodd Edward II y castell i Hugh le Despenser, y tybir iddo’i ailgodi; gellir rhydio’r afon ddwy "
   "awr bob ochr i’r distyll; caiff y fwrdeistref ei llywodraethu gan bortrif, henaduriaid a bwrdeisiaid; roedd yn un o’r "
   "bwrdeistrefi a anfonai aelod i’r Senedd gyda Chaerdydd, ac o 1832 yn un o ardal Abertawe; mae’r rhyddfraint yn mynd i "
   "holl feibion rhyddfreiniwr; saif eglwys Sant Mihangel ar fryncyn â golygfa eang; prif weddillion y castell yw tŵr "
   "sgwâr y tybir mai’r gorthwr ydoedd, ar fwnt artiffisial â ffos ddwbl o’i amgylch, gyda hen ffrwd ddŵr, Rufeinig yn ôl "
   "rhai, yn dod â dŵr o afon fechan Llyw; gelwir yr afon o’r bont i’w haber, deuddeng milltir, yn afon Byrri, "
   "ac mae’n cymryd llongau 200 tunnell ar benllanw; saif gwaith copr Spitty yr ochr draw i’r afon; gall y gorfforaeth "
   "gynnal llys cofnod bob trydydd dydd Llun, hawl a gydnabuwyd gan statudau Harri VIII.",
   _BHO + "pp172-179")
_s("cb09-cadw-loughor", "Cadw", "Cadw", "Loughor Castle (places to visit)", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
   "The ruins are those of a castle that commanded what was once a low-tide fording point across the Loughor estuary; a "
   "thousand years earlier the Romans built the fort of Leucarum on this site; a 12th-century earthwork castle, burnt by the "
   "Welsh in 1151, was replaced in the next century with a stone fortress, a single tower of which survives with the "
   "foundations of curtain walls; free entry, open all year in daylight hours; steps to the right of the site lead to the "
   "top of a short hill; on the A4070, 7 miles north-west of Swansea; Gowerton station 2.5 miles; on National Cycle Network "
   "route 4 (checked 1 December 2026).",
   "Adfeilion castell sydd yma a reolai’r hyn a fu unwaith yn rhyd ar adeg trai ar draws aber Llwchwr; fil o flynyddoedd "
   "ynghynt cododd y Rhufeiniaid gaer Leucarum ar y safle hwn; disodlwyd castell o waith pridd o’r 12fed ganrif, a "
   "losgwyd gan y Cymry yn 1151, yn y ganrif ddilynol gan gaer garreg, ac mae un tŵr ohoni’n aros gyda sylfeini’r llenfuriau; "
   "mynediad am ddim, ar agor drwy’r flwyddyn yng ngolau dydd; mae grisiau i’r dde o’r safle yn arwain i ben bryn byr; ar yr "
   "A4070, 7 milltir i’r gogledd-orllewin o Abertawe; gorsaf Tre-gŵyr 2.5 milltir; ar lwybr 4 y Rhwydwaith Beicio "
   "Cenedlaethol (gwiriwyd 1 Rhagfyr 2026).",
   "https://cadw.gov.wales/visit/places-to-visit/loughor-castle")
_s("cb09-brut-1150", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, the year 1150 (p. 181)", *_BRUT,
   "‘Maredudd and Rhys, the sons of Gruffudd, son of Rhys, having collected their strength, conjointly entered Gower, and "
   "fought against the castle of Aberllychwr, burning it, and devastating the country’; in the same year they repaired the "
   "castle of Dinefwr.",
   "‘Maredudd a Rhys, meibion Gruffudd ap Rhys, wedi casglu eu nerth, a aethant ynghyd i Ŵyr, ac ymladd â chastell "
   "Aberllwchwr, gan ei losgi ac anrheithio’r wlad’; yn yr un flwyddyn atgyweiriasant gastell Dinefwr.",
   _AO + "brutytywysogiono00cara")
_s("cb09-brut-1215", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, the years 1215 and 1217", *_BRUT,
   "1215: young Rhys gathered a vast army, took Cydweli and Carnwyllion and burned the castle; ‘from thence he drew to Gower; "
   "and he first reduced the castle of Llychwr’, then took the castle of Hugh by force; the garrison of Swansea burned the "
   "town for fear of him; he took Ystum Llwynarth and burned it, ‘and by the end of three days he reduced all the castles of "
   "Gower; and thus, happy and victorious, he returned home’. 1217: Rhys the Hoarse (Rhys Gryg) destroyed the castle of "
   "Swansea ‘and all the castles of Gower’, and expelled the English population of that country.",
   "1215: casglodd Rhys Ieuanc fyddin fawr, cipio Cydweli a Charnwyllion a llosgi’r castell; ‘oddi yno tynnodd i Ŵyr; a "
   "darostyngodd gyntaf gastell Llwchwr’, yna cipio castell Hu trwy rym; llosgodd gwŷr Abertawe’r dref rhag ei ofn; cipiodd "
   "Ystum Llwynarth a’i losgi, ‘ac erbyn diwedd tridiau darostyngodd holl gestyll Gŵyr; ac felly, yn llawen a buddugol, "
   "dychwelodd adref’. 1217: dinistriodd Rhys Gryg gastell Abertawe ‘a holl gestyll Gŵyr’, a gyrru poblogaeth Seisnig y "
   "wlad honno allan.",
   _AO + "brutytywysogiono00cara")
_s("cb09-lloyd-1136", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 470–471", *_LLOYD,
   "Straight after Stephen’s coronation, Hywel ap Maredudd, who held authority in the west of Brycheiniog, gathered an army "
   "and came down on the plains of Gower, where Norman and English settlers had come in great numbers under the Earls of "
   "Warwick; somewhere between Loughor and Swansea a battle was fought on 1 January 1136, in which the Welsh had their first "
   "taste of victory, killing over 500; it was the signal for a general rising through South Wales; Gruffudd ap Rhys hurried "
   "to Gwynedd to ask the sons of Gruffudd ap Cynan for help, while his wife Gwenllian took the field.",
   "Yn union wedi coroni Steffan, casglodd Hywel ap Maredudd, a ddaliai awdurdod yng ngorllewin Brycheiniog, fyddin a "
   "disgyn ar wastadeddau Gŵyr, lle roedd gwladychwyr Normanaidd a Seisnig wedi dod yn niferus dan Ieirll Warwick; rywle "
   "rhwng Casllwchwr ac Abertawe ymladdwyd brwydr ar 1 Ionawr 1136, pan gafodd y Cymry eu blas cyntaf o fuddugoliaeth, gan "
   "ladd dros 500; dyma’r arwydd i wrthryfel cyffredinol drwy Dde Cymru; brysiodd Gruffudd ap Rhys i Wynedd i ofyn cymorth "
   "meibion Gruffudd ap Cynan, tra aeth ei wraig Gwenllian i’r maes.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb09-lloyd-1215", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 645 and note 168", *_LLOYD,
   "In 1215 young Rhys swept the coast of the Bristol Channel from Swansea to Carmarthen; Lloyd’s note: four castles in Gower "
   "were captured by Rhys, namely Loughor, ‘Castell Hu’ (possibly at Talybont), Oystermouth (Ystum Llwynarth) and Swansea "
   "(‘Seinhenyd’).",
   "Yn 1215 ysgubodd Rhys Ieuanc arfordir Môr Hafren o Abertawe i Gaerfyrddin; nodyn Lloyd: cipiodd Rhys bedwar castell yng "
   "Ngŵyr, sef Casllwchwr, ‘Castell Hu’ (yn Nhal-y-bont efallai), Ystumllwynarth ac Abertawe (‘Seinhenyd’).",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb09-gerald-loughor", "Gerald of Wales, Itinerary", "Gerallt Gymro, y Daith",
   "The Itinerary through Wales, book I, chapter IX (p. 71 and notes)", *_GER,
   "In 1188 ‘we proceeded towards the river Lochor, through the plains in which Howel, son of Meredyth of Brecheinoc, after "
   "the decease of king Henry I., gained a signal victory over the English’; they crossed the Lochor and the Gwendraeth to "
   "the castle of Cydweli; the editor’s note: Lochor, or Llwchwr, was the Leucarum of the Itineraries, the fifth Roman "
   "station on the Via Julia, on a tide-river dividing Glamorgan and Carmarthenshire; the old ferry has given way to a fine "
   "railway bridge.",
   "Yn 1188 ‘aethom tua’r afon Lochor, drwy’r gwastadeddau lle cafodd Hywel ap Maredudd o Frycheiniog, wedi marw’r brenin "
   "Harri I, fuddugoliaeth nodedig dros y Saeson’; croeswyd Llwchwr a Gwendraeth i gastell Cydweli; nodyn y golygydd: "
   "Lochor, neu Llwchwr, oedd Leucarum y Teithlyfrau, y bumed orsaf Rufeinig ar y Via Julia, ar afon lanw sy’n rhannu "
   "Morgannwg a Sir Gaerfyrddin; mae pont reilffordd hardd wedi disodli’r hen fferi.",
   _AO + "itinerarythroug00girauoft")

# ---------- Neath ----------
_s("cb09-lewis-neath", "Lewis, 1849", "Lewis, 1849", "A Topographical Dictionary of Wales: Neath (Castell Nedd)", *_LEWIS,
   "Neath is allowed by all antiquaries to be the Nidum of the Romans, named in the twelfth Iter of Antoninus between "
   "Leucarum (Loughor) and Bovium; its name comes from the river Nedd; the churchyard has been thought the site of the camp, "
   "and two Roman coins and a cameo were found near the rectory; after FitzHamon’s conquest Richard de Granville had the "
   "lordship of Neath with the rights of a lord marcher; the castle, of which only a small part remains, is said to have "
   "belonged to Iestyn ap Gwrgant and to have been first built by him, but Richard de Granville, if not its founder, greatly "
   "improved it; he and his wife Constance gave the castle chapel and much land to the abbot of Savigny for a monastery "
   "near Neath; the abbey ruins gave refuge to Edward of Caernarfon; after Stephen’s accession the Normans gathered near the "
   "town are said to have been attacked by the Welsh under the sons of Caradog ab Iestyn, lords between the Tawe and the "
   "Afan, with some 3,000 said to have fallen and the survivors fleeing to the castles of Gower; the town was burnt in 1185 "
   "and taken again by Morgan Gam and Llywelyn in 1231; the keeping of Neath Castle was an important office: Edward I gave it "
   "to Walter de Hakelute in 1296, Edward II to John de Everdon and Ingelram de Berenger, Edward III to Hugh Hacluit in "
   "1330, and Richard III to Richard Willoughby; the town stands on the east bank of the navigable Neath; Edward II gave a "
   "new charter through the younger Hugh Despenser; the corporation included a constable of the castle, appointed by the "
   "lord, who chose the portreeve every 9 November from three aldermen named by their own body, and held a court baron for "
   "small debts until 1816; the custody of Neath Castle and the lordship of the borough belong to Henry Grant of the Gnoll; "
   "about 100,000 tons of coal a year come down the Neath canal; the Neath Abbey ironworks were set up in 1792.",
   "Cytuna pob hynafiaethydd mai Castell-nedd yw Nidum y Rhufeiniaid, a enwir yn neuddegfed Iter Antoninus rhwng Leucarum "
   "(Casllwchwr) a Bovium; daw ei enw o afon Nedd; tybiwyd mai’r fynwent oedd safle’r gwersyll, a chafwyd dau ddarn arian "
   "Rhufeinig a chameo ger y rheithordy; wedi concwest FitzHamon cafodd Richard de Granville arglwyddiaeth Castell-nedd â "
   "hawliau arglwydd y Mers; dywedir i’r castell, nad oes ond ychydig ohono’n aros, berthyn i Iestyn ap Gwrgant ac iddo ef ei "
   "godi gyntaf, ond gwellodd Richard de Granville ef yn fawr, os nad ef a’i sefydlodd; rhoddodd ef a’i wraig Constance "
   "gapel y castell a llawer o dir i abad Savigny ar gyfer mynachlog ger Castell-nedd; rhoddodd adfeilion yr abaty loches i "
   "Edward o Gaernarfon; wedi esgyn Steffan dywedir i’r Normaniaid a gasglwyd ger y dref gael eu taro gan y Cymry dan feibion "
   "Caradog ab Iestyn, arglwyddi rhwng Tawe ac Afan, gyda thua 3,000 wedi syrthio, meddir, a’r gweddill yn ffoi i gestyll "
   "Gŵyr; llosgwyd y dref yn 1185 a’i chipio eto gan Forgan Gam a Llywelyn yn 1231; roedd cadw Castell-nedd yn swydd o bwys: "
   "rhoddodd Edward I hi i Walter de Hakelute yn 1296, Edward II i John de Everdon ac Ingelram de Berenger, Edward III i "
   "Hugh Hacluit yn 1330, a Richard III i Richard Willoughby; saif y dref ar lan ddwyreiniol afon Nedd fordwyol; rhoddodd "
   "Edward II siarter newydd drwy Hugh Despenser yr ieuaf; roedd y gorfforaeth yn cynnwys cwnstabl y castell, a benodid gan "
   "yr arglwydd, a ddewisai’r portrif bob 9 Tachwedd o blith tri henadur a enwid gan eu cyd-henaduriaid, ac a gynhaliai lys "
   "barwn am fân ddyledion hyd 1816; perthyn gofal Castell-nedd ac arglwyddiaeth y fwrdeistref i Henry Grant o’r Gnoll; daw "
   "tua 100,000 tunnell o lo y flwyddyn i lawr camlas Nedd; sefydlwyd gwaith haearn Abaty Nedd yn 1792.",
   _BHO + "pp242-255")
_s("cb09-lloyd-neath", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 440 and notes 148–150", *_LLOYD,
   "In Robert fitz Hamon’s Glamorgan, the march between Gower and Glamorgan, west of the river Neath, was given to Richard of "
   "Grainville, a Devonshire knight, who raised his castle on the river bank; the land between the Neath and the Afan was, "
   "‘with wise generosity’, given to the dynasty Robert had dispossessed: Iestyn ap Gwrgant’s son Caradog became lord of "
   "Rhwng Nedd ac Afan, the first of a line that long held it with its castle and borough of Aberafan; note: the foundation "
   "charter of Neath Abbey (1130); Caradog first appears in 1127 and married Gwladus, daughter of Gruffudd ap Rhys.",
   "Ym Morgannwg Robert fitz Hamon, rhoddwyd y mers rhwng Gŵyr a Morgannwg, i’r gorllewin o afon Nedd, i Richard o "
   "Grainville, marchog o Ddyfnaint, a gododd ei gastell ar lan yr afon; rhoddwyd y tir rhwng Nedd ac Afan, ‘gyda haelioni "
   "doeth’, i’r llinach a ddiorseddwyd gan Robert: daeth Caradog fab Iestyn ap Gwrgant yn arglwydd Rhwng Nedd ac Afan, y "
   "cyntaf o linach a’i daliodd yn hir gyda’i gastell a’i fwrdeistref yn Aberafan; nodyn: siarter sefydlu Abaty Nedd (1130); "
   "mae Caradog i’w weld gyntaf yn 1127, a phriododd Wladus, merch Gruffudd ap Rhys.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb09-lloyd-1185", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 571–572", *_LLOYD,
   "After Earl William of Gloucester died in 1183 Glamorgan was run by officials of the crown, who in 1185 had to cope with "
   "a great Welsh rising in which the towns of Cardiff and Kenfig were burnt and the castle of Neath ‘was so closely beset "
   "that it was necessary to send a force of knights by sea to its relief’; it is not clear who led it, but Morgan ap "
   "Caradog ab Iestyn, lord of Rhwng Nedd ac Afan in 1188, was most probably a prime mover, judging by the critical position "
   "of the castle of Neath.",
   "Wedi marw’r Iarll William o Gaerloyw yn 1183, swyddogion y Goron a reolai Forgannwg, a bu’n rhaid iddynt yn 1185 wynebu "
   "gwrthryfel Cymreig mawr pan losgwyd trefi Caerdydd a Chynffig a phan ‘warchaewyd mor dynn ar gastell Castell-nedd fel "
   "y bu raid anfon llu o farchogion dros y môr i’w achub’; nid yw’n glir pwy a’i harweiniodd, ond Morgan ap Caradog ab "
   "Iestyn, arglwydd Rhwng Nedd ac Afan yn 1188, oedd un o’r prif symbylwyr yn ôl pob tebyg, o farnu wrth gyflwr enbyd "
   "castell Castell-nedd.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb09-lloyd-1265", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, p. 735", *_LLOYD,
   "On 5 January 1265 Henry of Montfort, acting for his father, met Llywelyn and Gruffydd ap Madog at Hawarden and "
   "secured peace along the line of the Dee by abandoning all claim to the lands and castles which had fallen into Welsh hands.",
   "Ar 5 Ionawr 1265 cyfarfu Henry de Montfort, ar ran ei dad, â Llywelyn a Gruffudd ap Madog ym Mhenarlâg a sicrhau "
   "heddwch ar hyd llinell Dyfrdwy drwy ildio pob hawl i’r tiroedd a’r cestyll a syrthiasai i ddwylo’r Cymry.",
   _AO + "historyofwalesfr02lloyuoft")

_s("cb09-lloyd-1231", "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 673–674", *_LLOYD,
   "In 1231 Llywelyn, after Montgomery, Radnor, Hay and Brecon and an attack on Caerleon, ‘crossed the mountains to Neath, "
   "imposing by the way a levy of sixty marks on the terrified convent of Margam’; he had the help of the Welsh princes of "
   "Glamorgan, Rhys ap Gruffudd, Hywel ap Maredudd and Morgan Gam, ‘and at the end of June with their aid took and razed "
   "to the ground the castle of Neath, a success soon followed by the capture of Kidwelly’.",
   "Yn 1231 ‘croesodd Llywelyn y mynyddoedd i Gastell-nedd’, wedi Trefaldwyn, Maesyfed, y Gelli ac Aberhonddu ac ymosod ar "
   "Gaerllion, ‘gan godi ar y ffordd dreth o drigain marc ar gwfaint ofnus Margam’; cafodd gymorth tywysogion Cymreig "
   "Morgannwg, Rhys ap Gruffudd, Hywel ap Maredudd a Morgan Gam, ‘ac ar ddiwedd Mehefin gyda’u cymorth hwy cipiodd gastell "
   "Castell-nedd a’i chwalu i’r llawr, llwyddiant a ddilynwyd yn fuan gan gipio Cydweli’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb09-clark-morgan-a", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan, pp. 16, 22, 33–34, 36 and 49–50", *_CLM,
   "The name Glamorgan, Gwlad Morgan, is attributed to Morgan Hen, who ruled the seaboard in the middle of the tenth "
   "century; old Morgannwg was said to reach from Gloucester bridge to the Crumlyn brook near Neath; the road, probably Roman, "
   "ran from Cardiff to Cowbridge and Neath; the boroughs of the lordship were six, Cardiff, Cowbridge, Kenfig, Llantrisant, "
   "Afan and Neath, and Neath held at first from de Granville but came by exchange to the chief lord; in the earliest "
   "inquisition of the lordship, probably of 1262, the jurors at Cardiff were all English and at Llantrisant all Welsh, "
   "‘At Neath only three of the twelve are English. This shows how largely the Welsh element prevailed’; "
   "in the troubled reign of Henry III, a great age for castle building in Wales, many strong places in Glamorgan were "
   "renewed, ‘and to that reign or that of Edward I are due the fine gateways at Neath and Llanblethian’; Neath Abbey was "
   "founded about 1129 by Richard de Granville, Fitz Hamon’s chief baron, and the charter runs in the names of Richard and "
   "Constantia his wife; the Welsh rising of 1136 ‘seems to have caused de Granville to retire from Neath to his Devon "
   "lordship’, for the Welsh occupation of Gower ‘must have rendered De Granville’s position on the Nedd one of great "
   "danger’; Gerald crossed the Nedd towards the Lochor through the plain of Hywel ap Maredudd’s victory.",
   "Priodolir yr enw Gwlad Morgan i Forgan Hen, a reolai’r arfordir yng nghanol y ddegfed ganrif; dywedid bod hen "
   "Forgannwg yn ymestyn o bont Caerloyw hyd nant Crymlyn ger Castell-nedd; rhedai’r ffordd, "
   "Rufeinig mae’n debyg, o Gaerdydd i’r Bont-faen a Chastell-nedd; chwech oedd bwrdeistrefi’r arglwyddiaeth, Caerdydd, "
   "y Bont-faen, Cynffig, Llantrisant, Afan a Chastell-nedd, a daliai Castell-nedd gan de Granville i ddechrau ond daeth "
   "trwy gyfnewid i’r prif arglwydd; yn yr ymchwiliad cynharaf i’r arglwyddiaeth, o 1262 mae’n debyg, Saeson i gyd oedd "
   "y rheithwyr yng Nghaerdydd a Chymry i gyd yn Llantrisant, ‘Yng Nghastell-nedd dim ond tri o’r deuddeg sy’n Saeson. "
   "Dengys hyn mor gryf oedd yr elfen Gymreig’; yn nheyrnasiad cythryblus Harri III, oes fawr codi cestyll yng Nghymru, adnewyddwyd llawer o gaerau Morgannwg, ‘ac i’r "
   "deyrnasiad honno neu i un Edward I y perthyn y pyrth hardd yng Nghastell-nedd a Llanfleiddan’; sefydlwyd Abaty Nedd tua "
   "1129 gan Richard de Granville, prif farwn Fitz Hamon, ac mae’r siarter yn enwau Richard a Constantia ei wraig; ymddengys "
   "i wrthryfel Cymreig 1136 ‘beri i de Granville gilio o Gastell-nedd i’w arglwyddiaeth yn Nyfnaint’, gan fod meddiant y "
   "Cymry ar Ŵyr ‘yn sicr wedi gwneud safle De Granville ar Nedd yn un peryglus iawn’; croesodd Gerallt afon Nedd tua "
   "Llwchwr drwy wastadedd buddugoliaeth Hywel ap Maredudd.",
   _AO + "landofmorganbein00clarrich")
_s("cb09-clark-morgan-b", "Clark, The Land of Morgan", "Clark, The Land of Morgan",
   "The Land of Morgan, pp. 63, 89, 94, 116 and 137–138", *_CLM,
   "In 1185 the Welsh invaded and laid waste Glamorgan, burned Kenfig and Cardiff; ‘Neath was attacked, but relieved by the "
   "Normans, who beat off the swarm of Welshmen, and burned their machines of war’; Morgan Gam, set free in 1229, burned "
   "Neath in 1231; Llywelyn came across the hills to Neath, ‘where he laid siege to the castle, which was surrendered about "
   "29th June. Aided by Morgan Gam, of Avan, he burned the town, levelled the castle, and extorted 60 marcs from Margam’; on "
   "6 September 1258 ‘the Welsh attacked Neath with 800 mail-clad horsemen, and 7,000 footmen. They failed to take the "
   "castle, but burned the town up to the gates’; after the North Wales campaign Edward I visited South Wales and gave "
   "Abbot Adam of Neath a very beautiful baudekin.",
   "Yn 1185 goresgynnodd y Cymry Forgannwg a’i hanrheithio, a llosgi Cynffig a Chaerdydd; ‘ymosodwyd ar Gastell-nedd, ond "
   "fe’i hachubwyd gan y Normaniaid, a yrrodd yr haid o Gymry ymaith a llosgi eu peiriannau rhyfel’; llosgodd Morgan Gam, a "
   "ryddhawyd yn 1229, Gastell-nedd yn 1231; daeth Llywelyn dros y bryniau i Gastell-nedd, ‘lle gwarchaeodd ar y castell, a "
   "ildiwyd tua 29 Mehefin. Gyda chymorth Morgan Gam o Afan, llosgodd y dref, gwastatáu’r castell, a gwasgu 60 marc o "
   "Fargam’; ar 6 Medi 1258 ‘ymosododd y Cymry ar Gastell-nedd gydag 800 o farchogion mewn llurigau a 7,000 o wŷr traed. "
   "Methasant gipio’r castell, ond llosgasant y dref hyd at y pyrth’; wedi ymgyrch Gogledd Cymru ymwelodd Edward I â De "
   "Cymru a rhoi baudekin hardd iawn i’r Abad Adam o Nedd.",
   _AO + "landofmorganbein00clarrich")
_s("cb09-clark-mma-neath", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 113", *(
       "G. T. Clark (London: Wyman, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman, 1884); Internet Archive"),
   "Of the castles of the lordship of Glamorgan: ‘Neath, the most exposed castle in the whole county, was founded by De "
   "Granville, said to be the brother of Robert Fitz Hamon.’",
   "Am gestyll arglwyddiaeth Morgannwg: ‘Castell-nedd, y castell mwyaf agored yn yr holl sir, a sefydlwyd gan De Granville, "
   "brawd Robert Fitz Hamon yn ôl y sôn.’",
   _AO + "mediaevalmilitar01claruoft")
_s("cb09-gerald-neath", "Gerald of Wales, Itinerary", "Gerallt Gymro, y Daith",
   "The Itinerary through Wales, book I, chapter VIII (pp. 65–66)", *_GER,
   "Near Margam they forded the Afan and, ‘under the guidance of Morgan, eldest son of Caradoc’, went along the shore "
   "towards the river Neth, ‘which, on account of its quicksands, is the most dangerous and inaccessible river in South "
   "Wales’; a pack-horse of the author’s sank into the abyss and was pulled out with some damage to the baggage and books; "
   "‘although we had Morgan, the prince of that country, as our conductor, we did not reach the river without great peril’; "
   "they crossed by boat, leaving the monastery of Neth on the right hand; the editor quotes Leland, who called Neath ‘the fairest "
   "abbay of al Wales’.",
   "Ger Margam rhydiasant Afan ac, ‘dan arweiniad Morgan, mab hynaf Caradog’, aethant ar hyd y traeth tua’r afon Nedd, ‘sydd, "
   "oherwydd ei thywod sugno, yr afon fwyaf peryglus ac anhygyrch yn Ne Cymru’; suddodd un o geffylau pwn yr awdur i’r "
   "dyfnder, a’i dynnu allan gyda pheth niwed i’r pac a’r llyfrau; ‘er bod gennym Forgan, tywysog y wlad honno, yn "
   "arweinydd, ni chyraeddasom yr afon heb berygl mawr’; croesasant mewn cwch, gan adael mynachlog Nedd ar y llaw dde; dyfynna’r golygydd Leland, a alwodd Nedd "
   "‘yr abaty tecaf yng Nghymru gyfan’.",
   _AO + "itinerarythroug00girauoft")


# ======================================================================= Gwydir Castle
LONG["gwydir-castle"] = dict(
    en=[
        "Gwydir Castle stands on the flat meadows of the Conwy valley, at the foot of a wooded crag, across the river from Llanrwst. It was never a fortress of war. It is a Tudor house of the Welsh gentry, built round its courts by a family who traced their line to Owain Gwynedd, and for nearly two hundred years it was the home of the Wynns of Gwydir.[[cite:gh-gw-cadw,cb09-lewis-llanrwst,e8a-dwb-wynn]] Poets were welcomed here, a great history of a Welsh family was written here, and a bishop who gave Wales its Bible in Cymraeg was brought up in the family’s service. Cadw lists it at grade I, as a nationally important Tudor mansion and the seat of the Wynns from about 1500 to about 1674.[[cite:gh-gw-cadw,e8a-gwydir-text]]",
        "|| Stands | Beneath Carreg y Gwalch, between the Conwy and the Llugwy, by Llanrwst[[cite:cb09-lewis-llanrwst]]",
        "|| Rebuilt | By Maredudd ab Ieuan ap Robert, about 1490 to 1500[[cite:gh-gw-castle,e8a-dwb-wynn]]",
        "|| Gateway | Dated 1555, for John Wyn ap Maredudd[[cite:gh-gw-cadw,cb09-pennant-gwydir]]",
        "|| Family | The Wynns of Gwydir, about 1500 to 1674[[cite:gh-gw-cadw]]",
        "|| Listed | Grade I[[cite:gh-gw-cadw]]",
        "## A House Beneath the Falcon’s Rock",
        "Thomas Pennant came here in the 1770s. He crossed Pont y Pair and walked beneath a lofty rock clothed in wood, called Carreg y Gwalch, the Rock of the Falcon. Within living memory, he wrote, the noblest oaks in all Wales had grown on that rock, their roots finding food deep in the cracks of the stone.[[cite:cb09-pennant-gwydir]] At the foot of the rock stood the old house of Gwydir, built round a greater and a lesser court. Samuel Lewis, writing in 1849, put it among oak woods on the rocks that run out between the Conwy and the Llugwy.[[cite:cb09-pennant-gwydir,cb09-lewis-llanrwst]]",
        "The valley had seen war long before the house. In the 950s the sons of Hywel Dda and the sons of Idwal Foel fought at Llanrwst for the rule of Wales, and the men of Gwynedd won.[[cite:cb09-lewis-llanrwst]] Pennant thought the name Gwydir might come from gwaed-dir, ‘the bloody land’, after such battles. His editor, the scholar John Rhŷs, wrote more carefully that the name is said Gwydir and that its meaning is still uncertain.[[cite:cb09-pennant-gwydir]]",
        "-> battle-gwrgystu-and-llanrwst.html | Gwrgystu and Llanrwst, the battle of the 950s",
        "The crag above the house has its own story. In the Wars of the Roses, Sir John Wynn wrote, Dafydd ap Siencyn held the rock of Carreg y Gwalch for the house of Lancaster.[[cite:dw-wynn-maredudd]] Pennant was shown the cave where he lay hidden, still called Ogof Dafydd ap Siencyn.[[cite:cb09-pennant-gwydir]] Sir John also told of Hywel ap Ieuan ap Rhys Gethin, captain of the country, who lived in Dolwyddelan Castle and, after a time in Ireland, came home one summer with all his men dressed in green, so that those who saw them said they were the fairies.[[cite:dw-wynn-maredudd]]",
        "People also said that Gwydir was the first house in Wales with glass windows. Pennant did not believe it. He pointed out that a far older Welsh poet, whom he took to be Cynddelw Brydydd Mawr, had already written of being seen through glass windows.[[cite:cb09-pennant-gwydir]]",
        "## The Coetmores",
        "Cadw’s report says that a gentry house stood here by the fourteenth century.[[cite:gh-gw-cadw]] The first owners on record were the Coetmores. They built the hall range, and they fought at Poitiers, at Shrewsbury and at Agincourt as commanders of longbowmen.[[cite:gh-gw-castle]]",
        "In the church at Llanrwst lies the stone figure of one of them, Hywel Coetmor, carved in armour. Pennant saw it and wrote that Hywel had owned Gwydir, and that one of his descendants sold it to the Wynns.[[cite:cb09-pennant-gwydir]] Lewis went further. He wrote that Hywel Coetmor was a grandson of Dafydd, the brother of Llywelyn ap Gruffudd.[[cite:cb09-lewis-llanrwst]] If Lewis is right, the first owners of Gwydir on record were of the blood of the last princes of Gwynedd.",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, prince of Gwynedd",
        "## Maredudd ab Ieuan Comes to Nant Conwy",
        "The Wynns came from Eifionydd. Sir John Wynn, who wrote the family’s history, said that after Owain Glyndŵr’s wars the upper Conwy was so empty that green grass grew on the market place of Llanrwst, and deer fled into the churchyard.[[cite:dw-wynn-maredudd]] His great-grandfather, Maredudd ab Ieuan ap Robert, chose to leave the feuds of Eifionydd behind. When he was asked why, he said that he would rather ‘fight with outlawes and thieves, than with his owne blood and kindred’.[[cite:e8a-gwydir-text,dw-wynn-maredudd]]",
        "Early in the reign of Henry VII, at about twenty-four years old, Maredudd took a lease of the castle and the friths of Dolwyddelan and moved into the castle, which was then partly fit to live in.[[cite:dw-wynn-maredudd]] Later he built a house at Penamnen and rebuilt the parish church. Church, castle and house, Sir John wrote, ‘stand three square, like a trivett’, each about a mile from the others, so that he had places to fall back on. He settled the tallest and ablest men he could find on the empty farms, until he could raise ‘seven score tall bowmen’, each with a jacket, a steel cap, a short sword, a dagger and his bow and arrows.[[cite:dw-wynn-penamnen]]",
        "-> person-dafydd-ap-siencyn.html | Dafydd ap Siencyn, who held the rock above",
        "-> place-dolwyddelan.html | Dolwyddelan Castle, where Maredudd first lived",
        "About the year 1500 Maredudd bought Gwydir.[[cite:e8a-dwb-wynn]] The castle’s own history says that he rebuilt it around 1490 and calls him the founder of the Wynn family and a leading supporter of Henry VII. Cadw dates the hall range and the solar tower to his time.[[cite:gh-gw-castle,gh-gw-cadw]] He died at Gwydir on 18 March 1525, aged about sixty-five, and was buried in the church he had built at Dolwyddelan, where his brass still shows him kneeling in armour. In his will he left Gwydir to his son John.[[cite:dw-wynn-penamnen]]",
        "## The Gateway of 1555",
        "John Wyn ap Maredudd, who died in 1559, rebuilt Gwydir in 1555.[[cite:e8a-dwb-wynn]] Over the gateway Pennant read that date with the letters I. W., for John Wynn ap Maredudd, the grandfather of the famous Sir John.[[cite:cb09-pennant-gwydir]] The house grew in the 1540s with stone and timber from the Cistercian abbey of Maenan, closed at the Dissolution.[[cite:gh-gw-cadw,gh-gw-castle]] The same closing sent the stone coffin of Llywelyn the Great from the abbey to the church at Llanrwst, where it still lies.[[cite:cb09-pennant-gwydir]]",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, whose coffin lies at Llanrwst",
        "## Maurice Wynn and Katheryn of Berain",
        "John’s son Maurice, who died in 1580, was the first to take Wynn as a surname. He sat in Parliament and served as sheriff.[[cite:e8a-dwb-wynn]] The old Life of Gruffudd ap Cynan, king of Gwynedd, was found in the house of Gwydir, and at Maurice’s request Bishop Nicholas Robinson turned it into Latin.[[cite:e8a-gwydir-intro,e8a-gwydir-text]]",
        "Maurice married Katheryn of Berain, ‘Mam Cymru’, the mother of Wales, and she lived at Gwydir in the 1570s and 1580s.[[cite:gh-gw-cadw]] A story told by Pennant has Maurice asking for her hand as he led her from the church after her first husband’s funeral. She had already promised herself to Sir Richard Clough on the way to church, and she told Maurice that he ‘might depend on being the third’.[[cite:pt-catrin-dwb]] So it proved.",
        "-> person-catrin-o-ferain.html | Katheryn of Berain, Mam Cymru",
        "## Sir John Wynn",
        "Maurice’s son, Sir John Wynn, was born in 1553. He studied at All Souls, Oxford, then at Furnival’s Inn and the Inner Temple. After he came into Gwydir he threw himself into the public life of North Wales: sheriff of Caernarfonshire, of Merioneth and of Denbighshire, Member of Parliament, knighted in 1606, a member of the Council of the Marches in 1608, and made a baronet in 1611.[[cite:e8a-dwb-wynn]] He was one of the first two baronets of Wales.[[cite:gh-gw-castle]]",
        "Sir John enlarged the house in the style of Plas Mawr, the town house his uncle Robert Wynn had built at Conwy, and Gwydir has heraldic plasterwork like that at Plas Mawr. Its tall chimneys carry carved slate battlements.[[cite:gh-gw-cadw,gh-pm-cadw]] Here, about the year 1600, he wrote The History of the Gwydir Family.[[cite:gh-gw-cadw]] It opens with Gruffudd ap Cynan, and it says plainly why such a book matters: ‘a great temporall blessing it is, and a greate heart’s ease to a man to find that he is well descended’.[[cite:e8a-gwydir-text]] It also keeps the deeds of Welsh soldiers, like Hywel y Fwyall, Hywel of the Axe, who was knighted on the field of Poitiers and was said by the songs of his countrymen to have taken the French king.[[cite:cr-wynn]] The book was so prized in North Wales that many people made their own fair copies of it for more than a century before it was printed in 1770.[[cite:e8a-gwydir-intro,e8a-dwb-wynn]]",
        "Sir John did much for Cymraeg learning. He was one of those who asked for a royal commission to hold an eisteddfod in 1594, and he helped the work of his kinsman Thomas Wiliems of Trefriw, the scholar of the Welsh language.[[cite:e8a-dwb-wynn]] William Morgan, who would give Wales the whole Bible in Cymraeg in 1588, came of a family who served the house of Gwydir, ‘where he was brought up in learning’. Sir John wrote: ‘His first preferment was with myself, and by my means.’[[cite:e8a-gwydir-text]]",
        "-> person-william-morgan.html | William Morgan and the Welsh Bible",
        "-> town-trefriw.html | Trefriw, home of Thomas Wiliems",
        "In 1610 Sir John built almshouses at Llanrwst, called Jesus Hospital, for twelve poor men, and founded a school there.[[cite:e8a-gwydir-intro,e8a-dwb-wynn]] In 1625 he wrote to Sir Hugh Myddelton with a plan to win back the sands of Traeth Mawr from the sea: ‘I ever had a desire to further my country in such actions as might be for their profit, and leave a remembrance of my endeavours.’[[cite:e8a-gwydir-intro]] He died on 1 March 1627, aged seventy-three, ‘much lamented both by his family and neighbourhood’.[[cite:e8a-gwydir-intro,e8a-gwydir-chapel]]",
        "## Gwydir Uchaf",
        "In 1604 Sir John began a second house on the rock high above, called Upper Gwydir. An inscription over its door gave its date, with a Welsh englyn by the poet Hugh bach ap Howell ap Shenkin, which begins ‘Bryn Gwydir gwelir golau adeilad’.[[cite:e8a-gwydir-intro]] Pennant called it a kind of summer-house, built for the view over the Conwy meadows, with its walls covered in inscriptions. He gave the englyn in English: ‘a well-chosen situation, a second paradise, a fair bank, a palace of royalty’.[[cite:cb09-pennant-gwydir]] Tradition in the valley said it was built to receive any of the royal family passing on their way to Ireland.[[cite:e8a-gwydir-intro]]",
        "By Pennant’s day the upper house had been pulled down, but its chapel was kept, and a service was still held there every Sunday evening.[[cite:cb09-pennant-gwydir,cb09-lewis-llanrwst]]",
        "## Sir Richard Wynn, the Chapel and the Bridge",
        "Sir John’s son, Sir Richard Wynn, was treasurer to Queen Henrietta Maria. As a young man he had served Charles I as groom of the bedchamber when Charles was Prince of Wales, and had gone with him on the journey to Spain in 1623, which he wrote down.[[cite:e8a-gwydir-chapel,cb09-pennant-gwydir]] In 1633 he built the Gwydir Chapel beside the church at Llanrwst as the family’s burial place.[[cite:e8a-dwb-wynn,e8a-gwydir-chapel]] Lewis wrote that it was built to a design by Inigo Jones, and that its carved roof was said to have come from Maenan Abbey.[[cite:cb09-lewis-llanrwst]]",
        "On its wall a marble tablet gives five hundred years of the family’s line. It runs back through Maredudd and his forebears to Rhodri, lord of Anglesey, son of Owain Gwynedd, prince of Wales, and names Llywelyn the Great, ‘who married Ione, daughter to King John’, and Llywelyn, the last prince of Wales of that house.[[cite:e8a-gwydir-chapel]] Brasses show Sir John Wynn and his wife Sidney, and Pennant thought the portrait of Dame Sarah Wynn, Sir Richard’s wife, engraved by William Vaughan, ‘the most beautiful piece of engraving I ever saw’.[[cite:cb09-pennant-gwydir]]",
        "Below the chapel the Conwy is crossed by the bridge of Llanrwst. It was built about 1636 under an order of Charles I’s privy council, to a plan said to be by Inigo Jones.[[cite:cb09-lewis-llanrwst]] It has three arches, the middle one fifty-nine feet wide; the third arch was rebuilt in 1703.[[cite:cb09-pennant-gwydir]]",
        "-> town-llanrwst.html | Llanrwst",
        "## The Dining Room That Came Home",
        "The last Wynn baronet died in 1674.[[cite:gh-gw-castle]] Gwydir then passed by marriage to the line of the Dukes of Ancaster: Pennant gives the marriage of Mary, Sir Richard’s daughter, to Robert, Marquis of Lindsey, in 1678.[[cite:gh-gw-cadw,cb09-pennant-gwydir]] Under absent owners the house shrank. Lewis wrote in 1849 that much of the old building had been taken down in 1816, and that a part of it had been kept and fitted up.[[cite:cb09-lewis-llanrwst]] More was added around 1828 to designs by Sir Charles Barry, and fires in 1912 and 1922 did great damage.[[cite:gh-gw-castle,gh-gw-cadw]]",
        "The rooms were scattered too. The panelled Dining Room of the 1640s was bought by the American newspaper owner William Randolph Hearst and ended up at the Metropolitan Museum in New York.[[cite:gh-gw-castle]] Arthur Clegg began to restore the house from 1944, and in 1994 it was bought by Peter Welford and Judy Corbett. They traced the Dining Room, won it back from the museum in 1996, and opened it again at Gwydir in July 1998. The Oak Parlour is still being sought.[[cite:gh-gw-castle]]",
        "Today the house is famous for its peacocks, and it opens to visitors on Wednesdays, Fridays and Sundays from April to September.[[cite:gh-gw-castle]] The visitor who walks its courts stands where Maredudd ab Ieuan settled, where Katheryn of Berain lived, and where Sir John Wynn sat down to write the story of his family and of Gwynedd.",
        "## More to Read",
        "-> place-plasmawr.html | Plas Mawr, Conwy, built by Robert Wynn",
        "-> place-dolwyddelan.html | Dolwyddelan Castle",
        "-> person-owain-gwynedd.html | Owain Gwynedd, from whom the Wynns traced their line",
    ],
    cy=[
        "Saif Castell Gwydir ar ddolydd gwastad dyffryn Conwy, wrth droed clogwyn coediog, yr ochr draw i’r afon o Lanrwst. Ni fu erioed yn gaer ryfel. Tŷ Tuduraidd uchelwyr Cymreig ydyw, wedi’i godi o amgylch ei gyrtiau gan deulu a olrheiniai eu llinach i Owain Gwynedd, ac am bron i ddau gan mlynedd bu’n gartref i Wyniaid Gwydir.[[cite:gh-gw-cadw,cb09-lewis-llanrwst,e8a-dwb-wynn]] Croesawyd beirdd yma, ysgrifennwyd hanes mawr teulu Cymreig yma, a magwyd yng ngwasanaeth y teulu esgob a roddodd i Gymru ei Beibl yn Gymraeg. Mae Cadw yn ei restru’n radd I, yn blasty Tuduraidd o bwys cenedlaethol a chartref y Wyniaid o tua 1500 hyd tua 1674.[[cite:gh-gw-cadw,e8a-gwydir-text]]",
        "|| Saif | Dan Garreg y Gwalch, rhwng Conwy a Llugwy, ger Llanrwst[[cite:cb09-lewis-llanrwst]]",
        "|| Ailgodwyd | Gan Faredudd ab Ieuan ap Robert, tua 1490 i 1500[[cite:gh-gw-castle,e8a-dwb-wynn]]",
        "|| Porth | Dyddiad 1555, i John Wyn ap Maredudd[[cite:gh-gw-cadw,cb09-pennant-gwydir]]",
        "|| Teulu | Wyniaid Gwydir, tua 1500 hyd 1674[[cite:gh-gw-cadw]]",
        "|| Rhestredig | Gradd I[[cite:gh-gw-cadw]]",
        "## Tŷ dan Graig y Gwalch",
        "Daeth Thomas Pennant yma yn y 1770au. Croesodd Bont y Pair a cherdded dan graig uchel wedi’i gwisgo â choed, o’r enw Carreg y Gwalch. O fewn cof, meddai, roedd y derw gorau yng Nghymru gyfan wedi tyfu ar y graig honno, a’u gwreiddiau’n cael bwyd yn ddwfn yn holltau’r garreg.[[cite:cb09-pennant-gwydir]] Wrth droed y graig safai hen dŷ Gwydir, wedi’i godi o amgylch cwrt mawr a chwrt llai. Gosododd Samuel Lewis, yn ysgrifennu yn 1849, ef ymysg coed derw ar y creigiau sy’n ymestyn allan rhwng Conwy a Llugwy.[[cite:cb09-pennant-gwydir,cb09-lewis-llanrwst]]",
        "Roedd y dyffryn wedi gweld rhyfel ymhell cyn y tŷ. Yn y 950au ymladdodd meibion Hywel Dda a meibion Idwal Foel yn Llanrwst am deyrnas Cymru, a gwŷr Gwynedd a orfu.[[cite:cb09-lewis-llanrwst]] Tybiai Pennant y gallai’r enw Gwydir ddod o gwaed-dir, ar ôl brwydrau o’r fath. Ysgrifennodd ei olygydd, yr ysgolhaig John Rhŷs, yn fwy gofalus mai Gwydir yw’r ynganiad a bod yr ystyr yn ansicr o hyd.[[cite:cb09-pennant-gwydir]]",
        "-> battle-gwrgystu-and-llanrwst.html | Gwrgystu a Llanrwst, brwydr y 950au",
        "Mae gan y graig uwchben y tŷ ei stori ei hun. Yn Rhyfeloedd y Rhosynnau, meddai Syr John Wynn, daliodd Dafydd ap Siencyn graig Carreg y Gwalch dros dŷ Lancaster.[[cite:dw-wynn-maredudd]] Dangoswyd i Pennant yr ogof lle bu’n cuddio, a elwir o hyd yn Ogof Dafydd ap Siencyn.[[cite:cb09-pennant-gwydir]] Adroddodd Syr John hefyd am Hywel ap Ieuan ap Rhys Gethin, capten y wlad, a drigai yng Nghastell Dolwyddelan ac a ddaeth adref, wedi cyfnod yn Iwerddon, un haf gyda’i wŷr i gyd mewn gwyrdd, nes i’r rhai a’u gwelodd ddweud mai’r tylwyth teg oeddynt.[[cite:dw-wynn-maredudd]]",
        "Dywedai pobl hefyd mai Gwydir oedd y tŷ cyntaf yng Nghymru â ffenestri gwydr. Ni chredai Pennant hynny. Nododd fod bardd Cymraeg llawer hŷn, Cynddelw Brydydd Mawr yn ei farn ef, eisoes wedi canu am gael ei weld trwy ffenestri gwydr.[[cite:cb09-pennant-gwydir]]",
        "## Y Coetmoriaid",
        "Dywed adroddiad Cadw fod tŷ bonheddig yn sefyll yma erbyn y bedwaredd ganrif ar ddeg.[[cite:gh-gw-cadw]] Y perchnogion cyntaf ar gof oedd y Coetmoriaid. Hwy a gododd y neuadd, ac ymladdasant ym Mhoitiers, yn Amwythig ac yn Agincourt yn benaethiaid ar saethwyr bwa hir.[[cite:gh-gw-castle]]",
        "Yn eglwys Llanrwst gorwedd delw garreg un ohonynt, Hywel Coetmor, wedi’i gerfio mewn arfwisg. Gwelodd Pennant hi ac ysgrifennu mai Hywel a fu’n berchen ar Wydir, ac mai un o’i ddisgynyddion a’i gwerthodd i’r Wyniaid.[[cite:cb09-pennant-gwydir]] Aeth Lewis ymhellach. Ysgrifennodd fod Hywel Coetmor yn ŵyr i Ddafydd, brawd Llywelyn ap Gruffudd.[[cite:cb09-lewis-llanrwst]] Os yw Lewis yn iawn, roedd perchnogion cyntaf Gwydir ar gof o waed tywysogion olaf Gwynedd.",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, tywysog Gwynedd",
        "## Maredudd ab Ieuan yn Dod i Nant Conwy",
        "O Eifionydd y daeth y Wyniaid. Dywedodd Syr John Wynn, a ysgrifennodd hanes y teulu, fod blaenau Conwy mor wag wedi rhyfeloedd Owain Glyndŵr nes bod glaswellt yn tyfu ar farchnadfa Llanrwst, a cheirw’n ffoi i’r fynwent.[[cite:dw-wynn-maredudd]] Dewisodd ei hen daid, Maredudd ab Ieuan ap Robert, adael cynhennau Eifionydd ar ôl. Pan ofynnwyd iddo pam, dywedodd y byddai’n well ganddo ymladd ag ‘outlawes and thieves’ nag â’i waed a’i dylwyth ei hun.[[cite:e8a-gwydir-text,dw-wynn-maredudd]]",
        "Yn gynnar yn nheyrnasiad Harri VII, tua phedair ar hugain oed, cymerodd Maredudd brydles ar gastell a ffriddoedd Dolwyddelan a symud i’r castell, a oedd y pryd hwnnw yn rhannol gyfannedd.[[cite:dw-wynn-maredudd]] Wedyn cododd dŷ ym Mhenamnen ac ailgodi eglwys y plwyf. Mae’r eglwys, y castell a’r tŷ, meddai Syr John, ‘stand three square, like a trivett’, pob un tua milltir oddi wrth y lleill, er mwyn iddo gael lleoedd i gilio iddynt. Gosododd y dynion talaf a galluocaf y gallai eu cael ar y ffermydd gwag, nes y gallai godi ‘seven score tall bowmen’, pob un â siaced, cap dur, cleddyf byr, dagr a’i fwa a’i saethau.[[cite:dw-wynn-penamnen]]",
        "-> person-dafydd-ap-siencyn.html | Dafydd ap Siencyn, a ddaliodd y graig uwchben",
        "-> place-dolwyddelan.html | Castell Dolwyddelan, lle bu Maredudd yn byw gyntaf",
        "Tua’r flwyddyn 1500 prynodd Maredudd Wydir.[[cite:e8a-dwb-wynn]] Dywed hanes y castell ei hun iddo’i ailgodi tua 1490, a’i alw’n sylfaenydd teulu’r Wyniaid ac yn un o brif gefnogwyr Harri VII. Mae Cadw yn dyddio’r neuadd a thŵr y solar i’w gyfnod ef.[[cite:gh-gw-castle,gh-gw-cadw]] Bu farw yng Ngwydir ar 18 Mawrth 1525, tua phump a thrigain oed, a’i gladdu yn yr eglwys a gododd yn Nolwyddelan, lle mae ei bres yn dal i’w ddangos yn penlinio mewn arfwisg. Yn ei ewyllys gadawodd Wydir i’w fab John.[[cite:dw-wynn-penamnen]]",
        "## Porth 1555",
        "Ailgododd John Wyn ap Maredudd, a fu farw yn 1559, Wydir yn 1555.[[cite:e8a-dwb-wynn]] Uwchben y porth darllenodd Pennant y dyddiad hwnnw gyda’r llythrennau I. W., am John Wynn ap Maredudd, taid y Syr John enwog.[[cite:cb09-pennant-gwydir]] Tyfodd y tŷ yn y 1540au gyda cherrig a choed o abaty Sistersaidd Maenan, a gaewyd adeg y Diddymu.[[cite:gh-gw-cadw,gh-gw-castle]] Yr un cau a anfonodd arch garreg Llywelyn Fawr o’r abaty i eglwys Llanrwst, lle mae’n gorwedd o hyd.[[cite:cb09-pennant-gwydir]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, y mae ei arch yn Llanrwst",
        "## Morys Wynn a Chatrin o Ferain",
        "Mab John, Morys, a fu farw yn 1580, oedd y cyntaf i gymryd Wynn yn gyfenw. Bu’n aelod seneddol ac yn siryf.[[cite:e8a-dwb-wynn]] Cafwyd hen Fuchedd Gruffudd ap Cynan, brenin Gwynedd, yn nhŷ Gwydir, ac ar gais Morys trodd yr Esgob Nicholas Robinson hi i’r Lladin.[[cite:e8a-gwydir-intro,e8a-gwydir-text]]",
        "Priododd Morys â Chatrin o Ferain, ‘Mam Cymru’, a bu hi’n byw yng Ngwydir yn y 1570au a’r 1580au.[[cite:gh-gw-cadw]] Yn ôl stori a adroddodd Pennant, gofynnodd Morys am ei llaw wrth ei harwain o’r eglwys wedi angladd ei gŵr cyntaf. Roedd hi eisoes wedi addo’i hun i Syr Richard Clough ar y ffordd i’r eglwys, a dywedodd wrth Forys y ‘might depend on being the third’.[[cite:pt-catrin-dwb]] Ac felly y bu.",
        "-> person-catrin-o-ferain.html | Catrin o Ferain, Mam Cymru",
        "## Syr John Wynn",
        "Ganed mab Morys, Syr John Wynn, yn 1553. Astudiodd yng Ngholeg All Souls, Rhydychen, ac wedyn yn Furnival’s Inn a’r Inner Temple. Wedi iddo etifeddu Gwydir taflodd ei hun i fywyd cyhoeddus Gogledd Cymru: siryf Sir Gaernarfon, Meirionnydd a Sir Ddinbych, aelod seneddol, ei urddo’n farchog yn 1606, aelod o Gyngor y Mers yn 1608, a’i wneud yn farwnig yn 1611.[[cite:e8a-dwb-wynn]] Ef oedd un o ddau farwnig cyntaf Cymru.[[cite:gh-gw-castle]]",
        "Helaethodd Syr John y tŷ yn null Plas Mawr, y tŷ tref a gododd ei ewythr Robert Wynn yng Nghonwy, ac mae gan Wydir waith plastr herodrol fel yr hwn ym Mhlas Mawr. Mae bylchfuriau o lechi cerfiedig ar ei simneiau tal.[[cite:gh-gw-cadw,gh-pm-cadw]] Yma, tua’r flwyddyn 1600, yr ysgrifennodd The History of the Gwydir Family.[[cite:gh-gw-cadw]] Mae’n agor gyda Gruffudd ap Cynan, ac mae’n dweud yn blaen pam mae llyfr o’r fath yn bwysig: ‘a great temporall blessing it is, and a greate heart’s ease to a man to find that he is well descended’.[[cite:e8a-gwydir-text]] Mae hefyd yn cadw campau milwyr Cymreig, fel Hywel y Fwyall, a urddwyd yn farchog ar faes Poitiers ac a ddaliodd frenin Ffrainc yn ôl caneuon ei gydwladwyr.[[cite:cr-wynn]] Roedd cymaint o fri ar y llyfr yng Ngogledd Cymru nes i lawer wneud eu copïau glân eu hunain ohono am dros ganrif cyn ei argraffu yn 1770.[[cite:e8a-gwydir-intro,e8a-dwb-wynn]]",
        "Gwnaeth Syr John lawer dros ddysg Gymraeg. Roedd yn un o’r rhai a ofynnodd am gomisiwn brenhinol i gynnal eisteddfod yn 1594, a chynorthwyodd waith ei berthynas Thomas Wiliems o Drefriw, ysgolhaig yr iaith Gymraeg.[[cite:e8a-dwb-wynn]] Daeth William Morgan, a roddai i Gymru’r Beibl cyfan yn Gymraeg yn 1588, o deulu a wasanaethai dŷ Gwydir, ‘where he was brought up in learning’. Ysgrifennodd Syr John: ‘His first preferment was with myself, and by my means.’[[cite:e8a-gwydir-text]]",
        "-> person-william-morgan.html | William Morgan a’r Beibl Cymraeg",
        "-> town-trefriw.html | Trefriw, cartref Thomas Wiliems",
        "Yn 1610 cododd Syr John elusendai yn Llanrwst, o’r enw Ysbyty Iesu, i ddeuddeg o hen ddynion tlawd, a sefydlu ysgol yno.[[cite:e8a-gwydir-intro,e8a-dwb-wynn]] Yn 1625 ysgrifennodd at Syr Hugh Myddelton gyda chynllun i ennill tywod y Traeth Mawr yn ôl oddi ar y môr: ‘I ever had a desire to further my country in such actions as might be for their profit, and leave a remembrance of my endeavours.’[[cite:e8a-gwydir-intro]] Bu farw ar 1 Mawrth 1627, yn dair a thrigain a deg oed, ‘much lamented both by his family and neighbourhood’.[[cite:e8a-gwydir-intro,e8a-gwydir-chapel]]",
        "## Gwydir Uchaf",
        "Yn 1604 dechreuodd Syr John ail dŷ ar y graig uchel uwchben, o’r enw Gwydir Uchaf. Rhoddai arysgrif uwchben ei ddrws ei ddyddiad, gydag englyn Cymraeg gan y bardd Hugh bach ap Howell ap Shenkin sy’n dechrau ‘Bryn Gwydir gwelir golau adeilad’.[[cite:e8a-gwydir-intro]] Galwodd Pennant ef yn fath o dŷ haf, wedi’i godi er mwyn yr olygfa dros ddolydd Conwy, a’i furiau’n llawn arysgrifau. Rhoddodd yr englyn yn Saesneg, gan ei alw’n ail baradwys ac yn llys brenhinol.[[cite:cb09-pennant-gwydir]] Dywedai traddodiad y dyffryn iddo gael ei godi i groesawu unrhyw un o’r teulu brenhinol a âi heibio ar eu ffordd i Iwerddon.[[cite:e8a-gwydir-intro]]",
        "Erbyn dydd Pennant roedd y tŷ uchaf wedi’i dynnu i lawr, ond cadwyd ei gapel, ac roedd gwasanaeth yn dal i’w gynnal yno bob nos Sul.[[cite:cb09-pennant-gwydir,cb09-lewis-llanrwst]]",
        "## Syr Richard Wynn, y Capel a’r Bont",
        "Roedd mab Syr John, Syr Richard Wynn, yn drysorydd i’r Frenhines Henrietta Maria. Yn ŵr ifanc bu’n gwasanaethu Siarl I yn was ystafell wely pan oedd Siarl yn Dywysog Cymru, ac aeth gydag ef ar y daith i Sbaen yn 1623, gan ysgrifennu hanes y daith.[[cite:e8a-gwydir-chapel,cb09-pennant-gwydir]] Yn 1633 cododd Gapel Gwydir wrth eglwys Llanrwst yn fan claddu i’r teulu.[[cite:e8a-dwb-wynn,e8a-gwydir-chapel]] Ysgrifennodd Lewis iddo gael ei godi o gynllun gan Inigo Jones, ac y dywedid i’w do cerfiedig ddod o Abaty Maenan.[[cite:cb09-lewis-llanrwst]]",
        "Ar ei fur mae llechen farmor yn rhoi pum can mlynedd o linach y teulu. Mae’n rhedeg yn ôl trwy Faredudd a’i hynafiaid i Rodri, arglwydd Môn, mab Owain Gwynedd, tywysog Cymru, ac yn enwi Llywelyn Fawr, a briododd Siwan ferch y Brenin John, a Llywelyn, tywysog olaf Cymru o’r tŷ hwnnw.[[cite:e8a-gwydir-chapel]] Mae presau’n dangos Syr John Wynn a’i wraig Sidney, a thybiai Pennant mai portread y Fonesig Sarah Wynn, gwraig Syr Richard, a engrafwyd gan William Vaughan, oedd y darn harddaf o engrafiad a welodd erioed.[[cite:cb09-pennant-gwydir]]",
        "Islaw’r capel croesir Conwy gan bont Llanrwst. Fe’i codwyd tua 1636 ar orchymyn cyfrin gyngor Siarl I, o gynllun y dywedir ei fod gan Inigo Jones.[[cite:cb09-lewis-llanrwst]] Mae ganddi dri bwa, a’r un canol yn hanner can troedfedd a naw o led; ailgodwyd y trydydd bwa yn 1703.[[cite:cb09-pennant-gwydir]]",
        "-> town-llanrwst.html | Llanrwst",
        "## Yr Ystafell Fwyta a Ddaeth Adref",
        "Bu farw’r barwnig Wynn olaf yn 1674.[[cite:gh-gw-castle]] Yna aeth Gwydir drwy briodas i linach Dugiaid Ancaster: mae Pennant yn rhoi priodas Mary, merch Syr Richard, â Robert, Ardalydd Lindsey, yn 1678.[[cite:gh-gw-cadw,cb09-pennant-gwydir]] Dan berchnogion absennol aeth y tŷ’n llai. Ysgrifennodd Lewis yn 1849 fod llawer o’r hen adeilad wedi’i dynnu i lawr yn 1816, a bod rhan ohono wedi’i chadw a’i thrwsio.[[cite:cb09-lewis-llanrwst]] Ychwanegwyd mwy tua 1828 o gynlluniau Syr Charles Barry, a gwnaeth tanau yn 1912 a 1922 niwed mawr.[[cite:gh-gw-castle,gh-gw-cadw]]",
        "Gwasgarwyd yr ystafelloedd hefyd. Prynwyd Ystafell Fwyta baneliog y 1640au gan y perchennog papurau newydd Americanaidd William Randolph Hearst, a daeth i ben yn Amgueddfa Metropolitan Efrog Newydd.[[cite:gh-gw-castle]] Dechreuodd Arthur Clegg adfer y tŷ o 1944, ac yn 1994 fe’i prynwyd gan Peter Welford a Judy Corbett. Olrheiniasant yr Ystafell Fwyta, ei hennill yn ôl oddi wrth yr amgueddfa yn 1996, a’i hagor eto yng Ngwydir yng Ngorffennaf 1998. Mae’r Parlwr Derw yn dal i gael ei geisio.[[cite:gh-gw-castle]]",
        "Heddiw mae’r tŷ yn enwog am ei beunod, ac mae’n agor i ymwelwyr ar ddyddiau Mercher, Gwener a Sul o Ebrill i Fedi.[[cite:gh-gw-castle]] Mae’r ymwelydd sy’n cerdded ei gyrtiau yn sefyll lle ymsefydlodd Maredudd ab Ieuan, lle bu Catrin o Ferain yn byw, a lle eisteddodd Syr John Wynn i ysgrifennu hanes ei deulu a hanes Gwynedd.",
        "## Rhagor i’w Ddarllen",
        "-> place-plasmawr.html | Plas Mawr, Conwy, a godwyd gan Robert Wynn",
        "-> place-dolwyddelan.html | Castell Dolwyddelan",
        "-> person-owain-gwynedd.html | Owain Gwynedd, y llinach a olrheiniai’r Wyniaid",
    ])


# ======================================================================= Hawarden Old Castle
LONG["hawarden-old-castle"] = dict(
    en=[
        "On a high mound at the eastern end of Hawarden, in the woods of a great park, stands a round stone keep. Deep ditches, now filled with trees, ring the mound, and below them the ground falls away to the flat marshes of the Dee and the road to Chester.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]] This is Hawarden Old Castle, Penarlâg in Cymraeg. It stood on the one road by which an army from Chester could reach the heart of North Wales, and so it saw more of the struggle between Wales and the English crown than almost any castle on the border.[[cite:cb09-lewis-hawarden]] Llywelyn ap Gruffudd won it and threw it down. His brother Dafydd took it by night and so began the last war of the princes. Later it was held for Charles I until the Civil War was nearly over.",
        "|| Stands | On a mound at the east end of Hawarden, in the park of the later Hawarden Castle[[cite:cb09-lewis-hawarden]]",
        "|| Plan | Five-sided, with a gateway on the west and a round keep[[cite:cb09-lewis-hawarden]]",
        "|| Welsh name | Penarlâg, from Penardd Halawg[[cite:t3a-lewis-hawarden,cb09-pennant-hawarden]]",
        "|| Taken | By Llywelyn ap Gruffudd in 1265, and by Dafydd ap Gruffudd in 1282[[cite:b3g-lloyd-1265,b3g-brut-1282]]",
        "|| Last siege | Taken for Parliament by Mytton in March 1646, after a month[[cite:cb09-pennant-hawarden]]",
        "## The Headland Above the Marsh",
        "The Welsh name of the place was Penardd Halawg. Lewis and Pennant both read it as Pen y Llwch, the headland above the lake, for the marshes of Saltney below the town were once covered by the sea.[[cite:cb09-lewis-hawarden,t3a-lewis-hawarden]] Pennant’s editor, John Rhŷs, thought instead that the English name Hawarden might be a translation of Penardd, the high enclosure.[[cite:cb09-pennant-hawarden]] Either way, the name speaks of a high place looking out over low land, and that is what the castle mound is.",
        "Domesday Book, in 1086, gives the place as Haordine. It had a church, a wood two leagues long and half a league broad, and very few people: four villeins, six boors and four slaves. The whole was valued at forty shillings.[[cite:cb09-pennant-hawarden]] Before the Norman Conquest it had been the chief manor of the hundred of Atiscros, held by Earl Edwin. Pennant also noted old earthworks nearby, at Truman’s Hill west of the church and Connah’s Hill near the castle, which he took for early camps.[[cite:cb09-pennant-hawarden]]",
        "## The Montalts and the Princes of Gwynedd",
        "After the Conquest, Hawarden was part of the vast lands of Hugh Lupus, Earl of Chester. A castle was raised soon after. It passed to the Montalts, barons of Mold, who held it as stewards of the earls of Chester and made it their home.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]]",
        "The princes of Gwynedd pressed hard on this land. Owain Gwynedd took the Perfeddwlad, the Middle Country, about 1150.[[cite:g24-cpat-flint]] In 1157 Henry II camped on Saltney marsh, in the parish of Hawarden, while Owain held his ground at Basingwerk. A picked body of the king’s men under his chief barons entered the narrow pass of Coed Ewloe, and there Dafydd and Cynan, sons of Owain, fell on them from ambush and routed them with great slaughter.[[cite:g24-lewis-hawarden-works]]",
        "-> battle-ewloe-coed-eulo.html | Coed Ewloe, 1157",
        "-> place-ewloe.html | Ewloe Castle, in the same woods",
        "## Llywelyn ap Gruffudd at Hawarden",
        "A century later, Llywelyn ap Gruffudd made Hawarden a place of treaties. On 5 January 1265 he met Henry de Montfort here, acting for his father Simon, Earl of Leicester, and they made peace along the line of the Dee.[[cite:cb09-lloyd-1265,t3a-lewis-hawarden,cb09-pennant-hawarden]] In September 1265 Llywelyn captured the castle and destroyed it completely, to protect the valley of Mold. An army sent against him under Hamo Lestrange and Maurice fitz Gerald was scattered in flight.[[cite:b3g-lloyd-1265]] Pennant wrote that on 22 June that year Montfort had made his captive king yield to the Welsh prince this fortress, the sovereignty of Wales and the homage of its barons.[[cite:cb09-pennant-hawarden]]",
        "By the Treaty of Montgomery in 1267, Robert of Montalt was to have Hawarden back, but he was to build no castle there for thirty years.[[cite:b3g-lloyd-1265,t3a-lewis-hawarden]] It was a sign of how much the prince feared a strong castle so near his border. Even so, the castle was soon rebuilt, and by 1280 it was called ‘Castrum Regis’, the king’s castle.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]]",
        "-> event-treaty-of-montgomery.html | The Treaty of Montgomery, 1267",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "In 1277, when Edward I made his first war on Llywelyn, his army camped on Saltney marsh, in the parish of Hawarden, while gangs of woodmen cut wide roads through the forest towards the mountains. It stayed there until Flint Castle had been built and Rhuddlan strengthened.[[cite:cb09-lewis-hawarden,cw-morris-1277]]",
        "## Palm Sunday 1282",
        "On the eve of Palm Sunday 1282, in a dark and stormy night, Dafydd ap Gruffudd took Hawarden by assault. The Brut says that he took the castle of Penharddlech and killed the garrison, except Roger Clifford, lord of the castle, and Pain Gamage, whom he took prisoner.[[cite:b3g-brut-1282,g05-lewis-hawarden]] Clifford was carried away to Eryri. The attack was the signal for a rising across Wales, and soon, in J. E. Lloyd’s words, ‘the whole country was aflame’.[[cite:g05-lewis-hawarden,b3g-lloyd-1282]] The Dictionary of Welsh Biography says that Dafydd ‘played a prominent and not unheroic part in the war that followed’, and that his life ‘reveals a man of exceptional courage’.[[cite:g07-dwb-dafyddg]] The whole story of that night and the war it began is told on its own page.",
        "-> battle-hawarden.html | Hawarden, 1282: the war of 1282 begins",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, prince of Gwynedd",
        "## The Round Keep",
        "What stands today was built over many years. G. T. Clark, the great student of castles, wrote that most of the castles beyond the Dee were mere ruins or later additions, ‘Hawarden, however, has a tolerably perfect circular keep, with a small mural oratory’, a little chapel in the thickness of the wall, ‘and an exceedingly complex but later arrangement for defending the approach’.[[cite:cb09-clark-hawarden]] Pennant too thought that the parts of the fortress had been built at different times.[[cite:cb09-pennant-hawarden]]",
        "Lewis described the plan as five-sided, with a strong gateway on the west and a barbican on another side. The keep, a round tower in one angle of the walls, was nearly whole. Around it lay fragments of walls and other buildings, some of them underground chambers used as cells for prisoners.[[cite:cb09-lewis-hawarden]] Pennant saw one of these laid open. A long flight of steps led down to a door. Beyond it a drawbridge had once crossed a deep, narrow chasm, neatly faced with freestone, to another door and two or three small rooms. With the bridge drawn up, a prisoner there was cut off from the light of day.[[cite:cb09-pennant-hawarden]]",
        "## Earls, a Queen and a King",
        "The Montalt line ended in 1327, when Robert, the last baron, passed Hawarden and his other lands to Queen Isabella, and after her fall it went to the crown.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] In 1337 Edward III granted the stewardship of Chester and Hawarden to William Montacute, Earl of Salisbury, who paid the queen six hundred marks to give up her life interest.[[cite:cb09-pennant-hawarden]] It stayed with his family until his great-nephew John, Earl of Salisbury, was beheaded at Cirencester in 1400 after rising for the deposed Richard II.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]]",
        "That same September, Owain Glyndŵr rose in the north-east. Two days after he was proclaimed Prince of Wales at Glyndyfrdwy, his men attacked Ruthin, and in the days that followed they struck at Denbigh, Rhuddlan, Flint, Hawarden, Holt, Oswestry and Welshpool, one after another.[[cite:g31-ogs-1400]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "Henry IV gave Hawarden to his son Thomas, Duke of Clarence, in 1411, and in 1454 it was settled on Thomas Stanley.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] The Stanley line then held it. Thomas, Earl of Derby, married Margaret, Countess of Richmond, the mother of Harri Tudur, and in 1495 Harri, now Henry VII, came to Hawarden. He hunted the stag in the park, and he came, Pennant wrote, to soothe the earl after the execution of his brother, Sir William Stanley.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] The Earls of Derby kept Hawarden until the Civil War.",
        "-> person-harri-tudur.html | Harri Tudur",
        "## The Civil War",
        "In November 1643 the castle fell to Parliament without a blow. The royalists said that their governor, Colonel Ravenscroft of Bretton, had betrayed it.[[cite:cb09-phil-hawarden,cb09-pennant-hawarden]] Parliament’s commanders left about 120 men there under Captain Elliot, but within days soldiers newly landed from Ireland at Mostyn set down before it. Phillips wrote that ‘the little garrison, though a mere handful, showed great courage, and stood out very bravely’.[[cite:cb09-phil-hawarden]] Lieutenant-Colonel Marrow summoned it in the king’s name. The defenders answered: ‘We can keep our allegiance and the castle too.’[[cite:cb09-pennant-hawarden]] Captain Thomas Sandford of the Firelocks led the siege with about 500 Welshmen under Captain Mostyn and Captain Davies.[[cite:cb09-phil-hawarden]] Sandford wrote to the defenders from Broad Lane Hall on 28 November, boasting, ‘I am no bread-and-cheese rogue, but, as ever, a loyalist’.[[cite:cb09-pennant-hawarden]] Still they held on. Even when Lord Capel came from Shrewsbury with a large force to help the attackers, the garrison would not yield until it was sure that no help could come from Wrexham.[[cite:cb09-phil-hawarden]] After a fortnight, short of food, the garrison gave up the castle on terms. They marched out with half their arms and two pairs of colours, one flying and one furled, under escort to Wem or Nantwich.[[cite:cb09-pennant-hawarden]]",
        "The royalists then held Hawarden for more than two years. After Chester fell, Major-General Thomas Mytton besieged it for a month, and it was taken in March 1646. Its governor, Sir William Neal, would not give it up until he had the king’s own permission.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] On 22 December Parliament ordered it to be slighted, with four other castles of North Wales. That order only made it unfit for war; most of the later damage was done by its owner, Sir William Glynne, between 1665 and 1678.[[cite:cb09-pennant-hawarden]]",
        "## The Glynnes and the New Castle",
        "After James, Earl of Derby, was executed in 1651, Hawarden was bought from Parliament’s agents by Serjeant John Glynne, a lawyer, and after the Restoration the next Earl of Derby came to terms with him and granted it to him and his heirs.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] The Glynnes were a Welsh family. Pennant wrote that the Serjeant came of the house of Glynllifon in Caernarfonshire, which traced its line to Cilmin Droed-ddu, one of the fifteen tribes of Gwynedd.[[cite:cb09-pennant-hawarden]]",
        "In 1752 Sir John Glynne built a new mansion in the park, and his family cared for the old ruin. Sir John cleared away the fallen rubble and laid open the foundations, and later Sir Stephen Glynne took the old castle into his pleasure grounds.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Lewis called the new Hawarden Castle ‘a stately castellated mansion’.[[cite:cb09-lewis-hawarden]] It later became the home of W. E. Gladstone. In 1889, when he was past eighty, Gladstone moved about 12,000 of his own books from Hawarden Castle to a new library a short walk away, much of the labour done by himself, his valet and one of his daughters. That library, St Deiniol’s, now Gladstone’s Library, still stands in the village.[[cite:g24-gl-history]]",
        "## The Town Below the Castle",
        "The parish church below the castle is dedicated to Deiniol, the saint who founded the monastery of Bangor under the patronage of Maelgwn Gwynedd.[[cite:g28-bg-deiniol]] The parish was rich in coal. Its main seam, ten feet thick and of very good quality, was in great demand in Dublin, and there were large works for fire-bricks, tiles and pipes, with two tramroads carrying their goods down to the river.[[cite:g24-lewis-hawarden-works,t3a-lewis-hawarden]] Schooners and flats carried coal and bricks away down the Dee.[[cite:t3a-lewis-hawarden]]",
        "The river itself was changed. In 1737 a new channel of the Dee was finished from Chester through Saltney marsh, and between 1754 and 1790 more than 3,000 acres of sands north of the river were won from the tide. That land is now the township of Sealand.[[cite:cb09-lewis-hawarden]] The marsh that the castle once looked down on, where Henry II and Edward I camped their armies, became fields and farms.",
        "The old keep still rises above the trees on its mound, as it did when Pennant called it ‘a most picturesque object, soaring above the woods’.[[cite:cb09-pennant-hawarden]] It stands where Llywelyn ap Gruffudd made peace and won a castle, and where his brother Dafydd lit the last war of the princes.",
        "## More to Read",
        "-> place-flint-castle.html | Flint Castle",
        "-> place-basingwerk.html | Basingwerk Abbey, where Owain Gwynedd stood in 1157",
    ],
    cy=[
        "Ar fwnt uchel ym mhen dwyreiniol Penarlâg, yng nghoed parc mawr, saif gorthwr crwn o garreg. Mae ffosydd dwfn, yn llawn coed bellach, o amgylch y mwnt, ac islaw iddynt mae’r tir yn disgyn at gorsydd gwastad Dyfrdwy a’r ffordd i Gaer.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]] Dyma Hen Gastell Penarlâg, Hawarden yn Saesneg. Safai ar yr unig ffordd y gallai byddin o Gaer gyrraedd calon Gogledd Cymru drwyddi, ac felly gwelodd fwy o’r frwydr rhwng Cymru a Choron Lloegr na bron unrhyw gastell ar y ffin.[[cite:cb09-lewis-hawarden]] Enillodd Llywelyn ap Gruffudd ef a’i fwrw i lawr. Cipiodd ei frawd Dafydd ef liw nos a dechrau felly ryfel olaf y tywysogion. Yn ddiweddarach daliwyd ef dros Siarl I nes bod y Rhyfel Cartref bron ar ben.",
        "|| Saif | Ar fwnt ym mhen dwyreiniol Penarlâg, ym mharc Castell Penarlâg diweddarach[[cite:cb09-lewis-hawarden]]",
        "|| Cynllun | Pumochrog, gyda phorth ar y gorllewin a gorthwr crwn[[cite:cb09-lewis-hawarden]]",
        "|| Enw Cymraeg | Penarlâg, o Penardd Halawg[[cite:t3a-lewis-hawarden,cb09-pennant-hawarden]]",
        "|| Cipiwyd | Gan Lywelyn ap Gruffudd yn 1265, a chan Ddafydd ap Gruffudd yn 1282[[cite:b3g-lloyd-1265,b3g-brut-1282]]",
        "|| Gwarchae olaf | Cipiwyd dros y Senedd gan Mytton ym Mawrth 1646, wedi mis[[cite:cb09-pennant-hawarden]]",
        "## Y Pentir uwchben y Gors",
        "Enw Cymraeg y lle oedd Penardd Halawg. Darllenodd Lewis a Pennant ef fel Pen y Llwch, y pentir uwchben y llyn, gan fod corsydd Saltney islaw’r dref dan y môr unwaith.[[cite:cb09-lewis-hawarden,t3a-lewis-hawarden]] Tybiai golygydd Pennant, John Rhŷs, yn hytrach y gallai’r enw Saesneg Hawarden fod yn gyfieithiad o Penardd, y lloc uchel.[[cite:cb09-pennant-hawarden]] Y naill ffordd neu’r llall, mae’r enw’n sôn am le uchel yn edrych allan dros dir isel, a dyna’n union yw mwnt y castell.",
        "Mae Llyfr Domesday, yn 1086, yn rhoi’r lle fel Haordine. Roedd ganddo eglwys, coedwig ddwy gynghrair o hyd a hanner cynghrair o led, ac ychydig iawn o bobl: pedwar taeog, chwe bordar a phedwar caethwas. Prisiwyd y cyfan yn ddeugain swllt.[[cite:cb09-pennant-hawarden]] Cyn y Goncwest Normanaidd bu’n brif faenor cantref Atiscros, yn eiddo i’r Iarll Edwin. Nododd Pennant hefyd hen wrthgloddiau gerllaw, ar Truman’s Hill i’r gorllewin o’r eglwys a Connah’s Hill ger y castell, a thybiai mai hen wersylloedd oeddynt.[[cite:cb09-pennant-hawarden]]",
        "## Y Montaltiaid a Thywysogion Gwynedd",
        "Wedi’r Goncwest, roedd Penarlâg yn rhan o diroedd helaeth Huw Lupus, Iarll Caer. Codwyd castell yn fuan wedyn. Aeth i’r Montaltiaid, barwniaid yr Wyddgrug, a’i daliai yn stiwardiaid i ieirll Caer ac a’i gwnaeth yn gartref iddynt.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]]",
        "Pwysai tywysogion Gwynedd yn drwm ar y tir hwn. Cipiodd Owain Gwynedd y Berfeddwlad tua 1150.[[cite:g24-cpat-flint]] Yn 1157 gwersyllodd Harri II ar gors Saltney, ym mhlwyf Penarlâg, tra safai Owain ei dir yn Ninas Basing. Aeth mintai ddethol o wŷr y brenin dan ei brif farwniaid i fwlch cul Coed Ewlo, ac yno disgynnodd Dafydd a Chynan, meibion Owain, arnynt o gudd-ymosod a’u gyrru ar ffo gyda lladdfa fawr.[[cite:g24-lewis-hawarden-works]]",
        "-> battle-ewloe-coed-eulo.html | Coed Ewlo, 1157",
        "-> place-ewloe.html | Castell Ewlo, yn yr un coed",
        "## Llywelyn ap Gruffudd ym Mhenarlâg",
        "Ganrif yn ddiweddarach gwnaeth Llywelyn ap Gruffudd Benarlâg yn lle cytundebau. Ar 5 Ionawr 1265 cyfarfu yma â Henry de Montfort, ar ran ei dad Simon, Iarll Caerlŷr, a gwnaethant heddwch ar hyd llinell Dyfrdwy.[[cite:cb09-lloyd-1265,t3a-lewis-hawarden,cb09-pennant-hawarden]] Ym Medi 1265 cipiodd Llywelyn y castell a’i ddinistrio’n llwyr, i ddiogelu dyffryn yr Wyddgrug. Gyrrwyd byddin a anfonwyd yn ei erbyn dan Hamo Lestrange a Maurice fitz Gerald ar wasgar.[[cite:b3g-lloyd-1265]] Ysgrifennodd Pennant fod Montfort, ar 22 Mehefin y flwyddyn honno, wedi gorfodi ei frenin caeth i drosglwyddo i’r tywysog Cymreig y gaer hon, sofraniaeth Cymru a gwrogaeth ei barwniaid.[[cite:cb09-pennant-hawarden]]",
        "Trwy Gytundeb Trefaldwyn yn 1267, roedd Robert o Montalt i gael Penarlâg yn ôl, ond nid oedd i godi castell yno am ddeng mlynedd ar hugain.[[cite:b3g-lloyd-1265,t3a-lewis-hawarden]] Roedd yn arwydd o gymaint yr ofnai’r tywysog gastell cryf mor agos at ei ffin. Er hynny, ailgodwyd y castell yn fuan, ac erbyn 1280 fe’i gelwid yn ‘Castrum Regis’, castell y brenin.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]]",
        "-> event-treaty-of-montgomery.html | Cytundeb Trefaldwyn, 1267",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "Yn 1277, pan aeth Edward I i’w ryfel cyntaf yn erbyn Llywelyn, gwersyllodd ei fyddin ar gors Saltney, ym mhlwyf Penarlâg, tra torrai minteioedd o goedwyr ffyrdd llydan drwy’r goedwig tua’r mynyddoedd. Arhosodd yno nes codi Castell y Fflint a chryfhau Rhuddlan.[[cite:cb09-lewis-hawarden,cw-morris-1277]]",
        "## Sul y Blodau 1282",
        "Ar noswyl Sul y Blodau 1282, ar noson dywyll a stormus, cipiodd Dafydd ap Gruffudd Benarlâg trwy ymosodiad. Dywed y Brut iddo gipio castell Penharddlech a lladd yr osgordd, ac eithrio Roger Clifford, arglwydd y castell, a Pain Gamage, a gymerodd yn garcharorion.[[cite:b3g-brut-1282,g05-lewis-hawarden]] Dygwyd Clifford ymaith i Eryri. Yr ymosodiad oedd yr arwydd i wrthryfel ar draws Cymru, a chyn hir, yng ngeiriau J. E. Lloyd, roedd ‘y wlad gyfan ar dân’.[[cite:g05-lewis-hawarden,b3g-lloyd-1282]] Dywed y Bywgraffiadur Cymreig i Ddafydd chwarae ‘rhan amlwg ac nid anarwrol yn y rhyfel a ddilynodd’, a bod ei fywyd yn ‘dangos dyn o ddewrder eithriadol’.[[cite:g07-dwb-dafyddg]] Adroddir holl hanes y noson honno a’r rhyfel a ddechreuodd ar ei dudalen ei hun.",
        "-> battle-hawarden.html | Penarlâg, 1282: dechrau rhyfel 1282",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, tywysog Gwynedd",
        "## Y Gorthwr Crwn",
        "Codwyd yr hyn sy’n sefyll heddiw dros flynyddoedd lawer. Ysgrifennodd G. T. Clark, yr ysgolhaig cestyll mawr, mai adfeilion yn unig neu ychwanegiadau diweddarach oedd y rhan fwyaf o’r cestyll y tu hwnt i Ddyfrdwy, ‘ond mae gan Benarlâg orthwr crwn go gyflawn, gydag oratori fechan yn y mur’, capel bach yn nhrwch y wal, ‘a threfn gymhleth iawn ond diweddarach i amddiffyn y fynedfa’.[[cite:cb09-clark-hawarden]] Credai Pennant hefyd fod rhannau’r gaer wedi’u codi ar wahanol adegau.[[cite:cb09-pennant-hawarden]]",
        "Disgrifiodd Lewis y cynllun fel un pumochrog, gyda phorth cryf ar y gorllewin a barbican ar ochr arall. Roedd y gorthwr, tŵr crwn yn un o gorneli’r muriau, bron yn gyfan. O’i amgylch gorweddai darnau o furiau ac adeiladau eraill, rhai ohonynt yn siambrau tanddaearol a ddefnyddid yn gelloedd i garcharorion.[[cite:cb09-lewis-hawarden]] Gwelodd Pennant un o’r rhain wedi’i hagor. Arweiniai grisiau hir i lawr at ddrws. Y tu hwnt iddo bu pont godi unwaith yn croesi hollt ddofn, gul, wedi’i hwynebu’n daclus â thywodfaen, at ddrws arall a dwy neu dair o ystafelloedd bychain. Â’r bont wedi’i chodi, roedd carcharor yno wedi’i dorri i ffwrdd oddi wrth olau dydd.[[cite:cb09-pennant-hawarden]]",
        "## Ieirll, Brenhines a Brenin",
        "Daeth llinach Montalt i ben yn 1327, pan drosglwyddodd Robert, y barwn olaf, Benarlâg a’i diroedd eraill i’r Frenhines Isabella, ac wedi ei chwymp hi aeth i’r Goron.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Yn 1337 rhoddodd Edward III stiwardiaeth Caer a Phenarlâg i William Montacute, Iarll Salisbury, a dalodd chwe chan marc i’r frenhines am ildio’i hawl am ei hoes.[[cite:cb09-pennant-hawarden]] Arhosodd gyda’i deulu nes torri pen ei or-nai John, Iarll Salisbury, yn Cirencester yn 1400 wedi iddo godi dros y Rhisiart II diorseddedig.[[cite:cb09-lewis-hawarden,cb09-pennant-hawarden]]",
        "Yr un mis Medi, cododd Owain Glyndŵr yn y gogledd-ddwyrain. Ddeuddydd wedi’i gyhoeddi’n Dywysog Cymru yng Nglyndyfrdwy, ymosododd ei wŷr ar Ruthun, ac yn y dyddiau wedyn trawsant Ddinbych, Rhuddlan, y Fflint, Penarlâg, Holt, Croesoswallt a’r Trallwng, y naill ar ôl y llall.[[cite:g31-ogs-1400]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "Rhoddodd Harri IV Benarlâg i’w fab Thomas, Dug Clarence, yn 1411, ac yn 1454 fe’i setlwyd ar Thomas Stanley.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Llinach y Stanleys a’i daliodd wedyn. Priododd Thomas, Iarll Derby, â Margaret, Iarlles Richmond, mam Harri Tudur, ac yn 1495 daeth Harri, Harri VII bellach, i Benarlâg. Heliodd y carw yn y parc, a daeth, meddai Pennant, i leddfu’r iarll wedi dienyddio ei frawd, Syr William Stanley.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Cadwodd Ieirll Derby Benarlâg hyd y Rhyfel Cartref.",
        "-> person-harri-tudur.html | Harri Tudur",
        "## Y Rhyfel Cartref",
        "Ym mis Tachwedd 1643 syrthiodd y castell i’r Senedd heb ergyd. Dywedai’r Brenhinwyr mai eu llywodraethwr, y Cyrnol Ravenscroft o Bretton, a’i bradychodd.[[cite:cb09-phil-hawarden,cb09-pennant-hawarden]] Gadawodd capteiniaid y Senedd tua 120 o wŷr yno dan y Capten Elliot, ond o fewn dyddiau gwarchaeodd milwyr newydd lanio o Iwerddon ym Mostyn arno. Ysgrifennodd Phillips fod ‘yr osgordd fechan, er mai dyrnaid oeddynt, wedi dangos dewrder mawr, a sefyll yn ddewr iawn’.[[cite:cb09-phil-hawarden]] Galwodd yr Is-gyrnol Marrow arno i ildio yn enw’r brenin. Atebodd yr amddiffynwyr: ‘Gallwn gadw ein teyrngarwch a’r castell hefyd.’[[cite:cb09-pennant-hawarden]] Arweiniodd y Capten Thomas Sandford o’r Firelocks y gwarchae gyda thua 500 o Gymry dan y Capten Mostyn a’r Capten Davies.[[cite:cb09-phil-hawarden]] Ysgrifennodd Sandford at yr amddiffynwyr o Broad Lane Hall ar 28 Tachwedd, gan ymffrostio, ‘nid wyf yn walch bara a chaws, ond yn deyrngarwr fel erioed’.[[cite:cb09-pennant-hawarden]] Er hynny daliasant ati. Hyd yn oed pan ddaeth yr Arglwydd Capel o Amwythig gyda llu mawr i helpu’r ymosodwyr, ni ildiai’r osgordd nes bod yn sicr na allai cymorth ddod o Wrecsam.[[cite:cb09-phil-hawarden]] Wedi pythefnos, yn brin o fwyd, ildiodd yr osgordd y castell ar delerau. Ymdeithiasant allan gyda hanner eu harfau a dau bâr o luman, un yn chwifio ac un wedi’i rowlio, dan osgordd i Wem neu Nantwich.[[cite:cb09-pennant-hawarden]]",
        "Daliodd y Brenhinwyr Benarlâg wedyn am fwy na dwy flynedd. Wedi cwymp Caer, gwarchaeodd yr Uwchfrigadydd Thomas Mytton arno am fis, a chipiwyd ef ym Mawrth 1646. Ni fynnai ei lywodraethwr, Syr William Neal, ei ildio nes cael caniatâd y brenin ei hun.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Ar 22 Rhagfyr gorchmynnodd y Senedd ei ddatgymalu, gyda phedwar castell arall yng Ngogledd Cymru. Dim ond ei wneud yn anaddas i ryfel a wnaeth y gorchymyn hwnnw; ei berchennog, Syr William Glynne, a wnaeth y rhan fwyaf o’r difrod diweddarach, rhwng 1665 a 1678.[[cite:cb09-pennant-hawarden]]",
        "## Y Glynniaid a’r Castell Newydd",
        "Wedi dienyddio James, Iarll Derby, yn 1651, prynwyd Penarlâg gan asiantau’r Senedd gan y Sarsiant John Glynne, cyfreithiwr, ac wedi’r Adferiad daeth yr Iarll Derby nesaf i delerau ag ef a’i roi iddo ef a’i etifeddion.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Teulu Cymreig oedd y Glynniaid. Ysgrifennodd Pennant fod y Sarsiant o dŷ Glynllifon yn Sir Gaernarfon, a olrheiniai ei linach i Gilmin Droed-ddu, un o bymtheg llwyth Gwynedd.[[cite:cb09-pennant-hawarden]]",
        "Yn 1752 cododd Syr John Glynne blasty newydd yn y parc, a gofalodd ei deulu am yr hen adfail. Cliriodd Syr John y rwbel a syrthiasai a datgelu’r sylfeini, ac yn ddiweddarach cymerodd Syr Stephen Glynne yr hen gastell i’w erddi.[[cite:cb09-pennant-hawarden,cb09-lewis-hawarden]] Galwodd Lewis y Castell Penarlâg newydd yn ‘blasty castellog urddasol’.[[cite:cb09-lewis-hawarden]] Yn ddiweddarach daeth yn gartref i W. E. Gladstone. Yn 1889, ac yntau dros ei bedwar ugain, symudodd Gladstone tua 12,000 o’i lyfrau ei hun o Gastell Penarlâg i lyfrgell newydd dafliad carreg i ffwrdd, gan wneud llawer o’r gwaith ei hun gyda’i was a’i ferch. Mae’r llyfrgell honno, Llyfrgell Sant Deiniol, Llyfrgell Gladstone heddiw, yn dal i sefyll yn y pentref.[[cite:g24-gl-history]]",
        "## Y Dref islaw’r Castell",
        "Mae eglwys y plwyf islaw’r castell wedi’i chysegru i Ddeiniol, y sant a sefydlodd fynachlog Bangor dan nawdd Maelgwn Gwynedd.[[cite:g28-bg-deiniol]] Roedd y plwyf yn gyfoethog mewn glo. Roedd galw mawr yn Nulyn am ei brif wythïen, deg troedfedd o drwch ac o ansawdd da iawn, ac roedd gweithfeydd mawr i wneud brics tân, teils a phibellau, gyda dwy dramffordd yn cludo’u nwyddau i lawr at yr afon.[[cite:g24-lewis-hawarden-works,t3a-lewis-hawarden]] Cludai sgwneri a badau glo a brics ymaith i lawr Dyfrdwy.[[cite:t3a-lewis-hawarden]]",
        "Newidiwyd yr afon ei hun. Yn 1737 gorffennwyd sianel newydd i Ddyfrdwy o Gaer drwy gors Saltney, a rhwng 1754 a 1790 enillwyd dros 3,000 erw o dywod i’r gogledd o’r afon oddi ar y llanw. Trefgordd Sealand yw’r tir hwnnw heddiw.[[cite:cb09-lewis-hawarden]] Aeth y gors yr edrychai’r castell drosti gynt, lle gwersyllodd Harri II ac Edward I eu byddinoedd, yn gaeau a ffermydd.",
        "Mae’r hen orthwr yn dal i godi uwchben y coed ar ei fwnt, fel pan alwodd Pennant ef yn olygfa hardd iawn ‘yn esgyn uwchben y coed’.[[cite:cb09-pennant-hawarden]] Saif lle gwnaeth Llywelyn ap Gruffudd heddwch ac ennill castell, a lle cyneuodd ei frawd Dafydd ryfel olaf y tywysogion.",
        "## Rhagor i’w Ddarllen",
        "-> place-flint-castle.html | Castell y Fflint",
        "-> place-basingwerk.html | Abaty Dinas Basing, lle safodd Owain Gwynedd yn 1157",
    ])


# ======================================================================= Loughor Castle
LONG["loughor-castle"] = dict(
    en=[
        "Loughor Castle stands on a small, steep hill above the lowest crossing of the river Llwchwr, where Gower meets Carmarthenshire. Once, at low tide, men and horses could ford the estuary here, and whoever held the hill held the road to the west.[[cite:cb09-cadw-loughor,cb09-lewis-loughor]] The Romans built a fort on this spot, and the Normans raised a castle inside it. The sons of Gruffudd ap Rhys burned that castle, and Rhys Ieuanc took it again in 1215. Today a single stone tower stands on the mound, cared for by Cadw and open to all.[[cite:cb09-cadw-loughor]]",
        "|| Stands | Above the old ford of the Llwchwr, 7 miles north-west of Swansea[[cite:cb09-cadw-loughor]]",
        "|| Roman fort | Leucarum[[cite:cb09-cadw-loughor,cb09-gerald-loughor]]",
        "|| Burned | By Maredudd and Rhys ap Gruffudd, 1150 or 1151[[cite:cb09-brut-1150,kw-lloyd-1150]]",
        "|| Taken | By Rhys Ieuanc in 1215[[cite:cb09-brut-1215]]",
        "|| Today | Cadw; free, open all year in daylight[[cite:cb09-cadw-loughor]]",
        "## Leucarum",
        "The name of the town in Cymraeg, Casllwchwr, comes from the river, and Lewis wrote that it means ‘the fortification on the Llychwr’.[[cite:cb09-lewis-loughor]] The fortification is older than the castle. Cadw says that a thousand years before the Normans, the Romans built the fort of Leucarum on this site.[[cite:cb09-cadw-loughor]] The road of the Antonine Itinerary ran here from Nidum, at Neath, and in 1849 Lewis noted that a coin of the emperor Trajan had been found in the bed of the river, about 200 yards west of the town.[[cite:cb09-lewis-loughor]] The editor of Gerald of Wales’s journey called Loughor the fifth Roman station on the Via Julia.[[cite:cb09-gerald-loughor]]",
        "Lewis also gave an old name of the place, Tref Afanc, from the many beavers, afancod, that once lived in the rivers here. He saw an old watercourse, thought to be Roman, which brought water to the garrison from the little river Llyw.[[cite:cb09-lewis-loughor]]",
        "## A Castle at the Ford",
        "The Normans came into Gower early in the twelfth century. Lewis wrote that the castle is said to have been built by Henry Beaumont, Earl of Warwick, who entered Gower about 1099 and built it with the castles of Swansea, Penrice and Llanrhidian.[[cite:cb09-lewis-loughor]] Under the Earls of Warwick, Norman and English settlers came into the plains of Gower in great numbers.[[cite:cb09-lloyd-1136]] The new castle was a work of earth and timber, set inside the corner of the old Roman fort, where it could watch the ford.[[cite:cb09-cadw-loughor]]",
        "## New Year’s Day 1136",
        "The first great blow against the Normans of Gower was struck close by. Right after Stephen became king of England, Hywel ap Maredudd, who held power in the west of Brycheiniog, gathered an army and came down on the plains of Gower. Somewhere between Loughor and Swansea, on 1 January 1136, he won a battle in which more than 500 of the enemy were killed. J. E. Lloyd called it the Welsh people’s ‘first taste of victory’, and it was the signal for a rising across all South Wales.[[cite:cb09-lloyd-1136]] Gruffudd ap Rhys hurried to Gwynedd to ask the sons of Gruffudd ap Cynan for help, and his wife Gwenllian took the field herself.[[cite:cb09-lloyd-1136]]",
        "Fifty years later, in 1188, Gerald of Wales rode this way with Archbishop Baldwin. He wrote that they went towards the river Lochor ‘through the plains in which Howel, son of Meredyth of Brecheinoc, after the decease of king Henry I., gained a signal victory over the English’.[[cite:cb09-gerald-loughor]]",
        "-> battle-llwchwr.html | Llwchwr, 1136",
        "-> person-gwenllian.html | Gwenllian, who fell at Kidwelly in 1136",
        "## The Sons of Gruffudd ap Rhys",
        "Gwenllian’s young sons, Maredudd and Rhys, grew up to carry on the fight. When their elder brother Cadell was struck down, the two of them, young as they were, became the leaders of the men of the south.[[cite:kw-lloyd-1150]] Brut y Tywysogion tells what they did next: ‘Maredudd and Rhys, the sons of Gruffudd, son of Rhys, having collected their strength, conjointly entered Gower, and fought against the castle of Aberllychwr, burning it, and devastating the country.’[[cite:cb09-brut-1150]] Lloyd puts it plainly: crossing the Llwchwr, they destroyed the castle which guarded the passage of the river.[[cite:kw-lloyd-1150]]",
        "The Brut gives the year as 1150, while Lloyd and Cadw date the burning to 1151.[[cite:cb09-brut-1150,kw-lloyd-1150,cb09-cadw-loughor]] Lewis added that the brothers levelled the town and left the castle dismantled.[[cite:cb09-lewis-loughor]] The younger of the two brothers became the Lord Rhys, the greatest ruler of Deheubarth.",
        "-> battle-loughor-castle-burned.html | Loughor Castle burned",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## Rhys Ieuanc and All the Castles of Gower",
        "The castle was rebuilt, and in 1215 it fell again to a prince of the same house. In that year, while King John was at odds with his barons, the Welsh princes rose together. Rhys Ieuanc, the Lord Rhys’s grandson, gathered a great army, took Kidwelly and Carnwyllion, and then turned to Gower. ‘He first reduced the castle of Llychwr’, says the Brut. He went on to take Castell Hu by force, the garrison of Swansea burned their own town for fear of him, and Oystermouth fell and was burned. ‘And by the end of three days he reduced all the castles of Gower; and thus, happy and victorious, he returned home.’[[cite:cb09-brut-1215]] J. E. Lloyd counted the castles he won in Gower as Loughor, Castell Hu, Oystermouth and Swansea.[[cite:cb09-lloyd-1215]]",
        "Two years later Rhys Gryg, the Lord Rhys’s son, came again. The Brut says that he destroyed the castle of Swansea ‘and all the castles of Gower’, and drove the English settlers out of that country.[[cite:cb09-brut-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Llywelyn’s march on the south, 1215",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "## The Stone Tower",
        "After these wars the earth and timber castle was replaced in stone. Cadw dates the stone castle to the century after the burning; of it there survive one tower and the foundations of the curtain walls.[[cite:cb09-cadw-loughor]] Lewis described the remains in 1849 as chiefly a square tower, thought to have been the keep, on the top of an artificial mound ringed by a double ditch.[[cite:cb09-lewis-loughor]] He also wrote that Edward II granted the castle to Hugh le Despenser, who is supposed to have rebuilt it.[[cite:cb09-lewis-loughor]]",
        "## The Borough by the River",
        "Below the castle grew a small borough. In Lewis’s time it was still governed by a portreeve, aldermen and burgesses, and every son of a freeman was born free of the borough. It had once joined with Cardiff to send a member to Parliament, and from 1832 it was one of the Swansea group of boroughs.[[cite:cb09-lewis-loughor]] The church of St Michael stands on a rise with a wide view over the estuary. The river could be forded for two hours before and two hours after low water, until a bridge and then the railway crossed it.[[cite:cb09-lewis-loughor,cb09-gerald-loughor]] Below the bridge the river, called the Burry River for its last twelve miles to the sea, could take ships of 200 tons at high tide, and across the water stood the Spitty copper works.[[cite:cb09-lewis-loughor]] The little borough even kept the right, recognised by statutes of Henry VIII, to hold its own court of record every third Monday.[[cite:cb09-lewis-loughor]]",
        "Loughor gave Wales one of the great figures of its religious life. Evan Roberts was born at Loughor on 8 June 1878 and worked there as a collier. At the end of 1903 he began to preach at Moriah chapel in Loughor, and in the autumn of 1904 he came home to hold a mission there. Between November 1904 and January 1906 the Revival spread through all of Wales, and Evan Roberts was its best-known leader.[[cite:pi-evr-dwb]]",
        "-> person-evan-roberts.html | Evan Roberts, the revivalist",
        "## Visiting the Castle",
        "The castle stands at the top of a short hill above the A4070. Steps to the right of the site lead to the top, and entry is free in daylight hours all year. The nearest station is Gowerton, about two and a half miles away, and National Cycle Network route 4 passes by.[[cite:cb09-cadw-loughor]] From the mound the visitor can look over the estuary where the Romans kept their fort, and where the sons of Gruffudd ap Rhys crossed into Gower.",
        "## More to Read",
        "-> place-swansea-castle.html | Swansea Castle",
        "-> place-pennard-castle.html | Pennard Castle, in Gower",
        "-> town-swansea.html | Swansea",
    ],
    cy=[
        "Saif Castell Casllwchwr ar fryn bach serth uwchben croesfan isaf afon Llwchwr, lle mae Gŵyr yn cwrdd â Sir Gaerfyrddin. Unwaith, ar drai, gallai dynion a cheffylau rydio’r aber yma, a phwy bynnag a ddaliai’r bryn a ddaliai’r ffordd i’r gorllewin.[[cite:cb09-cadw-loughor,cb09-lewis-loughor]] Cododd y Rhufeiniaid gaer ar y fan hon, a chododd y Normaniaid gastell y tu mewn iddi. Llosgodd meibion Gruffudd ap Rhys y castell hwnnw, a’i gipio eto a wnaeth Rhys Ieuanc yn 1215. Heddiw saif un tŵr carreg ar y mwnt, dan ofal Cadw ac ar agor i bawb.[[cite:cb09-cadw-loughor]]",
        "|| Saif | Uwchben hen ryd Llwchwr, 7 milltir i’r gogledd-orllewin o Abertawe[[cite:cb09-cadw-loughor]]",
        "|| Caer Rufeinig | Leucarum[[cite:cb09-cadw-loughor,cb09-gerald-loughor]]",
        "|| Llosgwyd | Gan Faredudd a Rhys ap Gruffudd, 1150 neu 1151[[cite:cb09-brut-1150,kw-lloyd-1150]]",
        "|| Cipiwyd | Gan Rys Ieuanc yn 1215[[cite:cb09-brut-1215]]",
        "|| Heddiw | Cadw; am ddim, ar agor drwy’r flwyddyn yng ngolau dydd[[cite:cb09-cadw-loughor]]",
        "## Leucarum",
        "Daw enw’r dref yn Gymraeg, Casllwchwr, o’r afon, ac ysgrifennodd Lewis ei fod yn golygu ‘yr amddiffynfa ar Lwchwr’.[[cite:cb09-lewis-loughor]] Mae’r amddiffynfa’n hŷn na’r castell. Dywed Cadw i’r Rhufeiniaid, fil o flynyddoedd cyn y Normaniaid, godi caer Leucarum ar y safle hwn.[[cite:cb09-cadw-loughor]] Rhedai ffordd Teithlyfr Antoninus yma o Nidum, yng Nghastell-nedd, ac yn 1849 nododd Lewis fod darn arian yr ymerawdwr Trajan wedi’i gael yng ngwely’r afon, tua 200 llath i’r gorllewin o’r dref.[[cite:cb09-lewis-loughor]] Galwodd golygydd taith Gerallt Gymro Gasllwchwr yn bumed orsaf Rufeinig y Via Julia.[[cite:cb09-gerald-loughor]]",
        "Rhoddodd Lewis hefyd hen enw ar y lle, Tref Afanc, o achos yr afancod niferus a fu unwaith yn byw yn yr afonydd yma. Gwelodd hen ffrwd ddŵr, Rufeinig yn ôl rhai, a ddygai ddŵr i’r osgordd o afon fechan Llyw.[[cite:cb09-lewis-loughor]]",
        "## Castell wrth y Rhyd",
        "Daeth y Normaniaid i Ŵyr yn gynnar yn y ddeuddegfed ganrif. Ysgrifennodd Lewis y dywedir i’r castell gael ei godi gan Henry Beaumont, Iarll Warwick, a ddaeth i Ŵyr tua 1099 a’i godi gyda chestyll Abertawe, Pen-rhys a Llanrhidian.[[cite:cb09-lewis-loughor]] Dan Ieirll Warwick daeth gwladychwyr Normanaidd a Seisnig i wastadeddau Gŵyr yn eu cannoedd.[[cite:cb09-lloyd-1136]] Gwaith pridd a phren oedd y castell newydd, wedi’i osod yng nghornel yr hen gaer Rufeinig, lle gallai wylio’r rhyd.[[cite:cb09-cadw-loughor]]",
        "## Dydd Calan 1136",
        "Tarawyd yr ergyd fawr gyntaf yn erbyn Normaniaid Gŵyr gerllaw. Yn union wedi i Steffan ddod yn frenin Lloegr, casglodd Hywel ap Maredudd, a ddaliai awdurdod yng ngorllewin Brycheiniog, fyddin a disgyn ar wastadeddau Gŵyr. Rywle rhwng Casllwchwr ac Abertawe, ar 1 Ionawr 1136, enillodd frwydr pan laddwyd mwy na 500 o’r gelyn. Galwodd J. E. Lloyd hi’n ‘flas cyntaf o fuddugoliaeth’ i’r Cymry, a hi oedd yr arwydd i wrthryfel ar draws holl Dde Cymru.[[cite:cb09-lloyd-1136]] Brysiodd Gruffudd ap Rhys i Wynedd i ofyn cymorth meibion Gruffudd ap Cynan, ac aeth ei wraig Gwenllian i’r maes ei hun.[[cite:cb09-lloyd-1136]]",
        "Hanner can mlynedd yn ddiweddarach, yn 1188, marchogodd Gerallt Gymro y ffordd hon gyda’r Archesgob Baldwin. Ysgrifennodd iddynt fynd tua’r afon Lochor ‘drwy’r gwastadeddau lle cafodd Hywel ap Maredudd o Frycheiniog, wedi marw’r brenin Harri I, fuddugoliaeth nodedig dros y Saeson’.[[cite:cb09-gerald-loughor]]",
        "-> battle-llwchwr.html | Llwchwr, 1136",
        "-> person-gwenllian.html | Gwenllian, a syrthiodd ger Cydweli yn 1136",
        "## Meibion Gruffudd ap Rhys",
        "Tyfodd meibion ifanc Gwenllian, Maredudd a Rhys, i barhau’r frwydr. Pan drawyd eu brawd hŷn Cadell i lawr, daeth y ddau, ifanc fel yr oeddynt, yn arweinwyr gwŷr y de.[[cite:kw-lloyd-1150]] Mae Brut y Tywysogion yn adrodd beth a wnaethant nesaf: ‘Maredudd a Rhys, meibion Gruffudd ap Rhys, wedi casglu eu nerth, a aethant ynghyd i Ŵyr, ac ymladd â chastell Aberllwchwr, gan ei losgi ac anrheithio’r wlad.’[[cite:cb09-brut-1150]] Mae Lloyd yn ei ddweud yn blaen: gan groesi Llwchwr, dinistriasant y castell a warchodai groesfan yr afon.[[cite:kw-lloyd-1150]]",
        "Mae’r Brut yn rhoi’r flwyddyn yn 1150, tra bo Lloyd a Cadw yn dyddio’r llosgi i 1151.[[cite:cb09-brut-1150,kw-lloyd-1150,cb09-cadw-loughor]] Ychwanegodd Lewis i’r brodyr wastatáu’r dref a gadael y castell yn adfail.[[cite:cb09-lewis-loughor]] Daeth yr ieuengaf o’r ddau frawd yn Arglwydd Rhys, rheolwr mwyaf Deheubarth.",
        "-> battle-loughor-castle-burned.html | Llosgi castell Casllwchwr",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Rhys Ieuanc a Holl Gestyll Gŵyr",
        "Ailgodwyd y castell, ac yn 1215 syrthiodd eto i dywysog o’r un tŷ. Y flwyddyn honno, a’r Brenin John yn ymrafael â’i farwniaid, cododd tywysogion Cymru gyda’i gilydd. Casglodd Rhys Ieuanc, ŵyr yr Arglwydd Rhys, fyddin fawr, cipio Cydweli a Charnwyllion, ac yna troi at Ŵyr. ‘Darostyngodd gyntaf gastell Llwchwr’, medd y Brut. Aeth ymlaen i gipio Castell Hu trwy rym, llosgodd gwŷr Abertawe eu tref eu hunain rhag ei ofn, a syrthiodd Ystumllwynarth a’i llosgi. ‘Ac erbyn diwedd tridiau darostyngodd holl gestyll Gŵyr; ac felly, yn llawen a buddugol, dychwelodd adref.’[[cite:cb09-brut-1215]] Cyfrifodd J. E. Lloyd mai’r cestyll a enillodd yng Ngŵyr oedd Casllwchwr, Castell Hu, Ystumllwynarth ac Abertawe.[[cite:cb09-lloyd-1215]]",
        "Ddwy flynedd yn ddiweddarach daeth Rhys Gryg, mab yr Arglwydd Rhys, eto. Dywed y Brut iddo ddinistrio castell Abertawe ‘a holl gestyll Gŵyr’, a gyrru’r gwladychwyr Seisnig allan o’r wlad honno.[[cite:cb09-brut-1215]]",
        "-> battle-llywelyns-march-on-the-south.html | Ymdaith Llywelyn ar y de, 1215",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "## Y Tŵr Carreg",
        "Wedi’r rhyfeloedd hyn disodlwyd y castell pridd a phren gan un carreg. Mae Cadw yn dyddio’r castell carreg i’r ganrif wedi’r llosgi; erys un tŵr ohono a sylfeini’r llenfuriau.[[cite:cb09-cadw-loughor]] Disgrifiodd Lewis y gweddillion yn 1849 fel tŵr sgwâr yn bennaf, y tybid mai’r gorthwr ydoedd, ar ben mwnt artiffisial â ffos ddwbl o’i amgylch.[[cite:cb09-lewis-loughor]] Ysgrifennodd hefyd i Edward II roi’r castell i Hugh le Despenser, y tybir iddo’i ailgodi.[[cite:cb09-lewis-loughor]]",
        "## Y Fwrdeistref wrth yr Afon",
        "Islaw’r castell tyfodd bwrdeistref fechan. Yn amser Lewis roedd yn dal i gael ei llywodraethu gan bortrif, henaduriaid a bwrdeisiaid, a genid pob mab i ryddfreiniwr yn rhydd o’r fwrdeistref. Unwaith bu’n ymuno â Chaerdydd i anfon aelod i’r Senedd, ac o 1832 roedd yn un o fwrdeistrefi Abertawe.[[cite:cb09-lewis-loughor]] Saif eglwys Sant Mihangel ar godiad tir â golygfa eang dros yr aber. Gellid rhydio’r afon am ddwy awr cyn a dwy awr wedi’r distyll, nes i bont ac yna’r rheilffordd ei chroesi.[[cite:cb09-lewis-loughor,cb09-gerald-loughor]] Islaw’r bont gallai’r afon, a elwir yn afon Byrri am ei deuddeng milltir olaf i’r môr, gymryd llongau 200 tunnell ar benllanw, a’r ochr draw i’r dŵr safai gwaith copr Spitty.[[cite:cb09-lewis-loughor]] Cadwodd y fwrdeistref fechan hyd yn oed yr hawl, a gydnabuwyd gan statudau Harri VIII, i gynnal ei llys cofnod ei hun bob trydydd dydd Llun.[[cite:cb09-lewis-loughor]]",
        "Rhoddodd Casllwchwr i Gymru un o ffigurau mawr ei bywyd crefyddol. Ganed Evan Roberts yng Nghasllwchwr ar 8 Mehefin 1878 a bu’n löwr yno. Ddiwedd 1903 dechreuodd bregethu yng nghapel Moriah, Casllwchwr, ac yn hydref 1904 daeth adref i gynnal cenhadaeth yno. Rhwng Tachwedd 1904 ac Ionawr 1906 ymledodd y Diwygiad drwy Gymru gyfan, ac Evan Roberts oedd ei arweinydd enwocaf.[[cite:pi-evr-dwb]]",
        "-> person-evan-roberts.html | Evan Roberts, y diwygiwr",
        "## Ymweld â’r Castell",
        "Saif y castell ar ben bryn byr uwchben yr A4070. Mae grisiau i’r dde o’r safle yn arwain i’r copa, ac mae mynediad am ddim yng ngolau dydd drwy’r flwyddyn. Yr orsaf agosaf yw Tre-gŵyr, tua dwy filltir a hanner i ffwrdd, ac mae llwybr 4 y Rhwydwaith Beicio Cenedlaethol yn mynd heibio.[[cite:cb09-cadw-loughor]] O’r mwnt gall yr ymwelydd edrych dros yr aber lle cadwai’r Rhufeiniaid eu caer, a lle croesodd meibion Gruffudd ap Rhys i Ŵyr.",
        "## Rhagor i’w Ddarllen",
        "-> place-swansea-castle.html | Castell Abertawe",
        "-> place-pennard-castle.html | Castell Pennard, yng Ngŵyr",
        "-> town-swansea.html | Abertawe",
    ])


# ======================================================================= Neath Castle
LONG["neath-castle"] = dict(
    en=[
        "In the middle of the town of Neath, close to the river, two round towers stand side by side. They are the gatehouse of Neath Castle, and they are most of what is left of it.[[cite:cb09-lewis-neath,cb09-clark-morgan-a]] G. T. Clark, the historian of Glamorgan’s castles, called Neath ‘the most exposed castle in the whole county’.[[cite:cb09-clark-mma-neath]] It stood on the western edge of the Norman lordship of Glamorgan, facing Gower and the Welsh lords of the hills, and it paid for that place. It was besieged in 1185, taken and razed by Llywelyn the Great in 1231, and attacked again in 1258. The town of Neath takes its Welsh name, Castell-nedd, from this castle on the Nedd.[[cite:cb09-lewis-neath]]",
        "|| Stands | On the east bank of the river Neath, in the town[[cite:cb09-lewis-neath]]",
        "|| Founded | By Richard de Granville, early in the 1100s[[cite:cb09-lloyd-neath,cb09-clark-mma-neath]]",
        "|| Taken | By Llywelyn the Great and Morgan Gam, June 1231[[cite:cb09-lloyd-1231]]",
        "|| Gatehouse | Of the reign of Henry III or Edward I[[cite:cb09-clark-morgan-a]]",
        "|| Welsh name | Castell-nedd, the castle on the Nedd[[cite:cb09-lewis-neath]]",
        "## Nidum",
        "Long before the castle there was a Roman fort here. Lewis wrote in 1849 that all antiquaries agreed Neath was the Nidum of the Romans, named in the Antonine Itinerary on the road between Leucarum, at Loughor, and Bovium. The name came from the river, Nedd. No one had yet found the walls of the fort; some thought it lay under the large churchyard, and two Roman coins and a cameo had been found in the rectory garden nearby.[[cite:cb09-lewis-neath]] The old road, probably Roman, ran from Cardiff by Cowbridge to Neath.[[cite:cb09-clark-morgan-a]]",
        "Neath stood at the western edge of Morgannwg. Clark wrote that the name Glamorgan, Gwlad Morgan, Morgan’s country, is given to Morgan Hen, who ruled the land along the coast in the middle of the tenth century, and that the old Morgannwg was said to reach from Gloucester bridge to the Crumlyn brook near Neath.[[cite:cb09-clark-morgan-a]]",
        "-> person-morgan-hen.html | Morgan Hen, king of Morgannwg",
        "## Iestyn and the Granvilles",
        "Lewis recorded that the castle was said to have belonged to Iestyn ap Gwrgant, the last king of Morgannwg, and to have been built first by him.[[cite:cb09-lewis-neath]] What is certain is that after Robert fitz Hamon took the lowlands of Glamorgan, the land west of the river Neath was given to Richard de Granville, a knight from Devon, who raised his castle on the river bank.[[cite:cb09-lloyd-neath]] Clark wrote that Granville was said to be fitz Hamon’s brother.[[cite:cb09-clark-mma-neath]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, last king of Morgannwg",
        "The land between the Neath and the Afan did not go to a Norman. It was given, ‘with wise generosity’ in J. E. Lloyd’s words, to Iestyn’s own family. His son Caradog became lord of Rhwng Nedd ac Afan, the first of a Welsh line that held that country, with its castle and borough of Aberafan, for generations.[[cite:cb09-lloyd-neath]] So Neath Castle stood on a border within a border, with Welsh lords on the far bank of its own river.",
        "Richard de Granville and his wife Constance gave the chapel of their castle, with wide lands, to the monks of Savigny in Normandy to found a monastery near Neath. Clark dates the abbey to about 1129, and Lloyd gives its charter as 1130.[[cite:cb09-lewis-neath,cb09-clark-morgan-a,cb09-lloyd-neath]] Neath Abbey, a mile from the town, became one of the great houses of Wales. Centuries later John Leland called it ‘the fairest abbay of al Wales’.[[cite:cb09-gerald-neath]]",
        "Below the castle grew a borough. Clark counted six boroughs in the lordship of Glamorgan: Cardiff, Cowbridge, Kenfig, Llantrisant, Afan and Neath. Neath at first held from de Granville, and came later by exchange to the chief lord.[[cite:cb09-clark-morgan-a]]",
        "-> place-neathabbey.html | Neath Abbey",
        "## The Rising of 1136",
        "When Henry I died, the Welsh of the south rose. Lewis recorded a tradition that the Normans, gathering near Neath, were attacked by the Welsh under the sons of Caradog ab Iestyn, lords of the land between the Tawe and the Afan, and were routed with great loss, the survivors fleeing to the castles of Gower.[[cite:cb09-lewis-neath]] Clark wrote that the rising of 1136 seems to have made Richard de Granville give up Neath and go back to his lordship in Devon, for the Welsh hold on Gower ‘must have rendered De Granville’s position on the Nedd one of great danger’.[[cite:cb09-clark-morgan-a]] The lordship passed to his overlord, the Earl of Gloucester.",
        "## Gerald Crosses the Quicksands",
        "In 1188 Gerald of Wales came this way with Archbishop Baldwin, preaching the Crusade. They forded the Afan near Margam and went along the shore ‘under the guidance of Morgan, eldest son of Caradoc’, towards the river Neath, ‘which, on account of its quicksands, is the most dangerous and inaccessible river in South Wales’.[[cite:cb09-gerald-neath]] One of Gerald’s own pack-horses sank into the sand and was dragged out with his baggage and books damaged. ‘Although we had Morgan, the prince of that country, as our conductor’, he wrote, ‘we did not reach the river without great peril.’ They crossed by boat, leaving the monastery of Neath on their right.[[cite:cb09-gerald-neath]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## The Siege of 1185",
        "That Morgan ap Caradog had already shown what the Welsh of Glamorgan could do. After Earl William of Gloucester died in 1183, the lordship was run by the king’s officers. In 1185 a great Welsh rising swept Glamorgan. The towns of Cardiff and Kenfig were burned, and the castle of Neath, in Lloyd’s words, ‘was so closely beset that it was necessary to send a force of knights by sea to its relief’.[[cite:cb09-lloyd-1185]] Lloyd thought that Morgan ap Caradog, lord of Rhwng Nedd ac Afan, was most probably a prime mover of the rising, judging by how close Neath came to falling.[[cite:cb09-lloyd-1185]] Clark wrote that the Normans who came to the rescue drove off the attackers and burned their engines of war, and Lewis recorded that the town was burned that year.[[cite:cb09-clark-morgan-b,cb09-lewis-neath]]",
        "## Llywelyn the Great and Morgan Gam, 1231",
        "The castle’s greatest fall came in 1231. In that year Llywelyn ab Iorwerth, prince of Gwynedd, struck along the whole March. He burned Montgomery, Radnor, Hay and Brecon, attacked Caerleon, and then ‘crossed the mountains to Neath, imposing by the way a levy of sixty marks on the terrified convent of Margam’.[[cite:cb09-lloyd-1231]] He did not come alone. The Welsh princes of Glamorgan rode with him: Rhys ap Gruffudd, Hywel ap Maredudd and Morgan Gam, lord of Afan, the son of Morgan ap Caradog.[[cite:cb09-lloyd-1231]]",
        "Clark tells what followed: Llywelyn ‘laid siege to the castle, which was surrendered about 29th June. Aided by Morgan Gam, of Avan, he burned the town, levelled the castle, and extorted 60 marcs from Margam.’[[cite:cb09-clark-morgan-b]] Lloyd says that at the end of June, with the princes’ aid, he ‘took and razed to the ground the castle of Neath, a success soon followed by the capture of Kidwelly’.[[cite:cb09-lloyd-1231]] Lewis, too, recorded that Morgan Gam and Llywelyn took the town in 1231.[[cite:cb09-lewis-neath]]",
        "-> battle-llywelyns-campaign-of-1231.html | Llywelyn’s campaign of 1231",
        "-> person-llywelyn-fawr.html | Llywelyn the Great",
        "-> place-margam.html | Margam Abbey",
        "## The Attack of 1258",
        "The castle was rebuilt, and the Welsh came again. In 1258, the year in which the princes of Wales did homage to Llywelyn ap Gruffudd and he took the title Prince of Wales, the men of the hills struck at Neath once more.[[cite:g05-dwb-llew2]] On 6 September, Clark wrote, ‘the Welsh attacked Neath with 800 mail-clad horsemen, and 7,000 footmen. They failed to take the castle, but burned the town up to the gates.’[[cite:cb09-clark-morgan-b]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## A Welsh Country Around the Castle",
        "Even under a Norman lord, the land around Neath stayed Welsh. The earliest surviving inquisition of the lordship of Glamorgan was probably taken in 1262, when Earl Gilbert de Clare came into his inheritance. At Cardiff the jurors were all English, and at Llantrisant all Welsh. ‘At Neath’, Clark wrote, ‘only three of the twelve are English. This shows how largely the Welsh element prevailed, and how completely the Welsh were trusted with the ordinary duties of free-tenants.’[[cite:cb09-clark-morgan-a]]",
        "## The Gatehouse",
        "The gatehouse that still stands belongs to these years of rebuilding. Clark wrote that the troubled reign of Henry III was a great age of castle building in Wales, when many strong places in Glamorgan were renewed, ‘and to that reign or that of Edward I are due the fine gateways at Neath and Llanblethian’.[[cite:cb09-clark-morgan-a]] Its two round towers face the town, as they did when they guarded the lord’s men from the Welsh of the hills.",
        "Edward I knew Neath. After his war in North Wales he came to South Wales and gave Abbot Adam of Neath a very beautiful baudekin, a cloth of rich silk.[[cite:cb09-clark-morgan-b]] The keeping of the castle was an office the kings gave with care. Lewis listed its keepers: Walter de Hakelute, named by Edward I in 1296; John de Everdon and Ingelram de Berenger under Edward II; Hugh Hacluit in 1330 under Edward III; and Richard Willoughby under Richard III.[[cite:cb09-lewis-neath]]",
        "## Despenser and the King in Flight",
        "Under Edward II the lordship of Glamorgan belonged to the king’s favourite, the younger Hugh Despenser, and through him Neath received a new charter.[[cite:cb09-lewis-neath]] In the autumn of 1326, when Queen Isabella and Roger Mortimer rose against the king, Edward II fled into Wales with Despenser. His letters show him at Cardiff, at Caerphilly and at Margam, and then at Neath from 5 to 10 November. The abbot of Neath was one of those he sent to treat with the queen.[[cite:cp-cpr-1326]] Lewis wrote that the abbey gave shelter to Edward of Caernarfon in those last days of his freedom.[[cite:cb09-lewis-neath]]",
        "-> event-the-capture-of-edward-ii-in-wales.html | The capture of Edward II in Wales",
        "## The Constable of the Castle",
        "Long after its walls had lost their use, the castle kept its place in the life of the town. In Lewis’s time the corporation of Neath still had a constable of the castle, named by the lord of the borough. Every 9 November the constable chose the portreeve from three aldermen named by their fellows, and until 1816 he held a court baron for small debts.[[cite:cb09-lewis-neath]] The keeping of Neath Castle, with the lordship of the borough, then belonged to Henry Grant of the Gnoll, the great house above the town.[[cite:cb09-lewis-neath]]",
        "Around the old castle Neath grew into a busy place of coal and iron. Lewis wrote that some 100,000 tons of coal a year came down the Neath canal for shipping, and that the ironworks at Neath Abbey, set up in 1792, made engines for mines in Cornwall and as far away as Mexico.[[cite:cb09-lewis-neath]] Yet in the heart of the town the twin towers of the gatehouse still stand, where Morgan ap Caradog’s men pressed the siege of 1185, and where Llywelyn the Great and Morgan Gam took the castle in 1231.",
        "## More to Read",
        "-> town-neath.html | Neath",
        "-> place-neathabbey.html | Neath Abbey",
        "-> place-loughor-castle.html | Loughor Castle, at the next river crossing to the west",
    ],
    cy=[
        "Yng nghanol tref Castell-nedd, yn agos at yr afon, saif dau dŵr crwn ochr yn ochr. Porthdy Castell-nedd ydynt, a hwy yw’r rhan fwyaf o’r hyn sy’n weddill ohono.[[cite:cb09-lewis-neath,cb09-clark-morgan-a]] Galwodd G. T. Clark, hanesydd cestyll Morgannwg, Gastell-nedd yn ‘y castell mwyaf agored yn yr holl sir’.[[cite:cb09-clark-mma-neath]] Safai ar ymyl orllewinol arglwyddiaeth Normanaidd Morgannwg, yn wynebu Gŵyr ac arglwyddi Cymreig y bryniau, a thalodd am y safle hwnnw. Gwarchaewyd arno yn 1185, fe’i cipiwyd a’i chwalu gan Lywelyn Fawr yn 1231, ac ymosodwyd arno eto yn 1258. Mae tref Castell-nedd yn cymryd ei henw Cymraeg o’r castell hwn ar afon Nedd.[[cite:cb09-lewis-neath]]",
        "|| Saif | Ar lan ddwyreiniol afon Nedd, yn y dref[[cite:cb09-lewis-neath]]",
        "|| Sefydlwyd | Gan Richard de Granville, yn gynnar yn y 1100au[[cite:cb09-lloyd-neath,cb09-clark-mma-neath]]",
        "|| Cipiwyd | Gan Lywelyn Fawr a Morgan Gam, Mehefin 1231[[cite:cb09-lloyd-1231]]",
        "|| Porthdy | O deyrnasiad Harri III neu Edward I[[cite:cb09-clark-morgan-a]]",
        "|| Enw Cymraeg | Castell-nedd, y castell ar Nedd[[cite:cb09-lewis-neath]]",
        "## Nidum",
        "Ymhell cyn y castell roedd caer Rufeinig yma. Ysgrifennodd Lewis yn 1849 fod pob hynafiaethydd yn cytuno mai Castell-nedd oedd Nidum y Rhufeiniaid, a enwir yn Nheithlyfr Antoninus ar y ffordd rhwng Leucarum, yng Nghasllwchwr, a Bovium. O’r afon, Nedd, y daeth yr enw. Nid oedd neb eto wedi cael muriau’r gaer; tybiai rhai ei bod dan y fynwent fawr, a chafwyd dau ddarn arian Rhufeinig a chameo yng ngardd y rheithordy gerllaw.[[cite:cb09-lewis-neath]] Rhedai’r hen ffordd, Rufeinig mae’n debyg, o Gaerdydd heibio i’r Bont-faen i Gastell-nedd.[[cite:cb09-clark-morgan-a]]",
        "Safai Castell-nedd ar ymyl orllewinol Morgannwg. Ysgrifennodd Clark fod yr enw Gwlad Morgan yn cael ei briodoli i Forgan Hen, a reolai’r tir ar hyd yr arfordir yng nghanol y ddegfed ganrif, ac y dywedid bod yr hen Forgannwg yn ymestyn o bont Caerloyw hyd nant Crymlyn ger Castell-nedd.[[cite:cb09-clark-morgan-a]]",
        "-> person-morgan-hen.html | Morgan Hen, brenin Morgannwg",
        "## Iestyn a’r Granvilles",
        "Cofnododd Lewis y dywedid i’r castell berthyn i Iestyn ap Gwrgant, brenin olaf Morgannwg, ac iddo ef ei godi gyntaf.[[cite:cb09-lewis-neath]] Yr hyn sy’n sicr yw, wedi i Robert fitz Hamon gipio iseldir Morgannwg, i’r tir i’r gorllewin o afon Nedd gael ei roi i Richard de Granville, marchog o Ddyfnaint, a gododd ei gastell ar lan yr afon.[[cite:cb09-lloyd-neath]] Ysgrifennodd Clark y dywedid mai brawd fitz Hamon oedd Granville.[[cite:cb09-clark-mma-neath]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "Nid i Norman yr aeth y tir rhwng Nedd ac Afan. Fe’i rhoddwyd, ‘gyda haelioni doeth’ yng ngeiriau J. E. Lloyd, i deulu Iestyn ei hun. Daeth ei fab Caradog yn arglwydd Rhwng Nedd ac Afan, y cyntaf o linach Gymreig a ddaliodd y wlad honno, gyda’i chastell a’i bwrdeistref yn Aberafan, am genedlaethau.[[cite:cb09-lloyd-neath]] Felly safai Castell-nedd ar ffin o fewn ffin, ag arglwyddi Cymreig ar lan bellaf ei afon ei hun.",
        "Rhoddodd Richard de Granville a’i wraig Constance gapel eu castell, gyda thiroedd eang, i fynachod Savigny yn Normandi i sefydlu mynachlog ger Castell-nedd. Mae Clark yn dyddio’r abaty i tua 1129, a Lloyd yn rhoi ei siarter yn 1130.[[cite:cb09-lewis-neath,cb09-clark-morgan-a,cb09-lloyd-neath]] Daeth Abaty Nedd, filltir o’r dref, yn un o dai mawr Cymru. Ganrifoedd wedyn galwodd John Leland ef ‘yr abaty tecaf yng Nghymru gyfan’.[[cite:cb09-gerald-neath]]",
        "Islaw’r castell tyfodd bwrdeistref. Cyfrifodd Clark chwe bwrdeistref yn arglwyddiaeth Morgannwg: Caerdydd, y Bont-faen, Cynffig, Llantrisant, Afan a Chastell-nedd. Daliai Castell-nedd gan de Granville i ddechrau, a daeth yn ddiweddarach trwy gyfnewid i’r prif arglwydd.[[cite:cb09-clark-morgan-a]]",
        "-> place-neathabbey.html | Abaty Nedd",
        "## Gwrthryfel 1136",
        "Pan fu farw Harri I, cododd Cymry’r de. Cofnododd Lewis draddodiad i’r Normaniaid, wrth ymgasglu ger Castell-nedd, gael eu taro gan y Cymry dan feibion Caradog ab Iestyn, arglwyddi’r tir rhwng Tawe ac Afan, a’u gyrru ar ffo gyda cholled fawr, a’r gweddill yn ffoi i gestyll Gŵyr.[[cite:cb09-lewis-neath]] Ysgrifennodd Clark ei bod yn ymddangos i wrthryfel 1136 beri i Richard de Granville roi’r gorau i Gastell-nedd a dychwelyd i’w arglwyddiaeth yn Nyfnaint, gan fod gafael y Cymry ar Ŵyr ‘yn sicr wedi gwneud safle De Granville ar Nedd yn un peryglus iawn’.[[cite:cb09-clark-morgan-a]] Aeth yr arglwyddiaeth i’w benarglwydd, Iarll Caerloyw.",
        "## Gerallt yn Croesi’r Tywod Sugno",
        "Yn 1188 daeth Gerallt Gymro y ffordd hon gyda’r Archesgob Baldwin, yn pregethu’r Groesgad. Rhydiasant Afan ger Margam a mynd ar hyd y traeth ‘dan arweiniad Morgan, mab hynaf Caradog’, tua’r afon Nedd, ‘sydd, oherwydd ei thywod sugno, yr afon fwyaf peryglus ac anhygyrch yn Ne Cymru’.[[cite:cb09-gerald-neath]] Suddodd un o geffylau pwn Gerallt ei hun i’r tywod, a’i lusgo allan gyda’i bac a’i lyfrau wedi’u niweidio. ‘Er bod gennym Forgan, tywysog y wlad honno, yn arweinydd’, ysgrifennodd, ‘ni chyraeddasom yr afon heb berygl mawr.’ Croesasant mewn cwch, gan adael mynachlog Nedd ar y llaw dde.[[cite:cb09-gerald-neath]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Gwarchae 1185",
        "Roedd Morgan ap Caradog eisoes wedi dangos beth y gallai Cymry Morgannwg ei wneud. Wedi marw’r Iarll William o Gaerloyw yn 1183, swyddogion y brenin a reolai’r arglwyddiaeth. Yn 1185 ysgubodd gwrthryfel Cymreig mawr drwy Forgannwg. Llosgwyd trefi Caerdydd a Chynffig, ac yng ngeiriau Lloyd ‘gwarchaewyd mor dynn ar gastell Castell-nedd fel y bu raid anfon llu o farchogion dros y môr i’w achub’.[[cite:cb09-lloyd-1185]] Tybiai Lloyd mai Morgan ap Caradog, arglwydd Rhwng Nedd ac Afan, oedd un o brif symbylwyr y gwrthryfel yn ôl pob tebyg, o weld mor agos y daeth Castell-nedd at syrthio.[[cite:cb09-lloyd-1185]] Ysgrifennodd Clark i’r Normaniaid a ddaeth i’r adwy yrru’r ymosodwyr ymaith a llosgi eu peiriannau rhyfel, a chofnododd Lewis i’r dref gael ei llosgi’r flwyddyn honno.[[cite:cb09-clark-morgan-b,cb09-lewis-neath]]",
        "## Llywelyn Fawr a Morgan Gam, 1231",
        "Daeth cwymp mwyaf y castell yn 1231. Y flwyddyn honno trawodd Llywelyn ab Iorwerth, tywysog Gwynedd, ar hyd y Mers i gyd. Llosgodd Drefaldwyn, Maesyfed, y Gelli ac Aberhonddu, ymosod ar Gaerllion, ac yna ‘croesodd y mynyddoedd i Gastell-nedd, gan godi ar y ffordd dreth o drigain marc ar gwfaint ofnus Margam’.[[cite:cb09-lloyd-1231]] Ni ddaeth ar ei ben ei hun. Marchogodd tywysogion Cymreig Morgannwg gydag ef: Rhys ap Gruffudd, Hywel ap Maredudd a Morgan Gam, arglwydd Afan, mab Morgan ap Caradog.[[cite:cb09-lloyd-1231]]",
        "Mae Clark yn adrodd yr hyn a ddilynodd: gwarchaeodd Llywelyn ‘ar y castell, a ildiwyd tua 29 Mehefin. Gyda chymorth Morgan Gam o Afan, llosgodd y dref, gwastatáu’r castell, a gwasgu 60 marc o Fargam.’[[cite:cb09-clark-morgan-b]] Dywed Lloyd iddo, ar ddiwedd Mehefin, gyda chymorth y tywysogion, ‘gipio castell Castell-nedd a’i chwalu i’r llawr, llwyddiant a ddilynwyd yn fuan gan gipio Cydweli’.[[cite:cb09-lloyd-1231]] Cofnododd Lewis hefyd i Forgan Gam a Llywelyn gipio’r dref yn 1231.[[cite:cb09-lewis-neath]]",
        "-> battle-llywelyns-campaign-of-1231.html | Ymgyrch Llywelyn yn 1231",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> place-margam.html | Abaty Margam",
        "## Ymosodiad 1258",
        "Ailgodwyd y castell, a daeth y Cymry eto. Yn 1258, y flwyddyn y talodd tywysogion Cymru wrogaeth i Lywelyn ap Gruffudd ac y cymerodd yntau’r teitl Tywysog Cymru, trawodd gwŷr y bryniau Gastell-nedd unwaith eto.[[cite:g05-dwb-llew2]] Ar 6 Medi, meddai Clark, ‘ymosododd y Cymry ar Gastell-nedd gydag 800 o farchogion mewn llurigau a 7,000 o wŷr traed. Methasant gipio’r castell, ond llosgasant y dref hyd at y pyrth.’[[cite:cb09-clark-morgan-b]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Gwlad Gymreig o Amgylch y Castell",
        "Hyd yn oed dan arglwydd Normanaidd, arhosodd y tir o amgylch Castell-nedd yn Gymreig. Cynhaliwyd yr ymchwiliad cynharaf sydd wedi goroesi i arglwyddiaeth Morgannwg yn 1262 mae’n debyg, pan etifeddodd yr Iarll Gilbert de Clare. Yng Nghaerdydd Saeson i gyd oedd y rheithwyr, ac yn Llantrisant Cymry i gyd. ‘Yng Nghastell-nedd’, ysgrifennodd Clark, ‘dim ond tri o’r deuddeg sy’n Saeson. Dengys hyn mor gryf oedd yr elfen Gymreig, a chymaint yr ymddiriedid i’r Cymry ddyletswyddau arferol tenantiaid rhydd.’[[cite:cb09-clark-morgan-a]]",
        "## Y Porthdy",
        "I’r blynyddoedd ailgodi hyn y perthyn y porthdy sy’n dal i sefyll. Ysgrifennodd Clark fod teyrnasiad cythryblus Harri III yn oes fawr codi cestyll yng Nghymru, pan adnewyddwyd llawer o gaerau Morgannwg, ‘ac i’r deyrnasiad honno neu i un Edward I y perthyn y pyrth hardd yng Nghastell-nedd a Llanfleiddan’.[[cite:cb09-clark-morgan-a]] Mae ei ddau dŵr crwn yn wynebu’r dref, fel pan warchodent wŷr yr arglwydd rhag Cymry’r bryniau.",
        "Roedd Edward I yn adnabod Castell-nedd. Wedi ei ryfel yng Ngogledd Cymru daeth i Dde Cymru a rhoi baudekin hardd iawn, brethyn o sidan cain, i’r Abad Adam o Nedd.[[cite:cb09-clark-morgan-b]] Roedd cadw’r castell yn swydd a roddai’r brenhinoedd yn ofalus. Rhestrodd Lewis ei geidwaid: Walter de Hakelute, a enwyd gan Edward I yn 1296; John de Everdon ac Ingelram de Berenger dan Edward II; Hugh Hacluit yn 1330 dan Edward III; a Richard Willoughby dan Richard III.[[cite:cb09-lewis-neath]]",
        "## Despenser a’r Brenin ar Ffo",
        "Dan Edward II perthynai arglwyddiaeth Morgannwg i ffefryn y brenin, Hugh Despenser yr ieuaf, a thrwyddo ef cafodd Castell-nedd siarter newydd.[[cite:cb09-lewis-neath]] Yn hydref 1326, pan gododd y Frenhines Isabella a Roger Mortimer yn erbyn y brenin, ffodd Edward II i Gymru gyda Despenser. Dengys ei lythyrau ef yng Nghaerdydd, yng Nghaerffili ac ym Margam, ac yna yng Nghastell-nedd o 5 hyd 10 Tachwedd. Roedd abad Nedd yn un o’r rhai a anfonodd i drafod â’r frenhines.[[cite:cp-cpr-1326]] Ysgrifennodd Lewis i’r abaty roi lloches i Edward o Gaernarfon yn nyddiau olaf ei ryddid.[[cite:cb09-lewis-neath]]",
        "-> event-the-capture-of-edward-ii-in-wales.html | Dal Edward II yng Nghymru",
        "## Cwnstabl y Castell",
        "Ymhell wedi i’w furiau golli eu diben, cadwodd y castell ei le ym mywyd y dref. Yn amser Lewis roedd gan gorfforaeth Castell-nedd gwnstabl y castell o hyd, a enwid gan arglwydd y fwrdeistref. Bob 9 Tachwedd dewisai’r cwnstabl y portrif o blith tri henadur a enwid gan eu cyd-henaduriaid, a hyd 1816 cynhaliai lys barwn am fân ddyledion.[[cite:cb09-lewis-neath]] Perthynai gofal Castell-nedd, gydag arglwyddiaeth y fwrdeistref, y pryd hwnnw i Henry Grant o’r Gnoll, y plasty mawr uwchben y dref.[[cite:cb09-lewis-neath]]",
        "O amgylch yr hen gastell tyfodd Castell-nedd yn lle prysur o lo a haearn. Ysgrifennodd Lewis fod tua 100,000 tunnell o lo y flwyddyn yn dod i lawr camlas Nedd i’w allforio, a bod gwaith haearn Abaty Nedd, a sefydlwyd yn 1792, yn gwneud peiriannau i fwyngloddiau yng Nghernyw a chyn belled â Mecsico.[[cite:cb09-lewis-neath]] Eto yng nghalon y dref mae dau dŵr y porthdy yn dal i sefyll, lle gwasgodd gwŷr Morgan ap Caradog warchae 1185, a lle cipiodd Llywelyn Fawr a Morgan Gam y castell yn 1231.",
        "## Rhagor i’w Ddarllen",
        "-> town-neath.html | Castell-nedd",
        "-> place-neathabbey.html | Abaty Nedd",
        "-> place-loughor-castle.html | Castell Casllwchwr, wrth y groesfan nesaf i’r gorllewin",
    ])


PLACES = [
    ("gwydir-castle", "Gwydir Castle", "Castell Gwydir", "tudor", 53.1329, -3.80115, "c. 1500", "castle", "",
     "The Tudor house of the Wynns beneath Carreg y Gwalch by Llanrwst, where Katheryn of Berain lived and Sir John Wynn wrote the History of the Gwydir Family.",
     "Tŷ Tuduraidd y Wyniaid dan Garreg y Gwalch ger Llanrwst, lle bu Catrin o Ferain yn byw ac y lluniodd Syr John Wynn Hanes Teulu Gwydir."),
    ("hawarden-old-castle", "Hawarden Old Castle", "Hen Gastell Penarlâg", "medieval", 53.1809, -3.01985, "c. 1280", "castle", "",
     "The round keep above the Dee marshes, won and thrown down by Llywelyn ap Gruffudd in 1265 and taken by Dafydd ap Gruffudd on Palm Sunday 1282 to begin the last war of the princes.",
     "Y gorthwr crwn uwchben corsydd Dyfrdwy, a enillwyd ac a fwriwyd i lawr gan Lywelyn ap Gruffudd yn 1265 ac a gipiwyd gan Ddafydd ap Gruffudd ar Sul y Blodau 1282 i ddechrau rhyfel olaf y tywysogion."),
    ("loughor-castle", "Loughor Castle", "Castell Casllwchwr", "medieval", 51.66221, -4.07711, "1100s", "castle", "",
     "The castle in the Roman fort of Leucarum above the old ford of the Llwchwr, burned by the sons of Gruffudd ap Rhys and taken by Rhys Ieuanc in 1215.",
     "Y castell yng nghaer Rufeinig Leucarum uwchben hen ryd Llwchwr, a losgwyd gan feibion Gruffudd ap Rhys ac a gipiwyd gan Rys Ieuanc yn 1215."),
    ("neath-castle", "Neath Castle", "Castell Castell-nedd", "medieval", 51.6651, -3.80348, "1100s", "castle", "",
     "The twin-towered gatehouse in the heart of Neath, of the castle besieged in 1185 and razed by Llywelyn the Great and Morgan Gam in 1231.",
     "Porthdy dau dŵr yng nghalon Castell-nedd, o’r castell y gwarchaewyd arno yn 1185 ac a chwalwyd gan Lywelyn Fawr a Morgan Gam yn 1231."),
]

PHOTOS = {
    "gwydir-castle": ("Gwydir_Castle,_viewed_from_the_Dutch_Garden.JPG", "Gwydir Castle seen from the Dutch Garden",
                      "Castell Gwydir o’r Ardd Iseldiraidd", "Hogyn Lleol, CC BY-SA 3.0"),
    "hawarden-old-castle": ("Hawarden Old Castle - geograph.org.uk - 4211413.jpg", "The round keep of Hawarden Old Castle",
                            "Gorthwr crwn Hen Gastell Penarlâg", "Chris Andrews, CC BY-SA 2.0"),
}
# Pictures for Loughor and Neath (fetched by the lead, 1 December 2026)
# Not read by the build: Commons files for the two castles with no picture yet in photo_files.json or gallery_photos.py.
PHOTOS.update({
    "loughor-castle": ("Loughor Castle - geograph.org.uk - 4220314.jpg", "The tower of Loughor Castle above the Llwchwr",
                       "Tŵr Castell Casllwchwr uwchben Llwchwr", "Chris Andrews, CC BY-SA 2.0"),
    "neath-castle": ("Neath Castle Gatehouse - geograph.org.uk - 8322845.jpg", "The twin-towered gatehouse of Neath Castle",
                     "Porthdy dau dŵr Castell-nedd", "Mike Searle, CC BY-SA 2.0"),
})
