"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every group B castle to a ten-minute page). Group B, file b08:
St Donat's Castle (new place "st-donats-castle"), St Fagans Castle (new place "st-fagans-castle"), Abergavenny Castle
(new place "abergavenny-castle") and Dryslwyn Castle (place id "dryslwyn", place-dryslwyn.html). Same format as
src/place_long.py.

St Fagans: the place "stfagans" is the National Museum of History and its page tells the museum's story, with one short
section on the castle. So the castle has its own place here, "st-fagans-castle", about the castle itself, the families
who lived in it and the battle of 1648 fought beside it; it links to the museum page and the battle pages.
Dryslwyn: the old LONG (place_long_medieval_b.py), GROW (place_grow_medieval_b.py) and five-minute ADD["place:dryslwyn"]
(five_b27c.py) were rewritten whole here and taken out of those files (their CITES stay).

New sources, prefix cb08-, each opened and read on 1 December 2026: Cadw's full listed-building reports 13325 (St Donat's
Castle) and 13888 (St Fagans Castle); Samuel Lewis, A Topographical Dictionary of Wales (1849) and of England (1848),
British History Online (St Donatt's; Abergavenny); J. M. Traherne, ed., Stradling Correspondence (1840),
its historical notices of the family; G. T. Clark, Mediaeval Military Architecture in England (1884), vol. I; William Coxe,
An Historical Tour in Monmouthshire (1801), chapter 18; J. R. Phillips, Memoirs of the Civil War in Wales and the Marches
(1874), vol. I; J. E. Lloyd, A History of Wales (1911), vol. II (Cymerau); Brut y Tywysogion, ed. John Williams ab Ithel
(1860), the year 1271. Older keys (f3c-, t3e-, tu-, b3i-, g74-, g27-, g80-, lp-, lm-, t3c-, b3f-, g1b-, f2c-, td2611n-,
g09-, bt-, rg-, b3g-, g05-, g06-, g19-, g73-, g77-, gl-, e2-, t3e-) are reused for what their notes say.

Pictures: no picture of St Donat's Castle, Abergavenny Castle or St Fagans Castle itself is yet kept in
src/photo_files.json, so St Donat's and Abergavenny have no PHOTOS entry (the lead adds them once the Commons files are
fetched); St Fagans Castle takes the existing picture of the battlefield fields. Dryslwyn keeps its gallery picture.
Left out for want of a source that could be opened: the Civil War slighting of Abergavenny Castle and the museum in its
keep today.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig")
_PHIL = ("John Roland Phillips (London: Longmans, Green, 1874); Internet Archive",
         "John Roland Phillips (Llundain: Longmans, Green, 1874); Internet Archive")

# ---------- St Donat's ----------
_s("cb08-cadw-stdonats", "Cadw", "Cadw",
   "St Donats Castle (United World College of the Atlantic), listed building 13325, Grade I", *_CADW,
   "On a rocky outcrop over the Bristol Channel, its terraced gardens going down to the sea on the south; the village was "
   "once at the gate and round the church but was moved away in the nineteenth century. Much of the castle is thought to "
   "date from about 1300, the work of Peter de Stratelinges (Stradling), who married Joan, daughter of Thomas de Halweia of "
   "St Donats, in 1298; the Stradlings owned it 1298–1738. The first stone castle, by the de Halweia (de Haweys), is of the "
   "late twelfth century and probably replaced a timber castle of soon after the Norman conquest of Glamorgan: a "
   "rectangular keep-cum-gatehouse, whose base and part of its inner faces survive in the Mansell Tower, and a faceted "
   "curtain, some of it built into the inner ring of buildings. The early fourteenth century added the Outer Curtain, Outer "
   "Gatehouse and North Tower. In the late fifteenth century the Stradlings built the north-east and south-east blocks, the "
   "Gibbet Tower and the Stradling Hall, and in 1500–25 the West and North Ranges. Sir Edward Stradling (died 1609) built "
   "the south terraces, the Watchtower and the Cavalry Barracks and inserted a first-floor Long Gallery across the west end "
   "of the Stradling Hall. The family supported the king in the Civil War, and the heavy fines set them back in the later "
   "seventeenth century; their line died out in 1738, the castle was let and by 1803 was only partly habitable. Dr John "
   "Nicholl-Carne bought it in 1862 for £5,000 and began restoring it; Morgan Stuart Williams, coal owner of Aberpergwm, "
   "owner 1901–9, had plans by George Lambert and designs by Bodley and Garner and added central heating and bathrooms; the "
   "Lady Anne Tower was rebuilt to three storeys by Sir Thomas Garner for him. Richard Pennoyer bought it in 1922, and "
   "William Randolph Hearst in 1925; Hearst spent at least £250,000, with additions designed by Sir Charles Allom bringing "
   "in parts of medieval and Renaissance buildings from Britain and France, built the Dining Hall (with a magnificent "
   "ceiling) and the Bradenstoke Hall (with four fourteenth-century windows brought in 1929 from the abbot's lodging of "
   "Bradenstoke Priory, Wiltshire), raised the Lady Anne Tower a storey and refitted the West Range; he stayed in the castle "
   "for only about four months in all, and work went on until his finances collapsed in 1937. Still owned by Hearst's "
   "National Magazine Company, it was bought in 1960 for £65,000 and became in 1962 the United World College of the "
   "Atlantic. Built of local limestone rubble with Sutton stone and sandstone dressings; concentric outer and inner "
   "curtains, outer gatehouse with portcullis and a coat of arms below the murder chute, inner gatehouse with the Mansell "
   "Tower; a dry ditch on the north and east and a steep slope on the west; the outer curtain in straight lengths with "
   "battlements, corbel table and loops. Listed Grade I as an exceptionally fine medieval castle lived in and continuously "
   "developed since first built.",
   "Ar frigiad creigiog uwchben Môr Hafren, a’i erddi teras yn disgyn i’r môr ar y de; bu’r pentref unwaith wrth y porth "
   "ac o amgylch yr eglwys ond fe’i symudwyd yn y bedwaredd ganrif ar bymtheg. Credir bod llawer o’r castell yn dyddio o tua "
   "1300, gwaith Peter de Stratelinges (Stradling), a briododd Joan, merch Thomas de Halweia o Sain Dunwyd, yn 1298; bu’n "
   "eiddo i’r Stradlingiaid 1298–1738. Mae’r castell carreg cyntaf, gan deulu de Halweia (de Haweys), o ddiwedd y ddeuddegfed "
   "ganrif ac mae’n debyg iddo ddisodli castell pren o’r cyfnod yn fuan wedi i’r Normaniaid oresgyn Morgannwg: gorthwr-borthdy "
   "petryal, y mae ei waelod a rhan o’i wynebau mewnol yn goroesi yn Nhŵr Mansell, a llenfur amlochrog, rhan ohono yng nghylch "
   "mewnol yr adeiladau. Ychwanegodd dechrau’r bedwaredd ganrif ar ddeg y Llenfur Allanol, y Porthdy Allanol a’r Tŵr Gogleddol. "
   "Yn niwedd y bymthegfed ganrif cododd y Stradlingiaid y blociau gogledd-ddwyreiniol a de-ddwyreiniol, Tŵr y Crocbren a "
   "Neuadd Stradling, ac yn 1500–25 y Rhesi Gorllewinol a Gogleddol. Cododd Syr Edward Stradling (bu farw 1609) y terasau "
   "deheuol, y Tŵr Gwylio a Barics y Marchoglu a gosod Oriel Hir ar y llawr cyntaf ar draws pen gorllewinol Neuadd Stradling. "
   "Cefnogodd y teulu’r brenin yn y Rhyfel Cartref, a daliodd y dirwyon trymion hwy yn ôl yn niwedd yr ail ganrif ar bymtheg; "
   "daeth eu llinach i ben yn 1738, gosodwyd y castell i denantiaid ac erbyn 1803 dim ond rhan ohono oedd yn gyfannedd. "
   "Prynodd Dr John Nicholl-Carne ef yn 1862 am £5,000 a dechrau ei adfer; cafodd Morgan Stuart Williams, perchennog glo o "
   "Aberpergwm, perchennog 1901–9, gynlluniau gan George Lambert a chynlluniau gan Bodley a Garner ac ychwanegu gwres canolog "
   "ac ystafelloedd ymolchi; ailgodwyd Tŵr y Fonesig Anne yn dri llawr gan Syr Thomas Garner iddo. Prynodd Richard Pennoyer "
   "ef yn 1922, a William Randolph Hearst yn 1925; gwariodd Hearst o leiaf £250,000, gydag ychwanegiadau a gynlluniwyd gan "
   "Syr Charles Allom yn dod â rhannau o adeiladau canoloesol a Dadeni o Brydain a Ffrainc i mewn, cododd y Neuadd Fwyta (â "
   "nenfwd godidog) a Neuadd Bradenstoke (â phedair ffenestr o’r bedwaredd ganrif ar ddeg a ddygwyd yn 1929 o lety’r abad ym "
   "Mhriordy Bradenstoke, Wiltshire), codi Tŵr y Fonesig Anne lawr arall ac ailosod y Rhes Orllewinol; dim ond tua phedwar mis "
   "i gyd y bu’n aros yn y castell, a pharhaodd y gwaith nes i’w arian fethu yn 1937. Yn dal yn eiddo i National Magazine "
   "Company Hearst, fe’i prynwyd yn 1960 am £65,000 ac aeth yn 1962 yn Goleg Unedig y Byd yr Iwerydd. Fe’i codwyd o rwbel "
   "calchfaen lleol gyda cherrig nadd o garreg Sutton a thywodfaen; llenfuriau allanol a mewnol consentrig, porthdy allanol "
   "â phorthcwlis ac arfbais dan y twll llofruddio, porthdy mewnol gyda Thŵr Mansell; ffos sych ar y gogledd a’r dwyrain a "
   "llethr serth ar y gorllewin; y llenfur allanol mewn darnau syth gyda bylchfuriau, rhes o gorbelau a saethdyllau. Fe’i "
   "rhestrwyd yn Radd I fel castell canoloesol eithriadol o gain y bu pobl yn byw ynddo a’i ddatblygu’n ddi-dor ers ei godi.",
   _LB + "13325")
_s("cb08-lewis-stdonats", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Donatt’s (St.)",
   "Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online",
   "The castle, ‘formerly of great strength and magnificence’, was one of the twelve fortresses raised by the Norman knights "
   "who came with Fitzhamon in his conquest of this part of Wales; Fitzhamon gave the lordship to Sir William le Esterling, "
   "or Stradling, whose descendants held it for more than six hundred years until Sir Edward Stradling, Bart., died at "
   "Montpellier in 1738; it then passed with the castle to Mr Fontaine Tyrwhitt, and both were in 1849 the property of "
   "Thomas Tyrwhitt Drake, his grand-nephew; part of the castle was habitable, in the later style of English architecture.",
   "Roedd y castell, ‘a fu gynt o gryfder a gwychder mawr’, yn un o’r deuddeg amddiffynfa a godwyd gan y marchogion "
   "Normanaidd a ddaeth gyda Fitzhamon i oresgyn y rhan hon o Gymru; rhoddodd Fitzhamon yr arglwyddiaeth i Syr William le "
   "Esterling, neu Stradling, y daliodd ei ddisgynyddion hi am fwy na chwe chan mlynedd nes i Syr Edward Stradling, Barwnig, "
   "farw yn Montpellier yn 1738; aeth wedyn gyda’r castell i Mr Fontaine Tyrwhitt, ac roedd y ddau yn 1849 yn eiddo i Thomas "
   "Tyrwhitt Drake, ei or-nai; roedd rhan o’r castell yn gyfannedd, yn arddull ddiweddarach pensaernïaeth Lloegr.",
   "https://www.british-history.ac.uk/topographical-dict/wales/pp304-317")
_s("cb08-strad-intro", "Stradling Correspondence (1840)", "Stradling Correspondence (1840)",
   "Stradling Correspondence: a series of letters written in the reign of Queen Elizabeth, Historical notices of the "
   "Stradling family, pp. ix–xvii",
   "Ed. John Montgomery Traherne (London, 1840); Internet Archive",
   "Gol. John Montgomery Traherne (Llundain, 1840); Internet Archive",
   "Sir Thomas Stradling was knighted in the third year of Edward VI (1549), was muster-master to the queen’s army and a "
   "commissioner for the Marches, and left milch cows or steers to poor people of Llantwit and the parishes near it; his son "
   "Sir Edward was educated at Oxford, travelled and spent time in Rome, and was knighted in 1575; Anthony Wood wrote that "
   "no man of his time went beyond him in great works for the public good, ‘but, above all, he is to be remembered for his "
   "singular knowledge in the British language and antiquities’; Dr John David Rhys, who dedicated his Welsh grammar to him "
   "in 1592, spoke of the large sums he spent at St Donat’s on the sea wall; Sir Edward died in his eightieth year on 15 May "
   "1609 and was buried next day in the chapel of St Mary built by his father beside the parish church; he left his "
   "library of books and writings to Sir John Stradling, except fifty copies of Dr John David Rhys’s Welsh Grammar, and asked "
   "to be buried ‘without pomp or great preparation’; his widow Agnes put up his monument in the church in 1610. Sir John "
   "Stradling, friend of Camden, published Epigrams in 1607, mostly to kin and friends in Glamorgan, was made a baronet on "
   "22 May 1611, knight of the shire for Glamorgan in 1625, and died on 11 September 1637. Letters of Dame Mary Stradling "
   "from St Donat’s, 1 October 1642 and 26 November 1645, thank her sister for muskets, send six muskets and some match, and "
   "say she must still buy mutton, beef, bread corn and oats for her great household; when Cardiff Castle was given up, "
   "Archbishop Ussher took refuge at St Donat’s for nearly a twelvemonth, leaving in 1646, and ‘in the library he made many "
   "choice collections of the British or Welsh Antiquities’.",
   "Urddwyd Syr Thomas Stradling yn farchog yn nhrydedd flwyddyn Edward VI (1549), roedd yn feistr mwstro byddin y frenhines "
   "ac yn gomisiynydd y Mers, a gadawodd wartheg godro neu fustych i dlodion Llanilltud a’r plwyfi gerllaw; addysgwyd ei fab "
   "Syr Edward yn Rhydychen, teithiodd a threulio amser yn Rhufain, ac fe’i hurddwyd yn farchog yn 1575; ysgrifennodd Anthony "
   "Wood na ragorai neb yn ei oes arno mewn gweithiau mawr er lles y cyhoedd, ‘ond, yn anad dim, dylid ei gofio am ei "
   "wybodaeth hynod o’r iaith a’r hynafiaethau Brytanaidd’; soniodd Dr Siôn Dafydd Rhys, a gyflwynodd ei ramadeg Cymraeg iddo "
   "yn 1592, am y symiau mawr a wariodd yn Sain Dunwyd ar y morglawdd; bu farw Syr Edward yn ei bedwar ugeinfed flwyddyn ar 15 "
   "Mai 1609 a’i gladdu drannoeth yng nghapel y Santes Fair a godwyd gan ei dad wrth eglwys y plwyf; gadawodd ei lyfrgell o "
   "lyfrau ac ysgrifau i Syr John Stradling, ac eithrio hanner cant o gopïau o Ramadeg Cymraeg Dr Siôn Dafydd Rhys, a gofyn am "
   "ei gladdu ‘heb rwysg na pharatoi mawr’; cododd ei weddw Agnes ei gofeb yn yr eglwys yn 1610. Cyhoeddodd Syr John "
   "Stradling, cyfaill Camden, Epigrammata yn 1607, i’w deulu a’i gyfeillion ym Morgannwg gan mwyaf, fe’i gwnaed yn farwnig "
   "ar 22 Mai 1611, yn farchog y sir dros Forgannwg yn 1625, a bu farw ar 11 Medi 1637. Mae llythyrau’r Fonesig Mary Stradling "
   "o Sain Dunwyd, 1 Hydref 1642 a 26 Tachwedd 1645, yn diolch i’w chwaer am fysgedau, yn anfon chwe mwsged a pheth matsien, ac "
   "yn dweud bod rhaid iddi brynu cig dafad, cig eidion, ŷd bara a cheirch o hyd i’w thylwyth mawr; pan ildiwyd Castell "
   "Caerdydd, llochesodd yr Archesgob Ussher yn Sain Dunwyd am bron i flwyddyn, gan adael yn 1646, ac ‘yn y llyfrgell gwnaeth "
   "lawer o gasgliadau dethol o’r Hynafiaethau Brytanaidd neu Gymreig’.",
   _AO + "stradlingcorresp00trahuoft")
_s("cb08-clark-glam", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, the castles of Glamorgan",
   "G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive",
   "In his survey of the castles of the lordship of Glamorgan, Clark gives St Fagan’s as the seat of the Le Sore family, "
   "and writes that ‘St. Donat’s, in its present form, is very late, and it is doubtful whether the Haweys, the early lords, "
   "had a castle in this county’.",
   "Yn ei arolwg o gestyll arglwyddiaeth Morgannwg, mae Clark yn rhoi Sain Ffagan fel sedd teulu Le Sore, ac yn ysgrifennu "
   "bod ‘Sain Dunwyd, yn ei ffurf bresennol, yn ddiweddar iawn, ac mae’n amheus a oedd gan y Haweys, yr arglwyddi cynnar, "
   "gastell yn y sir hon’.",
   _AO + "mediaevalmilitar01claruoft")

# ---------- St Fagans ----------
_s("cb08-cadw-stfagans", "Cadw", "Cadw", "St Fagans Castle, listed building 13888, Grade I", *_CADW,
   "The main structure was probably built by John Gibbon about 1580–86; the shell was there in 1596, when it belonged to the "
   "Herberts, but it was fitted out with panelling after the Lewises bought it in 1616, with dated items of that time; it "
   "stayed theirs until 1730, when the 3rd Earl of Plymouth married Elizabeth Lewis; from the 1850s, when Robert Henry and "
   "Lady Harriet Windsor Clive came to live here, additions were made on the west side between the medieval castle wall and "
   "the sixteenth-century house, mostly in 1868–9, and the dining room was added in the 1890s; from the 1880s it was mainly "
   "a summer residence of the Plymouths, whose main home was Hewell Grange in Worcestershire; given in 1946 to the National "
   "Museum of Wales for a new Welsh Folk Museum, its gardens opened in 1947 and the house on 1 July 1948. A three-storey "
   "gabled house on the E-plan typical of the Elizabethan period, whitewashed roughcast over rubble stone, with stone-"
   "mullioned windows; inside, a cross passage with the hall and family rooms on one side and the service rooms on the "
   "other, the main rooms and Great Chamber on the first floor, a Long Gallery, a hall overmantel with the arms of the "
   "Windsor family and the arms of Lewis of St Fagans in the withdrawing room.",
   "Mae’n debyg mai John Gibbon a gododd y prif adeilad tua 1580–86; roedd y gragen yno yn 1596, pan oedd yn eiddo i deulu "
   "Herbert, ond fe’i dodrefnwyd â phaneli wedi i deulu Lewis ei brynu yn 1616, gyda phethau dyddiedig o’r cyfnod hwnnw; bu’n "
   "eiddo iddynt hyd 1730, pan briododd 3ydd Iarll Plymouth ag Elizabeth Lewis; o’r 1850au, pan ddaeth Robert Henry a’r "
   "Fonesig Harriet Windsor Clive i fyw yma, ychwanegwyd adeiladau ar yr ochr orllewinol rhwng mur y castell canoloesol a’r "
   "tŷ o’r unfed ganrif ar bymtheg, yn 1868–9 gan mwyaf, ac ychwanegwyd yr ystafell fwyta yn y 1890au; o’r 1880au roedd yn "
   "gartref haf i deulu Plymouth gan mwyaf, a’u prif gartref oedd Hewell Grange yn Swydd Gaerwrangon; fe’i rhoddwyd yn 1946 "
   "i Amgueddfa Genedlaethol Cymru ar gyfer Amgueddfa Werin newydd, agorodd ei erddi yn 1947 a’r tŷ ar 1 Gorffennaf 1948. Tŷ "
   "tri llawr â thalcenni ar gynllun E, nodweddiadol o oes Elisabeth, â chwipiad gwyngalchog dros rwbel, a ffenestri â "
   "myliynau carreg; y tu mewn, cyntedd croes gyda’r neuadd ac ystafelloedd y teulu ar un ochr a’r ystafelloedd gwasanaeth "
   "ar y llall, y prif ystafelloedd a’r Siambr Fawr ar y llawr cyntaf, Oriel Hir, silff ben tân yn y neuadd ag arfbais teulu "
   "Windsor ac arfbais Lewis o Sain Ffagan yn yr ystafell encilio.",
   _LB + "13888")
_s("cb08-phil-stfagans", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, chapter VIII, pp. 402–406 (1648)", *_PHIL,
   "Cromwell set out for Wales on 3 May 1648 with five regiments; when Poyer heard it, he said he would be the first man to "
   "charge the Ironsides. Horton, hearing on 1 May that the rising had reached Swansea and Neath and aimed at Cardiff, "
   "marched there over rough mountain roads in foul weather, crossed the Taff at Llandaff on Thursday 4 May and camped at "
   "St Fagans on the river Ely; the other side, under Major-General Laugharne, now at its head, was at St Nicholas and had "
   "meant to quarter at St Fagans that night; on the 5th they drew back to Penmark, Llancarfan and Fonmon, and on Sunday "
   "came again to St Nicholas. Horton had little over 3,000 men, the other side nearly 8,000, with fewer than 500 horse. At "
   "daybreak on Monday the attack opened with a forlorn of foot, met by horse and Colonel Okey’s dragoons, who drove them "
   "from hedge to hedge and over a little brook to a bridge where their main strength lay; the fight then became general, "
   "both sides contesting every inch of ground. Over 3,000 prisoners were taken; some 50 officers were slain, among them "
   "Laugharne’s brother, Lieutenant-Colonel Thomas Laugharne; Laugharne himself was wounded; the rest made for Pembroke and "
   "Tenby. Eleven officers, Major-General Stradling first among them, were tried by a council of war aboard the Admiral "
   "Crowther; ‘the waters of the pretty Ely ran deep in blood, and the widows in Glamorganshire were many’. Cromwell had the "
   "news at Monmouth on 10 May.",
   "Cychwynnodd Cromwell am Gymru ar 3 Mai 1648 gyda phum catrawd; pan glywodd Poyer, dywedodd mai ef fyddai’r cyntaf i "
   "ruthro ar yr Ironsides. Clywodd Horton ar 1 Mai fod y gwrthryfel wedi cyrraedd Abertawe a Chastell-nedd a’i fod yn anelu "
   "am Gaerdydd, a gorymdeithiodd yno dros ffyrdd mynydd garw mewn tywydd drwg, croesi Taf yn Llandaf ddydd Iau 4 Mai a "
   "gwersylla yn Sain Ffagan ar afon Elái; roedd yr ochr arall, dan yr Uwchfrigadydd Laugharne, a oedd bellach ar ei phen, "
   "yn Sain Nicolas a bwriadai letya yn Sain Ffagan y noson honno; ar y 5ed ciliasant i Ben-marc, Llancarfan a Ffwl-y-mwn, a "
   "dydd Sul daethant eto i Sain Nicolas. Roedd gan Horton ychydig dros 3,000 o wŷr, a chan yr ochr arall bron 8,000, gyda "
   "llai na 500 o wŷr meirch. Ar doriad gwawr ddydd Llun agorodd yr ymosodiad gyda mintai flaen o draedfilwyr, a gyfarfu "
   "gwŷr meirch a dragwniaid y Cyrnol Okey, a’u gyrrodd o glawdd i glawdd a thros nant fechan at bont lle roedd eu prif nerth; "
   "aeth yr ymladd wedyn yn gyffredinol, y ddwy ochr yn ymladd am bob modfedd. Daliwyd dros 3,000 o garcharorion; lladdwyd "
   "tua 50 o swyddogion, yn eu plith brawd Laugharne, yr Is-gyrnol Thomas Laugharne; clwyfwyd Laugharne ei hun; aeth y "
   "gweddill am Benfro a Dinbych-y-pysgod. Rhoddwyd un ar ddeg o swyddogion, a’r Uwchfrigadydd Stradling yn gyntaf, ar brawf "
   "gerbron cyngor rhyfel ar fwrdd yr Admiral Crowther; ‘rhedai dyfroedd yr Elái hardd yn ddwfn o waed, a llawer oedd gweddwon "
   "Morgannwg’. Cafodd Cromwell y newydd yn Nhrefynwy ar 10 Mai.",
   _AO + "memoirsofcivilwa01philiala")

