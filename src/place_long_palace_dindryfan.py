"""Dindryfan, Dunraven, Southerndown: the ten-minute page for "The Royal Palaces of Wales" (30 November 2026). Same
format as src/place_long.py; the place id is "dindryfan", so the page is place-dindryfan.html.

New sources, prefix ddf- (all opened and read 30 Nov 2026):
  - Samuel Lewis, A Topographical Dictionary of Wales (1849), "Bride's (St.) Major", British History Online: Dyndryvan,
    the residence of Caractacus and Brân ab Llŷr, the triple rampart, the native kings till Iestyn, de Londres, Arnold
    Butler, the Vaughans and Wyndhams, John le Botiler's effigy, the caves.
  - B. H. Malkin, The Scenery, Antiquities and Biography of South Wales (1804), pp. 615-616 (Internet Archive text).
  - The Iolo Manuscripts (1848), in the site library: the kings of Glamorgan (Llŷr, Brân, Caradog and Siluria), the
    Four Principal Courts of Glamorgan (Dunraven the fourth), Glyndŵr and "Dunraven of the Butlers", the note on
    Iolo's MS. History of Dunraven Castle, Brân and the faith, Eurgain daughter of Caradog.
  - R. W. Morgan, The British Kymry (1857), in the site library: Caradoc's residence on the site of Dunraven Castle.
  - Brut Aberpergwm in the Myvyrian Archaiology (the Gwentian chronicle): Dindryfan burned in 1050, broken in 1080.
  - Cadw listing 21787 (walled gardens; history of the house), Parks and Gardens UK (Dunraven Park), Vale of Glamorgan
    Council (Dunraven Bay; Dunraven Walled Gardens), roman-britain.co.uk (Dunraven Hillfort, which follows the Royal
    Commission's record; Coflein itself is blocked from here).
Reused: b3a-tac12-caradog, b3a-tac12-silures (Tacitus, battle_long_3min_a.py); dpf-lloyd-glywysing (the sister page).
House rules (EDITORIAL.md): the tradition is told in its own words and not debunked; kings are kings (Lewis's
"reguli" is given as kings); never "Celts" (the roman-britain.co.uk page uses the word; it is not repeated); the
Vaughan wrecking story told by Lewis, Malkin and the Council is left out (nothing negative about the people of Welsh
history), as are the Gwentian Brut's harsh words about Iestyn."""
from person_long_common import src

LONG, CITES = {}, {}

_LIB = "https://historyofwales.cymru/en/library/"

CITES["ddf-lewis-stbrides"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Bride’s (St.) Major, in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online",
    "The place ‘holds a conspicuous rank in the ancient history of the principality, being distinguished as one of the "
    "earliest known residences of its princes’; Dunraven Castle was built by the late Thomas Wyndham near the site of a "
    "former edifice, ‘anciently the residence of Caractacus, and called by the Britons Dyndryvan, of which the present "
    "name is a modification’; ‘the British hero and his father, Brân ab Llŷr, are both said to have resided here; and the "
    "triple rampart that defended the “palace” on the only side on which it was accessible, and of which the remains are "
    "still visible, is at least as ancient as the time of the Romans’; it continued to be the residence of the native "
    "rulers (reguli) till Iestyn ab Gwrgan, on whose deposition Fitz-Hamon granted it to William de Londres with Ogmore; "
    "de Londres gave the castle and manor to Arnold, his butler, for defending Ogmore Castle, and he was knighted as Sir "
    "Arnold Butler; his descendants held it for many generations till it passed by a daughter to the Vaughans; the last "
    "Vaughan lost his three sons and sold the estate to an ancestor of Thomas Wyndham, whose daughter brought it to "
    "Windham Henry Wyndham-Quin, Earl of Dunraven; in St Bride’s church are an altar-tomb of a crusader and his lady of the "
    "Butler family, a monument to Thomas Wyndham of Dunraven Castle, MP for Glamorgan, and a slab found in 1837 with a "
    "cross-legged knight in chain-armour and the words ‘Johan le Botiler git ici’, of the late thirteenth century; in the "
    "cliffs are sea caves, one like a row of rough columns, another, the Wind Hole, through which the wind rushes up at "
    "certain tides; Southerndown is resorted to for sea-bathing.",
    "Mae’r lle ‘yn dal safle amlwg yn hen hanes y dywysogaeth, gan ei fod yn nodedig fel un o’r preswylfeydd cynharaf y "
    "gwyddys amdanynt i’w thywysogion’; codwyd Castell Dunraven gan y diweddar Thomas Wyndham ger safle hen adeilad, ‘gynt "
    "yn breswylfa Caradog, ac a elwid gan y Brythoniaid yn Dyndryvan, a’r enw presennol yn ffurf arno’; ‘dywedir bod yr "
    "arwr Brythonig a’i dad, Brân ab Llŷr, ill dau wedi byw yma; ac mae’r rhagfur triphlyg a amddiffynnai’r “palas” ar yr "
    "unig ochr y gellid dod ato, ac y gwelir ei olion o hyd, o leiaf mor hen ag amser y Rhufeiniaid’; parhaodd yn breswylfa "
    "i’r rheolwyr brodorol (reguli) hyd Iestyn ab Gwrgan, ac wedi ei ddiorseddu rhoddodd Fitz-Hamon hi i William de Londres "
    "gydag Ogwr; rhoddodd de Londres y castell a’r faenor i Arnold, ei fwtler, am amddiffyn Castell Ogwr, a chafodd ei "
    "urddo’n Syr Arnold Butler; daliodd ei ddisgynyddion hi am genedlaethau lawer nes iddi fynd drwy ferch i’r Fychaniaid; "
    "collodd y Fychan olaf ei dri mab a gwerthodd yr ystad i un o hynafiaid Thomas Wyndham, a’i ferch a’i dug i Windham Henry "
    "Wyndham-Quin, Iarll Dunraven; yn eglwys Saint-y-brid mae beddrod croesgadwr a’i wraig o deulu Butler, cofeb i Thomas "
    "Wyndham o Gastell Dunraven, AS dros Forgannwg, a maen a gafwyd yn 1837 â marchog croesgoes mewn arfwisg gadwyn a’r "
    "geiriau ‘Johan le Botiler git ici’, o ddiwedd y drydedd ganrif ar ddeg; yn y clogwyni mae ogofâu môr, un fel rhes o "
    "golofnau garw, un arall, y Wind Hole, y rhuthra’r gwynt i fyny drwyddi ar adegau o’r llanw; âi pobl i Southerndown i "
    "ymdrochi yn y môr.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp125-130")

CITES["ddf-malkin"] = src(
    "Malkin, 1804", "Malkin, 1804",
    "The Scenery, Antiquities, and Biography, of South Wales, pp. 615–616 (Dunraven)",
    "Benjamin Heath Malkin, London, 1804; Internet Archive", "Benjamin Heath Malkin, Llundain, 1804; Internet Archive",
    "Dunraven is the seat of Thomas Wyndham, who represents the county in Parliament; ‘the ancient name of this place "
    "signifies the triangular fortress’, and traces of an entrenchment in this form are still visible; Dunraven is a later "
    "corruption of the old spelling; Caradoc of Llancarvan says that in the year 1050 the Saxons came over the Severn Sea "
    "from Somerset and burned the castle of Dunraven, with another nearby, in breach of the peace between the princes of "
    "Glamorgan and the Saxon kings or earls; Arnold, William de London’s butler, defended Ogmore Castle against the Welsh "
    "and was rewarded with the castle and manor of Dunraven, where his posterity, surnamed Butler, continued for many "
    "generations until it came by marriage to a family of Vaughans; the owner has nearly completed a large and handsome "
    "Gothic mansion, ‘one of the best houses in the county’, on the top of a cliff one hundred feet high, with the most "
    "picturesque coast; there are curious caves to the west, one a rude piazza worn through a stack of rocks, another a "
    "cavern seventy-seven yards deep with vents on the cliff top.",
    "Dunraven yw cartref Thomas Wyndham, sy’n cynrychioli’r sir yn y Senedd; ‘mae hen enw’r lle hwn yn golygu’r gaer "
    "drionglog’, ac mae olion gwrthglawdd o’r ffurf hon i’w gweld o hyd; ffurf lwgr ddiweddarach ar yr hen sillafiad yw "
    "Dunraven; dywed Caradog o Lancarfan i’r Saeson ddod dros Fôr Hafren o Wlad yr Haf yn y flwyddyn 1050 a llosgi castell "
    "Dunraven, gydag un arall gerllaw, yn groes i’r heddwch rhwng tywysogion Morgannwg a brenhinoedd neu ieirll y Saeson; "
    "amddiffynnodd Arnold, bwtler William de Londres, Gastell Ogwr yn erbyn y Cymry a chafodd gastell a maenor Dunraven yn "
    "wobr, lle bu ei ddisgynyddion, o’r cyfenw Butler, am genedlaethau lawer nes iddi ddod drwy briodas i deulu o Fychaniaid; "
    "mae’r perchennog bron â gorffen plasty Gothig mawr a hardd, ‘un o’r tai gorau yn y sir’, ar ben clogwyn can troedfedd o "
    "uchder, gyda’r arfordir mwyaf darluniadwy; mae ogofâu rhyfedd i’r gorllewin, un yn rhodfa arw drwy bentwr o greigiau, "
    "ac un arall yn ogof saith deg saith llath o ddyfnder â thyllau awyr ar ben y clogwyn.",
    url="https://archive.org/details/sceneryantiquiti00malkrich")

