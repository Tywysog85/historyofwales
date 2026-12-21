"""Five-minute top-ups, batch b12c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEW = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
        "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_LS = ("Lewis", "Lewis")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales",
        "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DS = ("DWB", "Y Bywgraffiadur")
_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_CS = ("Cadw", "Cadw")
_BRUT = ("Brut y Tywysogion, Red Book of Hergest version, translated by John Williams ab Ithel (1860); History of Wales library",
         "Brut y Tywysogion, fersiwn Llyfr Coch Hergest, cyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales")
_BS = ("Brut y Tywysogion", "Brut y Tywysogion")
_HGC = ("The Welsh of Peniarth MS 17 with Arthur Jones’s translation (1910); History of Wales library",
        "Cymraeg Llawysgrif Peniarth 17 gyda chyfieithiad Arthur Jones (1910); llyfrgell History of Wales")
_HS = ("The History of Gruffudd ap Cynan", "Hanes Gruffudd ap Cynan")
_LIB = "https://historyofwales.cymru/en/library/"

# ---------------------------------------------------------------- Samuel Lewis, 1849
_c("f12c-lewis-nevin", _LS, "Nevin, or Nevyn, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Nevin, a borough, market town and parish in the hundred of Dinllaen, with 1,656 people; in 1284 Edward I chose it "
    "for a festival after his conquest, holding a round table in honour of Arthur with a grand tournament attended by "
    "English and foreign knights, and traces of the circular earthwork could still be seen on the road to Edern; Edward "
    "the Black Prince granted the place to Nigel de Lohareyn for his service at Poitiers and by charter made it a free "
    "borough with a guild merchant, two yearly fairs and a market, confirmed by Richard II; governed by a mayor, who held "
    "office for life, two bailiffs and burgesses; an act of 1806 for a road across Traeth Mawr and a harbour at "
    "Porth Dinllaen as the packet station for Ireland, of which only the road was completed; in 1837 Vignoles surveyed a "
    "line from Shrewsbury to the coast here, but Holyhead was chosen; an act of 1845 for a railway from Bangor by "
    "Caernarfon and Nevin to Porth Dinllaen was also abandoned; the town at the foot of the Eifl, supplied by a large "
    "well in its centre whose stream runs beside the main street; its trade the shipping of eggs, poultry and pigs to "
    "Liverpool by steam packet in exchange for coal; fairs on 11 April, 18 August and 20 October.",
    "Nefyn, bwrdeistref, tref farchnad a phlwyf yng nghwmwd Dinllaen, gyda 1,656 o bobl; yn 1284 dewisodd Edward I hi ar "
    "gyfer gŵyl wedi ei goncwest, gan gynnal bord gron er anrhydedd i Arthur gyda thwrnamaint mawr a fynychwyd gan "
    "farchogion o Loegr a thramor, a gellid gweld olion y clawdd crwn o hyd ar y ffordd i Edern; rhoddodd Edward y "
    "Tywysog Du y lle i Nigel de Lohareyn am ei wasanaeth yn Poitiers a’i gwneud drwy siarter yn fwrdeistref rydd gyda "
    "gild masnach, dwy ffair flynyddol a marchnad, a gadarnhawyd gan Richard II; llywodraethid hi gan faer, a ddaliai’r "
    "swydd am oes, dau feili a bwrdeisiaid; deddf 1806 am ffordd ar draws y Traeth Mawr a harbwr ym Mhorthdinllaen yn "
    "orsaf y llongau post i Iwerddon, ac ni chwblhawyd ond y ffordd; yn 1837 arolygodd Vignoles lein o Amwythig i’r "
    "arfordir yma, ond dewiswyd Caergybi; rhoddwyd y gorau hefyd i ddeddf 1845 am reilffordd o Fangor drwy Gaernarfon a "
    "Nefyn i Borthdinllaen; y dref wrth droed yr Eifl, a’i dŵr o ffynnon fawr yn ei chanol y rhed ei ffrwd wrth y "
    "brif stryd; ei masnach oedd cludo wyau, dofednod a moch i Lerpwl ar longau stêm yn gyfnewid am lo; ffeiriau ar 11 "
    "Ebrill, 18 Awst ac 20 Hydref."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp242-255")

_c("f12c-lewis-llanstadwell", _LS, "Llanstadwell (Llan-Studwal), in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Llanstadwell (Llan-Studwal), a parish in the hundred of Rhôs, 3 miles east by south of Milford, with 833 people, on the northern "
    "shore of Milford Haven; much fertile, well-cultivated land with some steep hill ground; there were few farmers of much capital; the roads improved but still "
    "far from good, a pity as traffic between Haverfordwest, Milford and Pembroke Dock was growing; the dockyard opposite "
    "had much increased the population; a dockyard was once planned at Nayland and land bought on both sides of the "
    "harbour for works to defend it, and one fort on the south side was well advanced, but on the death of Sir John "
    "Philipps, father of the late Lord Milford, its chief promoter, the plan was given up after only two warships had "
    "been built, the Prince of Wales of seventy-four guns and the Milford frigate; views of the Haven to the south and "
    "the open Channel to the west, with richly cultivated country north and east; the houses of Jordanston, Hayston and "
    "Newton; the living a discharged vicarage in the patronage of the Rev. A. Crymes; the church of St Tudwal, ancient and in good repair, on the margin of the Haven in the south of the parish; "
    "chapels of the Baptists and Wesleyan Methodists, each with a Sunday school; Richard Mathias of Hayston left his "
    "personal estate, nearly £1,900, to endow a charity school for the poor children of this parish and Rhôsmarket, "
    "reduced by law costs to £1,278 19s, giving £44 12s a year, the school to be held in Llanstadwell; remains of two "
    "ancient British encampments of about an acre each.",
    "Llanstadwell (Llan-Studwal), plwyf yng nghantref Rhos, 3 milltir i’r dwyrain o Aberdaugleddau, gyda 833 o bobl, ar lan ogleddol "
    "Aberdaugleddau; llawer o dir ffrwythlon wedi’i drin yn dda gyda pheth tir serth; ychydig o ffermwyr â llawer o gyfalaf; y ffyrdd wedi gwella ond yn bell o "
    "fod yn dda, trueni gan fod y drafnidiaeth rhwng Hwlffordd, Aberdaugleddau a Doc Penfro yn cynyddu; roedd yr iard "
    "longau gyferbyn wedi cynyddu’r boblogaeth yn fawr; bu cynllun unwaith am iard longau yn Nayland a phrynwyd tir ar "
    "ddwy ochr yr harbwr i’w hamddiffyn, ac roedd un gaer ar yr ochr ddeheuol ymhell ymlaen, ond ar farwolaeth Syr John "
    "Philipps, tad y diweddar Arglwydd Milford, ei brif hyrwyddwr, rhoddwyd y gorau i’r cynllun wedi adeiladu dim ond dwy "
    "long ryfel, y Prince of Wales o saith deg pedwar o ynnau a’r ffrigad Milford; golygfeydd o’r Hafan i’r de a’r môr "
    "agored i’r gorllewin, gyda gwlad gyfoethog i’r gogledd a’r dwyrain; tai Jordanston, Hayston a Newton; bywoliaeth yn ficeriaeth a’i noddwr y Parch. A. Crymes; eglwys Sant "
    "Tudwal, hynafol ac mewn cyflwr da, ar fin yr Hafan yn ne’r plwyf; capeli’r Bedyddwyr a’r Wesleaid, pob un ag ysgol "
    "Sul; gadawodd Richard Mathias o Hayston ei eiddo personol, bron £1,900, i waddoli ysgol elusennol i blant tlawd y "
    "plwyf hwn a Rhosfarced, a ostyngwyd gan gostau cyfraith i £1,278 19s, gan roi £44 12s y flwyddyn, a’r ysgol i’w "
    "chynnal yn Llanstadwell; olion dau wersyll Brythonig hynafol o tua erw yr un."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp98-111")

_c("f12c-lewis-llanfabon", _LS, "Llanvabon, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Llanvabon, a parish of two hamlets in the hundred of Caerphilly, 9 miles south-south-east of Merthyr Tydfil, with "
    "1,449 people; bounded by the Taf on the west and the Rhymney on the east, about 5,000 acres, mountainous and "
    "picturesque; tiles made, good stone quarries and coal mines worked only for the neighbourhood; most of the colliers "
    "of Gelligaer lived in Llanvabon; the villages of Quakers’ Yard and Nelson; crossed by the Glamorganshire Canal, on "
    "whose banks within the parish stood the Navigation House, where the Aberdare Canal joined it and barges were loaded "
    "with coal and iron for the port of Cardiff; the Taff Vale Railway passed by Quakers’ Yard and the Navigation House, "
    "joined nearby by the Aberdare Railway, its act obtained in 1846; the church of St Mabon, ancient, of nave and "
    "chancel, 43 feet by 21, seating about 120; two Calvinistic Methodist chapels, two Independent and one Baptist, each "
    "with a Sunday school.",
    "Llanfabon, plwyf o ddwy dreflan yng nghwmwd Caerffili, 9 milltir i’r de-dde-ddwyrain o Ferthyr Tudful, gyda 1,449 o "
    "bobl; rhwng Taf i’r gorllewin a Rhymni i’r dwyrain, tua 5,000 erw, mynyddig a hardd; gwneid teils, roedd chwareli "
    "cerrig da a phyllau glo a weithid i’r gymdogaeth yn unig; roedd y rhan fwyaf o lowyr Gelligaer yn byw yn Llanfabon; "
    "pentrefi Mynwent y Crynwyr a Nelson; croesid ef gan Gamlas Morgannwg, ac ar ei glannau o fewn y plwyf safai Tŷ’r "
    "Navigation, lle’r ymunai Camlas Aberdâr â hi ac y llwythid badau â glo a haearn i borthladd Caerdydd; âi Rheilffordd "
    "Dyffryn Taf heibio Mynwent y Crynwyr a Thŷ’r Navigation, ac ymunai Rheilffordd Aberdâr â hi gerllaw, a’i deddf yn "
    "1846; eglwys Sant Mabon, hynafol, o gorff a changell, 43 troedfedd wrth 21, i tua 120; dau gapel y Methodistiaid "
    "Calfinaidd, dau’r Annibynwyr ac un y Bedyddwyr, pob un ag ysgol Sul."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp98-111")

_c("f12c-lewis-clynnog", _LS, "Clynnog (Celynog), in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Clynnog, 10 miles SSW of Caernarfon on the Pwllheli road, with 1,789 people; the village on a plain at the foot of "
    "Garn Goch; the church made collegiate, with five portionists or prebendaries at the Taxation of 1291, which lasted "
    "to the Dissolution, and endowed by native princes and others; a monastery said to be Beuno’s, more probably founded "
    "in 616 by his disciple Gwyddaint, at Monachdy Gwyn about two miles south-east of the church, later restored for "
    "Carmelites as Monachdy Clynnog Fach; by tradition the first church was burned, and a book about it called Tiboeth, "
    "written by St Twrog and mentioned as late as Elizabeth’s reign, was saved from the fire, perhaps when the district "
    "was spoiled in 970; Garn Goch and Garn Ddu end a long ridge from Snowdon; copper ore and manganese in the mountains; "
    "fairs on 6 May and 6 November; the sinecure rectory annexed to the headship of Jesus College, Oxford; the church a "
    "large cruciform building of the time of Edward IV or Henry VII, with a lofty square west tower; a fine oak rood "
    "screen, a panelled nave roof with finely carved bosses, three sedilia and a piscina, a brass of 1633 to William "
    "Glynne, and a monument to Colonel Twisselton, who took Sir John Owen prisoner near Llandegai in 1648; St Beuno’s "
    "well on the Pwllheli road; chapels of the Calvinistic Methodists, Independents and Baptists, and ten Sunday "
    "schools; a very large cromlech at Bachwen, its capstone eight and a half feet long, another at Penarth, and early "
    "encampments.",
    "Clynnog, 10 milltir i’r de-dde-orllewin o Gaernarfon ar ffordd Pwllheli, gyda 1,789 o bobl; y pentref ar wastadedd "
    "wrth droed Garn Goch; gwnaed yr eglwys yn golegol, gyda phump o brebendariaid yn Nhrethiad 1291, a barhaodd hyd y "
    "Diddymu, a’i gwaddoli gan dywysogion brodorol ac eraill; mynachlog y dywedir mai Beuno a’i sefydlodd, ond yn fwy "
    "tebygol ei ddisgybl Gwyddaint yn 616, ym Monachdy Gwyn tua dwy filltir i’r de-ddwyrain o’r eglwys, a adferwyd yn "
    "ddiweddarach i’r Carmeliaid fel Monachdy Clynnog Fach; yn ôl traddodiad llosgwyd yr eglwys gyntaf, ac achubwyd o’r "
    "tân lyfr amdani o’r enw Tiboeth, a ysgrifennodd Sant Twrog ac a enwir mor ddiweddar ag oes Elisabeth, efallai pan "
    "anrheithiwyd y fro yn 970; Garn Goch a Garn Ddu sy’n gorffen cefnen hir o’r Wyddfa; mwyn copr a manganîs yn y "
    "mynyddoedd; ffeiriau ar 6 Mai a 6 Tachwedd; y rheithoriaeth segur ynghlwm wrth bennaeth Coleg Iesu, Rhydychen; yr "
    "eglwys yn adeilad croesffurf mawr o oes Edward IV neu Harri VII, gyda thŵr sgwâr uchel i’r gorllewin; croglen dderw "
    "gain, to paneli i gorff yr eglwys â bosau cerfiedig, tair sedile a phiscina, pres o 1633 i William Glynne, a chofeb "
    "i’r Cyrnol Twisselton, a gymerodd Syr John Owen yn garcharor ger Llandygái yn 1648; ffynnon Feuno ar ffordd "
    "Pwllheli; capeli’r Methodistiaid Calfinaidd, yr Annibynwyr a’r Bedyddwyr, a deg ysgol Sul; cromlech fawr iawn ym "
    "Machwen, ei maen capan yn wyth troedfedd a hanner o hyd, un arall ym Mhenarth, a gwersylloedd cynnar."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp249-253")

_c("f12c-lewis-brecknock", _LS, "Brecknock, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Brecknock, a borough and market town, with 5,701 people in its parliamentary borough; Bernard Newmarch, in the "
    "reign of William Rufus, built a castle three miles below Caer Bannau, at the meeting of the Honddu and the Usk, "
    "using its stones, and a town grew beside it, called by the Welsh Aber-Honddu; the town was walled, an oval about "
    "1,070 yards round, with a deep moat and the two rivers about it, ten towers, some round and some square, and five "
    "gates, two of them partly standing; Bernard founded the Benedictine priory of St John the Evangelist outside the "
    "walls as a cell of Battle Abbey; when the lordship passed to Reginald de Breos, Llywelyn ab Iorwerth laid siege to "
    "Brecknock, but on the petition of the townspeople and the earnest plea of his nephew Rhys he spared the town, "
    "taking hostages and a hundred marks for his troops, and went over the mountains towards Gower; about two years "
    "after 1231 he besieged the castle for a month and burned the town; Llywelyn ap Gruffudd came to Brecknock at the "
    "invitation of the townspeople, who freely submitted to him, and by the peace of 1267 he was allowed to keep the "
    "lordship and castle; the de Bohuns lived in great splendour in the castle, much enlarged in the reign of Edward "
    "III, and with a fair of sixteen days about the feast of St Leonard and the demand of the castle for provisions the "
    "town became more flourishing than ever, ‘the grand mart of South Wales’; in 1399 the lordship passed to the crown "
    "with Henry IV.",
    "Aberhonddu, bwrdeistref a thref farchnad, gyda 5,701 o bobl yn ei bwrdeistref seneddol; yn oes Wiliam Rufus "
    "cododd Bernard Newmarch gastell dair milltir islaw Caer Bannau, lle mae Honddu’n cyfarfod ag Wysg, â’i cherrig, a "
    "thyfodd tref wrth ei ymyl, a alwai’r Cymry yn Aberhonddu; roedd mur am y dref, hirgrwn tua 1,070 llath o "
    "amgylch, gyda ffos ddofn a’r ddwy afon o’i chwmpas, deg tŵr, rhai’n grwn a rhai’n sgwâr, a phum porth, a dau "
    "ohonynt yn rhannol yn sefyll; sefydlodd Bernard briordy Benedictaidd Sant Ioan yr Efengylydd y tu allan i’r mur yn "
    "gell i Abaty Battle; pan aeth yr arglwyddiaeth i Reginald de Breos, gwarchaeodd Llywelyn ab Iorwerth ar "
    "Aberhonddu, ond ar ddeiseb y trigolion ac erfyn taer ei nai Rhys arbedodd y dref, gan gymryd gwystlon a chan marc "
    "i’w filwyr, a mynd dros y mynyddoedd tua Gŵyr; tua dwy flynedd wedi 1231 gwarchaeodd ar y castell am fis a llosgi’r "
    "dref; daeth Llywelyn ap Gruffudd i Aberhonddu ar wahoddiad y trigolion, a ymostyngodd iddo o’u gwirfodd, a thrwy "
    "heddwch 1267 cafodd gadw’r arglwyddiaeth a’r castell; bu’r de Bohuniaid yn byw mewn rhwysg mawr yn y castell, a "
    "helaethwyd yn fawr yn oes Edward III, a chyda ffair o un diwrnod ar bymtheg am ŵyl Sant Lenard a galw’r castell am "
    "fwyd daeth y dref yn fwy llewyrchus nag erioed, ‘prif farchnad De Cymru’; yn 1399 aeth yr arglwyddiaeth i’r goron "
    "gyda Harri IV."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp92-125")

_c("f12c-lewis-lampeter", _LS, "Lampeter (Llan-Bedr) Pontstephen, in A Topographical Dictionary of Wales (1849)", _LEW,
   ("Lampeter, a borough, market town and parish, with 1,507 people; King Stephen was said to have camped in a meadow "
    "near the river, called the King’s Meadow, and in a field nearby was an underground room called the King’s Cellar, "
    "reached by stone steps since taken away by a farmer; ‘the men of Llan-Bedr’ are named with distinction in the "
    "Welsh Chronicle; south-west of the town a plot called Mynwent Twmas, St Thomas’ churchyard, where pieces of lead "
    "coffins were often dug up, with St Thomas’ Street leading to it; the castle said to have been destroyed towards "
    "the middle of the twelfth century by Owain Gwynedd, its site marked by a lofty mound with a ditch in a meadow on "
    "the road to Aberystwyth; the town much improved with new houses on leases from J. S. Harford of Peterwell, lord of "
    "the manor; groceries came by sea from Bristol to Aberaeron and thirteen miles by land, coal from Newport and "
    "Llanelli to the same port, and stone-coal and culm by land from Llandybie and Llandyfaen, about thirty miles; an "
    "agricultural society; a Saturday market and three chief fairs; the earliest charter extant that of Henry VI, "
    "reciting others back to Edward II; governed under a charter of George III by a portreeve, town clerk, beadle and "
    "burgesses, the portreeve acting as a magistrate; contributory with Cardigan, Aberystwyth and Adpar in returning a "
    "member to Parliament; the town hall built in 1818 by Richard Hart Davis, the market below; St David’s College, "
    "foundation stone laid by Bishop Burgess on 12 August 1822, opened in 1827 at a cost of about £20,000, of which "
    "£6,000 came from the government and £1,000 from the king; built to a design by C. R. Cockerell, a handsome "
    "quadrangle with rooms for above seventy students, chapel, hall and library; the library already of 18,000 volumes, "
    "half of them the bishop’s gift.",
    "Llanbedr Pont Steffan, bwrdeistref, tref farchnad a phlwyf, gyda 1,507 o bobl; dywedid i’r Brenin Steffan wersylla "
    "mewn dôl ger yr afon, a elwid Dôl y Brenin, ac mewn cae gerllaw roedd ystafell danddaearol a elwid Seler y Brenin, "
    "a grisiau cerrig iddi a symudwyd gan ffermwr; enwir ‘gwŷr Llanbedr’ gydag anrhydedd yn y Brut; i’r de-orllewin o’r "
    "dref llain a elwid Mynwent Twmas, lle cloddiwyd darnau o eirch plwm yn aml, a Heol Twmas yn arwain ati; dywedir i’r "
    "castell gael ei ddinistrio tua chanol y ddeuddegfed ganrif gan Owain Gwynedd, a’i safle wedi’i nodi gan domen uchel "
    "â ffos mewn dôl ar y ffordd i Aberystwyth; gwellhawyd y dref yn fawr â thai newydd ar brydles gan J. S. Harford o "
    "Peterwell, arglwydd y faenor; deuai nwyddau ar y môr o Fryste i Aberaeron a thair milltir ar ddeg dros y tir, glo o "
    "Gasnewydd a Llanelli i’r un porthladd, a glo carreg a chwlm dros y tir o Landybïe a Llandyfân, tua deng milltir ar "
    "hugain; cymdeithas amaethyddol; marchnad ddydd Sadwrn a thair prif ffair; y siarter gynharaf sydd ar glawr yw un "
    "Harri VI, sy’n adrodd eraill yn ôl hyd Edward II; llywodraethid hi dan siarter Siôr III gan bortreef, clerc y dref, "
    "bedel a bwrdeisiaid, a’r portreef yn ynad; yn cyfrannu gydag Aberteifi, Aberystwyth ac Atpar at ethol aelod "
    "seneddol; codwyd neuadd y dref yn 1818 gan Richard Hart Davis, a’r farchnad oddi tani; Coleg Dewi Sant, gosodwyd "
    "ei garreg sylfaen gan yr Esgob Burgess ar 12 Awst 1822, agorwyd yn 1827 ar gost o tua £20,000, gyda £6,000 gan y "
    "llywodraeth a £1,000 gan y brenin; cynlluniwyd gan C. R. Cockerell, pedrongl hardd ag ystafelloedd i dros saith deg "
    "o fyfyrwyr, capel, neuadd a llyfrgell; y llyfrgell eisoes yn 18,000 o gyfrolau, eu hanner yn rhodd yr esgob."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp459-473")

# ---------------------------------------------------------------- Dictionary of Welsh Biography
_c("f12c-dwb-islwyn", _DS, "Thomas, William (Islwyn; 1832–1878), Calvinistic Methodist minister and poet, by D. Gwenallt Jones", _DWB,
   ("At the Twyncarno (Rhymney) monthly meeting of 3–4 January 1854 Babell chapel asked that William Thomas be allowed "
    "to preach, and at Gelli Groes on 16 August 1854, after the usual probation, he was given leave ‘to begin preaching "
    "according to the normal dispensation’; ordained in 1859, he never had charge of a church; in 1864 he married "
    "Martha, daughter of William Davies, who had married the widowed mother of Ann Bowen, and they lived at Green Meadow "
    "near Babell until he built Y Glyn in 1871; Daniel Davies said he edited the Cylchgrawn, the Ymgeisydd, the Glorian "
    "and the Gwladgarwr and the poetry columns of the Baner and the Cardiff Times; he certainly edited the Welsh column "
    "of the Cardiff Times, and he and Glasynys wrote leading articles for the Glorian, whose editor was Llew Llwyfo; he "
    "competed constantly in the eisteddfodau, and towards the end of his life came to think that his urge to compete had "
    "made him neglect preaching; his books include Barddoniaeth (1854), Ymweliad y Doethion a Bethlehem, the winning "
    "pryddest at the Ivorites’ eisteddfod at Llanelli in 1867 (Aberdare, 1871), Caniadau (Wrexham), his sermons edited "
    "by Edward Matthews (1896), Gwaith Barddonol Islwyn edited by O. M. Edwards (1897), Gwaith Islwyn (Cyfres y Fil, "
    "1903), Perlau Awen Islwyn by J. M. Edwards (1909) and Islwyn’s English Poems (1913); among the studies of him are "
    "Dyfed’s Oriau gydag Islwyn (1901), W. J. Gruffydd’s memorial lecture (1942), Gwenallt’s Bywyd a Gwaith Islwyn and "
    "T. H. Parry-Williams’s selection (both 1948), and Glyn Tegai Hughes’s Islwyn (2003); many of his letters and "
    "manuscripts are in the National Library of Wales.",
    "Yng nghyfarfod misol Twyncarno (Rhymni), 3–4 Ionawr 1854, gofynnodd capel y Babell am ganiatâd i William Thomas "
    "bregethu, ac yng Ngelli-groes ar 16 Awst 1854, wedi’r prawf arferol, cafodd ganiatâd ‘i ddechrau pregethu yn ôl y "
    "drefn arferol’; ordeiniwyd ef yn 1859, ond ni fu erioed yng ngofal eglwys; yn 1864 priododd Martha, merch William "
    "Davies, a oedd wedi priodi mam weddw Ann Bowen, a buont yn byw yn Green Meadow ger y Babell nes iddo godi’r Glyn yn "
    "1871; dywedodd Daniel Davies iddo olygu’r Cylchgrawn, yr Ymgeisydd, y Glorian a’r Gwladgarwr a cholofnau barddol y "
    "Faner a’r Cardiff Times; yn sicr golygodd golofn Gymraeg y Cardiff Times, ac ef a Glasynys a ysgrifennai erthyglau "
    "blaen y Glorian, a Llew Llwyfo’n olygydd; cystadlai’n gyson yn yr eisteddfodau, a thua diwedd ei oes daeth i gredu "
    "i’r awydd i gystadlu beri iddo esgeuluso pregethu; ymhlith ei lyfrau mae Barddoniaeth (1854), Ymweliad y Doethion "
    "a Bethlehem, y bryddest fuddugol yn Eisteddfod yr Iforiaid yn Llanelli yn 1867 (Aberdâr, 1871), Caniadau "
    "(Wrecsam), ei bregethau dan olygyddiaeth Edward Matthews (1896), Gwaith Barddonol Islwyn gan O. M. Edwards (1897), "
    "Gwaith Islwyn (Cyfres y Fil, 1903), Perlau Awen Islwyn gan J. M. Edwards (1909) ac Islwyn’s English Poems (1913); "
    "ymhlith yr astudiaethau ohono mae Oriau gydag Islwyn Dyfed (1901), darlith goffa W. J. Gruffydd (1942), Bywyd a "
    "Gwaith Islwyn Gwenallt a detholiad T. H. Parry-Williams (y ddau yn 1948), ac Islwyn Glyn Tegai Hughes (2003); mae "
    "llawer o’i lythyrau a’i lawysgrifau yn Llyfrgell Genedlaethol Cymru."),
   "https://biography.wales/article/s-THOM-WIL-1832")

_c("f12c-dwb-vaughan-hergest", _DS, "Vaughan family, of Hergest, Kington, Herefordshire, by E. D. Jones", _DWB,
   ("The first of the Vaughans to live at Hergest was Thomas ap Roger Vaughan, son of Roger Vaughan of Bredwardine, who "
    "was killed at Agincourt, and of Gwladys, daughter of Dafydd Gam; he was constable of Huntington castle, some two "
    "miles from Hergest, in 1422, and receiver of the lordships of Brecknock, Hay and Huntington in 1453–4; he joined "
    "the Yorkists and marched with them to his death at Edgecote, near Banbury, in 1469, and Lewys Glyn Cothi wrote "
    "elegies on his death; his body was brought home to Kington, where the alabaster tomb his widow raised still "
    "survives; Lewys also wrote an elegy for his son Richard and a wedding poem for his daughter Alice; his heir Watkin "
    "Vaughan kept up the tradition that made Hergest a resort of the greatest Welsh poets of the fifteenth century, and "
    "for three generations Welsh culture found a home there; there were kept the Red Book of Hergest, now in the "
    "Bodleian, and the White Book of Hergest, believed to have been largely written by Lewys Glyn Cothi, lost in the "
    "Covent Garden fire of 1808; Tudur Penllyn praised Watkin as constable on the banks of both Vyrnwy and Wye.",
    "Y cyntaf o’r Fychaniaid i fyw yn Hergest oedd Tomas ap Rhosier Fychan, mab Rhosier Fychan o Fredwardin, a laddwyd "
    "yn Agincourt, a Gwladys, merch Dafydd Gam; roedd yn gwnstabl castell Huntington, tua dwy filltir o Hergest, yn "
    "1422, ac yn dderbynnydd arglwyddiaethau Brycheiniog, y Gelli a Huntington yn 1453–4; ymunodd â phlaid Iorc a mynd "
    "gyda hwy i’w farw yn Edgecote, ger Banbury, yn 1469, a chanodd Lewys Glyn Cothi farwnadau iddo; dygwyd ei gorff "
    "adref i Kington, lle mae’r beddrod alabastr a gododd ei weddw yn aros o hyd; canodd Lewys hefyd farwnad i’w fab "
    "Rhisiart a chywydd priodas i’w ferch Alis; cadwodd ei aer Watcyn Fychan y traddodiad a wnaeth Hergest yn gyrchfan "
    "prif feirdd Cymru yn y bymthegfed ganrif, ac am dair cenhedlaeth cafodd diwylliant Cymru gartref yno; yno y "
    "cadwyd Llyfr Coch Hergest, sydd bellach yn y Bodleian, a Llyfr Gwyn Hergest, y credir i Lewys Glyn Cothi ysgrifennu "
    "llawer ohono, a gollwyd yn nhân Covent Garden yn 1808; canmolodd Tudur Penllyn Watcyn yn gwnstabl ar lannau Efyrnwy "
    "a Gwy ill dwy."),
   "https://biography.wales/article/s-VAUG-HER-1400")

_c("f12c-dwb-maurice", _DS, "Maurice, William (died 1680), antiquary and collector of manuscripts, by E. D. Jones", _DWB,
   ("He spent his life at Cefn-y-braich or Tŷ Newydd in Cynllaith, Llansilin, and is said to have put up a building of "
    "three storeys, known locally as ‘the Study’, to house his library; he could afford to collect books and "
    "manuscripts and to employ copyists; he regarded Robert Vaughan of Hengwrt as his Gamaliel, worked much at Hengwrt "
    "and compiled a catalogue of its manuscripts; he acquired the White Book of Hergest and a manuscript of the laws "
    "given him by his cousin Meredith Lloyd of Bryn Elen; he copied a great body of Welsh poetry and made a pioneer "
    "study of the laws in his ‘Deddfgrawn’ or ‘Corpus Hoelianum’ (1660–3); Evan Evans listed over a hundred manuscripts "
    "that were his or were written by or for him; in 1678 he had a share in Sir William Williams’s attempt to buy the "
    "Hengwrt library; he was buried at a great age at Llansilin on 23 March 1680; his library went to his daughter "
    "Lettice, was valued at £60 in 1682 and sold to Sir William Williams; it was kept at Llanforda until about 1771 and "
    "then moved to Wynnstay, where it was almost all lost by fire on 5–6 March 1858.",
    "Treuliodd ei oes yng Nghefn-y-braich neu Dŷ Newydd yng Nghynllaith, Llansilin, a dywedir iddo godi adeilad tri "
    "llawr, a elwid yn lleol ‘the Study’, i gadw ei lyfrgell; gallai fforddio casglu llyfrau a llawysgrifau a chyflogi "
    "copïwyr; ystyriai Robert Vaughan o’r Hengwrt yn Gamaliel iddo, gweithiodd lawer yn yr Hengwrt a lluniodd gatalog o’i "
    "llawysgrifau; cafodd Lyfr Gwyn Hergest a llawysgrif o’r cyfreithiau a roddodd ei gefnder Meredith Lloyd o Fryn "
    "Elen iddo; copïodd lawer iawn o farddoniaeth Gymraeg a gwnaeth astudiaeth arloesol o’r cyfreithiau yn ei "
    "‘Ddeddfgrawn’ neu ‘Corpus Hoelianum’ (1660–3); rhestrodd Evan Evans dros gant o lawysgrifau a oedd yn eiddo iddo "
    "neu a ysgrifennwyd ganddo neu ar ei gyfer; yn 1678 bu ganddo ran yn ymgais Syr William Williams i brynu llyfrgell "
    "yr Hengwrt; claddwyd ef mewn gwth o oedran yn Llansilin ar 23 Mawrth 1680; aeth ei lyfrgell i’w ferch Lettice, fe’i "
    "prisiwyd yn £60 yn 1682 a’i gwerthu i Syr William Williams; fe’i cadwyd yn Llanforda hyd tua 1771 ac yna ei symud i "
    "Wynnstay, lle collwyd bron y cyfan mewn tân ar 5–6 Mawrth 1858."),
   "https://biography.wales/article/s-MAUR-WIL-1680")

_c("f12c-dwb-wwilliams", _DS, "Williams, Sir William (1634–1700), lawyer and politician", _DWB,
   ("Eldest son of Hugh Williams, rector of Llantrisant and Llanrhuddlad in Anglesey; educated at Jesus College and "
    "Gray’s Inn, called to the Bar in 1658; Recorder of Chester 1667–84 and its member of Parliament from 1675; Speaker "
    "of the House of Commons in 1680 and again in the Oxford Parliament of 1681; knighted in 1687; member for Beaumaris "
    "in the Convention Parliament, when he helped to draft the Bill of Rights; with Robert Price of Giler and other "
    "Welsh members he opposed the grant of the lordships of Denbigh, Bromfield and Yale to the earl of Portland; in "
    "1664 he married Margaret, heiress of Watkin Kyffin of Glascoed, and in 1665 bought Llanforda; he died on 11 July "
    "1700; his elder surviving son was the father of the first Sir Watkin Williams Wynn.",
    "Mab hynaf Hugh Williams, rheithor Llantrisant a Llanrhuddlad ym Môn; addysgwyd yng Ngholeg Iesu a Gray’s Inn, a’i "
    "alw i’r Bar yn 1658; Cofiadur Caer 1667–84 a’i haelod seneddol o 1675; Llefarydd Tŷ’r Cyffredin yn 1680 ac eto "
    "yn Senedd Rhydychen yn 1681; urddwyd yn farchog yn 1687; aelod dros Fiwmares yn y Senedd Gonfensiwn, pan helpodd i "
    "lunio’r Mesur Hawliau; gyda Robert Price o’r Giler ac aelodau Cymreig eraill gwrthwynebodd roi arglwyddiaethau "
    "Dinbych, Bromfield ac Iâl i iarll Portland; yn 1664 priododd Margaret, aeres Watkin Kyffin o Lasgoed, ac yn 1665 "
    "prynodd Lanforda; bu farw ar 11 Gorffennaf 1700; ei fab hynaf a oroesodd oedd tad Syr Watkin Williams Wynn "
    "cyntaf."),
   "https://biography.wales/article/s-WILL-WIL-1634")

_c("f12c-dwb-siddons", _DS, "Siddons, Sarah (1755–1831), actress, by Cecil Price", _DWB,
   ("Both her parents were members of John Ward’s band of strolling players, which had recently played at Brecon, and "
    "the company went on playing on both sides of the Welsh border; William Siddons, a Walsall man who had played in "
    "the Chester theatre in May 1772, joined Kemble’s company soon after, but his wish to marry Sarah was opposed by her "
    "parents and by a Brecon gentleman named Evans; Siddons appealed in verse to the Brecon audience and was dismissed "
    "from the company; he married Sarah Kemble at Coventry on 26 November 1773; after her early years her links with "
    "Wales were her visits to Brynbella in the Vale of Clwyd, home of her friend Mrs Piozzi; among the sources is Cecil "
    "Price’s The English Theatre in Wales in the Eighteenth and Early Nineteenth Centuries (1948).",
    "Roedd ei rhieni ill dau yn aelodau o gwmni chwaraewyr crwydrol John Ward, a fu’n chwarae yn Aberhonddu yn "
    "ddiweddar, a daliodd y cwmni i chwarae ar ddwy ochr y ffin; ymunodd William Siddons, gŵr o Walsall a fu’n "
    "chwarae yn theatr Caer ym Mai 1772, â chwmni Kemble yn fuan wedyn, ond gwrthwynebwyd ei ddymuniad i briodi Sarah "
    "gan ei rhieni a chan ŵr bonheddig o Aberhonddu o’r enw Evans; apeliodd Siddons ar gân at gynulleidfa Aberhonddu a’i "
    "ddiswyddo o’r cwmni; priododd Sarah Kemble yn Coventry ar 26 Tachwedd 1773; wedi ei blynyddoedd cynnar ei "
    "chysylltiad â Chymru oedd ymweld â Brynbella yn Nyffryn Clwyd, cartref ei chyfaill Mrs Piozzi; ymhlith y "
    "ffynonellau mae The English Theatre in Wales in the Eighteenth and Early Nineteenth Centuries Cecil Price (1948)."),
   "https://biography.wales/article/s-SIDD-SAR-1755")

_c("f12c-dwb-hatton", _DS, "Hatton, Ann Julia (Ann of Swansea; 1764–1838), poet and novelist, by Cecil Price", _DWB,
   ("Born at Worcester on 29 April 1764, the seventh child of Roger Kemble and Sarah Ward; she published Poems on "
    "Miscellaneous Subjects by subscription (1783); she married William Hatton in 1792 and went with him to America; they "
    "took a lease of the Swansea Bathing House in 1799; after his death in 1806 she moved to Kidwelly, where she kept a "
    "dancing school; in 1809 she returned to Swansea and gave herself to writing, kept by an annuity from J. P. Kemble "
    "and Sarah Siddons; she wrote a play, Zaffine, for the young Edmund Kean; her Poetic Trifles (Waterford, 1811) shows "
    "some lyric power, and between 1815 and 1831 she wrote at least a dozen novels; she died on 26 December 1838.",
    "Ganed yng Nghaerwrangon ar 29 Ebrill 1764, seithfed plentyn Roger Kemble a Sarah Ward; cyhoeddodd Poems on "
    "Miscellaneous Subjects drwy danysgrifiad (1783); priododd William Hatton yn 1792 ac aeth gydag ef i America; "
    "cymerasant brydles ar Dŷ Ymdrochi Abertawe yn 1799; wedi ei farw yn 1806 symudodd i Gydweli, lle cadwai ysgol "
    "ddawnsio; yn 1809 dychwelodd i Abertawe a rhoi ei hun i ysgrifennu, ar flwydd-dal gan J. P. Kemble a Sarah Siddons; "
    "ysgrifennodd ddrama, Zaffine, i’r Edmund Kean ifanc; dengys ei Poetic Trifles (Waterford, 1811) beth dawn delynegol, "
    "a rhwng 1815 a 1831 ysgrifennodd o leiaf ddwsin o nofelau; bu farw ar 26 Rhagfyr 1838."),
   "https://biography.wales/article/s-HATT-ANN-1764")

_c("f12c-dwb-piozzi", _DS, "Piozzi, Hester Lynch (1741–1821), author, by W. Ll. Davies", _DWB,
   ("A friend of Dr Samuel Johnson; born on 16 January 1741 at Bodfel, near Pwllheli, the only child of John Salusbury "
    "of Bachygraig and Hester Maria Cotton of Combermere and Lleweni; on both sides a descendant of Katheryn of Berain, "
    "and proud of her Welsh ancestry; gifted at writing, journal-keeping and modern languages; as Mrs Thrale she came to "
    "know Johnson, Goldsmith, Garrick and Reynolds, and Johnson went with the Thrales on a journey through north Wales "
    "in 1774; she and her second husband, Gabriele Piozzi, left Streatham for Wales at the end of 1795, repaired "
    "Bachygraig and then built Brynbella not far from it; her books include Anecdotes of the late Samuel Johnson (1786); "
    "Piozzi papers, among them the Brynbella Piozziana, are in the National Library of Wales.",
    "Cyfaill i Dr Samuel Johnson; ganed ar 16 Ionawr 1741 ym Modfel ger Pwllheli, unig blentyn John Salusbury o "
    "Fachygraig a Hester Maria Cotton o Combermere a Lleweni; o ddwy ochr ei theulu yn ddisgynnydd i Gatrin o Ferain, ac "
    "yn falch o’i thras Gymreig; dawnus wrth ysgrifennu, cadw dyddiadur ac ieithoedd modern; fel Mrs Thrale daeth i "
    "adnabod Johnson, Goldsmith, Garrick a Reynolds, ac aeth Johnson gyda’r Thrales ar daith drwy ogledd Cymru yn 1774; "
    "gadawodd hi a’i hail ŵr, Gabriele Piozzi, Streatham am Gymru ddiwedd 1795, atgyweirio Bachygraig ac yna codi "
    "Brynbella heb fod ymhell ohono; ymhlith ei llyfrau mae Anecdotes of the late Samuel Johnson (1786); mae papurau "
    "Piozzi, yn eu plith Brynbella Piozziana, yn Llyfrgell Genedlaethol Cymru."),
   "https://biography.wales/article/s-PIOZ-LYN-1741")

# ---------------------------------------------------------------- Cadw
_c("f12c-cadw-babell", _CS, "Capel y Babell, Ynysddu (listed building 1886, Grade II)", _CADW,
   ("Dated 1827; a former Presbyterian chapel, now a visitor centre; important for its link with the poet Islwyn, "
    "William Thomas, born in 1832 at Tŷ’r Agent, Ynysddu, and buried in the chapel cemetery; known as ‘the Welsh "
    "Browning’; at Gelli-groes, the next village to the north, Siloh chapel has an inscription to Aneurin Jones "
    "(1822–1904), Aneurin Fardd, poet and critic, friend and teacher of Islwyn, who is said to have had his early poems "
    "printed at a press near the mill; a small chapel of whitewashed stone with a half-hipped Welsh slate roof, two tall "
    "round-headed windows in each end and a datestone at the front; inside are kept a pulpit, an organ, four pews, an "
    "altar rail and a fire grate; listed as a small early chapel, especially for its association with Islwyn.",
    "Dyddiedig 1827; cyn-gapel Presbyteraidd, bellach yn ganolfan ymwelwyr; pwysig am ei gysylltiad â’r bardd Islwyn, "
    "William Thomas, a aned yn 1832 yn Nhŷ’r Agent, Ynys-ddu, ac a gladdwyd ym mynwent y capel; ‘Browning Cymru’; yng "
    "Ngelli-groes, y pentref nesaf i’r gogledd, mae arysgrif yng nghapel Seilo i Aneurin Jones (1822–1904), Aneurin "
    "Fardd, bardd a beirniad, cyfaill ac athro Islwyn, y dywedir iddo argraffu ei gerddi cynnar ar wasg ger y felin; "
    "capel bach o gerrig gwyngalchog â tho llechi hanner talcennog, dwy ffenestr hir â phen crwn ym mhob pen a charreg "
    "ddyddiad yn y blaen; y tu mewn cedwir pulpud, organ, pedair côr, rheilen allor a grât; rhestredig fel capel bach "
    "cynnar, yn enwedig am ei gysylltiad ag Islwyn."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1886")

_c("f12c-cadw-islwynmon", _CS, "Islwyn Monument in Babell Cemetery, Ynysddu (listed building 22313, Grade II)", _CADW,
   ("A red marble monument, a slender obelisk on a plinth, with an engraved and gilded inscription on one side and an "
    "inset relief bust medallion in black finish, with ISLWYN beneath, on another; a two-tiered stone base below has a "
    "further inscription; it stands close to the front wall of Babell chapel within the walled cemetery; listed as the "
    "monument of an important figure in nineteenth-century Welsh literature, with group value with the chapel.",
    "Cofeb o farmor coch, obelisg main ar blinth, ag arysgrif wedi’i cherfio a’i goreuro ar un ochr a medaliwn penddelw "
    "cerfwedd du, ac ISLWYN oddi tano, ar ochr arall; mae arysgrif arall ar y sylfaen garreg ddeuris; saif yn agos at "
    "fur blaen capel y Babell o fewn y fynwent furiog; rhestredig fel cofeb un o ffigurau pwysig llenyddiaeth Gymraeg y "
    "bedwaredd ganrif ar bymtheg, ac yn werthfawr ynghyd â’r capel."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=22313")

_c("f12c-cadw-tvrbridge", _CS, "Taff Vale Railway Bridge at Abercynon (listed building 80763, Grade II)", _CADW,
   ("The Taff Vale Railway was the original and leading independent railway of the region; congestion on the "
    "Glamorganshire Canal in the 1830s spurred it, and its promoters were the ironmasters Sir John Josiah Guest of "
    "Dowlais and Walter Coffin, who developed coal-mining in the Rhondda; engineered by Brunel, it received Royal Assent "
    "in 1836; the section from Cardiff to Navigation House at Abercynon opened in 1840 and on to Merthyr in 1841, at "
    "first single track, doubled to Navigation House in 1847; the original line 24.5 miles long; nearby an aqueduct "
    "took the canal over the Taff, in the area still overlooked by the Navigation House Hotel, which once housed the "
    "canal company’s offices, with the Basin to the north; north of Abercynon the first route ran through a tunnel to "
    "Incline Top, replaced by a cutting in 1864; a skewed bridge of two unequal arches of rock-faced stone, with "
    "conglomerate Radyr stone in the rounded coping; listed as a large river bridge of the pioneering Taff Vale Railway.",
    "Rheilffordd Dyffryn Taf oedd rheilffordd annibynnol gyntaf a phennaf y rhanbarth; tagfeydd ar Gamlas Morgannwg yn "
    "y 1830au a’i sbardunodd, a’i hyrwyddwyr oedd y meistri haearn Syr John Josiah Guest o Ddowlais a Walter Coffin, a "
    "ddatblygodd gloddio glo yn y Rhondda; peiriannydd Brunel, a chafodd Gydsyniad Brenhinol yn 1836; agorodd y rhan o "
    "Gaerdydd i Dŷ’r Navigation yn Abercynon yn 1840 ac ymlaen i Ferthyr yn 1841, un trac i ddechrau, a’i dyblu i Dŷ’r "
    "Navigation yn 1847; y lein wreiddiol yn 24.5 milltir; gerllaw roedd traphont ddŵr yn cludo’r gamlas dros Daf, yn "
    "yr ardal y mae Gwesty Tŷ’r Navigation, a fu’n swyddfeydd y cwmni camlas, yn edrych drosti o hyd, a’r Basn i’r "
    "gogledd; i’r gogledd o Abercynon rhedai’r llwybr cyntaf drwy dwnnel i Ben yr Inclein, a roddwyd yn lle toriad yn "
    "1864; pont ar sgiw o ddau fwa anghyfartal o gerrig garw, gyda charreg gymysg Radur yn y copin crwn; rhestredig fel "
    "pont afon fawr ar Reilffordd arloesol Dyffryn Taf."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=80763")

_c("f12c-cadw-lockhouse", _CS, "Lock House, Abercynon (listed building 15669, Grade II)", _CADW,
   ("Probably built about 1795 as a lock-keeper’s house for the Glamorganshire Canal, at Five Locks between Abercynon "
    "and Quakers Yard; the canal was built to link the inland ironworks with the ports of the Bristol Channel, joining "
    "Merthyr Tydfil and Cardiff; engineered by Thomas Dadford, its chief promoters the ironmasters Richard Crawshay and "
    "Francis Homfray; authorised by an act of 1790 and opened in 1794, 25.5 miles long with 51 locks; a two-storey "
    "cottage of brown and grey squared rubble facing the line of the old canal; listed as a surviving lock house of the "
    "Glamorganshire Canal.",
    "Codwyd tua 1795 yn ôl pob tebyg yn dŷ ceidwad loc ar Gamlas Morgannwg, yn y Pum Loc rhwng Abercynon a Mynwent y "
    "Crynwyr; adeiladwyd y gamlas i gysylltu’r gweithfeydd haearn mewndirol â phorthladdoedd Môr Hafren, gan uno Merthyr "
    "Tudful a Chaerdydd; peiriannydd Thomas Dadford, a’i phrif hyrwyddwyr y meistri haearn Richard Crawshay a Francis "
    "Homfray; awdurdodwyd gan ddeddf 1790 ac agorwyd yn 1794, 25.5 milltir o hyd gydag 51 o lociau; bwthyn deulawr o "
    "rwbel sgwâr brown a llwyd yn wynebu llinell yr hen gamlas; rhestredig fel tŷ loc sydd wedi goroesi ar Gamlas "
    "Morgannwg."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15669")

# ---------------------------------------------------------------- Brut y Tywysogion
_c("f12c-brut-1199", _BS, "Brut y Tywysogion, 1171–1200 (the year 1199 in the chronicle’s reckoning)", _BRUT,
   ("‘Maelgwn, son of Rhys, got possession of the castle of Dineirth … And then Gruffudd, son of Rhys, possessed "
    "himself … of the castle of Cilgerran’ (Welsh: ‘Ac yna y goresgynnawd Gruffud ab Rys … gastell Kil Gerran’).",
    "‘Y vlwydyn rac wyneb y goresgynnawd Maelgwn uab Rys gastell Dineirth … Ac yna y goresgynnawd Gruffud ab Rys … "
    "gastell Kil Gerran’: enillodd Gruffudd ap Rhys gastell Cilgerran."),
   _LIB + "brut-tywysogion-1171-1200")

_c("f12c-brut-1204", _BS, "Brut y Tywysogion, 1201–1240 (the year 1204 in the chronicle’s reckoning)", _BRUT,
   ("‘The same year, William Marshall came with a vast army to fight against Cilgerran, which he subdued.’",
    "Y flwyddyn honno daeth William Marshal â llu mawr i ymladd yn erbyn Cilgerran, a’i goresgyn."),
   _LIB + "brut-tywysogion-1201-1240")

_c("f12c-brut-1215", _BS, "Brut y Tywysogion, 1201–1240 (the year 1215 in the chronicle’s reckoning)", _BRUT,
   ("When the garrison of Aberteifi saw they could not hold the castle they gave it to Llywelyn son of Iorwerth on the "
    "feast of St Stephen, ‘and the following day, the feast of St. John the Apostle, the castle of Cilgerran was "
    "delivered to him’ (Welsh: ‘A thrannoeth duw gwyl Ieuan ebostol y rodet castell Kil Gerran idaw’); Llywelyn and the "
    "princes went home ‘happy and joyful with victory’; the castles won on that expedition were Senghenydd, Cydweli, "
    "Carmarthen, Llansteffan, St Clears, Laugharne, Trefdraeth, Aberteifi and Cilgerran; among the princes from the south were Maelgwn son of Rhys, Rhys the Hoarse his brother, and young Rhys and Owain, sons of Gruffudd son of Rhys; and all the while there was "
    "such fine winter weather ‘as had never been seen, or heard of before’.",
    "Pan welodd castellwyr Aberteifi na allent gynnal y castell rhoesant ef i Lywelyn ab Iorwerth ddydd gŵyl Steffan, "
    "‘A thrannoeth duw gwyl Ieuan ebostol y rodet castell Kil Gerran idaw’; dychwelodd Llywelyn a’r tywysogion ‘yn "
    "hyfryt lawen … drwy uudugolyaeth’; y cestyll a enillwyd ar yr hynt honno oedd Senghennydd, Cydweli, Caerfyrddin, "
    "Llansteffan, Sanclêr, Talacharn, Trefdraeth, Aberteifi a Chilgerran; ymhlith tywysogion y de roedd Maelgwn ap Rhys, Rhys Gryg ei frawd, a Rhys Ieuanc ac Owain, meibion Gruffudd ap Rhys; a thrwy’r cyfan bu tywydd gaeaf mor deg ‘na "
    "welat [ac na chlywat] eiryoet kynno hynny’."),
   _LIB + "brut-tywysogion-1201-1240")

_c("f12c-brut-1223", _BS, "Brut y Tywysogion, 1201–1240 (the year 1223 in the chronicle’s reckoning)", _BRUT,
   ("After a day of fighting with Gruffudd son of Llywelyn, ‘the earl repaired the castle of Caermarthen and began to "
    "build the castle of Cilgerran’; soon letters came from the king and the archbishop of Canterbury summoning him, "
    "and he sailed for England with a small retinue, ‘leaving his army at Cilgerran, to carry on the work commenced’; "
    "the prince and the earl appeared together at Ludlow before the council of the king and the archbishop.",
    "Wedi diwrnod o ymladd â Gruffudd ap Llywelyn, atgyweiriodd yr iarll gastell Caerfyrddin a dechrau adeiladu castell "
    "Cilgerran; yn fuan daeth llythyrau oddi wrth y brenin ac archesgob Caergaint yn ei alw, a hwyliodd i Loegr gydag "
    "ychydig o osgordd, gan adael ei lu yng Nghilgerran i barhau’r gwaith a ddechreuwyd; ymddangosodd y tywysog a’r "
    "iarll ynghyd yn Llwydlo gerbron cyngor y brenin a’r archesgob."),
   _LIB + "brut-tywysogion-1201-1240")

# ---------------------------------------------------------------- The History of Gruffudd ap Cynan
_c("f12c-hgc-6", _HS, "The History of Gruffudd ap Cynan, section 6", _HGC,
   ("Gruffudd sailed from Waterford with a fleet given him by the king, of Danes, Irishmen and Britons, and came to "
    "Porth Clais by St Davids; Rhys, king of Deheubarth, came to the harbour with the bishops and clergy of St David’s "
    "and greeted him, ‘Welcome Gruffydd, King of the Kings of Wales’, asking his help against three kings, Caradog ap "
    "Gruffudd of Gwent, Meilir ap Rhiwallon of Powys and Trahaearn of Arwystli; Rhys promised him half his kingdom and "
    "homage; they prayed at St David’s and swore friendship on the relics; after a long day’s march they came at "
    "evening to the mountain where the kings were camped, and when Rhys asked to wait until morning Gruffudd said ‘I am "
    "for battle’; the Danes came with two-edged axes, the Irish with spears and the men of Gwynedd with sword and "
    "shield; ‘there was a contest whose memory was mighty to posterity’; Trahaearn fell, and the battle was won; the "
    "people call the hill ‘Mynydd Carn’, the Mountain of the Cairn, for a great cairn of stones over a hero of old.",
    "Hwyliodd Gruffudd o Borth Láirge gyda llynges a roddodd y brenin iddo, o Ddaniaid, Gwyddyl a Brytaniaid, a daeth i "
    "Borth Clais ger Tyddewi; daeth Rhys, brenin Deheubarth, i’r harbwr gydag esgobion a chlerigwyr Dewi a’i gyfarch, "
    "‘Croeso Gruffudd, brenin brenhinoedd Cymru’, gan ofyn ei help yn erbyn tri brenin, Caradog ap Gruffudd o Went, "
    "Meilyr ap Rhiwallon o Bowys a Thrahaearn o Arwystli; addawodd Rhys hanner ei deyrnas iddo a gwrogaeth; gweddïasant "
    "yn Nhyddewi a thyngu cyfeillgarwch ar y creiriau; wedi diwrnod hir o ymdaith daethant gyda’r hwyr i’r mynydd lle’r "
    "oedd y brenhinoedd yn gwersylla, a phan ofynnodd Rhys am aros hyd y bore dywedodd Gruffudd y byddai’n ymladd; daeth "
    "y Daniaid â bwyeill daufiniog, y Gwyddyl â gwaywffyn a gwŷr Gwynedd â chleddyf a tharian; bu ymladd y bu cof mawr "
    "amdano i’r oesoedd wedyn; syrthiodd Trahaearn, ac enillwyd y frwydr; geilw’r bobl y bryn yn ‘Fynydd Carn’, am fod "
    "carnedd fawr o gerrig yno dros arwr gynt."),
   _LIB + "hanes-gruffudd-ap-cynan-5-8")

_c("f12c-hgc-11", _HS, "The History of Gruffudd ap Cynan, sections 11–12", _HGC,
   ("Gruffudd went to the court of Henry, king of England, and through the help of Hervé, bishop of Bangor, gained his "
    "friendship, and the king gave him Llŷn, Eifionydd, Ardudwy and Arllechwedd; from then on everything prospered, "
    "people came to him from Rhos and his people grew, and he settled Anglesey and won back the other commotes; he "
    "reigned many years ‘happily and mightily, with mildness and peace’, in friendship with Henry and with Murchad, king "
    "of Ireland; the people of Gwynedd built churches everywhere, planted woods, made orchards and gardens with walls "
    "and ditches, and walled buildings; he made great churches in his chief places and built courts; at the end he "
    "sent twenty shillings to Christ Church in Dublin, where he was born and reared, and the same to the chief churches "
    "of Ireland, to St David’s and to the monasteries of Chester and Shrewsbury, more to Bangor, and ten shillings each "
    "to Holyhead, Penmon, Clynnog, Enlli, Meifod, Llanarmon and Dineirth; David, bishop of Bangor, Symeon the "
    "archdeacon and the prior of Chester came to him; he blessed his sons and bade them be brave; to Queen Angharad he "
    "gave half his goods and the harbour of Abermenai; Welsh, Irish and Danes mourned him; he died aged eighty-two and "
    "was buried at Bangor, in a vault on the left of the great altar.",
    "Aeth Gruffudd i lys Harri, brenin Lloegr, a thrwy gymorth Hervé, esgob Bangor, enillodd ei gyfeillgarwch, a rhoddodd "
    "y brenin iddo Lŷn, Eifionydd, Ardudwy ac Arllechwedd; o hynny ymlaen llwyddodd popeth, daeth pobl ato o’r Rhos a "
    "chynyddodd ei bobl, a gwladychodd Fôn ac adennill y cymydau eraill; teyrnasodd flynyddoedd lawer yn ddedwydd ac yn "
    "nerthol, mewn tirionwch a heddwch, yn gyfaill i Harri ac i Murchad, brenin Iwerddon; codai pobl Gwynedd eglwysi ym "
    "mhobman, plannu coedydd, gwneud perllannau a gerddi â muriau a ffosydd, ac adeiladau caerog; gwnaeth yntau eglwysi "
    "mawr yn ei brif lysoedd a chodi llysoedd; ar y diwedd anfonodd ugain swllt i Eglwys Crist yn Nulyn, lle ganed ac y "
    "maged ef, a’r un faint i brif eglwysi Iwerddon, i Dyddewi ac i fynachlogydd Caer ac Amwythig, mwy i Fangor, a deg "
    "swllt yr un i Gaergybi, Penmon, Clynnog, Enlli, Meifod, Llanarmon a Dineirth; daeth Dafydd, esgob Bangor, Symeon yr "
    "archddiacon a phrior Caer ato; bendithiodd ei feibion a’u siarsio i fod yn ddewr; i’r frenhines Angharad rhoddodd "
    "hanner ei dda a harbwr Abermenai; galarodd y Cymry, y Gwyddyl a’r Daniaid amdano; bu farw yn ddwy a phedwar ugain "
    "oed a’i gladdu ym Mangor, mewn cell ar y chwith i’r allor fawr."),
   _LIB + "hanes-gruffudd-ap-cynan-9-12")

# ---------------------------------------------------------------- Others
_c("f12c-ebsco-duffy", ("EBSCO", "EBSCO"), "Duffy (Research Starters: Biography)",
   ("EBSCO Research Starters", "EBSCO Research Starters"),
   ("In 2003 she was a contestant on the Welsh television talent show Wawffactor and came second; the next year she "
    "signed with A&M Records; her three-track EP Aimée Duffy (2004) came from an independent recording session; she then "
    "moved to London and met the former Suede guitarist Bernard Butler; the single Rockferry came out in December 2007 "
    "and the album followed worldwide in March 2008; Mercy reached number one in many countries; Well, Well, Well, the "
    "first single from Endlessly, came out in October 2010 and the album the next month; after Endlessly she announced "
    "a long break from music; in a film of 2015 she played the singer Timi Yuro and recorded songs for its soundtrack; "
    "in June 2020 she released River in the Sky, and later that year Something Beautiful, a radio exclusive.",
    "Yn 2003 bu’n cystadlu yn sioe dalent deledu Gymraeg Wawffactor a dod yn ail; y flwyddyn wedyn arwyddodd gydag A&M "
    "Records; daeth ei EP tair cân Aimée Duffy (2004) o sesiwn recordio annibynnol; yna symudodd i Lundain a chyfarfod "
    "â Bernard Butler, cyn-gitarydd Suede; daeth y sengl Rockferry allan yn Rhagfyr 2007 a’r albwm ledled y byd ym "
    "Mawrth 2008; aeth Mercy i rif un mewn llawer gwlad; daeth Well, Well, Well, y sengl gyntaf o Endlessly, allan yn "
    "Hydref 2010 a’r albwm y mis wedyn; wedi Endlessly cyhoeddodd egwyl hir o gerddoriaeth; mewn ffilm yn 2015 chwaraeodd "
    "y gantores Timi Yuro a recordio caneuon i’w thrac sain; ym Mehefin 2020 rhyddhaodd River in the Sky, ac yn "
    "ddiweddarach y flwyddyn honno Something Beautiful, ar y radio’n unig."),
   "https://www.ebsco.com/research-starters/biography/duffy")

_c("f12c-nobel-press", ("NobelPrize.org", "NobelPrize.org"), "The Nobel Prize in Physics 1973: Press release",
   ("Royal Swedish Academy of Sciences, NobelPrize.org", "Academi Wyddorau Frenhinol Sweden, NobelPrize.org"),
   ("The prize went to Leo Esaki, Ivar Giaever and Brian D. Josephson for their discoveries about tunnelling in "
    "solids; in quantum physics electrons behave as both particles and waves, and the waves can pass through a barrier "
    "that would be forbidden to a particle, which is called tunnelling; Esaki, at the Sony research laboratory in Japan, "
    "proved a new kind of tunnelling in a semiconductor in a paper of 1958, which led to the tunnel diode; in 1960 "
    "Giaever, at General Electric in Schenectady, showed tunnelling through a very thin oxide layer between metals, "
    "giving direct evidence of the energy gap in superconductors; Giaever’s experiments inspired the young physicist "
    "Josephson, and in 1962 he predicted entirely new effects: a supercurrent can flow through a tunnel barrier with no "
    "voltage, and a steady voltage across the barrier gives a high-frequency current in the microwave range; the "
    "predictions were confirmed within a year or so; the three discoveries were made independently but are closely "
    "related; the Josephson effects led to a revision of the values of the fundamental constants, a new way of measuring "
    "voltages accurately, and an extremely sensitive interferometric method with many uses in precision measurement.",
    "Aeth y wobr i Leo Esaki, Ivar Giaever a Brian D. Josephson am eu darganfyddiadau am dwnelu mewn solidau; mewn "
    "ffiseg cwantwm mae electronau’n ymddwyn fel gronynnau a thonnau, a gall y tonnau fynd drwy rwystr a fyddai’n "
    "waharddedig i ronyn, sef twnelu; profodd Esaki, yn labordy ymchwil Sony yn Japan, fath newydd o dwnelu mewn "
    "lled-ddargludydd mewn papur yn 1958, a arweiniodd at y deuod twnnel; yn 1960 dangosodd Giaever, yn General Electric "
    "yn Schenectady, dwnelu drwy haen ocsid denau iawn rhwng metelau, gan roi tystiolaeth uniongyrchol o’r bwlch egni "
    "mewn uwch-ddargludyddion; ysbrydolodd arbrofion Giaever y ffisegydd ifanc Josephson, ac yn 1962 rhagfynegodd "
    "effeithiau cwbl newydd: gall uwch-gerrynt lifo drwy rwystr twnnel heb foltedd, ac mae foltedd cyson ar draws y "
    "rhwystr yn rhoi cerrynt amledd uchel yn yr ystod microdon; cadarnhawyd y rhagfynegiadau o fewn tua blwyddyn; "
    "gwnaed y tri darganfyddiad yn annibynnol ond maent yn perthyn yn agos; arweiniodd effeithiau Josephson at ddiwygio "
    "gwerthoedd y cysonion sylfaenol, ffordd newydd o fesur foltedd yn fanwl, a dull interfferometrig hynod sensitif â "
    "llawer o ddefnyddiau mewn mesur manwl."),
   "https://www.nobelprize.org/prizes/physics/1973/press-release/")

_c("f12c-nobel-lecture", ("NobelPrize.org", "NobelPrize.org"), "Brian D. Josephson, Nobel Lecture: The Discovery of Tunnelling Supercurrents",
   ("NobelPrize.org; Nobel Lectures, Physics 1971–1980 (1992)", "NobelPrize.org; Nobel Lectures, Physics 1971–1980 (1992)"),
   ("Josephson gave his Nobel Lecture, ‘The Discovery of Tunnelling Supercurrents’, on 12 December 1973; it was printed in "
    "Nobel Lectures, Physics 1971–1980, edited by Stig Lundqvist (World Scientific, 1992).",
    "Traddododd Josephson ei Ddarlith Nobel, ‘The Discovery of Tunnelling Supercurrents’, ar 12 Rhagfyr 1973; fe’i "
    "hargraffwyd yn Nobel Lectures, Physics 1971–1980, dan olygyddiaeth Stig Lundqvist (World Scientific, 1992)."),
   "https://www.nobelprize.org/prizes/physics/1973/josephson/lecture/")

_c("f12c-cam-josephson", ("Cavendish Laboratory", "Labordy Cavendish"), "Prof. Brian Josephson FRS, Emeritus Professor of Physics",
   ("Cavendish Laboratory, University of Cambridge", "Labordy Cavendish, Prifysgol Caergrawnt"),
   ("After a postdoctoral year as Research Assistant Professor at the University of Illinois at Urbana-Champaign "
    "(1965–66) he returned to Cambridge, where he was made Assistant Director of Research at the Cavendish Laboratory in "
    "1967; elected a Fellow of the Royal Society in 1970, the same year he was given a National Science Foundation "
    "Fellowship by Cornell University; Reader in Physics in 1972 and Professor of Physics from 1974 until he retired in "
    "2007.",
    "Wedi blwyddyn ôl-ddoethurol yn Athro Cynorthwyol Ymchwil ym Mhrifysgol Illinois yn Urbana-Champaign (1965–66) "
    "dychwelodd i Gaergrawnt, lle’i gwnaed yn Gyfarwyddwr Ymchwil Cynorthwyol yn Labordy Cavendish yn 1967; etholwyd ef "
    "yn Gymrawd y Gymdeithas Frenhinol yn 1970, yr un flwyddyn ag y cafodd Gymrodoriaeth y National Science Foundation "
    "gan Brifysgol Cornell; Darllenydd mewn Ffiseg yn 1972 ac Athro Ffiseg o 1974 nes iddo ymddeol yn 2007."),
   "https://www.phy.cam.ac.uk/profile/prof-brian-josephson/")

_c("f12c-bff-kj", ("British Forces Foundation", "British Forces Foundation"), "New Year’s Honour for Katherine Jenkins (1 January 2014)",
   ("The British Forces Foundation", "The British Forces Foundation"),
   ("Katherine Jenkins, a trustee of the British Forces Foundation, was awarded an OBE in the New Year Honours in "
    "recognition of her work with the charity; towards the end of 2013 she had travelled with the Foundation to "
    "Afghanistan to entertain the troops; she wrote that she shared the honour with ‘our brave service men & women "
    "worldwide’.",
    "Dyfarnwyd OBE yn Anrhydeddau’r Flwyddyn Newydd i Katherine Jenkins, un o ymddiriedolwyr y British Forces "
    "Foundation, i gydnabod ei gwaith gyda’r elusen; tua diwedd 2013 roedd wedi teithio gyda’r Sefydliad i Affganistan i "
    "ddiddanu’r milwyr; ysgrifennodd ei bod yn rhannu’r anrhydedd â’r dynion a’r menywod dewr yn y lluoedd ledled y "
    "byd."),
   "https://bff.org.uk/news/new-years-honour-katherine-jenkins")

_c("f12c-cfm-kj-obe", ("Classic FM", "Classic FM"), "Katherine Jenkins collects OBE at Buckingham Palace (14 March 2014)",
   ("Classic FM", "Classic FM"),
   ("On 14 March 2014 she went to Buckingham Palace to receive her OBE, awarded for services to music and charity work, "
    "marking her ten years in music and her fundraising; she had flown to Camp Bastion in Afghanistan to meet the troops "
    "and give two special concerts, and raised more than £25,000 for Macmillan Cancer Support by running the London "
    "Marathon.",
    "Ar 14 Mawrth 2014 aeth i Balas Buckingham i dderbyn ei OBE, a ddyfarnwyd am wasanaeth i gerddoriaeth a gwaith "
    "elusennol, i nodi ei deng mlynedd ym myd cerddoriaeth a’i chodi arian; roedd wedi hedfan i Camp Bastion yn "
    "Affganistan i gyfarfod â’r milwyr a rhoi dau gyngerdd arbennig, a chodi dros £25,000 at Gymorth Canser Macmillan "
    "drwy redeg Marathon Llundain."),
   "https://classicfm.com/artists/katherine-jenkins/katherine-jenkins-news/obe")

_c("f12c-bbc-kj-xmas", ("BBC Media Centre", "BBC Media Centre"), "Katherine Jenkins OBE returns to Wales to lead a special homecoming Christmas concert for the BBC (5 December 2023)",
   ("BBC Media Centre", "BBC Media Centre"),
   ("Christmas with Katherine Jenkins was shown on BBC Two and BBC One Wales on Saturday 23 December 2023 at 7.10pm; she "
    "played Swansea Arena for the first time, with guests Michael Sheen, Jack Savoretti, the opera singer Wynne Evans "
    "and the pianist Chloe Flower, and a 31-piece band conducted by Ken Burton; she said ‘There really is no place like "
    "home’; the programme also showed her visit to the Cardiff Royal Marines, ‘a nod to her commitment to the forces’, "
    "and to Tŷ Olwen Hospice to honour its work; produced by Afanti for BBC Wales.",
    "Darlledwyd Christmas with Katherine Jenkins ar BBC Two a BBC One Wales nos Sadwrn 23 Rhagfyr 2023 am 7.10pm; canodd "
    "yn Arena Abertawe am y tro cyntaf, gyda’r gwesteion Michael Sheen, Jack Savoretti, y canwr opera Wynne Evans a’r "
    "bianydd Chloe Flower, a band o 31 dan arweiniad Ken Burton; dywedodd nad oes unman yn debyg i gartref; dangosodd y "
    "rhaglen hefyd ei hymweliad â Môr-filwyr Brenhinol Caerdydd, arwydd o’i hymrwymiad i’r lluoedd, ac â Hosbis Tŷ "
    "Olwen i anrhydeddu ei gwaith; cynhyrchwyd gan Afanti i BBC Cymru."),
   "https://www.bbc.co.uk/mediacentre/2023/katherine-jenkins-obe-wales-special-homecoming-christmas-concert-bbc")

_c("f12c-hansard-1918", ("Hansard", "Hansard"), "Armistice with Germany: Prime Minister’s statement (HC Deb 11 November 1918, vol 110, cc2454–5 and 2463–4)",
   ("House of Commons, Hansard", "Tŷ’r Cyffredin, Hansard"),
   ("Immediately after prayers the Prime Minister, Mr Lloyd George, rose and said that the armistice ‘was signed this "
    "morning at five o’clock, after a discussion which was prolonged all night’, and read the conditions, warning that "
    "corrections had come by telephone; he ended: ‘Thus at eleven o’clock this morning came to an end the cruellest and "
    "most terrible War that has ever scourged mankind. I hope we may say that thus, this fateful morning, came to an end "
    "all wars. This is no time for words’; he moved that the House adjourn and go to St Margaret’s ‘to give humble and "
    "reverent thanks for the deliverance of the world from its great peril’; Mr Asquith agreed; the Speaker led the way "
    "with the Mace, as on 4 August, and the Commons, with the Lords, attended a service of thanksgiving at St Margaret’s, "
    "Westminster.",
    "Yn syth wedi’r gweddïau cododd y Prif Weinidog, Mr Lloyd George, a dweud i’r cadoediad gael ei arwyddo am bump o’r "
    "gloch y bore hwnnw wedi trafod drwy’r nos, a darllen yr amodau, gan rybuddio bod cywiriadau wedi dod ar y ffôn; "
    "gorffennodd drwy ddweud i’r rhyfel creulonaf a mwyaf ofnadwy a fu erioed ddod i ben am un ar ddeg y bore hwnnw, a’i "
    "obaith i bob rhyfel ddod i ben; nid oedd yn amser i eiriau; cynigiodd fod y Tŷ’n gohirio ac yn mynd i St "
    "Margaret’s i roi diolch gostyngedig am waredu’r byd o’i berygl mawr; cytunodd Mr Asquith; arweiniodd y Llefarydd y "
    "ffordd gyda’r Byrllysg, fel ar 4 Awst, a mynychodd y Cyffredin, gyda’r Arglwyddi, wasanaeth diolchgarwch yn St "
    "Margaret’s, San Steffan."),
   "https://api.parliament.uk/historic-hansard/commons/1918/nov/11/time-limit-for-reply")

_c("f12c-wcia-book", ("WCIA", "WCIA"), "Wales’ WW1 Book of Remembrance",
   ("Welsh Centre for International Affairs, Temple of Peace, Cardiff", "Canolfan Materion Rhyngwladol Cymru, Teml Heddwch, Caerdydd"),
   ("The Book of Remembrance, the roll of the fallen that goes with the National War Memorial in Alexandra Gardens, "
    "rests in the Temple of Peace on a pedestal of black Belgian marble and French bronze; bound in Moroccan leather, "
    "with over 1,100 pages of handmade vellum, each name written in medieval revival illumination with gold leaf and "
    "Indian inks; its making over several years was overseen by the calligrapher Graily Hewitt of Lincoln’s Inn, and the "
    "names were written by a group of women working at Midhurst in Sussex; there were no central lists in the 1920s, so "
    "the names were gathered town by town, village by village, street by street; long said to hold 35,000 names, it was "
    "found when WCIA and the National Library of Wales digitised it in 2016–17 to hold 39,917; names are recorded by "
    "regiment and battalion, sailors by their ship.",
    "Mae’r Llyfr Cofio, rhestr y meirw sy’n mynd gyda’r Gofeb Ryfel Genedlaethol yng Ngerddi Alexandra, yn gorwedd yn "
    "y Deml Heddwch ar bedestal o farmor du o Wlad Belg ac efydd o Ffrainc; mewn rhwymiad lledr Moroco, gyda thros 1,100 "
    "o dudalennau o felwm wedi’i wneud â llaw, a phob enw wedi’i ysgrifennu mewn goliwiad adfywiad canoloesol â deilen "
    "aur ac incau India; goruchwyliwyd ei wneud dros sawl blwyddyn gan y caligraffydd Graily Hewitt o Lincoln’s Inn, ac "
    "ysgrifennwyd yr enwau gan grŵp o fenywod yn gweithio yn Midhurst yn Sussex; nid oedd rhestrau canolog yn y 1920au, "
    "felly casglwyd yr enwau dref wrth dref, pentref wrth bentref, stryd wrth stryd; dywedid ers tro fod ynddo 35,000 o "
    "enwau, ond pan ddigidodd WCIA a’r Llyfrgell Genedlaethol ef yn 2016–17 cafwyd bod ynddo 39,917; cofnodir yr enwau "
    "fesul catrawd a bataliwn, a’r morwyr fesul llong."),
   "https://www.wcia.org.uk/?p=21937")

_c("f12c-mw-aftermath", ("Museum Wales", "Amgueddfa Cymru"), "Aftermath: remembering the Great War in Wales (10 November 2011)",
   ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
   ("Of the 700,000 British servicemen who lost their lives in the First World War, 35,000 are listed in the Welsh Book "
    "of Remembrance; the decision of 1915 not to bring bodies home from the battlefield had far-reaching effects on how "
    "the dead were remembered; the many hundreds of local war memorials across Wales show the wish for an immediate and "
    "lasting reminder of the dead, as communities sought public acknowledgement of their loss; the inscriptions speak "
    "of honour, sacrifice and loyalty, often in Welsh and English, or, as at Swansea, in Latin.",
    "O’r 700,000 o filwyr Prydeinig a gollodd eu bywydau yn y Rhyfel Byd Cyntaf, rhestrir 35,000 yn Llyfr Cofio Cymru; "
    "cafodd y penderfyniad yn 1915 i beidio â dod â chyrff adref o faes y gad effaith bellgyrhaeddol ar y ffordd y "
    "cofid y meirw; mae’r cannoedd lawer o gofebion rhyfel lleol ledled Cymru yn dangos yr awydd am gofeb sydyn a "
    "pharhaol i’r meirw, wrth i gymunedau geisio cydnabyddiaeth gyhoeddus o’u colled; mae’r arysgrifau’n sôn am "
    "anrhydedd, aberth a ffyddlondeb, yn aml yn Gymraeg a Saesneg, neu, fel yn Abertawe, yn Lladin."),
   "https://museum.wales/articles/2011-11-10/Aftermath-remembering-the-Great-War-in-Wales")


# ================================================================ Duffy
ADD["person:duffy"] = dict(
    en=["## From Wawffactor to A&M",
        "All of that grew from a start in Cymraeg. In 2003 Aimée Duffy came second on Wawffactor, the Welsh television talent show, and the next year she signed with A&M Records.[[cite:f12c-ebsco-duffy]] Her first record came out the same year: a three-track EP made at an independent recording session, which took her own full name, Aimée Duffy, as its title.[[cite:f12c-ebsco-duffy]]",
        "Then came the move to London, and there she met Bernard Butler, the former guitarist of the band Suede, who became one of the writers of her first album.[[cite:f12c-ebsco-duffy]] The work took years, but it was ready at the end of 2007. The song Rockferry came out as a single in December 2007, and the album of the same name followed across the world in March 2008. Then Mercy went to number one, not only in Britain but in country after country.[[cite:f12c-ebsco-duffy]]",
        "## Three Brits and a Grammy",
        "The honours came together in February 2009. In the United States Rockferry won the Grammy for the best pop vocal album, and ten days later, at the Brit Awards in London, Duffy won three more: British female solo artist, British breakthrough act and the best British album. By then Rockferry had sold close to five million copies around the world.[[cite:g67-it-duffy-brits]]",
        "She was twenty-four years old. The Daily Post, the paper of north Wales, told its readers that the Cymraeg-speaking singer from Nefyn had won all three, and that Rockferry had sold four and a half million copies.[[cite:g67-dp-duffy-brits]] Few singers from Wales had ever stood so high in a single year.",
        "## A Second Album and the Screen",
        "Duffy did not stand still. Her second album, Endlessly, was led by the single Well, Well, Well, which came out in October 2010, and the album followed the next month.[[cite:f12c-ebsco-duffy]] After Endlessly she announced a long break from music.[[cite:f12c-ebsco-duffy]]",
        "She still gave her voice to the screen. In a feature film of 2015 she played the American singer Timi Yuro, and she recorded songs for its soundtrack.[[cite:f12c-ebsco-duffy]] Then, in June 2020, she came back with a new song, River in the Sky, and later that year with another, Something Beautiful, first heard on the radio.[[cite:f12c-ebsco-duffy]] The voice that had filled the charts in 2008 was heard again.",
        "## Nefyn in Lewis’s Day",
        "Duffy’s home town has had its moments in the wider world before. Samuel Lewis, writing in 1849, counted 1,656 people (from the census of 1841) in the borough and parish of Nefyn, in the old commote of Dinllaen. He writes that in 1284 Edward I chose Nefyn for a great festival after his conquest, holding a Round Table in honour of Arthur, with a tournament attended by knights from England and from abroad, and that traces of the round earthwork could still be seen on the road to Edern.[[cite:f12c-lewis-nevin]]",
        "Edward the Black Prince gave the place to Nigel de Lohareyn for his service at Poitiers, and by a charter made it a free borough, with a guild of merchants, two yearly fairs and a market. Richard II confirmed the charter, and in Lewis’s day Nefyn still had its mayor, who held office for life, its two bailiffs and its burgesses.[[cite:f12c-lewis-nevin]]",
        "The town stood at the foot of the Eifl, with a large well in its centre whose stream ran beside the main street. Its trade went by sea: eggs, poultry and pigs were shipped to Liverpool by steam packet, and coal came back. Again and again men planned to make nearby Porth Dinllaen the port for Ireland, by an act of 1806, by a survey of 1837 and by a railway act of 1845, but each time the plan was given up and Holyhead was chosen instead.[[cite:f12c-lewis-nevin]] The harbour for Dublin was never built. But more than a century and a half later a voice from Nefyn travelled further than any packet boat.",
        ],
    cy=["## O Wawffactor i A&M",
        "Tyfodd hyn oll o ddechrau yn Gymraeg. Yn 2003 daeth Aimée Duffy yn ail ar Wawffactor, y sioe dalent deledu Gymraeg, a’r flwyddyn wedyn arwyddodd gydag A&M Records.[[cite:f12c-ebsco-duffy]] Daeth ei record gyntaf allan yr un flwyddyn: EP tair cân a wnaed mewn sesiwn recordio annibynnol, ac a gymerodd ei henw llawn, Aimée Duffy, yn deitl.[[cite:f12c-ebsco-duffy]]",
        "Yna daeth y symud i Lundain, ac yno cyfarfu â Bernard Butler, cyn-gitarydd y band Suede, a ddaeth yn un o awduron ei halbwm cyntaf.[[cite:f12c-ebsco-duffy]] Cymerodd y gwaith flynyddoedd, ond roedd yn barod ddiwedd 2007. Daeth y gân Rockferry allan yn sengl yn Rhagfyr 2007, a dilynodd yr albwm o’r un enw ledled y byd ym Mawrth 2008. Yna aeth Mercy i rif un, nid yn unig ym Mhrydain ond mewn gwlad ar ôl gwlad.[[cite:f12c-ebsco-duffy]]",
        "## Tair gwobr Brit a Grammy",
        "Daeth yr anrhydeddau gyda’i gilydd yn Chwefror 2009. Yn yr Unol Daleithiau enillodd Rockferry y Grammy am yr albwm lleisiol pop gorau, a deg diwrnod yn ddiweddarach, yng ngwobrau’r Brit yn Llundain, enillodd Duffy dair arall: artist unigol benywaidd Prydeinig, yr act newydd Brydeinig orau a’r albwm Prydeinig gorau. Erbyn hynny roedd Rockferry wedi gwerthu bron i bum miliwn o gopïau ledled y byd.[[cite:g67-it-duffy-brits]]",
        "Roedd yn bedair ar hugain oed. Dywedodd y Daily Post, papur y gogledd, wrth ei ddarllenwyr fod y gantores Gymraeg o Nefyn wedi ennill y tair, a bod Rockferry wedi gwerthu pedair miliwn a hanner o gopïau.[[cite:g67-dp-duffy-brits]] Ychydig o gantorion o Gymru a safodd erioed mor uchel mewn un flwyddyn.",
        "## Ail albwm a’r sgrin",
        "Ni safodd Duffy yn ei hunfan. Arweiniwyd ei hail albwm, Endlessly, gan y sengl Well, Well, Well, a ddaeth allan yn Hydref 2010, a dilynodd yr albwm y mis wedyn.[[cite:f12c-ebsco-duffy]] Wedi Endlessly cyhoeddodd y byddai’n cymryd egwyl hir o gerddoriaeth.[[cite:f12c-ebsco-duffy]]",
        "Rhoddodd ei llais i’r sgrin o hyd. Mewn ffilm yn 2015 chwaraeodd y gantores Americanaidd Timi Yuro, a recordiodd ganeuon i’w thrac sain.[[cite:f12c-ebsco-duffy]] Yna, ym Mehefin 2020, daeth yn ôl gyda chân newydd, River in the Sky, ac yn ddiweddarach y flwyddyn honno gydag un arall, Something Beautiful, a glywyd gyntaf ar y radio.[[cite:f12c-ebsco-duffy]] Clywyd eto’r llais a lanwodd y siartiau yn 2008.",
        "## Nefyn yn nyddiau Lewis",
        "Cafodd tref enedigol Duffy ei munudau yn y byd mawr o’r blaen. Cyfrifodd Samuel Lewis, yn ysgrifennu yn 1849, 1,656 o bobl (yn ôl cyfrifiad 1841) ym mwrdeistref a phlwyf Nefyn, yn hen gwmwd Dinllaen. Dywed iddo fod Edward I, yn 1284, wedi dewis Nefyn ar gyfer gŵyl fawr wedi ei goncwest, gan gynnal Bord Gron er anrhydedd i Arthur, gyda thwrnamaint a fynychwyd gan farchogion o Loegr a thramor, a bod olion y clawdd crwn i’w gweld o hyd ar y ffordd i Edern.[[cite:f12c-lewis-nevin]]",
        "Rhoddodd Edward y Tywysog Du y lle i Nigel de Lohareyn am ei wasanaeth yn Poitiers, a thrwy siarter ei gwneud yn fwrdeistref rydd, gyda gild o fasnachwyr, dwy ffair flynyddol a marchnad. Cadarnhaodd Richard II y siarter, ac yn nyddiau Lewis roedd gan Nefyn o hyd ei maer, a ddaliai’r swydd am oes, ei dau feili a’i bwrdeisiaid.[[cite:f12c-lewis-nevin]]",
        "Safai’r dref wrth droed yr Eifl, gyda ffynnon fawr yn ei chanol a’i ffrwd yn rhedeg wrth ymyl y brif stryd. Ar y môr yr âi ei masnach: cludid wyau, dofednod a moch i Lerpwl ar longau stêm, a deuai glo yn ôl. Dro ar ôl tro bwriadwyd gwneud Porthdinllaen gerllaw yn borthladd i Iwerddon, drwy ddeddf 1806, drwy arolwg 1837 a thrwy ddeddf rheilffordd 1845, ond bob tro rhoddwyd y gorau i’r cynllun a dewiswyd Caergybi yn hytrach.[[cite:f12c-lewis-nevin]] Ni chodwyd yr harbwr i Ddulyn erioed. Ond dros ganrif a hanner yn ddiweddarach teithiodd llais o Nefyn ymhellach nag unrhyw long bost.",
        ],
)

# ================================================================ Neyland
ADD["town:town-neyland"] = dict(
    en=["## Llanstadwell Parish in 1849",
        "To see what Brunel found, it helps to look at the parish as it was just before he came. Samuel Lewis described Llanstadwell in 1849, seven years before the first train. It lay on the northern shore of Milford Haven, three miles east of Milford, and had 833 people. Much of its land was fertile and well farmed, though some of the hill ground was so steep that it hardly repaid the cost of ploughing. Few of its farmers, he wrote, had much capital to spend. He gave the name in its old form too, Llan-Studwal, the church of Tudwal.[[cite:f12c-lewis-llanstadwell]]",
        "Lewis noticed that the roads were better than they had been, but still far from good, and he thought this a pity, for traffic between Haverfordwest, Milford and Pembroke Dock was growing every year. The new dockyard at Pembroke Dock, straight across the water, had already brought many more people into the parish. He praised the view as well: the wide sheet of water of the Haven to the south, the open sea to the west, and richly farmed country to the north and east.[[cite:f12c-lewis-llanstadwell]]",
        "## The Dockyard That Was Never Built",
        "Long before the railway, Nayland had nearly become a naval town. Lewis writes that a dockyard was once planned there, and land was bought on both sides of the harbour for works to guard it. One of the forts on the south side of the Haven was well on its way.[[cite:f12c-lewis-llanstadwell]]",
        "The chief promoter of the plan was Sir John Philipps, father of the late Lord Milford. When he died the scheme was dropped, but not before two warships had been built here: the Prince of Wales, of seventy-four guns, and the frigate Milford.[[cite:f12c-lewis-llanstadwell]] The navy’s yard rose instead on the other shore, at Pembroke Dock, and it was the nearness of that dockyard, Lewis says, that had swelled the parish.[[cite:f12c-lewis-llanstadwell]] So ships had already been launched from these shores when the shipwrights of Neyland were still to come, and the deep, sheltered water that tempted the navy would later tempt Brunel too.",
        "## St Tudwal’s Church and the Mathias School",
        "The heart of the old parish was its church, dedicated to St Tudwal, an ancient building in good repair, standing on the very edge of the Haven in the south of the parish. The Baptists and the Wesleyan Methodists each had a chapel, and each held a Sunday school. The living was a vicarage, in the gift of the Rev. A. Crymes in Lewis’s day. Among the good houses of the parish Lewis named Jordanston, Hayston and Newton.[[cite:f12c-lewis-llanstadwell]]",
        "Hayston gave the parish its school. Richard Mathias of Hayston left all his personal estate, nearly £1,900, to found a charity school for the poor children of Llanstadwell and of Rosemarket next door, with the clergy of both parishes among its trustees. Law costs cut the gift to £1,278, which gave £44 12s a year, and his deed laid down that the school must be held in Llanstadwell.[[cite:f12c-lewis-llanstadwell]]",
        "Older than all of these were two ancient British camps, each about an acre in size, whose banks could still be seen, one of them at the north-eastern end of the parish.[[cite:f12c-lewis-llanstadwell]] When the railway families arrived in 1856, this was the parish they joined: a church by the water, chapels with their Sunday schools, a school endowed by a local squire, and camps on the land older than any of them. On that old foundation Brunel’s new town was built, and many of its men would work as shipwrights in the same dockyard whose growth Lewis had watched across the water.",
        ],
    cy=["## Plwyf Llanstadwell yn 1849",
        "I weld beth a gafodd Brunel, mae’n help edrych ar y plwyf fel yr oedd cyn iddo ddod. Disgrifiodd Samuel Lewis Lanstadwell yn 1849, saith mlynedd cyn y trên cyntaf. Gorweddai ar lan ogleddol Aberdaugleddau, dair milltir i’r dwyrain o Aberdaugleddau’r dref, ac roedd ynddo 833 o bobl. Roedd llawer o’i dir yn ffrwythlon ac wedi’i ffermio’n dda, er bod peth o’r tir uchel mor serth fel mai prin y talai’r gost o’i aredig. Ychydig o’i ffermwyr, meddai, oedd â llawer o gyfalaf i’w wario. Rhoddodd yr enw yn ei hen ffurf hefyd, Llan-Studwal, eglwys Tudwal.[[cite:f12c-lewis-llanstadwell]]",
        "Sylwodd Lewis fod y ffyrdd yn well nag y buont, ond yn bell o fod yn dda o hyd, a thybiai fod hyn yn drueni, gan fod y drafnidiaeth rhwng Hwlffordd, Aberdaugleddau a Doc Penfro yn cynyddu bob blwyddyn. Roedd yr iard longau newydd yn Noc Penfro, yn union dros y dŵr, eisoes wedi dod â llawer mwy o bobl i’r plwyf. Canmolodd yr olygfa hefyd: llen lydan o ddŵr yr Hafan i’r de, y môr agored i’r gorllewin, a gwlad wedi’i ffermio’n gyfoethog i’r gogledd a’r dwyrain.[[cite:f12c-lewis-llanstadwell]]",
        "## Yr iard longau na chodwyd mohoni",
        "Ymhell cyn y rheilffordd, bu Nayland bron â mynd yn dref y llynges. Dywed Lewis fod iard longau wedi’i chynllunio yno unwaith, a bod tir wedi’i brynu ar ddwy ochr yr harbwr ar gyfer gweithfeydd i’w gwarchod. Roedd un o’r caerau ar ochr ddeheuol yr Hafan ymhell ar ei ffordd.[[cite:f12c-lewis-llanstadwell]]",
        "Prif hyrwyddwr y cynllun oedd Syr John Philipps, tad y diweddar Arglwydd Milford. Pan fu farw rhoddwyd y gorau i’r cynllun, ond nid cyn adeiladu dwy long ryfel yma: y Prince of Wales, o saith deg pedwar o ynnau, a’r ffrigad Milford.[[cite:f12c-lewis-llanstadwell]] Ar y lan arall, yn Noc Penfro, y cododd iard y llynges yn hytrach, ac agosrwydd yr iard honno, medd Lewis, a oedd wedi chwyddo’r plwyf.[[cite:f12c-lewis-llanstadwell]] Felly lansiwyd llongau o’r glannau hyn eisoes cyn dyddiau seiri llongau Neyland, a byddai’r dŵr dwfn, cysgodol a ddenodd y llynges yn denu Brunel hefyd maes o law.",
        "## Eglwys Sant Tudwal ac ysgol Mathias",
        "Calon yr hen blwyf oedd ei eglwys, wedi’i chysegru i Sant Tudwal, adeilad hynafol mewn cyflwr da, yn sefyll ar fin yr Hafan yn ne’r plwyf. Roedd gan y Bedyddwyr a’r Methodistiaid Wesleaidd gapel yr un, a chynhaliai pob un ysgol Sul. Ficeriaeth oedd y fywoliaeth, yn rhodd y Parch. A. Crymes yn nyddiau Lewis. Ymhlith tai da’r plwyf enwodd Lewis Jordanston, Hayston a Newton.[[cite:f12c-lewis-llanstadwell]]",
        "Hayston a roddodd ei ysgol i’r plwyf. Gadawodd Richard Mathias o Hayston ei holl eiddo personol, bron £1,900, i sefydlu ysgol elusennol i blant tlawd Llanstadwell a Rhosfarced drws nesaf, gyda chlerigwyr y ddau blwyf ymhlith ei hymddiriedolwyr. Torrodd costau cyfraith y rhodd i £1,278, a roddai £44 12s y flwyddyn, a gosododd ei weithred fod rhaid cynnal yr ysgol yn Llanstadwell.[[cite:f12c-lewis-llanstadwell]]",
        "Yn hŷn na’r rhain i gyd roedd dau wersyll Brythonig hynafol, tua erw yr un, a’u cloddiau i’w gweld o hyd, un ohonynt ym mhen gogledd-ddwyreiniol y plwyf.[[cite:f12c-lewis-llanstadwell]] Pan gyrhaeddodd teuluoedd y rheilffordd yn 1856, dyma’r plwyf yr ymunasant ag ef: eglwys ger y dŵr, capeli â’u hysgolion Sul, ysgol wedi’i gwaddoli gan sgweier lleol, a gwersylloedd ar y tir yn hŷn na’r un ohonynt. Ar yr hen sylfaen honno y codwyd tref newydd Brunel, a byddai llawer o’i dynion yn gweithio’n seiri llongau yn yr union iard longau y gwyliodd Lewis hi’n tyfu dros y dŵr.",
        ],
)

# ================================================================ Islwyn
ADD["person:islwyn"] = dict(
    en=["## The Call to Preach",
        "The gentle man the valley remembered can be followed, step by step, in the records of his own chapel. At the monthly meeting held at Twyncarno, near Rhymney, on 3 and 4 January 1854, Babell chapel asked that William Thomas be allowed to preach. At the meeting at Gelli Groes on 16 August 1854, after the usual time of trial, he was given leave ‘to begin preaching according to the normal dispensation’.[[cite:f12c-dwb-islwyn]]",
        "He was ordained in 1859, but he never had charge of a church. His wife Martha was the daughter of William Davies, who had married the widowed mother of Ann Bowen, so that Islwyn’s home was joined to the memory of his first love. The couple lived at Green Meadow near Babell until 1871, when he built Y Glyn for them.[[cite:f12c-dwb-islwyn]]",
        "He was a man of the press as well as the pulpit. Daniel Davies said that Islwyn edited the Cylchgrawn, the Ymgeisydd, the Glorian and the Gwladgarwr, and the poetry columns of the Baner and the Cardiff Times. What is certain is that he edited the Welsh column of the Cardiff Times, and that he and Glasynys wrote the leading articles of the Glorian, whose editor was Llew Llwyfo.[[cite:f12c-dwb-islwyn]]",
        "## A Poet of the Eisteddfod",
        "Islwyn competed again and again in the eisteddfodau. Besides his four chairs, his pryddest Ymweliad y Doethion a Bethlehem, The Visit of the Wise Men to Bethlehem, won at the eisteddfod of the Ivorites at Llanelli in 1867, and was printed at Aberdare in 1871. Towards the end of his life he came to feel that his urge to compete had drawn him away from preaching the gospel.[[cite:f12c-dwb-islwyn]]",
        "His books show how widely he was read. Barddoniaeth came out in 1854 and Caniadau at Wrexham. After his death came his sermons, edited by Edward Matthews in 1896; O. M. Edwards’s Gwaith Barddonol Islwyn in 1897; Gwaith Islwyn in Cyfres y Fil in 1903; Perlau Awen Islwyn, gathered by J. M. Edwards, in 1909; and, in 1913, Islwyn’s English Poems, for he wrote in English as well as Cymraeg.[[cite:f12c-dwb-islwyn]]",
        "The scholars followed. Dyfed wrote Oriau gydag Islwyn in 1901, W. J. Gruffydd gave the Islwyn memorial lecture in 1942, and in 1948 came both Gwenallt’s Bywyd a Gwaith Islwyn and T. H. Parry-Williams’s selection of his poetry. Glyn Tegai Hughes wrote a new study of him in 2003. Many of his letters and manuscripts are kept in the National Library of Wales.[[cite:f12c-dwb-islwyn]]",
        "## Babell and the Monument",
        "The places of his life still stand. Babell chapel is a small chapel of whitewashed stone under a half-hipped roof of Welsh slate, with two tall round-headed windows in each end and a datestone of 1827 on the front. It is now a visitor centre, and inside it still keeps its pulpit, an organ, pews, the altar rail and the fire grate. Cadw lists it above all for its link with Islwyn, whom it calls ‘the Welsh Browning’.[[cite:f12c-cadw-babell]]",
        "Close to the front wall of the chapel, in the walled graveyard, stands his monument: a slender obelisk of red marble on a plinth, with a gilded inscription on one side, and on another a medallion with his likeness in relief and the name ISLWYN beneath.[[cite:f12c-cadw-islwynmon]] In the next village to the north, Gelli-groes, Siloh chapel bears an inscription to Aneurin Jones, Aneurin Fardd, the poet and critic who was Islwyn’s friend and teacher, and it is said that Islwyn had his first poems printed on a press near the mill there.[[cite:f12c-cadw-babell]]",
        "So the story of Islwyn ends where it began, in a few miles of the Sirhowy valley: the house of his birth, the chapel that sent him out to preach, the teacher who first heard his verses, and the graveyard where the valley laid him to rest.",
        ],
    cy=["## Yr alwad i bregethu",
        "Gellir dilyn y gŵr addfwyn a gofiai’r cwm, gam wrth gam, yng nghofnodion ei gapel ei hun. Yn y cyfarfod misol yn Nhwyncarno, ger Rhymni, ar 3 a 4 Ionawr 1854, gofynnodd capel y Babell am ganiatâd i William Thomas bregethu. Yn y cyfarfod yng Ngelli-groes ar 16 Awst 1854, wedi’r cyfnod prawf arferol, cafodd ganiatâd ‘i ddechrau pregethu yn ôl y drefn arferol’.[[cite:f12c-dwb-islwyn]]",
        "Ordeiniwyd ef yn 1859, ond ni fu erioed yng ngofal eglwys. Roedd ei wraig Martha yn ferch i William Davies, a oedd wedi priodi mam weddw Ann Bowen, fel bod cartref Islwyn ynghlwm wrth gof ei gariad cyntaf. Buont yn byw yn Green Meadow ger y Babell hyd 1871, pan gododd y Glyn iddynt.[[cite:f12c-dwb-islwyn]]",
        "Roedd yn ŵr y wasg yn ogystal â’r pulpud. Dywedodd Daniel Davies fod Islwyn wedi golygu’r Cylchgrawn, yr Ymgeisydd, y Glorian a’r Gwladgarwr, a cholofnau barddol y Faner a’r Cardiff Times. Yr hyn sy’n sicr yw iddo olygu colofn Gymraeg y Cardiff Times, ac mai ef a Glasynys a ysgrifennai erthyglau blaen y Glorian, a Llew Llwyfo’n olygydd arni.[[cite:f12c-dwb-islwyn]]",
        "## Bardd yr eisteddfod",
        "Cystadlai Islwyn dro ar ôl tro yn yr eisteddfodau. Heblaw ei bedair cadair, enillodd ei bryddest Ymweliad y Doethion a Bethlehem yn eisteddfod yr Iforiaid yn Llanelli yn 1867, a’i hargraffu yn Aberdâr yn 1871. Tua diwedd ei oes daeth i deimlo bod yr awydd i gystadlu wedi’i dynnu oddi wrth bregethu’r efengyl.[[cite:f12c-dwb-islwyn]]",
        "Dengys ei lyfrau mor eang y’i darllenid. Daeth Barddoniaeth allan yn 1854 a Caniadau yn Wrecsam. Wedi ei farw daeth ei bregethau, dan olygyddiaeth Edward Matthews yn 1896; Gwaith Barddonol Islwyn O. M. Edwards yn 1897; Gwaith Islwyn yng Nghyfres y Fil yn 1903; Perlau Awen Islwyn, a gasglwyd gan J. M. Edwards, yn 1909; ac, yn 1913, Islwyn’s English Poems, oherwydd ysgrifennai yn Saesneg yn ogystal ag yn Gymraeg.[[cite:f12c-dwb-islwyn]]",
        "Dilynodd yr ysgolheigion. Ysgrifennodd Dyfed Oriau gydag Islwyn yn 1901, traddododd W. J. Gruffydd ddarlith goffa Islwyn yn 1942, ac yn 1948 daeth Bywyd a Gwaith Islwyn Gwenallt a detholiad T. H. Parry-Williams o’i farddoniaeth. Ysgrifennodd Glyn Tegai Hughes astudiaeth newydd ohono yn 2003. Cedwir llawer o’i lythyrau a’i lawysgrifau yn Llyfrgell Genedlaethol Cymru.[[cite:f12c-dwb-islwyn]]",
        "## Y Babell a’r gofeb",
        "Mae mannau ei fywyd yn sefyll o hyd. Capel bach o gerrig gwyngalchog yw’r Babell, dan do hanner talcennog o lechi Cymru, gyda dwy ffenestr hir â phen crwn ym mhob pen a charreg ddyddiad 1827 ar y blaen. Mae bellach yn ganolfan ymwelwyr, ac y tu mewn cedwir o hyd ei bulpud, organ, corau, y rheilen allor a’r grât. Mae Cadw’n ei restru’n bennaf am ei gysylltiad ag Islwyn, a eilw’n ‘Browning Cymru’.[[cite:f12c-cadw-babell]]",
        "Yn agos at fur blaen y capel, yn y fynwent furiog, saif ei gofeb: obelisg main o farmor coch ar blinth, ag arysgrif euraid ar un ochr, ac ar un arall fedaliwn â’i lun mewn cerfwedd a’r enw ISLWYN oddi tano.[[cite:f12c-cadw-islwynmon]] Yn y pentref nesaf i’r gogledd, Gelli-groes, mae arysgrif yng nghapel Seilo i Aneurin Jones, Aneurin Fardd, y bardd a’r beirniad a fu’n gyfaill ac yn athro i Islwyn, a dywedir i Islwyn argraffu ei gerddi cyntaf ar wasg ger y felin yno.[[cite:f12c-cadw-babell]]",
        "Felly mae hanes Islwyn yn gorffen lle dechreuodd, mewn ychydig filltiroedd o gwm Sirhywi: tŷ ei eni, y capel a’i hanfonodd i bregethu, yr athro a glywodd ei benillion gyntaf, a’r fynwent lle rhoddodd y cwm ef i orffwys.",
        ],
)

# ================================================================ The White Book of Hergest
ADD["book:gwyn-hergest"] = dict(
    en=["## Hergest, a Home for the Poets",
        "The White Book was made for a house that loved poetry, and the story of that house explains why it was so rich. The first of the Vaughans to live at Hergest, near Kington, was Thomas ap Roger Vaughan. His father, Roger Vaughan of Bredwardine, was killed at Agincourt, and his mother Gwladys was the daughter of Dafydd Gam.[[cite:f12c-dwb-vaughan-hergest]]",
        "Thomas was constable of Huntington castle, two miles from Hergest, in 1422, and later receiver of the lordships of Brecknock, Hay and Huntington. He sided with York in the Wars of the Roses and fell at the battle of Edgecote, near Banbury, in 1469. Lewys Glyn Cothi wrote elegies on his death, and his body was brought home to Kington, where the alabaster tomb his widow raised for him survives to this day. Lewys also mourned Thomas’s son Richard, who died soon after his father, and wrote a poem for the wedding of his daughter Alice to Robert Whitney.[[cite:f12c-dwb-vaughan-hergest]]",
        "His heir, Watkin Vaughan, kept up the welcome that made Hergest a gathering place for the greatest Welsh poets of the fifteenth century; Tudur Penllyn praised him as a constable on the banks of both Vyrnwy and Wye. For three generations, the Dictionary of Welsh Biography says, Welsh culture found a home at Hergest, and there both the Red Book and the White Book were kept.[[cite:f12c-dwb-vaughan-hergest]]",
        "## William Maurice and His Study",
        "Two centuries later the White Book found a new keeper who loved it just as well. William Maurice spent his life at Cefn-y-braich in Cynllaith, in the parish of Llansilin, and he is said to have put up a building of three storeys, known locally as ‘the Study’, to hold his library.[[cite:f12c-dwb-maurice]]",
        "He had the means to buy books and manuscripts, to pay copyists, and to spend his own days copying and studying. He looked on Robert Vaughan of Hengwrt as his master, worked much in the Hengwrt library and made a catalogue of its manuscripts. Besides the White Book he gained a manuscript of the laws from his cousin Meredith Lloyd of Bryn Elen, and in 1660–3 he made a pioneering study of the laws of Hywel in his Deddfgrawn. He copied a great body of Welsh poetry with his own hand, so that much that he read was saved twice, in the old books and in his copies. Evan Evans later listed more than a hundred manuscripts that had been his, or had been written by him or for him.[[cite:f12c-dwb-maurice]]",
        "## The Speaker’s Library at Wynnstay",
        "William Maurice was buried at a great age at Llansilin on 23 March 1680. His library went to his daughter Lettice, was valued at £60 in 1682, and was sold to Sir William Williams.[[cite:f12c-dwb-maurice]] Williams was an Anglesey man, a lawyer of Gray’s Inn and twice Speaker of the House of Commons, in 1680 and 1681, who in 1665 had bought the house of Llanforda near Oswestry, and his grandson was the first Sir Watkin Williams Wynn.[[cite:f12c-dwb-wwilliams]]",
        "Maurice’s books were kept at Llanforda until about 1771, and then moved to Wynnstay.[[cite:f12c-dwb-maurice]] It was from Wynnstay that the White Book was sent to London to be rebound, and in London that it burned. The rest of the collection had no better fortune at home, for a fire at Wynnstay on 5 and 6 March 1858 destroyed nearly all of William Maurice’s library.[[cite:f12c-dwb-maurice]]",
        "So the great book of Hergest was lost twice over: first itself, in the bookbinder’s fire, and then much of the company it had kept. That is why the copies made by John Davies, Moses Williams and the others are so precious, and why every page of them is still read with such care.",
        ],
    cy=["## Hergest, cartref y beirdd",
        "I dŷ a garai farddoniaeth y gwnaed y Llyfr Gwyn, ac mae hanes y tŷ hwnnw’n egluro pam yr oedd mor gyfoethog. Y cyntaf o’r Fychaniaid i fyw yn Hergest, ger Kington, oedd Tomas ap Rhosier Fychan. Lladdwyd ei dad, Rhosier Fychan o Fredwardin, yn Agincourt, a’i fam Gwladys oedd merch Dafydd Gam.[[cite:f12c-dwb-vaughan-hergest]]",
        "Roedd Tomas yn gwnstabl castell Huntington, ddwy filltir o Hergest, yn 1422, ac yn ddiweddarach yn dderbynnydd arglwyddiaethau Brycheiniog, y Gelli a Huntington. Ochrodd ag Iorc yn Rhyfeloedd y Rhosynnau a syrthiodd ym mrwydr Edgecote, ger Banbury, yn 1469. Canodd Lewys Glyn Cothi farwnadau iddo, a dygwyd ei gorff adref i Kington, lle mae’r beddrod alabastr a gododd ei weddw iddo yn aros hyd heddiw. Galarodd Lewys hefyd am Risiart, mab Tomas, a fu farw’n fuan wedi ei dad, a chanodd gerdd i briodas ei ferch Alis â Robert Whitney.[[cite:f12c-dwb-vaughan-hergest]]",
        "Cadwodd ei aer, Watcyn Fychan, y croeso a wnaeth Hergest yn fan cyfarfod i brif feirdd Cymru yn y bymthegfed ganrif; canmolodd Tudur Penllyn ef yn gwnstabl ar lannau Efyrnwy a Gwy ill dwy. Am dair cenhedlaeth, medd y Bywgraffiadur, cafodd diwylliant Cymru gartref yn Hergest, ac yno y cadwyd y Llyfr Coch a’r Llyfr Gwyn.[[cite:f12c-dwb-vaughan-hergest]]",
        "## William Maurice a’i ‘Study’",
        "Ddwy ganrif yn ddiweddarach cafodd y Llyfr Gwyn geidwad newydd a’i carai lawn cymaint. Treuliodd William Maurice ei oes yng Nghefn-y-braich yng Nghynllaith, ym mhlwyf Llansilin, a dywedir iddo godi adeilad tri llawr, a elwid yn lleol ‘the Study’, i gadw ei lyfrgell.[[cite:f12c-dwb-maurice]]",
        "Roedd ganddo’r modd i brynu llyfrau a llawysgrifau, i dalu copïwyr, ac i dreulio’i ddyddiau ei hun yn copïo ac astudio. Edrychai ar Robert Vaughan o’r Hengwrt fel ei athro, gweithiodd lawer yn llyfrgell yr Hengwrt a lluniodd gatalog o’i llawysgrifau. Heblaw’r Llyfr Gwyn cafodd lawysgrif o’r cyfreithiau gan ei gefnder Meredith Lloyd o Fryn Elen, ac yn 1660–3 gwnaeth astudiaeth arloesol o gyfreithiau Hywel yn ei Ddeddfgrawn. Copïodd lawer iawn o farddoniaeth Gymraeg â’i law ei hun, fel bod llawer o’r hyn a ddarllenai wedi’i achub ddwywaith, yn yr hen lyfrau ac yn ei gopïau. Rhestrodd Evan Evans yn ddiweddarach dros gant o lawysgrifau a fu’n eiddo iddo, neu a ysgrifennwyd ganddo neu ar ei gyfer.[[cite:f12c-dwb-maurice]]",
        "## Llyfrgell y Llefarydd yn Wynnstay",
        "Claddwyd William Maurice mewn gwth o oedran yn Llansilin ar 23 Mawrth 1680. Aeth ei lyfrgell i’w ferch Lettice, fe’i prisiwyd yn £60 yn 1682, a’i gwerthu i Syr William Williams.[[cite:f12c-dwb-maurice]] Gŵr o Fôn oedd Williams, cyfreithiwr o Gray’s Inn a Llefarydd Tŷ’r Cyffredin ddwywaith, yn 1680 a 1681, a oedd wedi prynu Llanforda ger Croesoswallt yn 1665, a’i ŵyr oedd Syr Watkin Williams Wynn cyntaf.[[cite:f12c-dwb-wwilliams]]",
        "Cadwyd llyfrau Maurice yn Llanforda hyd tua 1771, ac yna eu symud i Wynnstay.[[cite:f12c-dwb-maurice]] O Wynnstay yr anfonwyd y Llyfr Gwyn i Lundain i’w ail-rwymo, ac yn Llundain y llosgodd. Ni chafodd gweddill y casgliad well ffawd gartref, oherwydd dinistriodd tân yn Wynnstay ar 5 a 6 Mawrth 1858 bron y cyfan o lyfrgell William Maurice.[[cite:f12c-dwb-maurice]]",
        "Felly collwyd llyfr mawr Hergest ddwywaith drosodd: yn gyntaf ef ei hun, yn nhân y rhwymwr llyfrau, ac yna llawer o’r cwmni a gadwai. Dyna pam y mae’r copïau a wnaeth John Davies, Moses Williams a’r lleill mor werthfawr, a pham y darllenir pob tudalen ohonynt â’r fath ofal o hyd.",
        ],
)

# ================================================================ Cilgerran held twice, 1166
ADD["battle:cilgerran1166"] = dict(
    en=["## Cilgerran After Rhys",
        "The castle the garrison held so bravely in 1166 stayed a prize that every power in the south wanted. While the Lord Rhys lived it was his. After him, his sons contended for his lands, and in 1199 the chronicle records that Gruffudd son of Rhys took the castle of Cilgerran.[[cite:f12c-brut-1199]]",
        "The earls of Pembroke still wanted it back. In 1204, the Brut says, ‘William Marshall came with a vast army to fight against Cilgerran, which he subdued’.[[cite:f12c-brut-1204]] Marshal was earl of Pembroke, the heir of the very lordship whose men had been thrown back from these walls twice in one year. Until 1215 Cilgerran was his. Cadw notes that the castle changed hands many times in these years, and few castles in Wales were won and lost so often.[[cite:g04-cadw-cilgerran]]",
        "## Llywelyn Takes the Castle",
        "Then the tide turned again. In the winter of 1215 Llywelyn son of Iorwerth led the princes of Wales south, and castle after castle opened its gates. When the garrison of Cardigan saw that they could not hold out, they gave their castle up to him on the feast of St Stephen, ‘and the following day, the feast of St. John the Apostle, the castle of Cilgerran was delivered to him’.[[cite:f12c-brut-1215]]",
        "The chronicle lists the castles won on that campaign, Senghenydd, Cydweli, Carmarthen, Llansteffan, St Clears, Laugharne, Trefdraeth, Cardigan and Cilgerran, and says that Llywelyn and the princes went home ‘happy and joyful with victory’. Among the princes of the south who rode with him were the Lord Rhys’s own son Maelgwn, his brother Rhys Gryg, and his grandsons young Rhys and Owain. It adds that all through the campaign the winter weather was so mild and fair ‘as had never been seen, or heard of before’.[[cite:f12c-brut-1215]]",
        "The next year, at Aberdyfi, before Llywelyn and the wise men of Gwynedd, the lands of Deheubarth were shared between the sons and grandsons of the Lord Rhys, and the castle of Cilgerran went with the three cantrefi of Dyfed to Maelgwn son of Rhys.[[cite:ch3-brut-1216]] Once more the castle on the Teifi was in the hands of Rhys’s own family, and this time it was given to them by a prince of Wales, not won back from an earl.",
        "## The Stone Castle of 1223",
        "The castle that stands today was born of the next war. In 1223 the younger William Marshal, earl of Pembroke, came back with an army and, after a day of hard fighting with Llywelyn’s son Gruffudd, ‘repaired the castle of Caermarthen and began to build the castle of Cilgerran’. Letters soon came from the king and the archbishop of Canterbury calling him to answer for the war, and he sailed for England, ‘leaving his army at Cilgerran, to carry on the work commenced’. The quarrel was taken to Ludlow, where the prince and the earl came face to face before the council of the king and the archbishop. While they argued, the walls of Cilgerran were rising.[[cite:f12c-brut-1223]]",
        "Cadw says that the castle Marshal built was ‘an ornate castle of mortar and stones’, raised on the site of a ringwork probably first made in 1108 by Gerald of Windsor. Its two great round towers still stand high above the deep gorge of the Teifi and the Plysog stream.[[cite:g04-cadw-cilgerran]] The gorge has drawn many artists, among them Turner, and the castle is open every day, with no charge.[[cite:g04-nt-cilgerran]]",
        "Whoever climbs those towers today stands where Marshal’s masons worked, above the older ground where Rhys’s men held Cilgerran twice in 1166, and went home, not empty-handed like their enemies, but with the castle still their own.",
        ],
    cy=["## Cilgerran wedi Rhys",
        "Arhosodd y castell a ddaliodd y gwarchodlu mor ddewr yn 1166 yn wobr a chwenychai pob grym yn y de. Tra bu’r Arglwydd Rhys byw, ei eiddo ef ydoedd. Wedi ei ddydd, ymgiprys ei feibion am ei diroedd, ac yn 1199 cofnoda’r cronicl i Ruffudd ap Rhys gymryd castell Cilgerran.[[cite:f12c-brut-1199]]",
        "Roedd ieirll Penfro’n dal i’w chwennych. Yn 1204, medd y Brut, daeth William Marshal â llu mawr i ymladd yn erbyn Cilgerran, a’i oresgyn.[[cite:f12c-brut-1204]] Marshal oedd iarll Penfro, etifedd yr union arglwyddiaeth y gyrrwyd ei gwŷr yn ôl o’r muriau hyn ddwywaith mewn blwyddyn. Hyd 1215, ei eiddo ef oedd Cilgerran. Noda Cadw i’r castell newid dwylo lawer gwaith yn y blynyddoedd hyn, ac ychydig o gestyll Cymru a enillwyd ac a gollwyd mor aml.[[cite:g04-cadw-cilgerran]]",
        "## Llywelyn yn ennill y castell",
        "Yna trodd y llanw eto. Yng ngaeaf 1215 arweiniodd Llywelyn ab Iorwerth dywysogion Cymru tua’r de, ac agorodd castell ar ôl castell ei byrth. Pan welodd castellwyr Aberteifi na allent ddal allan, rhoesant eu castell iddo ddydd gŵyl Steffan, ‘A thrannoeth duw gwyl Ieuan ebostol y rodet castell Kil Gerran idaw’.[[cite:f12c-brut-1215]]",
        "Rhestra’r cronicl y cestyll a enillwyd ar yr ymgyrch honno, Senghennydd, Cydweli, Caerfyrddin, Llansteffan, Sanclêr, Talacharn, Trefdraeth, Aberteifi a Chilgerran, a dywed i Lywelyn a’r tywysogion fynd adref yn llawen ac yn fuddugoliaethus. Ymhlith tywysogion y de a farchogai gydag ef roedd Maelgwn, mab yr Arglwydd Rhys ei hun, ei frawd Rhys Gryg, a’i wyrion Rhys Ieuanc ac Owain. Ychwanega fod tywydd y gaeaf drwy’r ymgyrch gyfan mor fwyn a theg na welwyd na chlywyd am ei debyg erioed o’r blaen.[[cite:f12c-brut-1215]]",
        "Y flwyddyn wedyn, yn Aberdyfi, gerbron Llywelyn a doethion Gwynedd, rhannwyd tiroedd Deheubarth rhwng meibion ac wyrion yr Arglwydd Rhys, ac aeth castell Cilgerran gyda thri chantref Dyfed i Faelgwn ap Rhys.[[cite:ch3-brut-1216]] Unwaith eto roedd y castell ar lan Teifi yn nwylo teulu Rhys ei hun, a’r tro hwn tywysog o Gymro a’i rhoddodd iddynt, nid ei adennill oddi ar iarll.",
        "## Castell carreg 1223",
        "O’r rhyfel nesaf y ganed y castell sy’n sefyll heddiw. Yn 1223 daeth William Marshal yr ieuengaf, iarll Penfro, yn ôl gyda llu ac, wedi diwrnod o ymladd caled â Gruffudd fab Llywelyn, atgyweiriodd gastell Caerfyrddin a dechrau adeiladu castell Cilgerran. Daeth llythyrau’n fuan oddi wrth y brenin ac archesgob Caergaint yn ei alw i ateb am y rhyfel, a hwyliodd i Loegr, gan adael ei lu yng Nghilgerran i barhau’r gwaith a ddechreuwyd. Aed â’r ffrae i Lwydlo, lle daeth y tywysog a’r iarll wyneb yn wyneb gerbron cyngor y brenin a’r archesgob. Tra dadleuent, roedd muriau Cilgerran yn codi.[[cite:f12c-brut-1223]]",
        "Dywed Cadw mai ‘castell addurnedig o forter a cherrig’ oedd y castell a gododd Marshal, ar safle cylchgaer a wnaed gyntaf yn ôl pob tebyg yn 1108 gan Gerallt o Windsor. Mae ei ddau dŵr crwn mawr yn sefyll yn uchel o hyd uwchben ceunant dwfn Teifi a nant Plysog.[[cite:g04-cadw-cilgerran]] Denodd y ceunant lawer o arlunwyr, Turner yn eu plith, ac mae’r castell ar agor bob dydd, yn ddi-dâl.[[cite:g04-nt-cilgerran]]",
        "Pwy bynnag a ddringo’r tyrau hynny heddiw, mae’n sefyll lle bu seiri maen Marshal yn gweithio, uwchben yr hen dir lle daliodd gwŷr Rhys Gilgerran ddwywaith yn 1166, a mynd adref, nid yn waglaw fel eu gelynion, ond â’r castell yn eiddo iddynt o hyd.",
        ],
)

# ================================================================ Brian Josephson
ADD["person:brian-josephson"] = dict(
    en=["## Passing Through a Wall",
        "To see why the Cavendish and the world made so much of a student’s idea, it helps to know what tunnelling is. The Royal Swedish Academy of Sciences explained it when it gave the prize. In quantum physics an electron behaves both like a particle and like a wave. A wave can pass through a barrier that a particle, in the old way of thinking, could never cross, and this is called tunnelling: the particle ‘tunnels’ through the forbidden ground.[[cite:f12c-nobel-press]]",
        "The best-known case had been explained as early as 1928, in the breaking up of heavy atomic nuclei. Physicists long expected to find many kinds of tunnelling in solids too, but for years theory and experiment gave answers that did not agree.[[cite:f12c-nobel-press]]",
        "## Esaki, Giaever and the Young Physicist",
        "The breakthrough came in three steps, made by three men working on their own. Leo Esaki, at the Sony laboratory in Japan, proved a new kind of tunnelling in a semiconductor in a paper of 1958, and it led to the tunnel diode. In 1960 Ivar Giaever, at General Electric in Schenectady, showed electrons tunnelling through a very thin layer of oxide between two metals, and so gave direct proof of the energy gap in superconductors.[[cite:f12c-nobel-press]]",
        "Giaever’s experiments set the young Brian Josephson thinking. Looking again at the theory, in 1962 he predicted something no one had expected. A supercurrent could flow through the barrier with no voltage at all; and if a steady voltage was put across it, the current would swing back and forth at a very high frequency, in the range of microwaves. Within a year or so experiments had shown that he was right.[[cite:f12c-nobel-press]]",
        "The Academy said that the three discoveries were made quite independently, but were closely joined: Esaki’s work was the basis for Giaever’s, and Giaever’s gave Josephson the stimulus for his own.[[cite:f12c-nobel-press]] The other two were older men, working for great companies: Esaki, born at Osaka in 1925, had moved to IBM’s research centre at Yorktown Heights in 1960, and Giaever, born at Bergen in Norway in 1929, was still at General Electric. Josephson, the Academy noted, was born in 1940 and educated at Cambridge.[[cite:f12c-nobel-press]] Half of the prize went to him alone, and the other half was shared between the two of them.[[cite:g58-nobel-1973]]",
        "## What the Effects Gave the World",
        "Even in 1973 the Academy could list what the Josephson effects had already done. They had led to a revision of the values of the fundamental constants of physics, to a new way of measuring voltage with great accuracy, and to an extremely sensitive method of measurement by interference, with many uses wherever the finest precision is needed.[[cite:f12c-nobel-press]] A discovery made with pencil and paper by a young man from Cardiff had become part of the way the world measures itself.",
        "## The Lecture in Stockholm",
        "Before winning the prize he had already seen much of the world of physics. After a year as Research Assistant Professor at the University of Illinois in 1965–66 he came home to Cambridge, where he was made Assistant Director of Research at the Cavendish in 1967. In 1970, the year he became a Fellow of the Royal Society, Cornell University gave him a fellowship of the National Science Foundation, and in 1972 he became Reader in Physics.[[cite:f12c-cam-josephson]]",
        "On 12 December 1973, in Stockholm, he gave his Nobel Lecture, The Discovery of Tunnelling Supercurrents, which was later printed in the collected Nobel Lectures in physics.[[cite:f12c-nobel-lecture]] It was the story of the idea he had found at twenty-two, told now to the world by the boy from Cardiff High School, eleven years on.",
        ],
    cy=["## Mynd drwy wal",
        "I weld pam y gwnaeth y Cavendish a’r byd gymaint o syniad myfyriwr, mae’n help gwybod beth yw twnelu. Eglurodd Academi Wyddorau Frenhinol Sweden hynny wrth roi’r wobr. Mewn ffiseg cwantwm mae electron yn ymddwyn fel gronyn ac fel ton. Gall ton fynd drwy rwystr na allai gronyn, yn yr hen ffordd o feddwl, fyth ei groesi, a gelwir hyn yn dwnelu: mae’r gronyn yn ‘twnelu’ drwy’r tir gwaharddedig.[[cite:f12c-nobel-press]]",
        "Eglurwyd yr achos mwyaf adnabyddus mor gynnar â 1928, yn chwalu niwclysau atomig trwm. Disgwyliai ffisegwyr ers tro gael sawl math o dwnelu mewn solidau hefyd, ond am flynyddoedd rhoddai damcaniaeth ac arbrawf atebion nad oeddent yn cytuno.[[cite:f12c-nobel-press]]",
        "## Esaki, Giaever a’r ffisegydd ifanc",
        "Daeth y torri tir newydd mewn tri cham, gan dri gŵr yn gweithio ar eu pennau eu hunain. Profodd Leo Esaki, yn labordy Sony yn Japan, fath newydd o dwnelu mewn lled-ddargludydd mewn papur yn 1958, ac arweiniodd at y deuod twnnel. Yn 1960 dangosodd Ivar Giaever, yn General Electric yn Schenectady, electronau’n twnelu drwy haen denau iawn o ocsid rhwng dau fetel, a rhoi felly brawf uniongyrchol o’r bwlch egni mewn uwch-ddargludyddion.[[cite:f12c-nobel-press]]",
        "Gosododd arbrofion Giaever y Brian Josephson ifanc i feddwl. Wrth edrych eto ar y ddamcaniaeth, yn 1962 rhagfynegodd rywbeth na ddisgwyliai neb. Gallai uwch-gerrynt lifo drwy’r rhwystr heb unrhyw foltedd; ac o roi foltedd cyson ar ei draws, byddai’r cerrynt yn siglo’n ôl ac ymlaen ar amledd uchel iawn, yn ystod y microdonnau. O fewn tua blwyddyn roedd arbrofion wedi dangos ei fod yn iawn.[[cite:f12c-nobel-press]]",
        "Dywedodd yr Academi i’r tri darganfyddiad gael eu gwneud yn gwbl annibynnol, ond eu bod ynghlwm yn agos: gwaith Esaki oedd sail gwaith Giaever, a gwaith Giaever a roddodd yr ysgogiad i Josephson.[[cite:f12c-nobel-press]] Gwŷr hŷn oedd y ddau arall, yn gweithio i gwmnïau mawr: roedd Esaki, a aned yn Osaka yn 1925, wedi symud i ganolfan ymchwil IBM yn Yorktown Heights yn 1960, ac roedd Giaever, a aned yn Bergen yn Norwy yn 1929, yn General Electric o hyd. Nododd yr Academi fod Josephson wedi’i eni yn 1940 a’i addysgu yng Nghaergrawnt.[[cite:f12c-nobel-press]] Aeth hanner y wobr iddo ef yn unig, a rhannwyd yr hanner arall rhwng y ddau.[[cite:g58-nobel-1973]]",
        "## Yr hyn a roddodd yr effeithiau i’r byd",
        "Hyd yn oed yn 1973 gallai’r Academi restru’r hyn yr oedd effeithiau Josephson wedi’i wneud eisoes. Roeddent wedi arwain at ddiwygio gwerthoedd cysonion sylfaenol ffiseg, at ffordd newydd o fesur foltedd yn fanwl iawn, ac at ddull hynod sensitif o fesur drwy ymyriant, â llawer o ddefnyddiau lle bynnag y mae angen y manylder mwyaf.[[cite:f12c-nobel-press]] Roedd darganfyddiad a wnaed â phensil a phapur gan ŵr ifanc o Gaerdydd wedi dod yn rhan o’r ffordd y mae’r byd yn ei fesur ei hun.",
        "## Y ddarlith yn Stockholm",
        "Cyn ennill y wobr roedd eisoes wedi gweld llawer o fyd ffiseg. Wedi blwyddyn yn Athro Cynorthwyol Ymchwil ym Mhrifysgol Illinois yn 1965–66 daeth adref i Gaergrawnt, lle’i gwnaed yn Gyfarwyddwr Ymchwil Cynorthwyol yn y Cavendish yn 1967. Yn 1970, y flwyddyn y daeth yn Gymrawd y Gymdeithas Frenhinol, rhoddodd Prifysgol Cornell iddo gymrodoriaeth y National Science Foundation, ac yn 1972 daeth yn Ddarllenydd mewn Ffiseg.[[cite:f12c-cam-josephson]]",
        "Ar 12 Rhagfyr 1973, yn Stockholm, traddododd ei Ddarlith Nobel, The Discovery of Tunnelling Supercurrents, a argraffwyd wedyn yng nghasgliad Darlithoedd Nobel ffiseg.[[cite:f12c-nobel-lecture]] Hanes y syniad a gafodd yn ddwy ar hugain oed ydoedd, yn cael ei adrodd yn awr i’r byd gan y bachgen o Ysgol Uwchradd Caerdydd, un mlynedd ar ddeg yn ddiweddarach.",
        ],
)

# ================================================================ Trail: song
ADD["trail:song"] = dict(
    en=["## Joseph Parry and the Tune Aberystwyth",
        "The hymns of Pantycelyn and Ann Griffiths needed tunes, and in the age of the chapels Wales found its own composers. The greatest of them was Joseph Parry, born at Merthyr Tydfil on 21 May 1841. He was a pit-boy at nine and an ironworker at twelve, but he grew up among music and sang alto in Rosser Beynon’s choir in the oratorios.[[cite:pi-jpar-dwb]]",
        "In 1854 his family went to Danville in Pennsylvania, where he worked in the rolling mills and studied harmony in his spare hours. His prizes for composition at the National Eisteddfod in 1863 and 1864 stirred such pride that a fund was raised to send him to the Royal Academy of Music. He became head of the new department of music at University College, Aberystwyth, in 1874, and later led his own musical college at Swansea and lectured in music at Cardiff. His opera Blodwen had some 500 performances by 1896, and his hymn tune Aberystwyth, the Dictionary of Welsh Biography says, ‘has become a classic’.[[cite:pi-jpar-dwb]]",
        "## Calon Lân",
        "From the same works and the same chapels came the song that many call the second anthem of Wales. Daniel James, born at Treboeth, worked at the Morriston ironworks and the Landore tinplate works and took the bardic name Gwyrosydd. In the 1890s he wrote Calon Lân, ‘A Pure Heart’, as a hymn, sung to a tune by John Hughes.[[cite:g49-nation-calonlan]]",
        "It is now sung before almost every Test match the Welsh rugby team plays, and more and more by the crowds of the Welsh football team too.[[cite:g49-nation-calonlan]] A society keeps the memory of the hymn and its makers, and in 1936 a bronze plaque to Gwyrosydd was unveiled at Treboeth Public Hall.[[cite:g49-calonlan-soc]] Mynyddbach chapel, where he is buried, was saved from ruin in 2011 to become the Calon Lân Heritage Centre.[[cite:g49-calonlan-centre]]",
        "## The Male Voice Choirs",
        "The chapel singers of the valleys gathered into choirs of their own. In 1883 a choir of men began meeting at the Red Cow in Treorchy. The Treorky Male Choir won two first prizes at the National Eisteddfod and sang by royal command for Queen Victoria at Windsor Castle.[[cite:g08-bbc-treorchychoir]] Re-formed in 1946 under John Haydn Davies, the choir went on to win the National Eisteddfod a record eight times, toured abroad for the first time in 1963, to Switzerland, and was the first Welsh choir to sing at the St Cecilia concert before the Queen in the Royal Albert Hall.[[cite:g08-bbc-treorchychoir]]",
        "The choirs sang for sorrow as well as for joy. After the Gresford pit disaster of 1934, a former miner, Robert Saint, wrote the hymn tune Gresford, which has been played at mining gatherings ever since.[[cite:g35-bbc-gresfordhymn]]",
        "## The World Comes to Llangollen",
        "After the Second World War, Wales opened its song to the world. The idea came in 1943, when governments in exile visited the National Eisteddfod at Bangor, and in 1947 the first Llangollen International Eisteddfod brought choirs from seven countries to sing beside those of Wales, England and Scotland. More than 400,000 competitors from over 140 nations have since sung and danced on its stage; in 1955 a young Luciano Pavarotti sang there with the choir of Modena, conducted by his father, and in 2004 the festival was nominated for the Nobel Peace Prize.[[cite:g35-llangollen-history]]",
        "Its motto, worked into the trophy of 1947, was written by the poet T. Gwynn Jones: ‘Byd gwyn fydd byd a gano. Gwaraidd fydd ei gerddi fo.’, roughly, ‘Blessed is a world that sings; gentle are its songs.’[[cite:g15-llangollen-trophies]] It is a fair summary of this whole trail, from the Lord Rhys’s chair for music at Cardigan to the choirs of the world at Llangollen.",
        ],
    cy=["## Joseph Parry a’r dôn Aberystwyth",
        "Roedd ar emynau Pantycelyn ac Ann Griffiths angen tonau, ac yn oes y capeli cafodd Cymru ei chyfansoddwyr ei hun. Y mwyaf ohonynt oedd Joseph Parry, a aned ym Merthyr Tudful ar 21 Mai 1841. Roedd yn fachgen yn y pwll yn naw oed ac yn weithiwr haearn yn ddeuddeg, ond tyfodd i fyny ymhlith cerddoriaeth a chanai alto yng nghôr Rosser Beynon yn yr oratorïau.[[cite:pi-jpar-dwb]]",
        "Yn 1854 aeth ei deulu i Danville ym Mhensylfania, lle bu’n gweithio yn y melinau rholio ac yn astudio harmoni yn ei oriau hamdden. Cododd ei wobrau am gyfansoddi yn yr Eisteddfod Genedlaethol yn 1863 a 1864 y fath falchder nes codi cronfa i’w anfon i’r Academi Gerdd Frenhinol. Daeth yn bennaeth adran gerdd newydd Coleg y Brifysgol, Aberystwyth, yn 1874, ac yn ddiweddarach arweiniodd ei goleg cerdd ei hun yn Abertawe a darlithio mewn cerddoriaeth yng Nghaerdydd. Cafodd ei opera Blodwen tua 500 o berfformiadau erbyn 1896, ac mae ei emyn-dôn Aberystwyth, medd y Bywgraffiadur, ‘wedi dod yn glasur’.[[cite:pi-jpar-dwb]]",
        "## Calon Lân",
        "O’r un gweithfeydd a’r un capeli y daeth y gân a eilw llawer yn ail anthem Cymru. Gweithiai Daniel James, a aned yn Nhreboeth, yng ngwaith haearn Treforys a gwaith tun Glandŵr, a chymerodd yr enw barddol Gwyrosydd. Yn y 1890au ysgrifennodd Calon Lân yn emyn, a’i chanu ar dôn gan John Hughes.[[cite:g49-nation-calonlan]]",
        "Cenir hi bellach cyn bron bob gêm brawf a chwaraea tîm rygbi Cymru, ac yn fwyfwy gan dorfeydd tîm pêl-droed Cymru hefyd.[[cite:g49-nation-calonlan]] Mae cymdeithas yn cadw cof yr emyn a’i gwneuthurwyr, ac yn 1936 dadorchuddiwyd plac efydd i Gwyrosydd yn Neuadd Gyhoeddus Treboeth.[[cite:g49-calonlan-soc]] Achubwyd capel Mynyddbach, lle mae wedi’i gladdu, rhag mynd yn adfail yn 2011 i ddod yn Ganolfan Dreftadaeth Calon Lân.[[cite:g49-calonlan-centre]]",
        "## Y corau meibion",
        "Ymgasglodd cantorion capeli’r cymoedd yn gorau eu hunain. Yn 1883 dechreuodd côr o ddynion gyfarfod yn y Red Cow yn Nhreorci. Enillodd Côr Meibion Treorci ddwy wobr gyntaf yn yr Eisteddfod Genedlaethol a chanu drwy orchymyn brenhinol i’r Frenhines Victoria yng Nghastell Windsor.[[cite:g08-bbc-treorchychoir]] Wedi’i ailffurfio yn 1946 dan John Haydn Davies, aeth y côr ymlaen i ennill yr Eisteddfod Genedlaethol wyth gwaith, record, teithio dramor am y tro cyntaf yn 1963, i’r Swistir, a bod y côr Cymreig cyntaf i ganu yng nghyngerdd Santes Cecilia gerbron y Frenhines yn Neuadd Albert.[[cite:g08-bbc-treorchychoir]]",
        "Canai’r corau mewn tristwch yn ogystal â mewn llawenydd. Wedi trychineb pwll Gresffordd yn 1934, ysgrifennodd cyn-löwr, Robert Saint, yr emyn-dôn Gresford, a genir mewn cynulliadau glowyr byth oddi ar hynny.[[cite:g35-bbc-gresfordhymn]]",
        "## Y byd yn dod i Langollen",
        "Wedi’r Ail Ryfel Byd, agorodd Cymru ei chân i’r byd. Daeth y syniad yn 1943, pan ymwelodd llywodraethau alltud â’r Eisteddfod Genedlaethol ym Mangor, ac yn 1947 daeth Eisteddfod Ryngwladol gyntaf Llangollen â chorau o saith gwlad i ganu ochr yn ochr â rhai Cymru, Lloegr a’r Alban. Mae dros 400,000 o gystadleuwyr o dros 140 o genhedloedd wedi canu a dawnsio ar ei llwyfan ers hynny; yn 1955 canodd Luciano Pavarotti ifanc yno gyda chôr Modena, dan arweiniad ei dad, ac yn 2004 enwebwyd yr ŵyl am Wobr Heddwch Nobel.[[cite:g35-llangollen-history]]",
        "Ysgrifennwyd ei harwyddair, a weithiwyd i dlws 1947, gan y bardd T. Gwynn Jones: ‘Byd gwyn fydd byd a gano. Gwaraidd fydd ei gerddi fo.’[[cite:g15-llangollen-trophies]] Mae’n grynodeb teg o’r llwybr hwn i gyd, o gadair gerdd yr Arglwydd Rhys yn Aberteifi hyd gorau’r byd yn Llangollen.",
        ],
)

# ================================================================ Katherine Jenkins
ADD["person:katherine-jenkins"] = dict(
    en=["## With the Forces",
        "The singing at Basra was not a single visit but the start of years of work for the services. Katherine became a trustee of the British Forces Foundation, the charity that takes entertainers out to the troops, and towards the end of 2013 she travelled with it to Afghanistan to entertain the soldiers there.[[cite:f12c-bff-kj]]",
        "At Camp Bastion she met the troops and gave two special concerts.[[cite:f12c-cfm-kj-obe]] When the honour for that work came, she wrote that she was sharing it with the brave servicemen and women of the forces all over the world.[[cite:f12c-bff-kj]] It was the same spirit that had made Dame Vera Lynn pass the mantle to her in Trafalgar Square.",
        "## The OBE",
        "On the first day of 2014 her name appeared in the New Year Honours: Katherine Jenkins was made an Officer of the Order of the British Empire. The British Forces Foundation said that the honour recognised her work with the charity. A source at the palace was quoted as saying that she had been ‘a fine ambassador for the arts, good causes’, the troops ‘and the nation’, and that this was ‘a thoroughly well-deserved honour’.[[cite:f12c-bff-kj]] Classic FM described it as an award for services to music and for charity work, marking her ten years in music and all the money she had raised. Besides her concerts at Camp Bastion, she had raised more than £25,000 for Macmillan Cancer Support by running the London Marathon.[[cite:f12c-cfm-kj-obe]]",
        "On 14 March 2014 she went to Buckingham Palace to receive it. On the way there she recorded a short message for her listeners, telling them it was very exciting, and that she was also quite nervous. She went, she said, ‘keeping it all British’, in a dress by Preen, a hat by Philip Treacy and a purse by Anya Hindmarch.[[cite:f12c-cfm-kj-obe]] Her first number one, Première, had topped the classical albums chart in April 2004; by May 2019, with Guiding Light, she had reached the top thirteen times, more than any other woman.[[cite:g67-gwr-kjnk]] The girl who had sung in church in Neath was now a singer honoured by the nation for what she had given to others.",
        "## Home for Christmas",
        "Neath and Swansea Bay have never been far from her heart, and in December 2023, as the festive season she loves best came round, she came home to sing for her own people. For BBC Wales she led a Christmas concert at Swansea Arena, the first time she had played there, with guests who included the actor Michael Sheen, the singer-songwriter Jack Savoretti, the opera singer and MasterChef champion Wynne Evans and the pianist Chloe Flower, and a band of thirty-one players conducted by Ken Burton.[[cite:f12c-bbc-kj-xmas]]",
        "‘There really is no place like home,’ she said, ‘and performing in Swansea with some of the most talented and special people I know felt like a real gift.’ The programme followed her to the Royal Marines in Cardiff, a sign of her lasting care for the forces, and to Tŷ Olwen Hospice, a place close to her own heart, to honour the work done there. Christmas with Katherine Jenkins, full of carols, surprise duets and her best-loved songs, was made by the Welsh company Afanti for BBC Wales and shown on BBC Two and BBC One Wales on the Saturday before Christmas, 23 December 2023.[[cite:f12c-bbc-kj-xmas]]",
        "The BBC introduced her that year as the biggest-selling classical artist of the century in the United Kingdom.[[cite:f12c-bbc-kj-xmas]] Nearly twenty years after Première, the choirgirl of Neath was still singing the carols of home to the people of Wales.",
        ],
    cy=["## Gyda’r lluoedd",
        "Nid un ymweliad oedd y canu yn Basra ond dechrau blynyddoedd o waith dros y lluoedd. Daeth Katherine yn un o ymddiriedolwyr y British Forces Foundation, yr elusen sy’n mynd â diddanwyr at y milwyr, a thua diwedd 2013 teithiodd gyda hi i Affganistan i ddiddanu’r milwyr yno.[[cite:f12c-bff-kj]]",
        "Yn Camp Bastion cyfarfu â’r milwyr a rhoi dau gyngerdd arbennig.[[cite:f12c-cfm-kj-obe]] Pan ddaeth yr anrhydedd am y gwaith hwnnw, ysgrifennodd ei bod yn ei rannu â’r dynion a’r menywod dewr yn y lluoedd ledled y byd.[[cite:f12c-bff-kj]] Yr un ysbryd a barodd i’r Fonesig Vera Lynn drosglwyddo’r fantell iddi yn Sgwâr Trafalgar.",
        "## Yr OBE",
        "Ar ddiwrnod cyntaf 2014 ymddangosodd ei henw yn Anrhydeddau’r Flwyddyn Newydd: gwnaed Katherine Jenkins yn Swyddog Urdd yr Ymerodraeth Brydeinig. Dywedodd y British Forces Foundation fod yr anrhydedd yn cydnabod ei gwaith gyda’r elusen. Dyfynnwyd ffynhonnell yn y palas yn dweud iddi fod yn llysgennad gwych i’r celfyddydau, i achosion da, i’r milwyr ac i’r genedl, ac mai anrhydedd haeddiannol iawn ydoedd.[[cite:f12c-bff-kj]] Disgrifiodd Classic FM hi fel gwobr am wasanaeth i gerddoriaeth ac am waith elusennol, i nodi ei deng mlynedd ym myd cerddoriaeth a’r holl arian a gododd. Heblaw ei chyngherddau yn Camp Bastion, roedd wedi codi dros £25,000 at Gymorth Canser Macmillan drwy redeg Marathon Llundain.[[cite:f12c-cfm-kj-obe]]",
        "Ar 14 Mawrth 2014 aeth i Balas Buckingham i’w derbyn. Ar y ffordd yno recordiodd neges fer i’w gwrandawyr, yn dweud bod y cyfan yn gyffrous iawn, a’i bod hefyd braidd yn nerfus. Aeth, meddai, a’r cyfan yn Brydeinig, mewn ffrog gan Preen, het gan Philip Treacy a phwrs gan Anya Hindmarch.[[cite:f12c-cfm-kj-obe]] Roedd ei rhif un cyntaf, Première, wedi cyrraedd brig siart yr albymau clasurol yn Ebrill 2004; erbyn Mai 2019, gyda Guiding Light, roedd wedi cyrraedd y brig dair gwaith ar ddeg, yn amlach nag unrhyw fenyw arall.[[cite:g67-gwr-kjnk]] Roedd y ferch a ganai yn yr eglwys yng Nghastell-nedd bellach yn gantores a anrhydeddwyd gan y genedl am yr hyn a roddodd i eraill.",
        "## Adref at y Nadolig",
        "Ni fu Castell-nedd a Bae Abertawe erioed ymhell o’i chalon, ac yn Rhagfyr 2023, wrth i’r ŵyl a gâr fwyaf ddod heibio, daeth adref i ganu i’w phobl ei hun. I BBC Cymru arweiniodd gyngerdd Nadolig yn Arena Abertawe, y tro cyntaf iddi ganu yno, gyda gwesteion yn cynnwys yr actor Michael Sheen, y canwr a chyfansoddwr Jack Savoretti, y canwr opera a phencampwr MasterChef Wynne Evans a’r bianydd Chloe Flower, a band o un ar ddeg ar hugain o chwaraewyr dan arweiniad Ken Burton.[[cite:f12c-bbc-kj-xmas]]",
        "‘Does unman yn debyg i gartref,’ meddai, ‘ac roedd perfformio yn Abertawe gyda rhai o’r bobl fwyaf talentog ac arbennig rwy’n eu hadnabod yn teimlo fel rhodd go iawn.’ Dilynodd y rhaglen hi at y Môr-filwyr Brenhinol yng Nghaerdydd, arwydd o’i gofal parhaus am y lluoedd, ac i Hosbis Tŷ Olwen, lle sy’n agos at ei chalon, i anrhydeddu’r gwaith a wneir yno. Gwnaed Christmas with Katherine Jenkins, yn llawn carolau, deuawdau annisgwyl a’i hoff ganeuon, gan y cwmni Cymreig Afanti i BBC Cymru, a’i dangos ar BBC Two a BBC One Wales ar y Sadwrn cyn y Nadolig, 23 Rhagfyr 2023.[[cite:f12c-bbc-kj-xmas]]",
        "Cyflwynodd y BBC hi’r flwyddyn honno fel yr artist clasurol a werthodd fwyaf yn y Deyrnas Unedig yn y ganrif hon.[[cite:f12c-bbc-kj-xmas]] Bron ugain mlynedd wedi Première, roedd merch y côr o Gastell-nedd yn dal i ganu carolau cartref i bobl Cymru.",
        ],
)

# ================================================================ Abercynon
ADD["town:town-abercynon"] = dict(
    en=["## The Glamorganshire Canal",
        "Long before the pits, and before even Trevithick’s engine, the place that became Abercynon lived by water. The Glamorganshire Canal was built to join the inland ironworks of Merthyr Tydfil to Cardiff and the ports of the Bristol Channel. Its engineer was Thomas Dadford, and its chief promoters were two ironmasters, Richard Crawshay and Francis Homfray.[[cite:f12c-cadw-lockhouse]]",
        "An act of 1790 allowed it to be built, and it opened in 1794: twenty-five and a half miles long, with fifty-one locks to carry the boats down the valley.[[cite:f12c-cadw-lockhouse]] At Five Locks, between Abercynon and Quakers Yard, a lock-keeper’s house built about 1795 still stands, a two-storey cottage of brown and grey stone facing the line of the old canal. Cadw lists it as a rare survivor of the Glamorganshire Canal.[[cite:f12c-cadw-lockhouse]]",
        "## Navigation House and the Taff Vale Railway",
        "The canal also gave the village its first name. Samuel Lewis wrote in 1849 that on the canal’s banks stood the Navigation House, where the Aberdare Canal joined it, and where barges were loaded with coal and iron for the port of Cardiff.[[cite:f12c-lewis-llanfabon]] The Navigation House, now a hotel, once held the offices of the canal company, and it still looks over the place where an aqueduct took the canal across the Taff, with the Basin to the north.[[cite:f12c-cadw-tvrbridge]]",
        "But the canal grew so crowded in the 1830s that the ironmasters looked for something faster. Sir John Josiah Guest of Dowlais and Walter Coffin, who opened up the coal of the Rhondda, promoted the Taff Vale Railway, with Brunel as engineer, and it gained royal assent in 1836. Its line from Cardiff reached Navigation House at Abercynon in 1840 and Merthyr in 1841; it was doubled as far as Navigation House in 1847. The original line was twenty-four and a half miles long, and Cadw calls it the first and leading independent railway of the region, which opened the iron and coal valleys to Cardiff and its docks.[[cite:f12c-cadw-tvrbridge]]",
        "Its bridge over the Cynon, close to where the river meets the Taff, still carries the line: a skewed bridge of two unequal arches of rough-faced stone, with a coping of Radyr stone. North of Abercynon the first line ran through a tunnel to Incline Top, which was opened out into a cutting in 1864.[[cite:f12c-cadw-tvrbridge]] The Aberdare Railway, its act passed in 1846, joined the Taff Vale nearby, and so Abercynon became the meeting place of the traffic of two whole valleys.[[cite:f12c-lewis-llanfabon]]",
        "## Llanfabon in 1849",
        "Part of Abercynon grew up in the old parish of Llanfabon, and Lewis described it in the years when the canal and railway were busiest. It had 1,449 people in two hamlets, between the Taf on the west and the Rhymney on the east, about 5,000 acres of mountain and farmland, with picturesque views. Tiles were made, there were good stone quarries, and coal was worked, but only for the neighbourhood. Most of the colliers of Gelligaer next door lived in Llanfabon, and the parish held the villages of Quakers’ Yard and Nelson.[[cite:f12c-lewis-llanfabon]]",
        "Its church, dedicated to St Mabon, was an ancient building of nave and chancel, forty-three feet long and twenty-one wide, with room for about 120 people. The chapels already outnumbered it: two of the Calvinistic Methodists, two of the Independents and one of the Baptists, each with its Sunday school.[[cite:f12c-lewis-llanfabon]] Within fifty years the deep pits would bring thousands more, and Calfaria and Bethania would rise in Abercynon itself, but the roots of the place lie in that quiet parish where the boats came down to the Navigation.",
        ],
    cy=["## Camlas Morgannwg",
        "Ymhell cyn y pyllau, a chyn hyd yn oed injan Trevithick, ar ddŵr y bu’r lle a ddaeth yn Abercynon yn byw. Adeiladwyd Camlas Morgannwg i gysylltu gweithfeydd haearn mewndirol Merthyr Tudful â Chaerdydd a phorthladdoedd Môr Hafren. Ei pheiriannydd oedd Thomas Dadford, a’i phrif hyrwyddwyr oedd dau feistr haearn, Richard Crawshay a Francis Homfray.[[cite:f12c-cadw-lockhouse]]",
        "Caniataodd deddf 1790 ei hadeiladu, ac agorodd yn 1794: pum milltir ar hugain a hanner o hyd, gydag un ar hugain a deugain o lociau i gludo’r badau i lawr y cwm.[[cite:f12c-cadw-lockhouse]] Yn y Pum Loc, rhwng Abercynon a Mynwent y Crynwyr, mae tŷ ceidwad loc a godwyd tua 1795 yn sefyll o hyd, bwthyn deulawr o gerrig brown a llwyd yn wynebu llinell yr hen gamlas. Mae Cadw’n ei restru’n un prin sydd wedi goroesi o Gamlas Morgannwg.[[cite:f12c-cadw-lockhouse]]",
        "## Tŷ’r Navigation a Rheilffordd Dyffryn Taf",
        "Y gamlas hefyd a roddodd ei henw cyntaf i’r pentref. Ysgrifennodd Samuel Lewis yn 1849 fod Tŷ’r Navigation yn sefyll ar lannau’r gamlas, lle’r ymunai Camlas Aberdâr â hi, a lle llwythid badau â glo a haearn i borthladd Caerdydd.[[cite:f12c-lewis-llanfabon]] Bu Tŷ’r Navigation, sydd bellach yn westy, yn swyddfeydd y cwmni camlas, ac mae’n edrych o hyd dros y fan lle’r oedd traphont ddŵr yn cludo’r gamlas dros Daf, a’r Basn i’r gogledd.[[cite:f12c-cadw-tvrbridge]]",
        "Ond aeth y gamlas mor brysur yn y 1830au nes i’r meistri haearn chwilio am rywbeth cyflymach. Hyrwyddodd Syr John Josiah Guest o Ddowlais a Walter Coffin, a agorodd lo’r Rhondda, Reilffordd Dyffryn Taf, gyda Brunel yn beiriannydd, a chafodd gydsyniad brenhinol yn 1836. Cyrhaeddodd ei lein o Gaerdydd Dŷ’r Navigation yn Abercynon yn 1840 a Merthyr yn 1841; fe’i dyblwyd hyd Dŷ’r Navigation yn 1847. Roedd y lein wreiddiol yn bedair milltir ar hugain a hanner o hyd, ac mae Cadw’n ei galw’n rheilffordd annibynnol gyntaf a phennaf y rhanbarth, a agorodd gymoedd yr haearn a’r glo i Gaerdydd a’i dociau.[[cite:f12c-cadw-tvrbridge]]",
        "Mae ei phont dros Gynon, yn agos at lle mae’r afon yn cwrdd â Thaf, yn dal i gludo’r lein: pont ar sgiw o ddau fwa anghyfartal o gerrig garw, gyda chopin o garreg Radur. I’r gogledd o Abercynon rhedai’r lein gyntaf drwy dwnnel i Ben yr Inclein, a agorwyd yn doriad yn 1864.[[cite:f12c-cadw-tvrbridge]] Ymunai Rheilffordd Aberdâr, a’i deddf yn 1846, â Dyffryn Taf gerllaw, ac felly daeth Abercynon yn fan cyfarfod trafnidiaeth dau gwm cyfan.[[cite:f12c-lewis-llanfabon]]",
        "## Llanfabon yn 1849",
        "Tyfodd rhan o Abercynon yn hen blwyf Llanfabon, a disgrifiodd Lewis ef yn y blynyddoedd pan oedd y gamlas a’r rheilffordd brysuraf. Roedd ynddo 1,449 o bobl mewn dwy dreflan, rhwng Taf i’r gorllewin a Rhymni i’r dwyrain, tua 5,000 erw o fynydd a thir fferm, â golygfeydd hardd. Gwneid teils, roedd chwareli cerrig da, a gweithid glo, ond i’r gymdogaeth yn unig. Roedd y rhan fwyaf o lowyr Gelligaer drws nesaf yn byw yn Llanfabon, ac roedd pentrefi Mynwent y Crynwyr a Nelson yn y plwyf.[[cite:f12c-lewis-llanfabon]]",
        "Roedd ei eglwys, wedi’i chysegru i Sant Mabon, yn adeilad hynafol o gorff a changell, tair troedfedd a deugain o hyd ac un ar hugain o led, â lle i tua 120 o bobl. Roedd y capeli eisoes yn fwy niferus: dau gan y Methodistiaid Calfinaidd, dau gan yr Annibynwyr ac un gan y Bedyddwyr, pob un â’i ysgol Sul.[[cite:f12c-lewis-llanfabon]] O fewn hanner can mlynedd byddai’r pyllau dwfn yn dod â miloedd yn rhagor, a byddai Calfaria a Bethania’n codi yn Abercynon ei hun, ond yn y plwyf tawel hwnnw lle deuai’r badau i lawr at y Navigation y mae gwreiddiau’r lle.",
        ],
)

# ================================================================ Clynnog Fawr
ADD["town:town-clynnog-fawr"] = dict(
    en=["## The College of Beuno",
        "The customs of Nod Beuno and Cyff Beuno belonged to a church that had long been one of the richest in Gwynedd. Samuel Lewis, writing in 1849, counted 1,789 people (from the census of 1841) in the parish of Clynnog, ten miles south-south-west of Caernarfon on the road to Pwllheli, with the village on a plain at the foot of Garn Goch.[[cite:f12c-lewis-clynnog]]",
        "He writes that Beuno’s church was later made collegiate, and that at the time of the Taxation of 1291 it had five portionists, or prebendaries, serving it, an arrangement that lasted until the Dissolution. It was endowed with wide lands by native princes and other benefactors, and among them was the township of Clynnog itself, which in the reign of Edward III was said to be ‘held freely of St. Beuno’.[[cite:f12c-lewis-clynnog]] Long afterwards, in Lewis’s day, the old rectory was still joined to the headship of Jesus College, Oxford.[[cite:f12c-lewis-clynnog]]",
        "## Monachdy Gwyn and the Book of Twrog",
        "Beuno is also said to have founded a monastery near his church. Lewis thought it more likely that it was begun in 616 by Gwyddaint, one of Beuno’s disciples, at a place called Monachdy Gwyn, about two miles south-east of the church. Later it was restored for the Carmelites, the White Friars, and called Monachdy Clynnog Fach, to tell it apart from Clynnog Fawr, the township given to the church.[[cite:f12c-lewis-clynnog]]",
        "By tradition the first church that Beuno founded was burned. A book about it, called Tiboeth, written by St Twrog and still known in the reign of Elizabeth, is said to have been saved from the flames, perhaps when the district was raided in 970.[[cite:f12c-lewis-clynnog]] The great church that stands now is the one that rose in its place.",
        "## Inside the Great Church",
        "Lewis admired that church: a large cross-shaped building of the time of Edward IV or Henry VII, with nave, chancel and two transepts, and a lofty square tower at the west end. A fine oak screen parts the chancel from the transepts, and the nave has a beautiful panelled roof whose carved bosses he praised for their sharpness and the endless grace of their detail. In the chancel are three sedilia, the stone seats of the clergy, and a piscina.[[cite:f12c-lewis-clynnog]]",
        "Among its memorials Lewis noted a small brass of 1633 to William Glynne, and a monument to Colonel Twisselton, who took Sir John Owen prisoner near Llandegai in 1648. In the east window were fragments of old glass with the date 1584. He found the parish full of other worship too: chapels of the Calvinistic Methodists, the Independents and the Baptists, and ten Sunday schools.[[cite:f12c-lewis-clynnog]]",
        "## The Cromlech at Bachwen",
        "Older than Beuno, older than any church, are the stones of the parish. In a field at Bachwen stands a very large cromlech on several upright stones; its capstone is eight and a half feet long and nearly two feet thick at its eastern end. There is another cromlech at Penarth, and the parish has early earthworks too. Lewis also noted copper ore and manganese in the mountains, where Garn Goch and Garn Ddu end the long ridge that runs out from Snowdon.[[cite:f12c-lewis-clynnog]]",
        "Beuno’s well was still there too, a furlong from the church on the Pwllheli road, nearly dry by then, inside its stone walls; and every Christmas the poor of the parish shared the interest of a gift of £30 left by David Ellis Nanney in 1820.[[cite:f12c-lewis-clynnog]] So Clynnog holds the whole long story of Arfon in a few fields: the tombs of the first farmers, the clas of Beuno and his great church on the pilgrims’ road, and the chapels of the people who sang there in Lewis’s day.",
        ],
    cy=["## Coleg Beuno",
        "Perthynai arferion Nod Beuno a Chyff Beuno i eglwys a fu ers tro yn un o’r cyfoethocaf yng Ngwynedd. Cyfrifodd Samuel Lewis, yn ysgrifennu yn 1849, 1,789 o bobl (yn ôl cyfrifiad 1841) ym mhlwyf Clynnog, ddeng milltir i’r de-dde-orllewin o Gaernarfon ar y ffordd i Bwllheli, a’r pentref ar wastadedd wrth droed Garn Goch.[[cite:f12c-lewis-clynnog]]",
        "Dywed i eglwys Beuno gael ei gwneud yn golegol, ac adeg Trethiad 1291 fod pump o brebendariaid yn ei gwasanaethu, trefn a barhaodd hyd y Diddymu. Fe’i gwaddolwyd â thiroedd eang gan dywysogion brodorol a chymwynaswyr eraill, ac yn eu plith roedd trefgordd Clynnog ei hun, y dywedid yn oes Edward III ei bod yn cael ei ‘dal yn rhydd o Sant Beuno’.[[cite:f12c-lewis-clynnog]] Ymhell wedyn, yn nyddiau Lewis, roedd yr hen reithoriaeth ynghlwm o hyd wrth bennaeth Coleg Iesu, Rhydychen.[[cite:f12c-lewis-clynnog]]",
        "## Monachdy Gwyn a llyfr Twrog",
        "Dywedir hefyd i Beuno sefydlu mynachlog ger ei eglwys. Tybiai Lewis ei bod yn fwy tebygol iddi gael ei dechrau yn 616 gan Wyddaint, un o ddisgyblion Beuno, mewn lle a elwid Monachdy Gwyn, tua dwy filltir i’r de-ddwyrain o’r eglwys. Yn ddiweddarach fe’i hadferwyd i’r Carmeliaid, y Brodyr Gwynion, a’i galw’n Fonachdy Clynnog Fach, i’w gwahaniaethu oddi wrth Glynnog Fawr, y drefgordd a roddwyd i’r eglwys.[[cite:f12c-lewis-clynnog]]",
        "Yn ôl traddodiad llosgwyd yr eglwys gyntaf a sefydlodd Beuno. Dywedir i lyfr amdani, o’r enw Tiboeth, a ysgrifennodd Sant Twrog ac a oedd yn hysbys o hyd yn oes Elisabeth, gael ei achub o’r fflamau, efallai pan anrheithiwyd y fro yn 970.[[cite:f12c-lewis-clynnog]] Yr eglwys fawr sy’n sefyll heddiw yw’r un a gododd yn ei lle.",
        "## Y tu mewn i’r eglwys fawr",
        "Edmygai Lewis yr eglwys honno: adeilad croesffurf mawr o oes Edward IV neu Harri VII, gyda chorff, cangell a dau groes, a thŵr sgwâr uchel yn y pen gorllewinol. Mae croglen dderw gain yn gwahanu’r gangell a’r croesau, ac mae gan gorff yr eglwys do paneli hardd a chanmolai ei fosau cerfiedig am eu miniogrwydd a gras diddiwedd eu manylion. Yn y gangell mae tair sedile, seddau carreg y clerigwyr, a phiscina.[[cite:f12c-lewis-clynnog]]",
        "Ymhlith ei chofebion nododd Lewis bres bach o 1633 i William Glynne, a chofeb i’r Cyrnol Twisselton, a gymerodd Syr John Owen yn garcharor ger Llandygái yn 1648. Yn y ffenestr ddwyreiniol roedd darnau o hen wydr â’r dyddiad 1584. Cafodd y plwyf yn llawn addoliad arall hefyd: capeli’r Methodistiaid Calfinaidd, yr Annibynwyr a’r Bedyddwyr, a deg ysgol Sul.[[cite:f12c-lewis-clynnog]]",
        "## Y gromlech ym Machwen",
        "Yn hŷn na Beuno, yn hŷn nag unrhyw eglwys, mae meini’r plwyf. Mewn cae ym Machwen saif cromlech fawr iawn ar sawl maen unionsyth; mae ei maen capan yn wyth troedfedd a hanner o hyd a bron yn ddwy droedfedd o drwch yn ei ben dwyreiniol. Mae cromlech arall ym Mhenarth, ac mae gan y plwyf hen wrthgloddiau hefyd. Nododd Lewis hefyd fwyn copr a manganîs yn y mynyddoedd, lle mae Garn Goch a Garn Ddu’n gorffen y gefnen hir sy’n rhedeg allan o’r Wyddfa.[[cite:f12c-lewis-clynnog]]",
        "Roedd ffynnon Beuno yno o hyd hefyd, ystaden o’r eglwys ar ffordd Pwllheli, bron yn sych erbyn hynny, o fewn ei muriau carreg; a bob Nadolig rhannai tlodion y plwyf log rhodd o £30 a adawodd David Ellis Nanney yn 1820.[[cite:f12c-lewis-clynnog]] Felly mae Clynnog yn dal holl hanes hir Arfon mewn ychydig gaeau: beddau’r ffermwyr cyntaf, clas Beuno a’i eglwys fawr ar ffordd y pererinion, a chapeli’r bobl a ganai yno yn nyddiau Lewis.",
        ],
)


# ---------------------------------------------------------------- further details from the same sources
def _more(key, en, cy):
    n = CITES[key]["note"]
    CITES[key]["note"] = (n[0] + " " + en, n[1] + " " + cy)


_more("f12c-lewis-clynnog",
      "The township of Clynnog, among the endowments, was ‘held freely of St. Beuno’ in the reign of Edward III; the church has nave, chancel and north and south transepts; the oak screen parts the chancel from the transepts, and the bosses of the panelled nave roof are remarkable for their sharpness and the elegance of their endless detail; the east window has fragments of stained glass and the date 1584; St Beuno’s well, about a furlong from the church on the Pwllheli road, is nearly dry and surrounded by a stone building; £1 10s, the interest of a gift of £30 by David Ellis Nanney in 1820, is given to the poor at Christmas.",
      "Roedd trefgordd Clynnog, ymhlith y gwaddolion, yn cael ei ‘dal yn rhydd o Sant Beuno’ yn oes Edward III; mae gan yr eglwys gorff, cangell a chroesau gogleddol a deheuol; mae’r groglen dderw rhwng y gangell a’r croesau, ac mae bosau to paneli corff yr eglwys yn nodedig am eu miniogrwydd a cheinder eu manylion diddiwedd; mae darnau o wydr lliw yn y ffenestr ddwyreiniol a’r dyddiad 1584; mae ffynnon Feuno, tua ystaden o’r eglwys ar ffordd Pwllheli, bron yn sych ac adeilad carreg o’i chwmpas; rhoddir £1 10s, llog rhodd o £30 gan David Ellis Nanney yn 1820, i’r tlodion adeg y Nadolig.")

_more("f12c-bff-kj",
      "A palace source told the Mail Online: ‘Ms Jenkins has been a fine ambassador for the arts, good causes, our troops and the nation. This is a thoroughly well-deserved honour’.",
      "Dywedodd ffynhonnell yn y palas wrth y Mail Online iddi fod yn llysgennad gwych i’r celfyddydau, achosion da, y milwyr a’r genedl, ac mai anrhydedd haeddiannol iawn ydoedd.")
_more("f12c-cfm-kj-obe",
      "On the way she posted: ‘Keeping it all British – Dress by Preen. Hat by the truly amazing Philip Treacy & purse by Anya Hindmarch’.",
      "Ar y ffordd ysgrifennodd ei bod yn cadw’r cyfan yn Brydeinig: ffrog gan Preen, het gan Philip Treacy a phwrs gan Anya Hindmarch.")
_more("f12c-bbc-kj-xmas",
      "The concert was full of special guests, surprise duets, carols and her best-loved hits.",
      "Roedd y cyngerdd yn llawn gwesteion arbennig, deuawdau annisgwyl, carolau a’i hoff ganeuon.")
_more("f12c-nobel-press",
      "Esaki was born in 1925 in Osaka and had been at IBM’s Thomas J. Watson Research Center, Yorktown Heights, since 1960; Giaever was born in 1929 in Bergen and worked at General Electric, Schenectady; Josephson was born in 1940 and educated at Cambridge.",
      "Ganed Esaki yn 1925 yn Osaka a bu yng nghanolfan ymchwil Thomas J. Watson IBM yn Yorktown Heights er 1960; ganed Giaever yn 1929 yn Bergen a gweithiai yn General Electric, Schenectady; ganed Josephson yn 1940 a’i addysgu yng Nghaergrawnt.")

_more("f12c-bbc-kj-xmas",
      "Wynne Evans is described as an opera singer and MasterChef champion; Katherine said that the festive season is always her favourite time of the year.",
      "Disgrifir Wynne Evans fel canwr opera a phencampwr MasterChef; dywedodd Katherine mai tymor yr ŵyl yw ei hoff adeg o’r flwyddyn bob amser.")

# ================================================================ Peniarth 17
ADD["book:peniarth-17"] = dict(
    en=["## The Meeting at Porth Clais",
        "What Robert Vaughan treasured in this little book was the story itself, and some of its scenes are among the most vivid in early Welsh prose. After years of exile, the History tells, Gruffudd sailed from Waterford with a fleet given him by the king there, full of Danes, Irishmen and Britons, and landed at Porth Clais, close to St Davids.[[cite:f12c-hgc-6]]",
        "Down to the harbour came Rhys ap Tewdwr, king of Deheubarth, with the bishops and clergy of St David’s. ‘Welcome Gruffydd, King of the Kings of Wales,’ he said, and begged his help against three kings who were plundering his land: Caradog ap Gruffudd of Gwent, Meilir ap Rhiwallon of Powys, and Trahaearn of Arwystli, the man who had taken Gwynedd from Gruffudd. Rhys promised him half his kingdom and his homage, and the two went together to the church of St David to pray, and swore friendship on the relics.[[cite:f12c-hgc-6]]",
        "## Mynydd Carn",
        "They marched all day, and at evening came to the mountain where the three kings were camped. Rhys asked to wait for the morning, but Gruffudd would not wait: he was for battle. The History pictures his army as it went in, the Danes with their two-edged axes, the Irish with their spears, and the men of Gwynedd with sword and shield, and Gruffudd at their head ‘like a hero and a lion’.[[cite:f12c-hgc-6]]",
        "‘There was a contest whose memory was mighty to posterity,’ the writer says. Trahaearn fell, and with him many of his household, and the victory was complete. The people of the country, he adds, call the hill Mynydd Carn, the Mountain of the Cairn, because a great cairn of stones stands there over a hero buried in olden times.[[cite:f12c-hgc-6]] Here, in the pages of Peniarth 17, is the oldest Welsh account of one of the great battles of Welsh history.",
        "## Gwynedd Won Back",
        "Mynydd Carn was not the end of Gruffudd’s troubles, but in time the History brings him to peace. Through the help of Hervé, bishop of Bangor, he won the friendship of Henry, king of England, who gave him Llŷn, Eifionydd, Ardudwy and Arllechwedd. From then on, the writer says, everything prospered. People came to him from Rhos with their goods, his people grew, and he settled Anglesey and won back the other commotes one by one.[[cite:f12c-hgc-11]]",
        "He reigned many years ‘happily and mightily, with mildness and peace’, in friendship with Henry and with Murchad, king of Ireland. The people of Gwynedd built churches in every part of the land, planted the old woods again, and made orchards and gardens with walls and ditches about them, while Gruffudd built great churches and courts in his chief places.[[cite:f12c-hgc-11]]",
        "## A King’s Last Gifts",
        "The History ends with the old king putting his house in order. He sent twenty shillings to Christ Church in Dublin, where he had been born and reared, and the same to the chief churches of Ireland, to St David’s, and to the monasteries of Chester and Shrewsbury. He gave more than that to Bangor, and ten shillings each to Holyhead, Penmon, Clynnog, Enlli, Meifod, Llanarmon and Dineirth.[[cite:f12c-hgc-11]]",
        "David, bishop of Bangor, and Symeon the archdeacon came to him at the last, with the prior of Chester. He blessed his sons and bade them be brave against their enemies, and to Queen Angharad he left half his goods and the harbour of Abermenai. Welsh, Irish and Danes mourned him together. He died aged eighty-two, and was buried at Bangor, in a vault on the left side of the great altar.[[cite:f12c-hgc-11]]",
        "That is the story the scribe of Peniarth 17 copied into his small book in the thirteenth century, more than a hundred years after Gruffudd was laid to rest, and it is thanks to his pen, and to the care of Hengwrt, that it can still be read today.",
        ],
    cy=["## Y cyfarfod ym Mhorth Clais",
        "Yr hyn a drysorai Robert Vaughan yn y llyfr bach hwn oedd yr hanes ei hun, ac mae rhai o’i olygfeydd ymhlith y rhai mwyaf byw yn hen ryddiaith Gymraeg. Wedi blynyddoedd o alltudiaeth, medd yr Hanes, hwyliodd Gruffudd o Borth Láirge gyda llynges a roddodd y brenin yno iddo, yn llawn Daniaid, Gwyddyl a Brytaniaid, a glanio ym Mhorth Clais, yn agos at Dyddewi.[[cite:f12c-hgc-6]]",
        "I lawr i’r harbwr daeth Rhys ap Tewdwr, brenin Deheubarth, gydag esgobion a chlerigwyr Dewi. Croesawodd Ruffudd fel brenin brenhinoedd Cymru, ac erfyn ei help yn erbyn tri brenin a oedd yn anrheithio’i wlad: Caradog ap Gruffudd o Went, Meilyr ap Rhiwallon o Bowys, a Thrahaearn o Arwystli, y gŵr a ddygodd Wynedd oddi ar Ruffudd. Addawodd Rhys hanner ei deyrnas iddo a’i wrogaeth, ac aeth y ddau ynghyd i eglwys Dewi i weddïo, a thyngu cyfeillgarwch ar y creiriau.[[cite:f12c-hgc-6]]",
        "## Mynydd Carn",
        "Buont yn ymdeithio drwy’r dydd, a chyda’r hwyr daethant i’r mynydd lle’r oedd y tri brenin yn gwersylla. Gofynnodd Rhys am aros tan y bore, ond ni fynnai Gruffudd aros: roedd am ymladd. Mae’r Hanes yn darlunio’i lu wrth iddo fynd i’r gad, y Daniaid â’u bwyeill daufiniog, y Gwyddyl â’u gwaywffyn, a gwŷr Gwynedd â chleddyf a tharian, a Gruffudd ar eu blaen fel arwr a llew.[[cite:f12c-hgc-6]]",
        "Bu ymladd, medd yr awdur, y bu cof mawr amdano i’r oesoedd wedyn. Syrthiodd Trahaearn, a llawer o’i osgordd gydag ef, a bu’r fuddugoliaeth yn llwyr. Mae pobl y wlad, ychwanega, yn galw’r bryn yn Fynydd Carn, am fod carnedd fawr o gerrig yno dros arwr a gladdwyd yn yr hen amser.[[cite:f12c-hgc-6]] Yma, yn nhudalennau Peniarth 17, y mae’r hanes Cymraeg hynaf am un o frwydrau mawr hanes Cymru.",
        "## Adennill Gwynedd",
        "Nid Mynydd Carn oedd diwedd helyntion Gruffudd, ond ymhen amser mae’r Hanes yn ei ddwyn i heddwch. Drwy gymorth Hervé, esgob Bangor, enillodd gyfeillgarwch Harri, brenin Lloegr, a roddodd iddo Lŷn, Eifionydd, Ardudwy ac Arllechwedd. O hynny ymlaen, medd yr awdur, llwyddodd popeth. Daeth pobl ato o’r Rhos â’u da, cynyddodd ei bobl, a gwladychodd Fôn ac adennill y cymydau eraill fesul un.[[cite:f12c-hgc-11]]",
        "Teyrnasodd flynyddoedd lawer yn ddedwydd ac yn nerthol, mewn tirionwch a heddwch, yn gyfaill i Harri ac i Murchad, brenin Iwerddon. Codai pobl Gwynedd eglwysi ym mhob rhan o’r wlad, plannu’r hen goedydd o’r newydd, a gwneud perllannau a gerddi â muriau a ffosydd o’u hamgylch, tra codai Gruffudd eglwysi mawr a llysoedd yn ei brif fannau.[[cite:f12c-hgc-11]]",
        "## Rhoddion olaf brenin",
        "Mae’r Hanes yn gorffen gyda’r hen frenin yn trefnu ei dŷ. Anfonodd ugain swllt i Eglwys Crist yn Nulyn, lle ganed ac y maged ef, a’r un faint i brif eglwysi Iwerddon, i Dyddewi, ac i fynachlogydd Caer ac Amwythig. Rhoddodd fwy na hynny i Fangor, a deg swllt yr un i Gaergybi, Penmon, Clynnog, Enlli, Meifod, Llanarmon a Dineirth.[[cite:f12c-hgc-11]]",
        "Daeth Dafydd, esgob Bangor, a Symeon yr archddiacon ato ar y diwedd, gyda phrior Caer. Bendithiodd ei feibion a’u siarsio i fod yn ddewr yn erbyn eu gelynion, ac i’r frenhines Angharad gadawodd hanner ei dda a harbwr Abermenai. Galarodd y Cymry, y Gwyddyl a’r Daniaid amdano ynghyd. Bu farw yn ddwy a phedwar ugain oed, a’i gladdu ym Mangor, mewn cell ar ochr chwith yr allor fawr.[[cite:f12c-hgc-11]]",
        "Dyna’r hanes a gopïodd ysgrifydd Peniarth 17 i’w lyfr bach yn y drydedd ganrif ar ddeg, dros ganrif wedi rhoi Gruffudd i orffwys, a diolch i’w ysgrifbin ef, ac i ofal yr Hengwrt, y gellir ei ddarllen o hyd heddiw.",
        ],
)

# ================================================================ Sarah Siddons
ADD["person:sarah-siddons"] = dict(
    en=["## The Players at Brecon",
        "Her bond with Brecon went deeper than the inn of her birth, for it was in the company of strolling players that toured these towns that her own story began. Both her parents belonged to John Ward’s company, which had just performed at Brecon, and it went on playing on both sides of the Welsh border.[[cite:f12c-dwb-siddons]]",
        "William Siddons, a Walsall man who had acted in the theatre at Chester in May 1772, joined Roger Kemble’s company soon afterwards and wished to marry Sarah. Her parents opposed the match, and so did a Brecon gentleman named Evans. Siddons answered by appealing in verse to the Brecon audience itself, and for that he was dismissed from the company. It was a bold thing to do, and the people of Brecon who heard those verses saw the beginning of the marriage that gave Sarah the name all London would come to know.[[cite:f12c-dwb-siddons]] Love won all the same: the marriage at Coventry followed in November 1773, and the name Siddons went with Sarah to Drury Lane. The whole story is told in Cecil Price’s study of the English theatre in eighteenth-century Wales.[[cite:f12c-dwb-siddons]]",
        "## Ann of Swansea",
        "Sarah was not the only Kemble to make a home in Wales. Her sister Ann Julia, born at Worcester on 29 April 1764, the seventh child of Roger Kemble and Sarah Ward, became a writer, and Wales came to know her as Ann of Swansea. She published Poems on Miscellaneous Subjects in 1783, and in 1792 married William Hatton and went with him to America.[[cite:f12c-dwb-hatton]]",
        "In 1799 the Hattons took a lease of the Bathing House at Swansea. After her husband’s death in 1806 Ann moved to Kidwelly, where she kept a dancing school, and in 1809 she came back to Swansea to give herself to writing, helped by a yearly allowance from her brother John Philip Kemble and her sister Sarah. She wrote a play, Zaffine, for the young Edmund Kean; her Poetic Trifles of 1811 show real lyric gift; and between 1815 and 1831 she wrote at least a dozen novels. She died on 26 December 1838.[[cite:f12c-dwb-hatton]] The great actress, at the height of her fame, still cared for her sister in Wales.",
        "## Brynbella and Mrs Piozzi",
        "In her later years Sarah’s own visits to Wales led to the Vale of Clwyd, to Brynbella, the home of her friend Mrs Piozzi.[[cite:f12c-dwb-siddons]] Hester Lynch Piozzi was herself a daughter of Wales, born on 16 January 1741 at Bodfel, near Pwllheli, the only child of John Salusbury of Bachygraig. On both sides of her family she came down from Katheryn of Berain, and she was very proud of her Welsh ancestry. She was gifted from her youth, with a talent for writing, for keeping journals and for learning modern languages.[[cite:f12c-dwb-piozzi]]",
        "As Mrs Thrale she had been the friend of Dr Samuel Johnson, and of Goldsmith, Garrick and Reynolds, the painter of the Tragic Muse; in 1774 Johnson travelled with the Thrales through north Wales. At the end of 1795 she and her second husband, Gabriele Piozzi, left Streatham for Wales, repaired Bachygraig, and then built Brynbella close by. Her Anecdotes of the late Samuel Johnson came out in 1786, and many of her papers, among them the Brynbella Piozziana, are now in the National Library of Wales.[[cite:f12c-dwb-piozzi]]",
        "So the queen of the London stage, born in a Brecon inn to a company of players on the Welsh border, came back in her own last years to a Welsh house among friends. Brecon gave her to the world, and Wales kept a place for her to the end.",
        ],
    cy=["## Y chwaraewyr yn Aberhonddu",
        "Roedd ei chwlwm ag Aberhonddu yn ddyfnach na’r dafarn lle’i ganed, oherwydd yng nghwmni’r chwaraewyr crwydrol a deithiai’r trefi hyn y dechreuodd ei hanes ei hun. Perthynai ei rhieni ill dau i gwmni John Ward, a oedd newydd chwarae yn Aberhonddu, a daliodd i chwarae ar ddwy ochr y ffin.[[cite:f12c-dwb-siddons]]",
        "Ymunodd William Siddons, gŵr o Walsall a fu’n actio yn y theatr yng Nghaer ym Mai 1772, â chwmni Roger Kemble yn fuan wedyn a dymuno priodi Sarah. Gwrthwynebodd ei rhieni’r briodas, a gwnaeth gŵr bonheddig o Aberhonddu o’r enw Evans yr un fath. Atebodd Siddons drwy apelio ar gân at gynulleidfa Aberhonddu ei hun, ac am hynny fe’i diswyddwyd o’r cwmni. Peth beiddgar oedd hynny, a gwelodd pobl Aberhonddu a glywodd y penillion hynny ddechrau’r briodas a roddodd i Sarah yr enw y dôi Llundain gyfan i’w adnabod.[[cite:f12c-dwb-siddons]] Cariad a orfu er hynny: dilynodd y briodas yn Coventry yn Nhachwedd 1773, ac aeth yr enw Siddons gyda Sarah i Drury Lane. Adroddir y stori’n llawn yn astudiaeth Cecil Price o’r theatr Saesneg yng Nghymru’r ddeunawfed ganrif.[[cite:f12c-dwb-siddons]]",
        "## Ann o Abertawe",
        "Nid Sarah oedd yr unig Kemble i wneud cartref yng Nghymru. Daeth ei chwaer Ann Julia, a aned yng Nghaerwrangon ar 29 Ebrill 1764, seithfed plentyn Roger Kemble a Sarah Ward, yn awdur, a daeth Cymru i’w hadnabod fel Ann o Abertawe. Cyhoeddodd Poems on Miscellaneous Subjects yn 1783, ac yn 1792 priododd William Hatton a mynd gydag ef i America.[[cite:f12c-dwb-hatton]]",
        "Yn 1799 cymerodd yr Hattoniaid brydles ar y Tŷ Ymdrochi yn Abertawe. Wedi marw ei gŵr yn 1806 symudodd Ann i Gydweli, lle cadwai ysgol ddawnsio, ac yn 1809 daeth yn ôl i Abertawe i roi ei hun i ysgrifennu, gyda chymorth blwydd-dal gan ei brawd John Philip Kemble a’i chwaer Sarah. Ysgrifennodd ddrama, Zaffine, i’r Edmund Kean ifanc; dengys ei Poetic Trifles yn 1811 ddawn delynegol go iawn; a rhwng 1815 a 1831 ysgrifennodd o leiaf ddwsin o nofelau. Bu farw ar 26 Rhagfyr 1838.[[cite:f12c-dwb-hatton]] Ni anghofiodd yr actores fawr, ar anterth ei henwogrwydd, ei chwaer yng Nghymru.",
        "## Brynbella a Mrs Piozzi",
        "Yn ei blynyddoedd olaf arweiniai ymweliadau Sarah ei hun â Chymru i Ddyffryn Clwyd, i Frynbella, cartref ei chyfaill Mrs Piozzi.[[cite:f12c-dwb-siddons]] Roedd Hester Lynch Piozzi ei hun yn ferch i Gymru, a aned ar 16 Ionawr 1741 ym Modfel, ger Pwllheli, unig blentyn John Salusbury o Fachygraig. O ddwy ochr ei theulu disgynnai o Gatrin o Ferain, ac roedd yn falch iawn o’i thras Gymreig. Roedd yn ddawnus o’i hieuenctid, â dawn i ysgrifennu, i gadw dyddiadur ac i ddysgu ieithoedd modern.[[cite:f12c-dwb-piozzi]]",
        "Fel Mrs Thrale bu’n gyfaill i Dr Samuel Johnson, ac i Goldsmith, Garrick a Reynolds, arlunydd yr Awen Drasig; yn 1774 teithiodd Johnson gyda’r Thrales drwy ogledd Cymru. Ddiwedd 1795 gadawodd hi a’i hail ŵr, Gabriele Piozzi, Streatham am Gymru, atgyweirio Bachygraig, ac yna codi Brynbella gerllaw. Daeth ei Anecdotes of the late Samuel Johnson allan yn 1786, ac mae llawer o’i phapurau, yn eu plith Brynbella Piozziana, bellach yn Llyfrgell Genedlaethol Cymru.[[cite:f12c-dwb-piozzi]]",
        "Felly daeth brenhines llwyfan Llundain, a aned mewn tafarn yn Aberhonddu i gwmni o chwaraewyr ar y ffin, yn ôl yn ei blynyddoedd olaf ei hun i dŷ Cymreig ymhlith cyfeillion. Rhoddodd Aberhonddu hi i’r byd, a chadwodd Cymru le iddi hyd y diwedd.",
        ],
)

# ================================================================ Brecon
ADD["town:town-brecon"] = dict(
    en=["## The Walled Town",
        "The cathedral is the heart of a town whose shape was set in the years of the castle. Samuel Lewis, writing in 1849, says that Bernard de Neufmarché built his castle three miles down the Usk from the old Roman fort of Caer Bannau, where the Honddu flows into the Usk, and used the stones of the Roman station to do it. Beside the castle a town grew up, which the Cymry called Aberhonddu, and which became the chief town of Brycheiniog.[[cite:f12c-lewis-brecknock]] The place had been a crossroads long before. Lewis writes that the Roman road called the Via Julia Montana passed this way and was crossed here by the road from Neath to Chester, the road now called Sarn Helen.[[cite:f12c-lewis-brecknock]]",
        "The town was walled. Its walls made an oval about 1,070 yards round, with a deep moat, and with the Usk and the Honddu they cut it off on every side. Ten towers, some round and some square, stood along the walls, and there were five gates, two of which, on the way to the priory, were still partly standing in Lewis’s day.[[cite:f12c-lewis-brecknock]] Outside the walls Bernard founded the Benedictine priory of St John the Evangelist as a cell of Battle Abbey, the church that is now the cathedral.[[cite:f12c-lewis-brecknock]] Yet Lewis thought the walls a poor defence, for the town was overlooked by hills on every side. Bernard held his conquest, he wrote, more by policy than by stone, for he married a Welsh princess, Nest, the granddaughter of Gruffudd ap Llywelyn.[[cite:f12c-lewis-brecknock]] Gruffudd had been king of Gwynedd and overlord of all the Welsh, and so Nest brought the blood of the greatest king of his age into the new lordship of Brecon.[[cite:k3-gruffudd-dwb]]",
        "## Llywelyn at the Gates",
        "In the thirteenth century the princes of Gwynedd came to Brecon more than once. When the lordship passed to Reginald de Breos, Llywelyn ab Iorwerth laid siege to the town. But the townspeople petitioned him, and his nephew Rhys pleaded earnestly for them, and Llywelyn spared Brecon, taking hostages for the good conduct of the burgesses and a hundred marks for his men before he went on over the mountains towards Gower.[[cite:f12c-lewis-brecknock]]",
        "In 1233 he returned. The Brut records that Llywelyn went into Brycheiniog and fought against the castle of Aberhonddu ‘for a month, with missiles and engines’, and burned the town.[[cite:ch3-brut-1233]] A generation later Llywelyn ap Gruffudd, Prince of Wales, came to Brecon at the invitation of the townspeople themselves, who gave him their submission freely, and by the peace of 1267 the king allowed him to keep the lordship and its castle.[[cite:f12c-lewis-brecknock]] For a few years Brecon belonged to the Prince of Wales.",
        "## The Grand Mart of South Wales",
        "Under the de Bohun earls of Hereford the town reached its height. The de Bohuns lived in great splendour in the castle, which was much enlarged and beautified in the reign of Edward III. A fair was granted that ran for eight days before the feast of St Leonard and eight days after it, and the many people who came to the castle, and the great demand for food of every kind, made Brecon more flourishing than it had ever been, ‘the grand mart of South Wales’.[[cite:f12c-lewis-brecknock]]",
        "When the last de Bohun heiress married the future Henry IV, the lordship came with her, and in 1399 it passed to the crown.[[cite:f12c-lewis-brecknock]] By Lewis’s time the parliamentary borough of Brecon had 5,701 people.[[cite:f12c-lewis-brecknock]] The walls have mostly gone, but the shape of the old town between the Usk and the Honddu, and the priory church that grew into a cathedral, still keep the memory of those centuries.",
        ],
    cy=["## Y dref furiog",
        "Yr eglwys gadeiriol yw calon tref y gosodwyd ei ffurf ym mlynyddoedd y castell. Dywed Samuel Lewis, yn ysgrifennu yn 1849, i Bernard de Neufmarché godi ei gastell dair milltir i lawr Wysg o hen gaer Rufeinig Caer Bannau, lle mae Honddu’n llifo i Wysg, gan ddefnyddio cerrig y gaer Rufeinig i wneud hynny. Wrth ymyl y castell tyfodd tref, a alwai’r Cymry yn Aberhonddu, ac a ddaeth yn brif dref Brycheiniog.[[cite:f12c-lewis-brecknock]] Bu’r lle’n groesffordd ymhell cyn hynny. Dywed Lewis fod y ffordd Rufeinig a elwid Via Julia Montana yn mynd heibio yma, a’i chroesi yma gan y ffordd o Gastell-nedd i Gaer, y ffordd a elwir bellach yn Sarn Helen.[[cite:f12c-lewis-brecknock]]",
        "Roedd mur am y dref. Gwnâi ei muriau hirgrwn tua 1,070 llath o amgylch, gyda ffos ddofn, a chydag Wysg a Honddu torrent hi ymaith ar bob ochr. Safai deg tŵr, rhai’n grwn a rhai’n sgwâr, ar hyd y muriau, ac roedd pum porth, a dau ohonynt, ar y ffordd i’r priordy, yn dal i sefyll yn rhannol yn nyddiau Lewis.[[cite:f12c-lewis-brecknock]] Y tu allan i’r muriau sefydlodd Bernard briordy Benedictaidd Sant Ioan yr Efengylydd yn gell i Abaty Battle, yr eglwys sydd bellach yn eglwys gadeiriol.[[cite:f12c-lewis-brecknock]] Eto tybiai Lewis mai amddiffyn gwael oedd y muriau, gan fod bryniau’n edrych i lawr ar y dref o bob ochr. Daliodd Bernard ei goncwest, meddai, yn fwy drwy bolisi na thrwy garreg, oherwydd priododd dywysoges o Gymraes, Nest, wyres Gruffudd ap Llywelyn.[[cite:f12c-lewis-brecknock]] Bu Gruffudd yn frenin Gwynedd ac yn benarglwydd yr holl Gymry, ac felly daeth Nest â gwaed brenin mwyaf ei oes i arglwyddiaeth newydd Aberhonddu.[[cite:k3-gruffudd-dwb]]",
        "## Llywelyn wrth y pyrth",
        "Yn y drydedd ganrif ar ddeg daeth tywysogion Gwynedd i Aberhonddu fwy nag unwaith. Pan aeth yr arglwyddiaeth i Reginald de Breos, gwarchaeodd Llywelyn ab Iorwerth ar y dref. Ond deisebodd y trigolion ef, ac erfyniodd ei nai Rhys yn daer drostynt, ac arbedodd Llywelyn Aberhonddu, gan gymryd gwystlon am ymddygiad da’r bwrdeisiaid a chan marc i’w wŷr cyn mynd ymlaen dros y mynyddoedd tua Gŵyr.[[cite:f12c-lewis-brecknock]]",
        "Yn 1233 dychwelodd. Dywed y Brut i Lywelyn fynd i Frycheiniog ac ymladd yn erbyn castell Aberhonddu am fis ‘gyt a blifieu a magneleu’, a llosgi’r dref.[[cite:ch3-brut-1233]] Genhedlaeth yn ddiweddarach daeth Llywelyn ap Gruffudd, Tywysog Cymru, i Aberhonddu ar wahoddiad y trigolion eu hunain, a ymostyngodd iddo o’u gwirfodd, a thrwy heddwch 1267 caniataodd y brenin iddo gadw’r arglwyddiaeth a’i chastell.[[cite:f12c-lewis-brecknock]] Am rai blynyddoedd roedd Aberhonddu’n eiddo i Dywysog Cymru.",
        "## Prif farchnad De Cymru",
        "Dan ieirll de Bohun o Henffordd cyrhaeddodd y dref ei hanterth. Roedd y de Bohuniaid yn byw mewn rhwysg mawr yn y castell, a helaethwyd ac a harddwyd yn fawr yn oes Edward III. Rhoddwyd ffair a barhâi wyth niwrnod cyn gŵyl Sant Lenard ac wyth niwrnod wedyn, a gwnaeth y lliaws a ddeuai i’r castell, a’r galw mawr am fwyd o bob math, Aberhonddu’n fwy llewyrchus nag y bu erioed, ‘prif farchnad De Cymru’.[[cite:f12c-lewis-brecknock]]",
        "Pan briododd yr aeres de Bohun olaf y Harri IV a ddeuai, daeth yr arglwyddiaeth gyda hi, ac yn 1399 aeth i’r goron.[[cite:f12c-lewis-brecknock]] Erbyn dyddiau Lewis roedd gan fwrdeistref seneddol Aberhonddu 5,701 o bobl.[[cite:f12c-lewis-brecknock]] Mae’r muriau wedi mynd gan mwyaf, ond mae ffurf yr hen dref rhwng Wysg a Honddu, a’r eglwys briordy a dyfodd yn eglwys gadeiriol, yn dal i gadw cof y canrifoedd hynny.",
        ],
)

# ================================================================ Lampeter
ADD["town:town-lampeter"] = dict(
    en=["## The King’s Meadow and Mynwent Twmas",
        "Long before the college, Lampeter was a town with stories of its own, and Samuel Lewis gathered many of them in 1849, when it had 1,507 people (from the census of 1841). He found it a small town, pleasantly set on the northern bank of the Teifi, which there divides Cardiganshire from Carmarthenshire, in a little cultivated vale ringed on every side by high hills. King Stephen, people said, had camped in a meadow by the river, still called the King’s Meadow, and in a field nearby there had been an underground room, the King’s Cellar, reached by a flight of stone steps, until a farmer took the stones away.[[cite:f12c-lewis-lampeter]]",
        "Lewis believed the town had once been larger and more important, for ‘the men of Llan-Bedr’ are named with honour again and again in the Welsh chronicle. South-west of the town was a plot still called Mynwent Twmas, St Thomas’s churchyard, where pieces of lead coffins were often dug up, and the street leading to it was called St Thomas’s Street. The castle, he wrote, was said to have been destroyed towards the middle of the twelfth century by Owain Gwynedd, and its site was marked by a tall mound with a ditch around it, in a meadow on the road to Aberystwyth.[[cite:f12c-lewis-lampeter]]",
        "## An Ancient Borough",
        "Lampeter was proud of its borough. The oldest charter of which a copy survived in Lewis’s day was that of Henry VI, and it recited others going back to the reign of Edward II. The town was governed under a charter of George III, which called Lampeter ‘a very ancient borough’, by a portreeve, a town clerk, a beadle and its burgesses, and the portreeve sat as a magistrate for the borough. With Cardigan, Aberystwyth and Adpar it helped to return a member to Parliament.[[cite:f12c-lewis-lampeter]]",
        "Its town hall was built in 1818 by Richard Hart Davis, with the market held below it, and many good new houses had been built on leases from J. S. Harford of Peterwell, the lord of the manor. Lewis shows how far the town’s goods travelled: groceries came by sea from Bristol to Aberaeron and then thirteen miles by land, and stone coal and culm came some thirty miles over the hills from Llandybie and Llandyfaen. The market was held on Saturdays, three chief fairs were held each year, on the Wednesday of Whitsun week, on 10 July and on 19 October, and the farmers kept an agricultural society. In 1847 a county court was set up at Lampeter for the districts of Lampeter and Tregaron.[[cite:f12c-lewis-lampeter]]",
        "## Cockerell’s Quadrangle",
        "Into this small town came the college of Bishop Burgess, and Lewis described the building soon after it was finished. Its foundation stone was laid on 12 August 1822 and it opened in 1827, at a cost of about £20,000, of which £6,000 came from the government and £1,000 from the king, and the rest from years of collections by the bishop among his clergy and the public.[[cite:f12c-lewis-lampeter]]",
        "It was designed by C. R. Cockerell: a handsome quadrangle with a house for the principal, rooms for the professors and for more than seventy students, a chapel, a hall and a library. The library already held 18,000 volumes, half of them the bishop’s own gift.[[cite:f12c-lewis-lampeter]] Lewis called the college the town’s principal ornament, and said that it had done much for the prosperity of Lampeter.[[cite:f12c-lewis-lampeter]] Cockerell’s college was the beginning of a university whose Royal Charter of 1828 is the oldest in Wales and England after those of Oxford and Cambridge.[[cite:g02-uwtsd-history]]",
        ],
    cy=["## Dôl y Brenin a Mynwent Twmas",
        "Ymhell cyn y coleg, roedd Llanbedr yn dref â’i straeon ei hun, a chasglodd Samuel Lewis lawer ohonynt yn 1849, pan oedd ynddi 1,507 o bobl (yn ôl cyfrifiad 1841). Cafodd hi’n dref fach, mewn safle braf ar lan ogleddol Teifi, sydd yno’n gwahanu Ceredigion a Sir Gaerfyrddin, mewn dyffryn bach wedi’i drin a bryniau uchel o’i amgylch ar bob ochr. Dywedid i’r Brenin Steffan wersylla mewn dôl wrth yr afon, a elwid o hyd yn Ddôl y Brenin, ac mewn cae gerllaw bu ystafell danddaearol, Seler y Brenin, a grisiau cerrig yn arwain iddi, nes i ffermwr fynd â’r cerrig.[[cite:f12c-lewis-lampeter]]",
        "Credai Lewis i’r dref fod unwaith yn fwy ac yn bwysicach, oherwydd enwir ‘gwŷr Llanbedr’ gydag anrhydedd dro ar ôl tro yn y Brut. I’r de-orllewin o’r dref roedd llain a elwid o hyd yn Fynwent Twmas, lle cloddiwyd darnau o eirch plwm yn aml, a gelwid y stryd a arweiniai ati yn Heol Twmas. Dywedid, meddai, i’r castell gael ei ddinistrio tua chanol y ddeuddegfed ganrif gan Owain Gwynedd, a nodid ei safle gan domen uchel â ffos o’i hamgylch, mewn dôl ar y ffordd i Aberystwyth.[[cite:f12c-lewis-lampeter]]",
        "## Bwrdeistref hynafol",
        "Roedd Llanbedr yn falch o’i bwrdeistref. Y siarter hynaf y goroesai copi ohoni yn nyddiau Lewis oedd un Harri VI, ac adroddai eraill yn mynd yn ôl i oes Edward II. Llywodraethid y dref dan siarter Siôr III, a alwai Lanbedr yn ‘fwrdeistref hynafol iawn’, gan bortreef, clerc y dref, bedel a’i bwrdeisiaid, ac eisteddai’r portreef yn ynad dros y fwrdeistref. Gydag Aberteifi, Aberystwyth ac Atpar helpai i ethol aelod i’r Senedd.[[cite:f12c-lewis-lampeter]]",
        "Codwyd ei neuadd dref yn 1818 gan Richard Hart Davis, a’r farchnad yn cael ei chynnal oddi tani, a chodwyd llawer o dai newydd da ar brydles gan J. S. Harford o Peterwell, arglwydd y faenor. Dengys Lewis mor bell y teithiai nwyddau’r dref: deuai nwyddau groser ar y môr o Fryste i Aberaeron ac yna dair milltir ar ddeg dros y tir, a deuai glo carreg a chwlm tua deng milltir ar hugain dros y bryniau o Landybïe a Llandyfân. Cynhelid y farchnad ar y Sadwrn, cynhelid tair prif ffair bob blwyddyn, ar ddydd Mercher wythnos y Sulgwyn, ar 10 Gorffennaf ac ar 19 Hydref, a chadwai’r ffermwyr gymdeithas amaethyddol. Yn 1847 sefydlwyd llys sirol yn Llanbedr ar gyfer ardaloedd Llanbedr a Thregaron.[[cite:f12c-lewis-lampeter]]",
        "## Pedrongl Cockerell",
        "I’r dref fach hon y daeth coleg yr Esgob Burgess, a disgrifiodd Lewis yr adeilad yn fuan wedi ei orffen. Gosodwyd ei garreg sylfaen ar 12 Awst 1822 ac agorodd yn 1827, ar gost o tua £20,000, gyda £6,000 gan y llywodraeth a £1,000 gan y brenin, a’r gweddill o flynyddoedd o gasgliadau gan yr esgob ymhlith ei glerigwyr a’r cyhoedd.[[cite:f12c-lewis-lampeter]]",
        "Fe’i cynlluniwyd gan C. R. Cockerell: pedrongl hardd gyda thŷ i’r prifathro, ystafelloedd i’r athrawon ac i dros saith deg o fyfyrwyr, capel, neuadd a llyfrgell. Roedd y llyfrgell eisoes yn dal 18,000 o gyfrolau, eu hanner yn rhodd yr esgob ei hun.[[cite:f12c-lewis-lampeter]] Galwodd Lewis y coleg yn brif addurn y dref, a dywedodd iddo wneud llawer dros lwyddiant Llanbedr.[[cite:f12c-lewis-lampeter]] Coleg Cockerell oedd dechrau prifysgol y mae ei Siarter Frenhinol o 1828 yr hynaf yng Nghymru a Lloegr wedi rhai Rhydychen a Chaergrawnt.[[cite:g02-uwtsd-history]]",
        ],
)

# ================================================================ The guns fall silent
ADD["event:The guns fall silent"] = dict(
    en=["## Lloyd George Tells the Commons",
        "Long before the memorial rose in Cathays Park, the news of the armistice was carried to Parliament by a Welshman. On the afternoon of 11 November 1918, immediately after prayers, the Prime Minister, David Lloyd George, rose in the House of Commons. The armistice, he said, ‘was signed this morning at five o’clock, after a discussion which was prolonged all night’, and he read the conditions to the House, warning that the last corrections had reached him by telephone.[[cite:f12c-hansard-1918]]",
        "When he had read the last clause he said: ‘Thus at eleven o’clock this morning came to an end the cruellest and most terrible War that has ever scourged mankind. I hope we may say that thus, this fateful morning, came to an end all wars.’ And then: ‘This is no time for words.’[[cite:f12c-hansard-1918]]",
        "He moved that the House should adjourn at once and go to St Margaret’s church, ‘to give humble and reverent thanks for the deliverance of the world from its great peril’. Mr Asquith agreed with all his heart. The Speaker went first with the Mace, as on 4 August that year, and the members of the Commons, with the Lords, went to a service of thanksgiving at St Margaret’s, Westminster.[[cite:f12c-hansard-1918]]",
        "## The Book of Remembrance",
        "Across Wales the thanksgiving was mixed with grief, and the nation set out to remember every one of its dead by name. The Welsh National War Memorial bears no names, so a roll of honour was made to go with it: the Welsh Book of Remembrance, kept today in the Temple of Peace in Cardiff, across the road from Alexandra Gardens. It rests on a pedestal of black Belgian marble and French bronze, the stone and metal of Flanders.[[cite:f12c-wcia-book]]",
        "The book is bound in Moroccan leather, with more than 1,100 pages of handmade vellum, and every name was written by hand in the style of a medieval manuscript, with gold leaf and Indian inks. The work was overseen by the calligrapher Graily Hewitt, and the names were written out by a group of women working at Midhurst in Sussex. There were no central lists of the dead in the 1920s, so the names were gathered town by town, village by village, street by street.[[cite:f12c-wcia-book]]",
        "For many years the book was said to hold 35,000 names. When the Welsh Centre for International Affairs and the National Library of Wales made it available online in 2016 and 2017, they counted 39,917. The names are set out by regiment and battalion, and sailors by the name of their ship.[[cite:f12c-wcia-book]]",
        "## A Memorial in Every Valley",
        "The national memorial and the book stood for the whole country, but every community wanted its own place to grieve. In 1915 it had been decided that the bodies of the fallen would not be brought home from the battlefields, and that choice, Museum Wales explains, shaped the way the dead were remembered.[[cite:f12c-mw-aftermath]]",
        "With no graves at home to visit, the towns and villages of Wales raised many hundreds of their own war memorials, so that each community had a lasting public reminder of those it had lost. Their words speak of honour, sacrifice and loyalty, often in both Cymraeg and English, and at Swansea in Latin.[[cite:f12c-mw-aftermath]] From the frieze in Cathays Park to the smallest stone on a village green, they keep the promise made when the guns fell silent: that the sons of Wales who gave their lives for their country would always be remembered, in Cymraeg and in English, wherever they had lived.",
        ],
    cy=["## Lloyd George yn dweud wrth y Cyffredin",
        "Ymhell cyn i’r gofeb godi ym Mharc Cathays, Cymro a ddygodd newydd y cadoediad i’r Senedd. Brynhawn 11 Tachwedd 1918, yn syth wedi’r gweddïau, cododd y Prif Weinidog, David Lloyd George, yn Nhŷ’r Cyffredin. Arwyddwyd y cadoediad, meddai, am bump o’r gloch y bore hwnnw, wedi trafodaeth a barhaodd drwy’r nos, a darllenodd yr amodau i’r Tŷ, gan rybuddio bod y cywiriadau olaf wedi’i gyrraedd ar y ffôn.[[cite:f12c-hansard-1918]]",
        "Wedi darllen y cymal olaf dywedodd mai felly, am un ar ddeg o’r gloch y bore hwnnw, y daeth i ben y rhyfel creulonaf a mwyaf ofnadwy a fu erioed yn fflangellu dynolryw, a’i obaith fod pob rhyfel wedi dod i ben y bore tyngedfennol hwnnw. Ac yna: nid oedd yn amser i eiriau.[[cite:f12c-hansard-1918]]",
        "Cynigiodd fod y Tŷ’n gohirio ar unwaith ac yn mynd i eglwys St Margaret’s, i roi diolch gostyngedig a pharchus am waredu’r byd o’i berygl mawr. Cytunodd Mr Asquith â’i holl galon. Aeth y Llefarydd yn gyntaf gyda’r Byrllysg, fel ar 4 Awst y flwyddyn honno, ac aeth aelodau’r Cyffredin, gyda’r Arglwyddi, i wasanaeth diolchgarwch yn St Margaret’s, San Steffan.[[cite:f12c-hansard-1918]]",
        "## Y Llyfr Cofio",
        "Ar draws Cymru roedd galar yn gymysg â’r diolch, a mynnodd y genedl gofio pob un o’i meirw wrth ei enw. Nid oes enwau ar y Gofeb Ryfel Genedlaethol, felly gwnaed rhestr anrhydedd i fynd gyda hi: Llyfr Cofio Cymru, a gedwir heddiw yn y Deml Heddwch yng Nghaerdydd, dros y ffordd i Erddi Alexandra. Gorwedd ar bedestal o farmor du o Wlad Belg ac efydd o Ffrainc, carreg a metel Fflandrys.[[cite:f12c-wcia-book]]",
        "Mae’r llyfr wedi’i rwymo mewn lledr Moroco, gyda thros 1,100 o dudalennau o felwm wedi’i wneud â llaw, ac ysgrifennwyd pob enw â llaw yn null llawysgrif ganoloesol, â deilen aur ac incau India. Goruchwyliwyd y gwaith gan y caligraffydd Graily Hewitt, ac ysgrifennwyd yr enwau gan grŵp o fenywod yn gweithio yn Midhurst yn Sussex. Nid oedd rhestrau canolog o’r meirw yn y 1920au, felly casglwyd yr enwau dref wrth dref, pentref wrth bentref, stryd wrth stryd.[[cite:f12c-wcia-book]]",
        "Am flynyddoedd lawer dywedid bod 35,000 o enwau yn y llyfr. Pan roddodd Canolfan Materion Rhyngwladol Cymru a Llyfrgell Genedlaethol Cymru ef ar-lein yn 2016 a 2017, cyfrifasant 39,917. Gosodir yr enwau fesul catrawd a bataliwn, a’r morwyr wrth enw eu llong.[[cite:f12c-wcia-book]]",
        "## Cofeb ym mhob cwm",
        "Safai’r gofeb genedlaethol a’r llyfr dros y wlad gyfan, ond mynnai pob cymuned ei lle ei hun i alaru. Yn 1915 penderfynwyd na ddygid cyrff y meirw adref o feysydd y gad, a’r dewis hwnnw, eglura Amgueddfa Cymru, a luniodd y ffordd y cofid y meirw.[[cite:f12c-mw-aftermath]]",
        "Heb feddau gartref i ymweld â hwy, cododd trefi a phentrefi Cymru gannoedd lawer o’u cofebion rhyfel eu hunain, fel bod gan bob cymuned gofeb gyhoeddus barhaol i’r rhai a gollodd. Mae eu geiriau’n sôn am anrhydedd, aberth a ffyddlondeb, yn aml yn Gymraeg a Saesneg, ac yn Abertawe yn Lladin.[[cite:f12c-mw-aftermath]] O’r ffris ym Mharc Cathays i’r maen lleiaf ar lawnt pentref, maent yn cadw’r addewid a wnaed pan dawodd y gynnau: y byddai meibion Cymru a roddodd eu bywyd dros eu gwlad yn cael eu cofio am byth, yn Gymraeg ac yn Saesneg, lle bynnag y buont yn byw.",
        ],
)

_more("f12c-lewis-lampeter",
      "The town is small, pleasantly set in the Vale of Teifi on the northern bank of the river, which here divides the counties of Cardigan and Carmarthen, in a small cultivated tract surrounded on every side by high mountains; its principal architectural ornament is St David’s College, whose founding has greatly promoted the prosperity of the place; fairs on the Wednesday in Whitsun week, 10 July and 19 October; the George III charter recites that Lampeter was ‘a very ancient borough’; the county debt court of Lampeter, set up in 1847, covers the districts of Lampeter and Tregaron; the college building has a house for the principal and apartments for the visitor and four professors, and the cost beyond the government’s and king’s gifts came from collections made by the bishop among his clergy and the public over many years.",
      "Mae’r dref yn fach, mewn safle braf yn Nyffryn Teifi ar lan ogleddol yr afon, sydd yno’n gwahanu siroedd Aberteifi a Chaerfyrddin, mewn llain fach wedi’i thrin a mynyddoedd uchel o’i hamgylch ar bob ochr; ei phrif addurn pensaernïol yw Coleg Dewi Sant, y bu ei sefydlu’n hwb mawr i lwyddiant y lle; ffeiriau ar ddydd Mercher wythnos y Sulgwyn, 10 Gorffennaf a 19 Hydref; mae siarter Siôr III yn adrodd bod Llanbedr yn ‘fwrdeistref hynafol iawn’; mae llys mân-ddyledion sirol Llanbedr, a sefydlwyd yn 1847, yn gwasanaethu ardaloedd Llanbedr a Thregaron; mae gan adeilad y coleg dŷ i’r prifathro ac ystafelloedd i’r ymwelydd a phedwar athro, a daeth y gost y tu hwnt i roddion y llywodraeth a’r brenin o gasgliadau a wnaeth yr esgob ymhlith ei glerigwyr a’r cyhoedd dros flynyddoedd lawer.")
_more("f12c-lewis-brecknock",
      "The Via Julia Montana passed this way and was here crossed by the Roman road from Neath to Chester, now called Sarn Helen; the town, overlooked by many heights, was ill suited for defence, and Bernard held the land he had conquered more by his policy in marrying a Welsh princess, Nest, granddaughter of Gruffudd ap Llywelyn; the lordship passed to the crown when the Duke of Hereford became king as Henry IV in 1399, through his marriage with the heiress of the de Bohuns; of the five gates, two, still partly remaining, appear to have led to the priory.",
      "Âi’r Via Julia Montana heibio yma a’i chroesi yma gan y ffordd Rufeinig o Gastell-nedd i Gaer, a elwir bellach yn Sarn Helen; roedd y dref, a llawer o fryniau’n edrych drosti, yn anaddas i’w hamddiffyn, a daliodd Bernard y tir a orchfygodd yn fwy drwy ei bolisi yn priodi tywysoges o Gymraes, Nest, wyres Gruffudd ap Llywelyn; aeth yr arglwyddiaeth i’r goron pan ddaeth Dug Henffordd yn frenin fel Harri IV yn 1399, drwy ei briodas ag aeres y de Bohuniaid; o’r pum porth, mae’n ymddangos mai i’r priordy yr arweiniai’r ddau sy’n aros yn rhannol.")

_more("f12c-hgc-6",
      "When Gruffudd heard the name of Trahaearn, ‘the usurper’ who held Gwynedd, he snorted with rage; Gruffudd advanced to battle ‘like a hero and a lion’.",
      "Pan glywodd Gruffudd enw Trahaearn, y trawsfeddiannwr a ddaliai Wynedd, ffromodd; aeth Gruffudd i’r gad fel arwr a llew.")