# ---------- Abergavenny ----------
_s("cb08-lewis-aberg", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of England: Abergavenny",
   "Samuel Lewis (London, 1848); British History Online", "Samuel Lewis (Llundain, 1848); British History Online",
   "Abergavenny was the Gobannium of the Antonine Itinerary, named from the river Gobannius, now the Gavenny; soon after the "
   "Conquest a castle was raised here on a rise above the Usk by Hameline de Balun; it was besieged and taken in 1215 by "
   "Llywelyn, Prince of Wales; the only remains are the outer walls, which seem to be of the time of Henry II, and within them "
   "a neat modern house has been built; the town is beautifully set at the end of a pass where the mountains end.",
   "Y Fenni oedd Gobannium Itinerariwm Antoninus, a enwyd o afon Gobannius, y Gafenni bellach; yn fuan wedi’r Goncwest codwyd "
   "castell yma ar godiad tir uwchben Wysg gan Hameline de Balun; fe’i gwarchaewyd a’i gipio yn 1215 gan Lywelyn, Tywysog "
   "Cymru; yr unig weddillion yw’r muriau allanol, sydd fel petaent o gyfnod Harri II, ac o’u mewn codwyd tŷ modern twt; mae’r "
   "dref mewn safle hardd ar ben bwlch lle mae’r mynyddoedd yn gorffen.",
   "https://www.british-history.ac.uk/topographical-dict/england/pp1-5")
_s("cb08-coxe-castle", "Coxe, Monmouthshire", "Coxe, Monmouthshire",
   "An Historical Tour in Monmouthshire, chapter 18, pp. 173–180: Tudor’s Gate, the ruins of Abergavenny Castle, its history "
   "and owners", "William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive",
   "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive",
   "The town was once walled, and its western gate, Tudor’s Gate, still stood, with the groove of its portcullis; the castle "
   "ruins were extensive, of two courts, one made a kitchen garden, with the gateway and parts of the walls, and on a rise "
   "over the Usk a pointed doorway, a high round tower and part of a five-sided tower; to the south-east a mound ringed by a "
   "ditch, with a building’s footings on top, probably the keep; tradition held that a giant called Agros built a fortress "
   "here before the Conquest, and the best scholars of the British tongue allow that ‘gawr’, a giant, also meant a prince, "
   "but the ruins are Norman; Hameline de Balun subdued Overwent and built the castle, and left it to his nephew Brian, whose "
   "two sons were placed in the priory and who, going to Jerusalem, gave it to Walter of Gloucester; it passed to Milo and "
   "through Berta to the Braoses; later John de Hastings held it, covenanting to defend Overwent at his own charge in any war; "
   "Sir William Beauchamp, lord of Abergavenny, was summoned to parliament in 1392 and made justice of South Wales for life, and by entail the castle later passed to Richard Beauchamp, Earl of Warwick; "
   "Henry VII granted the castle to his uncle Jasper, Duke of Bedford, on whose death in 1495 it returned to the crown, and "
   "Henry VIII restored it to the Nevills.",
   "Bu’r dref unwaith yn gaerog, a safai ei phorth gorllewinol, Porth Tudur, o hyd, â rhych ei phorthcwlis; roedd adfeilion "
   "y castell yn helaeth, o ddau gwrt, un wedi’i wneud yn ardd lysiau, gyda’r porth a rhannau o’r muriau, ac ar godiad tir "
   "uwchben Wysg ddrws bwaog pigfain, tŵr crwn uchel a rhan o dŵr pumochrog; i’r de-ddwyrain twmpath â ffos o’i amgylch, a "
   "sylfeini adeilad ar ei ben, y gorthwr mae’n debyg; dywedai traddodiad i gawr o’r enw Agros godi caer yma cyn y Goncwest, ac "
   "mae ysgolheigion gorau’r iaith Frythoneg yn cydnabod bod ‘gawr’ hefyd yn golygu tywysog, ond Normanaidd yw’r adfeilion; "
   "darostyngodd Hameline de Balun Went Uwch Coed a chodi’r castell, a’i adael i’w nai Brian, y rhoddwyd ei ddau fab yn y "
   "priordy ac a’i rhoddodd, wrth fynd i Gaersalem, i Walter o Gaerloyw; aeth i Milo a thrwy Berta i deulu Braose; yn "
   "ddiweddarach daliodd John de Hastings ef, gan gyfamodi i amddiffyn Gwent Uwch Coed ar ei gost ei hun mewn unrhyw ryfel; "
   "galwyd Syr William Beauchamp, arglwydd y Fenni, i’r senedd yn 1392 a’i wneud yn ustus De Cymru am oes, a thrwy gymynrodd gaeth aeth y castell wedyn i Richard Beauchamp, Iarll Warwick; rhoddodd Harri VII "
   "y castell i’w ewythr Siasbar, Dug Bedford, ac wedi ei farw yn 1495 aeth yn ôl i’r Goron, ac adferodd Harri VIII ef i "
   "deulu Nevill.",
   _AO + "historicaltourin00coxe")
_s("cb08-phil-aberg", "Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, the years 1644–1645 (King Charles at Abergavenny, pp. 298–299)", *_PHIL,
   "In November 1644 Colonel Progers was the King’s governor of Abergavenny, and Lord Herbert sent to him for help in the "
   "taking of Monmouth; on 1 July 1645 King Charles left Hereford with a small body and came to Abergavenny to meet the "
   "Commissioners of Array of Monmouthshire and the counties of South Wales, and on the 3rd went on to Raglan Castle.",
   "Yn Nhachwedd 1644 y Cyrnol Progers oedd llywodraethwr y Brenin yn y Fenni, ac anfonodd yr Arglwydd Herbert ato am gymorth "
   "i gipio Trefynwy; ar 1 Gorffennaf 1645 gadawodd y Brenin Siarl Henffordd gyda mintai fechan a dod i’r Fenni i gyfarfod "
   "Comisiynwyr Arfogaeth Sir Fynwy a siroedd De Cymru, ac ar y 3ydd aeth ymlaen i Gastell Rhaglan.",
   _AO + "memoirsofcivilwa01philiala")

# ---------- Dryslwyn ----------
_s("cb08-lloyd-cymerau", "Lloyd, History of Wales (1911)", "Lloyd, Hanes Cymru (1911)",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 720–721: Cymerau, 1257",
   "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
   "At the beginning of June 1257 came ‘so crushing a defeat of the English in the valley of the Towy’ that Henry III was "
   "stung into action: Stephen Bauzan set out from Carmarthen on 31 May with a considerable force to restore Rhys Fychan, and "
   "at Dinefwr found the hills around held by a still larger force under Maredudd ap Rhys and Maredudd ab Owain, who harassed "
   "them with darts and arrows all the Friday; on the Saturday Rhys Fychan went over to the Welsh side and took shelter in "
   "Dinefwr; the English retreat became a rout, and at a place called Cymerau, probably at the meeting of the Tywi and the "
   "Cothi, a general attack by the Welsh overwhelmed the expedition and its leader.",
   "Ar ddechrau Mehefin 1257 daeth ‘gorchfygiad mor llethol ar y Saeson yn nyffryn Tywi’ nes cymell Harri III i weithredu: "
   "cychwynnodd Stephen Bauzan o Gaerfyrddin ar 31 Mai gyda llu sylweddol i adfer Rhys Fychan, ac yn Ninefwr cafodd y bryniau "
   "o amgylch yn nwylo llu mwy fyth dan Faredudd ap Rhys a Maredudd ab Owain, a’u blinodd â gwaywffyn a saethau drwy’r dydd "
   "Gwener; ddydd Sadwrn trodd Rhys Fychan at ochr y Cymry a llochesu yn Ninefwr; trodd enciliad y Saeson yn ffoi, ac mewn "
   "lle o’r enw Cymerau, wrth gymer Tywi a Chothi mae’n debyg, gorchfygwyd y fyddin a’i harweinydd gan ymosodiad cyffredinol "
   "gan y Cymry.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb08-brut-1271", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, the year 1271",
   "Ed. and trans. John Williams ab Ithel (London: Longman, 1860), Rolls Series; Internet Archive",
   "Gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860), Cyfres y Rholiau; Internet Archive",
   "‘The sixth day after August, died Maredudd, son of Rhys the Hoarse, in the castle at Dryslwyn, and was buried at "
   "Whitland, in the great church, on the steps in front of the high altar’ (Welsh: ‘y bu varO Maredud ab Rys Gryc ygkastell "
   "yn y DryslOyn, ac y cladOyt yn y Ty GOynn’); three weeks later young Rhys, son of Rhys Mechyll, died in the castle of "
   "Dinefwr and was buried at Talley.",
   "‘Y chweched dydd wedi Awst y bu farw Maredudd ap Rhys Gryg yng nghastell y Dryslwyn, ac y claddwyd yn y Tŷ Gwyn, yn yr "
   "eglwys fawr ar y grisiau o flaen yr allor fawr’; dair wythnos wedyn bu farw Rhys ieuanc ap Rhys Mechyll yng nghastell "
   "Dinefwr a’i gladdu yn Nhalyllychau.",
   _AO + "brutytywysogiono00cara")