CITES["ddf-iolo-kings"] = src(
    "Iolo Manuscripts, 1848", "Llawysgrifau Iolo, 1848",
    "Iolo Manuscripts: the genealogy of Iestyn ap Gwrgan and the kings of Glamorgan, nos. 39–42, with the editor’s notes",
    "Edward Williams (Iolo Morganwg), ed. Taliesin Williams for the Welsh MSS. Society, Llandovery, 1848; in the History of Wales library",
    "Edward Williams (Iolo Morganwg), gol. Taliesin Williams i Gymdeithas y Llawysgrifau Cymreig, Llanymddyfri, 1848; yn llyfrgell History of Wales",
    "39: Llŷr, the son of Baran, expelled the Romans from Deheubarth, united Cornwall to Cambria and went to live there, "
    "‘transferring Siluria, by which name Glamorgan was then called, to Bran, his eldest son’. 40: ‘Bran, the son of Llyr, "
    "was a valiant king’; he left Siluria to his second son, Caradog, and went to Cornwall, where the Armoricans helped him "
    "against the Romans, ‘and he vanquished that power. This Bran became Emperor of Britain’, and Caradog succeeded him. "
    "41: ‘Caradog, (Caractacus,) the son of Bran, was a very puissant king’, who, when the rule of Britain came to him, "
    "gave Siluria to his son Cyllin. 42: in Cyllin’s time many were converted through the saints of Eurgain’s "
    "congregation. The editor’s note on Llanilid, a retreat of ‘the Silurian princes’, says its old name Caer-Geri is the "
    "one ‘Edward Williams adopts in his MS. History of Dunraven Castle’, and names a nearby farm Tre-Fran, ‘Bran’s residence’.",
    "39: gyrrodd Llŷr fab Baran y Rhufeiniaid o’r Deheubarth, unodd Gernyw â Chymru ac aeth i fyw yno, gan roi Essyllwg, "
    "‘sef fal hynny y gelwid Morganwg bryd hynny’, i’w fab hynaf Brân. 40: ‘Bran ab Llyr a fu frenin gwych’; gadawodd "
    "Essyllwg i’w ail fab Caradog ac aeth i Gernyw, lle y helpodd gwŷr Llydaw ef yn erbyn y Rhufeiniaid, ac ‘a fu ortrechol "
    "ar y Rhufeiniaid’; daeth Brân yn Ymherodr Prydain, a Charadog a’i dilynodd. 41: roedd Caradog fab Brân yn frenin "
    "grymus iawn, a rhoddodd Essyllwg i’w fab Cyllin pan ddaeth llywodraeth Prydain iddo. 42: yn amser Cyllin trowyd "
    "llawer drwy saint côr Eurgain. Dywed nodyn y golygydd ar Lanilid, encil ‘tywysogion Essyllwg’, mai ei hen enw Caer-Geri "
    "yw’r un ‘a ddefnyddia Edward Williams yn ei Hanes llawysgrif Castell Dunraven’, ac mae’n enwi fferm gerllaw, Tre-Fran, "
    "‘preswylfa Brân’.",
    url=_LIB + "iolo-manuscripts-1")

CITES["ddf-iolo-courts"] = src(
    "Iolo Manuscripts, 1848", "Llawysgrifau Iolo, 1848",
    "Iolo Manuscripts: ‘The Four Principal Courts of Glamorgan’ (Pedwar Pencyfeistedd Morganwg)",
    "Edward Williams (Iolo Morganwg), ed. Taliesin Williams for the Welsh MSS. Society, Llandovery, 1848; in the History of Wales library",
    "Edward Williams (Iolo Morganwg), gol. Taliesin Williams i Gymdeithas y Llawysgrifau Cymreig, Llanymddyfri, 1848; yn llyfrgell History of Wales",
    "The four principal courts of Glamorgan: 1. Caerleon upon Usk, in the cantref of Wentloog; 2. Cardiff, where Iestyn "
    "ap Gwrgan built a new castle with strong fortifications; 3. Boverton; 4. ‘The Castle of Dunraven’ (Castell Din "
    "Dryfan), these two in the cantref of Gorwenydd (Gorfynydd). The same text says Pain Turberville married Assar, "
    "heiress of Morgan ap Meurig ap Gruffudd ap Iestyn ap Gwrgan, ‘King of Glamorgan, and Prince of the Seven Cantreds of "
    "Siluria’, a land between Gloucester bridge and the Tywi.",
    "Pedwar pencyfeistedd Morgannwg: 1. Caerllion ar Wysg yng Nghantref Gwaunllwg; 2. Caerdydd, lle y gwnaeth Iestyn ab "
    "Gwrgan gastell a chaerau cedyrn o newydd; 3. Trebefered; 4. Castell Din Dryfan, y ddau hyn yng Nghantref Gorwenydd "
    "(Gorfynydd). Dywed yr un testun i Pain Turberville briodi Assar, aeres Morgan ap Meurig ap Gruffudd ap Iestyn ap Gwrgan, "
    "‘Brenin Morgannwg, a Thywysog Saith Cantref Essyllwg’, gwlad rhwng pont Caerloyw a Thywi.",
    url=_LIB + "iolo-manuscripts-2")

CITES["ddf-iolo-faith"] = src(
    "Iolo Manuscripts, 1848", "Llawysgrifau Iolo, 1848",
    "Iolo Manuscripts: the genealogies of the saints, and the history of Illtud’s college",
    "Edward Williams (Iolo Morganwg), ed. Taliesin Williams for the Welsh MSS. Society, Llandovery, 1848; in the History of Wales library",
    "Edward Williams (Iolo Morganwg), gol. Taliesin Williams i Gymdeithas y Llawysgrifau Cymreig, Llanymddyfri, 1848; yn llyfrgell History of Wales",
    "‘Brân ap Llyr Llediaith a ddug y Ffydd yng Nghrist gyntaf i’r Ynys honn o Rufain, achaws hynny y gelwid Brân "
    "Fendigaid’: Brân brought the faith in Christ to this island from Rome, and is therefore called Brân the Blessed, and "
    "with him came St Ilid, an Israelite, who converted many; Eigen, daughter of Caradog ap Brân, was the first female "
    "saint of the Island of Britain; the emperor gave Illtud property to form a college on the site of the church of St "
    "Eurgen, ‘the daughter of Caractacus king of Morganwg’, who after being carried captive to Rome was converted with his "
    "daughter by St Ilid, who came from Rome with them; Eurgen formed a college of twelve saints.",
    "‘Brân ap Llyr Llediaith a ddug y Ffydd yng Nghrist gyntaf i’r Ynys honn o Rufain, achaws hynny y gelwid Brân "
    "Fendigaid’, a chydag ef daeth Ilid Sant, gŵr o’r Israel, a drodd lawer; Eigen ferch Caradog ap Brân oedd santes gyntaf "
    "Ynys Prydain; rhoddodd yr ymherodr eiddo i Illtud i wneud coleg ar safle eglwys Eurgain Sant, ‘merch Caradog brenin "
    "Morgannwg’, a drowyd gyda’i ferch, wedi ei gludo’n gaeth i Rufain, gan Ilid Sant, a ddaeth o Rufain gyda hwy; gwnaeth "
    "Eurgain gôr o ddeuddeg sant.",
    url=_LIB + "iolo-manuscripts-7")

CITES["ddf-iolo-glyndwr"] = src(
    "Iolo Manuscripts, 1848", "Llawysgrifau Iolo, 1848", "Iolo Manuscripts: Owain Glyndŵr in Glamorgan",
    "Edward Williams (Iolo Morganwg), ed. Taliesin Williams for the Welsh MSS. Society, Llandovery, 1848; in the History of Wales library",
    "Edward Williams (Iolo Morganwg), gol. Taliesin Williams i Gymdeithas y Llawysgrifau Cymreig, Llanymddyfri, 1848; yn llyfrgell History of Wales",
    "‘In the year of Christ, 1400, Owen Glyndwr came to Glamorgan, and won the castle of Cardiff, and many more: he also "
    "demolished the castles of Penlline, Landough, Flemingston, Dunraven of the Butlers’ (‘Dindryfan Bwtler’), Tal-y-van, "
    "Llanblethian, Llanquian, Malefant and Penmark; many of the country people collected round him with one accord.",
    "‘Yn y Flwyddyn oed Crist MCCCC. Daeth Owain Glyn dwr i Forganwg’, ac enillodd Gastell a Thref Caerdydd a llawer "
    "castell arall, a thorrodd gestyll Pen-llin, Llandochau, Trefflemin, ‘Dindryfan Bwtler’, Tal-y-fan, Llanfleiddan, "
    "Llancwyfan, Malffawnt a Phenmarc; a llawer o wŷr y wlad a godasant gydag ef.",
    url=_LIB + "iolo-manuscripts-5")

