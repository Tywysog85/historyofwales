"""The fuller place pages, monuments of Wales, night 57, part 142 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE district page for four UNSCHEDULED standing stones of the upper Tywi in
Carmarthenshire from the Royal Commission's Coflein list: Careg Fawr or Maen Cilan at the entrance to Abermarlais park
(NPRN 304023), the Cilgwyn stone, Sythfaen or St Paul's Marble near Myddfai (NPRN 304519), Garreg Garn Fair or Carreg
Garn Fawr (NPRN 304536) and the Pencerrigdiddos quartz boulder (NPRN 404901). Page id
"stones-of-abermarlais-cilgwyn-and-garn-fawr", pinned at Maen Cilan. The page title "Standing Stones of Abermarlais,
Cilgwyn and Garn Fawr" is 52 characters, so it serves as the search title. These are NOT scheduled monuments: no Cadw
record is cited and the page never calls them scheduled.

Written from the four Coflein records (text copied through the PC browser on 1 January 2027 into
/mnt/project-files/monuments/night57.md, section 142, because Coflein blocks the cloud) and old printed accounts read on
the Internet Archive: Richard Fenton, Tours in Wales (1804-1813), ed. John Fisher (Cambrian Archaeological
Association, 1917), pp. 68-72 (page images of p. 70 checked); Charles G. Harper, The Oxford, Gloucester and Milford
Haven Road (1905), vol. 2, pp. 181-182; Jonathan Ceredig Davies, Folk-lore of West and Mid-Wales (Aberystwyth, 1911),
pp. 99-100 and 327-328 (page image of p. 327 checked: it prints 'a council or war', a misprint, so the page gives the
tradition in its own words without quoting that phrase); Archaeologia Cambrensis, 3rd series, V (April 1859), p. 151,
Query 83; Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Llansadwrn', 'Mothvey (Myddvai)' and 'Llanvair
ar y Bryn'; the Dictionary of Welsh Biography on Sir Rhys ap Thomas (J. F. Rees), Thomas Johnes (Dafydd Jenkins) and
Thomas Edwards, Twm o'r Nant.
The name Maen Cilan: Fenton's journal records 'Mr. Williams told me that the great Stone we dug about is called Maen
Cilan'; the journal does not say where that stone stood, so the page gives his words beside Coflein's name and draws
no further tie.
Coflein's height for the Cilgwyn stone is printed '23m'; the page gives only its width and thickness.
Places checked against a modern map (1 January 2027): Maen Cilan in Llansadwrn community, Cilgwyn in Myddfai,
Garreg Garn Fawr in Llanfair-ar-y-bryn, Pencerrigdiddos in Cynwyl Gaeo.
Distances from lat/lon (Coflein; Pentwyn source SN781306 converted): Cilgwyn 3.3 mi E of Maen Cilan; Pentwyn 2.1 mi E
of Cilgwyn; Garreg Garn Fawr 10.5 mi NE of Maen Cilan and 8.6 mi NNE of Cilgwyn; Pencerrigdiddos 8.8 mi N of Maen Cilan
and 5.0 mi W of Garreg Garn Fawr.
Left out: Rhys's 'modern hoax' note in Lapidarium Walliae on an inscribed slab said to be found at Cilgwyn in 1825
(a belittling verdict on a different, smaller stone; named in the reply); Arch. Camb. 1858's 'modern (?)' for the
Cilgwyn stone; Lewis's 'now lost nearly all their ancient reputation' type lines are not used here.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m142-.
No Wikipedia. Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), Coflein",
       "Comisiwn Brenhinol Henebion Cymru (CBHC), Coflein")
_IA = "https://archive.org/details/"
_CF = "https://coflein.gov.uk/en/sites/"
_LEW = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_DWB = ("Dictionary of Welsh Biography (National Library of Wales)", "Y Bywgraffiadur Cymreig (Llyfrgell Genedlaethol Cymru)")
_DWBU = "https://biography.wales/article/"
_FEN = ("Richard Fenton, ed. John Fisher (scan on the Internet Archive)", "Richard Fenton, gol. John Fisher (sgan ar yr Internet Archive)")
_FENT = "Richard Fenton, Tours in Wales (1804–1813), ed. John Fisher (London: Cambrian Archaeological Association, 1917), "
_FENU = _IA + "toursinwales180400fentrich/page/"
_DAV = ("Jonathan Ceredig Davies (scan on the Internet Archive)", "Jonathan Ceredig Davies (sgan ar yr Internet Archive)")
_DAVT = "Jonathan Ceredig Davies, Folk-lore of West and Mid-Wales (Aberystwyth, 1911), "
_DAVU = _IA + "folkloreofwestmi00daviuoft/page/"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
_CC = "m142-coflein-maencilan"
_CG = "m142-coflein-cilgwyn"
_CF2 = "m142-coflein-garnfawr"
_CP = "m142-coflein-pencerrig"
_ALL4 = ",".join([_CC, _CG, _CF2, _CP])
_HAR = "m142-harper-abermarlais"
_FMC = "m142-fenton-maencilan"
_FAB = "m142-fenton-abermarlais"
_FLW = "m142-fenton-llanwrda"
_DRU = "m142-davies-abermarlais"
_DHO = "m142-davies-holford"
_AC = "m142-ac-1859"
_LSA = "m142-lewis-llansadwrn"
_LMY = "m142-lewis-mothvey"
_LLB = "m142-lewis-llanvair"
_DRT = "m142-dwb-rhys"
_DJO = "m142-dwb-johnes"
_DTE = "m142-dwb-twm"

CITES[_CC] = src(
    "Coflein, NPRN 304023", "Coflein, NPRN 304023",
    "Careg Fawr; Maen Cilan, Abermarlais (NPRN 304023)", *_RC,
    "Filed as a standing stone of unknown period, Carmarthenshire, grid reference SN6949029430. Record text: ‘Standing stone, 2.6m high, 2.4m wide and 1.6m thick, set at the entrance to Abermarlais park. Not thought to be in its original position.’ Source given as an Ordnance Survey record card (SN62NE1). J. Wiles, 25 February 2002.",
    "Wedi’i ffeilio fel maen hir o gyfnod anhysbys, Sir Gaerfyrddin, cyfeirnod grid SN6949029430. Testun y cofnod: maen hir, 2.6 m o uchder, 2.4 m o led ac 1.6 m o drwch, wedi’i osod wrth fynedfa parc Abermarlais; ni chredir ei fod yn ei safle gwreiddiol. Y ffynhonnell a roddir yw cerdyn cofnod yr Arolwg Ordnans (SN62NE1). J. Wiles, 25 Chwefror 2002.",
    url=_CF + "304023")
CITES[_CG] = src(
    "Coflein, NPRN 304519", "Coflein, NPRN 304519",
    "Cilgwyn, Standing Stone; Sythfaen; St Paul’s Marble (NPRN 304519)", *_RC,
    "Filed as a standing stone of the post-medieval period, Carmarthenshire, grid reference SN7471630039. Record text (NAR SN73SW3): the stone is 1.2m wide and 1.0m thick; ‘It was moved here (from SN781306) in 1825 to ornament the grounds of Cilgwyn House (see NPRN 266174) & is depicted on the 1st edition OS County series (Carmarthen. XXVI.12 1887). The stone bears the following inscription: ST PAUL’S MARBLE/FROM PENTWYN FARM/PROPERTY OF/J J HOLFORD ESQ/PLACED HERE/10th MARCH 1825/BY J J H JUN’R’. John Wiles, 7 November 2007. (The record prints the height as ‘23m’.)",
    "Wedi’i ffeilio fel maen hir o’r cyfnod ôl-ganoloesol, Sir Gaerfyrddin, cyfeirnod grid SN7471630039. Testun y cofnod (NAR SN73SW3): mae’r maen yn 1.2 m o led ac 1.0 m o drwch; symudwyd ef yma (o SN781306) yn 1825 i harddu tiroedd Tŷ Cilgwyn (gweler NPRN 266174), ac fe’i dangosir ar argraffiad cyntaf cyfres Sirol yr Arolwg Ordnans (Carmarthen. XXVI.12, 1887). Mae’r arysgrif hon arno: ST PAUL’S MARBLE/FROM PENTWYN FARM/PROPERTY OF/J J HOLFORD ESQ/PLACED HERE/10th MARCH 1825/BY J J H JUN’R. John Wiles, 7 Tachwedd 2007. (Mae’r cofnod yn argraffu’r uchder fel ‘23m’.)",
    url=_CF + "304519")
CITES[_CF2] = src(
    "Coflein, NPRN 304536", "Coflein, NPRN 304536",
    "Garreg Garn Fair; Carreg Garn Fawr (NPRN 304536)", *_RC,
    "Filed as a standing stone of unknown period, Carmarthenshire, grid reference SN7933043100. Record text: ‘A striking monolith, having distinctive veins of quartz, 0.9m high, by 0.6m, by 0.5m. Stands 50 yards to the N of Garn Fawr/Garn Fair (Nprn304535).’ Source given as an Ordnance Survey record card (SN74SE7). J. Wiles, 25 March 2002.",
    "Wedi’i ffeilio fel maen hir o gyfnod anhysbys, Sir Gaerfyrddin, cyfeirnod grid SN7933043100. Testun y cofnod: monolith trawiadol â gwythiennau amlwg o gwarts, 0.9 m o uchder, wrth 0.6 m, wrth 0.5 m; saif 50 llath i’r gogledd o Garn Fawr/Garn Fair (NPRN 304535). Y ffynhonnell a roddir yw cerdyn cofnod yr Arolwg Ordnans (SN74SE7). J. Wiles, 25 Mawrth 2002.",
    url=_CF + "304536")
CITES[_CP] = src(
    "Coflein, NPRN 404901", "Coflein, NPRN 404901",
    "Pencerrigdiddos Standing Stone (NPRN 404901)", *_RC,
    "Filed as a standing stone of the Bronze Age, Carmarthenshire, grid reference SN7123043490. Record text: ‘A quartz boulder is located on a gentle SE-facing slope at 395m above OD close to two round barrows on open moorland just outside the limit of enclosed land. The boulder lies 17m E of the northernmost barrow (NPRN403515) and measures 1.15m (N-S) by 0.75m and 0.6m high.’ The ground on its east side has been scooped, ‘presumably erosion by grazing sheep’, into a hollow 1m long, 0.6m wide and 0.2m deep. Visited by D. K. Leighton, 9 June 2006.",
    "Wedi’i ffeilio fel maen hir o’r Oes Efydd, Sir Gaerfyrddin, cyfeirnod grid SN7123043490. Testun y cofnod: clogfaen cwarts ar lethr esmwyth yn wynebu’r de-ddwyrain, 395 m uwchben lefel y môr, yn agos at ddau grug crwn ar rostir agored ychydig y tu allan i ffin y tir caeedig; mae 17 m i’r dwyrain o’r crug mwyaf gogleddol (NPRN 403515) ac yn mesur 1.15 m (gogledd–de) wrth 0.75 m, a 0.6 m o uchder. Mae’r ddaear ar ei ochr ddwyreiniol wedi’i chafnu, gan ddefaid yn pori yn ôl pob tebyg, yn bant 1 m o hyd, 0.6 m o led a 0.2 m o ddyfnder. Ymweliad D. K. Leighton, 9 Mehefin 2006.",
    url=_CF + "404901")
CITES[_HAR] = src(
    "Harper, 1905, vol. 2, pp. 181–182", "Harper, 1905, cyf. 2, tt. 181–182",
    "Charles G. Harper, The Oxford, Gloucester and Milford Haven Road: The Ready Way to South Wales (London, 1905), vol. 2, pp. 181–182",
    "Charles G. Harper (scan on the Internet Archive)", "Charles G. Harper (sgan ar yr Internet Archive)",
    "Of Llanwrda: ‘Near at hand, just where the road passes the site of the old Abermarlais Toll-gate, and within the entrance of that park, is a standing stone, some ten feet in height, overshadowed by a yew tree.’ Of Llanwrda itself: ‘Coarse flannels were made here at the mills by the waterside of the Towy’.",
    "Am Lanwrda: gerllaw, yn union lle mae’r ffordd yn mynd heibio i safle hen dollborth Abermarlais, ac o fewn mynedfa’r parc hwnnw, mae maen hir, tua deg troedfedd o uchder, dan gysgod ywen. Am Lanwrda ei hun: gwnaed gwlanen fras yma yn y melinau ar lan afon Tywi.",
    url=_IA + "oxfordglouceste00harpgoog/page/n199")
CITES[_FMC] = src(
    "Fenton, Tours in Wales, p. 70", "Fenton, Tours in Wales, t. 70",
    _FENT + "p. 70", *_FEN,
    "After riding out with Admiral Foley’s tenant to see the Sarn Helen, ‘visible over all the lower part of the Admiral’s Demesne’: ‘Could hear nothing of the Stone mentioned by Llwyd ; yet I heard Admiral Foley say that he heard a Mr. Hopkins say that he remembers a stone somewhere near the Marlais, with a hole in it, through which people could shake hands.’ Then the camp on the Van of Llansadwrn, and the note: ‘N.B.—Mr. Williams told me that the great Stone we dug about is called Maen Cilan.’ (Page image checked.)",
    "Wedi marchogaeth gyda thenant y Llyngesydd Foley i weld Sarn Helen, a oedd i’w gweld dros holl ran isaf stad y Llyngesydd: clywodd Fenton y Llyngesydd Foley yn dweud iddo glywed rhyw Mr Hopkins yn dweud ei fod yn cofio maen yn rhywle ger y Marlais, â thwll ynddo y gallai pobl ysgwyd llaw drwyddo. Yna’r gwersyll ar Fan Llansadwrn, a’r nodyn: dywedodd Mr Williams wrtho mai Maen Cilan yw enw’r maen mawr y buont yn cloddio o’i gwmpas. (Delwedd y dudalen wedi’i gwirio.)",
    url=_FENU + "70")
CITES[_FAB] = src(
    "Fenton, Tours in Wales, p. 72", "Fenton, Tours in Wales, t. 72",
    _FENT + "p. 72", *_FEN,
    "‘Tuesday, June 20th [1809].—Set off after Breakfast with my host, the Admiral. Went through the old Park of Abermarlais, which appeared to have been well wooded by the old Stools, and to have been planted in Rows near the House, which had a bowling Green before it, and a piece of Water.’ ‘The Admiral’s young plantations amazingly thriving.’ At Llansadwrn church, ‘the Parish Church of the venerable mansion of Abermarlais’, the vicar Mr. Williams showed him a little bell with a Dutch inscription and painted tiles found in the wall.",
    "Dydd Mawrth, 20 Mehefin [1809]: cychwynnodd Fenton ar ôl brecwast gyda’i letywr, y Llyngesydd, a mynd drwy hen barc Abermarlais, a fu’n goediog iawn yn ôl yr hen fonion, ac a blannwyd yn rhesi ger y tŷ, â lawnt fowlio o’i flaen a llyn bach. Roedd planhigfeydd ifanc y Llyngesydd yn ffynnu’n rhyfeddol. Yn eglwys Llansadwrn, eglwys plwyf plasty hybarch Abermarlais, dangosodd y ficer, Mr Williams, gloch fach ag arysgrif Iseldireg arni a theils wedi’u paentio a gafwyd yn y mur.",
    url=_FENU + "72")
CITES[_FLW] = src(
    "Fenton, Tours in Wales, pp. 69–70", "Fenton, Tours in Wales, tt. 69–70",
    _FENT + "pp. 69–70", *_FEN,
    "At Llanwrda, the parson’s house ‘is the Schoolhouse, endowed with £73 a year by a Miss Letitia Cornwallis of Abermarlais, who likewise endowed a House within the same precinct, consisting of 4 acres of Land, for the support of 4 Gentlemen natives of Carmarthenshire’; ‘The School is for the Education of all children within that Parish, boys and girls.’",
    "Yn Llanwrda, tŷ’r person yw’r ysgoldy, a waddolwyd â £73 y flwyddyn (saith deg tair punt) gan Miss Letitia Cornwallis o Abermarlais, a waddolodd hefyd dŷ yn yr un clos, â phedair erw o dir, i gynnal pedwar bonheddwr o frodorion Sir Gaerfyrddin; mae’r ysgol ar gyfer addysgu holl blant y plwyf hwnnw, yn fechgyn ac yn ferched.",
    url=_FENU + "69")
CITES[_DRU] = src(
    "Davies, Folk-lore, 1911, pp. 327–328", "Davies, Llên Gwerin, 1911, tt. 327–328",
    _DAVT + "pp. 327–328", *_DAV,
    "‘At the entrance gate of Abermarlais Park there is an interesting stone, near which, according to a tradition related to me by Mrs. De Rutzen, the Welsh Princes held a council’ of war (the page prints ‘council or war’). ‘I was also informed by people in the neighbourhood that the spot was once haunted by the ghost of a lady in white.’ (Page image of p. 327 checked.)",
    "Wrth borth mynedfa Parc Abermarlais mae maen diddorol, ac yn ôl traddodiad a adroddodd Mrs De Rutzen wrth yr awdur, yno y cynhaliodd Tywysogion Cymru gyngor rhyfel. Clywodd hefyd gan bobl yr ardal fod ysbryd gwraig mewn gwyn yn arfer crwydro’r fan. (Delwedd tudalen 327 wedi’i gwirio.)",
    url=_DAVU + "327")
CITES[_DHO] = src(
    "Davies, Folk-lore, 1911, pp. 99–100", "Davies, Llên Gwerin, 1911, tt. 99–100",
    _DAVT + "pp. 99–100", *_DAV,
    "Of the descendants of the Physicians of Myddfai: ‘Esgair Llaethdy, mentioned in the foregoing legend, was formerly in the possession of the above descendants, and so was Ty-newydd, near Myddfai, which was purchased by Mr. Holford, of Cilgwyn, from the Rev. Charles Lloyd, vicar of Llandefalle, Breconshire, who married a daughter of one of the Meddygon’.",
    "Am ddisgynyddion Meddygon Myddfai: bu Esgair Llaethdy gynt yn eiddo i’r disgynyddion hyn, a Thy-newydd ger Myddfai hefyd, a brynwyd gan Mr Holford o Gilgwyn gan y Parch. Charles Lloyd, ficer Llandyfalle yn Sir Frycheiniog, a oedd wedi priodi merch i un o’r Meddygon.",
    url=_DAVU + "99")
CITES[_AC] = src(
    "Archaeologia Cambrensis, 1859, p. 151", "Archaeologia Cambrensis, 1859, t. 151",
    "Archaeologia Cambrensis, 3rd series, vol. V, no. 18 (April 1859), p. 151, Query 83",
    "Cambrian Archaeological Association (scan on the Internet Archive)", "Cymdeithas Hynafiaethau Cymru (sgan ar yr Internet Archive)",
    "‘Query 83.—Myddfai.—Can any of your correspondents give a full, true, and particular account of the inscribed stone, or “St. Paul’s Marble,” removed about thirty years ago from Myddfai to Cilgwyn, Caermarthenshire? M. A.’",
    "Ymholiad 83, Myddfai: a all un o ohebwyr y cylchgrawn roi hanes llawn, cywir a manwl o’r maen arysgrifedig, neu ‘St. Paul’s Marble’, a symudwyd tua deng mlynedd ar hugain yn ôl o Fyddfai i Gilgwyn, Sir Gaerfyrddin? M. A.",
    url=_IA + "sim_archaeologia-cambrensis_1859-04_5_18")
CITES[_LSA] = src(
    "Lewis, 1834, ‘Llansadwrn’", "Lewis, 1834, ‘Llansadwrn’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, ‘Llansadwrn (Llan-sadwrn)’, hundred of Perveth, county of Carmarthen", *_LEW,
    "A parish 3 miles north-north-west of Llangadock, with 1221 inhabitants, ‘intersected by the turnpike road from Llandilo-Vawr, by the ford, to Llandovery’. ‘Abermarlais, the seat of Vice-Admiral Sir Thomas Foley, is a handsome modern mansion, erected by the present proprietor, on the site and from the ruins of an ancient mansion, which originally formed the baronial residence of Sir Rhys ab Thomas, and is noticed by Leland’. The church is dedicated to St. Sadwrn. ‘Lady Letitia Cornwallis, in 1739, bequeathed £400 for teaching poor children’.",
    "Plwyf 3 milltir i’r gogledd-gogledd-orllewin o Langadog, â 1221 o drigolion, a ffordd dyrpeg Llandeilo i Lanymddyfri yn ei groesi. Mae Abermarlais, cartref yr Is-Lyngesydd Syr Thomas Foley, yn blasty modern hardd a godwyd gan y perchennog presennol ar safle ac o adfeilion hen blasty a fu’n wreiddiol yn breswylfa farwnol Syr Rhys ap Thomas, ac a nodir gan Leland. Cysegrwyd yr eglwys i Sant Sadwrn. Yn 1739 gadawodd y Fonesig Letitia Cornwallis £400 (pedwar can punt) i ddysgu plant tlawd.",
    url=_IA + "topographicaldic12lewi")
CITES[_LMY] = src(
    "Lewis, 1834, ‘Mothvey (Myddvai)’", "Lewis, 1834, ‘Mothvey (Myddvai)’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, ‘Mothvey (Myddvai)’, hundred of Perveth, county of Carmarthen", *_LEW,
    "A parish 3 miles south of Llandovery with 1192 inhabitants, ‘situated on the turnpike road leading from Llandilo, through Llangadock to Llandovery’, ‘watered by the rivers Towy, Rhythan, Gwytherig, Sevin, Clydach, Bran, and Usk, which last river is said to have its source among the Black Mountains within its limits.’ ‘Kilgwyn, the seat of James Price Gwynne Holford, Esq., is an elegant and spacious mansion, beautifully situated on the banks of the river Sevin’. ‘A small woollen manufacture is carried on in the village ; and there are two king’s mills in the parish, Kilgwyn and Bran’. The church is dedicated to St. Michael; in the chancel is a stone to Dr. Morgan Owen, ‘promoted to the see of Llandaf in 1639’, who died in 1644; in the churchyard ‘an ancient yew tree, twenty-five feet, and a sycamore, fifty-four feet, in girth.’",
    "Plwyf 3 milltir i’r de o Lanymddyfri, â 1192 o drigolion, ar y ffordd dyrpeg o Landeilo drwy Langadog i Lanymddyfri, wedi’i ddyfrhau gan afonydd Tywi, Rhythan, Gwytherig, Sefin, Clydach, Brân a Wysg, a dywedir bod yr olaf yn tarddu ar y Mynydd Du o fewn ei ffiniau. Mae Cilgwyn, cartref James Price Gwynne Holford, yn blasty cain ac eang mewn lle hardd ar lannau afon Sefin. Mae gwaith gwlân bach yn y pentref, a dwy felin y brenin yn y plwyf, Cilgwyn a Brân. Cysegrwyd yr eglwys i Sant Mihangel; yn y gangell mae carreg i’r Dr Morgan Owen, a ddyrchafwyd yn esgob Llandaf yn 1639 ac a fu farw yn 1644; yn y fynwent mae hen ywen bum troedfedd ar hugain o gwmpas, a sycamorwydden hanner cant a phedair troedfedd.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLB] = src(
    "Lewis, 1834, ‘Llanvair ar y Bryn’", "Lewis, 1834, ‘Llanvair ar y Bryn’",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, ‘Llanvair ar y Bryn (Llan-vair-ar-y-bryn)’, hundred of Perveth, county of Carmarthen", *_LEW,
    "A parish with the hamlets of Rhandir Abbot, Rhandir Canol, Rhandir Isav and Rhandir Uchav, and 1485 inhabitants; the name, ‘signifying “the church of St. Mary on the hill,” is derived from the situation of its church on an eminence within the lines of a Roman station’. ‘In the hamlet of Rhandir Abbot are some extensive lead mines, the property of Earl Cawdor, situated near Pwll Pradog, a spot remarkable for the romantic scenery by which it is surrounded.’ ‘The Roman road called the Sarn Helen may be distinctly traced in several parts of its course through this parish’.",
    "Plwyf â threfgorddau Rhandir Abad, Rhandir Canol, Rhandir Isaf a Rhandir Uchaf, ac 1485 o drigolion; daw’r enw, sef eglwys y Santes Fair ar y bryn, o safle’r eglwys ar godiad tir o fewn llinellau gorsaf Rufeinig. Yn nhrefgordd Rhandir Abad mae gweithfeydd plwm helaeth, eiddo Iarll Cawdor, ger Pwll Pradog, lle nodedig am y golygfeydd rhamantus o’i gwmpas. Gellir olrhain y ffordd Rufeinig a elwir Sarn Helen yn glir mewn sawl rhan o’i chwrs drwy’r plwyf.",
    url=_IA + "topographicaldic12lewi")
CITES[_DRT] = src(
    "DWB, ‘Rhys ap Thomas’", "Y Bywgraffiadur, ‘Rhys ap Thomas’",
    "RHYS ap THOMAS, Sir (1449–1525), the chief Welsh supporter of Henry VII, by James Frederick Rees", *_DWB,
    "‘His father, Thomas ap Gruffudd, had strengthened the position of the family by his marriage to Elizabeth, daughter and heiress of Sir John Gruffydd of Abermarlais, who could claim descent from the Welsh princes.’ He joined Henry Tudor near Welshpool ‘with levies raised in the vale of Towy and was knighted for his services on the field of Bosworth (22 August 1485)’, and was made Knight of the Garter on 22 April 1505.",
    "Roedd ei dad, Thomas ap Gruffudd, wedi cryfhau safle’r teulu drwy briodi Elizabeth, merch ac aeres Syr John Gruffydd o Abermarlais, a allai hawlio ei bod yn disgyn o dywysogion Cymru. Ymunodd Rhys â Harri Tudur ger y Trallwng gyda milwyr a godwyd yn Nyffryn Tywi, ac fe’i hurddwyd yn farchog am ei wasanaeth ar faes Bosworth (22 Awst 1485); fe’i gwnaed yn Farchog y Gardas ar 22 Ebrill 1505.",
    url=_DWBU + "s-RHYS-APT-1449")
CITES[_DJO] = src(
    "DWB, ‘Thomas Johnes’", "Y Bywgraffiadur, ‘Thomas Johnes’",
    "JOHNES, THOMAS (1748–1816), landowner and man of letters, by Dafydd Jenkins", *_DWB,
    "Born at Ludlow, 20 August 1748 (O.S.), ‘eldest child of Thomas Johnes (died 1780, M.P. for Radnorshire, 1777-80), a descendant of Sir Thomas Johnes of Abermarlais, nephew of Sir Rhys ap Thomas’.",
    "Ganed yn Llwydlo, 20 Awst 1748 (yn ôl yr Hen Galendr), plentyn hynaf Thomas Johnes (bu farw 1780, aelod seneddol Sir Faesyfed 1777–80), a oedd yn disgyn o Syr Thomas Johnes o Abermarlais, nai i Syr Rhys ap Thomas.",
    url=_DWBU + "s-JOHN-THO-1748")
CITES[_DTE] = src(
    "DWB, ‘Thomas Edwards (Twm o’r Nant)’", "Y Bywgraffiadur, ‘Thomas Edwards (Twm o’r Nant)’",
    "EDWARDS, THOMAS (Twm o’r Nant; 1739–1810), poet and writer of interludes", *_DWB,
    "Surety for a bankrupt uncle, ‘This time he betook himself to South Wales, where he maintained himself and his family by timber hauling at Abermarlais and other places, farming a turnpike gate, and later keeping an inn at Llandilo. On his return to North Wales in 1786 he had to fall back once again on interlude acting’.",
    "Wedi mynd yn feichiau dros ewythr a aeth yn fethdalwr, aeth i’r De y tro hwn, lle cynhaliodd ei hun a’i deulu drwy gario coed yn Abermarlais a mannau eraill, ffermio tollborth, ac wedyn cadw tafarn yn Llandeilo. Pan ddychwelodd i’r Gogledd yn 1786 bu’n rhaid iddo droi eto at chwarae anterliwtiau.",
    url=_DWBU + "s-EDWA-THO-1739")


# ---------- the page ----------
LONG["stones-of-abermarlais-cilgwyn-and-garn-fawr"] = _page([
    ("In the country of the upper Tywi, between Llangadog, Myddfai and Llandovery and up into the hills beyond, four standing stones are written into Coflein, the national record of the historic places of Wales kept by the Royal Commission on the Ancient and Historical Monuments of Wales. The greatest stands at the gate of Abermarlais, the old house of Sir Rhys ap Thomas, under the names Careg Fawr and Maen Cilan. The second, called Sythfaen and St Paul’s Marble, was carried to Cilgwyn near Myddfai in 1825 and carries an inscription saying so. The third, Garreg Garn Fawr, stands in the hills north of Llandovery, and the fourth is a quartz boulder beside two round barrows on the moor at Pencerrigdiddos. This page tells what the records, the old writers and the people of the district have said of each stone and of the Cymraeg (Welsh) country round it.[[cite:" + _ALL4 + "," + _LSA + "]]",
     "Yng ngwlad Tywi uchaf, rhwng Llangadog, Myddfai a Llanymddyfri ac i fyny i’r bryniau y tu hwnt, mae pedwar maen hir wedi’u cofnodi yn Coflein, cofnod cenedlaethol lleoedd hanesyddol Cymru a gedwir gan Gomisiwn Brenhinol Henebion Cymru. Saif y mwyaf wrth borth Abermarlais, hen gartref Syr Rhys ap Thomas, dan yr enwau Careg Fawr a Maen Cilan. Cludwyd yr ail, a elwir yn Sythfaen ac yn ‘St Paul’s Marble’, i Gilgwyn ger Myddfai yn 1825, ac mae arysgrif arno sy’n dweud hynny. Saif y trydydd, Garreg Garn Fawr, yn y bryniau i’r gogledd o Lanymddyfri, a chlogfaen cwarts yw’r pedwerydd, wrth ymyl dau grug crwn ar y rhos ym Mhencerrigdiddos. Mae’r dudalen hon yn adrodd yr hyn a ddywedodd y cofnodion, yr hen awduron a phobl yr ardal am bob maen ac am y wlad Gymraeg o’i gwmpas.[[cite:" + _ALL4 + "," + _LSA + "]]"),
    ("|| Kind | Four single standing stones[[cite:" + _ALL4 + "]]",
     "|| Math | Pedwar maen hir unigol[[cite:" + _ALL4 + "]]"),
    ("|| Stones | Careg Fawr or Maen Cilan, Abermarlais (NPRN 304023); Cilgwyn Standing Stone, Sythfaen or St Paul’s Marble (NPRN 304519); Garreg Garn Fair or Carreg Garn Fawr (NPRN 304536); Pencerrigdiddos Standing Stone (NPRN 404901)[[cite:" + _ALL4 + "]]",
     "|| Meini | Careg Fawr neu Maen Cilan, Abermarlais (NPRN 304023); Maen Hir Cilgwyn, Sythfaen neu ‘St Paul’s Marble’ (NPRN 304519); Garreg Garn Fair neu Garreg Garn Fawr (NPRN 304536); Maen Hir Pencerrigdiddos (NPRN 404901)[[cite:" + _ALL4 + "]]"),
    ("|| Scheduled | None of the four is a scheduled monument; no Cadw number[[cite:" + _ALL4 + "]]",
     "|| Rhestredig | Nid yw’r un o’r pedwar yn heneb gofrestredig; dim rhif Cadw[[cite:" + _ALL4 + "]]"),
    ("|| Where | Llansadwrn, Myddfai, Llanfair-ar-y-bryn and the hills of Caeo, Carmarthenshire[[cite:" + _LSA + "," + _LMY + "," + _LLB + "," + _CP + "]]",
     "|| Ble | Llansadwrn, Myddfai, Llanfair-ar-y-bryn a bryniau Caeo, Sir Gaerfyrddin[[cite:" + _LSA + "," + _LMY + "," + _LLB + "," + _CP + "]]"),
    ("|| Sizes | Maen Cilan 2.6 m high, 2.4 m wide, 1.6 m thick; Garreg Garn Fawr 0.9 m high; Pencerrigdiddos 0.6 m high; Cilgwyn 1.2 m wide, 1.0 m thick[[cite:" + _ALL4 + "]]",
     "|| Maint | Maen Cilan 2.6 m o uchder, 2.4 m o led, 1.6 m o drwch; Garreg Garn Fawr 0.9 m o uchder; Pencerrigdiddos 0.6 m o uchder; Cilgwyn 1.2 m o led, 1.0 m o drwch[[cite:" + _ALL4 + "]]"),
    ("|| Date | Bronze Age for Pencerrigdiddos; unknown for Maen Cilan and Garreg Garn Fawr; post-medieval for the Cilgwyn stone, set up there in 1825[[cite:" + _ALL4 + "]]",
     "|| Dyddiad | O’r Oes Efydd i Bencerrigdiddos; anhysbys i Faen Cilan a Garreg Garn Fawr; ôl-ganoloesol i faen Cilgwyn, a osodwyd yno yn 1825[[cite:" + _ALL4 + "]]"),

    ("## Where Are the Four Stones?",
     "## Ble Mae’r Pedwar Maen?"),
    ("The four stones are spread over a wide stretch of the upper Tywi. Maen Cilan stands at the entrance to Abermarlais park in the parish of Llansadwrn, which Samuel Lewis placed in 1834 three miles north-north-west of Llangadog, ‘intersected by the turnpike road from Llandilo-Vawr, by the ford, to Llandovery’. That road is the old highway along the vale, and Charles Harper, who described it in 1905 in his book on the road to Milford Haven, found the stone close to Llanwrda, ‘just where the road passes the site of the old Abermarlais Toll-gate’. The Cilgwyn stone stands 3.3 miles east of Maen Cilan, across the Tywi in the parish of Myddfai, in the grounds of the house to which it was brought in 1825.[[cite:" + _LSA + "," + _HAR + "," + _CC + "," + _CG + "]]",
     "Mae’r pedwar maen wedi’u gwasgaru dros ddarn eang o Dywi uchaf. Saif Maen Cilan wrth fynedfa parc Abermarlais ym mhlwyf Llansadwrn, a osododd Samuel Lewis yn 1834 dair milltir i’r gogledd-gogledd-orllewin o Langadog, a ffordd dyrpeg Llandeilo i Lanymddyfri yn ei groesi. Hen briffordd y dyffryn yw’r ffordd honno, a chafodd Charles Harper, a’i disgrifiodd yn 1905 yn ei lyfr ar y ffordd i Aberdaugleddau, y maen yn agos at Lanwrda, yn union lle mae’r ffordd yn mynd heibio i safle hen dollborth Abermarlais. Saif maen Cilgwyn 3.3 milltir i’r dwyrain o Faen Cilan, dros afon Tywi ym mhlwyf Myddfai, yn nhiroedd y plasty y daethpwyd ag ef iddo yn 1825.[[cite:" + _LSA + "," + _HAR + "," + _CC + "," + _CG + "]]"),
    ("The other two stand far to the north, in the hill country above Llandovery. Garreg Garn Fawr is 10.5 miles north-east of Maen Cilan and 8.6 miles north-north-east of Cilgwyn, in the parish of Llanfair-ar-y-bryn, the parish which Lewis described as made up of the four hamlets of Rhandir Abbot, Rhandir Canol, Rhandir Isav and Rhandir Uchav. The quartz boulder at Pencerrigdiddos lies 5.0 miles west of Garreg Garn Fawr and 8.8 miles north of Maen Cilan, high on open moorland in the hills of Caeo, at 395 metres above the sea. Lewis counted the Sarn Helen, the Roman road, among the old works of Llanfair-ar-y-bryn, and Fenton found the same road crossing the demesne of Abermarlais, so that one old road links the parish of Garreg Garn Fawr with the vale where Maen Cilan stands.[[cite:" + _CF2 + "," + _CP + "," + _LLB + "," + _FMC + "]]",
     "Saif y ddau arall ymhell i’r gogledd, yn y wlad fryniog uwchben Llanymddyfri. Mae Garreg Garn Fawr 10.5 milltir i’r gogledd-ddwyrain o Faen Cilan ac 8.6 milltir i’r gogledd-gogledd-ddwyrain o Gilgwyn, ym mhlwyf Llanfair-ar-y-bryn, y plwyf a oedd, yn ôl Lewis, yn cynnwys pedair trefgordd, Rhandir Abad, Rhandir Canol, Rhandir Isaf a Rhandir Uchaf. Mae clogfaen cwarts Pencerrigdiddos 5.0 milltir i’r gorllewin o Garreg Garn Fawr ac 8.8 milltir i’r gogledd o Faen Cilan, yn uchel ar rostir agored ym mryniau Caeo, 395 metr uwchben y môr. Rhestrodd Lewis Sarn Helen, y ffordd Rufeinig, ymhlith hen weithiau Llanfair-ar-y-bryn, a chafodd Fenton yr un ffordd yn croesi stad Abermarlais, fel bod un hen ffordd yn cysylltu plwyf Garreg Garn Fawr â’r dyffryn lle saif Maen Cilan.[[cite:" + _CF2 + "," + _CP + "," + _LLB + "]]"),

    ("## Maen Cilan at the Gate of Abermarlais",
     "## Maen Cilan wrth Borth Abermarlais"),
    ("The largest of the four is the stone at the gate. Coflein files it under two names, Careg Fawr, the great stone, and Maen Cilan, and John Wiles wrote its record on 25 February 2002 from the Ordnance Survey’s card: ‘Standing stone, 2.6m high, 2.4m wide and 1.6m thick, set at the entrance to Abermarlais park. Not thought to be in its original position.’ Harper described it a century earlier and gave it in the measure of his day: ‘within the entrance of that park, is a standing stone, some ten feet in height, overshadowed by a yew tree.’ He wrote too that the ‘Maesgoed’ inn of the coaching days had gone, and that coarse flannels had once been made in the mills by the Tywi at Llanwrda close by.[[cite:" + _CC + "," + _HAR + "]]",
     "Y mwyaf o’r pedwar yw’r maen wrth y porth. Mae Coflein yn ei ffeilio dan ddau enw, Careg Fawr a Maen Cilan, ac ysgrifennodd John Wiles ei gofnod ar 25 Chwefror 2002 o gerdyn yr Arolwg Ordnans: maen hir, 2.6 metr o uchder, 2.4 metr o led ac 1.6 metr o drwch, wedi’i osod wrth fynedfa parc Abermarlais, ac ni chredir ei fod yn ei safle gwreiddiol. Disgrifiodd Harper ef ganrif ynghynt a’i roi ym mesur ei oes ei hun: o fewn mynedfa’r parc, meddai, mae maen hir tua deg troedfedd o uchder, dan gysgod ywen. Ysgrifennodd hefyd fod tafarn y ‘Maesgoed’ o oes y goets fawr wedi diflannu, a bod gwlanen fras wedi’i gwneud gynt ym melinau Llanwrda ar lan afon Tywi gerllaw.[[cite:" + _CC + "," + _HAR + "]]"),
    ("The name Maen Cilan appears in the journal of Richard Fenton, the Pembrokeshire historian, who toured the district as the guest of Admiral Thomas Foley of Abermarlais. After a day on the hills of Llansadwrn he added a note: ‘N.B.—Mr. Williams told me that the great Stone we dug about is called Maen Cilan.’ On another day Fenton called on Mr Williams, the vicar of Llansadwrn, whose church he called ‘the Parish Church of the venerable mansion of Abermarlais’. Fenton heard of another stone too. Admiral Foley told him that a Mr Hopkins ‘remembers a stone somewhere near the Marlais, with a hole in it, through which people could shake hands.’ Fenton’s journal was printed by the Cambrian Archaeological Association in 1917.[[cite:" + _FMC + "," + _FAB + "]]",
     "Mae’r enw Maen Cilan i’w gael yn nyddiadur Richard Fenton, hanesydd Sir Benfro, a deithiodd yr ardal yn westai i’r Llyngesydd Thomas Foley o Abermarlais. Ar ôl diwrnod ar fryniau Llansadwrn ychwanegodd nodyn: dywedodd Mr Williams wrtho mai Maen Cilan yw enw’r maen mawr y buont yn cloddio o’i gwmpas. Ddiwrnod arall galwodd Fenton ar Mr Williams, ficer Llansadwrn, a’i eglwys, yng ngeiriau Fenton, oedd eglwys plwyf plasty hybarch Abermarlais. Clywodd Fenton am faen arall hefyd. Dywedodd y Llyngesydd Foley wrtho fod rhyw Mr Hopkins yn cofio maen yn rhywle ger y Marlais, â thwll ynddo y gallai pobl ysgwyd llaw drwyddo. Argraffwyd dyddiadur Fenton gan Gymdeithas Hynafiaethau Cymru yn 1917.[[cite:" + _FMC + "," + _FAB + "]]"),
    ("The people of the district kept a story of their own about the stone at the gate. Jonathan Ceredig Davies gathered the folk-lore of west and mid Wales and printed it in 1911, and under the heading Abermarlais he wrote: ‘At the entrance gate of Abermarlais Park there is an interesting stone, near which, according to a tradition related to me by Mrs. De Rutzen, the Welsh Princes held a council’ of war. He added that he ‘was also informed by people in the neighbourhood that the spot was once haunted by the ghost of a lady in white.’ So the stone at the gate of Abermarlais is remembered in the tradition of the district as the meeting place of the princes of Wales, at the door of a house whose heiress, as the next part tells, could claim descent from those same princes.[[cite:" + _DRU + "]]",
     "Cadwodd pobl yr ardal eu stori eu hunain am y maen wrth y porth. Casglodd Jonathan Ceredig Davies lên gwerin gorllewin a chanolbarth Cymru a’i hargraffu yn 1911, a than y pennawd Abermarlais ysgrifennodd fod maen diddorol wrth borth mynedfa Parc Abermarlais, ac yn ôl traddodiad a adroddodd Mrs De Rutzen wrtho, mai yno y cynhaliodd Tywysogion Cymru gyngor rhyfel. Ychwanegodd iddo glywed hefyd gan bobl yr ardal fod ysbryd gwraig mewn gwyn yn arfer crwydro’r fan. Felly cofir y maen wrth borth Abermarlais yn nhraddodiad yr ardal fel man cyfarfod tywysogion Cymru, wrth ddrws plasty y gallai ei aeres, fel yr adrodda’r rhan nesaf, hawlio ei bod yn disgyn o’r un tywysogion.[[cite:" + _DRU + "]]"),

    ("## Abermarlais and Sir Rhys ap Thomas",
     "## Abermarlais a Syr Rhys ap Thomas"),
    ("The house behind the gate was one of the great houses of south Wales. The Dictionary of Welsh Biography tells that Thomas ap Gruffudd ‘had strengthened the position of the family by his marriage to Elizabeth, daughter and heiress of Sir John Gruffydd of Abermarlais, who could claim descent from the Welsh princes.’ Their son was Sir Rhys ap Thomas, the chief Welsh supporter of Henry Tudor. He joined Henry near Welshpool ‘with levies raised in the vale of Towy and was knighted for his services on the field of Bosworth (22 August 1485)’, and in 1505 he was made a Knight of the Garter. Lewis wrote that Abermarlais ‘originally formed the baronial residence of Sir Rhys ab Thomas, and is noticed by Leland’. His life is told on its own page.[[cite:" + _DRT + "," + _LSA + "]]",
     "Roedd y plasty y tu ôl i’r porth yn un o blastai mawr de Cymru. Mae’r Bywgraffiadur Cymreig yn adrodd bod Thomas ap Gruffudd wedi cryfhau safle’r teulu drwy briodi Elizabeth, merch ac aeres Syr John Gruffydd o Abermarlais, a allai hawlio ei bod yn disgyn o dywysogion Cymru. Eu mab oedd Syr Rhys ap Thomas, prif gefnogwr Harri Tudur yng Nghymru. Ymunodd â Harri ger y Trallwng gyda milwyr a godwyd yn Nyffryn Tywi, ac fe’i hurddwyd yn farchog am ei wasanaeth ar faes Bosworth ar 22 Awst 1485; yn 1505 fe’i gwnaed yn Farchog y Gardas. Ysgrifennodd Lewis mai Abermarlais oedd preswylfa farwnol Syr Rhys ap Thomas yn wreiddiol, a bod Leland yn ei nodi. Adroddir ei hanes ar ei dudalen ei hun.[[cite:" + _DRT + "," + _LSA + "]]"),
    ("The family stayed at Abermarlais after him. The Dictionary of Welsh Biography names Sir Thomas Johnes of Abermarlais as a nephew of Sir Rhys ap Thomas, and from him came Thomas Johnes, born in 1748, who made the estate of Hafod in Ceredigion famous. In the eighteenth century Lady Letitia Cornwallis of Abermarlais left money for the children of the district. Lewis recorded that in 1739 she ‘bequeathed £400 for teaching poor children’, and Fenton found her school at Llanwrda, where the parson’s house was ‘the Schoolhouse, endowed with £73 a year by a Miss Letitia Cornwallis of Abermarlais’, a school ‘for the Education of all children within that Parish, boys and girls.’[[cite:" + _DJO + "," + _LSA + "," + _FLW + "]]",
     "Arhosodd y teulu yn Abermarlais ar ei ôl. Mae’r Bywgraffiadur Cymreig yn enwi Syr Thomas Johnes o Abermarlais yn nai i Syr Rhys ap Thomas, ac ohono ef y daeth Thomas Johnes, a aned yn 1748, a wnaeth stad yr Hafod yng Ngheredigion yn enwog. Yn y ddeunawfed ganrif gadawodd y Fonesig Letitia Cornwallis o Abermarlais arian i blant yr ardal. Cofnododd Lewis iddi adael £400 (pedwar can punt) yn 1739 i ddysgu plant tlawd, a chafodd Fenton ei hysgol yn Llanwrda, lle’r oedd tŷ’r person yn ysgoldy a waddolwyd â £73 (saith deg tair punt) y flwyddyn gan Miss Letitia Cornwallis o Abermarlais, ysgol ar gyfer addysgu holl blant y plwyf, yn fechgyn ac yn ferched.[[cite:" + _DJO + "," + _LSA + "," + _FLW + "]]"),
    ("Work in timber brought one of the great writers of Wales to Abermarlais. The Dictionary of Welsh Biography tells that Thomas Edwards, Twm o’r Nant, the poet of the interludes, fell into debt after standing surety for an uncle, and ‘betook himself to South Wales, where he maintained himself and his family by timber hauling at Abermarlais and other places, farming a turnpike gate, and later keeping an inn at Llandilo.’ He went home to north Wales in 1786. By 1809 Abermarlais was the home of Admiral Thomas Foley. Lewis wrote in 1834 that the house of Vice-Admiral Sir Thomas Foley was ‘a handsome modern mansion, erected by the present proprietor, on the site and from the ruins of an ancient mansion’.[[cite:" + _DTE + "," + _LSA + "," + _FAB + "]]",
     "Daeth gwaith coed ag un o lenorion mawr Cymru i Abermarlais. Mae’r Bywgraffiadur Cymreig yn adrodd i Thomas Edwards, Twm o’r Nant, bardd yr anterliwtiau, fynd i ddyled ar ôl mynd yn feichiau dros ewythr, ac iddo fynd i’r De, lle cynhaliodd ei hun a’i deulu drwy gario coed yn Abermarlais a mannau eraill, ffermio tollborth, ac wedyn cadw tafarn yn Llandeilo. Aeth adref i’r Gogledd yn 1786. Erbyn 1809 Abermarlais oedd cartref y Llyngesydd Thomas Foley. Ysgrifennodd Lewis yn 1834 fod tŷ’r Is-Lyngesydd Syr Thomas Foley yn blasty modern hardd, a godwyd gan y perchennog presennol ar safle ac o adfeilion hen blasty.[[cite:" + _DTE + "," + _LSA + "," + _FAB + "]]"),
    ("Fenton saw the park as the old house was giving way to the new. On Tuesday 20 June 1809 he ‘Set off after Breakfast with my host, the Admiral’, and went ‘through the old Park of Abermarlais, which appeared to have been well wooded by the old Stools, and to have been planted in Rows near the House, which had a bowling Green before it, and a piece of Water.’ He noted that ‘The Admiral’s young plantations’ were ‘amazingly thriving’. Another day he rode out with the Admiral’s tenant to see the Sarn Helen, the Roman road, which he found ‘visible over all the lower part of the Admiral’s Demesne, to the left of the present Turnpike road’.[[cite:" + _FAB + "," + _FMC + "]]",
     "Gwelodd Fenton y parc pan oedd yr hen blasty yn ildio i’r newydd. Ddydd Mawrth, 20 Mehefin 1809, cychwynnodd ar ôl brecwast gyda’i letywr, y Llyngesydd, a mynd drwy hen barc Abermarlais, a fu’n goediog iawn yn ôl yr hen fonion, ac a blannwyd yn rhesi ger y tŷ, â lawnt fowlio o’i flaen a llyn bach. Nododd fod planhigfeydd ifanc y Llyngesydd yn ffynnu’n rhyfeddol. Ddiwrnod arall marchogodd gyda thenant y Llyngesydd i weld Sarn Helen, y ffordd Rufeinig, a’i chael i’w gweld dros holl ran isaf stad y Llyngesydd, i’r chwith o’r ffordd dyrpeg.[[cite:" + _FAB + "," + _FMC + "]]"),

    ("## St Paul’s Marble at Cilgwyn",
     "## ‘St Paul’s Marble’ yng Nghilgwyn"),
    ("The second stone carries its own story cut into its face. Coflein files it as the Cilgwyn standing stone, with the names Sythfaen, the upright stone, and St Paul’s Marble, and gives it as 1.2 metres wide and 1.0 metre thick. John Wiles wrote in 2007 that ‘It was moved here (from SN781306) in 1825 to ornament the grounds of Cilgwyn House’, and that it is shown on the first edition of the Ordnance Survey’s county map of 1887. That first place lies 2.1 miles east of Cilgwyn. The inscription reads, line by line: ‘ST PAUL’S MARBLE / FROM PENTWYN FARM / PROPERTY OF / J J HOLFORD ESQ / PLACED HERE / 10th MARCH 1825 / BY J J H JUN’R’. So the stone came from the farm of Pentwyn, and the younger J. J. Holford set it up at Cilgwyn and dated it.[[cite:" + _CG + "]]",
     "Mae stori’r ail faen wedi’i thorri yn ei wyneb. Mae Coflein yn ei ffeilio fel maen hir Cilgwyn, â’r enwau Sythfaen a ‘St Paul’s Marble’, ac yn ei roi yn 1.2 metr o led ac 1.0 metr o drwch. Ysgrifennodd John Wiles yn 2007 i’r maen gael ei symud yma (o SN781306) yn 1825 i harddu tiroedd Tŷ Cilgwyn, a’i fod i’w weld ar argraffiad cyntaf map sirol yr Arolwg Ordnans yn 1887. Mae’r lle cyntaf hwnnw 2.1 milltir i’r dwyrain o Gilgwyn. Mae’r arysgrif yn darllen, fesul llinell: ‘ST PAUL’S MARBLE / FROM PENTWYN FARM / PROPERTY OF / J J HOLFORD ESQ / PLACED HERE / 10th MARCH 1825 / BY J J H JUN’R’, sef ‘St Paul’s Marble, o Fferm Pentwyn, eiddo J. J. Holford, Yswain, a osodwyd yma 10 Mawrth 1825 gan J. J. H. yr ieuengaf’. Felly daeth y maen o fferm Pentwyn, a’r J. J. Holford ieuengaf a’i gosododd yng Nghilgwyn a’i ddyddio.[[cite:" + _CG + "]]"),
    ("!! mon-st-pauls-marble-cilgwyn", "!! mon-st-pauls-marble-cilgwyn"),
    ("The name of St Paul held to the stone after it was moved. In April 1859 a correspondent signing as ‘M. A.’ sent a question to the journal Archaeologia Cambrensis: ‘Can any of your correspondents give a full, true, and particular account of the inscribed stone, or “St. Paul’s Marble,” removed about thirty years ago from Myddfai to Cilgwyn, Caermarthenshire?’ The journal printed it as Query 83 under the heading Myddfai. The house that received the stone was the home of the Holfords. Lewis wrote in 1834: ‘Kilgwyn, the seat of James Price Gwynne Holford, Esq., is an elegant and spacious mansion, beautifully situated on the banks of the river Sevin’, in grounds that were, in his words, ‘tastefully laid out’.[[cite:" + _AC + "," + _LMY + "]]",
     "Glynodd enw Sant Paul wrth y maen ar ôl ei symud. Yn Ebrill 1859 anfonodd gohebydd a arwyddai fel ‘M. A.’ gwestiwn i’r cylchgrawn Archaeologia Cambrensis: a allai un o’r gohebwyr roi hanes llawn, cywir a manwl o’r maen arysgrifedig, neu ‘St. Paul’s Marble’, a symudwyd tua deng mlynedd ar hugain ynghynt o Fyddfai i Gilgwyn yn Sir Gaerfyrddin? Argraffodd y cylchgrawn ef fel Ymholiad 83 dan y pennawd Myddfai. Cartref teulu Holford oedd y plasty a dderbyniodd y maen. Ysgrifennodd Lewis yn 1834 fod Cilgwyn, cartref James Price Gwynne Holford, yn blasty cain ac eang mewn lle hardd ar lannau afon Sefin, a’i diroedd, yn ei eiriau ef, wedi’u trefnu’n chwaethus.[[cite:" + _AC + "," + _LMY + "]]"),
    ("The Holfords of Cilgwyn bought land once held by the descendants of the Physicians of Myddfai, the healers whose line the old story of the district traces to the Lady of Llyn y Fan Fach. Davies wrote in 1911 that the farm of Esgair Llaethdy ‘was formerly in the possession of the above descendants, and so was Ty-newydd, near Myddfai, which was purchased by Mr. Holford, of Cilgwyn, from the Rev. Charles Lloyd, vicar of Llandefalle, Breconshire, who married a daughter of one of the Meddygon’. The story of the physicians and their remedies is told on its own page, and the lady of the lake on hers.[[cite:" + _DHO + "]]",
     "Prynodd teulu Holford o Gilgwyn dir a fu gynt yn eiddo i ddisgynyddion Meddygon Myddfai, y meddygon y mae hen stori’r ardal yn olrhain eu llinach i Forwyn Llyn y Fan Fach. Ysgrifennodd Davies yn 1911 fod fferm Esgair Llaethdy gynt yn eiddo i’r disgynyddion hynny, a Thy-newydd ger Myddfai hefyd, a brynwyd gan Mr Holford o Gilgwyn gan y Parch. Charles Lloyd, ficer Llandyfalle yn Sir Frycheiniog, a oedd wedi priodi merch i un o’r Meddygon. Adroddir hanes y meddygon a’u meddyginiaethau ar eu tudalen eu hunain, a hanes morwyn y llyn ar ei thudalen hithau.[[cite:" + _DHO + "]]"),

    ("## Myddfai in 1834",
     "## Myddfai yn 1834"),
    ("The parish round the Cilgwyn stone is a land of many waters. Lewis wrote that Myddfai lay three miles south of Llandovery and was ‘watered by the rivers Towy, Rhythan, Gwytherig, Sevin, Clydach, Bran, and Usk, which last river is said to have its source among the Black Mountains within its limits.’ He counted 1,192 people, in an Upper and a Lower division, and placed the parish on the turnpike road from Llandeilo through Llangadog to Llandovery. ‘A small woollen manufacture is carried on in the village’, he noted, and the parish had two mills of the king, Cilgwyn and Bran. The church is dedicated to St Michael, so that the parish was sometimes called ‘Llanvihangel Myddvai’. In its chancel, Lewis wrote, is a stone to the memory of Dr Morgan Owen, who was ‘promoted to the see of Llandaf in 1639’ and died in 1644, and in the churchyard stood ‘an ancient yew tree, twenty-five feet, and a sycamore, fifty-four feet, in girth.’[[cite:" + _LMY + "]]",
     "Gwlad llawer o ddyfroedd yw’r plwyf o gwmpas maen Cilgwyn. Ysgrifennodd Lewis fod Myddfai dair milltir i’r de o Lanymddyfri, wedi’i ddyfrhau gan afonydd Tywi, Rhythan, Gwytherig, Sefin, Clydach, Brân a Wysg, a dywedir bod yr olaf yn tarddu ar y Mynydd Du o fewn ei ffiniau. Cyfrifodd 1,192 o bobl, mewn rhan Uchaf a rhan Isaf, a gosododd y plwyf ar y ffordd dyrpeg o Landeilo drwy Langadog i Lanymddyfri. Nododd fod gwaith gwlân bach yn y pentref, a bod gan y plwyf ddwy felin y brenin, Cilgwyn a Brân. Cysegrwyd yr eglwys i Sant Mihangel, fel y gelwid y plwyf weithiau yn ‘Llanvihangel Myddvai’. Yn ei changell, meddai Lewis, mae carreg er cof am y Dr Morgan Owen, a ddyrchafwyd yn esgob Llandaf yn 1639 ac a fu farw yn 1644, ac yn y fynwent safai hen ywen bum troedfedd ar hugain o gwmpas, a sycamorwydden hanner cant a phedair troedfedd.[[cite:" + _LMY + "]]"),

    ("## Garreg Garn Fawr in Llanfair-ar-y-bryn",
     "## Garreg Garn Fawr yn Llanfair-ar-y-bryn"),
    ("The third stone stands in the hills of Llanfair-ar-y-bryn. Coflein files it as Garreg Garn Fair and Carreg Garn Fawr, the stone of the great cairn, and John Wiles wrote its record on 25 March 2002 from the Ordnance Survey’s card: ‘A striking monolith, having distinctive veins of quartz, 0.9m high, by 0.6m, by 0.5m.’ It ‘Stands 50 yards to the N of Garn Fawr/Garn Fair’, the cairn recorded in Coflein under its own number and named in the stone’s title.[[cite:" + _CF2 + "]]",
     "Saif y trydydd maen ym mryniau Llanfair-ar-y-bryn. Mae Coflein yn ei ffeilio fel Garreg Garn Fair a Charreg Garn Fawr, maen y garn fawr, ac ysgrifennodd John Wiles ei gofnod ar 25 Mawrth 2002 o gerdyn yr Arolwg Ordnans: monolith trawiadol â gwythiennau amlwg o gwarts, 0.9 metr o uchder, wrth 0.6 metr, wrth 0.5 metr. Saif 50 llath i’r gogledd o Garn Fawr neu Garn Fair, y garnedd a gofnodir yn Coflein dan ei rhif ei hun ac a enwir yn nheitl y maen.[[cite:" + _CF2 + "]]"),
    ("!! mon-garreg-garn-fawr", "!! mon-garreg-garn-fawr"),
    ("Lewis described the parish in 1834. Its name, ‘signifying “the church of St. Mary on the hill,” is derived from the situation of its church on an eminence within the lines of a Roman station’, by Llandovery, and it was made up of the four hamlets of Rhandir Abbot, Rhandir Canol, Rhandir Isav and Rhandir Uchav, with 1,485 people. The hills held a wealth of their own: ‘In the hamlet of Rhandir Abbot are some extensive lead mines, the property of Earl Cawdor, situated near Pwll Pradog, a spot remarkable for the romantic scenery by which it is surrounded.’ And the Romans had left their road here as at Abermarlais, for ‘The Roman road called the Sarn Helen may be distinctly traced in several parts of its course through this parish’.[[cite:" + _LLB + "]]",
     "Disgrifiodd Lewis y plwyf yn 1834. Daw ei enw, sef eglwys y Santes Fair ar y bryn, o safle ei eglwys ar godiad tir o fewn llinellau gorsaf Rufeinig ger Llanymddyfri, ac roedd yn cynnwys pedair trefgordd Rhandir Abad, Rhandir Canol, Rhandir Isaf a Rhandir Uchaf, â 1,485 o bobl. Roedd gan y bryniau eu cyfoeth eu hunain: yn nhrefgordd Rhandir Abad, meddai, mae gweithfeydd plwm helaeth, eiddo Iarll Cawdor, ger Pwll Pradog, lle nodedig am y golygfeydd rhamantus o’i gwmpas. A gadawodd y Rhufeiniaid eu ffordd yma fel yn Abermarlais, oherwydd gellir olrhain y ffordd Rufeinig a elwir Sarn Helen yn glir mewn sawl rhan o’i chwrs drwy’r plwyf.[[cite:" + _LLB + "]]"),

    ("## The Quartz Boulder at Pencerrigdiddos",
     "## Clogfaen Cwarts Pencerrigdiddos"),
    ("The fourth stone lies highest of all. David Leighton of the Royal Commission came to it on 9 June 2006 and wrote: ‘A quartz boulder is located on a gentle SE-facing slope at 395m above OD close to two round barrows on open moorland just outside the limit of enclosed land.’ The boulder lies 17 metres east of the northern of the two barrows and measures 1.15 metres from north to south, 0.75 metres across and 0.6 metres high. On its eastern side the ground has been scooped into a hollow 1 metre long, 0.6 metres wide and 0.2 metres deep, which he put down to ‘presumably erosion by grazing sheep’. Coflein gives the stone to the Bronze Age, the only one of the four that it dates to prehistory.[[cite:" + _CP + "]]",
     "Mae’r pedwerydd maen yn gorwedd uchaf oll. Daeth David Leighton o’r Comisiwn Brenhinol ato ar 9 Mehefin 2006 ac ysgrifennu bod clogfaen cwarts ar lethr esmwyth yn wynebu’r de-ddwyrain, 395 metr uwchben lefel y môr, yn agos at ddau grug crwn ar rostir agored ychydig y tu allan i ffin y tir caeedig. Mae’r clogfaen 17 metr i’r dwyrain o’r mwyaf gogleddol o’r ddau grug ac yn mesur 1.15 metr o’r gogledd i’r de, 0.75 metr ar draws a 0.6 metr o uchder. Ar ei ochr ddwyreiniol mae’r ddaear wedi’i chafnu yn bant 1 metr o hyd, 0.6 metr o led a 0.2 metr o ddyfnder, a briodolodd i erydu gan ddefaid yn pori yn ôl pob tebyg. Mae Coflein yn rhoi’r maen i’r Oes Efydd, yr unig un o’r pedwar y mae’n ei ddyddio i’r cyfnod cynhanesyddol.[[cite:" + _CP + "]]"),
    ("!! mon-pencerrigdiddos-moor", "!! mon-pencerrigdiddos-moor"),
    ("A round barrow is a mound heaped over a burial, and Coflein records the northern of the two under its own number. The boulder is filed beside them as a standing stone, so that at Pencerrigdiddos a stone of quartz and two burial mounds keep company on the moor. The hills of Cilycwm and Mynydd Mallaen lie close by, and their own standing stones and cairns are told on their own page.[[cite:" + _CP + "]]",
     "Twmpath a godwyd dros gladdedigaeth yw crug crwn, ac mae Coflein yn cofnodi’r mwyaf gogleddol o’r ddau dan ei rif ei hun. Mae’r clogfaen wedi’i ffeilio wrth eu hymyl fel maen hir, fel bod maen o gwarts a dau dwmpath claddu yn cadw cwmni ar y rhos ym Mhencerrigdiddos. Mae bryniau Cil-y-cwm a Mynydd Mallaen gerllaw, ac adroddir hanes eu meini hirion a’u carneddau hwy ar eu tudalen eu hunain.[[cite:" + _CP + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("The dates in the records differ from stone to stone. Coflein gives the Pencerrigdiddos boulder to the Bronze Age. For Maen Cilan and Garreg Garn Fawr it gives the period as unknown, and for the Cilgwyn stone it gives the post-medieval period, the age in which it was carried to Cilgwyn and set up with its inscription of 1825. The record of Maen Cilan adds that it is ‘Not thought to be in its original position’, and the Cilgwyn stone, by its own words, came from Pentwyn Farm. So the Cilgwyn stone was carried by later hands to ornament the grounds of a great house, and the stone at the gate of another great house is not thought to stand where it was first raised. The neighbouring pages tell the monuments of Llangadog and Llandovery across the vale, the standing stones of Myddfai, Dyffryn Cennen and Caeo, and those of Cilycwm and Mynydd Mallaen, and the four on this page take their place beside them.[[cite:" + _ALL4 + "]]",
     "Mae’r dyddiadau yn y cofnodion yn wahanol o faen i faen. Mae Coflein yn rhoi clogfaen Pencerrigdiddos i’r Oes Efydd. I Faen Cilan a Garreg Garn Fawr mae’n rhoi’r cyfnod fel anhysbys, ac i faen Cilgwyn mae’n rhoi’r cyfnod ôl-ganoloesol, yr oes y cludwyd ef i Gilgwyn a’i osod yno gyda’i arysgrif o 1825. Mae cofnod Maen Cilan yn ychwanegu na chredir ei fod yn ei safle gwreiddiol, a daeth maen Cilgwyn, yn ôl ei eiriau ei hun, o Fferm Pentwyn. Felly cludwyd maen Cilgwyn gan ddwylo diweddarach i harddu tiroedd plasty mawr, ac ni chredir bod y maen wrth borth plasty mawr arall yn sefyll lle’i codwyd gyntaf. Mae’r tudalennau cyfagos yn adrodd hanes henebion Llangadog a Llanymddyfri ar draws y dyffryn, meini hirion Myddfai, Dyffryn Cennen a Chaeo, a rhai Cil-y-cwm a Mynydd Mallaen, ac mae’r pedwar ar y dudalen hon yn cymryd eu lle wrth eu hochr.[[cite:" + _ALL4 + "]]"),

    ("## Four Stones of the Upper Tywi",
     "## Pedwar Maen Tywi Uchaf"),
    ("These four stones tell the long story of the upper Tywi. At the gate of Abermarlais stands Maen Cilan, the great stone, 2.6 metres high, which Harper found overshadowed by a yew, beside the old road of the vale, at the door of the house of Sir John Gruffydd, grandfather of Sir Rhys ap Thomas, and the baronial residence of Sir Rhys himself, where Twm o’r Nant hauled timber and whose park Fenton went through with Admiral Foley; the people of the district remembered it as the place where the princes of Wales held their council. At Cilgwyn stands St Paul’s Marble, brought from Pentwyn Farm and set up on 10 March 1825 with its inscription. On the hill of Llanfair-ar-y-bryn the quartz-veined stone keeps watch by the great cairn, and on the moor of Pencerrigdiddos a quartz boulder of the Bronze Age lies beside its two barrows. Together they carry the memory of the Cymry of this valley from the Bronze Age to the age of its princes, its great houses and its poets.[[cite:" + _ALL4 + "," + _DRT + "," + _DTE + "," + _DRU + "]]",
     "Mae’r pedwar maen hyn yn adrodd hanes hir Tywi uchaf. Wrth borth Abermarlais saif Maen Cilan, y maen mawr, 2.6 metr o uchder, a gafodd Harper dan gysgod ywen, wrth ymyl hen ffordd y dyffryn, wrth ddrws plasty Syr John Gruffydd, taid Syr Rhys ap Thomas, a phreswylfa farwnol Syr Rhys ei hun, lle cariodd Twm o’r Nant goed a lle’r aeth Fenton drwy’r parc gyda’r Llyngesydd Foley; cofiai pobl yr ardal ef fel y man lle cynhaliodd tywysogion Cymru eu cyngor. Yng Nghilgwyn saif ‘St Paul’s Marble’, a ddaeth o Fferm Pentwyn ac a osodwyd ar 10 Mawrth 1825 gyda’i arysgrif. Ar fryn Llanfair-ar-y-bryn mae’r maen â gwythiennau cwarts yn gwylio wrth y garn fawr, ac ar rostir Pencerrigdiddos mae clogfaen cwarts o’r Oes Efydd yn gorwedd wrth ei ddau grug. Gyda’i gilydd maent yn cario cof Cymry’r dyffryn hwn o’r Oes Efydd hyd oes ei dywysogion, ei blastai mawr a’i feirdd.[[cite:" + _ALL4 + "," + _DRT + "," + _DTE + "," + _DRU + "]]"),

    ("-> place-monuments-of-llandovery-and-llangadog.html | The Ancient Monuments of Llandovery and Llangadog",
     "-> place-monuments-of-llandovery-and-llangadog.html | Henebion Hynafol Llanymddyfri a Llangadog"),
    ("-> place-standing-stones-of-myddfai-dyffryn-cennen-and-caeo.html | The Standing Stones of Myddfai, Dyffryn Cennen and Caeo",
     "-> place-standing-stones-of-myddfai-dyffryn-cennen-and-caeo.html | Meini Hirion Myddfai, Dyffryn Cennen a Chaeo"),
    ("-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | The Standing Stones of Cilycwm and Mynydd Mallaen",
     "-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | Meini Hirion Cil-y-cwm a Mynydd Mallaen"),
    ("-> person-rhys-ap-thomas.html | Sir Rhys ap Thomas",
     "-> person-rhys-ap-thomas.html | Syr Rhys ap Thomas"),
    ("-> person-thomas-johnes.html | Thomas Johnes of Hafod",
     "-> person-thomas-johnes.html | Thomas Johnes o’r Hafod"),
    ("-> person-twm-or-nant.html | Twm o’r Nant",
     "-> person-twm-or-nant.html | Twm o’r Nant"),
    ("-> person-meddygon-myddfai.html | The Physicians of Myddfai",
     "-> person-meddygon-myddfai.html | Meddygon Myddfai"),
    ("-> legend-llynyfan.html | The Lady of Llyn y Fan Fach",
     "-> legend-llynyfan.html | Morwyn Llyn y Fan Fach"),
    ("-> town-myddfai.html | Myddfai",
     "-> town-myddfai.html | Myddfai"),
    ("-> town-llandovery.html | Llandovery",
     "-> town-llandovery.html | Llanymddyfri"),
])


PLACES = [
    ("stones-of-abermarlais-cilgwyn-and-garn-fawr", "Standing Stones of Abermarlais, Cilgwyn and Garn Fawr",
     "Meini Hirion Abermarlais, Cilgwyn a Garn Fawr", "ancient", 51.94801, -3.90031, "Bronze Age", "stone", "",
     "Four standing stones of the upper Tywi recorded in Coflein: Maen Cilan at the gate of Abermarlais, the old house of Sir Rhys ap Thomas; St Paul’s Marble, set up at Cilgwyn near Myddfai in 1825; Garreg Garn Fawr in the hills of Llanfair-ar-y-bryn; and the quartz boulder beside two round barrows at Pencerrigdiddos.",
     "Pedwar maen hir yn Nhywi uchaf a gofnodwyd yn Coflein: Maen Cilan wrth borth Abermarlais, hen gartref Syr Rhys ap Thomas; ‘St Paul’s Marble’, a osodwyd yng Nghilgwyn ger Myddfai yn 1825; Garreg Garn Fawr ym mryniau Llanfair-ar-y-bryn; a’r clogfaen cwarts wrth ddau grug crwn ym Mhencerrigdiddos."),
]

PHOTOS = {
 'stones-of-abermarlais-cilgwyn-and-garn-fawr': ('Y Garreg Fawr - Abermarlais Stone - geograph.org.uk - 2254030.jpg', 'Maen Cilan, the great stone at the gate of Abermarlais park', 'Maen Cilan, y garreg fawr wrth borth parc Abermarlais', 'Alan Richards, CC BY-SA 2.0'),
}