LONG["st-donats-castle"] = dict(
    en=[
        "St Donat’s Castle stands on a rocky outcrop above the Bristol Channel, on the coast of the Vale of Glamorgan, with its gardens falling in terraces to the sea.[[cite:cb08-cadw-stdonats]] Few castles in Wales have been lived in for so long. Cadw counts it an exceptionally fine medieval castle that has been lived in and built upon ever since it was first raised, and for more than four hundred years it was the home of one family, the Stradlings.[[cite:cb08-cadw-stdonats]] They were soldiers and sheriffs, but they were also patrons of the poets of Glamorgan and lovers of the old learning of Wales.[[cite:t3e-dwb-stradling-bards]] Today the castle is a college for young people from all over the world.[[cite:cb08-cadw-stdonats]]",
        "|| Stands | On the coast of the Vale of Glamorgan, 6½ miles south-west of Cowbridge[[cite:f3c-lewis-stdonats]]",
        "|| First stone castle | Late 1100s, by the de Haweys family[[cite:cb08-cadw-stdonats]]",
        "|| Home of | The Stradlings, from 1298 to 1738[[cite:cb08-cadw-stdonats]]",
        "|| Listed | Grade I[[cite:cb08-cadw-stdonats]]",
        "|| Today | The United World College of the Atlantic, since 1962[[cite:cb08-cadw-stdonats]]",
        "## The Church in the Dell",
        "The castle and its church belong together. The church of St Donat lies close beneath the castle walls, in a deep, sheltered dell full of fine old trees that runs down towards the sea.[[cite:f3c-lewis-stdonats]] In the churchyard stands a cross of elaborate design and workmanship. Not far away, in the nineteenth century, a great cave could be reached at low water, and parties came in summer to see the rocks and dine on the shore.[[cite:f3c-lewis-stdonats]] The old village once stood at the castle gate and around the church, but in the nineteenth century it was moved away, so that the castle now stands almost alone above the water.[[cite:cb08-cadw-stdonats]]",
        "## The Norman Lords of Glamorgan",
        "The castle was born of the Norman conquest of Glamorgan. Samuel Lewis, writing in 1849, counted it among the twelve fortresses raised by the Norman knights who came with Robert Fitzhamon, and he wrote that Fitzhamon gave the lordship of St Donat’s to Sir William le Esterling, or Stradling.[[cite:cb08-lewis-stdonats]] That was the family’s own story. Sir Edward Stradling, the scholar of St Donat’s, wrote an account of the Norman conquest of Glamorgan between 1561 and 1571, and David Powel printed it in his Historie of Cambria in 1584.[[cite:t3e-dwb-stradling-bards]]",
        "The records tell the story a little differently. Cadw’s study of the castle shows that the first stone castle was built in the late twelfth century by the de Haweys, or de Halweia, family, and that it probably took the place of a timber castle raised soon after the Normans came. That first castle was a rectangular keep that served as a gatehouse too, with a many-sided curtain wall around it.[[cite:cb08-cadw-stdonats]] The base of that keep and part of its inner faces still stand inside what is now the Mansell Tower, and some of the old curtain is built into the ring of buildings round the inner courtyard.[[cite:cb08-cadw-stdonats]] The historian G. T. Clark, writing in 1884, doubted that the Haweys had a castle here at all and thought the castle in its present form very late; the newer study has shown how old its heart really is.[[cite:cb08-clark-glam,cb08-cadw-stdonats]]",
        "## The Stradlings Come to St Donat’s",
        "In 1298 Peter de Stradling married Joan, daughter of Thomas de Halweia of St Donat’s, and so the castle came to the Stradlings.[[cite:cb08-cadw-stdonats]] Much of the castle that stands today is thought to date from about 1300 and to be Peter’s work. From that marriage the family held St Donat’s for four hundred and forty years, and in all that time almost every new building there was theirs.[[cite:cb08-cadw-stdonats]]",
        "In the early fourteenth century they ringed the old castle with a second wall. The Outer Curtain was built with an Outer Gatehouse and a North Tower, so that St Donat’s became a castle of two rings, one inside the other, with a dry ditch on the north and east and a steep slope on the west.[[cite:cb08-cadw-stdonats]] The way in still crosses a stone bridge over that ditch to the outer gate, where a portcullis hangs in the arch and a coat of arms is set below the murder hole.[[cite:cb08-cadw-stdonats]]",
        "## Stone From the Shore",
        "The castle is built of local limestone rubble, with dressings of Sutton stone and sandstone, matched with great care through all its different periods of building.[[cite:cb08-cadw-stdonats]] Its plan is still the plan of the medieval castle: an outer and an inner curtain wall, an outer gatehouse and an inner gatehouse with the Mansell Tower, and the main rooms and the hall set round the inner courtyard.[[cite:cb08-cadw-stdonats]] The outer wall runs in straight lengths that meet at wide angles, with battlements, a corbel table and narrow loops. Over the outer gate a tall corbelled lookout rises on one side and a smaller turret on the other.[[cite:cb08-cadw-stdonats]]",
        "## A House of the Poets",
        "In the later fifteenth century the Stradlings grew in wealth and standing, and they became more prominent in Welsh life. They won a place among the patrons of the poets of Glamorgan, and the poet Lewys Morgannwg counted himself the household bard of Sir Edward Stradling, who died in 1535.[[cite:t3e-dwb-stradling-bards]] A house that kept a bard was a house where the old praise poetry of Wales was heard at the table and remembered.",
        "The new wealth was spent on the castle too. In the late fifteenth century the family built new rooms round the inner court: the north-east and south-east blocks, the Gibbet Tower and the Stradling Hall. The work went on between 1500 and 1525 with the West Range and the North Range of apartments.[[cite:cb08-cadw-stdonats]] The fortress on the cliff was turning into a great house.",
        "Sir Thomas Stradling was knighted in 1549. He was muster-master to the queen’s army and a commissioner for the Marches, and he built the chapel of St Mary beside the parish church, where his family would be laid to rest.[[cite:cb08-strad-intro]] In his will he did not forget his neighbours: he left milch cows and steers to poor people of Llantwit and the parishes around it.[[cite:cb08-strad-intro]]",
        "## Sir Edward Stradling, Scholar of St Donat’s",
        "His son, Sir Edward Stradling, was the greatest of the line. He was educated at Oxford, travelled, spent some time in Rome, and was knighted in 1575.[[cite:cb08-strad-intro]] Anthony Wood wrote that no man of his time went beyond him in great works for the public good, ‘but, above all, he is to be remembered for his singular knowledge in the British language and antiquities’.[[cite:cb08-strad-intro]]",
        "He built sea walls and a harbour at Aberthaw, and he helped the herald-bard Lewys Dwnn in his work on the families of Wales.[[cite:t3e-dwb-stradling-bards]] At home he laid out gardens and buildings across the estate. The terraces south of the castle, the Watchtower in the park and the Cavalry Barracks are his, and inside the castle he put in a Long Gallery on the first floor across the west end of the Stradling Hall.[[cite:cb08-cadw-stdonats]] Samuel Lewis saw the tall square watchtower in the park in 1849 and thought it a lofty and picturesque thing.[[cite:f3c-lewis-stdonats]]",
        "His greatest gift to Wales was a book. Siôn Dafydd Rhys, a doctor from Anglesey who had studied at Siena, wrote a grammar of Cymraeg in Latin, to make the language and the craft of the bards known beyond Wales, and Sir Edward paid for it to be printed in 1592.[[cite:tu-sdr-dwb]] In its pages Siôn Dafydd Rhys praised the great sums Sir Edward had spent at St Donat’s on the sea wall and his other works.[[cite:cb08-strad-intro]]",
        "-> person-sion-dafydd-rhys.html | Siôn Dafydd Rhys, whose grammar Sir Edward printed",
        "Sir Edward died on 15 May 1609, in his eightieth year, and was buried the next day in the chapel of St Mary that his father had built. He left his library of books and writings to his cousin Sir John Stradling, all except fifty copies of the grammar of Siôn Dafydd Rhys, and he asked to be carried to his grave ‘without pomp or great preparation’.[[cite:cb08-strad-intro]] His widow, Dame Agnes, set up a fine monument to him in the church in 1610.[[cite:cb08-strad-intro]] Lewis saw the Stradling monuments in their small chapel in 1849, with paintings of the fifteenth century in memory of members of the family.[[cite:f3c-lewis-stdonats]]",
        "## Sir John, Poet and Baronet",
        "Sir John Stradling, who came after him, was a scholar too. He was a friend of the antiquary William Camden, and in 1607 he published a book of Latin epigrams, most of them written to his kin and friends in Glamorgan.[[cite:cb08-strad-intro]] He was made a baronet in 1611 and elected knight of the shire for Glamorgan in 1625.[[cite:cb08-strad-intro]] He founded the grammar school at Cowbridge that Sir Edward had planned, and when he died in 1637 he was buried at St Donat’s.[[cite:t3e-dwb-stradling-bards]]",
        "## For the King",
        "When the Civil War came, the Stradlings stood for King Charles. Sir Edward Stradling, Sir John’s son, was member of parliament for Glamorgan in 1640, and in 1642 he led a regiment of foot at Edgehill, with his brother Thomas as one of his officers. He was taken prisoner, died at Oxford in 1644 and was buried in the chapel of Jesus College.[[cite:f3c-dwb-stradling]]",
        "His wife, Lady Mary, a daughter of Sir Thomas Mansel of Margam, kept the castle going through the war. Her letters from St Donat’s survive. In October 1642 she thanked her sister for muskets, and in November 1645 she sent six muskets and some match, and wrote that she still had to buy mutton, beef, bread corn and oats for her great household.[[cite:cb08-strad-intro]]",
        "St Donat’s gave shelter too. When Cardiff Castle was given up, Archbishop James Ussher came to St Donat’s and stayed nearly a year, leaving in 1646. In the castle library, it was said, he made many choice collections of British and Welsh antiquities.[[cite:cb08-strad-intro,f3c-dwb-stradling]]",
        "Two of the brothers, John and Thomas, took a leading part in the Glamorgan risings of 1647 and 1648. John was taken prisoner at the battle of St Fagans and died in Windsor Castle.[[cite:f3c-dwb-stradling,b3i-stradling-dwb]] After the war the family paid heavy fines for standing by the king, and the cost held them back for the rest of the century.[[cite:cb08-cadw-stdonats]]",
        "-> place-st-fagans-castle.html | St Fagans Castle and the battle of 1648",
        "-> battle-st-fagans.html | The battle of St Fagans, 1648",
        "## The Last of the Stradlings",
        "The family recovered. Another Sir Edward Stradling, born about 1672, sat in parliament for Cardiff and was sheriff of Glamorgan in 1709 and 1710. When his eldest son Edward was born in 1699, Hopkin the Weaver made englynion for him, and when that son died in 1726, Llywelyn ab Ifan wrote his elegy.[[cite:f3c-dwb-stradling]] The Stradlings were still a house the poets sang for.",
        "Then the line came to an end. The heir, Sir Thomas Stradling, died at Montpellier in France on 27 September 1738, and the title died with him.[[cite:f3c-dwb-stradling]] Lewis saw his monument in the church, a white marble sarcophagus to the last of the name, who died abroad.[[cite:f3c-lewis-stdonats]] The estates were fought over in the courts for many years and then divided in three, and towards the end of the eighteenth century the fine library of St Donat’s was sold and many of its treasures were lost.[[cite:f3c-dwb-stradling]]",
        "The castle passed to Mr Fontaine Tyrwhitt and then to his grand-nephew, Thomas Tyrwhitt Drake.[[cite:cb08-lewis-stdonats]] It was let to tenants, and by 1803 only part of it was fit to live in.[[cite:cb08-cadw-stdonats]] Even so, Lewis could write in 1849 of a great pile round a spacious square court, with the arms of the Stradlings over its gate, part of it still lived in, and its gardens on terraces stepping down to the shore.[[cite:f3c-lewis-stdonats]]",
        "## Saved and Restored",
        "In 1862 Dr John Nicholl-Carne bought the castle for £5,000 and began to restore it. Morgan Stuart Williams, a coal owner of Aberpergwm, carried the work on far more strongly while he owned it, from 1901 to 1909.[[cite:cb08-cadw-stdonats]] He had plans drawn by George Lambert and designs from the architects Bodley and Garner, and he gave the old castle repairs and home comforts such as central heating and bathrooms. In his time Sir Thomas Garner rebuilt the Lady Anne Tower to three storeys.[[cite:cb08-cadw-stdonats]] Wealth won from the coal of Wales was put back into one of its oldest homes.",
        "## Hearst at St Donat’s",
        "Those comforts drew two Americans. Richard Pennoyer bought the castle in 1922 and did little to it, and then in 1925 the newspaper owner William Randolph Hearst bought it.[[cite:cb08-cadw-stdonats]] Hearst spent at least £250,000 on St Donat’s. His designer, Sir Charles Allom, brought in whole parts of medieval and Renaissance buildings, from Britain and from France, and fitted them into the castle.[[cite:cb08-cadw-stdonats]]",
        "Hearst built two new halls between the inner and outer walls, the Dining Hall, with a magnificent ceiling, and the Bradenstoke Hall. Four windows of the fourteenth century were brought to the Bradenstoke Hall in 1929 from the abbot’s lodging of Bradenstoke Priory in Wiltshire.[[cite:cb08-cadw-stdonats]] He raised the Lady Anne Tower by another storey, and inside the West Range he set panelling and fittings from old houses of England and France.[[cite:cb08-cadw-stdonats]] For all that, Hearst stayed at St Donat’s for only about four months in all. The work stopped when his money ran out in 1937.[[cite:cb08-cadw-stdonats]]",
        "## A College for the World",
        "The castle then stood for sale for many years, still owned by Hearst’s National Magazine Company, until it was bought in 1960 for £65,000. In 1962 it became the United World College of the Atlantic, and it is a college still.[[cite:cb08-cadw-stdonats]] Cadw lists it at Grade I, as an exceptionally fine medieval castle that has been lived in and added to ever since it was first built.[[cite:cb08-cadw-stdonats]]",
        "So the story of St Donat’s runs without a break from the Norman lords to the students who live there now. The walls of the de Haweys still stand inside the Mansell Tower, and the Stradlings’ halls still frame the inner court.[[cite:cb08-cadw-stdonats]] Below, in the church in the dell, lie the family who kept the poets of Glamorgan and paid to print a grammar of Cymraeg.[[cite:f3c-lewis-stdonats,cb08-strad-intro]]",
        "## More to Read",
        "-> town-st-donats.html | The village of St Donat’s",
        "-> town-llantwit-major.html | Llantwit Major, close by",
        "-> place-ogmore-castle.html | Ogmore Castle, another castle of the Vale",
        "-> place-coity-castle.html | Coity Castle",
    ],
    cy=[
        "Saif Castell Sain Dunwyd ar frigiad creigiog uwchben Môr Hafren, ar arfordir Bro Morgannwg, a’i erddi’n disgyn yn derasau at y môr.[[cite:cb08-cadw-stdonats]] Ychydig o gestyll yng Nghymru y bu pobl yn byw ynddynt cyhyd. Mae Cadw’n ei gyfrif yn gastell canoloesol eithriadol o gain y bu pobl yn byw ynddo ac yn adeiladu arno byth ers ei godi gyntaf, ac am fwy na phedwar can mlynedd bu’n gartref i un teulu, y Stradlingiaid.[[cite:cb08-cadw-stdonats]] Milwyr a siryfion oeddent, ond roeddent hefyd yn noddwyr beirdd Morgannwg ac yn caru hen ddysg Cymru.[[cite:t3e-dwb-stradling-bards]] Heddiw mae’r castell yn goleg i bobl ifanc o bob cwr o’r byd.[[cite:cb08-cadw-stdonats]]",
        "|| Saif | Ar arfordir Bro Morgannwg, 6½ milltir i’r de-orllewin o’r Bont-faen[[cite:f3c-lewis-stdonats]]",
        "|| Castell carreg cyntaf | Diwedd y 1100au, gan deulu de Haweys[[cite:cb08-cadw-stdonats]]",
        "|| Cartref | Y Stradlingiaid, o 1298 hyd 1738[[cite:cb08-cadw-stdonats]]",
        "|| Rhestredig | Gradd I[[cite:cb08-cadw-stdonats]]",
        "|| Heddiw | Coleg Unedig y Byd yr Iwerydd, ers 1962[[cite:cb08-cadw-stdonats]]",
        "## Yr eglwys yn y pant",
        "Mae’r castell a’i eglwys yn perthyn i’w gilydd. Gorwedd eglwys Sain Dunwyd yn agos dan furiau’r castell, mewn pant dwfn, cysgodol yn llawn hen goed braf sy’n rhedeg i lawr at y môr.[[cite:f3c-lewis-stdonats]] Yn y fynwent saif croes o gynllun a chrefftwaith cywrain. Heb fod ymhell, yn y bedwaredd ganrif ar bymtheg, gellid cyrraedd ogof fawr pan oedd y llanw allan, a deuai partïon yn yr haf i weld y creigiau a chiniawa ar y traeth.[[cite:f3c-lewis-stdonats]] Safai’r hen bentref unwaith wrth borth y castell ac o amgylch yr eglwys, ond yn y bedwaredd ganrif ar bymtheg fe’i symudwyd, fel bod y castell bellach yn sefyll bron ar ei ben ei hun uwchben y dŵr.[[cite:cb08-cadw-stdonats]]",
        "## Arglwyddi Normanaidd Morgannwg",
        "Ganed y castell o oresgyniad Normanaidd Morgannwg. Cyfrifodd Samuel Lewis, yn ysgrifennu yn 1849, ef ymhlith y deuddeg amddiffynfa a godwyd gan y marchogion Normanaidd a ddaeth gyda Robert Fitzhamon, ac ysgrifennodd i Fitzhamon roi arglwyddiaeth Sain Dunwyd i Syr William le Esterling, neu Stradling.[[cite:cb08-lewis-stdonats]] Dyna stori’r teulu ei hun. Ysgrifennodd Syr Edward Stradling, ysgolhaig Sain Dunwyd, hanes goresgyniad Normanaidd Morgannwg rhwng 1561 a 1571, a’i argraffodd David Powel yn ei Historie of Cambria yn 1584.[[cite:t3e-dwb-stradling-bards]]",
        "Mae’r cofnodion yn adrodd y stori ychydig yn wahanol. Dengys astudiaeth Cadw o’r castell mai teulu de Haweys, neu de Halweia, a gododd y castell carreg cyntaf yn niwedd y ddeuddegfed ganrif, ac mai’n debyg iddo ddisodli castell pren a godwyd yn fuan wedi dyfodiad y Normaniaid. Gorthwr petryal oedd y castell cyntaf hwnnw a wasanaethai’n borthdy hefyd, gyda llenfur amlochrog o’i amgylch.[[cite:cb08-cadw-stdonats]] Mae gwaelod y gorthwr hwnnw a rhan o’i wynebau mewnol yn sefyll o hyd o fewn yr hyn sydd bellach yn Dŵr Mansell, ac mae rhan o’r hen lenfur wedi’i chodi i mewn i’r cylch o adeiladau o amgylch y cwrt mewnol.[[cite:cb08-cadw-stdonats]] Amheuai’r hanesydd G. T. Clark, yn ysgrifennu yn 1884, a oedd gan y Haweys gastell yma o gwbl, a thybiai fod y castell yn ei ffurf bresennol yn ddiweddar iawn; mae’r astudiaeth newydd wedi dangos mor hen yw ei galon mewn gwirionedd.[[cite:cb08-clark-glam,cb08-cadw-stdonats]]",
        "## Y Stradlingiaid yn dod i Sain Dunwyd",
        "Yn 1298 priododd Peter de Stradling â Joan, merch Thomas de Halweia o Sain Dunwyd, ac felly y daeth y castell i’r Stradlingiaid.[[cite:cb08-cadw-stdonats]] Credir bod llawer o’r castell sy’n sefyll heddiw yn dyddio o tua 1300 ac mai gwaith Peter ydyw. O’r briodas honno daliodd y teulu Sain Dunwyd am bedwar cant a deugain o flynyddoedd, a thrwy’r holl amser hwnnw bron pob adeilad newydd yno oedd eu gwaith hwy.[[cite:cb08-cadw-stdonats]]",
        "Yn gynnar yn y bedwaredd ganrif ar ddeg amgylchynwyd yr hen gastell ganddynt ag ail fur. Codwyd y Llenfur Allanol gyda Phorthdy Allanol a Thŵr Gogleddol, fel bod Sain Dunwyd yn gastell o ddau gylch, un y tu mewn i’r llall, gyda ffos sych ar y gogledd a’r dwyrain a llethr serth ar y gorllewin.[[cite:cb08-cadw-stdonats]] Mae’r ffordd i mewn yn dal i groesi pont garreg dros y ffos honno at y porth allanol, lle mae porthcwlis yn hongian yn y bwa ac arfbais wedi’i gosod dan y twll llofruddio.[[cite:cb08-cadw-stdonats]]",
        "## Carreg o’r glannau",
        "Codwyd y castell o rwbel calchfaen lleol, gyda cherrig nadd o garreg Sutton a thywodfaen, wedi’u cydweddu’n ofalus iawn drwy ei holl gyfnodau adeiladu gwahanol.[[cite:cb08-cadw-stdonats]] Cynllun y castell canoloesol yw ei gynllun o hyd: llenfur allanol a llenfur mewnol, porthdy allanol a phorthdy mewnol gyda Thŵr Mansell, a’r prif ystafelloedd a’r neuadd o amgylch y cwrt mewnol.[[cite:cb08-cadw-stdonats]] Mae’r mur allanol yn rhedeg mewn darnau syth sy’n cyfarfod ar onglau llydan, gyda bylchfuriau, rhes o gorbelau a saethdyllau cul. Uwchben y porth allanol cyfyd gwylfa dal ar gorbelau ar un ochr a thyred llai ar y llall.[[cite:cb08-cadw-stdonats]]",
        "## Tŷ’r beirdd",
        "Yn niwedd y bymthegfed ganrif tyfodd y Stradlingiaid mewn cyfoeth a bri, a daethant yn amlycach ym mywyd Cymru. Enillasant le ymhlith noddwyr beirdd Morgannwg, a chyfrifai’r bardd Lewys Morgannwg ei hun yn fardd teulu i Syr Edward Stradling, a fu farw yn 1535.[[cite:t3e-dwb-stradling-bards]] Roedd tŷ a gadwai fardd yn dŷ lle clywid hen ganu mawl Cymru wrth y bwrdd a lle câi ei gofio.",
        "Gwariwyd y cyfoeth newydd ar y castell hefyd. Yn niwedd y bymthegfed ganrif cododd y teulu ystafelloedd newydd o amgylch y cwrt mewnol: y blociau gogledd-ddwyreiniol a de-ddwyreiniol, Tŵr y Crocbren a Neuadd Stradling. Aeth y gwaith yn ei flaen rhwng 1500 a 1525 gyda’r Rhes Orllewinol a Rhes Ogleddol yr ystafelloedd.[[cite:cb08-cadw-stdonats]] Roedd yr amddiffynfa ar y clogwyn yn troi’n blasty mawr.",
        "Urddwyd Syr Thomas Stradling yn farchog yn 1549. Roedd yn feistr mwstro byddin y frenhines ac yn gomisiynydd y Mers, a chododd gapel y Santes Fair wrth eglwys y plwyf, lle y gosodid ei deulu i orffwys.[[cite:cb08-strad-intro]] Yn ei ewyllys nid anghofiodd ei gymdogion: gadawodd wartheg godro a bustych i dlodion Llanilltud a’r plwyfi o’i chwmpas.[[cite:cb08-strad-intro]]",
        "## Syr Edward Stradling, ysgolhaig Sain Dunwyd",
        "Ei fab, Syr Edward Stradling, oedd y mwyaf o’r llinach. Fe’i haddysgwyd yn Rhydychen, teithiodd, treuliodd amser yn Rhufain, ac fe’i hurddwyd yn farchog yn 1575.[[cite:cb08-strad-intro]] Ysgrifennodd Anthony Wood na ragorai neb yn ei oes arno mewn gweithiau mawr er lles y cyhoedd, ‘ond, yn anad dim, dylid ei gofio am ei wybodaeth hynod o’r iaith a’r hynafiaethau Brytanaidd’.[[cite:cb08-strad-intro]]",
        "Cododd forgloddiau a harbwr yn Aberddawan, a helpodd yr herodr-fardd Lewys Dwnn yn ei waith ar deuluoedd Cymru.[[cite:t3e-dwb-stradling-bards]] Gartref gosododd erddi ac adeiladau ar draws yr ystad. Ei waith ef yw’r terasau i’r de o’r castell, y Tŵr Gwylio yn y parc a Barics y Marchoglu, ac y tu mewn i’r castell gosododd Oriel Hir ar y llawr cyntaf ar draws pen gorllewinol Neuadd Stradling.[[cite:cb08-cadw-stdonats]] Gwelodd Samuel Lewis y tŵr gwylio sgwâr, tal yn y parc yn 1849 a’i gael yn beth uchel a darluniadwy.[[cite:f3c-lewis-stdonats]]",
        "Llyfr oedd ei rodd fwyaf i Gymru. Ysgrifennodd Siôn Dafydd Rhys, meddyg o Fôn a fu’n astudio yn Siena, ramadeg y Gymraeg yn Lladin, i wneud yr iaith a chrefft y beirdd yn hysbys y tu hwnt i Gymru, a thalodd Syr Edward am ei argraffu yn 1592.[[cite:tu-sdr-dwb]] Yn ei dudalennau canmolodd Siôn Dafydd Rhys y symiau mawr a wariodd Syr Edward yn Sain Dunwyd ar y morglawdd a’i weithiau eraill.[[cite:cb08-strad-intro]]",
        "-> person-sion-dafydd-rhys.html | Siôn Dafydd Rhys, yr argraffodd Syr Edward ei ramadeg",
        "Bu farw Syr Edward ar 15 Mai 1609, yn ei bedwar ugeinfed flwyddyn, a’i gladdu drannoeth yng nghapel y Santes Fair a godwyd gan ei dad. Gadawodd ei lyfrgell o lyfrau ac ysgrifau i’w gefnder Syr John Stradling, y cyfan ond hanner cant o gopïau o ramadeg Siôn Dafydd Rhys, a gofynnodd am gael ei gludo i’w fedd ‘heb rwysg na pharatoi mawr’.[[cite:cb08-strad-intro]] Cododd ei weddw, y Fonesig Agnes, gofeb hardd iddo yn yr eglwys yn 1610.[[cite:cb08-strad-intro]] Gwelodd Lewis gofebau’r Stradlingiaid yn eu capel bach yn 1849, gyda lluniau o’r bymthegfed ganrif er cof am aelodau’r teulu.[[cite:f3c-lewis-stdonats]]",
        "## Syr John, bardd a barwnig",
        "Roedd Syr John Stradling, a ddaeth ar ei ôl, yn ysgolhaig hefyd. Roedd yn gyfaill i’r hynafiaethydd William Camden, ac yn 1607 cyhoeddodd lyfr o epigramau Lladin, y rhan fwyaf wedi’u hysgrifennu i’w deulu a’i gyfeillion ym Morgannwg.[[cite:cb08-strad-intro]] Fe’i gwnaed yn farwnig yn 1611 a’i ethol yn farchog y sir dros Forgannwg yn 1625.[[cite:cb08-strad-intro]] Sefydlodd yr ysgol ramadeg yn y Bont-faen a gynlluniwyd gan Syr Edward, a phan fu farw yn 1637 fe’i claddwyd yn Sain Dunwyd.[[cite:t3e-dwb-stradling-bards]]",
        "## Dros y Brenin",
        "Pan ddaeth y Rhyfel Cartref, safodd y Stradlingiaid gyda’r Brenin Siarl. Roedd Syr Edward Stradling, mab Syr John, yn aelod seneddol dros Forgannwg yn 1640, ac yn 1642 arweiniodd gatrawd o draedfilwyr yn Edgehill, gyda’i frawd Thomas yn un o’i swyddogion. Fe’i daliwyd yn garcharor, bu farw yn Rhydychen yn 1644 a’i gladdu yng nghapel Coleg Iesu.[[cite:f3c-dwb-stradling]]",
        "Cadwodd ei wraig, y Fonesig Mary, merch Syr Thomas Mansel o Fargam, y castell i fynd drwy’r rhyfel. Mae ei llythyrau o Sain Dunwyd ar gael o hyd. Yn Hydref 1642 diolchodd i’w chwaer am fysgedau, ac yn Nhachwedd 1645 anfonodd chwe mwsged a pheth matsien, ac ysgrifennodd fod rhaid iddi brynu cig dafad, cig eidion, ŷd bara a cheirch o hyd i’w thylwyth mawr.[[cite:cb08-strad-intro]]",
        "Rhoddodd Sain Dunwyd loches hefyd. Pan ildiwyd Castell Caerdydd, daeth yr Archesgob James Ussher i Sain Dunwyd ac aros bron i flwyddyn, gan adael yn 1646. Yn llyfrgell y castell, meddid, gwnaeth lawer o gasgliadau dethol o hynafiaethau Brytanaidd a Chymreig.[[cite:cb08-strad-intro,f3c-dwb-stradling]]",
        "Cymerodd dau o’r brodyr, John a Thomas, ran flaenllaw yng ngwrthryfeloedd Morgannwg yn 1647 a 1648. Daliwyd John yn garcharor ym mrwydr Sain Ffagan a bu farw yng Nghastell Windsor.[[cite:f3c-dwb-stradling,b3i-stradling-dwb]] Wedi’r rhyfel talodd y teulu ddirwyon trymion am sefyll gyda’r brenin, a daliodd y gost hwy yn ôl am weddill y ganrif.[[cite:cb08-cadw-stdonats]]",
        "-> place-st-fagans-castle.html | Castell Sain Ffagan a brwydr 1648",
        "-> battle-st-fagans.html | Brwydr Sain Ffagan, 1648",
        "## Yr olaf o’r Stradlingiaid",
        "Daeth y teulu ato’i hun. Eisteddodd Syr Edward Stradling arall, a aned tua 1672, yn y senedd dros Gaerdydd a bu’n siryf Morgannwg yn 1709 a 1710. Pan aned ei fab hynaf Edward yn 1699, canodd Hopkin y Gwehydd englynion iddo, a phan fu farw’r mab hwnnw yn 1726, ysgrifennodd Llywelyn ab Ifan ei farwnad.[[cite:f3c-dwb-stradling]] Roedd y Stradlingiaid yn dal yn dŷ y canai’r beirdd iddo.",
        "Yna daeth y llinach i ben. Bu farw’r etifedd, Syr Thomas Stradling, yn Montpellier yn Ffrainc ar 27 Medi 1738, a bu farw’r teitl gydag ef.[[cite:f3c-dwb-stradling]] Gwelodd Lewis ei gofeb yn yr eglwys, sarcoffagws o farmor gwyn i’r olaf o’r enw, a fu farw dramor.[[cite:f3c-lewis-stdonats]] Bu ymrafael am yr ystadau yn y llysoedd am flynyddoedd lawer cyn eu rhannu’n dair, a thua diwedd y ddeunawfed ganrif gwerthwyd llyfrgell gain Sain Dunwyd a chollwyd llawer o’i thrysorau.[[cite:f3c-dwb-stradling]]",
        "Aeth y castell i Mr Fontaine Tyrwhitt ac yna i’w or-nai, Thomas Tyrwhitt Drake.[[cite:cb08-lewis-stdonats]] Fe’i gosodwyd i denantiaid, ac erbyn 1803 dim ond rhan ohono oedd yn addas i fyw ynddi.[[cite:cb08-cadw-stdonats]] Er hynny, gallai Lewis ysgrifennu yn 1849 am adeilad mawr o amgylch cwrt sgwâr eang, gydag arfau’r Stradlingiaid uwchben ei borth, rhan ohono’n dal yn gyfannedd, a’i erddi’n derasau’n camu i lawr at y traeth.[[cite:f3c-lewis-stdonats]]",
        "## Ei achub a’i adfer",
        "Yn 1862 prynodd Dr John Nicholl-Carne y castell am £5,000 a dechrau ei adfer. Aeth Morgan Stuart Williams, perchennog glo o Aberpergwm, â’r gwaith ymlaen yn llawer cryfach tra bu’n berchen arno, o 1901 hyd 1909.[[cite:cb08-cadw-stdonats]] Cafodd gynlluniau gan George Lambert a chynlluniau gan y penseiri Bodley a Garner, a rhoddodd i’r hen gastell atgyweiriadau a chysuron cartref fel gwres canolog ac ystafelloedd ymolchi. Yn ei amser ef ailgododd Syr Thomas Garner Dŵr y Fonesig Anne yn dri llawr.[[cite:cb08-cadw-stdonats]] Rhoddwyd cyfoeth a enillwyd o lo Cymru yn ôl i un o’i chartrefi hynaf.",
        "## Hearst yn Sain Dunwyd",
        "Denodd y cysuron hynny ddau Americanwr. Prynodd Richard Pennoyer y castell yn 1922 a gwneud fawr ddim iddo, ac yna yn 1925 fe’i prynwyd gan berchennog y papurau newydd William Randolph Hearst.[[cite:cb08-cadw-stdonats]] Gwariodd Hearst o leiaf £250,000 ar Sain Dunwyd. Daeth ei gynllunydd, Syr Charles Allom, â rhannau cyfan o adeiladau canoloesol a Dadeni, o Brydain ac o Ffrainc, a’u gosod yn y castell.[[cite:cb08-cadw-stdonats]]",
        "Cododd Hearst ddwy neuadd newydd rhwng y muriau mewnol ac allanol, y Neuadd Fwyta, gyda nenfwd godidog, a Neuadd Bradenstoke. Daethpwyd â phedair ffenestr o’r bedwaredd ganrif ar ddeg i Neuadd Bradenstoke yn 1929 o lety’r abad ym Mhriordy Bradenstoke yn Wiltshire.[[cite:cb08-cadw-stdonats]] Cododd Dŵr y Fonesig Anne lawr arall, ac yn y Rhes Orllewinol gosododd baneli a dodrefn o hen dai Lloegr a Ffrainc.[[cite:cb08-cadw-stdonats]] Er hyn oll, dim ond tua phedwar mis i gyd y bu Hearst yn aros yn Sain Dunwyd. Daeth y gwaith i ben pan ddarfu ei arian yn 1937.[[cite:cb08-cadw-stdonats]]",
        "## Coleg i’r byd",
        "Bu’r castell ar werth wedyn am flynyddoedd lawer, yn dal yn eiddo i National Magazine Company Hearst, nes ei brynu yn 1960 am £65,000. Yn 1962 aeth yn Goleg Unedig y Byd yr Iwerydd, ac yn goleg y mae o hyd.[[cite:cb08-cadw-stdonats]] Mae Cadw yn ei restru yn Radd I, fel castell canoloesol eithriadol o gain y bu pobl yn byw ynddo ac yn ychwanegu ato byth ers ei godi gyntaf.[[cite:cb08-cadw-stdonats]]",
        "Felly mae stori Sain Dunwyd yn rhedeg yn ddi-dor o’r arglwyddi Normanaidd at y myfyrwyr sy’n byw yno heddiw. Mae muriau’r de Haweys yn dal i sefyll o fewn Tŵr Mansell, ac mae neuaddau’r Stradlingiaid yn dal i amgylchynu’r cwrt mewnol.[[cite:cb08-cadw-stdonats]] Islaw, yn yr eglwys yn y pant, gorwedd y teulu a gadwai feirdd Morgannwg ac a dalodd i argraffu gramadeg y Gymraeg.[[cite:f3c-lewis-stdonats,cb08-strad-intro]]",
        "## Rhagor i’w ddarllen",
        "-> town-st-donats.html | Pentref Sain Dunwyd",
        "-> town-llantwit-major.html | Llanilltud Fawr, gerllaw",
        "-> place-ogmore-castle.html | Castell Ogwr, castell arall yn y Fro",
        "-> place-coity-castle.html | Castell Coety",
    ])