CITES["ddf-morgan-kymry"] = src(
    "The British Kymry, 1857", "The British Kymry, 1857",
    "The British Kymry, or Britons of Cambria: the third, or Roman era",
    "Richard Williams Morgan, 1857; in the History of Wales library", "Richard Williams Morgan, 1857; yn llyfrgell History of Wales",
    "Caradoc, the son of Bran, son of Llyr, succeeded ‘by the resignation of his father to the princedom of Cambria. His "
    "residence was on the site of the present Dunraven Castle, in the centre of his maternal estates in Siluria.’",
    "Dilynodd Caradog fab Brân fab Llŷr ‘drwy i’w dad ymddiswyddo’ i dywysogaeth Cymru. ‘Roedd ei breswylfa ar safle "
    "Castell Dunraven heddiw, yng nghanol ystadau ei fam yn Essyllwg.’",
    url=_LIB + "british-kymry-roman-1")

CITES["ddf-brut-aberpergwm"] = src(
    "Brut Aberpergwm", "Brut Aberpergwm",
    "Brut y Tywysogion as the wars were (the Aberpergwm copy), in The Myvyrian Archaiology of Wales",
    "Owen Jones, Edward Williams (Iolo Morganwg) and William Owen Pughe, 1801–07 (Denbigh edition, 1870); in the History of Wales library",
    "Owen Jones, Edward Williams (Iolo Morganwg) a William Owen Pughe, 1801–07 (argraffiad Dinbych, 1870); yn llyfrgell History of Wales",
    "Under 1050: while Caradog and Rhys, the two sons of Rhydderch ab Iestyn, fought Gruffudd ap Llywelyn for the rule of "
    "Deheubarth, ‘the Saxons came from Somerset and burned the castles of Caradog ap Rhydderch ab Iestyn, namely Dindryfan "
    "and Trefufered in Morgannwg’, carrying off corn, cattle, sheep and goods, against the peace sworn between the prince "
    "of Morgannwg and the king and earls of the English. Under 1080: the men of Rhys ap Tewdwr broke ‘Castell Denis Powys, "
    "a Chastell Llanilltyd, a Chastell Dindryfan’, the castles of Iestyn ap Gwrgan, after which Iestyn built a strong "
    "castle at Cardiff.",
    "Dan 1050: tra oedd Caradog a Rhys, dau fab Rhydderch ab Iestyn, yn ymladd â Gruffudd ap Llywelyn am lywodraeth "
    "Deheubarth, ‘dyfod a wnaeth y Saeson o Wlad yr Haf a llosgi cestyll Caradawc ab Rhydderch ab Iestyn, sef Dindryfan a "
    "Threfufered ym Morganwg’, gan ddwyn ŷd, gwartheg, defaid a da, yn groes i’r heddwch a dyngwyd rhwng tywysog Morgannwg a "
    "brenin ac ieirll y Saeson. Dan 1080: torrodd gwŷr Rhys ap Tewdwr ‘Gastell Denis Powys, a Chastell Llanilltyd, a "
    "Chastell Dindryfan’, cestyll Iestyn ap Gwrgan, ac wedi hynny cododd Iestyn gastell cadarn yng Nghaerdydd.",
    url=_LIB + "myvyrian-archaiology-aberpergwm-1", lang="cy")

CITES["ddf-cadw-gardens"] = src(
    "Cadw listing 21787", "Rhestru Cadw 21787",
    "Boundary and Dividing Walls to Walled Gardens, Dunraven Park, St Bride’s Major (listed building 21787, Grade II)",
    "Cadw, listed 3 March 1999; British Listed Buildings", "Cadw, rhestrwyd 3 Mawrth 1999; British Listed Buildings",
    "Dunraven Castle, an early nineteenth-century castellated Gothic mansion, stood on a cliff top over the sea; the site "
    "has a long and almost continuous history, starting as an Iron Age hillfort; a Norman castle here was awarded to the "
    "de Londres family of Ogmore, and then to the Butlers; it was probably rebuilt in the fifteenth century as a manor "
    "house, recorded by Leland in the 1530s as ‘the manor place’, and shown in an engraving of about 1776; it passed to "
    "the Vaughans, then to the Wyndhams, and finally to the Earls of Dunraven; it was rebuilt in 1802–6 by Thomas Wyndham "
    "of Clearwell Castle as a hunting seat, to a design drawn up by Mrs Wyndham; remodelled in 1858 by Egbert Moxham for "
    "Caroline Wyndham, and extended by George Devey in 1886–8; demolished in 1962, having been used as a hotel; only the "
    "footings survive; the sea walks were designed by Lord Dunraven in 1840; the garden’s boundary walls are probably of "
    "the sixteenth century; within them are four square gardens in a line, the Victorian kitchen garden, the fruit garden, "
    "the plant hunters’ garden and the Tudor garden.",
    "Plasty Gothig castellog o ddechrau’r bedwaredd ganrif ar bymtheg oedd Castell Dunraven, ar ben clogwyn uwchben y môr; "
    "mae i’r safle hanes hir a bron yn ddi-dor, gan ddechrau fel bryngaer o’r Oes Haearn; rhoddwyd castell Normanaidd yma i "
    "deulu de Londres o Ogwr, ac yna i’r Butleriaid; mae’n debyg iddo gael ei ailgodi yn y bymthegfed ganrif yn faenordy, a "
    "gofnodwyd gan Leland yn y 1530au fel ‘the manor place’, ac a ddangosir mewn engrafiad o tua 1776; aeth i’r Fychaniaid, "
    "yna i’r Wyndhamiaid, ac yn olaf i Ieirll Dunraven; ailgodwyd ef yn 1802–6 gan Thomas Wyndham o Gastell Clearwell yn "
    "blasty hela, i gynllun gan Mrs Wyndham; ail-luniwyd ef yn 1858 gan Egbert Moxham i Caroline Wyndham, a’i estyn gan "
    "George Devey yn 1886–8; dymchwelwyd ef yn 1962, wedi iddo fod yn westy; dim ond y sylfeini sydd ar ôl; cynlluniwyd "
    "llwybrau’r môr gan yr Arglwydd Dunraven yn 1840; mae muriau terfyn yr ardd yn ôl pob tebyg o’r unfed ganrif ar bymtheg; "
    "ynddynt mae pedair gardd sgwâr mewn rhes, gardd lysiau Fictoraidd, yr ardd ffrwythau, gardd yr helwyr planhigion a’r "
    "ardd Duduraidd.",
    url="https://britishlistedbuildings.co.uk/300021787-boundary-and-dividing-walls-to-walled-gardens-st-bride39s-major")

CITES["ddf-pg-park"] = src(
    "Parks and Gardens UK", "Parks and Gardens UK", "Dunraven Park (also known as Dunraven Castle), Vale of Glamorgan",
    "Parks and Gardens UK, drawing on Cadw’s Register of Parks and Gardens in Wales (Glamorgan, 2000)",
    "Parks and Gardens UK, yn seiliedig ar Gofrestr Parciau a Gerddi Cadw yng Nghymru (Morgannwg, 2000)",
    "The site is on the north side of the Trwyn y Witch headland; it had been an Iron Age hillfort, whose outer ramparts "
    "were partly destroyed by the building of a house, the home of the Vaughan and Butler families; around 1803 a "
    "castellated mansion was built for Thomas Wyndham MP, the Wyndhams having owned the site since the seventeenth "
    "century; the house was demolished in 1962; it is thought that some paths on the estate follow the lines of the Iron "
    "Age ramparts; there are remains of a deer park, and a walled garden on the site of one of the sixteenth century, with "
    "an Edwardian summerhouse and a nineteenth-century round tower with an ice-house below and a banqueting room above; "
    "Grade II on the Cadw register; the Dunraven Castle hillfort is scheduled (Gm 350); part of the Glamorgan Heritage Coast.",
    "Mae’r safle ar ochr ogleddol pentir Trwyn y Witch; bu’n fryngaer o’r Oes Haearn, a dinistriwyd ei rhagfuriau allanol yn "
    "rhannol wrth godi tŷ, cartref teuluoedd Fychan a Butler; tua 1803 codwyd plasty castellog i Thomas Wyndham AS, a’r "
    "Wyndhamiaid wedi bod yn berchen ar y safle ers yr ail ganrif ar bymtheg; dymchwelwyd y tŷ yn 1962; credir bod rhai o "
    "lwybrau’r ystad yn dilyn llinellau rhagfuriau’r Oes Haearn; mae olion parc ceirw, a gardd furiog ar safle un o’r unfed "
    "ganrif ar bymtheg, gyda thŷ haf Edwardaidd a thŵr crwn o’r bedwaredd ganrif ar bymtheg â thŷ iâ oddi tano ac ystafell "
    "wledda uwchben; Gradd II ar gofrestr Cadw; mae bryngaer Castell Dunraven yn heneb gofrestredig (Gm 350); rhan o Arfordir "
    "Treftadaeth Morgannwg.",
    url="https://www.parksandgardens.org/places/dunraven-park")

CITES["ddf-vale-bay"] = src(
    "Vale of Glamorgan Council", "Cyngor Bro Morgannwg", "Dunraven Bay (Glamorgan Heritage Coast)",
    "Vale of Glamorgan Council", "Cyngor Bro Morgannwg",
    "Dunraven Bay, often called Southerndown beach after the nearby village, is a place to hunt fossils, with some of the "
    "best rock pools along the coast and a sandy beach; visitors can see the walled gardens and the Dunraven Castle ruins "
    "and look across to Temple Bay, with waterfalls from the cliff tops; people have lived at Dunraven since the Iron Age, "
    "when the cliff-top site is thought to have been a trading post; the later house became a convalescent hospital during "
    "the two World Wars and was demolished in the 1960s; look out for the rare chough, with red bill and legs; the Wales "
    "Coast Path runs by.",
    "Mae Bae Dunraven, a elwir yn aml yn draeth Southerndown ar ôl y pentref gerllaw, yn lle i chwilio am ffosilau, gyda "
    "rhai o’r pyllau glan môr gorau ar yr arfordir a thraeth tywodlyd; gall ymwelwyr weld y gerddi muriog ac adfeilion "
    "Castell Dunraven ac edrych draw at Fae Temple, gyda rhaeadrau o ben y clogwyni; bu pobl yn byw yn Dunraven ers yr Oes "
    "Haearn, pan gredir bod y safle ar ben y clogwyn yn fan masnachu; daeth y tŷ diweddarach yn ysbyty ymadfer yn ystod y "
    "ddau Ryfel Byd ac fe’i dymchwelwyd yn y 1960au; chwiliwch am y frân goesgoch brin, â’i phig a’i choesau coch; mae "
    "Llwybr Arfordir Cymru’n mynd heibio.",
    url="https://www.valeofglamorgan.gov.uk/en/enjoying/Coast-and-Countryside/Heritage-Coast/Dunraven-Bay.aspx")

CITES["ddf-vale-garden"] = src(
    "Vale of Glamorgan Council", "Cyngor Bro Morgannwg", "Dunraven Walled Gardens, Southerndown",
    "Vale of Glamorgan Council", "Cyngor Bro Morgannwg",
    "Thanks to a £99,000 project the walled garden at Southerndown was restored, the repair work carried out between July "
    "and November 2013; it was formally opened by Lady Dunraven and Lady Ana of the Dunraven Estate on 22 November 2013; "
    "the walls are listed and the gardens are Grade II on Cadw’s register of historic parks and gardens.",
    "Diolch i brosiect £99,000 adferwyd yr ardd furiog yn Southerndown, a gwnaed y gwaith atgyweirio rhwng Gorffennaf a "
    "Thachwedd 2013; fe’i hagorwyd yn ffurfiol gan Lady Dunraven a Lady Ana o Ystad Dunraven ar 22 Tachwedd 2013; mae’r "
    "muriau’n rhestredig ac mae’r gerddi’n Radd II ar gofrestr parciau a gerddi hanesyddol Cadw.",
    url="https://www.valeofglamorgan.gov.uk/en/enjoying/Parks-and-Gardens/Dunraven-Walled-Gardens.aspx")

CITES["ddf-coflein-fort"] = src(
    "Coflein, Dunraven Hillfort", "Coflein, Bryngaer Dunraven", "Dunraven Hillfort (NPRN 300161)",
    "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein", "Comisiwn Brenhinol Henebion Cymru, Coflein",
    "An irregular headland about 400 m east to west by 100 to 300 m, rising 60 m above the sea, cut off by a steep cwm on the "
    "north-east; double banks and ditches guard the landward side, hidden on the south-east by Dunraven Castle and curving "
    "to the cliff on the north-west, where there is another bank; at least 21 possible round house sites, about 6 m across, "
    "inside; later used for rabbit warrens and a park and gardens.",
    "Pentir afreolaidd tua 400 m o’r dwyrain i’r gorllewin wrth 100 i 300 m, yn codi 60 m uwchben y môr, wedi’i dorri i ffwrdd "
    "gan gwm serth ar y gogledd-ddwyrain; mae cloddiau a ffosydd dwbl yn gwarchod ochr y tir, o’r golwg ar y de-ddwyrain dan "
    "Gastell Dunraven ac yn crymu at y clogwyn ar y gogledd-orllewin, lle mae clawdd arall; o leiaf 21 o safleoedd tai crwn "
    "posibl, tua 6 m ar draws, y tu mewn; fe’i defnyddiwyd wedyn yn gwningaroedd ac yn barc a gerddi.",
    url="https://coflein.gov.uk/en/site/300161/")

CITES["ddf-rb-fort"] = src(
    "Roman Britain: Dunraven Hillfort", "Roman Britain: Bryngaer Dunraven", "Dunraven Hillfort",
    "roman-britain.co.uk, following the Royal Commission’s record of the site", "roman-britain.co.uk, yn dilyn cofnod y Comisiwn Brenhinol",
    "A promontory fort at Trwyn y Witch, the Witch’s Nose, on the southern side of Dunraven Bay; cliffs guard it to the west "
    "and steep slopes to the south; on the north two banks with ditches, nearly 12 m from ditch bottom to bank top, curve "
    "round from the cliff, where the first entrance was probably lost to erosion, and a third bank there defined the "
    "entrance; a small enclosure just outside is thought to be an annexe; inside are three groups of shallow hollows that "
    "may be house sites; the only known digging was by Iolo Morganwg, who cut a section through one of the banks; a "
    "geophysical survey for the Glamorgan-Gwent Archaeological Trust in the 1990s found more possible huts and defences; "
    "much of the east side was landscaped for two later mansions; other promontory forts on the coast are Cwm Bach, Nash "
    "Point and the Bulwarks at Porthkerry.",
    "Caer bentir ar Drwyn y Witch, ar ochr ddeheuol Bae Dunraven; gwarchodir hi gan glogwyni i’r gorllewin a llethrau serth "
    "i’r de; ar y gogledd mae dau glawdd â ffosydd, bron i 12 m o waelod y ffos i ben y clawdd, yn crymu o’r clogwyn, lle "
    "collwyd y fynedfa gyntaf i erydiad yn ôl pob tebyg, a thrydydd clawdd yno’n diffinio’r fynedfa; credir bod clostir "
    "bach y tu allan yn atodiad; y tu mewn mae tri grŵp o bantiau bas a all fod yn safleoedd tai; yr unig gloddio y gwyddys "
    "amdano oedd gan Iolo Morganwg, a dorrodd drwy un o’r cloddiau; cafodd arolwg geoffisegol i Ymddiriedolaeth Archaeolegol "
    "Morgannwg-Gwent yn y 1990au ragor o gytiau ac amddiffynfeydd posibl; tirluniwyd llawer o’r ochr ddwyreiniol ar gyfer "
    "dau blasty diweddarach; caerau pentir eraill ar yr arfordir yw Cwm Bach, Trwyn yr As a’r Bulwarks ym Mhorthceri.",
    url="https://www.roman-britain.co.uk/places/dunraven-hillfort")