LONG["st-fagans-castle"] = dict(
    en=[
        "St Fagans Castle stands on a rise above the river Ely, four miles west of Cardiff, in the middle of the village whose church gave it its name.[[cite:t3c-lewis-stfagans,lm-cadw-stfagans]] It is called a castle because it was built on the ruins of a Norman castle, but what stands today is a fine Elizabethan house of three storeys, built in the shape of the letter E.[[cite:g74-mw-sfcastle,cb08-cadw-stfagans]] Cadw lists it at Grade I, and it is counted among the finest Elizabethan manor houses in Wales.[[cite:g74-cadw-sfcastle,g08-museum-stfagans]] Its story runs from the Norman knights of Glamorgan, through the greatest battle ever fought in Wales, to the day it was given to the nation to be the heart of a museum of the life of the Welsh people.[[cite:g27-huk-stfagans,lp-stfagans-coflein]]",
        "|| Stands | In St Fagans village, 4 miles west-north-west of Cardiff[[cite:t3c-lewis-stfagans]]",
        "|| First castle | A Norman motte and bailey raised by Robert le Sore in the 1100s[[cite:g74-mw-sfcastle]]",
        "|| Present house | Built about 1580–86, probably by John Gibbon[[cite:g74-cadw-sfcastle]]",
        "|| Listed | Grade I; its gardens registered Grade I[[cite:g74-cadw-sfcastle,g74-cadw-sfgarden]]",
        "|| Given to the nation | 1946; open to all since 1 July 1948[[cite:g74-cadw-sfcastle]]",
        "## The Saint of the Village",
        "The place takes its name from Ffagan, the saint of its church. He is remembered with Dyfan as one of two teachers said to have been sent to Britain in the later second century, and Geoffrey of Monmouth wrote that they purged away the paganism of well-nigh the whole island.[[cite:lm-lbs-ffagan]] The Iolo manuscripts call him a man of Italy who came to Wales as a bishop and had his church at Llansantffagan.[[cite:lm-lbs-ffagan]] Samuel Lewis wrote in 1849 that, by tradition, Ffagan came to Britain about the year 180 and founded the church here, which was held to be one of the earliest Christian foundations in the island.[[cite:t3c-lewis-stfagans]]",
        "The church of St Mary that stands in the village today, opposite the castle, has clear twelfth-century beginnings. Its first rector is recorded in 1301, and it was greatly enriched in the early fourteenth century.[[cite:lm-cadw-stfagans]] Castle and church have stood side by side in this village for some nine hundred years.",
        "## Robert le Sore and the Norman Castle",
        "After the Normans took the lowlands of Glamorgan, castles rose all across the country west of Cardiff. The historian G. T. Clark, listing the castles near Cardiff, gave St Fagans as the seat of the Le Sore family.[[cite:cb08-clark-glam]] Robert le Sore raised a castle of motte and bailey here in the 1100s, an earth mound and an enclosed yard defended with timber, and in the 1300s it was rebuilt in stone.[[cite:g74-mw-sfcastle]]",
        "Something of that medieval castle still stands. Its curtain wall rings the house on the west, and when the later families built new rooms they built them between the medieval castle wall and the Tudor house.[[cite:cb08-cadw-stfagans]] Visitors still enter the forecourt through an arch in the curtain wall of the medieval castle.[[cite:g74-cadw-sfgarden]]",
        "## Dr Gibbon’s House",
        "In the age of Elizabeth I the old castle was given a new life. The main house was probably built by John Gibbon in about 1580 to 1586.[[cite:g74-cadw-sfcastle]] Gibbon was a local lawyer, and he built in the shape of an E, as was the fashion under the queen.[[cite:g74-mw-sfcastle]] The house is of three storeys with gables, faced in whitewashed roughcast over rubble stone, with stone-mullioned windows and a two-storey porch in the middle of its east front.[[cite:cb08-cadw-stfagans]]",
        "Inside, the plan has changed little. The door opens into a cross passage, with the hall and the family rooms on one side and the service rooms on the other. As in most houses of its kind, the best rooms and the Great Chamber are on the first floor, reached by the main stair, and a Long Gallery runs along the house.[[cite:cb08-cadw-stfagans]] The kitchen keeps its old fireplaces and its floor of stone flags.[[cite:cb08-cadw-stfagans]] Outside, the entrance front has seven bays, the two at the ends standing forward and three gables rising over the middle, all with mullioned and transomed windows. The roof is of Welsh slate, and its groups of red brick chimneys, set at an angle, were added in the 1860s but suit the old house well.[[cite:cb08-cadw-stfagans]]",
        "By 1596 the house belonged to the Herberts. It was still only a shell, and it had not yet been fitted out with panelling.[[cite:g74-cadw-sfcastle]]",
        "## The Lewises of the Van",
        "In 1616 the castle was bought by Edward Lewis of Y Fan, near Caerphilly. He and his wife Blanche finished its fittings, and their initials and the date 1620 can still be seen on panelling and firebacks.[[cite:g74-mw-sfcastle]] In the forecourt stands a great round cistern of lead, dated 1620, which may have been brought from the Van.[[cite:g74-coflein-sfcistern,g74-cadw-sfgarden]] The arms of Lewis of St Fagans still hang over the fireplace in the withdrawing room.[[cite:cb08-cadw-stfagans]]",
        "The Lewises made the gardens too. Cadw has registered them at Grade I as among the most important historic gardens in Wales, a garden of compartments and terraces laid on a Tudor frame and made over in later times.[[cite:g74-cadw-sfgarden]] The family held St Fagans for more than a century, and so it was in their time that war came to the castle’s door.[[cite:g74-cadw-sfcastle]]",
        "## The Rising of 1648",
        "In the spring of 1648 south Wales rose for King Charles. The soldiers there were ordered to disband without the arrears of their pay, and their anger became a general rising when their officers and the gentry of Pembrokeshire joined them. On 23 March Colonel John Poyer declared for the King at Pembroke, and Colonel Rice Powell and Sir Nicholas Kemeys followed him at Tenby and Chepstow.[[cite:g27-bcw-1648]] Major-General Rowland Laugharne, who had commanded in south Wales, came to lead them.[[cite:g27-huk-stfagans,b3i-laws]]",
        "-> person-john-poyer.html | John Poyer, who held Pembroke for the King",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "The road to St Fagans ran across the whole of south Wales. Poyer held a review of his men on Colby Moor and marched to Carmarthen; at Lampeter he and Powell were joined by many who held for the King, and near Llandeilo they routed Colonel Fleming, who had been sent to take Pembroke from Poyer. Horton fell back on Neath, and Cromwell was ordered into Wales. Then Laugharne joined Poyer.[[cite:b3i-laws]]",
        "The rising spread fast, and men came in from every side. When Poyer heard that Cromwell himself was coming against him, he said that he would be the first man to charge the Ironsides.[[cite:cb08-phil-stfagans]] Among the leaders were the Stradlings of St Donat’s: the brothers John and Thomas Stradling took a leading part in the Glamorgan risings of 1647 and 1648.[[cite:b3i-stradling-dwb]]",
        "-> place-st-donats-castle.html | St Donat’s Castle, home of the Stradlings",
        "Parliament sent Colonel Thomas Horton with about three thousand well-trained men.[[cite:g27-huk-stfagans]] On 1 May he heard that the rising had reached Swansea and Neath and was making for Cardiff. He marched over rough mountain roads in foul weather, crossed the Taff at Llandaff on Thursday 4 May and camped at St Fagans, on the river Ely.[[cite:cb08-phil-stfagans]] Laugharne’s army was at St Nicholas, only a few miles to the west, and had meant to quarter at St Fagans that very night.[[cite:cb08-phil-stfagans]]",
        "Among the gentry of Glamorgan who stood against the rising was Colonel Edward Prichard of Llancaiach, who had at first been for the King, and who played a large part in the battle of St Fagans.[[cite:g09-cadw-llancaiach]] Many families of the county were divided, and some of the men who met beside the castle that May were neighbours.",
        "## The Battle Beside the Castle",
        "For three days the two armies watched each other. On the Friday Laugharne’s men drew back to Penmark, Llancarfan and Fonmon, and on the Sunday they came again to St Nicholas. Horton had a little over three thousand men; Laugharne had nearly eight thousand, but fewer than five hundred horse.[[cite:cb08-phil-stfagans]] Many of his men were volunteers, armed with clubs and billhooks.[[cite:g27-huk-stfagans]]",
        "Early on Monday 8 May, a little after seven in the morning, Laugharne sent five hundred foot against Horton’s outposts.[[cite:g27-huk-stfagans]] Horse and Colonel Okey’s dragoons met them and drove them back from hedge to hedge and over a little brook, to a bridge where Laugharne’s main strength lay. Then the fight became general, and both sides fought for every inch of ground.[[cite:cb08-phil-stfagans]] Laugharne’s men fought from behind the hedges and ditches of the fields around the village, but Parliament’s horse was too strong for them, and within two hours the day was lost.[[cite:g27-huk-stfagans,cb08-phil-stfagans]]",
        "Some eleven thousand men had fought at St Fagans, the largest battle ever fought in Wales.[[cite:g27-huk-stfagans]] Over three thousand were taken prisoner, and some fifty officers were killed, among them Laugharne’s own brother, Lieutenant-Colonel Thomas Laugharne. Laugharne himself was wounded in a last charge, and those who got away made for Pembroke and Tenby.[[cite:cb08-phil-stfagans,g27-bcw-1648]] John Stradling was taken prisoner and died in Windsor Castle.[[cite:b3i-stradling-dwb]]",
        "After the battle, eleven of the leading officers, Major-General Stradling first among them, were brought before a council of war aboard the ship Admiral Crowther.[[cite:cb08-phil-stfagans]] Cromwell, marching from London with five regiments, had the news of St Fagans at Monmouth on 10 May. He took the town of Chepstow on the 11th, left Colonel Ewer to besiege its castle, and joined Horton at Tenby on 15 May.[[cite:cb08-phil-stfagans,g27-bcw-1648]]",
        "The village paid dearly. Lewis wrote that sixty-five men of the parish of St Fagans alone were among the Welsh dead, and that in the harvest that followed so few labourers were left that the crops were cut and gathered mostly by women.[[cite:t3c-lewis-stfagans]] Phillips, writing in 1874, said that the waters of the pretty Ely ran deep in blood, and the widows in Glamorgan were many.[[cite:cb08-phil-stfagans]]",
        "The rising did not end that day. Laugharne and Poyer held Pembroke against Cromwell himself until 11 July.[[cite:g27-bcw-1648]] Poyer was later shot in Covent Garden, after the leaders were made to draw lots for their lives.[[cite:b3i-laws]]",
        "-> battle-st-fagans.html | The battle of St Fagans, 1648",
        "-> event-battle-of-st-fagans.html | The day of the battle",
        "-> battle-the-siege-of-pembroke-1648.html | The siege of Pembroke, 1648",
        "-> event-poyer-is-shot.html | Poyer is shot",
        "## The Windsors and the Clives",
        "The Lewises kept St Fagans until 1730, when Elizabeth Lewis married the third Earl of Plymouth, and the castle passed to his family, the Windsors.[[cite:g74-cadw-sfcastle]] A carved overmantel in the hall bears the arms of the Windsor family.[[cite:cb08-cadw-stfagans]] In the 1850s the Honourable Robert Henry Windsor Clive and Lady Harriet Windsor Clive came to live at the castle. New rooms were built on the west side, between the medieval wall and the Tudor house, mostly in 1868 and 1869, and a dining room was added in the 1890s.[[cite:cb08-cadw-stfagans]]",
        "From the 1880s the house was used mainly as a summer home by the Earls of Plymouth, whose chief house was Hewell Grange in Worcestershire.[[cite:cb08-cadw-stfagans]] In the First World War the castle became a convalescent hospital for soldiers, with about forty beds in the banqueting hall. Lady Plymouth was active in the Red Cross, and the estate staff helped the nurses.[[cite:g74-bbc-sfhospital]]",
        "## A Gift to the Nation",
        "Before the Second World War there was a wish in Wales for an open-air museum of the life of the people, on the model first made at Skansen, near Stockholm.[[cite:g80-coflein-stfagans]] In February 1946 the Earl of Plymouth offered St Fagans Castle and its gardens, about eighteen acres, to the National Museum of Wales.[[cite:lp-stfagans-coflein,g74-mw-sfcastle]] The gardens opened on 1 July 1947, and the museum exactly a year later, on 1 July 1948, the first open-air national museum in Britain.[[cite:lp-stfagans-coflein]]",
        "Its first curator was Iorwerth Peate, from Llanbryn-Mair, who led the Welsh Folk Museum from 1948 to 1971.[[cite:pm-ipea-dwb]] Around the castle, farmhouses, cottages, a chapel, a church and a whole terrace of houses were taken down at their first sites across Wales and carefully rebuilt, and over forty historic buildings now stand in the grounds.[[cite:lp-stfagans-coflein,g27-huk-stfagans]]",
        "-> place-stfagans.html | St Fagans National Museum of History",
        "-> person-iorwerth-peate.html | Iorwerth Peate, its first curator",
        "The museum had deep roots. Its beginnings lay in the ‘Bygones’ gathered by T. H. Thomas, Arlunydd Penygarn, and others, shown at Cardiff City Hall in 1913 and in the National Museum from 1926.[[cite:lp-stfagans-coflein]] It was first called Amgueddfa Werin Cymru, the Welsh Folk Museum, and while its Welsh name has stayed the same, its English name has changed several times.[[cite:g80-coflein-stfagans]] Over the years the Rhyd-y-car terrace from Merthyr Tydfil opened in 1987, St Teilo’s Church from Llandeilo Tal-y-bont in 2007, and Llys Llywelyn, the court of the princes of Gwynedd rebuilt from the evidence of archaeology, opened in 2018.[[cite:g08-coflein-stfagans]]",
        "## The Castle Today",
        "The castle itself was redecorated when the museum opened, and is shown today as the home of a Welsh family of rank.[[cite:cb08-cadw-stfagans]] The forty and more buildings around it were brought from every part of Wales and rebuilt in the castle’s grounds; the castle is the one that has always stood here.[[cite:g08-coflein-stfagans]] Visitors still pass through the arch in the old curtain wall, cross the forecourt past the lead cistern of 1620 and walk down the terraces of the garden, as the Lewises did.[[cite:g74-cadw-sfgarden,g74-coflein-sfcistern]]",
        "From its windows you can look out over the fields where the men of 1648 fought, and around it stand the homes of the Welsh people brought together from every corner of Wales. Few houses in the country have seen so much of its story: the Norman knight, the Tudor lawyer, the greatest battle of the Civil War in Wales, and the gift that gave Wales its own museum of everyday life.[[cite:g74-mw-sfcastle,g27-bcw-1648,lp-stfagans-coflein]]",
        "## More to Read",
        "-> town-st-fagans.html | The village of St Fagans",
        "-> place-cardiff-castle.html | Cardiff Castle",
        "-> place-national-museum-cardiff.html | National Museum Cardiff",
    ],
    cy=[
        "Saif Castell Sain Ffagan ar godiad tir uwchben afon Elái, bedair milltir i’r gorllewin o Gaerdydd, yng nghanol y pentref y rhoddodd ei eglwys ei enw iddo.[[cite:t3c-lewis-stfagans,lm-cadw-stfagans]] Fe’i gelwir yn gastell am iddo gael ei godi ar adfeilion castell Normanaidd, ond yr hyn sy’n sefyll heddiw yw tŷ Elisabethaidd hardd o dri llawr, wedi’i godi ar ffurf y llythyren E.[[cite:g74-mw-sfcastle,cb08-cadw-stfagans]] Mae Cadw’n ei restru’n Radd I, ac fe’i cyfrifir ymhlith maenordai Elisabethaidd gorau Cymru.[[cite:g74-cadw-sfcastle,g08-museum-stfagans]] Mae ei stori’n rhedeg o farchogion Normanaidd Morgannwg, drwy’r frwydr fwyaf a ymladdwyd erioed yng Nghymru, hyd y dydd y’i rhoddwyd i’r genedl i fod yn galon amgueddfa o fywyd pobl Cymru.[[cite:g27-huk-stfagans,lp-stfagans-coflein]]",
        "|| Saif | Ym mhentref Sain Ffagan, 4 milltir i’r gorllewin-ogledd-orllewin o Gaerdydd[[cite:t3c-lewis-stfagans]]",
        "|| Castell cyntaf | Mwnt a beili Normanaidd a godwyd gan Robert le Sore yn y 1100au[[cite:g74-mw-sfcastle]]",
        "|| Y tŷ presennol | Codwyd tua 1580–86, gan John Gibbon mae’n debyg[[cite:g74-cadw-sfcastle]]",
        "|| Rhestredig | Gradd I; ei erddi wedi’u cofrestru’n Radd I[[cite:g74-cadw-sfcastle,g74-cadw-sfgarden]]",
        "|| Rhoddwyd i’r genedl | 1946; ar agor i bawb ers 1 Gorffennaf 1948[[cite:g74-cadw-sfcastle]]",
        "## Sant y pentref",
        "Mae’r lle yn cael ei enw gan Ffagan, sant ei eglwys. Fe’i cofir gyda Dyfan fel un o ddau athro y dywedir iddynt gael eu hanfon i Brydain yn niwedd yr ail ganrif, ac ysgrifennodd Sieffre o Fynwy iddynt lanhau paganiaeth bron yr holl ynys.[[cite:lm-lbs-ffagan]] Mae llawysgrifau Iolo yn ei alw’n ŵr o’r Eidal a ddaeth i Gymru’n esgob ac a gafodd ei eglwys yn Llansantffagan.[[cite:lm-lbs-ffagan]] Ysgrifennodd Samuel Lewis yn 1849 i Ffagan, yn ôl traddodiad, ddod i Brydain tua’r flwyddyn 180 a sefydlu’r eglwys yma, a ystyrid yn un o’r sefydliadau Cristnogol cynharaf yn yr ynys.[[cite:t3c-lewis-stfagans]]",
        "Mae gan eglwys y Santes Fair sy’n sefyll yn y pentref heddiw, gyferbyn â’r castell, ddechreuadau amlwg yn y ddeuddegfed ganrif. Cofnodir ei rheithor cyntaf yn 1301, a chyfoethogwyd hi’n fawr yn gynnar yn y bedwaredd ganrif ar ddeg.[[cite:lm-cadw-stfagans]] Mae castell ac eglwys wedi sefyll ochr yn ochr yn y pentref hwn ers tua naw can mlynedd.",
        "## Robert le Sore a’r castell Normanaidd",
        "Wedi i’r Normaniaid gipio iseldiroedd Morgannwg, cododd cestyll ar draws y wlad i’r gorllewin o Gaerdydd. Rhoddodd yr hanesydd G. T. Clark, wrth restru’r cestyll ger Caerdydd, Sain Ffagan fel sedd teulu Le Sore.[[cite:cb08-clark-glam]] Cododd Robert le Sore gastell mwnt a beili yma yn y 1100au, twmpath pridd a buarth caeedig wedi’i amddiffyn â phren, ac yn y 1300au fe’i hailgodwyd mewn carreg.[[cite:g74-mw-sfcastle]]",
        "Mae rhywbeth o’r castell canoloesol hwnnw’n sefyll o hyd. Mae ei lenfur yn amgylchynu’r tŷ ar y gorllewin, a phan gododd y teuluoedd diweddarach ystafelloedd newydd, fe’u codwyd rhwng mur y castell canoloesol a’r tŷ Tuduraidd.[[cite:cb08-cadw-stfagans]] Mae ymwelwyr yn dal i fynd i mewn i’r blaengwrt drwy fwa yn llenfur y castell canoloesol.[[cite:g74-cadw-sfgarden]]",
        "## Tŷ Dr Gibbon",
        "Yn oes Elisabeth I cafodd yr hen gastell fywyd newydd. Mae’n debyg mai John Gibbon a gododd y prif dŷ tua 1580 i 1586.[[cite:g74-cadw-sfcastle]] Cyfreithiwr lleol oedd Gibbon, a chododd ar ffurf E, fel y bu’r ffasiwn dan y frenhines.[[cite:g74-mw-sfcastle]] Tŷ tri llawr â thalcenni ydyw, wedi’i orchuddio â chwipiad gwyngalchog dros rwbel, gyda ffenestri â myliynau carreg a chyntedd deulawr yng nghanol ei wyneb dwyreiniol.[[cite:cb08-cadw-stfagans]]",
        "Y tu mewn, ychydig a newidiodd y cynllun. Mae’r drws yn agor i gyntedd croes, gyda’r neuadd ac ystafelloedd y teulu ar un ochr a’r ystafelloedd gwasanaeth ar y llall. Fel yn y rhan fwyaf o dai o’r math, mae’r ystafelloedd gorau a’r Siambr Fawr ar y llawr cyntaf, a gyrhaeddir gan y prif risiau, ac mae Oriel Hir yn rhedeg ar hyd y tŷ.[[cite:cb08-cadw-stfagans]] Mae’r gegin yn cadw ei hen leoedd tân a’i llawr o fflagiau carreg.[[cite:cb08-cadw-stfagans]] Y tu allan, mae gan y ffrynt mynediad saith rhan, y ddwy ar y pennau’n sefyll ymlaen a thri thalcen yn codi dros y canol, i gyd â ffenestri myliwn a thrawslath. Mae’r to o lechi Cymru, a’i grwpiau o simneiau brics coch, wedi’u gosod ar ogwydd, a ychwanegwyd yn y 1860au ond sy’n gweddu’n dda i’r hen dŷ.[[cite:cb08-cadw-stfagans]]",
        "Erbyn 1596 roedd y tŷ yn eiddo i deulu Herbert. Dim ond cragen oedd o hyd, ac nid oedd eto wedi’i ddodrefnu â phaneli.[[cite:g74-cadw-sfcastle]]",
        "## Teulu Lewis o’r Fan",
        "Yn 1616 prynwyd y castell gan Edward Lewis o’r Fan, ger Caerffili. Gorffennodd ef a’i wraig Blanche ei ddodrefnu, ac mae eu llythrennau a’r dyddiad 1620 i’w gweld o hyd ar baneli a chefnau tân.[[cite:g74-mw-sfcastle]] Yn y blaengwrt saif seston fawr gron o blwm, dyddiedig 1620, a allai fod wedi dod o’r Fan.[[cite:g74-coflein-sfcistern,g74-cadw-sfgarden]] Mae arfbais Lewis o Sain Ffagan yn dal uwchben y lle tân yn yr ystafell encilio.[[cite:cb08-cadw-stfagans]]",
        "Teulu Lewis a wnaeth y gerddi hefyd. Mae Cadw wedi’u cofrestru’n Radd I ymhlith gerddi hanesyddol pwysicaf Cymru, gardd o adrannau a therasau wedi’i gosod ar fframwaith Tuduraidd a’i hailwneud mewn oesoedd diweddarach.[[cite:g74-cadw-sfgarden]] Daliodd y teulu Sain Ffagan am fwy na chanrif, ac felly yn eu hamser hwy y daeth rhyfel at ddrws y castell.[[cite:g74-cadw-sfcastle]]",
        "## Gwrthryfel 1648",
        "Yng ngwanwyn 1648 cododd de Cymru dros y Brenin Siarl. Gorchmynnwyd i’r milwyr yno chwalu heb ôl-ddyledion eu cyflog, ac aeth eu dicter yn wrthryfel cyffredinol pan ymunodd eu swyddogion a bonedd Sir Benfro â hwy. Ar 23 Mawrth cyhoeddodd y Cyrnol John Poyer dros y Brenin ym Mhenfro, a dilynodd y Cyrnol Rice Powell a Syr Nicholas Kemeys ef yn Ninbych-y-pysgod a Chas-gwent.[[cite:g27-bcw-1648]] Daeth yr Uwchfrigadydd Rowland Laugharne, a fu’n arwain yn ne Cymru, i’w harwain.[[cite:g27-huk-stfagans,b3i-laws]]",
        "-> person-john-poyer.html | John Poyer, a ddaliodd Benfro dros y Brenin",
        "-> person-rowland-laugharne.html | Rowland Laugharne",
        "Rhedai’r ffordd i Sain Ffagan ar draws de Cymru gyfan. Cynhaliodd Poyer adolygiad o’i wŷr ar Rhos Colby a gorymdeithio i Gaerfyrddin; yn Llanbedr Pont Steffan ymunodd llawer a safai dros y Brenin ag ef a Powell, a ger Llandeilo gyrasant ar ffo y Cyrnol Fleming, a anfonwyd i gymryd Penfro oddi ar Poyer. Ciliodd Horton i Gastell-nedd, a gorchmynnwyd Cromwell i Gymru. Yna ymunodd Laugharne â Poyer.[[cite:b3i-laws]]",
        "Lledodd y gwrthryfel yn gyflym, a daeth gwŷr i mewn o bob ochr. Pan glywodd Poyer fod Cromwell ei hun yn dod yn ei erbyn, dywedodd mai ef fyddai’r cyntaf i ruthro ar yr Ironsides.[[cite:cb08-phil-stfagans]] Ymhlith yr arweinwyr roedd Stradlingiaid Sain Dunwyd: cymerodd y brodyr John a Thomas Stradling ran flaenllaw yng ngwrthryfeloedd Morgannwg yn 1647 a 1648.[[cite:b3i-stradling-dwb]]",
        "-> place-st-donats-castle.html | Castell Sain Dunwyd, cartref y Stradlingiaid",
        "Anfonodd y Senedd y Cyrnol Thomas Horton gyda thua thair mil o wŷr wedi’u hyfforddi’n dda.[[cite:g27-huk-stfagans]] Ar 1 Mai clywodd fod y gwrthryfel wedi cyrraedd Abertawe a Chastell-nedd a’i fod yn anelu am Gaerdydd. Gorymdeithiodd dros ffyrdd mynydd garw mewn tywydd drwg, croesi Taf yn Llandaf ddydd Iau 4 Mai a gwersylla yn Sain Ffagan, ar afon Elái.[[cite:cb08-phil-stfagans]] Roedd byddin Laugharne yn Sain Nicolas, ychydig filltiroedd i’r gorllewin, ac wedi bwriadu lletya yn Sain Ffagan y noson honno.[[cite:cb08-phil-stfagans]]",
        "Ymhlith bonedd Morgannwg a safodd yn erbyn y gwrthryfel roedd y Cyrnol Edward Prichard o Langaiach, a fu ar y dechrau dros y Brenin, ac a fu â rhan fawr ym mrwydr Sain Ffagan.[[cite:g09-cadw-llancaiach]] Rhannwyd llawer o deuluoedd y sir, ac roedd rhai o’r gwŷr a gyfarfu wrth y castell y mis Mai hwnnw yn gymdogion.",
        "## Y frwydr wrth y castell",
        "Am dridiau bu’r ddwy fyddin yn gwylio’i gilydd. Ddydd Gwener ciliodd gwŷr Laugharne i Ben-marc, Llancarfan a Ffwl-y-mwn, a dydd Sul daethant eto i Sain Nicolas. Roedd gan Horton ychydig dros dair mil o wŷr; roedd gan Laugharne bron wyth mil, ond llai na phum cant o wŷr meirch.[[cite:cb08-phil-stfagans]] Gwirfoddolwyr oedd llawer o’i wŷr, wedi’u harfogi â phastynau a bilwgau.[[cite:g27-huk-stfagans]]",
        "Yn gynnar fore Llun 8 Mai, ychydig wedi saith y bore, anfonodd Laugharne bum cant o draedfilwyr yn erbyn gwylfeydd Horton.[[cite:g27-huk-stfagans]] Cyfarfu gwŷr meirch a dragwniaid y Cyrnol Okey â hwy a’u gyrru’n ôl o glawdd i glawdd a thros nant fechan, at bont lle roedd prif nerth Laugharne. Yna aeth yr ymladd yn gyffredinol, a’r ddwy ochr yn ymladd am bob modfedd o dir.[[cite:cb08-phil-stfagans]] Ymladdodd gwŷr Laugharne o’r tu ôl i gloddiau a ffosydd y caeau o gwmpas y pentref, ond roedd gwŷr meirch y Senedd yn rhy gryf iddynt, ac o fewn dwy awr roedd y dydd ar ben.[[cite:g27-huk-stfagans,cb08-phil-stfagans]]",
        "Roedd tua un fil ar ddeg o wŷr wedi ymladd yn Sain Ffagan, y frwydr fwyaf a ymladdwyd erioed yng Nghymru.[[cite:g27-huk-stfagans]] Daliwyd dros dair mil yn garcharorion, a lladdwyd tua hanner cant o swyddogion, yn eu plith brawd Laugharne ei hun, yr Is-gyrnol Thomas Laugharne. Clwyfwyd Laugharne ei hun mewn rhuthr olaf, ac aeth y rhai a ddihangodd am Benfro a Dinbych-y-pysgod.[[cite:cb08-phil-stfagans,g27-bcw-1648]] Daliwyd John Stradling yn garcharor a bu farw yng Nghastell Windsor.[[cite:b3i-stradling-dwb]]",
        "Wedi’r frwydr, dygwyd un ar ddeg o’r prif swyddogion, a’r Uwchfrigadydd Stradling yn gyntaf, gerbron cyngor rhyfel ar fwrdd y llong Admiral Crowther.[[cite:cb08-phil-stfagans]] Cafodd Cromwell, yn gorymdeithio o Lundain gyda phum catrawd, newydd Sain Ffagan yn Nhrefynwy ar 10 Mai. Cipiodd dref Cas-gwent ar yr 11eg, gadael y Cyrnol Ewer i warchae ar ei chastell, ac ymuno â Horton yn Ninbych-y-pysgod ar 15 Mai.[[cite:cb08-phil-stfagans,g27-bcw-1648]]",
        "Talodd y pentref yn ddrud. Ysgrifennodd Lewis fod chwe deg a phump o wŷr plwyf Sain Ffagan yn unig ymhlith y meirw Cymreig, ac yn y cynhaeaf a ddilynodd mai cyn lleied o weithwyr a adawyd nes mai menywod a dorrodd ac a gasglodd y cnydau gan mwyaf.[[cite:t3c-lewis-stfagans]] Dywedodd Phillips, yn ysgrifennu yn 1874, fod dyfroedd yr Elái hardd yn rhedeg yn ddwfn o waed, a llawer oedd gweddwon Morgannwg.[[cite:cb08-phil-stfagans]]",
        "Nid ar y dydd hwnnw y daeth y gwrthryfel i ben. Daliodd Laugharne a Poyer Benfro yn erbyn Cromwell ei hun hyd 11 Gorffennaf.[[cite:g27-bcw-1648]] Saethwyd Poyer yn ddiweddarach yn Covent Garden, wedi i’r arweinwyr orfod tynnu coelbren am eu bywydau.[[cite:b3i-laws]]",
        "-> battle-st-fagans.html | Brwydr Sain Ffagan, 1648",
        "-> event-battle-of-st-fagans.html | Dydd y frwydr",
        "-> battle-the-siege-of-pembroke-1648.html | Gwarchae Penfro, 1648",
        "-> event-poyer-is-shot.html | Saethu Poyer",
        "## Teulu Windsor a theulu Clive",
        "Cadwodd teulu Lewis Sain Ffagan hyd 1730, pan briododd Elizabeth Lewis â thrydydd Iarll Plymouth, ac aeth y castell i’w deulu ef, teulu Windsor.[[cite:g74-cadw-sfcastle]] Mae silff ben tân gerfiedig yn y neuadd yn dwyn arfbais teulu Windsor.[[cite:cb08-cadw-stfagans]] Yn y 1850au daeth yr Anrhydeddus Robert Henry Windsor Clive a’r Fonesig Harriet Windsor Clive i fyw yn y castell. Codwyd ystafelloedd newydd ar yr ochr orllewinol, rhwng y mur canoloesol a’r tŷ Tuduraidd, yn 1868 a 1869 gan mwyaf, ac ychwanegwyd ystafell fwyta yn y 1890au.[[cite:cb08-cadw-stfagans]]",
        "O’r 1880au defnyddid y tŷ yn bennaf yn gartref haf gan Ieirll Plymouth, a’u prif dŷ oedd Hewell Grange yn Swydd Gaerwrangon.[[cite:cb08-cadw-stfagans]] Yn y Rhyfel Byd Cyntaf aeth y castell yn ysbyty ymadfer i filwyr, gyda thua deugain o welyau yn y neuadd wledda. Roedd y Fonesig Plymouth yn weithgar yn y Groes Goch, a helpodd staff yr ystad y nyrsys.[[cite:g74-bbc-sfhospital]]",
        "## Rhodd i’r genedl",
        "Cyn yr Ail Ryfel Byd roedd dymuniad yng Nghymru am amgueddfa awyr agored o fywyd y bobl, ar y patrwm a wnaed gyntaf yn Skansen, ger Stockholm.[[cite:g80-coflein-stfagans]] Ym mis Chwefror 1946 cynigiodd Iarll Plymouth Gastell Sain Ffagan a’i erddi, tua deunaw erw, i Amgueddfa Genedlaethol Cymru.[[cite:lp-stfagans-coflein,g74-mw-sfcastle]] Agorodd y gerddi ar 1 Gorffennaf 1947, a’r amgueddfa union flwyddyn yn ddiweddarach, ar 1 Gorffennaf 1948, yr amgueddfa genedlaethol awyr agored gyntaf ym Mhrydain.[[cite:lp-stfagans-coflein]]",
        "Ei churadur cyntaf oedd Iorwerth Peate, o Lanbryn-mair, a fu’n arwain Amgueddfa Werin Cymru o 1948 hyd 1971.[[cite:pm-ipea-dwb]] O gwmpas y castell tynnwyd ffermdai, bythynnod, capel, eglwys a theras cyfan o dai i lawr yn eu safleoedd cyntaf ar draws Cymru a’u hailgodi’n ofalus, ac mae dros ddeugain o adeiladau hanesyddol yn sefyll ar y tir bellach.[[cite:lp-stfagans-coflein,g27-huk-stfagans]]",
        "-> place-stfagans.html | Sain Ffagan Amgueddfa Werin Cymru",
        "-> person-iorwerth-peate.html | Iorwerth Peate, ei churadur cyntaf",
        "Roedd gwreiddiau dwfn i’r amgueddfa. Roedd ei dechreuad yn yr ‘Hen Bethau’ a gasglwyd gan T. H. Thomas, Arlunydd Penygarn, ac eraill, a ddangoswyd yn Neuadd y Ddinas Caerdydd yn 1913 ac yn yr Amgueddfa Genedlaethol o 1926.[[cite:lp-stfagans-coflein]] Amgueddfa Werin Cymru oedd ei henw cyntaf, ac er i’r enw Cymraeg aros yr un fath, newidiodd yr enw Saesneg sawl gwaith.[[cite:g80-coflein-stfagans]] Dros y blynyddoedd agorodd teras Rhyd-y-car o Ferthyr Tudful yn 1987, Eglwys Sant Teilo o Landeilo Tal-y-bont yn 2007, ac agorodd Llys Llywelyn, llys tywysogion Gwynedd wedi’i ailgodi o dystiolaeth archaeoleg, yn 2018.[[cite:g08-coflein-stfagans]]",
        "## Y castell heddiw",
        "Ailaddurnwyd y castell ei hun pan agorodd yr amgueddfa, ac fe’i dangosir heddiw fel cartref teulu bonheddig o Gymru.[[cite:cb08-cadw-stfagans]] Daethpwyd â’r deugain a mwy o adeiladau o’i gwmpas o bob rhan o Gymru a’u hailgodi ar dir y castell; y castell yw’r un a safodd yma erioed.[[cite:g08-coflein-stfagans]] Mae ymwelwyr yn dal i fynd drwy’r bwa yn yr hen lenfur, croesi’r blaengwrt heibio i seston blwm 1620 a cherdded i lawr terasau’r ardd, fel y gwnâi teulu Lewis.[[cite:g74-cadw-sfgarden,g74-coflein-sfcistern]]",
        "O’i ffenestri gallwch edrych dros y caeau lle bu gwŷr 1648 yn ymladd, ac o’i gwmpas saif cartrefi pobl Cymru a ddygwyd ynghyd o bob cwr o’r wlad. Ychydig o dai yn y wlad a welodd gymaint o’i hanes: y marchog Normanaidd, y cyfreithiwr Tuduraidd, brwydr fwyaf y Rhyfel Cartref yng Nghymru, a’r rhodd a roddodd i Gymru ei hamgueddfa ei hun o fywyd bob dydd.[[cite:g74-mw-sfcastle,g27-bcw-1648,lp-stfagans-coflein]]",
        "## Rhagor i’w ddarllen",
        "-> town-st-fagans.html | Pentref Sain Ffagan",
        "-> place-cardiff-castle.html | Castell Caerdydd",
        "-> place-national-museum-cardiff.html | Amgueddfa Genedlaethol Caerdydd",
    ])


LONG["abergavenny-castle"] = dict(
    en=[
        "Abergavenny Castle stands on a steep rise above the river Usk, at the edge of the town, where the mountains of Gwent come to an end and the valley opens towards England.[[cite:cb08-lewis-aberg,cb08-coxe-castle]] It was the head of the Norman lordship of Gwent Uwch Coed, Upper Gwent, and for two hundred years it was fought over by the Cymry and the lords of the March.[[cite:f2c-lloyd2-hamelin,td2611n-lloyd2-usk]] Above all it is remembered for what happened here at the end of 1175, when Seisyll ap Dyfnwal and the leading men of Gwent were called to the castle and killed, and for the seven years after, when Gwent waited, and then took the castle back.[[cite:b3f-brut-1175,g1b-ab-lloyd1182]]",
        "|| Stands | On a rise above the Usk, at Abergavenny in Monmouthshire[[cite:cb08-lewis-aberg]]",
        "|| Built | In the reign of William Rufus, by Hamelin of Ballon[[cite:f2c-lloyd2-hamelin,cb08-lewis-aberg]]",
        "|| Lordship | Gwent Uwch Coed (Upper Gwent)[[cite:f2c-lloyd2-hamelin]]",
        "|| Won by the Welsh | 1182, and again in 1215[[cite:g1b-ab-lloyd1182,g1b-ab-lloyd1215]]",
        "|| Remains | Outer walls, a gateway, towers and the old keep mound[[cite:cb08-coxe-castle,cb08-lewis-aberg]]",
        "## Gobannium",
        "Long before the castle, Rome had a fort here. It stood on a bluff above the meeting of the Usk and the Gavenny, and its first phase was there by AD 60. It was rebuilt between AD 65 and 70 and held again by soldiers after AD 250, and then a civilian settlement took its place, lived in until at least the end of the fourth century.[[cite:g09-coflein-abgfort]] The fort was called Gobannium, from the old name of the river, and the town’s own name, Abergavenny, means the mouth of the Gavenny.[[cite:cb08-lewis-aberg]]",
        "There was a tradition that a giant called Agros had raised a fortress on the castle hill before the Normans ever came.[[cite:t3c-gerald-abergavenny,cb08-coxe-castle]] William Coxe, who told it in 1801, pointed out that the best scholars of the old tongue held that the word gawr, a giant, also meant a prince. To him the story was a sign that the Britons had a stronghold here long before.[[cite:cb08-coxe-castle]]",
        "## Hamelin of Ballon",
        "The castle itself was Norman. On the banks of the Usk, King William Rufus settled two brothers from Ballon in Maine: Hamelin at Abergavenny, which became the centre of the lordship of Upper Gwent, and Winibald at Caerleon.[[cite:f2c-lloyd2-hamelin]] Hamelin raised his castle on the rise above the Usk, and beside it he founded a Benedictine priory, which he gave to the abbey of St Vincent at Le Mans in his own country of Maine.[[cite:cb08-lewis-aberg,g1b-ab-lloyd-hamelin]] The priory church is St Mary’s, the town church of Abergavenny today.[[cite:g09-cadw-stmary-abg]]",
        "Hamelin disappears from the record after 1106, and before 1119 Brian fitz Count had taken his place.[[cite:g1b-ab-lloyd-hamelin]] Coxe tells how Brian placed his two sons in the priory and, going to Jerusalem, gave the castle up to Walter of Gloucester. From Walter it passed to his son Milo, and through Milo’s daughter Berta to the family of Braose.[[cite:cb08-coxe-castle]] By 1175 Upper Gwent was held by Henry of Hereford, one of Milo’s sons.[[cite:b3f-lloyd-1175]]",
        "## Seisyll ap Dyfnwal, Lord of Gwent Uwch Coed",
        "Yet Upper Gwent was still a Welsh country, with Welsh lords. The greatest of them was Seisyll ap Dyfnwal. He was a man of high standing, tied by marriage to the princes of the south. His first wife was Dyddgu, sister of Iorwerth ab Owain of Caerleon, and later he married Gwladus, sister of the Lord Rhys of Deheubarth.[[cite:b3f-lloyd-1175,f2c-lloyd2-iorwerth]]",
        "In the summer of 1175 the Lord Rhys made peace with King Henry II. In July he brought the princes of the south to the king at Gloucester, among them Iorwerth ab Owain of Caerleon and ‘Seisyll, son of Dyvnwal, of Gwent Uchcoed, the man who was then married to Gwladus, sister of the lord Rhys’, and they came home in peace.[[cite:b3f-brut-1175,b3f-lloyd-1175]] It seemed that the border would be quiet.",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, Gwladus’s brother",
        "## The Killing at Abergavenny, 1175",
        "That spring Henry of Hereford had been slain in Gwent by Seisyll, in the border war, near Arnold’s Castle. At the end of 1175 his lands came to his nephew, William de Braose, and William began his rule by taking vengeance.[[cite:b3f-lloyd-1175]] Seisyll, his son Geoffrey and other leading men of Gwent were called to Abergavenny to hear, so they were told, a royal order about the bearing of arms. When they had come into the castle, they were set upon and killed without the slightest warning.[[cite:g1b-ab-lloyd1175]]",
        "The chronicle of the princes, Brut y Tywysogion, tells it plainly: ‘Seisyll, son of Dyvnwal, was slain, through the treachery of the lord of Brecheiniog, in the castle of Abergavenny, and with him Gruffudd his son’ and many of the leaders of Gwent.[[cite:b3f-brut-1175]] Then William’s men rode to Seisyll’s court. They seized Gwladus his wife, and killed in her arms their son Cadwaladr, a boy of seven.[[cite:b3f-brut-1175,g1b-ab-lloyd1175]]",
        "‘And on that day’, the chronicle says, ‘there was the most miserable slaughter of the good people of Gwent. And after that most open and flagitious treachery, none of the Welsh dared trust to the French.’[[cite:b3f-brut-1175]] Gerald of Wales, who passed this way thirteen years later, would not even write down what had been done, ‘lest bad men should be induced to follow the example’.[[cite:b3f-gerald-aberg]] J. E. Lloyd, the historian of Wales, wrote that border warfare ‘did not often witness perfidy and barbarity of this deep dye’.[[cite:b3f-lloyd-1175]]",
        "The men who died at Abergavenny had come in good faith, under a king’s peace that the Lord Rhys had made only months before. Their names were kept in Gwent, and the men of Gwent did not forget them.[[cite:b3f-lloyd-1175]]",
        "-> battle-abergavenny.html | Abergavenny, 1175: Seisyll ap Dyfnwal and the men of Gwent",
        "## Gwent Remembers, 1182",
        "Seven years later the sons and grandsons of the dead came for the castle. Led by Seisyll’s own kin, they lay hidden in the overgrown brushwood of the ditches and wore out the watch of the constable.[[cite:g1b-ab-lloyd1182]] On the day before, one of them, Seisyll son of Eudaf, had marked the lowest corner of the wall. At dawn they scaled it, took the castle and burned it, all but the great tower.[[cite:t3c-gerald-abergavenny,g1b-ab-lloyd1182]]",
        "They were not done. Soon after, they found Ranulf Poer, sheriff of Herefordshire, who had taken a leading part in the killing of 1175, helping William de Braose to build a new castle at Dingestow on the Trothy. Once more they struck at dawn. Ranulf was killed, with nine of the chief men of Hereford, and William himself barely escaped.[[cite:g1b-ab-lloyd1182,b3f-gerald-aberg]] Though the king’s justiciar came with fresh troops, Lloyd wrote, ‘the prestige and glory of the day remained with the Welsh’.[[cite:b3f-lloyd-1175]] Gerald saw in it a lesson: the punishment of wickedness may be put off, but it cannot be escaped.[[cite:b3f-gerald-aberg]]",
        "## The Longbowmen of Gwent",
        "In 1188 Gerald came to Abergavenny again, riding with Archbishop Baldwin to preach the Crusade. A sermon was preached in the town and many took the cross, and on the road to Usk a nobleman of the country, Arthen, took it from the archbishop himself.[[cite:t3c-gerald-abergavenny]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "Gerald wrote that the men of Gwent were more used to war, more famous for valour and more skilled with the bow than those of any other part of Wales.[[cite:bt-gerald-bow]] When they last took the castle, he said, their arrows went right through the oak gate of the tower, which was four fingers thick, and the arrows were left in the gate as a memorial. William de Braose himself told of a horseman struck by one arrow that passed through his thigh, his armour and his saddle, and into his horse.[[cite:bt-gerald-bow,t3c-gerald-abergavenny]]",
        "Their longbows, Gerald said, were not made of horn, ivory or yew, but of wild elm: rough and unpolished, but stout, made not to shoot far but to strike very hard at close quarters.[[cite:bt-gerald-bow]] So Abergavenny has its own place in the story of the Welsh longbow.",
        "## The Fall of the Braoses",
        "William de Braose did not end well. In 1210 his quarrel with King John broke him; he fled as an outlaw to France and died there in 1211, while his wife Matilda and their eldest son died in a dungeon at Windsor.[[cite:td2611n-lloyd2-braose,g1b-ab-lloyd1215]] Coxe, telling the story in 1801, called it the revenge of what had been done at Abergavenny.[[cite:cb08-coxe-castle]]",
        "In 1215 the Cymry won the castle again. William’s son Giles, bishop of Hereford, sent his brother Reginald to the March to join the Welsh in an attack on the king’s constables, and so Pencelli, Abergavenny, White Castle and Skenfrith were won.[[cite:g1b-ab-lloyd1215]] Samuel Lewis wrote that it was Llywelyn, Prince of Wales, who besieged and took Abergavenny that year.[[cite:cb08-lewis-aberg]] In the great year of Llywelyn ab Iorwerth, the castle of the massacre was in Welsh hands.",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> place-white-castle.html | White Castle, won in the same year",
        "## On the Border of the Princes",
        "In 1230 the Braose lands were divided among four daughters, and Upper Gwent and Abergavenny were given to Eva, wife of William Cantilupe.[[cite:td2611n-lloyd2-usk]] Her tomb is the oldest of the many monuments in St Mary’s church.[[cite:g09-nct-abg]] Three years later, in 1233, Richard Marshal, Earl of Pembroke, rose against Henry III with Llywelyn on his side. The earl won Abergavenny, Newport and Monmouth, and at dawn on 11 November he fell on the king’s camp at Grosmont.[[cite:td2611n-lloyd2-usk]]",
        "-> battle-grosmont.html | Grosmont, 1233",
        "A generation later the princes came closer still. At the end of 1262 Llywelyn ap Gruffudd had all Brecknock at his feet, and his banner was carried down the Usk until his border was only a few miles from Abergavenny. Early in 1263 a Welsh host led by Gronw ab Ednyfed and the princes of the south reached the town, and only a stout defence by Peter de Montfort stopped it from sweeping over the fair fields of Gwent.[[cite:td2611n-lloyd2-usk]]",
        "## The Hastings Lords",
        "The castle passed from the Cantilupes to John de Hastings. He held it on hard terms: in any war between the king of England and the prince of Wales, he was to defend Upper Gwent at his own cost, to the utmost of his power.[[cite:cb08-coxe-castle]] A carved wooden figure of a later Sir John de Hastings, of about 1325, still lies in St Mary’s.[[cite:g09-nct-abg]]",
        "The Hastings family were tied by marriage to the princes of the south too. In June 1285 Rhys ap Maredudd, lord of Dryslwyn and heir of the Lord Rhys, married Ada, sister of John de Hastings, lord of Abergavenny, and John gave him the castle of Emlyn.[[cite:b3g-morris-dryslwyn]]",
        "-> place-dryslwyn.html | Dryslwyn, the castle of Rhys ap Maredudd",
        "## Earls and a Tudor Duke",
        "In the later Middle Ages the castle passed through some of the greatest families in England. Sir William Beauchamp, lord of Abergavenny, was summoned to parliament in 1392 and made justice of South Wales for life, and after him the lordship went to the earls of Warwick.[[cite:cb08-coxe-castle]] When Henry Tudor won the crown, he gave the castle and lordship to his uncle, Jasper Tudor, Duke of Bedford, who had done so much to set him on the throne. When Jasper died in 1495 the castle returned to the crown, and Henry VIII gave it back to the Nevills.[[cite:cb08-coxe-castle]]",
        "-> person-jasper-tudor.html | Jasper Tudor, lord of Abergavenny",
        "## Sir William ap Thomas and Gwladys",
        "In St Mary’s, below the castle, lies one of the great Welsh families of the fifteenth century. In the Herbert chapel is the alabaster tomb of Sir William ap Thomas of Raglan and his wife Gwladys, the parents of William Herbert, Earl of Pembroke. He lies in full armour with his feet on a lion; she lies with two dogs at her feet, with twelve small alabaster figures holding scrolls on each side.[[cite:rg-coxe-abergavenny]] Gwladys was the daughter of Sir Dafydd Gam, who died at Agincourt in 1415, defending the person of Henry V.[[cite:rg-coxe-abergavenny]]",
        "-> person-william-ap-thomas.html | Sir William ap Thomas",
        "-> person-gwladys.html | Gwladys, daughter of Dafydd Gam",
        "-> person-dafydd-gam.html | Dafydd Gam",
        "## The Civil War",
        "The castle still counted for something when the Civil War came. In November 1644 Colonel Progers was the king’s governor of Abergavenny.[[cite:cb08-phil-aberg]] On 1 July 1645 King Charles himself rode from Hereford to Abergavenny to meet the commissioners of Monmouthshire and the counties of South Wales and ask them for men, and two days later he went on to Raglan.[[cite:cb08-phil-aberg]]",
        "## The Ruins on the Hill",
        "When William Coxe came in 1801, the castle was a ruin, but a great one. He found two courts, one turned into a kitchen garden, with the gateway and parts of the walls still standing. On the edge of the rise over the Usk stood a pointed doorway, a high round tower and part of a five-sided tower, and to the south-east was a mound ringed by a ditch, with the footings of a building on top, which he took to be the keep.[[cite:cb08-coxe-castle]] Down in the town the western gate of the old walls, Tudor’s Gate, still stood, with the groove of its portcullis.[[cite:cb08-coxe-castle]]",
        "By 1848, Samuel Lewis wrote, the outer walls were all that was left, walls he thought of the time of Henry II, and within them a neat modern house had been built.[[cite:cb08-lewis-aberg]]",
        "From the walls you can still look out over the Usk to the Blorenge and the Sugar Loaf, as Coxe did.[[cite:cb08-coxe-castle]] It is a quiet place now. But it was here that the people of Upper Gwent were betrayed, and here that their sons came back over the wall at dawn, and the longbowmen of Gwent left their arrows in the oak of the gate.[[cite:b3f-brut-1175,t3c-gerald-abergavenny]]",
        "## More to Read",
        "-> town-abergavenny.html | The town of Abergavenny",
        "-> place-caerleon.html | Caerleon, home of Iorwerth ab Owain",
        "-> event-the-first-eisteddfod.html | The Lord Rhys’s festival at Cardigan, 1176",
    ],
    cy=[
        "Saif Castell y Fenni ar godiad serth uwchben afon Wysg, ar gwr y dref, lle mae mynyddoedd Gwent yn dod i ben a’r dyffryn yn agor tua Lloegr.[[cite:cb08-lewis-aberg,cb08-coxe-castle]] Dyma ben arglwyddiaeth Normanaidd Gwent Uwch Coed, ac am ddau gan mlynedd bu’r Cymry ac arglwyddi’r Mers yn ymladd amdano.[[cite:f2c-lloyd2-hamelin,td2611n-lloyd2-usk]] Yn anad dim fe’i cofir am yr hyn a ddigwyddodd yma ar ddiwedd 1175, pan alwyd Seisyll ap Dyfnwal a gwŷr blaenllaw Gwent i’r castell a’u lladd, ac am y saith mlynedd wedyn, pan ddisgwyliodd Gwent, ac yna adennill y castell.[[cite:b3f-brut-1175,g1b-ab-lloyd1182]]",
        "|| Saif | Ar godiad uwchben Wysg, yn y Fenni yn Sir Fynwy[[cite:cb08-lewis-aberg]]",
        "|| Codwyd | Yn nheyrnasiad William Rufus, gan Hamelin o Ballon[[cite:f2c-lloyd2-hamelin,cb08-lewis-aberg]]",
        "|| Arglwyddiaeth | Gwent Uwch Coed[[cite:f2c-lloyd2-hamelin]]",
        "|| Enillwyd gan y Cymry | 1182, ac eto yn 1215[[cite:g1b-ab-lloyd1182,g1b-ab-lloyd1215]]",
        "|| Gweddillion | Muriau allanol, porth, tyrau a hen dwmpath y gorthwr[[cite:cb08-coxe-castle,cb08-lewis-aberg]]",
        "## Gobannium",
        "Ymhell cyn y castell, roedd gan Rufain gaer yma. Safai ar glogwyn uwchben cymer Wysg a Gafenni, ac roedd ei chyfnod cyntaf yno erbyn 60 OC. Fe’i hailgodwyd rhwng 65 a 70 OC a’i dal eto gan filwyr wedi 250 OC, ac yna daeth anheddiad sifil yn ei lle, y bu pobl yn byw ynddo hyd o leiaf ddiwedd y bedwaredd ganrif.[[cite:g09-coflein-abgfort]] Gobannium oedd enw’r gaer, o hen enw’r afon, ac mae enw’r dref ei hun, Abergafenni, yn golygu aber y Gafenni.[[cite:cb08-lewis-aberg]]",
        "Roedd traddodiad i gawr o’r enw Agros godi caer ar fryn y castell cyn i’r Normaniaid erioed ddod.[[cite:t3c-gerald-abergavenny,cb08-coxe-castle]] Nododd William Coxe, a’i hadroddodd yn 1801, fod ysgolheigion gorau’r hen iaith yn dal bod y gair cawr hefyd yn golygu tywysog. Iddo ef roedd y stori’n arwydd bod gan y Brythoniaid amddiffynfa yma ymhell cyn hynny.[[cite:cb08-coxe-castle]]",
        "## Hamelin o Ballon",
        "Normanaidd oedd y castell ei hun. Ar lannau Wysg gosododd y Brenin William Rufus ddau frawd o Ballon ym Maine: Hamelin yn y Fenni, a aeth yn ganolfan arglwyddiaeth Gwent Uwch Coed, a Winibald yng Nghaerllion.[[cite:f2c-lloyd2-hamelin]] Cododd Hamelin ei gastell ar y codiad uwchben Wysg, ac wrth ei ymyl sefydlodd briordy Benedictaidd, a roddodd i abaty Sant Vincent yn Le Mans yn ei wlad ei hun, Maine.[[cite:cb08-lewis-aberg,g1b-ab-lloyd-hamelin]] Eglwys y priordy yw eglwys y Santes Fair, eglwys tref y Fenni heddiw.[[cite:g09-cadw-stmary-abg]]",
        "Diflanna Hamelin o’r cofnodion wedi 1106, a chyn 1119 roedd Brian fitz Count wedi cymryd ei le.[[cite:g1b-ab-lloyd-hamelin]] Mae Coxe yn adrodd sut y rhoddodd Brian ei ddau fab yn y priordy ac, wrth fynd i Gaersalem, ildio’r castell i Walter o Gaerloyw. O Walter aeth i’w fab Milo, a thrwy Berta, merch Milo, i deulu Braose.[[cite:cb08-coxe-castle]] Erbyn 1175 roedd Gwent Uwch Coed yn nwylo Harri o Henffordd, un o feibion Milo.[[cite:b3f-lloyd-1175]]",
        "## Seisyll ap Dyfnwal, arglwydd Gwent Uwch Coed",
        "Ond gwlad Gymreig oedd Gwent Uwch Coed o hyd, gydag arglwyddi Cymreig. Y mwyaf ohonynt oedd Seisyll ap Dyfnwal. Roedd yn ŵr o fri mawr, wedi’i glymu drwy briodas wrth dywysogion y de. Ei wraig gyntaf oedd Dyddgu, chwaer Iorwerth ab Owain o Gaerllion, ac yn ddiweddarach priododd â Gwladus, chwaer yr Arglwydd Rhys o Ddeheubarth.[[cite:b3f-lloyd-1175,f2c-lloyd2-iorwerth]]",
        "Yn haf 1175 gwnaeth yr Arglwydd Rhys heddwch â’r Brenin Harri II. Ym mis Gorffennaf daeth â thywysogion y de at y brenin yng Nghaerloyw, yn eu plith Iorwerth ab Owain o Gaerllion a ‘Seisyll ap Dyfnwal o Went Uwch Coed, y gŵr a oedd bryd hynny’n briod â Gwladus, chwaer yr arglwydd Rhys’, a daethant adref mewn heddwch.[[cite:b3f-brut-1175,b3f-lloyd-1175]] Roedd yn ymddangos y byddai’r ffin yn dawel.",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, brawd Gwladus",
        "## Y lladdfa yn y Fenni, 1175",
        "Y gwanwyn hwnnw roedd Harri o Henffordd wedi’i ladd yng Ngwent gan Seisyll, yn rhyfel y ffin, ger Castell Arnallt. Ar ddiwedd 1175 daeth ei diroedd i’w nai, William de Braose, a dechreuodd William ei reolaeth drwy ddial.[[cite:b3f-lloyd-1175]] Galwyd Seisyll, ei fab Sieffre a gwŷr blaenllaw eraill Gwent i’r Fenni i glywed, fel y dywedwyd wrthynt, orchymyn brenhinol ynghylch dwyn arfau. Wedi iddynt ddod i mewn i’r castell, ymosodwyd arnynt a’u lladd heb y rhybudd lleiaf.[[cite:g1b-ab-lloyd1175]]",
        "Mae cronicl y tywysogion, Brut y Tywysogion, yn ei adrodd yn blaen: ‘y llas Seisyll ap Dyfnwal, drwy frad arglwydd Brycheiniog, yng nghastell y Fenni, a chydag ef Gruffudd ei fab’ a llawer o arweinwyr Gwent.[[cite:b3f-brut-1175]] Yna marchogodd gwŷr William i lys Seisyll. Daliasant Wladus ei wraig, a lladd yn ei breichiau eu mab Cadwaladr, bachgen saith oed.[[cite:b3f-brut-1175,g1b-ab-lloyd1175]]",
        "‘Ac ar y dydd hwnnw’, medd y cronicl, ‘y bu’r lladdfa druanaf ar wŷr da Gwent. Ac wedi’r brad agored a ffiaidd hwnnw, ny beidawd neb o’r Kymry ymdiret yr Ffreinc.’[[cite:b3f-brut-1175]] Ni fynnai Gerallt Gymro, a aeth heibio’r ffordd hon dair blynedd ar ddeg yn ddiweddarach, hyd yn oed ysgrifennu’r hyn a wnaed, ‘rhag i ddynion drwg gael eu denu i ddilyn yr esiampl’.[[cite:b3f-gerald-aberg]] Ysgrifennodd J. E. Lloyd, hanesydd Cymru, mai anaml y gwelodd rhyfela’r ffin ‘frad a barbareiddiwch mor ddu â hyn’.[[cite:b3f-lloyd-1175]]",
        "Roedd y gwŷr a fu farw yn y Fenni wedi dod yn ddidwyll, dan heddwch brenin a wnaed gan yr Arglwydd Rhys ychydig fisoedd ynghynt. Cadwyd eu henwau yng Ngwent, ac nid anghofiodd gwŷr Gwent amdanynt.[[cite:b3f-lloyd-1175]]",
        "-> battle-abergavenny.html | Y Fenni, 1175: Seisyll ap Dyfnwal a gwŷr Gwent",
        "## Gwent yn cofio, 1182",
        "Saith mlynedd yn ddiweddarach daeth meibion ac wyrion y meirw am y castell. Dan arweiniad tylwyth Seisyll ei hun, buont yn llechu yn nrysni tew’r ffosydd a blino gwyliadwriaeth y cwnstabl.[[cite:g1b-ab-lloyd1182]] Y diwrnod cynt roedd un ohonynt, Seisyll ab Eudaf, wedi nodi cornel isaf y mur. Ar doriad gwawr dringasant drosto, cipio’r castell a’i losgi, y cyfan ond y tŵr mawr.[[cite:t3c-gerald-abergavenny,g1b-ab-lloyd1182]]",
        "Nid oeddent wedi gorffen. Yn fuan wedyn cawsant Ranulf Poer, siryf Swydd Henffordd, a fu â rhan flaenllaw yn lladdfa 1175, yn helpu William de Braose i godi castell newydd yn Llanddingad ar afon Troddi. Unwaith eto trawsant ar doriad gwawr. Lladdwyd Ranulf, gyda naw o brif wŷr Henffordd, a phrin y dihangodd William ei hun.[[cite:g1b-ab-lloyd1182,b3f-gerald-aberg]] Er i ustus y brenin ddod â milwyr newydd, ysgrifennodd Lloyd, ‘arhosodd bri a gogoniant y dydd gyda’r Cymry’.[[cite:b3f-lloyd-1175]] Gwelodd Gerallt wers ynddo: gellir gohirio cosb drygioni, ond ni ellir ei hosgoi.[[cite:b3f-gerald-aberg]]",
        "## Saethwyr bwa hir Gwent",
        "Yn 1188 daeth Gerallt i’r Fenni eto, yn marchogaeth gyda’r Archesgob Baldwin i bregethu’r Groesgad. Pregethwyd yn y dref a chymerodd llawer y groes, ac ar y ffordd i Frynbuga cymerodd uchelwr o’r wlad, Arthen, hi gan yr archesgob ei hun.[[cite:t3c-gerald-abergavenny]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "Ysgrifennodd Gerallt fod gwŷr Gwent yn fwy cyfarwydd â rhyfel, yn enwocach am eu dewrder ac yn fwy medrus gyda’r bwa na rhai unrhyw ran arall o Gymru.[[cite:bt-gerald-bow]] Pan gipiasant y castell ddiwethaf, meddai, aeth eu saethau’n syth drwy borth derw’r tŵr, a oedd yn bedwar bys o drwch, a gadawyd y saethau yn y porth yn goffadwriaeth. Adroddodd William de Braose ei hun am farchog a drawyd gan un saeth a aeth drwy ei glun, ei arfwisg a’i gyfrwy, ac i mewn i’w geffyl.[[cite:bt-gerald-bow,t3c-gerald-abergavenny]]",
        "Nid o gorn, ifori nac ywen y gwnaed eu bwâu hir, meddai Gerallt, ond o lwyfen wyllt: garw a heb eu llyfnhau, ond cadarn, wedi’u gwneud nid i saethu ymhell ond i daro’n galed iawn yn agos.[[cite:bt-gerald-bow]] Felly mae gan y Fenni ei lle ei hun yn stori bwa hir y Cymry.",
        "## Cwymp teulu Braose",
        "Ni ddaeth William de Braose i ben yn dda. Yn 1210 torrodd ei ffrae â’r Brenin John ef; ffodd yn herwr i Ffrainc a marw yno yn 1211, tra bu farw ei wraig Matilda a’u mab hynaf mewn daeargell yn Windsor.[[cite:td2611n-lloyd2-braose,g1b-ab-lloyd1215]] Galwodd Coxe, yn adrodd y stori yn 1801, hyn yn ddial am yr hyn a wnaed yn y Fenni.[[cite:cb08-coxe-castle]]",
        "Yn 1215 enillodd y Cymry’r castell eto. Anfonodd Giles, mab William ac esgob Henffordd, ei frawd Reginald i’r Mers i ymuno â’r Cymry mewn ymosodiad ar gwnstabliaid y brenin, ac felly yr enillwyd Pencelli, y Fenni, y Castell Gwyn ac Ynysgynwraidd.[[cite:g1b-ab-lloyd1215]] Ysgrifennodd Samuel Lewis mai Llywelyn, Tywysog Cymru, a warchaeodd ar y Fenni a’i chipio y flwyddyn honno.[[cite:cb08-lewis-aberg]] Ym mlwyddyn fawr Llywelyn ab Iorwerth, roedd castell y lladdfa yn nwylo’r Cymry.",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> place-white-castle.html | Y Castell Gwyn, a enillwyd yr un flwyddyn",
        "## Ar ffin y tywysogion",
        "Yn 1230 rhannwyd tiroedd Braose rhwng pedair merch, a rhoddwyd Gwent Uwch Coed a’r Fenni i Efa, gwraig William Cantilupe.[[cite:td2611n-lloyd2-usk]] Ei bedd hi yw’r hynaf o’r cofebau niferus yn eglwys y Santes Fair.[[cite:g09-nct-abg]] Dair blynedd yn ddiweddarach, yn 1233, cododd Richard Marshal, Iarll Penfro, yn erbyn Harri III gyda Llywelyn o’i blaid. Enillodd yr iarll y Fenni, Casnewydd a Threfynwy, ac ar doriad gwawr ar 11 Tachwedd trawodd ar wersyll y brenin yn y Grysmwnt.[[cite:td2611n-lloyd2-usk]]",
        "-> battle-grosmont.html | Y Grysmwnt, 1233",
        "Genhedlaeth yn ddiweddarach daeth y tywysogion yn nes eto. Ar ddiwedd 1262 roedd holl Frycheiniog wrth draed Llywelyn ap Gruffudd, a chariwyd ei faner i lawr Wysg nes bod ei ffin ychydig filltiroedd yn unig o’r Fenni. Yn gynnar yn 1263 cyrhaeddodd llu Cymreig dan Ronw ab Ednyfed a thywysogion y de y dref, a dim ond amddiffyn cadarn gan Peter de Montfort a’i rhwystrodd rhag ysgubo dros feysydd teg Gwent.[[cite:td2611n-lloyd2-usk]]",
        "## Arglwyddi teulu Hastings",
        "Aeth y castell o deulu Cantilupe i John de Hastings. Fe’i daliai ar delerau caled: mewn unrhyw ryfel rhwng brenin Lloegr a thywysog Cymru, roedd i amddiffyn Gwent Uwch Coed ar ei gost ei hun, hyd eithaf ei allu.[[cite:cb08-coxe-castle]] Mae delw bren gerfiedig o Syr John de Hastings diweddarach, o tua 1325, yn gorwedd yn eglwys y Santes Fair o hyd.[[cite:g09-nct-abg]]",
        "Roedd teulu Hastings wedi’i glymu drwy briodas wrth dywysogion y de hefyd. Ym Mehefin 1285 priododd Rhys ap Maredudd, arglwydd Dryslwyn ac etifedd yr Arglwydd Rhys, ag Ada, chwaer John de Hastings, arglwydd y Fenni, a rhoddodd John iddo gastell Emlyn.[[cite:b3g-morris-dryslwyn]]",
        "-> place-dryslwyn.html | Dryslwyn, castell Rhys ap Maredudd",
        "## Ieirll a dug Tuduraidd",
        "Yn yr Oesoedd Canol diweddar aeth y castell drwy rai o deuluoedd mwyaf Lloegr. Galwyd Syr William Beauchamp, arglwydd y Fenni, i’r senedd yn 1392 a’i wneud yn ustus De Cymru am oes, ac ar ei ôl aeth yr arglwyddiaeth i ieirll Warwick.[[cite:cb08-coxe-castle]] Pan enillodd Harri Tudur y goron, rhoddodd y castell a’r arglwyddiaeth i’w ewythr, Siasbar Tudur, Dug Bedford, a wnaeth gymaint i’w osod ar yr orsedd. Pan fu farw Siasbar yn 1495 aeth y castell yn ôl i’r Goron, a rhoddodd Harri VIII ef yn ôl i deulu Nevill.[[cite:cb08-coxe-castle]]",
        "-> person-jasper-tudor.html | Siasbar Tudur, arglwydd y Fenni",
        "## Syr Wiliam ap Thomas a Gwladys",
        "Yn eglwys y Santes Fair, islaw’r castell, gorwedd un o deuluoedd Cymreig mawr y bymthegfed ganrif. Yng nghapel Herbert mae beddrod alabastr Syr Wiliam ap Thomas o Raglan a’i wraig Gwladys, rhieni William Herbert, Iarll Penfro. Gorwedd ef mewn arfwisg lawn a’i draed ar lew; gorwedd hi gyda dau gi wrth ei thraed, gyda deuddeg o ffigurau alabastr bychain yn dal sgroliau ar bob ochr.[[cite:rg-coxe-abergavenny]] Merch Syr Dafydd Gam oedd Gwladys, a fu farw yn Agincourt yn 1415, yn amddiffyn person Harri V.[[cite:rg-coxe-abergavenny]]",
        "-> person-william-ap-thomas.html | Syr Wiliam ap Thomas",
        "-> person-gwladys.html | Gwladys, merch Dafydd Gam",
        "-> person-dafydd-gam.html | Dafydd Gam",
        "## Y Rhyfel Cartref",
        "Roedd y castell yn dal i gyfrif pan ddaeth y Rhyfel Cartref. Yn Nhachwedd 1644 y Cyrnol Progers oedd llywodraethwr y brenin yn y Fenni.[[cite:cb08-phil-aberg]] Ar 1 Gorffennaf 1645 marchogodd y Brenin Siarl ei hun o Henffordd i’r Fenni i gyfarfod comisiynwyr Sir Fynwy a siroedd De Cymru a gofyn iddynt am wŷr, a deuddydd yn ddiweddarach aeth ymlaen i Raglan.[[cite:cb08-phil-aberg]]",
        "## Yr adfeilion ar y bryn",
        "Pan ddaeth William Coxe yn 1801, adfail oedd y castell, ond adfail mawr. Cafodd ddau gwrt, un wedi’i droi’n ardd lysiau, gyda’r porth a rhannau o’r muriau’n dal i sefyll. Ar ymyl y codiad uwchben Wysg safai drws bwaog pigfain, tŵr crwn uchel a rhan o dŵr pumochrog, ac i’r de-ddwyrain roedd twmpath â ffos o’i amgylch, gyda sylfeini adeilad ar ei ben, a dybiai ef oedd y gorthwr.[[cite:cb08-coxe-castle]] I lawr yn y dref safai porth gorllewinol yr hen furiau, Porth Tudur, o hyd, â rhych ei phorthcwlis.[[cite:cb08-coxe-castle]]",
        "Erbyn 1848, ysgrifennodd Samuel Lewis, y muriau allanol oedd y cyfan a oedd ar ôl, muriau a dybiai ef oedd o gyfnod Harri II, ac o’u mewn roedd tŷ modern twt wedi’i godi.[[cite:cb08-lewis-aberg]]",
        "O’r muriau gallwch edrych o hyd dros Wysg at y Blorens a Phen-y-fâl, fel y gwnaeth Coxe.[[cite:cb08-coxe-castle]] Lle tawel ydyw bellach. Ond yma y bradychwyd pobl Gwent Uwch Coed, ac yma y daeth eu meibion yn ôl dros y mur ar doriad gwawr, ac y gadawodd saethwyr bwa hir Gwent eu saethau yn nerw’r porth.[[cite:b3f-brut-1175,t3c-gerald-abergavenny]]",
        "## Rhagor i’w ddarllen",
        "-> town-abergavenny.html | Tref y Fenni",
        "-> place-caerleon.html | Caerllion, cartref Iorwerth ab Owain",
        "-> event-the-first-eisteddfod.html | Gŵyl yr Arglwydd Rhys yn Aberteifi, 1176",
    ])