LONG["dindryfan"] = dict(
    en=[
        "On the Glamorgan coast near Southerndown, where Dunraven Bay opens to the Severn Sea, a high headland called Trwyn y "
        "Witch carries the banks of an Iron Age fort. Its old name is Dindryfan, and Welsh tradition holds that this was one "
        "of the first royal seats of Wales: the court of Brân the Blessed and of his son Caradog, Caratacus, the king who "
        "fought Rome. Later it was one of the four chief courts of the kings of Morgannwg, then a Norman castle, a manor of the "
        "Butlers and Vaughans, and at last the great house of Dunraven Castle.[[cite:ddf-lewis-stbrides,ddf-iolo-courts,ddf-coflein-fort]]",
        "|| Where | Trwyn y Witch, the south side of Dunraven Bay, Southerndown, Vale of Glamorgan[[cite:ddf-coflein-fort,ddf-pg-park]]",
        "|| The fort | Iron Age promontory fort with double banks and ditches on the landward side[[cite:ddf-coflein-fort,ddf-pg-park]]",
        "|| Tradition | The court of Brân ab Llŷr and of Caradog (Caratacus)[[cite:ddf-lewis-stbrides,ddf-morgan-kymry]]",
        "|| Later | Castle of Iestyn ap Gwrgan; the Butlers, Vaughans and Wyndhams; Dunraven Castle, 1802–06, taken down 1962[[cite:ddf-brut-aberpergwm,ddf-cadw-gardens]]",
        "## The Headland of Trwyn y Witch",
        "Trwyn y Witch, the Witch’s Nose, is the headland that closes Dunraven Bay on the south. The sea guards it on two sides: "
        "sheer cliffs fall to the west, and steep slopes to the south. Only on the north, where the headland joins the land, "
        "did its builders need to dig, and there two great banks with their ditches still curve round from the cliff edge, "
        "nearly 12 metres from the bottom of the ditch to the top of the bank. A third bank near the cliff marked the "
        "entrance, which the sea has since taken, and a small enclosure just outside may have been an annexe.[[cite:ddf-rb-fort]]",
        "Inside the banks there are three groups of shallow hollows that may be the places where round houses stood, and a "
        "survey made with instruments for the Glamorgan-Gwent Archaeological Trust in the 1990s found signs of more huts and "
        "defences.[[cite:ddf-rb-fort]] Cadw protects the Dunraven Castle hillfort as a scheduled monument.[[cite:ddf-pg-park]] It "
        "is one of a chain of promontory forts along this coast, with Cwm Bach near Wick, Nash Point and the Bulwarks at "
        "Porthkerry.[[cite:ddf-rb-fort]] The Vale of Glamorgan Council tells visitors that people have lived here since the "
        "Iron Age, and that the cliff-top fort is thought to have been a trading post on the sea roads.[[cite:ddf-vale-bay]]",
        "Benjamin Malkin, who came here in 1803, stood on the cliff a hundred feet above the sea and thought the coast the most "
        "picturesque he knew, with a great swell of sea broken into surf on the rocks below.[[cite:ddf-malkin]] On a clear day "
        "the whole of the Severn Sea lies open from the headland, and it is easy to see why a king would choose it.",
        "## The Name Dindryfan",
        "The English name Dunraven grew out of an older one in Cymraeg (Welsh). Samuel Lewis, writing in 1849, says the old "
        "house stood on the site of a place ‘called by the Britons Dyndryvan, of which the present name is a "
        "modification’.[[cite:ddf-lewis-stbrides]] Malkin, half a century before, wrote that ‘the ancient name of this place "
        "signifies the triangular fortress’, and that traces of an entrenchment of that shape could still be seen; Dunraven, he "
        "said, was a corruption of later ages from the old spelling.[[cite:ddf-malkin]] The Welsh chronicles and the Iolo "
        "Manuscripts call it Dindryfan and Din Dryfan, the din or fortress of Dryfan.[[cite:ddf-brut-aberpergwm,ddf-iolo-courts]]",
        "## The Court of Brân and Caradog",
        "The tradition of the place is old and proud, and Lewis tells it plainly. St Bride’s Major, he wrote, ‘holds a "
        "conspicuous rank in the ancient history of the principality, being distinguished as one of the earliest known "
        "residences of its princes’. The old house at Dunraven stood near the site of a building that was ‘anciently the "
        "residence of Caractacus’. ‘The British hero and his father, Brân ab Llŷr, are both said to have resided here; and the "
        "triple rampart that defended the “palace” on the only side on which it was accessible, and of which the remains are "
        "still visible, is at least as ancient as the time of the Romans.’[[cite:ddf-lewis-stbrides]]",
        "The Iolo Manuscripts, the papers of Iolo Morganwg published by his son in 1848, give the kings of this land in order. "
        "Llŷr, they say, drove the Romans from Deheubarth and went to live in Cornwall, ‘transferring Siluria, by which name "
        "Glamorgan was then called, to Bran, his eldest son’. ‘Bran, the son of Llyr, was a valiant king,’ who fought the "
        "Romans and became Emperor of Britain, and he left Siluria to his son Caradog. ‘Caradog, (Caractacus,) the son of Bran, "
        "was a very puissant king,’ and when the rule of all Britain came to him he gave Siluria to his own son "
        "Cyllin.[[cite:ddf-iolo-kings]] So Welsh tradition makes the land of the Silures, Glamorgan, the home kingdom of Brân "
        "and Caradog.",
        "Richard Williams Morgan, in The British Kymry of 1857, puts the court in its place. Caradog son of Brân son of Llŷr, he "
        "wrote, succeeded his father, and ‘his residence was on the site of the present Dunraven Castle, in the centre of his "
        "maternal estates in Siluria’.[[cite:ddf-morgan-kymry]] Iolo Morganwg himself wrote a history of Dunraven Castle, which "
        "his son mentions in the notes to the manuscripts, and Iolo is the only person known to have dug into the fort: he cut "
        "a section through one of its banks.[[cite:ddf-iolo-kings,ddf-rb-fort]]",
        "-> person-bran-fendigaid.html | Brân the Blessed, king of the Island of the Mighty",
        "## Caradog and the Silures",
        "What Rome wrote about Caradog fits this coast well. The Roman historian Tacitus, about AD 116, tells how the Silures "
        "were ‘full of confidence in the might of Caractacus, who by many an indecisive and many a successful battle had "
        "raised himself far above all the other generals of the Britons’.[[cite:b3a-tac12-caradog]] After his last battle, "
        "when he had been taken, the Silures fought on ‘out of compassion for so great a king’, and ‘conspicuous above all in "
        "stubborn resistance were the Silures’.[[cite:b3a-tac12-silures]]",
        "The Silures were the Britons of south-east Wales, and the Vale of Glamorgan was the heart of their country. A king "
        "who led them would need halls in their land, and a sea fort on the coast of the Severn Sea, looking across to the "
        "Roman shore, is just the kind of place where Welsh tradition would remember him.[[cite:ddf-iolo-kings,b3a-tac12-caradog]]",
        "-> person-caratacus.html | Caratacus, the king who fought Rome",
        "## Brân the Blessed and the Faith",
        "The Iolo Manuscripts remember Brân for more than war. ‘Brân ap Llyr Llediaith a ddug y Ffydd yng Nghrist gyntaf i’r "
        "Ynys honn o Rufain, achaws hynny y gelwid Brân Fendigaid’: Brân son of Llŷr Llediaith first brought the faith in "
        "Christ to this island from Rome, and that is why he was called Brân the Blessed. With him came St Ilid, a man of "
        "Israel, who turned many to the faith.[[cite:ddf-iolo-faith]]",
        "The same papers tie the family to the coast just east of Dunraven. Eigen, or Eurgain, the daughter of Caradog, was "
        "the first woman saint of the Island of Britain, and the college of Illtud at Llanilltud Fawr was founded, they say, "
        "on the site of the church of St Eurgain, ‘the daughter of Caractacus king of Morganwg’, who had come back from Rome "
        "with her father and formed a college of twelve saints.[[cite:ddf-iolo-faith]] In the tradition of Glamorgan, then, "
        "the court at Dindryfan and the school of Llanilltud, a few miles along the shore, belong to one story.",
        "## One of the Four Courts of Morgannwg",
        "The court did not end with the Romans. Lewis wrote that after the fall of Caradog ‘it continued to be the residence "
        "of the native’ kings until the time of Iestyn ap Gwrgan, the last king of Morgannwg.[[cite:ddf-lewis-stbrides]] The "
        "Iolo Manuscripts list ‘The Four Principal Courts of Glamorgan’: Caerleon upon Usk, Cardiff, Boverton, and fourth, "
        "‘The Castle of Dunraven’, Castell Din Dryfan, the last two in the cantref of Gorwenydd, that is Gorfynydd.[[cite:ddf-iolo-courts]]",
        "Gorfynydd ran along the coast from the mouth of the Tawe to the mouth of the Thaw, a land of fertile bro by the sea, "
        "with the old churches of Margam and Llanilltud Fawr.[[cite:dpf-lloyd-glywysing]] It was one of the seven cantrefs of "
        "Morgannwg, the kingdom that took its name from Morgan Mwynfawr about AD 730, and the same papers call Iestyn’s family "
        "‘Kings of Glamorgan, and Princes of the Seven Cantreds of Siluria’.[[cite:dpf-lloyd-glywysing,ddf-iolo-courts]]",
        "## Burned in 1050, Broken in 1080",
        "The Welsh chronicle of Glamorgan kept in the Aberpergwm book names Dindryfan twice. Under the year 1050 it tells how "
        "Caradog and Rhys, the sons of Rhydderch ab Iestyn, led the men of Morgannwg and Gwent against Gruffudd ap Llywelyn, "
        "and how, while they were away at war, the Saxons came over from Somerset and burned ‘the castles of Caradog ap "
        "Rhydderch, namely Dindryfan and Trefufered in Morgannwg’, carrying off corn, cattle and sheep, against the peace that "
        "had been sworn between the prince of Morgannwg and the English.[[cite:ddf-brut-aberpergwm]] Malkin read the same "
        "entry in the old chronicle that bore the name of Caradog of Llancarfan.[[cite:ddf-malkin]]",
        "Under 1080 the chronicle names it again, among the castles of Iestyn ap Gwrgan, when the men of Rhys ap Tewdwr broke "
        "‘Castell Denis Powys, a Chastell Llanilltyd, a Chastell Dindryfan’. After that, it says, Iestyn built a strong castle "
        "at Cardiff.[[cite:ddf-brut-aberpergwm]] So in the Welsh record of Glamorgan Dindryfan was a royal stronghold of the "
        "house of Morgannwg in the very last years before the Normans came.",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "## The Normans and the Butlers",
        "When Robert Fitzhamon took Glamorgan from Iestyn ap Gwrgan, Lewis wrote, he granted Dunraven with the lordship and "
        "castle of Ogmore to William de Londres.[[cite:ddf-lewis-stbrides]] Cadw’s record agrees that a Norman castle here was "
        "given to the de Londres family of Ogmore, and then to the Butlers.[[cite:ddf-cadw-gardens]] The story of the Butlers "
        "is told by Lewis and Malkin alike. While William de Londres was away, the Welsh of Glamorgan besieged Ogmore Castle, "
        "and his butler, Arnold, held it so well that they had to give up and go. When his lord came home he gave Arnold the "
        "castle and manor of Dunraven, and Arnold was knighted, taking from his office the name of Sir Arnold Butler.[[cite:ddf-lewis-stbrides,ddf-malkin]]",
        "His family held Dunraven for many generations.[[cite:ddf-lewis-stbrides]] In the church of St Bride’s Major there is "
        "still the altar-tomb of a crusader and his lady of the Butler family, and in 1837 the curate found there a slab with "
        "a cross-legged knight in chain-armour and the words ‘Johan le Botiler git ici’, John le Botiler lies here, of the late "
        "thirteenth century.[[cite:ddf-lewis-stbrides]] When Owain Glyndŵr came into Glamorgan, the old account in the Iolo "
        "Manuscripts says, ‘in the year of Christ, 1400’, he won Cardiff and threw down many castles of the Vale, among them "
        "‘Dunraven of the Butlers’, Dindryfan Bwtler, and many of the country people rose with him.[[cite:ddf-iolo-glyndwr]]",
        "## The Manor of the Vaughans",
        "The castle was probably rebuilt as a manor house in the 1400s, and John Leland, in the 1530s, called it ‘the manor "
        "place’. An engraving of about 1776 shows it with mullioned windows, and it is said to have kept many older parts, "
        "among them a chapel and a burial place.[[cite:ddf-cadw-gardens]] When the Butler line came to an end, a daughter "
        "brought Dunraven in marriage to the Vaughans.[[cite:ddf-lewis-stbrides,ddf-malkin]] Lewis tells a sad story of the "
        "last Vaughan of Dunraven, who lost all three of his sons, two of them drowned on a rock in the bay when the tide came "
        "in, and who sold the estate to an ancestor of the Wyndhams.[[cite:ddf-lewis-stbrides]]",
        "## Dunraven Castle",
        "Thomas Wyndham of Clearwell Castle in Gloucestershire, member of Parliament for Glamorgan, rebuilt the house in 1802 to "
        "1806 as a castellated Gothic mansion and a hunting seat, to a design drawn up by Mrs Wyndham.[[cite:ddf-cadw-gardens,ddf-lewis-stbrides]] "
        "Malkin saw it nearly finished in 1803 and thought it would be ‘one of the best houses in the county’.[[cite:ddf-malkin]] "
        "Building it partly destroyed the outer banks of the old fort, but some of the paths of the estate are thought to "
        "follow the lines of the Iron Age ramparts still.[[cite:ddf-pg-park]] Wyndham’s monument in St Bride’s church shows him "
        "with his two sons who died as babies, and his only daughter brought Dunraven to Windham Henry Wyndham-Quin, Earl of "
        "Dunraven.[[cite:ddf-lewis-stbrides]]",
        "The earls made the house grander still. Egbert Moxham remodelled it in 1858 for Caroline Wyndham, and George Devey "
        "added a tower and a wing on the seaward side in 1886 to 1888; Lord Dunraven laid out the walks along the sea in "
        "1840.[[cite:ddf-cadw-gardens]] In both World Wars the house was a hospital where soldiers came to recover, and later "
        "it was a hotel.[[cite:ddf-vale-bay,ddf-cadw-gardens]] It was taken down in 1962, and only its footings remain on the "
        "headland.[[cite:ddf-cadw-gardens,ddf-pg-park]]",
        "## Dunraven Today",
        "The headland, the park and the gardens are open to everyone and free to visit.[[cite:ddf-pg-park]] Below them lies "
        "Dunraven Bay, often called Southerndown beach, with a sandy shore, some of the best rock pools on the coast and fossils "
        "in the cliffs; from the castle ruins there are views across to Temple Bay, where waterfalls pour from the cliff tops. "
        "The Wales Coast Path runs past, and the rare chough, with its red bill and red legs, can be seen here.[[cite:ddf-vale-bay]] "
        "Lewis and Malkin both wrote of the sea caves in the cliffs nearby, one like a row of rough columns, another, the Wind "
        "Hole, through which the wind rushes up at certain tides.[[cite:ddf-lewis-stbrides,ddf-malkin]]",
        "In the sheltered hollow behind the headland stands the walled garden. Its boundary walls are probably of the 1500s, "
        "from the days of the old manor, and inside them are four square gardens in a line: the Victorian kitchen garden, the "
        "fruit garden, the plant hunters’ garden and the Tudor garden.[[cite:ddf-cadw-gardens]] In one corner a round stone tower "
        "holds an ice-house below and a banqueting room above, and an Edwardian summerhouse stands on a terrace; the whole "
        "park is Grade II on Cadw’s register of historic gardens.[[cite:ddf-pg-park]] The garden was restored in 2013 and opened "
        "again on 22 November that year.[[cite:ddf-vale-garden]]",
        "-> event-caradog-fights-the-invasion.html | Caradog fights the invasion",
        "-> person-iolo-morganwg.html | Iolo Morganwg, who wrote the history of Dunraven",
        "-> place-llanilltud.html | Llanilltud Fawr, Illtud’s school along the coast",
        "-> town-ogmore-by-sea.html | Ogmore-by-Sea, across the river",
        "Few places in Wales carry so long a line of kings on one headland. The Silures raised its banks; Welsh tradition "
        "seats Brân the Blessed and Caradog in its hall; the kings of Morgannwg counted it among their four chief courts; and "
        "the chronicle of Glamorgan names it as the castle of Iestyn ap Gwrgan, the last of them, before the Normans came. "
        "When I walk the banks of Trwyn y Witch above Dunraven Bay, I walk where the oldest memory of the royal courts of "
        "Wales begins.[[cite:ddf-lewis-stbrides,ddf-iolo-courts,ddf-brut-aberpergwm]]",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Ar arfordir Morgannwg ger Southerndown, lle mae Bae Dunraven yn agor i Fôr Hafren, mae pentir uchel o’r enw Trwyn y "
        "Witch yn dal cloddiau caer o’r Oes Haearn. Dindryfan yw ei hen enw, ac mae traddodiad Cymru’n dal mai dyma un o "
        "eisteddleoedd brenhinol cyntaf Cymru: llys Brân Fendigaid a’i fab Caradog, y brenin a ymladdodd yn erbyn Rhufain. Yn "
        "ddiweddarach bu’n un o bedwar prif lys brenhinoedd Morgannwg, yna’n gastell Normanaidd, yn faenor i’r Butleriaid a’r "
        "Fychaniaid, ac yn olaf yn blasty mawr Castell Dunraven.[[cite:ddf-lewis-stbrides,ddf-iolo-courts,ddf-coflein-fort]]",
        "|| Ble | Trwyn y Witch, ochr ddeheuol Bae Dunraven, Southerndown, Bro Morgannwg[[cite:ddf-coflein-fort,ddf-pg-park]]",
        "|| Y gaer | Caer bentir o’r Oes Haearn â chloddiau a ffosydd dwbl ar ochr y tir[[cite:ddf-coflein-fort,ddf-pg-park]]",
        "|| Traddodiad | Llys Brân ab Llŷr a Charadog[[cite:ddf-lewis-stbrides,ddf-morgan-kymry]]",
        "|| Wedyn | Castell Iestyn ap Gwrgan; y Butleriaid, y Fychaniaid a’r Wyndhamiaid; Castell Dunraven, 1802–06, a dynnwyd i lawr yn 1962[[cite:ddf-brut-aberpergwm,ddf-cadw-gardens]]",
        "## Pentir Trwyn y Witch",
        "Trwyn y Witch yw’r pentir sy’n cau Bae Dunraven ar y de. Mae’r môr yn ei warchod ar ddwy ochr: clogwyni serth i’r "
        "gorllewin, a llethrau serth i’r de. Dim ond ar y gogledd, lle mae’r pentir yn ymuno â’r tir, y bu’n rhaid i’w "
        "adeiladwyr gloddio, ac yno mae dau glawdd mawr â’u ffosydd yn dal i grymu o ymyl y clogwyn, bron i 12 metr o waelod y "
        "ffos i ben y clawdd. Nodai trydydd clawdd ger y clogwyn y fynedfa, a gymerwyd gan y môr ers hynny, ac efallai fod "
        "clostir bach y tu allan yn atodiad.[[cite:ddf-rb-fort]]",
        "Y tu mewn i’r cloddiau mae tri grŵp o bantiau bas a all fod y mannau lle safai tai crwn, a chafodd arolwg ag offerynnau "
        "i Ymddiriedolaeth Archaeolegol Morgannwg-Gwent yn y 1990au arwyddion o ragor o gytiau ac amddiffynfeydd.[[cite:ddf-rb-fort]] "
        "Mae Cadw yn gwarchod bryngaer Castell Dunraven yn heneb gofrestredig.[[cite:ddf-pg-park]] Mae’n un o gadwyn o gaerau "
        "pentir ar hyd yr arfordir hwn, gyda Chwm Bach ger y Wig, Trwyn yr As a’r Bulwarks ym Mhorthceri.[[cite:ddf-rb-fort]] "
        "Mae Cyngor Bro Morgannwg yn dweud wrth ymwelwyr fod pobl wedi byw yma ers yr Oes Haearn, a chredir bod y gaer ar ben y "
        "clogwyn yn fan masnachu ar ffyrdd y môr.[[cite:ddf-vale-bay]]",
        "Safodd Benjamin Malkin, a ddaeth yma yn 1803, ar y clogwyn gan troedfedd uwchben y môr a thybio mai hwn oedd yr arfordir "
        "mwyaf darluniadwy a wyddai, gydag ymchwydd mawr o fôr yn torri’n ewyn ar y creigiau islaw.[[cite:ddf-malkin]] Ar ddiwrnod "
        "clir mae Môr Hafren cyfan yn agored o’r pentir, ac mae’n hawdd gweld pam y byddai brenin yn ei ddewis.",
        "## Yr Enw Dindryfan",
        "Tyfodd yr enw Saesneg Dunraven o un hŷn yn y Gymraeg. Dywed Samuel Lewis, gan ysgrifennu yn 1849, fod yr hen dŷ ar "
        "safle lle ‘a elwid gan y Brythoniaid yn Dyndryvan, a’r enw presennol yn ffurf arno’.[[cite:ddf-lewis-stbrides]] "
        "Ysgrifennodd Malkin, hanner canrif ynghynt, fod ‘hen enw’r lle hwn yn golygu’r gaer drionglog’, a bod olion gwrthglawdd "
        "o’r siâp hwnnw i’w gweld o hyd; ffurf lwgr o oesoedd diweddarach ar yr hen sillafiad oedd Dunraven, meddai.[[cite:ddf-malkin]] "
        "Mae’r croniclau Cymraeg a Llawysgrifau Iolo yn ei alw’n Dindryfan a Din Dryfan, din neu gaer Dryfan.[[cite:ddf-brut-aberpergwm,ddf-iolo-courts]]",
        "## Llys Brân a Charadog",
        "Mae traddodiad y lle yn hen ac yn falch, ac mae Lewis yn ei adrodd yn blaen. Mae Saint-y-brid, ysgrifennodd, ‘yn dal "
        "safle amlwg yn hen hanes y dywysogaeth, gan ei fod yn nodedig fel un o’r preswylfeydd cynharaf y gwyddys amdanynt i’w "
        "thywysogion’. Safai’r hen dŷ yn Dunraven ger safle adeilad a fu ‘gynt yn breswylfa Caradog’. ‘Dywedir bod yr arwr "
        "Brythonig a’i dad, Brân ab Llŷr, ill dau wedi byw yma; ac mae’r rhagfur triphlyg a amddiffynnai’r “palas” ar yr unig "
        "ochr y gellid dod ato, ac y gwelir ei olion o hyd, o leiaf mor hen ag amser y Rhufeiniaid.’[[cite:ddf-lewis-stbrides]]",
        "Mae Llawysgrifau Iolo, papurau Iolo Morganwg a gyhoeddwyd gan ei fab yn 1848, yn rhoi brenhinoedd y wlad hon mewn "
        "trefn. Gyrrodd Llŷr, meddant, y Rhufeiniaid o’r Deheubarth ac aeth i fyw i Gernyw, gan roi Essyllwg, ‘sef fal hynny y "
        "gelwid Morganwg bryd hynny’, i’w fab hynaf Brân. ‘Bran ab Llyr a fu frenin gwych’, a ymladdodd yn erbyn y Rhufeiniaid "
        "ac a ddaeth yn Ymherodr Prydain, a gadawodd Essyllwg i’w fab Caradog. Roedd Caradog fab Brân yn frenin grymus iawn, a "
        "phan ddaeth llywodraeth Prydain gyfan iddo rhoddodd Essyllwg i’w fab ei hun, Cyllin.[[cite:ddf-iolo-kings]] Felly mae "
        "traddodiad Cymru’n gwneud gwlad y Silwriaid, Morgannwg, yn deyrnas gartref i Frân a Charadog.",
        "Mae Richard Williams Morgan, yn The British Kymry yn 1857, yn gosod y llys yn ei le. Dilynodd Caradog fab Brân fab "
        "Llŷr ei dad, ysgrifennodd, ac ‘roedd ei breswylfa ar safle Castell Dunraven heddiw, yng nghanol ystadau ei fam yn "
        "Essyllwg’.[[cite:ddf-morgan-kymry]] Ysgrifennodd Iolo Morganwg ei hun hanes Castell Dunraven, y mae ei fab yn ei grybwyll "
        "yn nodiadau’r llawysgrifau, ac Iolo yw’r unig un y gwyddys iddo gloddio i’r gaer: torrodd drwy un o’i chloddiau.[[cite:ddf-iolo-kings,ddf-rb-fort]]",
        "-> person-bran-fendigaid.html | Brân Fendigaid, brenin Ynys y Cedyrn",
        "## Caradog a’r Silwriaid",
        "Mae’r hyn a ysgrifennodd Rhufain am Garadog yn gweddu’n dda i’r arfordir hwn. Mae’r hanesydd Rhufeinig Tacitus, tua 116 "
        "OC, yn adrodd sut yr oedd y Silwriaid ‘yn llawn hyder yng ngrym Caradog, a oedd drwy lawer brwydr gyfartal a llawer "
        "brwydr lwyddiannus wedi codi ymhell uwchlaw holl gadfridogion eraill y Brythoniaid’.[[cite:b3a-tac12-caradog]] Wedi ei "
        "frwydr olaf, ac yntau wedi’i ddal, ymladdodd y Silwriaid ymlaen ‘o dosturi dros frenin mor fawr’, a’r Silwriaid oedd "
        "‘amlycaf eu gwrthsafiad’.[[cite:b3a-tac12-silures]]",
        "Y Silwriaid oedd Brythoniaid de-ddwyrain Cymru, a Bro Morgannwg oedd calon eu gwlad. Byddai ar frenin a’u harweiniai "
        "angen neuaddau yn eu tir, ac mae caer fôr ar lan Môr Hafren, yn edrych draw at y lan Rufeinig, yn union y math o le y "
        "byddai traddodiad Cymru’n ei gofio ynddo.[[cite:ddf-iolo-kings,b3a-tac12-caradog]]",
        "-> person-caratacus.html | Caradog, y brenin a ymladdodd yn erbyn Rhufain",
        "## Brân Fendigaid a’r Ffydd",
        "Mae Llawysgrifau Iolo yn cofio Brân am fwy na rhyfel. ‘Brân ap Llyr Llediaith a ddug y Ffydd yng Nghrist gyntaf i’r "
        "Ynys honn o Rufain, achaws hynny y gelwid Brân Fendigaid’. Gydag ef daeth Ilid Sant, gŵr o’r Israel, a drodd lawer at "
        "y ffydd.[[cite:ddf-iolo-faith]]",
        "Mae’r un papurau’n clymu’r teulu wrth yr arfordir ychydig i’r dwyrain o Dunraven. Eigen, neu Eurgain, merch Caradog, "
        "oedd santes gyntaf Ynys Prydain, a sefydlwyd coleg Illtud yn Llanilltud Fawr, meddant, ar safle eglwys Eurgain Sant, "
        "‘merch Caradog brenin Morgannwg’, a ddaethai’n ôl o Rufain gyda’i thad a gwneud côr o ddeuddeg sant.[[cite:ddf-iolo-faith]] "
        "Yn nhraddodiad Morgannwg, felly, mae’r llys yn Nindryfan ac ysgol Llanilltud, ychydig filltiroedd ar hyd y glannau, yn "
        "perthyn i’r un hanes.",
        "## Un o Bedwar Llys Morgannwg",
        "Ni ddaeth y llys i ben gyda’r Rhufeiniaid. Ysgrifennodd Lewis i’r lle, wedi cwymp Caradog, ‘barhau’n breswylfa’r’ "
        "brenhinoedd brodorol hyd amser Iestyn ap Gwrgan, brenin olaf Morgannwg.[[cite:ddf-lewis-stbrides]] Mae Llawysgrifau Iolo "
        "yn rhestru ‘Pedwar Pencyfeistedd Morganwg’: Caerllion ar Wysg, Caerdydd, Trebefered, ac yn bedwerydd, ‘Castell Din "
        "Dryfan’, y ddau olaf yng Nghantref Gorwenydd, sef Gorfynydd.[[cite:ddf-iolo-courts]]",
        "Rhedai Gorfynydd ar hyd yr arfordir o aber Tawe i aber Ddawan, gwlad o fro ffrwythlon ger y môr, gyda hen eglwysi "
        "Margam a Llanilltud Fawr.[[cite:dpf-lloyd-glywysing]] Roedd yn un o saith cantref Morgannwg, y deyrnas a gafodd ei henw "
        "gan Forgan Mwynfawr tua 730 OC, ac mae’r un papurau’n galw teulu Iestyn yn ‘Frenhinoedd Morgannwg, a Thywysogion Saith "
        "Cantref Essyllwg’.[[cite:dpf-lloyd-glywysing,ddf-iolo-courts]]",
        "## Ei Llosgi yn 1050, ei Thorri yn 1080",
        "Mae cronicl Cymraeg Morgannwg a gadwyd yn llyfr Aberpergwm yn enwi Dindryfan ddwywaith. Dan y flwyddyn 1050 mae’n adrodd "
        "sut yr arweiniodd Caradog a Rhys, meibion Rhydderch ab Iestyn, wŷr Morgannwg a Gwent yn erbyn Gruffudd ap Llywelyn, a "
        "sut, tra oeddent i ffwrdd yn rhyfela, y daeth y Saeson drosodd o Wlad yr Haf a llosgi ‘cestyll Caradawc ab Rhydderch, "
        "sef Dindryfan a Threfufered ym Morganwg’, gan ddwyn ŷd, gwartheg a defaid, yn groes i’r heddwch a dyngwyd rhwng tywysog "
        "Morgannwg a’r Saeson.[[cite:ddf-brut-aberpergwm]] Darllenodd Malkin yr un cofnod yn yr hen gronicl a ddygai enw Caradog o "
        "Lancarfan.[[cite:ddf-malkin]]",
        "Dan 1080 mae’r cronicl yn ei enwi eto, ymhlith cestyll Iestyn ap Gwrgan, pan dorrodd gwŷr Rhys ap Tewdwr ‘Gastell Denis "
        "Powys, a Chastell Llanilltyd, a Chastell Dindryfan’. Wedi hynny, meddai, cododd Iestyn gastell cadarn yng Nghaerdydd.[[cite:ddf-brut-aberpergwm]] "
        "Felly yng nghofnod Cymraeg Morgannwg roedd Dindryfan yn gadarnle brenhinol i dŷ Morgannwg yn y blynyddoedd olaf un cyn "
        "i’r Normaniaid ddod.",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "## Y Normaniaid a’r Butleriaid",
        "Pan gymerodd Robert Fitzhamon Forgannwg oddi ar Iestyn ap Gwrgan, ysgrifennodd Lewis, rhoddodd Dunraven gydag arglwyddiaeth "
        "a chastell Ogwr i William de Londres.[[cite:ddf-lewis-stbrides]] Mae cofnod Cadw yn cytuno i gastell Normanaidd yma gael "
        "ei roi i deulu de Londres o Ogwr, ac yna i’r Butleriaid.[[cite:ddf-cadw-gardens]] Mae Lewis a Malkin ill dau yn adrodd "
        "hanes y Butleriaid. Tra oedd William de Londres i ffwrdd, gwarchaeodd Cymry Morgannwg ar Gastell Ogwr, a daliodd ei "
        "fwtler, Arnold, ef mor dda nes bu’n rhaid iddynt roi’r gorau iddi a mynd. Pan ddaeth ei arglwydd adref rhoddodd i Arnold "
        "gastell a maenor Dunraven, ac urddwyd Arnold yn farchog, gan gymryd o’i swydd yr enw Syr Arnold Butler.[[cite:ddf-lewis-stbrides,ddf-malkin]]",
        "Daliodd ei deulu Dunraven am genedlaethau lawer.[[cite:ddf-lewis-stbrides]] Yn eglwys Saint-y-brid mae beddrod croesgadwr "
        "a’i wraig o deulu Butler o hyd, ac yn 1837 cafodd y curad yno faen â marchog croesgoes mewn arfwisg gadwyn a’r geiriau "
        "‘Johan le Botiler git ici’, yma y gorwedd John le Botiler, o ddiwedd y drydedd ganrif ar ddeg.[[cite:ddf-lewis-stbrides]] "
        "Pan ddaeth Owain Glyndŵr i Forgannwg, medd yr hen hanes yn Llawysgrifau Iolo, ‘yn y Flwyddyn oed Crist MCCCC’, enillodd "
        "Gaerdydd a thorri llawer o gestyll y Fro, yn eu plith ‘Dindryfan Bwtler’, a llawer o wŷr y wlad a godasant gydag ef.[[cite:ddf-iolo-glyndwr]]",
        "## Maenor y Fychaniaid",
        "Mae’n debyg i’r castell gael ei ailgodi’n faenordy yn y 1400au, a galwodd John Leland ef, yn y 1530au, yn ‘the manor "
        "place’. Dengys engrafiad o tua 1776 ef â ffenestri myliynog, a dywedir iddo gadw llawer o rannau hŷn, yn eu plith "
        "capel a man claddu.[[cite:ddf-cadw-gardens]] Pan ddaeth llinach y Butleriaid i ben, dug merch Dunraven drwy briodas i’r "
        "Fychaniaid.[[cite:ddf-lewis-stbrides,ddf-malkin]] Mae Lewis yn adrodd hanes trist y Fychan olaf o Dunraven, a gollodd ei "
        "dri mab i gyd, dau ohonynt wedi boddi ar graig yn y bae pan ddaeth y llanw i mewn, ac a werthodd yr ystad i un o "
        "hynafiaid y Wyndhamiaid.[[cite:ddf-lewis-stbrides]]",
        "## Castell Dunraven",
        "Ailgododd Thomas Wyndham o Gastell Clearwell yn Swydd Gaerloyw, aelod seneddol dros Forgannwg, y tŷ yn 1802 i 1806 yn "
        "blasty Gothig castellog ac yn blasty hela, i gynllun a luniwyd gan Mrs Wyndham.[[cite:ddf-cadw-gardens,ddf-lewis-stbrides]] "
        "Gwelodd Malkin ef bron yn orffenedig yn 1803 a thybio y byddai’n ‘un o’r tai gorau yn y sir’.[[cite:ddf-malkin]] Dinistriodd "
        "ei godi ran o gloddiau allanol yr hen gaer, ond credir bod rhai o lwybrau’r ystad yn dal i ddilyn llinellau rhagfuriau’r "
        "Oes Haearn.[[cite:ddf-pg-park]] Dengys cofeb Wyndham yn eglwys Saint-y-brid ef gyda’i ddau fab a fu farw’n fabanod, a dug "
        "ei unig ferch Dunraven i Windham Henry Wyndham-Quin, Iarll Dunraven.[[cite:ddf-lewis-stbrides]]",
        "Gwnaeth yr ieirll y tŷ’n fwy mawreddog fyth. Ail-luniodd Egbert Moxham ef yn 1858 i Caroline Wyndham, ac ychwanegodd "
        "George Devey dŵr ac adain ar ochr y môr yn 1886 i 1888; gosododd yr Arglwydd Dunraven y llwybrau ar hyd y môr yn 1840.[[cite:ddf-cadw-gardens]] "
        "Yn y ddau Ryfel Byd bu’r tŷ’n ysbyty lle deuai milwyr i wella, ac yn ddiweddarach bu’n westy.[[cite:ddf-vale-bay,ddf-cadw-gardens]] "
        "Fe’i tynnwyd i lawr yn 1962, a dim ond ei sylfeini sydd ar ôl ar y pentir.[[cite:ddf-cadw-gardens,ddf-pg-park]]",
        "## Dunraven Heddiw",
        "Mae’r pentir, y parc a’r gerddi ar agor i bawb ac am ddim.[[cite:ddf-pg-park]] Islaw iddynt mae Bae Dunraven, a elwir yn "
        "aml yn draeth Southerndown, gyda glan dywodlyd, rhai o’r pyllau glan môr gorau ar yr arfordir a ffosilau yn y clogwyni; "
        "o adfeilion y castell mae golygfeydd draw at Fae Temple, lle mae rhaeadrau’n tywallt o ben y clogwyni. Mae Llwybr "
        "Arfordir Cymru’n mynd heibio, a gellir gweld y frân goesgoch brin, â’i phig coch a’i choesau coch, yma.[[cite:ddf-vale-bay]] "
        "Ysgrifennodd Lewis a Malkin ill dau am yr ogofâu môr yn y clogwyni gerllaw, un fel rhes o golofnau garw, ac un arall, y "
        "Wind Hole, y rhuthra’r gwynt i fyny drwyddi ar adegau o’r llanw.[[cite:ddf-lewis-stbrides,ddf-malkin]]",
        "Yn y pant cysgodol y tu ôl i’r pentir saif yr ardd furiog. Mae ei muriau terfyn yn ôl pob tebyg o’r 1500au, o ddyddiau’r "
        "hen faenor, ac ynddynt mae pedair gardd sgwâr mewn rhes: gardd lysiau Fictoraidd, yr ardd ffrwythau, gardd yr helwyr "
        "planhigion a’r ardd Duduraidd.[[cite:ddf-cadw-gardens]] Mewn un gornel mae tŵr carreg crwn â thŷ iâ oddi tano ac ystafell "
        "wledda uwchben, ac mae tŷ haf Edwardaidd ar deras; mae’r parc cyfan yn Radd II ar gofrestr gerddi hanesyddol Cadw.[[cite:ddf-pg-park]] "
        "Adferwyd yr ardd yn 2013 a’i hagor eto ar 22 Tachwedd y flwyddyn honno.[[cite:ddf-vale-garden]]",
        "-> event-caradog-fights-the-invasion.html | Caradog yn ymladd yn erbyn y goresgyniad",
        "-> person-iolo-morganwg.html | Iolo Morganwg, a ysgrifennodd hanes Dunraven",
        "-> place-llanilltud.html | Llanilltud Fawr, ysgol Illtud ar hyd yr arfordir",
        "-> town-ogmore-by-sea.html | Aberogwr, dros yr afon",
        "Ychydig o leoedd yng Nghymru sy’n dal llinach mor hir o frenhinoedd ar un pentir. Cododd y Silwriaid ei chloddiau; mae "
        "traddodiad Cymru’n gosod Brân Fendigaid a Charadog yn ei neuadd; cyfrifai brenhinoedd Morgannwg hi ymhlith eu pedwar prif "
        "lys; ac mae cronicl Morgannwg yn ei henwi’n gastell Iestyn ap Gwrgan, yr olaf ohonynt, cyn i’r Normaniaid ddod. Pan "
        "gerddaf gloddiau Trwyn y Witch uwchben Bae Dunraven, rwy’n cerdded lle mae cof hynaf llysoedd brenhinol Cymru’n dechrau.[[cite:ddf-lewis-stbrides,ddf-iolo-courts,ddf-brut-aberpergwm]]",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