LONG["dryslwyn"] = dict(
    en=[
        "Castell Dryslwyn crowns a steep, lonely hill that rises straight out of the flat meadows of the Tywi, five miles west of Llandeilo, on the way down the valley to Carmarthen.[[cite:lp-dryslwyn-coflein,g77-castlewales-dryslwyn]] It was built in the 1220s by a prince of Deheubarth, a son of the Lord Rhys, and it grew to be the largest castle in Wales built by a Welsh lord.[[cite:g05-cadw-dryslwyn]] For three generations it was the home and seat of the princes of the Tywi valley, and in 1287 it stood one of the greatest sieges ever laid in Wales.[[cite:g06-cadw-lb-dryslwyn,g19-cadw-dryslwyn-visit]] Cadw lists it at Grade I, as one of the most important medieval castles built for a Welsh lord.[[cite:g06-cadw-lb-dryslwyn]]",
        "|| Stands | On a lone hill above the Tywi, 5 miles west of Llandeilo[[cite:g77-castlewales-dryslwyn]]",
        "|| Built | 1220s, by Rhys Gryg, son of the Lord Rhys[[cite:g05-cadw-dryslwyn,g06-cadw-lb-dryslwyn]]",
        "|| Lords | Rhys Gryg, Maredudd ap Rhys and Rhys ap Maredudd[[cite:g06-cadw-lb-dryslwyn]]",
        "|| Wards | Three walled courts, with a walled town below[[cite:lp-dryslwyn-coflein,t3e-coflein-dryslwyn]]",
        "|| Listed | Grade I[[cite:g06-cadw-lb-dryslwyn]]",
        "## The Hill in the Valley",
        "There could hardly be a stronger place. Dryslwyn sits on a rocky knoll of extraordinary strength, rising abruptly from the floodplain of the Tywi.[[cite:g77-castlewales-dryslwyn,lp-dryslwyn-coflein]] Roman things found on the hill hint that people lived here long before the castle.[[cite:t3e-coflein-dryslwyn]] A few miles up the valley stands Dinefwr, the ancient royal seat of Deheubarth, and from the top of Dryslwyn the whole broad valley of the Tywi, the heart of the old kingdom, lies open below.[[cite:g05-cadw-dryslwyn]]",
        "-> place-dinefwr.html | Dinefwr, the royal seat of Deheubarth",
        "## Rhys Gryg Builds a Castle",
        "Dryslwyn was the work of Rhys Gryg, one of the sons of the Lord Rhys. In 1216 he was given Ystrad Tywi, with the ancient royal seat of Dinefwr, and in the 1220s he built his new castle on the hill downstream.[[cite:g05-cadw-dryslwyn,g06-cadw-lb-dryslwyn]] The first castle was a great round tower and a princely house within a strongly walled court.[[cite:lp-dryslwyn-coflein]] The round tower had a flared base, and the court followed the shape of the hilltop, with a great hall and, beside it, a small stone building that was probably the kitchen.[[cite:g77-abandoned-tywi,g77-castlewales-dryslwyn]]",
        "Its plan is so like Dinefwr’s, a round keep and a walled ward holding a great hall, that the same Welsh prince must have planned both.[[cite:g77-castlewales-dryslwyn]] The two castles stood guard over the same valley, a few miles apart, and together they held the heart of Deheubarth for its princes. The first sure record of Dryslwyn by name comes in 1246, in the Annales Cambriae.[[cite:g77-castlewales-dryslwyn]]",
        "-> person-rhys-gryg.html | Rhys Gryg, who built Dryslwyn",
        "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, who built its second hall",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, his father",
        "## Maredudd ap Rhys and His Court",
        "In 1233 the castle passed to Rhys Gryg’s son, Maredudd ap Rhys. He built a second hall and a middle ward, and he made Dryslwyn the headquarters from which he ruled his lands in Ystrad Tywi.[[cite:g05-cadw-dryslwyn]] Dryslwyn was now a prince’s court, with its halls on the hilltop and the river below.",
        "Maredudd was a soldier too. In the summer of 1257 the king’s men set out from Carmarthen under Stephen Bauzan to take the valley of the Tywi. When they came before Dinefwr on 31 May, they found the hills around held by a still larger force under Maredudd ap Rhys and Maredudd ab Owain, who harried them with spears and arrows all through the Friday.[[cite:cb08-lloyd-cymerau]] On the Saturday the English began to fall back, and the retreat became a rout. At a place called Cymerau, probably where the Cothi meets the Tywi, a few miles below Dryslwyn, the Welsh fell on them, and the whole army and its leader were overwhelmed.[[cite:cb08-lloyd-cymerau]] J. E. Lloyd called it ‘so crushing a defeat of the English in the valley of the Towy’ that it stung Henry III into action.[[cite:cb08-lloyd-cymerau]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
        "Maredudd died in his own castle in the summer of 1271. The chronicle of the princes records it: Maredudd, son of Rhys Gryg, died ‘in the castle at Dryslwyn, and was buried at Whitland, in the great church, on the steps in front of the high altar’.[[cite:cb08-brut-1271,t3e-lloyd-dryslwyn-1271]] His heir was his son, Rhys.[[cite:t3e-lloyd-dryslwyn-1271]]",
        "The same chronicle says that three weeks later young Rhys, son of Rhys Mechyll and grandson of Rhys Gryg, died in the castle of Dinefwr and was buried at Talley.[[cite:cb08-brut-1271]] In one summer the two castles of the Tywi lost their lords, and the chronicle of the princes kept both their names.",
        "-> town-whitland.html | Whitland, where Maredudd was buried",
        "## Rhys ap Maredudd, Lord of Ystrad Tywi",
        "Rhys ap Maredudd was the great-grandson of the Lord Rhys, and he held Dryslwyn from 1271.[[cite:g06-cadw-lb-dryslwyn,g19-dwb-rhysapm]] Under him the castle was made larger again. A block of apartments and a chapel were added, the gatehouse was rebuilt and an outer ward was made, and a large settlement grew up beside the castle.[[cite:g19-cadw-dryslwyn]] Two more walled courts now stepped down the north-east slopes of the hill.[[cite:lp-dryslwyn-coflein]]",
        "After 1283 Rhys was recognised as lord of Ystrad Tywi, ‘dominus de Estretewy’, and he was given the homage of the Welsh lords of north Carmarthenshire.[[cite:g19-dwb-rhysapm]] In June 1285 he married Ada, sister of John de Hastings, lord of Abergavenny, and with her he received the castle of Emlyn.[[cite:b3g-morris-dryslwyn]]",
        "-> place-abergavenny-castle.html | Abergavenny Castle, home of the Hastings family",
        "But the king’s officers pressed hard on his rights. Rhys had disputes over his powers with the justiciar of west Wales, Robert de Tibotot, and a long quarrel with John Giffard over the commote of Is Cennen. King Edward, then in Gascony, wrote promising him justice, and judges were to hear his case in May 1287. It was still not settled.[[cite:b3g-morris-dryslwyn,e5-dwb-rhys]]",
        "His grievances were old ones. Already in 1282 Llywelyn ap Gruffudd, Prince of Wales, had raised complaints on Rhys’s behalf against the royal officers in west Wales, and afterwards the officials of the shire went on troubling him.[[cite:e5-dwb-rhys]]",
        "## The Rising of 1287",
        "On 8 June 1287 Rhys rose. He overran Is Cennen and drove John Giffard back to Builth, and he took Dinefwr, Carreg Cennen and Llandovery. His men went to the very gates of Carmarthen, burned Swansea and reached as far as Llanbadarn.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]] For a few weeks the old kingdom of the Lord Rhys was in the hands of his heir again.",
        "The course of the rising is well known. The historian J. E. Morris, who worked through the records of the war, found that the facts given in the Annales Cambriae, the Welsh annals, ‘when tested by the documents, are always found to be correct’.[[cite:b3g-morris-dryslwyn]]",
        "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd",
        "-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd",
        "The crown answered with all its strength. King Edward was abroad, and the regent, his cousin Edmund, Earl of Cornwall, wrote on 14 June summoning armies to come together from Chester, Montgomery and Hereford. Within a month nearly eleven thousand foot soldiers were on the Tywi.[[cite:b3g-morris-dryslwyn]] Cadw records that eleven thousand men were sent to besiege the castle.[[cite:g19-cadw-dryslwyn-visit]]",
        "## The Siege of Dryslwyn",
        "The armies came before Dryslwyn on 15 August. Rhys did not let himself be shut up inside a castle; he took to the hills, and the castle was left to hold out without him.[[cite:b3g-morris-dryslwyn]]",
        "Then the engineers set to work. A great siege engine, a trebuchet, was built on the spot under Master Richard the Engineer of Chester, and twenty quarrymen were set to cutting stone balls for it.[[cite:g77-abandoned-tywi,b3g-morris-dryslwyn]] From 20 to 30 August the mining and battering went on, and diggers were paid to bring down the wall of the chapel.[[cite:b3g-morris-dryslwyn]]",
        "The castle fought back. Several chroniclers tell how an undermined wall fell and killed many of the knights who were attacking, William de Montchensy above all, and the troops of Herefordshire and Shropshire lost more than seven hundred men in the siege.[[cite:b3g-morris-dryslwyn]] Fresh troops came up from Gloucester, three thousand five hundred foot, on 29 August.[[cite:b3g-morris-dryslwyn]] Cadw tells how for about two weeks the siege engines and the miners wore down its defences, until they brought down a great stretch of the walls.[[cite:g19-cadw-dryslwyn-visit,e5-cadw-dryslwyn]]",
        "About 5 September the castle was taken, and on 8 September Alan Plukenet was made its keeper.[[cite:b3g-morris-dryslwyn]] Coflein calls it a desperate and famous siege.[[cite:lp-dryslwyn-coflein]] More is known of it than of almost any siege in Wales, from the writings of the time and from the ground itself: when Chris Caple dug the castle, he found the weapons, the chain mail and the missiles used in the fighting.[[cite:g77-abandoned-tywi]]",
        "## Rhys Fights On",
        "Dryslwyn had fallen, but Rhys was still free. In November he seized Emlyn and laid siege to Dinefwr, which was not relieved until 2 December.[[cite:b3g-morris-dryslwyn]] The great engine was taken from Dryslwyn to Emlyn, hauled by sixty oxen, and 480 stones were gathered for it on the beach below Cardigan. Emlyn fell on 20 January 1288.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]]",
        "Even then Rhys was not taken. He stayed free in the hills of his own country until 1291, and in 1289 the king’s men still feared he might escape to Ireland.[[cite:b3g-morris-dryslwyn,d1r-rhys-dwb]] At last he was caught, and in 1292 he was put to death at York.[[cite:g19-dwb-rhysapm]] He was the last of the princes of Deheubarth to hold Dryslwyn, and he had held out against the crown for four years.",
        "Rhys was not without friends in high places. When the king’s men feared in 1289 that he would get away to Ireland, Gilbert of Gloucester, one of the greatest lords of the March, was suspected of helping him.[[cite:d1r-rhys-dwb]]",
        "## The Lost Town",
        "Below the castle there was once a town. A walled borough on the lower summit of the hill received its charter in 1281, while Rhys ap Maredudd held the castle.[[cite:t3e-coflein-dryslwyn]] It had two gates, and by the middle of the fourteenth century there were thirty-four burgages, or town plots, inside its walls and fourteen more outside them, along Briggestrete.[[cite:t3e-coflein-dryslwyn]] The town did not last, and by the seventeenth century it had been abandoned.[[cite:t3e-coflein-dryslwyn]]",
        "## A Welsh Keeper",
        "In the fourteenth century the castle was held for the crown, but a Welshman came to keep it. Sir Rhys ap Gruffudd, of the line of Ednyfed Fychan and lord of Llansadwrn in Cantref Mawr, was ‘the wealthiest and most influential figure among the native gentry of the 14th century’. In 1322 he was made deputy justice of South Wales and keeper of Dinefwr and Dryslwyn, lord of Narberth and sheriff of Carmarthen, and so he was deeply caught up in the great crisis of 1327, when Edward II lost his throne.[[cite:e2-dwb-rhys]] For a time the two castles of the princes of Deheubarth were kept by a Welshman of the old blood.",
        "## Owain Glyndŵr at Dryslwyn",
        "The castle’s last great day came with Owain Glyndŵr. In July 1403 Owain’s army came down the Tywi valley, from Llandovery past Llandeilo, and that month he took Dryslwyn, Llansteffan and Newcastle Emlyn, and Carmarthen itself on 6 July.[[cite:gl-ogs-1403]] Dryslwyn was in the hands of the Prince of Wales once more, and he held it for some three years.[[cite:g19-cadw-dryslwyn]] Early in the fifteenth century the castle was put out of use, and slowly it fell to ruin.[[cite:g19-cadw-dryslwyn,lp-dryslwyn-coflein]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> event-glyndwrs-rising.html | Owain Glyndŵr’s rising",
        "That summer of 1403 was one of the high points of the rising. Owain had come down the valley after besieging Llandovery; at Llandeilo he joined Henry Dwn, who had attacked Dinefwr, and on 5 July he and eight hundred men attacked Carreg Cennen. After 12 July, with Carmarthen won, he visited Hopcyn ap Tomas ab Einion, a ‘master of Brut’, to hear what the old prophecies held. By December 1403 he held almost all of Wales.[[cite:gl-ogs-1403]]",
        "## The Valley Around",
        "The view from the walls takes in some of the loveliest country in Wales. Across the river rises Grongar Hill, crowned by a large hillfort of the Iron Age, which may once have been the centre of a wide territory. At its foot stands Aberglasne, later the home of the Dyer family, and in 1726 John Dyer made the hill the subject of his famous poem Grongar Hill, an early celebration of the Romantic.[[cite:g73-dat-llangathen]]",
        "On the hill above Llanarthne stands Paxton’s Tower, a folly built from 1805 to 1809 for Sir William Paxton of Middleton Hall by Samuel Pepys Cockerell, in honour of Nelson and his victories. Its inscriptions are in English, Latin and Welsh, and it is a landmark for miles around.[[cite:g06-cadw-pg-paxton,g06-cadw-lb-paxton]] It is in the care of the National Trust, and from it there are fine views over the valley and Dryslwyn Castle; Paxton’s old estate is now the National Botanic Garden of Wales.[[cite:g06-walesonline-paxton]]",
        "## Castell Dryslwyn Today",
        "The castle has been dug and its walls made safe for visitors.[[cite:e5-coflein-dryslwyn]] Cadw cares for it, and it is open all year, beside the B4297 five miles west of Llandeilo. The climb from the car park is steep, but the view from the top repays it.[[cite:g19-cadw-dryslwyn-visit,g77-castlewales-dryslwyn]] Cadw now uses its Welsh name, Castell Dryslwyn, in English too.[[cite:g77-gov-cadwnames]]",
        "The most striking part still standing is the outer face of the great apartments, high above the river.[[cite:lp-dryslwyn-coflein]] Stand there, and the whole story lies around you: Dinefwr up the valley, the meadows where Maredudd’s men broke the king’s army at Cymerau, and the hill that Rhys ap Maredudd held for the old house of the Lord Rhys.[[cite:g05-cadw-dryslwyn,cb08-lloyd-cymerau,g19-dwb-rhysapm]]",
        "## More to Read",
        "-> kings-deheubarth.html | The kingdom of Deheubarth",
        "-> town-llandeilo.html | Llandeilo",
        "-> town-newcastle-emlyn.html | Newcastle Emlyn, Rhys’s last stronghold",
        "-> place-carmarthen-castle.html | Carmarthen Castle",
    ],
    cy=[
        "Mae Castell Dryslwyn yn coroni bryn serth, unig sy’n codi’n syth o ddolydd gwastad Tywi, bum milltir i’r gorllewin o Landeilo, ar y ffordd i lawr y dyffryn i Gaerfyrddin.[[cite:lp-dryslwyn-coflein,g77-castlewales-dryslwyn]] Fe’i codwyd yn yr 1220au gan un o dywysogion Deheubarth, un o feibion yr Arglwydd Rhys, a thyfodd i fod y castell mwyaf yng Nghymru a godwyd gan arglwydd Cymreig.[[cite:g05-cadw-dryslwyn]] Am dair cenhedlaeth bu’n gartref ac yn llys i dywysogion dyffryn Tywi, ac yn 1287 safodd un o’r gwarchaeau mwyaf a osodwyd erioed yng Nghymru.[[cite:g06-cadw-lb-dryslwyn,g19-cadw-dryslwyn-visit]] Mae Cadw yn ei restru’n Radd I, fel un o’r cestyll canoloesol pwysicaf a godwyd i arglwydd Cymreig.[[cite:g06-cadw-lb-dryslwyn]]",
        "|| Saif | Ar fryn unig uwchben Tywi, 5 milltir i’r gorllewin o Landeilo[[cite:g77-castlewales-dryslwyn]]",
        "|| Codwyd | Yr 1220au, gan Rys Gryg, mab yr Arglwydd Rhys[[cite:g05-cadw-dryslwyn,g06-cadw-lb-dryslwyn]]",
        "|| Arglwyddi | Rhys Gryg, Maredudd ap Rhys a Rhys ap Maredudd[[cite:g06-cadw-lb-dryslwyn]]",
        "|| Wardiau | Tri chwrt caerog, gyda thref gaerog islaw[[cite:lp-dryslwyn-coflein,t3e-coflein-dryslwyn]]",
        "|| Rhestredig | Gradd I[[cite:g06-cadw-lb-dryslwyn]]",
        "## Y bryn yn y dyffryn",
        "Prin y gallai fod lle cryfach. Saif Dryslwyn ar gnwc creigiog o gryfder rhyfeddol, yn codi’n sydyn o orlifdir Tywi.[[cite:g77-castlewales-dryslwyn,lp-dryslwyn-coflein]] Mae pethau Rhufeinig a gafwyd ar y bryn yn awgrymu bod pobl yn byw yma ymhell cyn y castell.[[cite:t3e-coflein-dryslwyn]] Ychydig filltiroedd i fyny’r dyffryn saif Dinefwr, hen lys brenhinol Deheubarth, ac o ben Dryslwyn mae holl ddyffryn llydan Tywi, calon yr hen deyrnas, yn agored islaw.[[cite:g05-cadw-dryslwyn]]",
        "-> place-dinefwr.html | Dinefwr, llys brenhinol Deheubarth",
        "## Rhys Gryg yn codi castell",
        "Gwaith Rhys Gryg, un o feibion yr Arglwydd Rhys, oedd Dryslwyn. Yn 1216 cafodd Ystrad Tywi, gyda hen lys brenhinol Dinefwr, ac yn yr 1220au cododd ei gastell newydd ar y bryn i lawr yr afon.[[cite:g05-cadw-dryslwyn,g06-cadw-lb-dryslwyn]] Tŵr crwn mawr a phlasty tywysogaidd o fewn cwrt caerog cryf oedd y castell cyntaf.[[cite:lp-dryslwyn-coflein]] Roedd gwaelod y tŵr crwn ar ledu, a dilynai’r cwrt ffurf pen y bryn, gyda neuadd fawr ac, wrth ei hymyl, adeilad carreg bychan a oedd yn gegin mae’n debyg.[[cite:g77-abandoned-tywi,g77-castlewales-dryslwyn]]",
        "Mae ei gynllun mor debyg i un Dinefwr, gorthwr crwn a ward gaerog yn dal neuadd fawr, nes bod rhaid mai’r un tywysog Cymreig a gynlluniodd y ddau.[[cite:g77-castlewales-dryslwyn]] Safai’r ddau gastell yn gwarchod yr un dyffryn, ychydig filltiroedd ar wahân, a gyda’i gilydd daliasant galon Deheubarth i’w thywysogion. Daw’r cofnod sicr cyntaf o Ddryslwyn wrth ei enw yn 1246, yn yr Annales Cambriae.[[cite:g77-castlewales-dryslwyn]]",
        "-> person-rhys-gryg.html | Rhys Gryg, a gododd Ddryslwyn",
        "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, a gododd ei ail neuadd",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, ei dad",
        "## Maredudd ap Rhys a’i lys",
        "Yn 1233 aeth y castell i fab Rhys Gryg, Maredudd ap Rhys. Cododd ail neuadd a ward ganol, a gwnaeth Ddryslwyn yn bencadlys lle y rheolai ei diroedd yn Ystrad Tywi.[[cite:g05-cadw-dryslwyn]] Roedd Dryslwyn bellach yn llys tywysog, gyda’i neuaddau ar ben y bryn a’r afon islaw.",
        "Milwr oedd Maredudd hefyd. Yn haf 1257 cychwynnodd gwŷr y brenin o Gaerfyrddin dan Stephen Bauzan i gipio dyffryn Tywi. Pan ddaethant gerbron Dinefwr ar 31 Mai, cawsant y bryniau o amgylch yn nwylo llu mwy fyth dan Faredudd ap Rhys a Maredudd ab Owain, a’u blinodd â gwaywffyn a saethau drwy’r dydd Gwener.[[cite:cb08-lloyd-cymerau]] Ddydd Sadwrn dechreuodd y Saeson gilio, a throdd yr enciliad yn ffoi. Mewn lle o’r enw Cymerau, lle mae Cothi’n cyfarfod â Thywi mae’n debyg, ychydig filltiroedd islaw Dryslwyn, trawodd y Cymry arnynt, a gorchfygwyd y fyddin gyfan a’i harweinydd.[[cite:cb08-lloyd-cymerau]] Galwodd J. E. Lloyd ef yn ‘orchfygiad mor llethol ar y Saeson yn nyffryn Tywi’ nes cymell Harri III i weithredu.[[cite:cb08-lloyd-cymerau]]",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
        "Bu farw Maredudd yn ei gastell ei hun yn haf 1271. Mae cronicl y tywysogion yn ei gofnodi: bu farw Maredudd ap Rhys Gryg ‘yng nghastell y Dryslwyn, ac y claddwyd yn y Tŷ Gwyn, yn yr eglwys fawr ar y grisiau o flaen yr allor fawr’.[[cite:cb08-brut-1271,t3e-lloyd-dryslwyn-1271]] Ei etifedd oedd ei fab, Rhys.[[cite:t3e-lloyd-dryslwyn-1271]]",
        "Mae’r un cronicl yn adrodd i Rys ieuanc, mab Rhys Mechyll ac ŵyr Rhys Gryg, farw dair wythnos yn ddiweddarach yng nghastell Dinefwr a’i gladdu yn Nhalyllychau.[[cite:cb08-brut-1271]] Mewn un haf collodd dau gastell Tywi eu harglwyddi, a chadwodd cronicl y tywysogion enwau’r ddau.",
        "-> town-whitland.html | Hendy-gwyn, lle claddwyd Maredudd",
        "## Rhys ap Maredudd, arglwydd Ystrad Tywi",
        "Roedd Rhys ap Maredudd yn or-ŵyr i’r Arglwydd Rhys, a daliodd Ddryslwyn o 1271.[[cite:g06-cadw-lb-dryslwyn,g19-dwb-rhysapm]] Dano ef helaethwyd y castell eto. Ychwanegwyd bloc o ystafelloedd a chapel, ailgodwyd y porthdy a gwnaed ward allanol, a thyfodd anheddiad mawr wrth ymyl y castell.[[cite:g19-cadw-dryslwyn]] Camai dau gwrt caerog arall bellach i lawr llethrau gogledd-ddwyreiniol y bryn.[[cite:lp-dryslwyn-coflein]]",
        "Wedi 1283 cydnabuwyd Rhys yn arglwydd Ystrad Tywi, ‘dominus de Estretewy’, a rhoddwyd iddo wrogaeth arglwyddi Cymreig gogledd Sir Gaerfyrddin.[[cite:g19-dwb-rhysapm]] Ym Mehefin 1285 priododd ag Ada, chwaer John de Hastings, arglwydd y Fenni, a chyda hi cafodd gastell Emlyn.[[cite:b3g-morris-dryslwyn]]",
        "-> place-abergavenny-castle.html | Castell y Fenni, cartref teulu Hastings",
        "Ond pwysai swyddogion y brenin yn drwm ar ei hawliau. Roedd gan Rys anghydfod am ei bwerau ag ustus gorllewin Cymru, Robert de Tibotot, a ffrae hir â John Giffard ynghylch cwmwd Is Cennen. Ysgrifennodd y Brenin Edward, a oedd yng Ngasgwyn bryd hynny, gan addo cyfiawnder iddo, ac roedd barnwyr i wrando ei achos ym Mai 1287. Nid oedd wedi’i setlo o hyd.[[cite:b3g-morris-dryslwyn,e5-dwb-rhys]]",
        "Hen gwynion oedd ei gwynion. Eisoes yn 1282 roedd Llywelyn ap Gruffudd, Tywysog Cymru, wedi codi cwynion ar ran Rhys yn erbyn swyddogion y brenin yng ngorllewin Cymru, ac wedi hynny daliodd swyddogion y sir i’w flino.[[cite:e5-dwb-rhys]]",
        "## Gwrthryfel 1287",
        "Ar 8 Mehefin 1287 cododd Rhys. Goresgynnodd Is Cennen a gyrru John Giffard yn ôl i Lanfair-ym-Muallt, a chipiodd Ddinefwr, Carreg Cennen a Llanymddyfri. Aeth ei wŷr at union byrth Caerfyrddin, llosgi Abertawe a chyrraedd cyn belled â Llanbadarn.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]] Am ychydig wythnosau roedd hen deyrnas yr Arglwydd Rhys yn nwylo’i etifedd eto.",
        "Mae hynt y gwrthryfel yn hysbys iawn. Cafodd yr hanesydd J. E. Morris, a aeth drwy gofnodion y rhyfel, fod y ffeithiau a roddir yn yr Annales Cambriae, y cronicl Cymreig, ‘o’u profi yn erbyn y dogfennau, bob amser yn gywir’.[[cite:b3g-morris-dryslwyn]]",
        "-> person-rhys-ap-maredudd.html | Rhys ap Maredudd",
        "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd",
        "Atebodd y Goron â’i holl nerth. Roedd y Brenin Edward dramor, ac ysgrifennodd y rhaglaw, ei gefnder Edmwnd, Iarll Cernyw, ar 14 Mehefin yn galw byddinoedd i ddod ynghyd o Gaer, Trefaldwyn a Henffordd. O fewn mis roedd bron un fil ar ddeg o draedfilwyr ar Dywi.[[cite:b3g-morris-dryslwyn]] Mae Cadw yn cofnodi i un fil ar ddeg o wŷr gael eu hanfon i warchae ar y castell.[[cite:g19-cadw-dryslwyn-visit]]",
        "## Gwarchae Dryslwyn",
        "Daeth y byddinoedd gerbron Dryslwyn ar 15 Awst. Ni adawodd Rhys iddo’i hun gael ei gau i mewn mewn castell; aeth i’r bryniau, a gadawyd y castell i ddal allan hebddo.[[cite:b3g-morris-dryslwyn]]",
        "Yna aeth y peirianwyr ati. Codwyd peiriant gwarchae mawr, trebuchet, yn y fan a’r lle dan Feistr Richard y Peiriannydd o Gaer, a gosodwyd ugain o chwarelwyr i dorri peli carreg iddo.[[cite:g77-abandoned-tywi,b3g-morris-dryslwyn]] O 20 hyd 30 Awst aeth y cloddio a’r hyrddio yn eu blaen, a thalwyd cloddwyr i ddymchwel mur y capel.[[cite:b3g-morris-dryslwyn]]",
        "Ymladdodd y castell yn ôl. Mae sawl croniclwr yn adrodd sut y syrthiodd mur a danseiliwyd a lladd llawer o’r marchogion a oedd yn ymosod, William de Montchensy yn anad neb, a chollodd milwyr Swydd Henffordd a Swydd Amwythig fwy na saith gant o wŷr yn y gwarchae.[[cite:b3g-morris-dryslwyn]] Daeth milwyr newydd o Gaerloyw, tair mil a hanner o draedfilwyr, ar 29 Awst.[[cite:b3g-morris-dryslwyn]] Mae Cadw yn adrodd sut y bu’r peiriannau gwarchae a’r cloddwyr am tua phythefnos yn treulio’i amddiffynfeydd, nes dymchwel darn mawr o’r muriau.[[cite:g19-cadw-dryslwyn-visit,e5-cadw-dryslwyn]]",
        "Tua 5 Medi cipiwyd y castell, ac ar 8 Medi gwnaed Alan Plukenet yn geidwad arno.[[cite:b3g-morris-dryslwyn]] Mae Coflein yn ei alw’n warchae enbyd ac enwog.[[cite:lp-dryslwyn-coflein]] Gwyddys mwy amdano nag am bron unrhyw warchae yng Nghymru, o ysgrifau’r cyfnod ac o’r ddaear ei hun: pan gloddiodd Chris Caple y castell, cafodd yr arfau, y llurigau cadwyn a’r taflegrau a ddefnyddiwyd yn yr ymladd.[[cite:g77-abandoned-tywi]]",
        "## Rhys yn ymladd ymlaen",
        "Roedd Dryslwyn wedi syrthio, ond roedd Rhys yn rhydd o hyd. Ym mis Tachwedd cipiodd Emlyn a gwarchae ar Ddinefwr, na chafodd ei rhyddhau tan 2 Rhagfyr.[[cite:b3g-morris-dryslwyn]] Aed â’r peiriant mawr o Ddryslwyn i Emlyn, wedi’i lusgo gan drigain o ychen, a chasglwyd 480 o gerrig iddo ar y traeth islaw Aberteifi. Syrthiodd Emlyn ar 20 Ionawr 1288.[[cite:b3g-morris-dryslwyn,g19-dwb-rhysapm]]",
        "Hyd yn oed wedyn ni ddaliwyd Rhys. Arhosodd yn rhydd ym mryniau ei wlad ei hun hyd 1291, ac yn 1289 roedd gwŷr y brenin yn dal i ofni y gallai ddianc i Iwerddon.[[cite:b3g-morris-dryslwyn,d1r-rhys-dwb]] O’r diwedd fe’i daliwyd, ac yn 1292 fe’i rhoddwyd i farwolaeth yng Nghaerefrog.[[cite:g19-dwb-rhysapm]] Ef oedd yr olaf o dywysogion Deheubarth i ddal Dryslwyn, ac roedd wedi dal allan yn erbyn y Goron am bedair blynedd.",
        "Nid oedd Rhys heb gyfeillion mewn mannau uchel. Pan ofnai gwŷr y brenin yn 1289 y byddai’n dianc i Iwerddon, amheuid bod Gilbert o Gaerloyw, un o arglwyddi mwyaf y Mers, yn ei helpu.[[cite:d1r-rhys-dwb]]",
        "## Y dref goll",
        "Islaw’r castell bu tref unwaith. Cafodd bwrdeistref gaerog ar gopa isaf y bryn ei siarter yn 1281, tra daliai Rhys ap Maredudd y castell.[[cite:t3e-coflein-dryslwyn]] Roedd ganddi ddau borth, ac erbyn canol y bedwaredd ganrif ar ddeg roedd tri deg a phedair o fwrdeisiaethau, neu leiniau tref, o fewn ei muriau a phedair ar ddeg arall y tu allan iddynt, ar hyd Briggestrete.[[cite:t3e-coflein-dryslwyn]] Ni pharhaodd y dref, ac erbyn yr ail ganrif ar bymtheg roedd wedi’i gadael.[[cite:t3e-coflein-dryslwyn]]",
        "## Ceidwad Cymreig",
        "Yn y bedwaredd ganrif ar ddeg daliwyd y castell dros y Goron, ond daeth Cymro i’w gadw. Syr Rhys ap Gruffudd, o linach Ednyfed Fychan ac arglwydd Llansadwrn yn y Cantref Mawr, oedd ‘y ffigur cyfoethocaf a mwyaf dylanwadol ymhlith uchelwyr brodorol y 14eg ganrif’. Yn 1322 fe’i gwnaed yn ddirprwy ustus De Cymru ac yn geidwad Dinefwr a Dryslwyn, arglwydd Arberth a siryf Caerfyrddin, ac felly cafodd ei dynnu’n ddwfn i argyfwng mawr 1327, pan gollodd Edward II ei orsedd.[[cite:e2-dwb-rhys]] Am gyfnod cadwyd dau gastell tywysogion Deheubarth gan Gymro o’r hen waed.",
        "## Owain Glyndŵr yn Nryslwyn",
        "Daeth diwrnod mawr olaf y castell gydag Owain Glyndŵr. Yng Ngorffennaf 1403 daeth byddin Owain i lawr dyffryn Tywi, o Lanymddyfri heibio i Landeilo, a’r mis hwnnw cipiodd Ddryslwyn, Llansteffan a Chastellnewydd Emlyn, a Chaerfyrddin ei hun ar 6 Gorffennaf.[[cite:gl-ogs-1403]] Roedd Dryslwyn yn nwylo Tywysog Cymru unwaith eto, a daliodd ef am ryw dair blynedd.[[cite:g19-cadw-dryslwyn]] Yn gynnar yn y bymthegfed ganrif peidiwyd â defnyddio’r castell, ac yn araf aeth yn adfail.[[cite:g19-cadw-dryslwyn,lp-dryslwyn-coflein]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr",
        "Roedd haf 1403 yn un o uchafbwyntiau’r gwrthryfel. Roedd Owain wedi dod i lawr y dyffryn wedi gwarchae ar Lanymddyfri; yn Llandeilo ymunodd â Henry Dwn, a fu’n ymosod ar Ddinefwr, ac ar 5 Gorffennaf ymosododd ef ac wyth gant o wŷr ar Garreg Cennen. Wedi 12 Gorffennaf, a Chaerfyrddin wedi’i hennill, ymwelodd â Hopcyn ap Tomas ab Einion, ‘meistr ar Frut’, i glywed beth a ddaliai’r hen broffwydoliaethau. Erbyn Rhagfyr 1403 daliai bron y cyfan o Gymru.[[cite:gl-ogs-1403]]",
        "## Y dyffryn o amgylch",
        "Mae’r olygfa o’r muriau’n cynnwys peth o’r wlad hyfrytaf yng Nghymru. Dros yr afon cyfyd Bryn Grongar, a bryngaer fawr o’r Oes Haearn ar ei gopa, a allai fod unwaith yn ganolfan tiriogaeth eang. Wrth ei droed saif Aberglasne, cartref teulu Dyer yn ddiweddarach, ac yn 1726 gwnaeth John Dyer y bryn yn destun ei gerdd enwog Grongar Hill, un o ddathliadau cynnar y Rhamantaidd.[[cite:g73-dat-llangathen]]",
        "Ar y bryn uwchben Llanarthne saif Tŵr Paxton, ffoli a godwyd o 1805 hyd 1809 i Syr William Paxton o Neuadd Middleton gan Samuel Pepys Cockerell, er anrhydedd i Nelson a’i fuddugoliaethau. Mae ei arysgrifau yn Saesneg, Lladin a Chymraeg, ac mae’n dirnod am filltiroedd o gwmpas.[[cite:g06-cadw-pg-paxton,g06-cadw-lb-paxton]] Mae yng ngofal yr Ymddiriedolaeth Genedlaethol, ac ohono mae golygfeydd braf dros y dyffryn a Chastell Dryslwyn; hen ystad Paxton yw Gardd Fotaneg Genedlaethol Cymru bellach.[[cite:g06-walesonline-paxton]]",
        "## Castell Dryslwyn heddiw",
        "Cloddiwyd y castell a gwnaed ei furiau’n ddiogel i ymwelwyr.[[cite:e5-coflein-dryslwyn]] Cadw sy’n gofalu amdano, ac mae ar agor drwy’r flwyddyn, ger y B4297 bum milltir i’r gorllewin o Landeilo. Mae’r dringo o’r maes parcio’n serth, ond mae’r olygfa o’r copa’n talu amdano.[[cite:g19-cadw-dryslwyn-visit,g77-castlewales-dryslwyn]] Mae Cadw bellach yn defnyddio’i enw Cymraeg, Castell Dryslwyn, yn Saesneg hefyd.[[cite:g77-gov-cadwnames]]",
        "Y rhan fwyaf trawiadol sy’n dal i sefyll yw wyneb allanol yr ystafelloedd mawr, yn uchel uwchben yr afon.[[cite:lp-dryslwyn-coflein]] Safwch yno, ac mae’r holl stori o’ch cwmpas: Dinefwr i fyny’r dyffryn, y dolydd lle drylliodd gwŷr Maredudd fyddin y brenin yng Nghymerau, a’r bryn a ddaliodd Rhys ap Maredudd dros hen dŷ’r Arglwydd Rhys.[[cite:g05-cadw-dryslwyn,cb08-lloyd-cymerau,g19-dwb-rhysapm]]",
        "## Rhagor i’w ddarllen",
        "-> kings-deheubarth.html | Teyrnas Deheubarth",
        "-> town-llandeilo.html | Llandeilo",
        "-> town-newcastle-emlyn.html | Castellnewydd Emlyn, cadarnle olaf Rhys",
        "-> place-carmarthen-castle.html | Castell Caerfyrddin",
    ])


PLACES = [
    ("st-donats-castle", "St Donat’s Castle", "Castell Sain Dunwyd", "medieval", 51.402, -3.5334, "late 1100s", "castle", "",
     "The castle above the Bristol Channel that the Stradlings held for 440 years, patrons of the Glamorgan poets who paid to print Siôn Dafydd Rhys’s grammar of Cymraeg, later Hearst’s castle and now Atlantic College.",
     "Y castell uwchben Môr Hafren a ddaliodd y Stradlingiaid am 440 mlynedd, noddwyr beirdd Morgannwg a dalodd i argraffu gramadeg Cymraeg Siôn Dafydd Rhys, castell Hearst wedyn a Choleg yr Iwerydd bellach."),
    ("st-fagans-castle", "St Fagans Castle", "Castell Sain Ffagan", "tudor", 51.4864, -3.269, "c. 1580", "castle", "",
     "The Elizabethan house on the site of Robert le Sore’s Norman castle, home of the Lewises of the Van, beside which the battle of St Fagans was fought in 1648, given to the nation in 1946 to be the heart of the museum.",
     "Y tŷ Elisabethaidd ar safle castell Normanaidd Robert le Sore, cartref teulu Lewis o’r Fan, y bu brwydr Sain Ffagan wrth ei ymyl yn 1648, ac a roddwyd i’r genedl yn 1946 i fod yn galon yr amgueddfa."),
    ("abergavenny-castle", "Abergavenny Castle", "Castell y Fenni", "medieval", 51.8197, -3.0175, "c. 1090", "castle", "",
     "Hamelin of Ballon’s castle above the Usk, where Seisyll ap Dyfnwal and the men of Gwent were killed in 1175, and which their sons took back at dawn in 1182, leaving their arrows in the oak of the gate.",
     "Castell Hamelin o Ballon uwchben Wysg, lle lladdwyd Seisyll ap Dyfnwal a gwŷr Gwent yn 1175, ac a adenillodd eu meibion ar doriad gwawr yn 1182, gan adael eu saethau yn nerw’r porth."),
]

PHOTOS = {
    "st-donats-castle": ("St Donat's Castle from St Donat's Church.jpg", "St Donat's Castle above the church in its wooded valley by the sea", "Castell Sain Dunwyd uwchben yr eglwys yn ei chwm coediog ger y môr", "Mick Lobb, CC BY-SA 2.0"),
    "abergavenny-castle": ("Abergavenny Castle (20415594784).jpg", "The ruins of Abergavenny Castle above the Usk", "Adfeilion Castell y Fenni uwchben afon Wysg", "David Elliott, CC BY 2.0"),
    "st-fagans-castle": ("Approach to St Fagans Castle.jpg", "St Fagans Castle, the Elizabethan house within the old castle walls", "Castell Sain Ffagan, y plasty Elisabethaidd o fewn hen furiau’r castell", "Alex Liivet, CC BY 2.0"),
}
