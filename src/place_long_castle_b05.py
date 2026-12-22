"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every group B castle to a ten-minute page). Group B, file b05:
Llawhaden Castle (new place "llawhaden-castle"), Newcastle Castle at Bridgend (new place "newcastle-castle-bridgend"),
Ogmore Castle (new place "ogmore-castle") and Pennard Castle (new place "pennard-castle"). None had a place, a LONG
page or a top-up before, so nothing was taken out of the shared files. Same format as src/place_long.py.

New sources, prefix cb05-, each opened and read on 30 November 2026: Richard Fenton, A Historical Tour through
Pembrokeshire (1811); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online: Lawhaden,
Newcastle, Pennarth, St Bride's Major); Gerald of Wales, The Itinerary through Wales (Everyman, 1908); Brut y Tywysogion,
ed. John Williams ab Ithel (1860); J. E. Lloyd, A History of Wales (1911), vol. II; G. T. Clark, The Land of Morgan (1883),
Mediaeval Military Architecture in England (1884) and Cartae et alia munimenta quae ad dominium de Glamorgancia pertinent
(1910); Cadw's visitor pages for Llawhaden, Ogmore and Newcastle; and Swansea, Mumbles and the Gower Coast, official
album guide (1920). Older keys (f18c-, f13c-, g08-, t3c-, kw-, g04-, b3f-, b3h-, f24a-, d1s-, pm-, g55-, ch3-, t10-) are
reused for what their notes say. No picture of these four castles is yet kept in src/photo_files.json, so there is no
PHOTOS entry here (the lead adds pictures once the Commons files are fetched). Pennard and Newcastle have fewer sources
that open from here, and their pages hold what those sources say.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_FEN = ("Richard Fenton (London: Longman, Hurst, Rees and Orme, 1811); Internet Archive",
        "Richard Fenton (Llundain: Longman, Hurst, Rees and Orme, 1811); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_GER = ("Gerald of Wales, trans. Sir Richard Colt Hoare (London: J. M. Dent, Everyman, 1908); Internet Archive",
        "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Llundain: J. M. Dent, Everyman, 1908); Internet Archive")
_LOM = ("G. T. Clark (London: Whiting and Co., 1883); Internet Archive", "G. T. Clark (Llundain: Whiting and Co., 1883); Internet Archive")
_MMA = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_CART = ("ed. G. T. Clark (Cardiff: William Lewis, 2nd edn, 1910); Internet Archive",
         "gol. G. T. Clark (Caerdydd: William Lewis, ail arg., 1910); Internet Archive")
_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_BRUT_URL = "https://archive.org/stream/brutytywysogiono00cara/brutytywysogiono00cara_djvu.txt"
_LLOYD_URL = _AO + "historyofwalesfr02lloyuoft"

# ---------- Llawhaden ----------
_s("cb05-fenton-llawhaden", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 310–316: Llewhaden", *_FEN,
   "The castle was the ‘caput baroniae’ by which the bishops of St Davids sat in parliament; the village stands on a lofty "
   "ridge above the Cleddau; in a meadow are remains of the hospitium built and endowed by Bishop Thomas Beke in 1287 for "
   "pilgrims, orphans, the old and the sick, with Friar William as prior; the castle crowns a steep wooded hill above the "
   "church, was moated, and was entered from the south by a drawbridge; the gateway stands between two large bastions, the "
   "right one with an upper room vaulted in stone; two lofty octagon towers held retiring rooms with garderobes; Bishop "
   "Vaughan’s chapel keeps its south side with three windows and a finished square tower; vaulted chambers line the east "
   "side; the whole was of cut stone; the ruin had lately been plundered for road stone; Leland noted a forest of red deer, "
   "Llwydiarth, and a walled park; Beke was probably the chief builder and dated most of his deeds there; in 1383 Bishop "
   "Adam Hoton (Houghton) called John Fawley ‘constable of our castle of Llewhaden and master of our works’; in the fourth "
   "year of Henry IV, in the alarm of Glyndŵr’s rising, Bishop Guy de Mona was ordered to garrison the castle and put it in "
   "a state of defence on pain of losing it; Bishop Barlow stripped its lead roofs; on 10 February 1616 Archbishop Abbot "
   "licensed Bishop Milbourne to demolish it, but Milbourne was moved to Carlisle first; the church lies below the castle "
   "beside the Cleddau.",
   "Y castell oedd y ‘caput baroniae’ y byddai esgobion Tyddewi’n eistedd yn y senedd o’i herwydd; saif y pentref ar grib uchel "
   "uwchben Cleddau; mewn dôl mae olion yr hospitium a gododd ac a waddolodd yr Esgob Thomas Beke yn 1287 i bererinion, "
   "plant amddifad, yr hen a’r cleifion, gyda’r Brawd William yn brior; saif y castell ar ben bryn serth coediog uwchben yr "
   "eglwys, roedd ffos o’i amgylch, a deuid i mewn o’r de dros bont godi; saif y porth rhwng dau fastiwn mawr, a’r un ar y dde "
   "ag ystafell uchaf â chromen garreg; roedd dau dŵr wythonglog uchel yn dal ystafelloedd neilltuol â geudai; mae ochr "
   "ddeheuol capel yr Esgob Vaughan yn sefyll gyda thair ffenestr a thŵr sgwâr gorffenedig; mae siambrau cromennog ar hyd yr "
   "ochr ddwyreiniol; roedd y cyfan o gerrig nadd; roedd yr adfail wedi’i ysbeilio’n ddiweddar am gerrig ffordd; nododd "
   "Leland fforest o geirw coch, Llwydiarth, a pharc â mur o’i amgylch; mae’n debyg mai Beke oedd y prif adeiladydd, a "
   "dyddiai’r rhan fwyaf o’i weithredoedd yno; yn 1383 galwodd yr Esgob Adam Hoton (Houghton) John Fawley yn ‘gwnstabl ein "
   "castell yn Llanhuadain a meistr ein gweithfeydd’; ym mhedwaredd flwyddyn Harri IV, yn y braw a achosodd gwrthryfel "
   "Glyndŵr, gorchmynnwyd i’r Esgob Guy de Mona osod garsiwn yn y castell a’i roi mewn cyflwr i’w amddiffyn neu golli’r "
   "castell; tynnodd yr Esgob Barlow y plwm oddi ar ei doeon; ar 10 Chwefror 1616 rhoddodd yr Archesgob Abbot drwydded i’r "
   "Esgob Milbourne ei chwalu, ond symudwyd Milbourne i Carlisle yn gyntaf; saif yr eglwys islaw’r castell ar lan Cleddau.",
   _AO + "b22013179")
_s("cb05-fenton-bishops", "Fenton, Pembrokeshire", "Fenton, Sir Benfro",
   "A Historical Tour through Pembrokeshire, pp. 93–110: the bishops of St Davids and their palaces", *_FEN,
   "Bishop Thomas Beke enriched the diocese and was very partial to the castle of Llewhaden, and had King Edward I and his "
   "queen as his guests when they came on pilgrimage to St David’s shrine; Bishop Gower dated deeds at Llewhaden and "
   "Lamphey; Bishop Houghton might be said to have rebuilt Llewhaden castle, changing its outside and beautifying it within; "
   "a later bishop added a new chapel to the castle; Barlow stripped the palace of St Davids and the castle of Llewhaden of "
   "their lead roofs; the palaces of the see were St Davids, Trefin, the castle of Llewhaden, Lamphey, Llandygwydd, "
   "Llanddew and Brecon; appeal lay from the bishop’s lesser courts to the high court at Llewhaden, where all great suits "
   "were decided; under Henry VIII James Levet and John Rawlins were constables of the castle of Llewhaden and Henry "
   "Scourfield ranger of its park.",
   "Cyfoethogodd yr Esgob Thomas Beke yr esgobaeth ac roedd yn hoff iawn o gastell Llanhuadain, a chafodd y Brenin Edward I a’i "
   "frenhines yn westeion pan ddaethant ar bererindod i greirfa Dewi; dyddiai’r Esgob Gower weithredoedd yn Llanhuadain a "
   "Llandyfái; gellid dweud i’r Esgob Houghton ailgodi castell Llanhuadain, gan newid ei olwg allanol a’i harddu o’i fewn; "
   "ychwanegodd esgob diweddarach gapel newydd i’r castell; tynnodd Barlow y plwm oddi ar balas Tyddewi a chastell "
   "Llanhuadain; palasau’r esgobaeth oedd Tyddewi, Trefin, castell Llanhuadain, Llandyfái, Llandygwydd, Llanddew ac "
   "Aberhonddu; o lysoedd llai’r esgob roedd apêl i’r uchel lys yn Llanhuadain, lle y penderfynid pob achos mawr; dan Harri "
   "VIII roedd James Levet a John Rawlins yn gwnstabliaid castell Llanhuadain a Henry Scourfield yn geidwad ei barc.",
   _AO + "b22013179")
_s("cb05-lewis-llawhaden", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Lawhaden, or Llewhaden (Llanhauaden)", *_LEWIS,
   "The parish takes its name from the dedication of its church to St Aidan; for many years the chief residence of the "
   "bishops of St Davids, with a magnificent castle or palace, a large park and a forest of red deer noticed by Leland; "
   "built entirely of hewn stone and the favourite home of Bishop Beck; in 1383 John Fowley was constable of the castle and "
   "master of works to Bishop Hoton, who granted him lands near by; under Henry VIII Bishop Barlow stripped its lead roof; "
   "the village stands on a lofty ridge above the Cleddau; the church of St Aidan lies on the river’s edge below the castle; "
   "the site was moated, with a drawbridge to a noble gateway between two round towers, still fairly whole; two octagonal "
   "towers held the state rooms; part of a small, very elegant chapel remains; fragments of the park walls survive; Beck "
   "founded a hospitium for pilgrims to St David’s shrine; the castle was the head of the barony by which the bishops "
   "claimed their seat in the House of Lords.",
   "Daw enw’r plwyf o gysegru’r eglwys i Sant Aidan; am flynyddoedd lawer prif gartref esgobion Tyddewi, gyda chastell neu "
   "balas godidog, parc mawr a fforest o geirw coch y sylwodd Leland arni; wedi’i godi’n gyfan gwbl o gerrig nadd a hoff "
   "gartref yr Esgob Beck; yn 1383 John Fowley oedd cwnstabl y castell a meistr gwaith yr Esgob Hoton, a roddodd iddo diroedd "
   "gerllaw; dan Harri VIII tynnodd yr Esgob Barlow y plwm oddi ar ei do; saif y pentref ar grib uchel uwchben Cleddau; "
   "mae eglwys Sant Aidan ar lan yr afon islaw’r castell; roedd ffos o amgylch y safle, a phont godi at borth urddasol rhwng "
   "dau dŵr crwn, yn weddol gyfan o hyd; roedd dau dŵr wythonglog yn dal yr ystafelloedd gwladol; erys rhan o gapel bychan, "
   "cain iawn; erys darnau o furiau’r parc; sefydlodd Beck hospitium i bererinion at greirfa Dewi; y castell oedd pen y "
   "farwniaeth y hawliai’r esgobion eu sedd yn Nhŷ’r Arglwyddi o’i herwydd.",
   _BHO + "pp459-473")
_s("cb05-gerald-cleddau", "Gerald, Itinerary", "Gerallt, Itinerary",
   "The Itinerary through Wales, book I, chapter 10", *_GER,
   "In 1188 the archbishop’s party, ‘having traversed three rivers, the Taf, then the Cleddeu, under Lanwadein, and "
   "afterwards another branch of the same river’, came to Haverford; the land between the two rivers was called "
   "Daugleddeu; the translator’s note: ‘Lanwadein, now called Lawhaden, is a small village about four miles from "
   "Narberth, on the banks of the river Cleddeu’.",
   "Yn 1188 daeth mintai’r archesgob, ‘wedi croesi tair afon, Taf, yna Cleddau, dan Lanwadein, ac wedyn gangen arall o’r un "
   "afon’, i Hwlffordd; Daugleddau oedd enw’r tir rhwng y ddwy afon; nodyn y cyfieithydd: ‘Lanwadein, a elwir yn awr "
   "Lawhaden, yw pentref bychan tua phedair milltir o Arberth, ar lan afon Cleddau’.",
   "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
_s("cb05-brut-1192", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, p. 236 (1192)", *_BRUT,
   "1192: Madog son of Rhys escaped from the prison of Rhys his father; ‘and the lord Rhys took the castle of "
   "Llanuhadein’.",
   "1192: dihangodd Madog fab Rhys o garchar ei dad Rhys; ‘a’r Arglwydd Rhys a gymerth gastell Llanhuadain’.",
   _BRUT_URL)
_s("cb05-lloyd-1192", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 576: the Lord Rhys at the close of his reign", *_LLOYD,
   "Late in 1189 the Lord Rhys took St Clears and gave it to his son Hywel Sais; in 1190 he rebuilt the fortress of "
   "Cydweli; in 1191 he took Nanhyfer and gave it to his son Gruffudd; in 1192 ‘the special object of attack was "
   "Llawhaden, the residence of Bishop Peter of St. David’s’, taken by Gruffudd, opening the way into Deugleddyf; a long "
   "siege of Swansea nearly took it by famine; in 1193 Hywel Sais surprised Wiston and its lord; the Welsh had now taken "
   "more castles than they could hold, and as a precaution Hywel and Maelgwn destroyed Llawhaden.",
   "Ddiwedd 1189 cipiodd yr Arglwydd Rhys Sanclêr a’i roi i’w fab Hywel Sais; yn 1190 ailgododd gaer Cydweli; yn 1191 "
   "cipiodd Nanhyfer a’i roi i’w fab Gruffudd; yn 1192 ‘prif nod yr ymosod oedd Llanhuadain, cartref yr Esgob Peter o "
   "Dyddewi’, a gipiwyd gan Ruffudd, gan agor y ffordd i Ddaugleddau; bu bron i warchae hir ar Abertawe ei chipio drwy "
   "newyn; yn 1193 synnodd Hywel Sais Gas-wis a’i arglwydd; roedd y Cymry bellach wedi cipio mwy o gestyll nag y gallent eu "
   "dal, ac fel rhagofal chwalodd Hywel a Maelgwn Lanhuadain.",
   _LLOYD_URL)
_s("cb05-cadw-llawhaden", "Cadw, Llawhaden Castle", "Cadw, Castell Llanhuadain",
   "Llawhaden Castle: visitor page", *_CADW,
   "A short detour off the A40 in Pembrokeshire; it stands among forest and rolling farmland; its unusual mix of military "
   "and decorative features shows that it was more a fortified mansion than an out-and-out castle, built as a home for the "
   "wealthy bishops of St Davids; the entry is by a short, uneven slope; the nearest railway station is Clynderwen, 4.5 "
   "miles away.",
   "Ychydig oddi ar yr A40 yn Sir Benfro; saif ymysg coedwig a thir fferm tonnog; mae ei gymysgedd anarferol o nodweddion "
   "milwrol ac addurnol yn dangos mai plasty caerog yn fwy na chastell rhyfel ydoedd, wedi’i godi’n gartref i esgobion "
   "cyfoethog Tyddewi; ceir mynediad ar hyd llethr byr anwastad; yr orsaf agosaf yw Clunderwen, 4.5 milltir i ffwrdd.",
   "https://cadw.gov.wales/visit/places-to-visit/llawhaden-castle")

# ---------- Newcastle (Bridgend) ----------
_s("cb05-cadw-newcastle", "Cadw, Newcastle Castle", "Cadw, Castell y Castell Newydd",
   "Newcastle Castle: visitor page", *_CADW,
   "With its neighbours at Coity and Ogmore, Newcastle guarded the river crossings that controlled the way into Glamorgan "
   "when much of this part of the country was under Welsh control; the first castle was most likely an earthwork; the "
   "remains standing today come from a renovation in the 1180s, when Henry II held the castle, and this royal connection "
   "probably explains why it is so well built; its carved Norman doorway is perfectly preserved; the castle is reached up "
   "eight stone steps, and its grounds are flat, with low ruined walls.",
   "Gyda’i gymdogion yng Nghoety ac Ogwr, gwarchodai’r Castell Newydd y rhydau a reolai’r ffordd i Forgannwg pan oedd llawer "
   "o’r rhan hon o’r wlad dan reolaeth y Cymry; gwrthglawdd oedd y castell cyntaf mae’n debyg; daw’r olion sy’n sefyll heddiw "
   "o adnewyddu yn yr 1180au, pan oedd Harri II yn dal y castell, ac mae’n debyg mai’r cysylltiad brenhinol hwn sy’n egluro "
   "pam y mae wedi’i adeiladu mor dda; mae ei ddrws Normanaidd cerfiedig wedi’i gadw’n berffaith; deuir at y castell i fyny "
   "wyth gris carreg, ac mae’r tir yn wastad, gyda muriau adfeiliedig isel.",
   "https://cadw.gov.wales/visit/places-to-visit/newcastle-castle")
_s("cb05-lewis-newcastle", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Newcastle (Glamorgan)", *_LEWIS,
   "A parish in the hundred of Newcastle, holding part of the market town of Bridgend; it lies on the west bank of the "
   "Ogmore near where the Ewenny joins it, and takes its name from a fortress later than that of Oldcastle on the opposite "
   "bank; who built them is not clearly known, but they are put down to Norman invaders; from the church on its height there "
   "is a fine view of the mouth of the Ogmore and of the castles of Coity and Ogmore; the church of St Illtyd at Bridgend is "
   "thought to date from about 1200; the only remains of the castle are a gateway remarkable for the elegance of its arch "
   "and the ruins of the wall round the site, the area having been turned into a garden, the property of the Earl of "
   "Dunraven; the Higher township holds coal and iron mines and limestone quarries; an Act of 1847 let the Llynvi Valley "
   "railway reach Newcastle; the Tondu ironworks, with two blast furnaces making pig iron, stand a quarter of a mile from "
   "Aberkenfig, and with others made the Llynfi valley a great seat of the iron trade.",
   "Plwyf yng nghantref y Castell Newydd, yn cynnwys rhan o dref farchnad Pen-y-bont; mae ar lan orllewinol Ogwr ger y man y "
   "mae Ewenni yn ymuno â hi, a daw ei enw o gaer ddiweddarach na’r Hen Gastell ar y lan gyferbyn; ni wyddys yn glir pwy a’u "
   "cododd, ond fe’u priodolir i oresgynwyr Normanaidd; o’r eglwys ar ei bryn ceir golygfa hardd o aber Ogwr ac o gestyll "
   "Coety ac Ogwr; credir bod eglwys Sant Illtud ym Mhen-y-bont yn dyddio o tua 1200; unig olion y castell yw porth hynod am "
   "geinder ei fwa ac adfeilion y mur o amgylch y safle, a’r llecyn wedi’i droi’n ardd, eiddo Iarll Dwnrhefn; mae gan y "
   "drefgordd Uchaf byllau glo a haearn a chwareli calch; caniataodd Deddf 1847 i reilffordd Dyffryn Llynfi gyrraedd y "
   "Castell Newydd; saif gwaith haearn Tondu, â dwy ffwrnais chwyth yn gwneud haearn crai, chwarter milltir o Abercynffig, "
   "a gwnaeth ef ac eraill ddyffryn Llynfi yn ganolfan fawr i’r fasnach haearn.",
   _BHO + "pp255-271")
_s("cb05-clark-lom-newcastle", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 35–36 and 48: the castles of the conquest", *_LOM,
   "At Newcastle by Bridgend are the gateway and the original wall of a castle, ‘certainly early, because it gives name to "
   "the parish’, its masonry of Norman date and very peculiar in the pattern of its mouldings; Sutton stone is used here, "
   "as in the Norman buildings of Glamorgan generally; it is uncertain who built Newcastle; the name Oldcastle survives in "
   "Bridgend, though where or what it was is not known; the walls and gate of Newcastle belong to the same early period "
   "as the oldest part of the Turberville castle of Coity.",
   "Yn y Castell Newydd ger Pen-y-bont mae porth a mur gwreiddiol castell, ‘yn bendant yn gynnar, gan ei fod yn rhoi ei enw "
   "i’r plwyf’, a’i waith maen o’r cyfnod Normanaidd ac yn hynod iawn ym mhatrwm ei fowldinau; defnyddir carreg Sutton "
   "yma, fel yn adeiladau Normanaidd Morgannwg yn gyffredinol; ni wyddys pwy a gododd y Castell Newydd; erys yr enw Hen "
   "Gastell ym Mhen-y-bont, er na wyddys ble yn union yr oedd na beth ydoedd; perthyn muriau a phorth y Castell Newydd i’r "
   "un cyfnod cynnar â’r rhan hynaf o gastell teulu Turberville yng Nghoety.",
   _AO + "landofmorganbein00clarrich")
_s("cb05-clark-lom-1185", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 62–63: Glamorgan in the king’s hands", *_LOM,
   "The king’s accounts for Glamorgan, half year by half year, were rendered by Maurice de Berkeley, Hamo de Valognes and "
   "Hugh Bardolf, with William de Cogan, Walter Luvel, Reginald fitz Simon and others in charge of the castles of Neath, "
   "Kenfig, Newcastle, Rhymney and Newport; there are charges for military stores and fittings for these castles and for "
   "their repairs, especially gates and palisades, and for horsemen and footmen serving at the lord’s expense.",
   "Rhoddid cyfrifon y brenin am Forgannwg, bob hanner blwyddyn, gan Maurice de Berkeley, Hamo de Valognes a Hugh Bardolf, "
   "gyda William de Cogan, Walter Luvel, Reginald fitz Simon ac eraill yng ngofal cestyll Castell-nedd, Cynffig, y Castell "
   "Newydd, Rhymni a Chasnewydd; mae taliadau am arfau a chelfi i’r cestyll hyn ac am eu trwsio, yn enwedig pyrth a "
   "phalisau, ac am wŷr meirch a gwŷr traed yn gwasanaethu ar draul yr arglwydd.",
   _AO + "landofmorganbein00clarrich")
_s("cb05-clark-lom-1226", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 88 and 95: the earls of Gloucester", *_LOM,
   "In 1226 the Welsh burned St Nicholas, Newcastle and Laleston and killed certain men; in December 1232 Ra. de Hurle "
   "was to receive the issues of Glamorgan and Wentloog and the custody of Cardiff, Newport and Newcastle.",
   "Yn 1226 llosgodd y Cymry Sain Nicolas, y Castell Newydd a Threlales a lladd rhai dynion; ym mis Rhagfyr 1232 roedd Ra. "
   "de Hurle i dderbyn incwm Morgannwg a Gwynllŵg a gofal Caerdydd, Casnewydd a’r Castell Newydd.",
   _AO + "landofmorganbein00clarrich")
_s("cb05-clark-lom-1262", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 32–33: the inquisition of about 1262", *_LOM,
   "The earliest surviving inquisition of the lordship of Glamorgan, probably taken in 1262 when Earl Gilbert de Clare "
   "succeeded, lists the holders of lay fees and their service; it begins with G. Turberville in Newcastle.",
   "Mae’r ymchwiliad cynharaf sydd wedi goroesi i arglwyddiaeth Morgannwg, a wnaed yn 1262 mae’n debyg pan olynodd yr Iarll "
   "Gilbert de Clare, yn rhestru deiliaid y ffioedd lleyg a’u gwasanaeth; mae’n dechrau gyda G. Turberville yn y Castell "
   "Newydd.",
   _AO + "landofmorganbein00clarrich")
_s("cb05-cartae-turberville", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. II, pp. 305 and 366", *_CART,
   "Payn de Turberville, called by the Welsh ‘Pagan Cythrawl’, first mentioned in 1126, founded the Glamorgan branch and "
   "seems to have had Coity and Oldcastle before 1199; Gilbert held a tenth part of a fee in Newcastle in 1264; the "
   "Turbervilles strengthened their position by marrying into Welsh families, with whom they often sided; ‘Of the Castle, "
   "no doubt built by them, at Newcastle, a Late Norman entrance remains’; their estates included Coychurch, Llanharry, "
   "Newcastle, Newland and Llampha; a grant to Margam of half the land of Ketherec, brother of Caradog Du, ‘in the "
   "territory of Newcastle’ was confirmed by the abbot in 1207 and by Morgan ab Caradoc.",
   "Sefydlodd Payn de Turberville, a alwai’r Cymry yn ‘Pagan Cythrawl’, a enwir gyntaf yn 1126, gangen Morgannwg, ac mae’n "
   "ymddangos fod ganddo Goety a’r Hen Gastell cyn 1199; daliai Gilbert ddegfed ran o ffi yn y Castell Newydd yn 1264; "
   "cryfhaodd teulu Turberville eu safle drwy briodi i deuluoedd Cymreig, ac ochri’n aml â hwy; ‘O’r Castell, a godwyd "
   "ganddynt heb os, yn y Castell Newydd, erys mynedfa Normanaidd Ddiweddar’; roedd eu hystadau’n cynnwys Llangrallo, "
   "Llanhari, y Castell Newydd, Newland a Llampha; cadarnhawyd rhodd i Fargam o hanner tir Ketherec, brawd Caradog Du, ‘yn "
   "nhiriogaeth y Castell Newydd’ gan yr abad yn 1207 a chan Forgan ap Caradog.",
   _AO + "cartaeetaliamuni02claruoft")
_s("cb05-cartae-cohs", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. III, p. 1335 (note on the Coh family)", *_CART,
   "Res Coh, who witnessed a charter in 1138, granted to Margam lands that had belonged to Ketherech in the territory of "
   "Newcastle, and with his brothers Roger, Cradoc, Ketherech and Wronu land between the Garw and the Ogmore; ‘The "
   "Newcastle grant was confirmed by Morgan ab Cradoc, the overlord’; the name Coh may come from the Cymraeg word ‘coch’.",
   "Rhoddodd Res Coh, a fu’n dyst i siarter yn 1138, diroedd i Fargam a fu’n eiddo i Ketherech yn nhiriogaeth y Castell "
   "Newydd, a chyda’i frodyr Roger, Cradoc, Ketherech a Gronw dir rhwng Garw ac Ogwr; ‘Cadarnhawyd rhodd y Castell Newydd "
   "gan Forgan ap Caradog, y pen arglwydd’; efallai mai o’r gair Cymraeg ‘coch’ y daw’r enw Coh.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb05-cartae-gamage", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. IV, pp. 1468–1469: the Turberville heirs", *_CART,
   "Sir Laurence Berkerolles, last of his family on record, held Coity castle and lordship and the manors of Newcastle, "
   "Newland and Llanharry; after life interests and much legal dispute, Coity, Newcastle, Newland and Llanharry, the old "
   "Turberville estate, passed to the descendants of Sarah Turberville by William Gamage; the last heiress, Barbara "
   "Gamage, married Sir Robert Sydney, Earl of Leicester; when the male line of the Sydneys failed, the estates were "
   "divided and sold.",
   "Daliai Syr Laurence Berkerolles, yr olaf o’i deulu ar gof, gastell ac arglwyddiaeth Coety a maenorau’r Castell Newydd, "
   "Newland a Llanhari; wedi buddiannau oes a llawer o ymgyfreitha, aeth Coety, y Castell Newydd, Newland a Llanhari, hen "
   "ystad teulu Turberville, i ddisgynyddion Sarah Turberville drwy William Gamage; priododd yr aeres olaf, Barbara Gamage, "
   "â Syr Robert Sydney, Iarll Caerlŷr; pan fethodd llinach wrywaidd y Sydneys, rhannwyd a gwerthwyd yr ystadau.",
   _AO + "cartaeetaliamuni04claruoft")
_s("cb05-lloyd-1185", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 571–572: Glamorgan under the crown", *_LLOYD,
   "Earl William of Gloucester died in 1183, and Glamorgan was run by officials of the crown; in 1185 they faced a great "
   "Welsh rising in which the towns of Cardiff and Kenfig were burnt and Neath castle was so closely beset that knights had "
   "to be sent by sea to relieve it; the royal accounts show that much money was spent on the fabric and garrison of the "
   "castles of Newport, Rhymni and Newcastle; Morgan ap Caradog ab Iestyn, lord of Rhwng Nedd ac Afan in 1188, was most "
   "probably a prime mover.",
   "Bu farw’r Iarll William o Gaerloyw yn 1183, a rheolid Morgannwg gan swyddogion y goron; yn 1185 wynebasant wrthryfel "
   "Cymreig mawr pan losgwyd trefi Caerdydd a Chynffig a phan warchaewyd castell Castell-nedd mor glòs nes bu rhaid anfon "
   "marchogion dros y môr i’w achub; dengys cyfrifon y brenin i lawer o arian gael ei wario ar adeiladwaith a garsiwn "
   "cestyll Casnewydd, Rhymni a’r Castell Newydd; mae’n debyg iawn mai Morgan ap Caradog ab Iestyn, arglwydd Rhwng Nedd ac "
   "Afan yn 1188, oedd un o’r prif ysgogwyr.",
   _LLOYD_URL)
_s("cb05-clark-mma-norman", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, p. 50", *_MMA,
   "How far the first Welsh castles were built of masonry is uncertain; besides Chepstow, ‘two only, or at most three, and "
   "those subordinate, Ogmore, Penlline, and Newcastle, exhibit decided Norman features’.",
   "Nid yw’n sicr i ba raddau y codwyd y cestyll Cymreig cyntaf o waith maen; ar wahân i Gas-gwent, ‘dau yn unig, neu dri ar "
   "y mwyaf, a’r rheini’n is-gestyll, Ogwr, Pen-llin a’r Castell Newydd, sy’n dangos nodweddion Normanaidd pendant’.",
   _AO + "medivalmilitarya01clar")

# ---------- Ogmore ----------
_s("cb05-lewis-stbrides", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Bride’s (St.) Major", *_LEWIS,
   "On the fall of Iestyn ab Gwrgan, Fitzhamon granted Dunraven to William de Londres with the lordship and castle of "
   "Ogmore; William gave the castle and manor of Dunraven to Arnold, his butler, as a reward for his courage in defending "
   "Ogmore Castle from a Welsh attack while his lord was away, and Arnold took the name Sir Arnold Butler; the castle and "
   "lordship of Ogmore passed by marriage with the de Londres heiress to the first Duke of Lancaster and still formed part "
   "of the Duchy; Leland wrote: ‘Ogor Castelle stondith on the Est Ripe of Ogor, on a playn ground a mile above the mouth "
   "of Ogor, and ys meatly welle maintainid. It longgid ons to Lounder, now to the King’; the ruins stand on the south bank "
   "of the Ewenny; the Ewenny parts the parish from Merthyr Mawr.",
   "Wedi cwymp Iestyn ap Gwrgant, rhoddodd Fitzhamon Ddwnrhefn i William de Londres gydag arglwyddiaeth a chastell Ogwr; "
   "rhoddodd William gastell a maenor Dwnrhefn i Arnold, ei fwtler, yn wobr am ei ddewrder yn amddiffyn Castell Ogwr rhag "
   "ymosodiad gan y Cymry tra oedd ei arglwydd i ffwrdd, a chymerodd Arnold yr enw Syr Arnold Butler; aeth castell ac "
   "arglwyddiaeth Ogwr drwy briodas ag aeres teulu de Londres i Ddug cyntaf Caerhirfryn, ac roeddent yn dal yn rhan o’r "
   "Ddugiaeth; ysgrifennodd Leland: ‘Ogor Castelle stondith on the Est Ripe of Ogor, on a playn ground a mile above the mouth "
   "of Ogor, and ys meatly welle maintainid. It longgid ons to Lounder, now to the King’; saif yr adfeilion ar lan ddeheuol "
   "Ewenni; Ewenni sy’n gwahanu’r plwyf oddi wrth Ferthyr Mawr.",
   _BHO + "pp125-130")
_s("cb05-clark-lom-ogmore", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 32 and 35: the lords of the conquest", *_LOM,
   "De Londres, probably more powerful than any of the other lords, held the lordship of Ogmore with the sub-manor of "
   "Dunraven; the family’s land lay mostly in Carmarthenshire, where Kidwelly was their chief seat; they built Ogmore castle "
   "but mostly lived at Kidwelly; William de Londres and his son Maurice founded Ewenny Priory; the de Londres heiress "
   "married de Chaworth, and their heiress Henry, Earl of Lancaster; Ogmore never had a resident lord again, but was held "
   "together and is now part of the Duchy of Lancaster; Ogmore has a square keep of undoubted Norman pattern, ‘doubtless the "
   "work of the first or second de Londres’.",
   "Daliai de Londres, mwy grymus mae’n debyg nag un o’r arglwyddi eraill, arglwyddiaeth Ogwr gydag is-faenor Dwnrhefn; yn "
   "Sir Gaerfyrddin yr oedd tir y teulu gan mwyaf, lle mai Cydweli oedd eu prif sedd; codasant gastell Ogwr ond yng "
   "Nghydweli y trigent gan amlaf; William de Londres a’i fab Maurice a sefydlodd Briordy Ewenni; priododd aeres de Londres "
   "â de Chaworth, a’u haeres hwythau â Henry, Iarll Caerhirfryn; ni fu gan Ogwr arglwydd preswyl wedyn, ond fe’i daliwyd "
   "ynghyd ac mae’n awr yn rhan o Ddugiaeth Caerhirfryn; mae gan Ogwr orthwr sgwâr o batrwm Normanaidd diamau, ‘gwaith y de "
   "Londres cyntaf neu’r ail heb os’.",
   _AO + "landofmorganbein00clarrich")
_s("cb05-clark-mma-ogmore", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 137, 175 and 370", *_MMA,
   "William de Londres, one of the Norman knights who helped Fitzhamon in the conquest of Glamorgan, ‘is known as the "
   "founder of the castle of Ogmore, the Norman keep of which, though injured, is still standing’; at Ogmore there was no "
   "gatehouse, only an opening in the wall; at Ogmore, as at Cardiff, a tower stood beside the gateway without any way "
   "through into it.",
   "‘Adwaenir’ William de Londres, un o’r marchogion Normanaidd a helpodd Fitzhamon i oresgyn Morgannwg, ‘fel sylfaenydd "
   "castell Ogwr, y mae ei orthwr Normanaidd, er wedi’i niweidio, yn sefyll o hyd’; nid oedd porthdy yn Ogwr, dim ond bwlch "
   "yn y mur; yn Ogwr, fel yng Nghaerdydd, safai tŵr wrth ochr y porth heb ffordd drwodd iddo.",
   _AO + "mediaevalmilitar02clar")
_s("cb05-lloyd-1244", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 712, with note 110", *_LLOYD,
   "Kidwelly was still held by Hawise of London; her first husband, Walter de Breos, had obtained the honour of Kidwelly "
   "and Carnwyllion by marrying her in July 1223 and was dead; early in 1244 she married again, carrying her inheritance, "
   "which included the lordship of Ogmore in Glamorgan, to Patrick of Chaworth.",
   "Roedd Cydweli’n dal yn nwylo Hawise o Lundain; roedd ei gŵr cyntaf, Walter de Breos, wedi cael anrhydedd Cydweli a "
   "Charnwyllion drwy ei phriodi yng Ngorffennaf 1223 ac roedd wedi marw; yn gynnar yn 1244 priododd eto, gan ddwyn ei "
   "hetifeddiaeth, a gynhwysai arglwyddiaeth Ogwr ym Morgannwg, i Patrick o Chaworth.",
   _LLOYD_URL)
_s("cb05-gerald-ewenny", "Gerald, Itinerary", "Gerallt, Itinerary",
   "The Itinerary through Wales, book I, chapter 7", *_GER,
   "From Llandaff in 1188 the archbishop’s party went ‘by the little cell of Ewenith to the noble Cistercian monastery of "
   "Margan’; the translator’s note says the Benedictine cell of Ewenny was founded by Maurice de Londres towards the middle "
   "of the twelfth century, in a marshy plain near the little river Ewenny.",
   "O Landaf yn 1188 aeth mintai’r archesgob ‘heibio i gell fechan Ewenni at fynachlog Sistersaidd urddasol Margam’; dywed "
   "nodyn y cyfieithydd i gell Fenedictaidd Ewenni gael ei sefydlu gan Maurice de Londres tua chanol y ddeuddegfed ganrif, "
   "ar wastadedd corsiog ger afon fechan Ewenni.",
   "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")
_s("cb05-cadw-ogmore", "Cadw, Ogmore Castle", "Cadw, Castell Ogwr",
   "Ogmore Castle: visitor page", *_CADW,
   "The castle overlooks a river crossing still marked by ancient stepping stones; there is parking beside the river, "
   "which is tidal and floods, especially at spring tides, and the castle grounds can be under water; the stepping stones "
   "are slippery and uneven; local riders cool their horses in the river; sheep from the fields around sometimes wander "
   "onto the site; most of the site is flat and can be seen from ground level.",
   "Mae’r castell yn edrych dros fan croesi ar yr afon a nodir o hyd gan hen gerrig sarn; mae lle parcio wrth yr afon, sy’n "
   "llanwol ac yn gorlifo, yn enwedig adeg llanw mawr, a gall tir y castell fod dan ddŵr; mae’r cerrig sarn yn llithrig ac yn "
   "anwastad; mae marchogion lleol yn oeri eu ceffylau yn yr afon; weithiau daw defaid o’r caeau o amgylch i’r safle; mae’r "
   "rhan fwyaf o’r safle’n wastad ac i’w weld o lefel y ddaear.",
   "https://cadw.gov.wales/visit/places-to-visit/ogmore-castle")

# ---------- Pennard ----------
_s("cb05-lewis-pennard", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
   "A Topographical Dictionary of Wales: Pennarth, or Pennard (Pen-arth)", *_LEWIS,
   "A parish 7½ miles west-south-west of Swansea; the name, Lewis says, means ‘the bear’s head’, from the shape of this "
   "part of the coast; the place is thought to have been once more important and larger, as the remains of a castle of "
   "some magnificence, the ruins of the old church and the foundations of many buildings now covered with sand show; the "
   "castle has been ascribed to the Earl of Warwick, who won the territory under Henry I, and by others to an earlier time; "
   "a town is supposed to have stood where the sands are, with Southgate to the south and the farm of Norton, North-town, "
   "to the north; Pennarth Pill parts the parish from Penmaen; a large part of the land has been covered with sand and "
   "made useless for tillage; the present church of St Mary, built about two hundred years before, stands on a hill about "
   "half a mile from the old one; the ruins of the castle stand a few hundred yards above the mouth of Pennarth Pill and "
   "are chiefly the gateway, nearly perfect and in a good style, surrounded by high sand hills; in the limestone cliffs are "
   "two caves where bones of many animals have been found, one called Bacon’s Hole.",
   "Plwyf 7½ milltir i’r gorllewin-de-orllewin o Abertawe; ystyr yr enw, medd Lewis, yw ‘pen yr arth’, o siâp y rhan hon o’r "
   "arfordir; credir i’r lle fod unwaith yn bwysicach ac yn fwy, fel y dengys olion castell go fawreddog, adfeilion yr hen "
   "eglwys a sylfeini llawer o adeiladau sydd bellach dan dywod; priodolwyd y castell i Iarll Warwick, a enillodd y "
   "diriogaeth dan Harri I, a chan eraill i gyfnod cynharach; tybir bod tref yn sefyll lle mae’r tywod, gyda Southgate i’r "
   "de a fferm Norton, North-town, i’r gogledd; Pwll Pennard sy’n gwahanu’r plwyf oddi wrth Benmaen; mae rhan fawr o’r tir "
   "wedi’i orchuddio â thywod a’i wneud yn ddiwerth i’w drin; saif eglwys bresennol y Santes Fair, a godwyd tua dau gan "
   "mlynedd ynghynt, ar fryn tua hanner milltir o’r hen un; saif adfeilion y castell ychydig gannoedd o lathenni uwchben aber "
   "Pwll Pennard, a’r porth yw’r prif ran, bron yn berffaith ac mewn arddull dda, wedi’i amgylchynu gan dwyni tywod uchel; "
   "yn y clogwyni calchfaen mae dwy ogof lle cafwyd esgyrn llawer o anifeiliaid, ac un ohonynt yw Bacon’s Hole.",
   _BHO + "pp308-318")
_s("cb05-clark-mma-pennard", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 114, 162 and 241", *_MMA,
   "In Gower: ‘Pennard, a quadrangular castle of the Edwardian type’; where the size of the fortress needed no more than "
   "one ward, ‘as at Pennard in Gower’, the concentric plan was laid aside; ‘Pennard in Gower, though of the reign of "
   "Henry III. or his son, is, on a small scale, of the same general type as Bodiham’: a rectangular enclosure with one "
   "line of defences, its domestic buildings within and against the walls of a court, and no keep; Swansea was the ‘caput’ "
   "of Gower under the earls of Warwick and the de Breos, with Oystermouth and Loughor, ‘the keys of Gower’, below it; within "
   "the peninsula were Penrice, Oxwich, Pennard, Weobley and Llanrhidian; Freeman remarked that twelve of the sixteen "
   "churches of Gower have towers evidently built for defence.",
   "Yng Ngŵyr: ‘Pennard, castell pedairochrog o’r math Edwardaidd’; lle nad oedd maint y gaer yn galw am fwy nag un ward, "
   "‘fel ym Mhennard yng Ngŵyr’, rhoddwyd y cynllun consentrig o’r neilltu; ‘mae Pennard yng Ngŵyr, er o deyrnasiad Harri "
   "III neu ei fab, ar raddfa fechan, o’r un math cyffredinol â Bodiham’: lloc petryal ag un llinell o amddiffynfeydd, a’i "
   "adeiladau byw o fewn ac yn erbyn muriau cwrt, a dim gorthwr; Abertawe oedd ‘caput’ Gŵyr dan ieirll Warwick a "
   "theulu de Breos, gydag Ystumllwynarth a Chasllwchwr, ‘allweddi Gŵyr’, oddi tani; o fewn y penrhyn roedd Pen-rhys, "
   "Oxwich, Pennard, Weble a Llanrhidian; sylwodd Freeman fod gan ddeuddeg o un ar bymtheg eglwys Gŵyr dyrau a godwyd yn "
   "amlwg i’w hamddiffyn.",
   _AO + "medivalmilitarya01clar")
_s("cb05-clark-mma-penrice", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, p. 355: Penrice", *_MMA,
   "The tower at Penrice in Gower would have been a refuge in an attack ‘either from the Welsh or from pirates, capable of "
   "holding out until the garrisons of Pennard, Llandremor, Webley, or Llwchwr, or those more distant of Swansea and "
   "Oystermouth’ could come.",
   "Byddai’r tŵr ym Mhen-rhys yng Ngŵyr yn lloches mewn ymosodiad ‘naill ai gan y Cymry neu gan fôr-ladron, yn gallu dal "
   "allan nes’ y gallai ‘garsiynau Pennard, Llanddewi’r Môr, Weble neu Gasllwchwr, neu’r rhai pellach yn Abertawe ac "
   "Ystumllwynarth’ ddod.",
   _AO + "mediaevalmilitar02clar")
_s("cb05-lloyd-gower", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 430: Gower and Swansea", *_LLOYD,
   "Gower had been held by Hywel ap Gronw, and on his death Henry I granted it to his friend and companion Earl Henry of "
   "Warwick, who fixed the centre of the lordship at the mouth of the Tawe and so founded Swansea; with English settlers "
   "the southern, peninsular half of the commote soon lost its Welsh character, and the distinction between Welsh and "
   "English Gower was set up that lasted to Lloyd’s own day; Earl Henry died in 1119 and his son Roger succeeded.",
   "Hywel ap Goronwy a ddaliai Ŵyr, ac wedi ei farw rhoddodd Harri I hi i’w gyfaill a’i gydymaith Iarll Henry o Warwick, a "
   "osododd ganol yr arglwyddiaeth wrth aber Tawe a sefydlu Abertawe felly; gyda gwladfawyr o Saeson collodd hanner deheuol, "
   "penrhyn y cwmwd ei naws Gymreig yn fuan, a dechreuodd y gwahaniaeth rhwng Gŵyr Gymreig a Gŵyr Seisnig a barhaodd hyd "
   "ddyddiau Lloyd ei hun; bu farw Iarll Henry yn 1119 a’i olynu gan ei fab Roger.",
   _LLOYD_URL)
_s("cb05-lloyd-breos", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II: John, Llywelyn and the house of Breos", *_LLOYD,
   "In 1203 King John granted Gower to William de Breos and his heirs for the service of one knight; in 1217 Llywelyn "
   "marched down the Tawe valley for Gower until Reginald de Breos met him and surrendered Swansea, and Rhys Gryg was left "
   "to guard the mouth of the Tawe; in 1219 Llywelyn gave his daughter Margaret to the young John de Breos, took Gower from "
   "Rhys Gryg to give to John, and in December 1221 encouraged him to repair the demolished castle of Swansea; at the end "
   "of 1230 Gower was made subject to Hubert de Burgh’s new lordship of Cardigan and Carmarthen.",
   "Yn 1203 rhoddodd y Brenin John Ŵyr i William de Breos a’i etifeddion am wasanaeth un marchog; yn 1217 gorymdeithiodd "
   "Llywelyn i lawr dyffryn Tawe am Ŵyr nes i Reginald de Breos ei gyfarfod ac ildio Abertawe, a gadawyd Rhys Gryg i warchod "
   "aber Tawe; yn 1219 rhoddodd Llywelyn ei ferch Marged i’r ifanc John de Breos, cymerodd Ŵyr oddi ar Rys Gryg i’w rhoi i "
   "John, ac yn Rhagfyr 1221 anogodd ef i drwsio castell Abertawe a chwalwyd; ddiwedd 1230 gosodwyd Gŵyr dan arglwyddiaeth "
   "newydd Hubert de Burgh, Aberteifi a Chaerfyrddin.",
   _LLOYD_URL)
_s("cb05-brut-1215", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, p. 284 (1215)", *_BRUT,
   "1215: Young Rhys took Cydweli and Carnwyllion, then drew to Gower, took the castle of Llychwr, then won ‘the castle of "
   "Hugh’ by force; the next day he went to Ystum Llwynarth, whose garrison burned the town, and took the castle and burned "
   "it; ‘And by the end of three days he reduced all the castles of Gower; and thus, happy and victorious, he returned "
   "home.’",
   "1215: cymerodd Rhys Ieuanc Gydweli a Charnwyllion, yna aeth i Ŵyr, cipiodd gastell Llwchwr, ac yna ennill ‘castell Hu’ "
   "drwy rym; drannoeth aeth i Ystumllwynarth, a llosgodd y garsiwn y dref, a chipiodd y castell a’i losgi; ‘Ac erbyn diwedd "
   "tridiau darostyngodd holl gestyll Gŵyr; ac felly, yn llawen a buddugol, dychwelodd adref.’",
   _BRUT_URL)
_s("cb05-brut-1217", "Brut y Tywysogion", "Brut y Tywysogion",
   "Brut y Tywysogion, or The Chronicle of the Princes, p. 302 (1217)", *_BRUT,
   "1217: ‘Rhys the Hoarse destroyed the castle of Senghenydd, and all the castles of Gower, and their strength. And he "
   "expelled the English population that were in that country entirely … taking as much property as he chose, and placing "
   "Welshmen to dwell in the lands.’",
   "1217: ‘Rhys Gryg a ddistrywiodd gastell Senghennydd, a holl gestyll Gŵyr, a’u cadernid. Ac fe yrrodd y Saeson a oedd yn y "
   "wlad honno allan yn llwyr … gan gymryd cymaint o eiddo ag a fynnai, a gosod Cymry i drigo yn y tiroedd.’",
   _BRUT_URL)
_s("cb05-cartae-1322", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. III, p. 1100: licence of 10 July 1322", *_CART,
   "Edward II licensed Hugh le Despenser the younger and his wife Eleanor to grant ‘the castles and manors of Swansea, "
   "Oystermouth, Pennard, Loughor and Kilvey’, with the churches of Swansea, Talybont and Oystermouth and the priory of "
   "Llangenydd in Gower, to the king’s niece Elizabeth, widow of John de Burgh, in exchange for Usk, Tregrug (Llangybi), "
   "Caerleon and other manors.",
   "Rhoddodd Edward II drwydded i Hugh le Despenser yr ieuengaf a’i wraig Eleanor roi ‘cestyll a maenorau Abertawe, "
   "Ystumllwynarth, Pennard, Casllwchwr a Chilfái’, gydag eglwysi Abertawe, Tal-y-bont ac Ystumllwynarth a phriordy "
   "Llangynydd yng Ngŵyr, i nith y brenin Elizabeth, gweddw John de Burgh, yn gyfnewid am Frynbuga, Tregrug (Llangybi), "
   "Caerllion a maenorau eraill.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb05-cartae-1323", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. III, pp. 1111–1117: the county court of Gower, 1323", *_CART,
   "A writ of Elizabeth de Burgh, lady of the honour of Clare and of Gower, given at Swansea on 14 May 1323, ordered William "
   "de la Lake, chaplain, to be summoned ‘to our next county court at Pennard’ over the manor of Oxwich; the court sat at "
   "Pennard on Monday 30 May, where the parties came to terms; Clark notes that one of the sittings of the court of Gower "
   "was at Pennard, and that the court, like that of Glamorgan, moved from place to place; Elizabeth, third daughter of "
   "Earl Gilbert of Gloucester, held both Gower and Glamorgan in 1323; a charter of 1352 names John de Mowbray as lord of Gower.",
   "Gorchmynnodd gwrit gan Elizabeth de Burgh, arglwyddes anrhydedd Clare a Gŵyr, a roddwyd yn Abertawe ar 14 Mai 1323, "
   "wysio William de la Lake, caplan, ‘i’n llys sir nesaf ym Mhennard’ ynghylch maenor Oxwich; eisteddodd y llys ym Mhennard "
   "ddydd Llun 30 Mai, lle daeth y partïon i gytundeb; noda Clark fod un o eisteddiadau llys Gŵyr ym Mhennard, a bod y llys, "
   "fel un Morgannwg, yn symud o le i le; daliai Elizabeth, trydedd ferch yr Iarll Gilbert o Gaerloyw, Ŵyr a Morgannwg "
   "ill dau yn 1323; mae siarter o 1352 yn enwi John de Mowbray yn arglwydd Gŵyr.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb05-cartae-1325", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. III, pp. 1132–1133 (charter 925) and vol. II, p. 366", *_CART,
   "Juliana le Honte granted to Hamund Turbirvyle and Isobel his wife four acres of meadow ‘in the fee of Pennard’, one "
   "piece bounded on the north by the meadow of the chief lord of Gower; the witnesses included Sir Robert de Penres and "
   "Sir David de la Beer; the charter was given ‘at Pennard’ on All Saints’ Eve, 31 October 1325, and sealed in green wax "
   "with a quatrefoil flower; another charter has Christina, widow of Maurice de Landoch, granting land in the fee of "
   "Pennard to her daughter Alice.",
   "Rhoddodd Juliana le Honte i Hamund Turbirvyle a’i wraig Isobel bedair erw o weirglodd ‘yn ffi Pennard’, ac un darn yn "
   "ffinio i’r gogledd â gweirglodd pen arglwydd Gŵyr; ymhlith y tystion roedd Syr Robert de Penres a Syr David de la Beer; "
   "rhoddwyd y siarter ‘ym Mhennard’ ar Noswyl yr Holl Saint, 31 Hydref 1325, a’i selio mewn cwyr gwyrdd â blodyn "
   "pedeirdalen; mewn siarter arall mae Christina, gweddw Maurice de Landoch, yn rhoi tir yn ffi Pennard i’w merch Alice.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb05-cartae-1425", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta … de Glamorgancia, vol. IV, pp. 1452–1453", *_CART,
   "Elizabeth, widow of Thomas de Mowbray, first Duke of Norfolk, and daughter of Richard Fitzalan, Earl of Arundel, held "
   "at her death (inquisition of 3 Henry VI, 1424–5) in Gower one third of Swansea and Kilvey, ‘Anglishire comitatus de "
   "Pennard’, the manors of Knelston and Llanddewi, the castle of Loughor, Blackstone, Clyne forest and the mills at "
   "Swansea.",
   "Daliai Elizabeth, gweddw Thomas de Mowbray, Dug cyntaf Norfolk, a merch Richard Fitzalan, Iarll Arundel, ar ei marw "
   "(ymchwiliad 3 Harri VI, 1424–5) yng Ngŵyr draean o Abertawe a Chilfái, ‘Anglishire comitatus de Pennard’, maenorau "
   "Knelston a Llanddewi, castell Casllwchwr, Blackstone, fforest Clun a’r melinau yn Abertawe.",
   _AO + "cartaeetaliamuni04claruoft")
_s("cb05-guide-1920", "Swansea and Gower guide, 1920", "Arweinlyfr Abertawe a Gŵyr, 1920",
   "Swansea, Mumbles and the Gower Coast: official album guide",
   "Swansea, c. 1920; Internet Archive", "Abertawe, tua 1920; Internet Archive",
   "Pennard Castle stands on a cliff above a small arm of the sea; built in the thirteenth century, it is a ruin ‘half "
   "concealed by the sand that has been slowly burying it for centuries’; it overlooks the Pennard golf links; Three Cliffs "
   "Bay, a nook in Oxwich Bay, has Pennard Castle on its eastern side and the great rock of Great Tor above the sands; Bacon "
   "Hole and Mitchin Hole near Pwlldu have yielded bones, tusks and horns of the mammoth and other ancient animals, most "
   "of them in Swansea Museum; Pennard church held an old barrel organ.",
   "Saif Castell Pennard ar glogwyn uwchben braich fechan o’r môr; fe’i codwyd yn y drydedd ganrif ar ddeg, ac mae’n adfail "
   "‘wedi’i hanner guddio gan y tywod sydd wedi bod yn ei gladdu’n araf ers canrifoedd’; mae’n edrych dros gwrs golff "
   "Pennard; mae gan Fae’r Tri Chlogwyn, cilfach ym Mae Oxwich, Gastell Pennard ar ei ochr ddwyreiniol a chraig fawr y Great "
   "Tor uwchben y traeth; cafwyd esgyrn, ysgithrau a chyrn y mamoth ac anifeiliaid hynafol eraill yn Bacon Hole a Mitchin "
   "Hole ger Pwll-du, a’r rhan fwyaf yn Amgueddfa Abertawe; roedd hen organ faril yn eglwys Pennard.",
   _AO + "swanseamumblesgo00swan")


# =====================================================================================================================
LONG["llawhaden-castle"] = dict(
    en=[
        "Llawhaden Castle stands on a wooded hill above the eastern Cleddau, in the heart of Pembrokeshire. Its great gatehouse front still rises to its full height, and behind it lie the halls, towers and chapel of the bishops of St Davids.[[cite:f18c-cadw-llawhaden]] For three hundred years this was more than a castle. It was a palace, a court of law and the head of a barony, and the reason the bishops of St Davids sat among the lords in parliament.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Its story runs from a frontier ringwork, through the wars of the Lord Rhys, to the splendour of the medieval church, and it is one of the most surprising castles in Wales.",
        "|| Stands | On a ridge above the eastern Cleddau, about four miles from Narberth[[cite:cb05-gerald-cleddau,cb05-lewis-llawhaden]]",
        "|| First built | About 1115, as an earth-and-timber ringwork[[cite:f18c-coflein-llawhaden]]",
        "|| Taken | By the Lord Rhys in 1192, and razed by his sons in 1193[[cite:cb05-brut-1192,ch3-brut-1193]]",
        "|| Rebuilt | In stone by the bishops of St Davids, above all in the fourteenth century[[cite:f18c-cadw-llawhaden]]",
        "|| Welsh name | Llanhuadain, the church of St Aidan[[cite:cb05-lewis-llawhaden]]",
        "## The Church of St Aidan",
        "The name of the place is the name of its church. Samuel Lewis wrote that the parish took its name from the dedication of its church to St Aidan, and in Welsh it is still Llanhuadain. The church lies in a narrow vale at the foot of the castle hill, on the very edge of the river.[[cite:cb05-lewis-llawhaden]] Richard Fenton, who came here in about 1810, thought the view up the river towards the church, the bridge, the mill and the old house of Talybont was as fine a landscape as any in the county.[[cite:cb05-fenton-llawhaden]]",
        "The village itself sits high on a ridge above the Cleddau. Fenton found it well wooded, though so high, and he saw the castle crowning ‘the summit of a steep wooded hill just above the church’, with a small vale on either side.[[cite:cb05-fenton-llawhaden]] From the slope below its walls there was, he wrote, ‘a most enchanting prospect of the windings of that noble river the Cleddau’, and behind the ruin rose the long line of the Preseli hills.[[cite:cb05-fenton-llawhaden]]",
        "## A Ringwork on the Frontier",
        "The first castle was not of stone. In about 1115 an earth-and-timber ringwork was raised here, on the frontier between the land still held by the Welsh and the land taken by the Normans and the Flemings.[[cite:f18c-coflein-llawhaden]] It belonged to the bishops of St Davids, and it guarded the eastern edge of their lands in Dyfed. The land between the two rivers Cleddau was called Daugleddau, from the Welsh for two swords.[[cite:cb05-gerald-cleddau]] To the south and west lay Rhos, where the Flemings had been planted in 1105, and to the north and east were the hills where the Cymry still kept their own rule.",
        "In 1188 Gerald of Wales passed below the castle with Archbishop Baldwin, as they went round Wales to raise men for the crusade. From Whitland the party crossed ‘three rivers, the Taf, then the Cleddeu, under Lanwadein, and afterwards another branch of the same river’, and so came to Haverford. Colt Hoare, who translated Gerald, added in a note that Lanwadein was Lawhaden, ‘a small village about four miles from Narberth, on the banks of the river Cleddeu’.[[cite:cb05-gerald-cleddau]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> event-geralds-journey.html | Gerald’s journey round Wales in 1188",
        "## The Lord Rhys Takes Llawhaden",
        "In those same years the Lord Rhys, prince of Deheubarth, was winning back the castles of the south-west one by one. Late in 1189 he took St Clears and gave it to his son Hywel Sais. In 1190 he rebuilt the fortress of Cydweli, and in 1191 he took Nanhyfer, the chief castle of Cemais, and gave it to his son Gruffudd.[[cite:cb05-lloyd-1192]]",
        "In 1192 his eye fell on Llawhaden. J. E. Lloyd wrote that ‘the special object of attack was Llawhaden, the residence of Bishop Peter of St. David’s’, and that it was taken by Gruffudd, which threw open the way into Daugleddau.[[cite:cb05-lloyd-1192]] Brut y Tywysogion gives the honour to the prince himself: in 1192, it says, ‘the lord Rhys took the castle of Llanuhadein’.[[cite:cb05-brut-1192]] In the same year a long siege was laid to Swansea, and the castle almost fell to famine.[[cite:cb05-lloyd-1192]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys, prince of Deheubarth",
        "-> battle-the-lord-rhys-takes-the-castles.html | The Lord Rhys takes the castles",
        "## Razed to the Ground, 1193",
        "The next year Hywel Sais surprised the castle of Wiston, with its lord Philip fitz Wizo and his family, and Daugleddau was won for the Welsh.[[cite:cb05-lloyd-1192]] Lloyd wrote that the sons of Rhys had now taken more castles than they could defend.[[cite:cb05-lloyd-1192]] So Hywel, seeing that he could not hold all the castles without throwing some of them down, let his men and the men of his brother Maelgwn pull down the castle of Llanuhadein.[[cite:ch3-brut-1193]]",
        "The Flemings heard of it and gathered without warning against the two brothers. They fell on them, killed many of their men and put them to flight. But the Brut says that the Welsh came back at once, gathered round the castle and razed it to the ground.[[cite:ch3-brut-1193]] Coflein’s record of the site agrees that the ringwork was razed in 1193.[[cite:f18c-coflein-llawhaden]] For a time there was no castle at Llawhaden at all.",
        "-> battle-llawhaden-castle-razed.html | Llawhaden castle razed, 1193",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## The Bishops Build Again",
        "When the bishops came back, they built for comfort as much as for war. Fenton believed that Thomas Beke, bishop from 1280, was the chief builder of the new castle. Beke was ‘very partial’ to Llawhaden, he bought land near by, and most of his deeds were dated from here.[[cite:cb05-fenton-llawhaden,cb05-fenton-bishops]] He also had the honour of receiving King Edward I and his queen as his guests when they came on pilgrimage to the shrine of St David.[[cite:cb05-fenton-bishops]]",
        "In 1287 Beke founded a hospital in the village. Its rule said that there was no house in the diocese for works of mercy, and so at Llawhaden, where he had already built an oratory, there was to be a hospital where pilgrims, poor orphans, the old, the sick and passing strangers might be lodged. Friar William was its first prior, and Beke gave it land of his own buying.[[cite:cb05-fenton-llawhaden]] Lewis wrote that it was a resting place for pilgrims on their way to St David’s shrine, and part of it still stood by the roadside in his day, covered in ivy.[[cite:cb05-lewis-llawhaden]]",
        "Fenton’s list of the bishop’s houses shows how great the see had become. There were palaces or manors at St Davids, Trefin, the castle of Llawhaden and Lamphey in Pembrokeshire, at Llandygwydd in Cardiganshire, and at Llanddew and Brecon.[[cite:cb05-fenton-bishops]] Bishop Henry de Gower, who built the great palace at St Davids, also dated many of his deeds at Llawhaden and at Lamphey.[[cite:cb05-fenton-bishops]]",
        "-> place-stdavids.html | St Davids, the city of Dewi",
        "-> event-the-bishops-palace-at-st-davids.html | The Bishop’s Palace at St Davids",
        "## The Fourteenth-Century Palace",
        "The castle seen today belongs mostly to the fourteenth century. Cadw writes that Bishop David Martin rebuilt it on its present lines, with private apartments round a courtyard, lodgings for guests and quarters for a garrison that stayed there all the time. The front of the gatehouse was added later in the same century, and still stands to its full height.[[cite:f18c-cadw-llawhaden]] Cadw calls it ‘a fortified mansion more than out-and-out castle’, built for the wealthy bishops of St Davids, with an unusual mix of military and decorative features.[[cite:cb05-cadw-llawhaden]]",
        "Bishop Adam Houghton, who was bishop from 1362, took a close interest too. Fenton wrote that he ‘might have been said to have rebuilt’ Llawhaden, changing its outside and beautifying it within.[[cite:cb05-fenton-bishops]] In a deed of 1383 Houghton granted land to John Fawley and his wife Elen, and called Fawley ‘constable of our castle of Llewhaden and master of our works’.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Fenton thought this made Fawley the bishop’s architect, in charge of his building at the cathedral and his college there as well as at Llawhaden. In Fenton’s own day Fawley’s descendants, the Foleys, still lived on the land that had been granted to him, at Ridgeway.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]]",
        "## Gatehouse, Towers and Chapel",
        "The castle was ringed by a moat, and the way in was from the south over a drawbridge.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] The gate itself was of an unusual form. Fenton saw first the arch on which the gate was hung, then a second arch standing further out and higher, and lastly a third, still further forward, at the very top of the wall. The gateway lay between two great round towers, and the upper room of the one on the right was vaulted in stone and almost whole.[[cite:cb05-fenton-llawhaden]] The windows over the gate had label mouldings over them.[[cite:cb05-fenton-llawhaden]]",
        "Beyond the gate stood two tall eight-sided towers. Fenton thought the first had been split into two private rooms, ‘which moderns might call dressing-rooms’, each with its own garderobe, serving two bedchambers.[[cite:cb05-fenton-llawhaden]] Lewis wrote that these towers held the state apartments and rooms where the bishops lived.[[cite:cb05-lewis-llawhaden]] On the east side a row of fine vaulted chambers, entered by pointed doorways, may have held the kitchens and cellars.[[cite:cb05-fenton-llawhaden]] The whole building was of cut stone and very well finished.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]]",
        "The chapel was the jewel of the place. Fenton gave it to Bishop Edward Vaughan, ‘a man of great spirit, taste, and expense’, who added a new chapel to the castle early in the sixteenth century. In 1810 its south wall still stood with three handsome windows, beside a finely finished square tower.[[cite:cb05-fenton-llawhaden,cb05-fenton-bishops]] Lewis called it ‘a small but very elegant chapel’.[[cite:cb05-lewis-llawhaden]]",
        "## The Barony and the High Court",
        "Llawhaden mattered for more than its rooms. Fenton wrote that the castle was the ‘caput baroniae’, the head of the barony, by which the bishops of St Davids sat in parliament, and Lewis said the same: it was the head of the barony through which the bishops claimed their seat in the House of Lords.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]]",
        "It was also the bishops’ highest court. The bishop had lesser courts across his lands, but from them there was an appeal to the high court at Llawhaden, where all suits of great moment were decided. Fenton quoted the old rule in Latin: all hard business and doubtful judgments must be ended in the high court of Llawhaden.[[cite:cb05-fenton-bishops]] Under Henry VIII, James Levet and John Rawlins were constables of the castle and keepers of the park and warren, and Henry Scourfield, of one of the oldest families in the county, was ranger of the park and forester of Llwydiarth.[[cite:cb05-fenton-bishops,cb05-fenton-llawhaden]]",
        "Around the castle lay a great park, whose walls of excellent masonry could still be traced in Fenton’s time, and in Leland’s day the bishops also had a forest of red deer at Llwydiarth.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Lewis wrote that the land inside the old park walls was some of the richest in the county.[[cite:cb05-lewis-llawhaden]]",
        "## Glyndŵr’s Rising",
        "In 1402 and 1403 the rising of Owain Glyndŵr shook the whole of Wales, and Pembrokeshire felt it deeply. Fenton found that in the fourth year of Henry IV, because of the alarm the rising had caused, the king sent a mandate to Bishop Guy de Mona. The bishop was to put a garrison into his castle of Llawhaden and make it ready to resist the enemy, on pain of losing the castle and all its manors.[[cite:cb05-fenton-llawhaden]] So great was the fear of Owain’s army that even a bishop’s palace had to be made a fortress again.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## Barlow’s Lead and a Licence to Pull It Down",
        "The end came with the Reformation. William Barlow, bishop under Henry VIII, wanted to move the see from St Davids to Carmarthen. Fenton and Lewis both record that he stripped the lead from the roofs of Llawhaden and the palace of St Davids, and then used the ruin he had made as a reason for the move.[[cite:cb05-fenton-bishops,cb05-lewis-llawhaden]] From then on the castle was left to decay.[[cite:cb05-lewis-llawhaden]]",
        "Worse nearly followed. On 10 February 1616 Archbishop Abbot gave Bishop Richard Milbourne a licence to demolish the castle of Llawhaden. But Milbourne was moved to Carlisle before the work began, and the castle was spared.[[cite:cb05-fenton-llawhaden,cb05-fenton-bishops]] Fenton called the plan an almost ‘sacrilegious design’, and was glad that Llawhaden still remained, ‘though in ruined pride, a most picturesque object’.[[cite:cb05-fenton-llawhaden]]",
        "## A Ruin Worth Saving",
        "Even so, the stones were not safe. Fenton complained that in his time much of the ruin had been plundered ‘most shamefully and unnecessarily’ for stone to mend the roads. He begged the bishops to stop it, because such ruins were ‘irresistible magnets’ that drew travellers to Wales.[[cite:cb05-fenton-llawhaden]] On the north-west side the walls were down and the ground was covered with great fallen blocks, and an ash tree grew in the middle of the courtyard.[[cite:cb05-fenton-llawhaden]]",
        "Lewis, writing in 1849, still found ‘a majestic and venerable ruin’, with the gateway between its towers in fair repair, the two eight-sided towers, part of the chapel and pieces of the outer walls.[[cite:cb05-lewis-llawhaden]] Today Cadw cares for the castle. It lies a short way off the A40, among woods and rolling farmland, and the way in is a short, uneven slope. The nearest railway station is Clynderwen, 4.5 miles away.[[cite:cb05-cadw-llawhaden]]",
        "Standing in the courtyard today, it is easy to see both lives of the place. The steep hill and the deep ditch speak of the frontier years and of 1193, when the sons of the Lord Rhys brought the first castle down. The tall gatehouse, the private towers and the chapel windows speak of the bishops, their guests and their courts. Few castles in Wales tell both stories so clearly in one view.",
        "## More to Read",
        "-> place-kidwelly.html | Kidwelly Castle, rebuilt by the Lord Rhys in 1190",
        "-> battle-narberth-and-wiston.html | Narberth and Wiston",
        "-> town-haverfordwest.html | Haverfordwest",
    ],
    cy=[
        "Saif Castell Llanhuadain ar fryn coediog uwchben Cleddau Ddu, yng nghanol Sir Benfro. Mae blaen ei borthdy mawr yn dal i godi i’w lawn uchder, a thu ôl iddo mae neuaddau, tyrau a chapel esgobion Tyddewi.[[cite:f18c-cadw-llawhaden]] Am dri chan mlynedd roedd hwn yn fwy na chastell. Roedd yn balas, yn llys barn ac yn ben ar farwniaeth, a dyma’r rheswm yr eisteddai esgobion Tyddewi ymysg yr arglwyddi yn y senedd.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Mae ei hanes yn rhedeg o gylchfur ar y ffin, drwy ryfeloedd yr Arglwydd Rhys, i ysblander eglwys yr Oesoedd Canol, ac mae’n un o gestyll mwyaf annisgwyl Cymru.",
        "|| Saif | Ar grib uwchben Cleddau Ddu, tua phedair milltir o Arberth[[cite:cb05-gerald-cleddau,cb05-lewis-llawhaden]]",
        "|| Codwyd gyntaf | Tua 1115, yn gylchfur o bridd a phren[[cite:f18c-coflein-llawhaden]]",
        "|| Cipiwyd | Gan yr Arglwydd Rhys yn 1192, a’i chwalu gan ei feibion yn 1193[[cite:cb05-brut-1192,ch3-brut-1193]]",
        "|| Ailgodwyd | Mewn carreg gan esgobion Tyddewi, yn anad dim yn y bedwaredd ganrif ar ddeg[[cite:f18c-cadw-llawhaden]]",
        "|| Enw Cymraeg | Llanhuadain, eglwys Sant Aidan[[cite:cb05-lewis-llawhaden]]",
        "## Eglwys Sant Aidan",
        "Enw’r eglwys yw enw’r lle. Ysgrifennodd Samuel Lewis fod y plwyf yn cael ei enw o gysegru ei eglwys i Sant Aidan, ac yn Gymraeg Llanhuadain yw o hyd. Saif yr eglwys mewn dyffryn cul wrth droed bryn y castell, ar union lan yr afon.[[cite:cb05-lewis-llawhaden]] Credai Richard Fenton, a ddaeth yma tua 1810, fod yr olygfa i fyny’r afon at yr eglwys, y bont, y felin a hen dŷ Tal-y-bont cystal ag unrhyw dirlun yn y sir.[[cite:cb05-fenton-llawhaden]]",
        "Saif y pentref ei hun yn uchel ar grib uwchben Cleddau. Cafodd Fenton ef yn goediog, er mor uchel ydoedd, a gwelodd y castell yn coroni ‘pen bryn serth coediog ychydig uwchben yr eglwys’, gyda dyffryn bychan ar bob ochr.[[cite:cb05-fenton-llawhaden]] O’r llethr islaw ei furiau, meddai, ceid ‘golygfa hudolus dros droeon yr afon urddasol honno, Cleddau’, a thu ôl i’r adfail codai llinell hir bryniau’r Preseli.[[cite:cb05-fenton-llawhaden]]",
        "## Cylchfur ar y Ffin",
        "Nid o garreg yr oedd y castell cyntaf. Tua 1115 codwyd cylchfur o bridd a phren yma, ar y ffin rhwng y tir a ddaliai’r Cymry o hyd a’r tir a gymerwyd gan y Normaniaid a’r Fflemiaid.[[cite:f18c-coflein-llawhaden]] Eiddo esgobion Tyddewi ydoedd, a gwarchodai ymyl ddwyreiniol eu tiroedd yn Nyfed. Daugleddau oedd enw’r tir rhwng y ddwy afon Cleddau, o’r Gymraeg am ddau gleddyf.[[cite:cb05-gerald-cleddau]] I’r de ac i’r gorllewin roedd Rhos, lle y plannwyd y Fflemiaid yn 1105, ac i’r gogledd ac i’r dwyrain roedd y bryniau lle cadwai’r Cymry eu rheolaeth eu hunain.",
        "Yn 1188 aeth Gerallt Gymro heibio islaw’r castell gyda’r Archesgob Baldwin, wrth iddynt fynd o amgylch Cymru i godi gwŷr i’r groesgad. O Hendy-gwyn croesodd y fintai ‘dair afon, Taf, yna Cleddau, dan Lanwadein, ac wedyn gangen arall o’r un afon’, a dod felly i Hwlffordd. Ychwanegodd Colt Hoare, a gyfieithodd Gerallt, mewn nodyn mai Lawhaden oedd Lanwadein, ‘pentref bychan tua phedair milltir o Arberth, ar lan afon Cleddau’.[[cite:cb05-gerald-cleddau]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> event-geralds-journey.html | Taith Gerallt o amgylch Cymru yn 1188",
        "## Yr Arglwydd Rhys yn Cipio Llanhuadain",
        "Yn yr un blynyddoedd roedd yr Arglwydd Rhys, tywysog Deheubarth, yn ennill cestyll y de-orllewin yn ôl fesul un. Ddiwedd 1189 cipiodd Sanclêr a’i roi i’w fab Hywel Sais. Yn 1190 ailgododd gaer Cydweli, ac yn 1191 cipiodd Nanhyfer, prif gastell Cemais, a’i roi i’w fab Gruffudd.[[cite:cb05-lloyd-1192]]",
        "Yn 1192 trodd ei olwg at Lanhuadain. Ysgrifennodd J. E. Lloyd mai ‘prif nod yr ymosod oedd Llanhuadain, cartref yr Esgob Peter o Dyddewi’, ac mai Gruffudd a’i cipiodd, gan agor y ffordd i Ddaugleddau.[[cite:cb05-lloyd-1192]] Mae Brut y Tywysogion yn rhoi’r clod i’r tywysog ei hun: yn 1192, meddai, ‘a’r Arglwydd Rhys a gymerth gastell Llanhuadain’.[[cite:cb05-brut-1192]] Yr un flwyddyn gosodwyd gwarchae hir ar Abertawe, a bu bron i’r castell syrthio drwy newyn.[[cite:cb05-lloyd-1192]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys, tywysog Deheubarth",
        "-> battle-the-lord-rhys-takes-the-castles.html | Yr Arglwydd Rhys yn cipio’r cestyll",
        "## Ei Chwalu Hyd y Llawr, 1193",
        "Y flwyddyn wedyn synnodd Hywel Sais gastell Cas-wis, gyda’i arglwydd Philip fab Wizo a’i deulu, ac enillwyd Daugleddau i’r Cymry.[[cite:cb05-lloyd-1192]] Ysgrifennodd Lloyd fod meibion Rhys bellach wedi cipio mwy o gestyll nag y gallent eu hamddiffyn.[[cite:cb05-lloyd-1192]] Felly gadawodd Hywel, o weld na allai ddal yr holl gestyll heb chwalu rhai ohonynt, i’w wŷr ef a gwŷr ei frawd Maelgwn dynnu castell Llanhuadain i lawr.[[cite:ch3-brut-1193]]",
        "Clywodd y Fflemiaid am hyn ac ymgasglu’n ddirybudd yn erbyn y ddau frawd. Ymosodasant arnynt, lladd llawer o’u gwŷr a’u gyrru ar ffo. Ond dywed y Brut i’r Cymry ddod yn ôl ar unwaith, ymgasglu o amgylch y castell a’i chwalu hyd y llawr.[[cite:ch3-brut-1193]] Mae cofnod Coflein o’r safle’n cytuno i’r cylchfur gael ei chwalu yn 1193.[[cite:f18c-coflein-llawhaden]] Am gyfnod nid oedd castell yn Llanhuadain o gwbl.",
        "-> battle-llawhaden-castle-razed.html | Chwalu castell Llanhuadain, 1193",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "## Yr Esgobion yn Codi Eto",
        "Pan ddaeth yr esgobion yn ôl, codasant er cysur gymaint ag er rhyfel. Credai Fenton mai Thomas Beke, esgob o 1280, oedd prif adeiladydd y castell newydd. Roedd Beke yn ‘hoff iawn’ o Lanhuadain, prynodd dir gerllaw, a dyddiwyd y rhan fwyaf o’i weithredoedd oddi yma.[[cite:cb05-fenton-llawhaden,cb05-fenton-bishops]] Cafodd hefyd yr anrhydedd o groesawu’r Brenin Edward I a’i frenhines yn westeion pan ddaethant ar bererindod i greirfa Dewi Sant.[[cite:cb05-fenton-bishops]]",
        "Yn 1287 sefydlodd Beke ysbyty yn y pentref. Dywedai ei reol nad oedd tŷ yn yr esgobaeth i weithredoedd trugaredd, ac felly yn Llanhuadain, lle’r oedd eisoes wedi codi capel gweddi, roedd i fod ysbyty lle y gallai pererinion, plant amddifad tlawd, yr hen, y cleifion a dieithriaid ar eu taith gael llety. Y Brawd William oedd ei brior cyntaf, a rhoddodd Beke iddo dir a brynodd ei hun.[[cite:cb05-fenton-llawhaden]] Ysgrifennodd Lewis mai man gorffwys i bererinion ar eu ffordd i greirfa Dewi ydoedd, a bod rhan ohono’n dal i sefyll wrth ochr y ffordd yn ei ddydd ef, dan eiddew.[[cite:cb05-lewis-llawhaden]]",
        "Dengys rhestr Fenton o dai’r esgob mor fawr yr oedd yr esgobaeth wedi tyfu. Roedd palasau neu faenorau yn Nhyddewi, Trefin, castell Llanhuadain a Llandyfái yn Sir Benfro, yn Llandygwydd yng Ngheredigion, ac yn Llanddew ac Aberhonddu.[[cite:cb05-fenton-bishops]] Dyddiodd yr Esgob Henry de Gower, a gododd y palas mawr yn Nhyddewi, lawer o’i weithredoedd yn Llanhuadain ac yn Llandyfái hefyd.[[cite:cb05-fenton-bishops]]",
        "-> place-stdavids.html | Tyddewi, dinas Dewi",
        "-> event-the-bishops-palace-at-st-davids.html | Llys yr Esgob yn Nhyddewi",
        "## Palas y Bedwaredd Ganrif ar Ddeg",
        "O’r bedwaredd ganrif ar ddeg y daw’r rhan fwyaf o’r castell a welir heddiw. Ysgrifenna Cadw i’r Esgob David Martin ei ailgodi ar ei ffurf bresennol, gydag ystafelloedd preifat o amgylch cwrt, llety i westeion a llety i garsiwn a arhosai yno drwy’r amser. Ychwanegwyd blaen y porthdy yn ddiweddarach yn yr un ganrif, ac mae’n dal i sefyll i’w lawn uchder.[[cite:f18c-cadw-llawhaden]] Mae Cadw yn ei alw’n blasty caerog yn fwy na chastell rhyfel, wedi’i godi i esgobion cyfoethog Tyddewi, gyda chymysgedd anarferol o nodweddion milwrol ac addurnol.[[cite:cb05-cadw-llawhaden]]",
        "Cymerodd yr Esgob Adam Houghton, a fu’n esgob o 1362, ddiddordeb mawr hefyd. Ysgrifennodd Fenton y ‘gellid dweud iddo ailgodi’ Llanhuadain, gan newid ei olwg allanol a’i harddu o’i fewn.[[cite:cb05-fenton-bishops]] Mewn gweithred o 1383 rhoddodd Houghton dir i John Fawley a’i wraig Elen, a galw Fawley yn ‘gwnstabl ein castell yn Llanhuadain a meistr ein gweithfeydd’.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Credai Fenton fod hyn yn gwneud Fawley yn bensaer i’r esgob, yng ngofal ei adeiladu yn yr eglwys gadeiriol a’i goleg yno yn ogystal ag yn Llanhuadain. Yn nyddiau Fenton ei hun roedd disgynyddion Fawley, y Foleys, yn dal i fyw ar y tir a roddwyd iddo, yn Ridgeway.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]]",
        "## Porthdy, Tyrau a Chapel",
        "Roedd ffos o amgylch y castell, a deuid i mewn o’r de dros bont godi.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Roedd y porth ei hun o ffurf anarferol. Gwelodd Fenton yn gyntaf y bwa y crogai’r porth arno, yna ail fwa’n sefyll ymhellach allan ac yn uwch, ac yn olaf drydydd, ymhellach ymlaen eto, ar union ben y mur. Safai’r porth rhwng dau dŵr crwn mawr, ac roedd ystafell uchaf yr un ar y dde â chromen garreg ac yn gyfan bron.[[cite:cb05-fenton-llawhaden]] Roedd mowldin label dros y ffenestri uwchben y porth.[[cite:cb05-fenton-llawhaden]]",
        "Tu hwnt i’r porth safai dau dŵr wythonglog tal. Credai Fenton i’r cyntaf gael ei rannu’n ddwy ystafell breifat, ‘y gallai’r modernwyr eu galw’n ystafelloedd gwisgo’, pob un â’i geudy ei hun, yn gwasanaethu dwy siambr wely.[[cite:cb05-fenton-llawhaden]] Ysgrifennodd Lewis fod y tyrau hyn yn dal yr ystafelloedd gwladol a’r ystafelloedd lle trigai’r esgobion.[[cite:cb05-lewis-llawhaden]] Ar yr ochr ddwyreiniol efallai fod rhes o siambrau cromennog hardd, a deuid i mewn iddynt drwy ddrysau pigfain, yn dal y ceginau a’r selerau.[[cite:cb05-fenton-llawhaden]] Roedd yr adeilad cyfan o gerrig nadd ac wedi’i orffen yn dda iawn.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]]",
        "Y capel oedd trysor y lle. Fe’i priodolodd Fenton i’r Esgob Edward Vaughan, ‘gŵr o ysbryd mawr, chwaeth a gwariant’, a ychwanegodd gapel newydd i’r castell yn gynnar yn yr unfed ganrif ar bymtheg. Yn 1810 roedd ei fur deheuol yn dal i sefyll gyda thair ffenestr hardd, wrth ymyl tŵr sgwâr wedi’i orffen yn gain.[[cite:cb05-fenton-llawhaden,cb05-fenton-bishops]] Galwodd Lewis ef yn ‘gapel bychan ond cain iawn’.[[cite:cb05-lewis-llawhaden]]",
        "## Y Farwniaeth a’r Uchel Lys",
        "Roedd Llanhuadain yn bwysig am fwy na’i ystafelloedd. Ysgrifennodd Fenton mai’r castell oedd y ‘caput baroniae’, pen y farwniaeth, y byddai esgobion Tyddewi’n eistedd yn y senedd o’i herwydd, a dywedodd Lewis yr un peth: pen y farwniaeth ydoedd, y hawliai’r esgobion eu sedd yn Nhŷ’r Arglwyddi drwyddi.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]]",
        "Hwn hefyd oedd llys uchaf yr esgobion. Roedd gan yr esgob lysoedd llai ar draws ei diroedd, ond ohonynt roedd apêl i’r uchel lys yn Llanhuadain, lle y penderfynid pob achos o bwys mawr. Dyfynnodd Fenton yr hen reol yn Lladin: rhaid gorffen pob mater anodd a phob barn amheus yn uchel lys Llanhuadain.[[cite:cb05-fenton-bishops]] Dan Harri VIII roedd James Levet a John Rawlins yn gwnstabliaid y castell ac yn geidwaid y parc a’r gwningar, a Henry Scourfield, o un o deuluoedd hynaf y sir, yn geidwad y parc ac yn fforestwr Llwydiarth.[[cite:cb05-fenton-bishops,cb05-fenton-llawhaden]]",
        "O amgylch y castell roedd parc mawr, y gellid olrhain ei furiau o waith maen rhagorol o hyd yn amser Fenton, ac yn nyddiau Leland roedd gan yr esgobion fforest o geirw coch yn Llwydiarth hefyd.[[cite:cb05-fenton-llawhaden,cb05-lewis-llawhaden]] Ysgrifennodd Lewis fod y tir o fewn hen furiau’r parc ymhlith y cyfoethocaf yn y sir.[[cite:cb05-lewis-llawhaden]]",
        "## Gwrthryfel Glyndŵr",
        "Yn 1402 a 1403 ysgydwodd gwrthryfel Owain Glyndŵr Gymru gyfan, a theimlodd Sir Benfro ef i’r byw. Canfu Fenton i’r brenin, ym mhedwaredd flwyddyn Harri IV, oherwydd y braw a achosodd y gwrthryfel, anfon gorchymyn at yr Esgob Guy de Mona. Roedd yr esgob i osod garsiwn yn ei gastell yn Llanhuadain a’i baratoi i wrthsefyll y gelyn, neu golli’r castell a’i holl faenorau.[[cite:cb05-fenton-llawhaden]] Mor fawr oedd yr ofn rhag byddin Owain fel bu rhaid gwneud hyd yn oed balas esgob yn gaer unwaith eto.",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Plwm Barlow a Thrwydded i’w Chwalu",
        "Daeth y diwedd gyda’r Diwygiad. Roedd William Barlow, esgob dan Harri VIII, am symud yr esgobaeth o Dyddewi i Gaerfyrddin. Mae Fenton a Lewis ill dau’n cofnodi iddo dynnu’r plwm oddi ar doeon Llanhuadain a phalas Tyddewi, ac yna ddefnyddio’r adfail a wnaeth ei hun yn rheswm dros y symud.[[cite:cb05-fenton-bishops,cb05-lewis-llawhaden]] O hynny ymlaen gadawyd i’r castell ddadfeilio.[[cite:cb05-lewis-llawhaden]]",
        "Bu bron i waeth ddilyn. Ar 10 Chwefror 1616 rhoddodd yr Archesgob Abbot drwydded i’r Esgob Richard Milbourne chwalu castell Llanhuadain. Ond symudwyd Milbourne i Carlisle cyn i’r gwaith ddechrau, ac arbedwyd y castell.[[cite:cb05-fenton-llawhaden,cb05-fenton-bishops]] Galwodd Fenton y cynllun yn ‘fwriad cableddus’ bron, a bu’n falch fod Llanhuadain yn aros o hyd, ‘er mewn balchder adfeiliedig, yn wrthrych hynod o hardd’.[[cite:cb05-fenton-llawhaden]]",
        "## Adfail Gwerth Ei Achub",
        "Er hynny, nid oedd y cerrig yn ddiogel. Cwynodd Fenton i lawer o’r adfail gael ei ysbeilio yn ei amser ef ‘yn gwbl gywilyddus a diangen’ am gerrig i drwsio’r ffyrdd. Erfyniodd ar yr esgobion i’w atal, gan fod adfeilion o’r fath yn ‘fagnedau na ellir eu gwrthsefyll’ a dynnai deithwyr i Gymru.[[cite:cb05-fenton-llawhaden]] Ar yr ochr ogledd-orllewinol roedd y muriau wedi syrthio a’r tir dan flociau mawr, a thyfai onnen yng nghanol y cwrt.[[cite:cb05-fenton-llawhaden]]",
        "Cafodd Lewis, yn ysgrifennu yn 1849, ‘adfail mawreddog a hybarch’ o hyd, gyda’r porth rhwng ei dyrau mewn cyflwr gweddol, y ddau dŵr wythonglog, rhan o’r capel a darnau o’r muriau allanol.[[cite:cb05-lewis-llawhaden]] Heddiw mae Cadw yn gofalu am y castell. Saif ychydig oddi ar yr A40, ymysg coedydd a thir fferm tonnog, a deuir i mewn ar hyd llethr byr anwastad. Yr orsaf agosaf yw Clunderwen, 4.5 milltir i ffwrdd.[[cite:cb05-cadw-llawhaden]]",
        "O sefyll yn y cwrt heddiw, mae’n hawdd gweld dau fywyd y lle. Mae’r bryn serth a’r ffos ddofn yn sôn am flynyddoedd y ffin ac am 1193, pan dynnodd meibion yr Arglwydd Rhys y castell cyntaf i lawr. Mae’r porthdy tal, y tyrau preifat a ffenestri’r capel yn sôn am yr esgobion, eu gwesteion a’u llysoedd. Ychydig o gestyll Cymru sy’n adrodd y ddwy stori mor glir mewn un olygfa.",
        "## Rhagor i’w Ddarllen",
        "-> place-kidwelly.html | Castell Cydweli, a ailgododd yr Arglwydd Rhys yn 1190",
        "-> battle-narberth-and-wiston.html | Arberth a Chas-wis",
        "-> town-haverfordwest.html | Hwlffordd",
    ])

# =====================================================================================================================
LONG["ogmore-castle"] = dict(
    en=[
        "Ogmore Castle stands on the south bank of the Ewenny, just before it joins the Ogmore, beside a line of old stepping stones that still cross the river.[[cite:g08-blb-ogmore,cb05-cadw-ogmore]] Its tall broken keep is one of the earliest stone keeps in Wales.[[cite:g08-coflein-ogmorecastle]] With Coity and Newcastle it was one of three castles built to guard the Vale of Glamorgan against the Welsh-held lands to the west.[[cite:f13c-cadw-ogmore]] Yet the story of Ogmore does not begin with the Normans. A stone found in its walls carries the words of a gift made to the church more than a thousand years ago.",
        "|| Stands | On the south bank of the Ewenny, near the mouth of the Ogmore[[cite:cb05-lewis-stbrides,g08-blb-ogmore]]",
        "|| Founded | By William de Londres, early in the twelfth century[[cite:g08-coflein-ogmorecastle,cb05-clark-mma-ogmore]]",
        "|| Keep | Early twelfth century, one of the first of its kind in Wales[[cite:g08-coflein-ogmorecastle]]",
        "|| Owned by | The Duchy of Lancaster since the marriage of 1298[[cite:g08-coflein-ogmorecastle,cb05-clark-lom-ogmore]]",
        "|| Welsh name | Castell Ogwr",
        "## The Stone of Arthmael",
        "In 1929 a broken shaft of sandstone was found built into the base of a nineteenth-century lime kiln at Ogmore Castle. It is part of a carved cross of about 1000 to 1050, a little over a metre high, and it now belongs to Amgueddfa Cymru.[[cite:f13c-amgueddfa-ogmore]] Its faded words are believed to read: ‘Let it be known that this portion of land is given by Arthmael to the glory of God and to Gliguis and Nertat and Filie the Bishop.’[[cite:f13c-nation-ogmore]] A copy of the stone now stands on a plinth at the castle.[[cite:f13c-nation-ogmore]]",
        "The museum thinks the carver copied the words from a master written on a wax tablet, and that the stone records the giving of a field to the church.[[cite:f13c-amgueddfa-ogmore]] So before any castle stood here, this was Welsh land with Welsh landowners, and a man named Arthmael marked his gift in stone for all to read.",
        "## The Fall of Morgannwg",
        "The kingdom of Morgannwg fell in the years after 1090. Its last king, Iestyn ap Gwrgant, was overthrown by Robert fitz Hamon, who kept the rich coast lands from the Rhymney to the Afan in his own hands.[[cite:b3h-lloyd-glam,f24a-lloyd2-iestyn]] The land between the Neath and the Afan was given back to Iestyn’s son Caradog, and his line held it for a long time.[[cite:f24a-lloyd2-iestyn]] Around the edge of the lowland Fitzhamon set his knights. Payn of Turberville held Coity, between the Ogmore and the Ewenny, and ‘William of London at Ogmore Castle’ was among the most powerful of them.[[cite:b3h-lloyd-glam]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "Samuel Lewis wrote that, on the fall of Iestyn, Fitzhamon gave William de Londres Dunraven together with the lordship and castle of Ogmore.[[cite:cb05-lewis-stbrides]] G. T. Clark thought de Londres was probably more powerful than any of the other lords. He held Ogmore with the smaller manor of Dunraven beneath it.[[cite:cb05-clark-lom-ogmore]]",
        "-> place-dindryfan.html | Dindryfan, Dunraven",
        "## William de Londres Builds",
        "Coflein says that William de Londres founded Ogmore Castle as early as 1116, on the south bank of the Ewenny.[[cite:g08-coflein-ogmorecastle]] Clark too named him as ‘the founder of the castle of Ogmore’.[[cite:cb05-clark-mma-ogmore]] At first it was a castle of earth and timber.[[cite:f13c-cadw-ogmore,g08-blb-ogmore]] Unusually, the banks and ditches of those first years can still be clearly seen, because the later stone work did not bury them. A deep ditch was dug round the inner ward, and it was made to fill with sea water at high tide.[[cite:f13c-cadw-ogmore]]",
        "The place was chosen well. The stepping stones mark an old crossing of the river, and the castle stood where it could watch the fords into the Vale.[[cite:g08-blb-ogmore,f13c-cadw-ogmore]] Lewis tells a story of these early days. While William was away, the castle was attacked by the Welsh, and his butler Arnold defended it so bravely that William gave him the castle and manor of Dunraven. Arnold was knighted, and from his office he took the name Sir Arnold Butler, which his family kept for many generations.[[cite:cb05-lewis-stbrides]]",
        "William did not stop at the Ogmore. G. T. Clark wrote that he was one of the Norman knights who helped Fitzhamon in the conquest of Glamorgan, and that he later pushed west into Carmarthenshire, no doubt in 1093, when the Normans ravaged Gower, Kidwelly and Ystrad Tywi.[[cite:cb05-clark-mma-ogmore,kw-brut-1093]] There he is said to have won the lands of Kidwelly and Carnwyllion. Brut y Tywysogion remembered that year bitterly: ‘the countries remained a desert’.[[cite:kw-brut-1093]]",
        "## The Keep",
        "The castle was soon rebuilt in stone.[[cite:f13c-cadw-ogmore]] Its keep, built in the early twelfth century, possibly by William’s son Maurice, is one of the earliest of its type in Wales.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Clark called it a square keep ‘of undoubted Norman pattern, doubtless the work of the first or second de Londres’, and wrote that, though injured, it was still standing.[[cite:cb05-clark-lom-ogmore,cb05-clark-mma-ogmore]] He also named Ogmore as one of only two or three castles in Wales, apart from Chepstow, that showed ‘decided Norman features’.[[cite:cb05-clark-mma-norman]]",
        "At first the keep had two storeys. A third was added later, with a stair turret and a garderobe.[[cite:t3c-coflein-ogmore]] To the north-east of it is a cellar of the late twelfth century.[[cite:t3c-coflein-ogmore]]",
        "## Maurice de Londres and Gwenllian",
        "The de Londres family did not stay only in Glamorgan. Towards the end of the reign of Henry I the lordship of Kidwelly passed to Maurice of London, ‘whose family were settled at Ogmore’.[[cite:kw-lloyd-1106]] Clark wrote that their lands lay mostly in Carmarthenshire, with Kidwelly as their chief seat, and that although they built Ogmore they mostly lived at Kidwelly.[[cite:cb05-clark-lom-ogmore]]",
        "Gerald of Wales told a story of Maurice from the quiet years of Henry I. Maurice had a forest near Kidwelly full of deer, and he guarded his venison closely. His wife wanted the deer thinned, so she told him they were attacking the sheep on his pastures by the sea, and to prove it she had wool put inside two stags that were killed. Maurice then let his dogs loose on the herd.[[cite:kw-gerald-park]]",
        "In 1136 Maurice faced one of the bravest leaders in Welsh history. Henry I had died, and the Cymry rose across the south. While her husband Gruffudd ap Rhys was in Gwynedd seeking help, Gwenllian, daughter of Gruffudd ap Cynan, led an army into Kidwelly, ‘like the queen of the Amazons, and a second Penthesilea’, in Gerald of Wales’s words.[[cite:g04-gerald-kidwelly,b3f-lloyd-1136]] She was met by Maurice de Londres and the bishop’s constable. Her son Morgan was killed, her son Maelgwn was taken, and Gwenllian herself was put to death with many of her followers. The field is still called Maes Gwenllian.[[cite:g04-gerald-kidwelly]]",
        "-> person-gwenllian.html | Gwenllian ferch Gruffudd ap Cynan",
        "-> battle-maes-gwenllian.html | Gwenllian and the Great Revolt",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "## Ewenny Priory",
        "In 1141 Maurice of London, lord of Ogmore and Kidwelly, gave certain churches near the river Ewenny to St Peter’s Abbey at Gloucester, and so the priory of Ewenny was founded as a small cell of that great house.[[cite:kw-lloyd-1141]] Clark said that William de Londres and his son Maurice were its founders together.[[cite:cb05-clark-lom-ogmore]] Its church still stands in ‘its massive Norman strength’ close to the castle.[[cite:kw-lloyd-1141]] Cadw calls it an unusually warlike religious house, with strong walls and gates.[[cite:d1s-cadw-ewenny]]",
        "In 1188 Gerald of Wales and Archbishop Baldwin rode from Llandaff ‘by the little cell of Ewenith’ on their way to Margam, so they passed close by Ogmore.[[cite:cb05-gerald-ewenny]]",
        "-> place-ewenny-priory.html | Ewenny Priory",
        "-> place-margam.html | Margam Abbey",
        "## The Lord Rhys and William of London",
        "Maurice’s son William succeeded to Ogmore and Kidwelly in about 1160.[[cite:kw-lloyd-1190]] He soon found himself facing the Lord Rhys. By 1190 the prince of Deheubarth had already taken the region of Kidwelly from William, and in that year he strengthened his hold on it by rebuilding the ruined fortress at its centre.[[cite:kw-lloyd-1190]] So for a time the lords of Ogmore lost their great western lordship to the prince of the south.",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> place-kidwelly.html | Kidwelly Castle",
        "## Stone Walls and a Hall",
        "In the early thirteenth century the timber fence round the inner ward was replaced by a curtain wall of stone, and a hall was built.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Coflein notes that the gatehouse was simply part of the curtain wall, and still keeps the stone supports of its drawbridge.[[cite:t3c-coflein-ogmore]] Clark noticed the same plain plan. At Ogmore there was no gatehouse, ‘only an opening in the wall’, and a tower stood beside the gateway with no way through from one to the other, as at Cardiff.[[cite:cb05-clark-mma-ogmore]]",
        "## Hawise, Chaworth and Lancaster",
        "The line of de Londres ended with an heiress, Hawise. In July 1223 she married Walter de Breos, who held Kidwelly and Carnwyllion through her. After his death she married again early in 1244, and carried her inheritance, which included the lordship of Ogmore, to Patrick of Chaworth.[[cite:cb05-lloyd-1244]]",
        "The castle stayed with the heirs of de Londres until 1298. In that year Maud de Chaworth married Henry of Lancaster, and Ogmore became part of the lands of the house of Lancaster.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Clark wrote that the lordship never again had a lord who lived there, but that it was always held together.[[cite:cb05-clark-lom-ogmore]] When Henry of Lancaster became king as Henry IV in 1399, the castle passed to the crown with the duchy.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]]",
        "## The Court House",
        "As a fortress Ogmore mattered less and less, but as a centre of law it lived on. The court house in the outer ward is said to have been rebuilt in 1454–5.[[cite:g08-blb-ogmore]] The rest of the castle was abandoned between the 1530s and 1631, but the court house stayed in use until 1803.[[cite:g08-coflein-ogmorecastle]] For hundreds of years, then, the people of the lordship still came to Ogmore to settle their disputes.",
        "John Leland saw it in the reign of Henry VIII. ‘Ogor Castelle stondith on the Est Ripe of Ogor,’ he wrote, ‘on a playn ground a mile above the mouth of Ogor, and ys meatly welle maintainid. It longgid ons to Lounder, now to the King.’[[cite:cb05-lewis-stbrides]] By 1631 it was falling into decay.[[cite:g08-blb-ogmore]]",
        "## The Duchy of Lancaster",
        "Lewis, writing in 1849, noted that the castle and lordship of Ogmore had come to the first Duke of Lancaster by marriage with the de Londres heiress, and were still part of the duchy, then held by the crown.[[cite:cb05-lewis-stbrides]] Clark said the same in 1883: Ogmore ‘is now a part of the Duchy of Lancaster’.[[cite:cb05-clark-lom-ogmore]] The ruins stand on the south bank of the Ewenny, which parts the parish of St Bride’s Major from Merthyr Mawr.[[cite:cb05-lewis-stbrides]]",
        "## Ogmore Today",
        "Cadw cares for the castle today. Most of the site is flat and can be seen from the ground, and sheep from the fields around sometimes wander in.[[cite:cb05-cadw-ogmore]] The river is tidal. At spring tides it floods the car park by the river and can spread into the castle grounds, and local riders bring their horses down to cool them in the water.[[cite:cb05-cadw-ogmore]] The old stepping stones are still there, though Cadw warns that they are slippery and uneven.[[cite:cb05-cadw-ogmore]]",
        "Walk round the ruin and the whole story can be read in order. The banks of William de Londres, the tall keep of the early twelfth century, the cellar, the curtain wall and hall of the thirteenth century, and the court house of the fifteenth all stand together in one small space.[[cite:f13c-cadw-ogmore,g08-coflein-ogmorecastle,t3c-coflein-ogmore]] And by them stands the stone of Arthmael, a reminder that this was Welsh land, given to God by a Welshman, long before any of them were built.[[cite:f13c-nation-ogmore]]",
        "## More to Read",
        "-> place-coity-castle.html | Coity Castle, one of the three",
        "-> town-ogmore-by-sea.html | Ogmore-by-Sea",
        "-> town-bridgend.html | Bridgend",
    ],
    cy=[
        "Saif Castell Ogwr ar lan ddeheuol Ewenni, ychydig cyn iddi ymuno ag Ogwr, wrth res o hen gerrig sarn sy’n dal i groesi’r afon.[[cite:g08-blb-ogmore,cb05-cadw-ogmore]] Mae ei orthwr tal drylliedig yn un o’r gorthwrau carreg cynharaf yng Nghymru.[[cite:g08-coflein-ogmorecastle]] Gyda Choety a’r Castell Newydd roedd yn un o dri chastell a godwyd i warchod Bro Morgannwg rhag y tiroedd a ddaliai’r Cymry i’r gorllewin.[[cite:f13c-cadw-ogmore]] Ac eto nid gyda’r Normaniaid y mae hanes Ogwr yn dechrau. Mae carreg a gafwyd yn ei muriau yn dwyn geiriau rhodd i’r eglwys dros fil o flynyddoedd yn ôl.",
        "|| Saif | Ar lan ddeheuol Ewenni, ger aber Ogwr[[cite:cb05-lewis-stbrides,g08-blb-ogmore]]",
        "|| Sefydlwyd | Gan William de Londres, yn gynnar yn y ddeuddegfed ganrif[[cite:g08-coflein-ogmorecastle,cb05-clark-mma-ogmore]]",
        "|| Gorthwr | Dechrau’r ddeuddegfed ganrif, un o’r cyntaf o’i fath yng Nghymru[[cite:g08-coflein-ogmorecastle]]",
        "|| Perchennog | Dugiaeth Caerhirfryn er priodas 1298[[cite:g08-coflein-ogmorecastle,cb05-clark-lom-ogmore]]",
        "|| Enw Cymraeg | Castell Ogwr",
        "## Carreg Arthmael",
        "Yn 1929 cafwyd coes dywodfaen doredig wedi’i hadeiladu i waelod odyn galch o’r bedwaredd ganrif ar bymtheg yng Nghastell Ogwr. Mae’n rhan o groes gerfiedig o tua 1000 i 1050, ychydig dros fetr o uchder, ac mae bellach yn eiddo i Amgueddfa Cymru.[[cite:f13c-amgueddfa-ogmore]] Credir bod ei geiriau pŵl yn darllen: ‘Bydded hysbys fod y darn tir hwn yn cael ei roi gan Arthmael er gogoniant Duw ac i Gliguis a Nertat a Filie yr Esgob.’[[cite:f13c-nation-ogmore]] Saif copi o’r garreg ar blinth yn y castell erbyn hyn.[[cite:f13c-nation-ogmore]]",
        "Cred yr amgueddfa i’r cerfiwr gopïo’r geiriau o batrwm a ysgrifennwyd ar dabled gwyr, a bod y garreg yn cofnodi rhoi cae i’r eglwys.[[cite:f13c-amgueddfa-ogmore]] Felly cyn i unrhyw gastell sefyll yma, tir Cymreig oedd hwn gyda thirfeddianwyr Cymreig, a nododd gŵr o’r enw Arthmael ei rodd mewn carreg i bawb ei darllen.",
        "## Cwymp Morgannwg",
        "Syrthiodd teyrnas Morgannwg yn y blynyddoedd wedi 1090. Dymchwelwyd ei brenin olaf, Iestyn ap Gwrgant, gan Robert fitz Hamon, a gadwodd diroedd cyfoethog yr arfordir o Rymni i Afan yn ei law ei hun.[[cite:b3h-lloyd-glam,f24a-lloyd2-iestyn]] Rhoddwyd y tir rhwng Nedd ac Afan yn ôl i Garadog fab Iestyn, a daliodd ei linach ef am amser hir.[[cite:f24a-lloyd2-iestyn]] O amgylch ymyl y fro gosododd Fitzhamon ei farchogion. Daliai Payn de Turberville Goety, rhwng Ogwr ac Ewenni, ac roedd ‘William o Lundain yng Nghastell Ogwr’ ymhlith y mwyaf grymus ohonynt.[[cite:b3h-lloyd-glam]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "Ysgrifennodd Samuel Lewis i Fitzhamon, wedi cwymp Iestyn, roi Dwnrhefn i William de Londres ynghyd ag arglwyddiaeth a chastell Ogwr.[[cite:cb05-lewis-stbrides]] Credai G. T. Clark fod de Londres yn fwy grymus mae’n debyg nag un o’r arglwyddi eraill. Daliai Ogwr gyda maenor lai Dwnrhefn dano.[[cite:cb05-clark-lom-ogmore]]",
        "-> place-dindryfan.html | Dindryfan, Dwnrhefn",
        "## William de Londres yn Codi Castell",
        "Dywed Coflein i William de Londres sefydlu Castell Ogwr mor gynnar â 1116, ar lan ddeheuol Ewenni.[[cite:g08-coflein-ogmorecastle]] Enwodd Clark yntau ef yn ‘sylfaenydd castell Ogwr’.[[cite:cb05-clark-mma-ogmore]] Castell o bridd a phren ydoedd i ddechrau.[[cite:f13c-cadw-ogmore,g08-blb-ogmore]] Yn anarferol, gellir gweld cloddiau a ffosydd y blynyddoedd cyntaf hynny’n glir o hyd, gan na chladdwyd hwy gan y gwaith carreg diweddarach. Torrwyd ffos ddofn o amgylch y ward fewnol, a’i gwneud i lenwi â dŵr môr gyda’r llanw.[[cite:f13c-cadw-ogmore]]",
        "Dewiswyd y lle yn dda. Mae’r cerrig sarn yn nodi hen fan croesi’r afon, a safai’r castell lle gallai wylio’r rhydau i’r Fro.[[cite:g08-blb-ogmore,f13c-cadw-ogmore]] Mae Lewis yn adrodd stori o’r dyddiau cynnar hyn. Tra oedd William i ffwrdd, ymosododd y Cymry ar y castell, ac amddiffynnodd ei fwtler Arnold ef mor ddewr nes i William roi castell a maenor Dwnrhefn iddo. Urddwyd Arnold yn farchog, ac o’i swydd cymerodd yr enw Syr Arnold Butler, a gadwodd ei deulu am genedlaethau lawer.[[cite:cb05-lewis-stbrides]]",
        "Ni pheidiodd William wrth Ogwr. Ysgrifennodd G. T. Clark ei fod yn un o’r marchogion Normanaidd a helpodd Fitzhamon i oresgyn Morgannwg, a’i fod wedyn wedi gwthio tua’r gorllewin i Sir Gaerfyrddin, yn 1093 heb os, pan anrheithiodd y Normaniaid Ŵyr, Cydweli ac Ystrad Tywi.[[cite:cb05-clark-mma-ogmore,kw-brut-1093]] Yno, meddir, enillodd diroedd Cydweli a Charnwyllion. Cofiai Brut y Tywysogion y flwyddyn honno’n chwerw: ‘arhosodd y gwledydd yn ddiffeithwch’.[[cite:kw-brut-1093]]",
        "## Y Gorthwr",
        "Ailgodwyd y castell mewn carreg yn fuan.[[cite:f13c-cadw-ogmore]] Mae ei orthwr, a godwyd yn gynnar yn y ddeuddegfed ganrif, efallai gan Maurice fab William, yn un o’r cynharaf o’i fath yng Nghymru.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Galwodd Clark ef yn orthwr sgwâr ‘o batrwm Normanaidd diamau, gwaith y de Londres cyntaf neu’r ail heb os’, ac ysgrifennodd ei fod, er wedi’i niweidio, yn dal i sefyll.[[cite:cb05-clark-lom-ogmore,cb05-clark-mma-ogmore]] Enwodd Ogwr hefyd yn un o ddau neu dri chastell yn unig yng Nghymru, ar wahân i Gas-gwent, a ddangosai ‘nodweddion Normanaidd pendant’.[[cite:cb05-clark-mma-norman]]",
        "Dau lawr oedd i’r gorthwr ar y dechrau. Ychwanegwyd trydydd yn ddiweddarach, gyda thŵr grisiau a geudy.[[cite:t3c-coflein-ogmore]] I’r gogledd-ddwyrain ohono mae seler o ddiwedd y ddeuddegfed ganrif.[[cite:t3c-coflein-ogmore]]",
        "## Maurice de Londres a Gwenllian",
        "Nid ym Morgannwg yn unig yr arhosodd teulu de Londres. Tua diwedd teyrnasiad Harri I aeth arglwyddiaeth Cydweli i Maurice o Lundain, ‘yr oedd ei deulu wedi ymsefydlu yn Ogwr’.[[cite:kw-lloyd-1106]] Ysgrifennodd Clark mai yn Sir Gaerfyrddin yr oedd eu tiroedd gan mwyaf, gyda Chydweli’n brif sedd iddynt, ac er iddynt godi Ogwr mai yng Nghydweli y trigent gan amlaf.[[cite:cb05-clark-lom-ogmore]]",
        "Adroddodd Gerallt Gymro stori am Maurice o flynyddoedd tawel Harri I. Roedd gan Maurice fforest ger Cydweli’n llawn ceirw, a gwarchodai ei gig carw’n ofalus. Roedd ei wraig am deneuo’r ceirw, felly dywedodd wrtho eu bod yn ymosod ar y defaid ar ei borfeydd wrth y môr, ac i brofi hynny rhoddodd wlân y tu mewn i ddau garw a laddwyd. Yna gollyngodd Maurice ei gŵn ar y gyr.[[cite:kw-gerald-park]]",
        "Yn 1136 wynebodd Maurice un o arweinwyr dewraf hanes Cymru. Roedd Harri I wedi marw, a chododd y Cymry ar draws y de. Tra oedd ei gŵr Gruffudd ap Rhys yng Ngwynedd yn ceisio cymorth, arweiniodd Gwenllian, merch Gruffudd ap Cynan, fyddin i Gydweli, ‘fel brenhines yr Amasoniaid, ac ail Penthesilea’, yng ngeiriau Gerallt Gymro.[[cite:g04-gerald-kidwelly,b3f-lloyd-1136]] Daeth Maurice de Londres a chwnstabl yr esgob i’w chyfarfod. Lladdwyd ei mab Morgan, daliwyd ei mab Maelgwn, a lladdwyd Gwenllian ei hun gyda llawer o’i dilynwyr. Gelwir y maes yn Faes Gwenllian o hyd.[[cite:g04-gerald-kidwelly]]",
        "-> person-gwenllian.html | Gwenllian ferch Gruffudd ap Cynan",
        "-> battle-maes-gwenllian.html | Gwenllian a’r Gwrthryfel Mawr",
        "-> person-gruffudd-ap-rhys.html | Gruffudd ap Rhys",
        "## Priordy Ewenni",
        "Yn 1141 rhoddodd Maurice o Lundain, arglwydd Ogwr a Chydweli, rai eglwysi ger afon Ewenni i Abaty Sant Pedr yng Nghaerloyw, ac felly sefydlwyd priordy Ewenni yn gell fechan i’r tŷ mawr hwnnw.[[cite:kw-lloyd-1141]] Dywedodd Clark mai William de Londres a’i fab Maurice a’i sefydlodd gyda’i gilydd.[[cite:cb05-clark-lom-ogmore]] Mae ei eglwys yn dal i sefyll yn ei ‘chadernid Normanaidd enfawr’ heb fod ymhell o’r castell.[[cite:kw-lloyd-1141]] Mae Cadw yn ei alw’n dŷ crefydd anarferol o ryfelgar, gyda muriau a phyrth cryf.[[cite:d1s-cadw-ewenny]]",
        "Yn 1188 marchogodd Gerallt Gymro a’r Archesgob Baldwin o Landaf ‘heibio i gell fechan Ewenni’ ar eu ffordd i Fargam, felly aethant heibio’n agos at Ogwr.[[cite:cb05-gerald-ewenny]]",
        "-> place-ewenny-priory.html | Priordy Ewenni",
        "-> place-margam.html | Abaty Margam",
        "## Yr Arglwydd Rhys a William o Lundain",
        "Etifeddodd William fab Maurice Ogwr a Chydweli tua 1160.[[cite:kw-lloyd-1190]] Yn fuan roedd yn wynebu’r Arglwydd Rhys. Erbyn 1190 roedd tywysog Deheubarth eisoes wedi cipio bro Cydweli oddi ar William, a’r flwyddyn honno cryfhaodd ei afael arni drwy ailgodi’r gaer adfeiliedig yn ei chanol.[[cite:kw-lloyd-1190]] Felly am gyfnod collodd arglwyddi Ogwr eu harglwyddiaeth fawr yn y gorllewin i dywysog y de.",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> place-kidwelly.html | Castell Cydweli",
        "## Muriau Carreg a Neuadd",
        "Yn gynnar yn y drydedd ganrif ar ddeg rhoddwyd llenfur o garreg yn lle’r ffens bren o amgylch y ward fewnol, a chodwyd neuadd.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Noda Coflein mai rhan o’r llenfur yn unig oedd y porthdy, a’i fod yn dal i gadw ategion carreg ei bont godi.[[cite:t3c-coflein-ogmore]] Sylwodd Clark ar yr un cynllun plaen. Nid oedd porthdy yn Ogwr, ‘dim ond bwlch yn y mur’, a safai tŵr wrth ochr y porth heb ffordd drwodd o’r naill i’r llall, fel yng Nghaerdydd.[[cite:cb05-clark-mma-ogmore]]",
        "## Hawise, Chaworth a Chaerhirfryn",
        "Daeth llinach de Londres i ben gydag aeres, Hawise. Yng Ngorffennaf 1223 priododd â Walter de Breos, a ddaliai Gydweli a Charnwyllion drwyddi hi. Wedi ei farw ef priododd eto yn gynnar yn 1244, a dwyn ei hetifeddiaeth, a gynhwysai arglwyddiaeth Ogwr, i Patrick o Chaworth.[[cite:cb05-lloyd-1244]]",
        "Arhosodd y castell gydag etifeddion de Londres tan 1298. Y flwyddyn honno priododd Maud de Chaworth â Henry o Gaerhirfryn, ac aeth Ogwr yn rhan o diroedd tŷ Caerhirfryn.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]] Ysgrifennodd Clark na fu gan yr arglwyddiaeth arglwydd a drigai yno byth wedyn, ond iddi gael ei dal ynghyd bob amser.[[cite:cb05-clark-lom-ogmore]] Pan ddaeth Henry o Gaerhirfryn yn frenin fel Harri IV yn 1399, aeth y castell i’r goron gyda’r ddugiaeth.[[cite:g08-coflein-ogmorecastle,g08-blb-ogmore]]",
        "## Y Llys",
        "Fel caer roedd Ogwr yn llai a llai pwysig, ond fel canolfan cyfraith bu fyw. Dywedir i’r llys yn y ward allanol gael ei ailgodi yn 1454–5.[[cite:g08-blb-ogmore]] Gadawyd gweddill y castell rhwng y 1530au a 1631, ond bu’r llys yn cael ei ddefnyddio tan 1803.[[cite:g08-coflein-ogmorecastle]] Am gannoedd o flynyddoedd, felly, deuai pobl yr arglwyddiaeth i Ogwr o hyd i setlo eu hanghydfodau.",
        "Gwelodd John Leland ef yn nheyrnasiad Harri VIII. ‘Ogor Castelle stondith on the Est Ripe of Ogor,’ ysgrifennodd, ‘on a playn ground a mile above the mouth of Ogor, and ys meatly welle maintainid. It longgid ons to Lounder, now to the King.’[[cite:cb05-lewis-stbrides]] Erbyn 1631 roedd yn dadfeilio.[[cite:g08-blb-ogmore]]",
        "## Dugiaeth Caerhirfryn",
        "Nododd Lewis, yn ysgrifennu yn 1849, fod castell ac arglwyddiaeth Ogwr wedi dod i Ddug cyntaf Caerhirfryn drwy briodas ag aeres de Londres, a’u bod yn dal yn rhan o’r ddugiaeth, a ddelid bryd hynny gan y goron.[[cite:cb05-lewis-stbrides]] Dywedodd Clark yr un peth yn 1883: mae Ogwr ‘yn awr yn rhan o Ddugiaeth Caerhirfryn’.[[cite:cb05-clark-lom-ogmore]] Saif yr adfeilion ar lan ddeheuol Ewenni, sy’n gwahanu plwyf Saint-y-brid oddi wrth Ferthyr Mawr.[[cite:cb05-lewis-stbrides]]",
        "## Ogwr Heddiw",
        "Mae Cadw yn gofalu am y castell heddiw. Mae’r rhan fwyaf o’r safle’n wastad ac i’w weld o’r llawr, a weithiau daw defaid o’r caeau o amgylch i mewn.[[cite:cb05-cadw-ogmore]] Mae’r afon yn llanwol. Adeg llanw mawr mae’n gorlifo’r maes parcio wrth yr afon a gall ledu i dir y castell, a daw marchogion lleol â’u ceffylau i lawr i’w hoeri yn y dŵr.[[cite:cb05-cadw-ogmore]] Mae’r hen gerrig sarn yno o hyd, er bod Cadw yn rhybuddio eu bod yn llithrig ac yn anwastad.[[cite:cb05-cadw-ogmore]]",
        "Cerddwch o amgylch yr adfail a gellir darllen yr holl hanes mewn trefn. Mae cloddiau William de Londres, gorthwr tal dechrau’r ddeuddegfed ganrif, y seler, llenfur a neuadd y drydedd ganrif ar ddeg, a llys y bymthegfed ganrif i gyd yn sefyll gyda’i gilydd mewn un llecyn bychan.[[cite:f13c-cadw-ogmore,g08-coflein-ogmorecastle,t3c-coflein-ogmore]] A gerllaw saif carreg Arthmael, i’n hatgoffa mai tir Cymreig oedd hwn, a roddwyd i Dduw gan Gymro, ymhell cyn codi’r un ohonynt.[[cite:f13c-nation-ogmore]]",
        "## Rhagor i’w Ddarllen",
        "-> place-coity-castle.html | Castell Coety, un o’r tri",
        "-> town-ogmore-by-sea.html | Aberogwr",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
    ])

# =====================================================================================================================
LONG["newcastle-castle-bridgend"] = dict(
    en=[
        "Newcastle Castle stands on a hill above the west bank of the river Ogmore, looking down on the town of Bridgend. Only its walls and one gateway are left, but that gateway is a finely carved Norman doorway that has stood almost untouched since the twelfth century.[[cite:cb05-cadw-newcastle,cb05-lewis-newcastle]] The castle gave its name to a parish and a whole hundred of Glamorgan, and with its neighbours at Coity and Ogmore it guarded the river crossings into the Vale of Glamorgan.[[cite:cb05-lewis-newcastle,cb05-cadw-newcastle]]",
        "|| Stands | On the west bank of the Ogmore, above Bridgend[[cite:cb05-lewis-newcastle]]",
        "|| Founded | By 1106[[cite:g08-coflein-newcastle]]",
        "|| Rebuilt | In stone in the 1180s, while Henry II held it[[cite:cb05-cadw-newcastle,g08-coflein-newcastle]]",
        "|| Plan | A roughly round walled enclosure with square towers[[cite:t3c-coflein-newcastle]]",
        "|| Welsh name | Y Castell Newydd",
        "## Two Castles on the Ogmore",
        "Bridgend grew up at a crossing of the Ogmore, and in Samuel Lewis’s day the river still divided it. On the east bank was Oldcastle, in the parish of Coity, and on the west bank was Newcastle.[[cite:t10-lewis-bridgend]] Lewis wrote that the parish of Newcastle lay on the west bank of the Ogmore, near where the Ewenni joins it, and that it took its name from a fortress built later than the old castle on the other side.[[cite:cb05-lewis-newcastle]]",
        "G. T. Clark thought the castle must be ‘certainly early, because it gives name to the parish’. The name Oldcastle survived in Bridgend, but where that older castle stood, or what it was, nobody knew.[[cite:cb05-clark-lom-newcastle]] Who built Newcastle is not known either. Clark wrote that it was uncertain, and Lewis said only that both castles had been put down to the Norman invaders.[[cite:cb05-clark-lom-newcastle,cb05-lewis-newcastle]]",
        "From the hill by the church there is a wide view. Lewis described the mouth of the Ogmore running into the Bristol Channel, the castles of Coity and Ogmore, and the woods along the river above.[[cite:cb05-lewis-newcastle]] From this one hilltop, then, a watchman could see both of the castle’s partners.",
        "## The Conquest of Glamorgan",
        "The castle was born in the conquest of Morgannwg. After Iestyn ap Gwrgant, the last king of Morgannwg, was overthrown, Robert fitz Hamon kept the rich coast lands from the Rhymni to the Afan for himself.[[cite:b3h-lloyd-glam,f24a-lloyd2-iestyn]] His knights held the lands around: Payn of Turberville at Coity, between the Ogmore and the Ewenni, and William of London at Ogmore.[[cite:b3h-lloyd-glam]] The land between the Neath and the Afan was given back ‘with wise generosity’ to Iestyn’s son Caradog, and his line held it for a long time after.[[cite:f24a-lloyd2-iestyn]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last king of Morgannwg",
        "Newcastle stood on the very edge of this lowland. Coflein says it was established by 1106.[[cite:g08-coflein-newcastle]] Cadw explains why it mattered: with Coity and Ogmore, Newcastle guarded the important river crossings that controlled the way into Glamorgan, at a time when much of this part of the country was under Welsh control.[[cite:cb05-cadw-newcastle]] The first castle here was most likely an earthwork, not stone.[[cite:cb05-cadw-newcastle]]",
        "## The Land of Morgan ap Caradog",
        "To the west of the castle the old Welsh rulers still held their land. Clark’s great collection of Glamorgan charters shows how close they were. A Welshman named Res Coh, who witnessed a charter in 1138, gave the monks of Margam land that had belonged to Ketherech ‘in the territory of Newcastle’, and with his brothers Roger, Cradoc, Ketherech and Gronw he gave more land between the Garw and the Ogmore.[[cite:cb05-cartae-cohs]] Clark thought the name Coh might come from the Welsh word coch, red.[[cite:cb05-cartae-cohs]]",
        "These gifts in the territory of Newcastle were confirmed by Morgan ap Caradog, the grandson of Iestyn, whom Clark called ‘the overlord’.[[cite:cb05-cartae-cohs,cb05-cartae-turberville]] So even in the shadow of the new castle, the line of the last king of Morgannwg still had the final word over the land.",
        "-> place-margam.html | Margam Abbey",
        "## The Rising of 1185",
        "In 1183 Earl William of Gloucester, lord of Glamorgan, died. His heiress was promised to the king’s son John, but the marriage did not take place for years, and meanwhile officials of the crown ran Glamorgan.[[cite:cb05-lloyd-1185]] In 1185 they faced a great Welsh rising. The towns of Cardiff and Kenfig were burnt, and the castle of Neath was so closely beset that knights had to be sent by sea to relieve it.[[cite:cb05-lloyd-1185]]",
        "J. E. Lloyd wrote that Morgan ap Caradog ab Iestyn, lord of Rhwng Nedd ac Afan, was most probably one of the leaders of the rising.[[cite:cb05-lloyd-1185]] The king’s accounts show how hard the crown had to work to hold on. Much money was spent on the walls and garrison of the castles of Newport, Rhymni and Newcastle.[[cite:cb05-lloyd-1185]] Clark read the same accounts. Named officers were in charge of the castles of Neath, Kenfig, Newcastle, Rhymney and Newport, and there were payments for weapons, for repairs, ‘especially for gates and palisades’, and for horsemen and footmen kept at the lord’s cost.[[cite:cb05-clark-lom-1185]]",
        "-> place-kenfig-castle.html | Kenfig Castle",
        "-> place-neathabbey.html | Neath Abbey",
        "## The King’s Rebuilding",
        "The castle seen today was built in those troubled years. Cadw writes that the remains standing now date from a rebuilding in the 1180s, when the castle was held by Henry II, and that this royal link probably explains why it is so well built.[[cite:cb05-cadw-newcastle]] Coflein agrees that the present buildings come from the 1180s.[[cite:g08-coflein-newcastle]]",
        "The new castle was a ring of stone. Coflein describes a roughly round enclosure about 140 feet by 125 feet, walled in stone, with square towers standing out from the wall.[[cite:t3c-coflein-newcastle]] Clark included Newcastle with Ogmore and Penlline as the castles of Wales, apart from Chepstow, that showed ‘decided Norman features’.[[cite:cb05-clark-mma-norman]] He wrote that the walls and gate of Newcastle belonged to the same early time as the oldest part of the Turberville castle at Coity.[[cite:cb05-clark-lom-newcastle]]",
        "## The Norman Doorway",
        "The gateway is the glory of the castle. It was built entirely of ashlar, smooth-cut blocks of stone. Its round outer arch has a roll moulding and carved capitals, and it frames an inner arch decorated with panels of pellets.[[cite:t3c-coflein-newcastle]] Clark noticed that the mouldings were ‘very peculiar’ in their pattern, and that Sutton stone was used here, as in the Norman buildings of Glamorgan generally.[[cite:cb05-clark-lom-newcastle]]",
        "Lewis called it ‘a gateway remarkable for the elegance of its pointed arch’.[[cite:cb05-lewis-newcastle]] Cadw calls it a striking Norman doorway, perfectly preserved after lying almost untouched since the twelfth century.[[cite:cb05-cadw-newcastle]]",
        "## Burned in 1226",
        "The Welsh did not stop pressing on the Vale. Clark found that in 1226 the Welsh burned St Nicholas, Newcastle and Laleston, and killed certain men there.[[cite:cb05-clark-lom-1226]] These were the years when Llywelyn ab Iorwerth was the greatest power in Wales, and when the Cymry of the hills of Glamorgan were ready to strike at the lowland lords.",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth (Llywelyn Fawr)",
        "In December 1232, when the earl of Gloucester was still a boy and his lands were in the king’s hands, Ra. de Hurle was to receive the profits of Glamorgan and Wentloog and to take charge of Cardiff, Newport and Newcastle.[[cite:cb05-clark-lom-1226]] Newcastle was clearly still counted among the chief castles of the lordship.",
        "## The Turbervilles",
        "In time Newcastle passed to the Turbervilles of Coity. The earliest surviving survey of the lordship of Glamorgan, probably taken in 1262, lists the lords who held land of the earl, and it begins with G. Turberville in Newcastle.[[cite:cb05-clark-lom-1262]] In 1264 Gilbert de Turberville held part of a fee in Newcastle.[[cite:cb05-cartae-turberville]]",
        "Clark believed that the Late Norman entrance at Newcastle came from a castle ‘no doubt built by them’, and that the family’s first estates included Coychurch, Llanharry, Newcastle, Newland and Llampha.[[cite:cb05-cartae-turberville]] He also wrote that the Turbervilles made their place secure by marrying into Welsh families, and often took the Welsh side in the risings of the district.[[cite:cb05-cartae-turberville]] The Cymry gave the first of them, Payn, a name of their own: Pagan Cythrawl.[[cite:cb05-cartae-turberville]]",
        "-> place-coity-castle.html | Coity Castle, the Turberville home",
        "-> battle-the-siege-of-coity.html | The siege of Coity",
        "## Berkerolles, Gamage and Sydney",
        "When the male line of the Turbervilles failed, their lands went to heiresses. Sir Laurence Berkerolles, the last of his family on record, held Coity castle and the manors of Newcastle, Newland and Llanharry.[[cite:cb05-cartae-gamage]] After long legal disputes the old Turberville estate of Coity, Newcastle, Newland and Llanharry passed to the descendants of Sarah Turberville by William Gamage.[[cite:cb05-cartae-gamage]]",
        "The last Gamage heiress, Barbara, married Sir Robert Sydney, later Earl of Leicester. When the male line of the Sydneys failed, the estates were divided and sold.[[cite:cb05-cartae-gamage]] Coflein traces the castle through the Turberville, Berkerolles and Gamage families, and finds that people last lived in it late in the sixteenth century.[[cite:g08-coflein-newcastle,t3c-coflein-newcastle]]",
        "## A Garden in the Walls",
        "In 1718 the castle was bought by Samuel Edwin of Llanmihangel Place, and later it became part of the Dunraven estate.[[cite:g08-coflein-newcastle,t3c-coflein-newcastle]] By Lewis’s time the only remains were the gateway and the ruins of the wall that enclosed the site. The space inside had been made into a garden, and it belonged to the Earl of Dunraven.[[cite:cb05-lewis-newcastle]]",
        "Beside the castle stands the parish church of St Illtud, which Lewis thought was built in about 1200.[[cite:cb05-lewis-newcastle]] The castle had also given its name to the hundred of Newcastle, one of the old divisions of Glamorgan.[[cite:cb05-lewis-newcastle]] So the town of Bridgend, which grew up at the bridge below, kept on its west side the name of a castle that had long stopped being lived in.[[cite:t10-lewis-bridgend,cb05-lewis-newcastle]]",
        "-> town-bridgend.html | Bridgend",
        "## Coal and Iron",
        "Below the old castle a new kind of wealth was found. Lewis wrote that the upper part of the parish held coal and iron mines and limestone quarries, where many men worked. An Act of 1847 allowed the Llynfi Valley railway to be carried on to Newcastle, and at Tondu, a quarter of a mile from the village of Aberkenfig, stood ironworks with two blast furnaces making pig iron.[[cite:cb05-lewis-newcastle]] With the other works of the valley, he wrote, they made the Vale of Llynfi ‘a great seat of the iron-trade’.[[cite:cb05-lewis-newcastle]] So the parish named after a Norman castle became part of the industrial south of Wales.",
        "In 1188, long before any of this, Gerald of Wales and Archbishop Baldwin had ridden past on their way from Llandaff ‘by the little cell of Ewenith’ to the abbey of Margam, so their road ran close by the three castles of the Ogmore.[[cite:cb05-gerald-ewenny]]",
        "## Newcastle Today",
        "Cadw cares for the castle today. It stands in Bridgend, and the way in is up eight stone steps into flat, grassy grounds with low ruined walls.[[cite:cb05-cadw-newcastle]] The great doorway still stands, as it has since the reign of Henry II, a sign of how much the crown once cared about this small castle above the Ogmore.[[cite:cb05-cadw-newcastle]]",
        "Stand in the gateway and look east, and the story of the three castles is laid out below. Coity lies on the far side of the town, and Ogmore down the valley towards the sea. All three were built to hold the Vale. Yet the land to the west, where Morgan ap Caradog had the last word over the fields, stayed in Welsh hands, and in 1185 and 1226 it was the Cymry who carried the fight to the very walls of Newcastle.[[cite:cb05-lewis-newcastle,cb05-cartae-cohs,cb05-lloyd-1185,cb05-clark-lom-1226]]",
        "## More to Read",
        "-> place-ogmore-castle.html | Ogmore Castle, one of the three",
        "-> place-ewenny-priory.html | Ewenny Priory",
    ],
    cy=[
        "Saif Castell y Castell Newydd ar fryn uwchben glan orllewinol afon Ogwr, yn edrych i lawr ar dref Pen-y-bont ar Ogwr. Dim ond ei furiau ac un porth sydd ar ôl, ond mae’r porth hwnnw’n ddrws Normanaidd cerfiedig cain sydd wedi sefyll bron heb ei gyffwrdd er y ddeuddegfed ganrif.[[cite:cb05-cadw-newcastle,cb05-lewis-newcastle]] Rhoddodd y castell ei enw i blwyf ac i gantref cyfan ym Morgannwg, a chyda’i gymdogion yng Nghoety ac Ogwr gwarchodai’r rhydau i Fro Morgannwg.[[cite:cb05-lewis-newcastle,cb05-cadw-newcastle]]",
        "|| Saif | Ar lan orllewinol Ogwr, uwchben Pen-y-bont[[cite:cb05-lewis-newcastle]]",
        "|| Sefydlwyd | Erbyn 1106[[cite:g08-coflein-newcastle]]",
        "|| Ailgodwyd | Mewn carreg yn yr 1180au, tra oedd Harri II yn ei ddal[[cite:cb05-cadw-newcastle,g08-coflein-newcastle]]",
        "|| Cynllun | Lloc tua chrwn â mur a thyrau sgwâr[[cite:t3c-coflein-newcastle]]",
        "|| Enw Cymraeg | Y Castell Newydd",
        "## Dau Gastell ar Ogwr",
        "Tyfodd Pen-y-bont wrth fan croesi ar Ogwr, ac yn nyddiau Samuel Lewis roedd yr afon yn dal i’w rhannu. Ar y lan ddwyreiniol roedd yr Hen Gastell, ym mhlwyf Coety, ac ar y lan orllewinol roedd y Castell Newydd.[[cite:t10-lewis-bridgend]] Ysgrifennodd Lewis fod plwyf y Castell Newydd ar lan orllewinol Ogwr, ger y man y mae Ewenni yn ymuno â hi, a’i fod yn cael ei enw o gaer a godwyd yn ddiweddarach na’r hen gastell ar yr ochr arall.[[cite:cb05-lewis-newcastle]]",
        "Credai G. T. Clark fod y castell ‘yn bendant yn gynnar, gan ei fod yn rhoi ei enw i’r plwyf’. Goroesodd yr enw Hen Gastell ym Mhen-y-bont, ond ni wyddai neb ble safai’r castell hŷn hwnnw, na beth ydoedd.[[cite:cb05-clark-lom-newcastle]] Ni wyddys chwaith pwy a gododd y Castell Newydd. Ysgrifennodd Clark nad oedd yn sicr, a dywedodd Lewis yn unig fod y ddau gastell wedi’u priodoli i’r goresgynwyr Normanaidd.[[cite:cb05-clark-lom-newcastle,cb05-lewis-newcastle]]",
        "O’r bryn ger yr eglwys mae golygfa eang. Disgrifiodd Lewis aber Ogwr yn llifo i Fôr Hafren, cestyll Coety ac Ogwr, a’r coedydd ar hyd yr afon uwchlaw.[[cite:cb05-lewis-newcastle]] O’r un pen bryn hwn, felly, gallai gwyliwr weld dau bartner y castell.",
        "## Goresgyn Morgannwg",
        "Ganwyd y castell yng ngoresgyniad Morgannwg. Wedi i Iestyn ap Gwrgant, brenin olaf Morgannwg, gael ei ddymchwel, cadwodd Robert fitz Hamon diroedd cyfoethog yr arfordir o Rymni i Afan iddo’i hun.[[cite:b3h-lloyd-glam,f24a-lloyd2-iestyn]] Daliai ei farchogion y tiroedd o amgylch: Payn de Turberville yng Nghoety, rhwng Ogwr ac Ewenni, a William o Lundain yn Ogwr.[[cite:b3h-lloyd-glam]] Rhoddwyd y tir rhwng Nedd ac Afan yn ôl ‘gyda haelioni doeth’ i Garadog fab Iestyn, a daliodd ei linach ef am amser hir wedyn.[[cite:f24a-lloyd2-iestyn]]",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
        "Safai’r Castell Newydd ar union ymyl y fro hon. Dywed Coflein iddo gael ei sefydlu erbyn 1106.[[cite:g08-coflein-newcastle]] Mae Cadw yn egluro pam yr oedd yn bwysig: gyda Choety ac Ogwr, gwarchodai’r Castell Newydd y rhydau pwysig a reolai’r ffordd i Forgannwg, pan oedd llawer o’r rhan hon o’r wlad dan reolaeth y Cymry.[[cite:cb05-cadw-newcastle]] Gwrthglawdd oedd y castell cyntaf yma mae’n debyg, nid carreg.[[cite:cb05-cadw-newcastle]]",
        "## Tir Morgan ap Caradog",
        "I’r gorllewin o’r castell daliai’r hen reolwyr Cymreig eu tir o hyd. Dengys casgliad mawr Clark o siarteri Morgannwg mor agos yr oeddent. Rhoddodd Cymro o’r enw Res Coh, a fu’n dyst i siarter yn 1138, dir i fynaich Margam a fu’n eiddo i Ketherech ‘yn nhiriogaeth y Castell Newydd’, a chyda’i frodyr Roger, Cradoc, Ketherech a Gronw rhoddodd ragor o dir rhwng Garw ac Ogwr.[[cite:cb05-cartae-cohs]] Credai Clark y gallai’r enw Coh ddod o’r gair Cymraeg coch.[[cite:cb05-cartae-cohs]]",
        "Cadarnhawyd y rhoddion hyn yn nhiriogaeth y Castell Newydd gan Forgan ap Caradog, ŵyr Iestyn, a alwodd Clark yn ‘ben arglwydd’.[[cite:cb05-cartae-cohs,cb05-cartae-turberville]] Felly hyd yn oed yng nghysgod y castell newydd, llinach brenin olaf Morgannwg oedd â’r gair olaf dros y tir o hyd.",
        "-> place-margam.html | Abaty Margam",
        "## Gwrthryfel 1185",
        "Yn 1183 bu farw’r Iarll William o Gaerloyw, arglwydd Morgannwg. Addawyd ei aeres i John fab y brenin, ond ni ddigwyddodd y briodas am flynyddoedd, ac yn y cyfamser swyddogion y goron a reolai Forgannwg.[[cite:cb05-lloyd-1185]] Yn 1185 wynebasant wrthryfel Cymreig mawr. Llosgwyd trefi Caerdydd a Chynffig, a gwarchaewyd castell Castell-nedd mor glòs nes bu rhaid anfon marchogion dros y môr i’w achub.[[cite:cb05-lloyd-1185]]",
        "Ysgrifennodd J. E. Lloyd mai Morgan ap Caradog ab Iestyn, arglwydd Rhwng Nedd ac Afan, oedd un o arweinwyr y gwrthryfel mae’n debyg iawn.[[cite:cb05-lloyd-1185]] Dengys cyfrifon y brenin mor galed y bu rhaid i’r goron weithio i ddal ei gafael. Gwariwyd llawer o arian ar furiau a garsiwn cestyll Casnewydd, Rhymni a’r Castell Newydd.[[cite:cb05-lloyd-1185]] Darllenodd Clark yr un cyfrifon. Roedd swyddogion a enwir yng ngofal cestyll Castell-nedd, Cynffig, y Castell Newydd, Rhymni a Chasnewydd, ac roedd taliadau am arfau, am drwsio, ‘yn enwedig am byrth a phalisau’, ac am wŷr meirch a gwŷr traed a gedwid ar draul yr arglwydd.[[cite:cb05-clark-lom-1185]]",
        "-> place-kenfig-castle.html | Castell Cynffig",
        "-> place-neathabbey.html | Abaty Nedd",
        "## Ailgodi’r Brenin",
        "Yn y blynyddoedd cythryblus hynny y codwyd y castell a welir heddiw. Ysgrifenna Cadw fod yr olion sy’n sefyll yn awr yn dyddio o ailgodi yn yr 1180au, pan oedd y castell yn nwylo Harri II, ac mai’r cysylltiad brenhinol hwn sy’n egluro mae’n debyg pam y mae wedi’i adeiladu mor dda.[[cite:cb05-cadw-newcastle]] Mae Coflein yn cytuno mai o’r 1180au y daw’r adeiladau presennol.[[cite:g08-coflein-newcastle]]",
        "Cylch o garreg oedd y castell newydd. Disgrifia Coflein loc tua chrwn tua 140 troedfedd wrth 125 troedfedd, â mur carreg, a thyrau sgwâr yn ymwthio allan o’r mur.[[cite:t3c-coflein-newcastle]] Rhoddodd Clark y Castell Newydd gydag Ogwr a Phen-llin fel y cestyll yng Nghymru, ar wahân i Gas-gwent, a ddangosai ‘nodweddion Normanaidd pendant’.[[cite:cb05-clark-mma-norman]] Ysgrifennodd fod muriau a phorth y Castell Newydd yn perthyn i’r un cyfnod cynnar â’r rhan hynaf o gastell teulu Turberville yng Nghoety.[[cite:cb05-clark-lom-newcastle]]",
        "## Y Drws Normanaidd",
        "Y porth yw gogoniant y castell. Fe’i codwyd yn gyfan gwbl o gerrig nadd, blociau llyfn o garreg. Mae gan ei fwa allanol crwn fowldin rholyn a chapanau cerfiedig, ac mae’n fframio bwa mewnol wedi’i addurno â phaneli o beli.[[cite:t3c-coflein-newcastle]] Sylwodd Clark fod y mowldinau’n ‘hynod iawn’ eu patrwm, a bod carreg Sutton wedi’i defnyddio yma, fel yn adeiladau Normanaidd Morgannwg yn gyffredinol.[[cite:cb05-clark-lom-newcastle]]",
        "Galwodd Lewis ef yn ‘borth hynod am geinder ei fwa pigfain’.[[cite:cb05-lewis-newcastle]] Mae Cadw yn ei alw’n ddrws Normanaidd trawiadol, wedi’i gadw’n berffaith wedi gorwedd bron heb ei gyffwrdd er y ddeuddegfed ganrif.[[cite:cb05-cadw-newcastle]]",
        "## Ei Losgi yn 1226",
        "Ni pheidiodd y Cymry â gwasgu ar y Fro. Canfu Clark i’r Cymry losgi Sain Nicolas, y Castell Newydd a Threlales yn 1226, a lladd rhai dynion yno.[[cite:cb05-clark-lom-1226]] Dyma’r blynyddoedd pan oedd Llywelyn ab Iorwerth yn rym mwyaf Cymru, a phan oedd Cymry bryniau Morgannwg yn barod i daro yn erbyn arglwyddi’r fro.",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth (Llywelyn Fawr)",
        "Ym mis Rhagfyr 1232, pan oedd iarll Caerloyw yn fachgen o hyd a’i diroedd yn nwylo’r brenin, roedd Ra. de Hurle i dderbyn elw Morgannwg a Gwynllŵg ac i gymryd gofal Caerdydd, Casnewydd a’r Castell Newydd.[[cite:cb05-clark-lom-1226]] Mae’n amlwg fod y Castell Newydd yn dal i gael ei gyfrif ymhlith prif gestyll yr arglwyddiaeth.",
        "## Teulu Turberville",
        "Ymhen amser aeth y Castell Newydd i deulu Turberville o Goety. Mae’r arolwg cynharaf sydd wedi goroesi o arglwyddiaeth Morgannwg, a wnaed yn 1262 mae’n debyg, yn rhestru’r arglwyddi a ddaliai dir dan yr iarll, ac mae’n dechrau gyda G. Turberville yn y Castell Newydd.[[cite:cb05-clark-lom-1262]] Yn 1264 daliai Gilbert de Turberville ran o ffi yn y Castell Newydd.[[cite:cb05-cartae-turberville]]",
        "Credai Clark fod y fynedfa Normanaidd Ddiweddar yn y Castell Newydd yn dod o gastell ‘a godwyd ganddynt heb os’, a bod ystadau cyntaf y teulu’n cynnwys Llangrallo, Llanhari, y Castell Newydd, Newland a Llampha.[[cite:cb05-cartae-turberville]] Ysgrifennodd hefyd i deulu Turberville sicrhau eu lle drwy briodi i deuluoedd Cymreig, ac iddynt ochri’n aml gyda’r Cymry yng ngwrthryfeloedd yr ardal.[[cite:cb05-cartae-turberville]] Rhoddodd y Cymry eu henw eu hunain i’r cyntaf ohonynt, Payn: Pagan Cythrawl.[[cite:cb05-cartae-turberville]]",
        "-> place-coity-castle.html | Castell Coety, cartref teulu Turberville",
        "-> battle-the-siege-of-coity.html | Gwarchae Coety",
        "## Berkerolles, Gamage a Sydney",
        "Pan fethodd llinach wrywaidd teulu Turberville, aeth eu tiroedd i aeresau. Daliai Syr Laurence Berkerolles, yr olaf o’i deulu ar gof, gastell Coety a maenorau’r Castell Newydd, Newland a Llanhari.[[cite:cb05-cartae-gamage]] Wedi hir ymgyfreitha aeth hen ystad teulu Turberville, Coety, y Castell Newydd, Newland a Llanhari, i ddisgynyddion Sarah Turberville drwy William Gamage.[[cite:cb05-cartae-gamage]]",
        "Priododd aeres olaf teulu Gamage, Barbara, â Syr Robert Sydney, Iarll Caerlŷr yn ddiweddarach. Pan fethodd llinach wrywaidd y Sydneys, rhannwyd a gwerthwyd yr ystadau.[[cite:cb05-cartae-gamage]] Mae Coflein yn olrhain y castell drwy deuluoedd Turberville, Berkerolles a Gamage, ac yn canfod mai’n hwyr yn yr unfed ganrif ar bymtheg y bu pobl yn byw ynddo ddiwethaf.[[cite:g08-coflein-newcastle,t3c-coflein-newcastle]]",
        "## Gardd o Fewn y Muriau",
        "Yn 1718 prynwyd y castell gan Samuel Edwin o Lanfihangel, ac yn ddiweddarach daeth yn rhan o ystad Dwnrhefn.[[cite:g08-coflein-newcastle,t3c-coflein-newcastle]] Erbyn amser Lewis yr unig olion oedd y porth ac adfeilion y mur a amgylchynai’r safle. Roedd y llecyn o’i fewn wedi’i droi’n ardd, ac roedd yn eiddo i Iarll Dwnrhefn.[[cite:cb05-lewis-newcastle]]",
        "Wrth ymyl y castell saif eglwys blwyf Sant Illtud, a godwyd tua 1200 ym marn Lewis.[[cite:cb05-lewis-newcastle]] Roedd y castell hefyd wedi rhoi ei enw i gantref y Castell Newydd, un o hen raniadau Morgannwg.[[cite:cb05-lewis-newcastle]] Felly cadwodd tref Pen-y-bont, a dyfodd wrth y bont islaw, ar ei hochr orllewinol enw castell nad oedd neb wedi byw ynddo ers amser maith.[[cite:t10-lewis-bridgend,cb05-lewis-newcastle]]",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
        "## Glo a Haearn",
        "Islaw’r hen gastell cafwyd math newydd o gyfoeth. Ysgrifennodd Lewis fod rhan uchaf y plwyf yn dal pyllau glo a haearn a chwareli calch, lle gweithiai llawer o ddynion. Caniataodd Deddf 1847 i reilffordd Dyffryn Llynfi gael ei hestyn i’r Castell Newydd, ac yn Nhondu, chwarter milltir o bentref Abercynffig, safai gwaith haearn â dwy ffwrnais chwyth yn gwneud haearn crai.[[cite:cb05-lewis-newcastle]] Gyda gweithfeydd eraill y dyffryn, meddai, gwnaethant Ddyffryn Llynfi yn ‘ganolfan fawr i’r fasnach haearn’.[[cite:cb05-lewis-newcastle]] Felly aeth y plwyf a enwyd ar ôl castell Normanaidd yn rhan o dde diwydiannol Cymru.",
        "Yn 1188, ymhell cyn hyn i gyd, roedd Gerallt Gymro a’r Archesgob Baldwin wedi marchogaeth heibio ar eu ffordd o Landaf ‘heibio i gell fechan Ewenni’ i abaty Margam, felly rhedai eu ffordd yn agos at dri chastell Ogwr.[[cite:cb05-gerald-ewenny]]",
        "## Y Castell Newydd Heddiw",
        "Mae Cadw yn gofalu am y castell heddiw. Saif ym Mhen-y-bont, a deuir i mewn i fyny wyth gris carreg i dir glaswelltog gwastad gyda muriau adfeiliedig isel.[[cite:cb05-cadw-newcastle]] Mae’r drws mawr yn dal i sefyll, fel y gwnaeth er teyrnasiad Harri II, yn arwydd o faint y gofalai’r goron unwaith am y castell bychan hwn uwchben Ogwr.[[cite:cb05-cadw-newcastle]]",
        "Safwch yn y porth ac edrych tua’r dwyrain, ac mae hanes y tri chastell wedi’i osod islaw. Saif Coety ar ochr bellaf y dref, ac Ogwr i lawr y dyffryn tua’r môr. Codwyd y tri i ddal y Fro. Ac eto arhosodd y tir i’r gorllewin, lle’r oedd gan Forgan ap Caradog y gair olaf dros y caeau, yn nwylo’r Cymry, ac yn 1185 ac yn 1226 y Cymry a ddug y frwydr at union furiau’r Castell Newydd.[[cite:cb05-lewis-newcastle,cb05-cartae-cohs,cb05-lloyd-1185,cb05-clark-lom-1226]]",
        "## Rhagor i’w Ddarllen",
        "-> place-ogmore-castle.html | Castell Ogwr, un o’r tri",
        "-> place-ewenny-priory.html | Priordy Ewenni",
    ])

# =====================================================================================================================
LONG["pennard-castle"] = dict(
    en=[
        "Pennard Castle stands on the edge of a cliff in Gower, above the little tidal creek of Pennard Pill where it runs out into Three Cliffs Bay.[[cite:cb05-lewis-pennard,cb05-guide-1920]] Its gateway and broken walls rise out of high dunes, for the sand has been slowly burying the castle for hundreds of years.[[cite:cb05-lewis-pennard,cb05-guide-1920]] It is one of the loneliest and most beautiful castles in Wales. Behind its ruins lies the story of Gower: of the wars of the Welsh princes, of the lords who held the land, and of a court and a whole community that the sand swallowed.",
        "|| Stands | Above Pennard Pill, at the east side of Three Cliffs Bay[[cite:cb05-lewis-pennard,cb05-guide-1920]]",
        "|| Built | In the thirteenth century[[cite:cb05-clark-mma-pennard,cb05-guide-1920]]",
        "|| Plan | One walled court, with no keep[[cite:cb05-clark-mma-pennard]]",
        "|| Named in | The royal licence of 10 July 1322[[cite:cb05-cartae-1322]]",
        "|| Welsh name | Castell Pennard",
        "## The Bear’s Head",
        "Pennard lies about seven and a half miles west-south-west of Swansea. Samuel Lewis wrote that its name meant ‘the bear’s head’, and he thought it came from the shape of this part of the coast where it juts out into the Bristol Channel.[[cite:cb05-lewis-pennard]] The parish is divided from Penmaen by the little stream of Pennard Pill, and the cliffs run east from here to Pwlldu Point.[[cite:cb05-lewis-pennard]]",
        "The castle stands a few hundred yards above the mouth of the Pill.[[cite:cb05-lewis-pennard]] A guide to Gower of about 1920 described it standing ‘on a cliff overlooking a small arm of the sea’, with Three Cliffs Bay below and the great rock of Great Tor rising above the sands to the west.[[cite:cb05-guide-1920]] It is a place built to be seen as much as to see.",
        "## Gower Between Two Peoples",
        "Gower was once a Welsh commote, and for a while it was held by Hywel ap Goronwy. When he died, Henry I gave it to his friend Earl Henry of Warwick, who made the mouth of the Tawe the centre of his lordship, and so founded Swansea.[[cite:cb05-lloyd-gower]] Lewis wrote that some had given Pennard Castle to this earl, while others thought it older still.[[cite:cb05-lewis-pennard]]",
        "Long before the Normans, Gower had been fought over by Welsh kings. Brut y Tywysogion records that in 968 Gower was laid waste by Einion ab Owain, and that he did it a second time in 976.[[cite:t3e-brut-einion-gower]] Then in 1093 the Normans came: ‘The French devastated Gower, Cydweli, and the Vale of Tywi; and the countries remained a desert.’[[cite:kw-brut-1093]]",
        "J. E. Lloyd described what followed. English settlers came in, and the southern, peninsular half of Gower soon lost its Welsh character, while the hill country to the north kept it. So there grew up the line between Welsh Gower and English Gower that lasted into Lloyd’s own day.[[cite:cb05-lloyd-gower]] Pennard lay in the English part, close to the sea.",
        "-> town-swansea.html | Swansea",
        "## Gower in the Wars of the Princes",
        "The Welsh never let Gower rest easy. On 1 January 1136, soon after the death of Henry I, Hywel ap Maredudd came down on the plains of Gower and won a great victory somewhere between Loughor and Swansea. It was the signal for a rising across the south.[[cite:b3f-lloyd-1136]] In 1192 the Lord Rhys laid a long siege to Swansea, and the castle nearly fell to famine.[[cite:cb05-lloyd-1192]]",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "In 1215 the young Rhys, grandson of the Lord Rhys, swept along the coast. He took the castle of Loughor, then won ‘the castle of Hugh’ by force, and the next day took Oystermouth and burned it. ‘And by the end of three days he reduced all the castles of Gower; and thus, happy and victorious, he returned home,’ says the Brut.[[cite:cb05-brut-1215]]",
        "Two years later his uncle Rhys Gryg finished the work. In 1217, the Brut says, ‘Rhys the Hoarse destroyed the castle of Senghenydd, and all the castles of Gower, and their strength’. He drove out the English settlers entirely, so that they had no hope of coming back, and placed Welshmen to live in their lands.[[cite:cb05-brut-1217]] For a few years all of Gower was Welsh again.",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "In that same year Llywelyn ab Iorwerth himself marched across the Black Mountain and down the Tawe valley. Reginald de Breos came out to meet him and gave up Swansea, and Llywelyn left Rhys Gryg to guard the mouth of the Tawe.[[cite:cb05-lloyd-breos]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth (Llywelyn Fawr)",
        "## The Lords of Breos",
        "The family who ruled Gower in the thirteenth century were the de Breos. King John had granted Gower to William de Breos and his heirs in 1203.[[cite:cb05-lloyd-breos]] In 1219 Llywelyn gave his daughter Margaret in marriage to the young John de Breos, took Gower from Rhys Gryg to give it to him, and in December 1221 encouraged him to repair the castle of Swansea.[[cite:cb05-lloyd-breos]] So it was through a daughter of the prince of Gwynedd that the de Breos came back to Gower.",
        "From these years of rebuilding came the stone castle at Pennard. G. T. Clark dated it to the reign of Henry III or his son Edward I, and the guide of 1920 said it was built in the thirteenth century.[[cite:cb05-clark-mma-pennard,cb05-guide-1920]] Who exactly built it no record says.",
        "## A Castle of One Court",
        "Clark knew the castles of Britain better than anyone of his time, and he picked out Pennard more than once. He called it ‘a quadrangular castle of the Edwardian type’.[[cite:cb05-clark-mma-pennard]] It had only one ward, because a castle so small did not need the rings of walls of a great fortress.[[cite:cb05-clark-mma-pennard]]",
        "He compared it with Bodiam in Sussex. Like Bodiam, Pennard had no keep. Its rooms were built within and against the walls of a single court, and it had one line of defence, a strong curtain with towers. ‘Pennard in Gower,’ he wrote, ‘though of the reign of Henry III. or his son, is, on a small scale, of the same general type as Bodiham.’[[cite:cb05-clark-mma-pennard]]",
        "Clark also set Pennard among its neighbours. Swansea was the head of Gower under the earls of Warwick and the de Breos, with Oystermouth and Loughor below it, ‘called the keys of Gower’. Within the peninsula stood Penrice, Oxwich, Pennard, Weobley and Llanrhidian. He added that twelve of the sixteen churches of Gower had towers that were plainly built for defence.[[cite:cb05-clark-mma-pennard]] This was a land that expected to be attacked.",
        "The best part left is the gateway. Lewis found that the ruins were chiefly the gate, ‘which is nearly perfect, and in a good style of architecture’, with high sand hills all around, so that they made ‘a very singular appearance’.[[cite:cb05-lewis-pennard]] Lewis thought the castle must once have been ‘a structure of some magnificence’.[[cite:cb05-lewis-pennard]]",
        "## Pennard in the Records",
        "In 1322 Pennard appears by name in a royal grant. On 10 July that year Edward II gave Hugh le Despenser the younger and his wife Eleanor leave to hand ‘the castles and manors of Swansea, Oystermouth, Pennard, Loughor and Kilvey’ to the king’s niece Elizabeth de Burgh. In return Elizabeth gave up Usk, Caerleon and other lands in Gwent.[[cite:cb05-cartae-1322]] So by then Pennard was counted with Swansea and Oystermouth as one of the castles of the lordship.",
        "The next year Pennard was a place of justice. On 14 May 1323 Elizabeth de Burgh, ‘lady of the honour of Clare and of Gower’, sent a writ from Swansea about the manor of Oxwich, and the man in dispute was summoned ‘to our next county court at Pennard’. The court sat there on Monday 30 May, and the two sides came to terms.[[cite:cb05-cartae-1323]] Clark noted that the county court of Gower moved from place to place, and that one of its sittings was at Pennard.[[cite:cb05-cartae-1323]]",
        "-> place-swansea-rc-cathedral.html | Swansea",
        "Elizabeth was the third daughter of Earl Gilbert of Gloucester, and in 1323 she held both Gower and Glamorgan.[[cite:cb05-cartae-1323]] Gower did not stay with her line for long. By 1352 a charter names John de Mowbray as lord of Gower, and the Mowbrays held a share of it into the next century.[[cite:cb05-cartae-1323,cb05-cartae-1425]]",
        "Clark also thought of Pennard as a garrison that could help its neighbours. Writing of the tower at Penrice, he said it was a refuge that could hold out until help came from ‘the garrisons of Pennard, Llandremor, Webley, or Llwchwr, or those more distant of Swansea and Oystermouth’.[[cite:cb05-clark-mma-penrice]]",
        "## The Fee of Pennard",
        "Around the castle lay the fee of Pennard, the farmland held under its lords. Old charters show the people who worked it. Christina, the widow of Maurice de Landoch, gave her daughter Alice four acres of land and part of a meadow in the fee of Pennard.[[cite:cb05-cartae-1325]] On All Saints’ Eve, 31 October 1325, Juliana le Honte sold four acres of meadow ‘in the fee of Pennard’ to Hamund Turbirvyle and his wife Isobel. One piece was bounded on the north by the meadow of the chief lord of Gower. The charter was given ‘at Pennard’ and sealed in green wax with a flower.[[cite:cb05-cartae-1325]]",
        "A century later the old name still stood. When Elizabeth, Duchess of Norfolk, died, an inquiry of 1424–5 found that she had held in Gower a third of Swansea and Kilvey, the castle of Loughor, Clyne forest and ‘Anglishire comitatus de Pennard’, the English county of Pennard.[[cite:cb05-cartae-1425]] The phrase is a reminder of how Pennard had become the heart of English Gower.",
        "## The Sands",
        "Then the sand came. Lewis wrote that Pennard was thought to have once been larger and more important, and that the ruins of the castle, of the old church and the foundations of many buildings now lay among the sands.[[cite:cb05-lewis-pennard]] People believed that a town had stood where the dunes were. To the south was a small village still called Southgate, and to the north a farm that kept the old name of Norton, North-town.[[cite:cb05-lewis-pennard]]",
        "A large part of the parish, Lewis wrote, had been covered with sand and could no longer be farmed.[[cite:cb05-lewis-pennard]] The church moved too. The church of St Mary that Lewis knew had been built about two hundred years before, on a hill about half a mile from the old one.[[cite:cb05-lewis-pennard]] The guide of 1920 said the castle was ‘half concealed by the sand that has been slowly burying it for centuries’.[[cite:cb05-guide-1920]]",
        "## Caves Below the Cliffs",
        "The cliffs near Pennard hold far older stories. Lewis wrote of two remarkable caves in the limestone along the south of the parish, where the bones of many kinds of animals had been found. One of them, Bacon’s Hole, could be reached only by a steep path down from the top of the cliff.[[cite:cb05-lewis-pennard]] The 1920 guide added that Bacon Hole and Mitchin Hole had given up a great number of bones, tusks and horns of the mammoth and other ancient animals, with pieces of early pottery, most of them kept in Swansea Museum.[[cite:cb05-guide-1920]]",
        "## Pennard Today",
        "Today the castle stands beside the Pennard golf links, above the sands of Three Cliffs Bay.[[cite:cb05-guide-1920]] Lewis noted the good limestone quarried in the parish and shipped to Cornwall and Devon, and the new inn built for the travellers who now came to see the coast.[[cite:cb05-lewis-pennard]]",
        "Pennard has its poet too. Vernon Watkins, whom Dylan Thomas called ‘the most profound and greatly accomplished Welshman writing poems in English’, married in 1944 and settled at Pennard, living on Pennard Cliffs.[[cite:g55-wo-vwat,pm-vwat-dwb]] From his home he looked out over the same bay that the castle watches.",
        "-> person-vernon-watkins.html | Vernon Watkins, poet of Gower",
        "Stand in the gateway today and the whole history of Gower seems to lie around you. Below is the creek where boats once came in. Beyond the bay are the hills of Welsh Gower, where the Cymry held their own. Somewhere under the dunes are the fields of the fee of Pennard and the old church. And all around, the sand keeps on its slow work.[[cite:cb05-lewis-pennard,cb05-lloyd-gower,cb05-guide-1920]]",
        "## More to Read",
        "-> place-kidwelly.html | Kidwelly Castle",
        "-> event-gwenllian-and-the-great-revolt.html | Gwenllian and the great revolt of 1136",
    ],
    cy=[
        "Saif Castell Pennard ar ymyl clogwyn yng Ngŵyr, uwchben cilfach lanwol fechan Pwll Pennard lle mae’n rhedeg allan i Fae’r Tri Chlogwyn.[[cite:cb05-lewis-pennard,cb05-guide-1920]] Cyfyd ei borth a’i furiau drylliedig o dwyni uchel, oherwydd mae’r tywod wedi bod yn claddu’r castell yn araf ers cannoedd o flynyddoedd.[[cite:cb05-lewis-pennard,cb05-guide-1920]] Mae’n un o gestyll mwyaf unig a hardd Cymru. Tu ôl i’w adfeilion mae hanes Gŵyr: rhyfeloedd y tywysogion Cymreig, yr arglwyddi a ddaliai’r tir, a llys a chymuned gyfan a lyncodd y tywod.",
        "|| Saif | Uwchben Pwll Pennard, ar ochr ddwyreiniol Bae’r Tri Chlogwyn[[cite:cb05-lewis-pennard,cb05-guide-1920]]",
        "|| Codwyd | Yn y drydedd ganrif ar ddeg[[cite:cb05-clark-mma-pennard,cb05-guide-1920]]",
        "|| Cynllun | Un cwrt â mur, heb orthwr[[cite:cb05-clark-mma-pennard]]",
        "|| Enwir yn | Nhrwydded y brenin, 10 Gorffennaf 1322[[cite:cb05-cartae-1322]]",
        "|| Enw Cymraeg | Castell Pennard",
        "## Pen yr Arth",
        "Saif Pennard tua saith milltir a hanner i’r gorllewin-de-orllewin o Abertawe. Ysgrifennodd Samuel Lewis mai ystyr ei enw oedd ‘pen yr arth’, a chredai ei fod yn dod o siâp y rhan hon o’r arfordir lle mae’n ymwthio allan i Fôr Hafren.[[cite:cb05-lewis-pennard]] Rhennir y plwyf oddi wrth Benmaen gan nant fechan Pwll Pennard, ac mae’r clogwyni’n rhedeg tua’r dwyrain oddi yma at Drwyn Pwll-du.[[cite:cb05-lewis-pennard]]",
        "Saif y castell ychydig gannoedd o lathenni uwchben aber y Pwll.[[cite:cb05-lewis-pennard]] Disgrifiodd arweinlyfr i Ŵyr o tua 1920 ef yn sefyll ‘ar glogwyn yn edrych dros fraich fechan o’r môr’, gyda Bae’r Tri Chlogwyn islaw a chraig fawr y Great Tor yn codi uwchben y traeth i’r gorllewin.[[cite:cb05-guide-1920]] Mae’n lle a godwyd i’w weld gymaint ag i weld.",
        "## Gŵyr Rhwng Dwy Bobl",
        "Cwmwd Cymreig oedd Gŵyr ar un adeg, ac am gyfnod fe’i daliwyd gan Hywel ap Goronwy. Pan fu ef farw, rhoddodd Harri I hi i’w gyfaill Iarll Henry o Warwick, a wnaeth aber Tawe yn ganol ei arglwyddiaeth, a sefydlu Abertawe felly.[[cite:cb05-lloyd-gower]] Ysgrifennodd Lewis fod rhai wedi priodoli Castell Pennard i’r iarll hwn, tra credai eraill ei fod yn hŷn eto.[[cite:cb05-lewis-pennard]]",
        "Ymhell cyn y Normaniaid, bu brenhinoedd Cymru’n ymladd dros Ŵyr. Cofnoda Brut y Tywysogion i Ŵyr gael ei hanrheithio yn 968 gan Einion ab Owain, ac iddo wneud hynny’r eilwaith yn 976.[[cite:t3e-brut-einion-gower]] Yna yn 1093 daeth y Normaniaid: ‘Anrheithiodd y Ffrancod Ŵyr, Cydweli ac Ystrad Tywi; ac arhosodd y gwledydd yn ddiffeithwch.’[[cite:kw-brut-1093]]",
        "Disgrifiodd J. E. Lloyd yr hyn a ddilynodd. Daeth gwladfawyr o Saeson i mewn, a chollodd hanner deheuol penrhyn Gŵyr ei naws Gymreig yn fuan, tra cadwodd y bryndir i’r gogledd y naws honno. Felly tyfodd y llinell rhwng Gŵyr Gymreig a Gŵyr Seisnig a barhaodd hyd ddyddiau Lloyd ei hun.[[cite:cb05-lloyd-gower]] Yn y rhan Seisnig, yn agos at y môr, yr oedd Pennard.",
        "-> town-swansea.html | Abertawe",
        "## Gŵyr yn Rhyfeloedd y Tywysogion",
        "Ni adawodd y Cymry i Ŵyr fod yn esmwyth erioed. Ar 1 Ionawr 1136, yn fuan wedi marw Harri I, daeth Hywel ap Maredudd i lawr ar wastadeddau Gŵyr ac ennill buddugoliaeth fawr rywle rhwng Casllwchwr ac Abertawe. Dyna’r arwydd i wrthryfel ar draws y de.[[cite:b3f-lloyd-1136]] Yn 1192 gosododd yr Arglwydd Rhys warchae hir ar Abertawe, a bu bron i’r castell syrthio drwy newyn.[[cite:cb05-lloyd-1192]]",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "Yn 1215 ysgubodd Rhys Ieuanc, ŵyr yr Arglwydd Rhys, ar hyd yr arfordir. Cipiodd gastell Casllwchwr, yna enillodd ‘gastell Hu’ drwy rym, a thrannoeth cipiodd Ystumllwynarth a’i losgi. ‘Ac erbyn diwedd tridiau darostyngodd holl gestyll Gŵyr; ac felly, yn llawen a buddugol, dychwelodd adref,’ medd y Brut.[[cite:cb05-brut-1215]]",
        "Ddwy flynedd wedyn gorffennodd ei ewythr Rhys Gryg y gwaith. Yn 1217, medd y Brut, ‘Rhys Gryg a ddistrywiodd gastell Senghennydd, a holl gestyll Gŵyr, a’u cadernid’. Gyrrodd y gwladfawyr Seisnig allan yn llwyr, fel nad oedd ganddynt obaith dychwelyd, a gosododd Gymry i fyw yn eu tiroedd.[[cite:cb05-brut-1217]] Am rai blynyddoedd roedd Gŵyr i gyd yn Gymreig eto.",
        "-> person-rhys-gryg.html | Rhys Gryg",
        "Yr un flwyddyn gorymdeithiodd Llywelyn ab Iorwerth ei hun dros y Mynydd Du ac i lawr dyffryn Tawe. Daeth Reginald de Breos allan i’w gyfarfod ac ildio Abertawe, a gadawodd Llywelyn Rys Gryg i warchod aber Tawe.[[cite:cb05-lloyd-breos]]",
        "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth (Llywelyn Fawr)",
        "## Arglwyddi de Breos",
        "Y teulu a reolai Ŵyr yn y drydedd ganrif ar ddeg oedd teulu de Breos. Roedd y Brenin John wedi rhoi Gŵyr i William de Breos a’i etifeddion yn 1203.[[cite:cb05-lloyd-breos]] Yn 1219 rhoddodd Llywelyn ei ferch Marged yn wraig i’r ifanc John de Breos, cymerodd Ŵyr oddi ar Rys Gryg i’w rhoi iddo, ac yn Rhagfyr 1221 anogodd ef i drwsio castell Abertawe.[[cite:cb05-lloyd-breos]] Felly drwy ferch i dywysog Gwynedd y daeth teulu de Breos yn ôl i Ŵyr.",
        "O’r blynyddoedd hyn o ailgodi y daeth y castell carreg ym Mhennard. Dyddiodd G. T. Clark ef i deyrnasiad Harri III neu ei fab Edward I, a dywedodd arweinlyfr 1920 iddo gael ei godi yn y drydedd ganrif ar ddeg.[[cite:cb05-clark-mma-pennard,cb05-guide-1920]] Nid oes cofnod yn dweud pwy yn union a’i cododd.",
        "## Castell Un Cwrt",
        "Adwaenai Clark gestyll Prydain yn well na neb yn ei oes, a nododd Bennard fwy nag unwaith. Galwodd ef yn ‘gastell pedairochrog o’r math Edwardaidd’.[[cite:cb05-clark-mma-pennard]] Un ward yn unig oedd iddo, oherwydd nid oedd ar gastell mor fach angen cylchoedd o furiau caer fawr.[[cite:cb05-clark-mma-pennard]]",
        "Cymharodd ef â Bodiam yn Sussex. Fel Bodiam, nid oedd gorthwr ym Mhennard. Codwyd ei ystafelloedd o fewn ac yn erbyn muriau un cwrt, ac un llinell o amddiffynfa oedd iddo, llenfur cryf â thyrau. ‘Mae Pennard yng Ngŵyr,’ ysgrifennodd, ‘er o deyrnasiad Harri III neu ei fab, ar raddfa fechan, o’r un math cyffredinol â Bodiham.’[[cite:cb05-clark-mma-pennard]]",
        "Gosododd Clark Bennard ymysg ei gymdogion hefyd. Abertawe oedd pen Gŵyr dan ieirll Warwick a theulu de Breos, gydag Ystumllwynarth a Chasllwchwr oddi tani, ‘a elwid yn allweddi Gŵyr’. O fewn y penrhyn safai Pen-rhys, Oxwich, Pennard, Weble a Llanrhidian. Ychwanegodd fod gan ddeuddeg o un ar bymtheg eglwys Gŵyr dyrau a godwyd yn amlwg i’w hamddiffyn.[[cite:cb05-clark-mma-pennard]] Gwlad oedd hon a ddisgwyliai ymosodiad.",
        "Y porth yw’r rhan orau sydd ar ôl. Canfu Lewis mai’r porth oedd prif ran yr adfeilion, ‘sydd bron yn berffaith, ac mewn arddull dda o bensaernïaeth’, gyda thwyni tywod uchel o’u hamgylch, fel eu bod yn gwneud ‘golwg hynod iawn’.[[cite:cb05-lewis-pennard]] Credai Lewis fod y castell unwaith yn ‘adeilad go fawreddog’.[[cite:cb05-lewis-pennard]]",
        "## Pennard yn y Cofnodion",
        "Yn 1322 mae Pennard yn ymddangos wrth ei enw mewn rhodd frenhinol. Ar 10 Gorffennaf y flwyddyn honno rhoddodd Edward II ganiatâd i Hugh le Despenser yr ieuengaf a’i wraig Eleanor drosglwyddo ‘cestyll a maenorau Abertawe, Ystumllwynarth, Pennard, Casllwchwr a Chilfái’ i nith y brenin, Elizabeth de Burgh. Yn gyfnewid ildiodd Elizabeth Frynbuga, Caerllion a thiroedd eraill yng Ngwent.[[cite:cb05-cartae-1322]] Felly erbyn hynny cyfrifid Pennard gydag Abertawe ac Ystumllwynarth yn un o gestyll yr arglwyddiaeth.",
        "Y flwyddyn wedyn roedd Pennard yn fan cyfiawnder. Ar 14 Mai 1323 anfonodd Elizabeth de Burgh, ‘arglwyddes anrhydedd Clare a Gŵyr’, writ o Abertawe ynghylch maenor Oxwich, a gwysiwyd y gŵr yn yr anghydfod ‘i’n llys sir nesaf ym Mhennard’. Eisteddodd y llys yno ddydd Llun 30 Mai, a daeth y ddwy ochr i gytundeb.[[cite:cb05-cartae-1323]] Nododd Clark fod llys sir Gŵyr yn symud o le i le, ac mai ym Mhennard yr oedd un o’i eisteddiadau.[[cite:cb05-cartae-1323]]",
        "-> place-swansea-rc-cathedral.html | Abertawe",
        "Elizabeth oedd trydedd ferch yr Iarll Gilbert o Gaerloyw, ac yn 1323 daliai Ŵyr a Morgannwg ill dau.[[cite:cb05-cartae-1323]] Ni arhosodd Gŵyr gyda’i llinach hi’n hir. Erbyn 1352 mae siarter yn enwi John de Mowbray yn arglwydd Gŵyr, a daliodd teulu Mowbray ran ohoni i’r ganrif nesaf.[[cite:cb05-cartae-1323,cb05-cartae-1425]]",
        "Meddyliai Clark hefyd am Bennard fel garsiwn a allai helpu ei gymdogion. Wrth ysgrifennu am y tŵr ym Mhen-rhys, dywedodd ei fod yn lloches a allai ddal allan nes deuai cymorth gan ‘garsiynau Pennard, Llanddewi’r Môr, Weble neu Gasllwchwr, neu’r rhai pellach yn Abertawe ac Ystumllwynarth’.[[cite:cb05-clark-mma-penrice]]",
        "## Ffi Pennard",
        "O amgylch y castell roedd ffi Pennard, y tir fferm a ddelid dan ei arglwyddi. Dengys hen siarteri y bobl a’i gweithiai. Rhoddodd Christina, gweddw Maurice de Landoch, bedair erw o dir a rhan o weirglodd yn ffi Pennard i’w merch Alice.[[cite:cb05-cartae-1325]] Ar Noswyl yr Holl Saint, 31 Hydref 1325, gwerthodd Juliana le Honte bedair erw o weirglodd ‘yn ffi Pennard’ i Hamund Turbirvyle a’i wraig Isobel. Roedd un darn yn ffinio i’r gogledd â gweirglodd pen arglwydd Gŵyr. Rhoddwyd y siarter ‘ym Mhennard’ a’i selio mewn cwyr gwyrdd â blodyn.[[cite:cb05-cartae-1325]]",
        "Ganrif yn ddiweddarach roedd yr hen enw’n dal i sefyll. Pan fu farw Elizabeth, Duges Norfolk, canfu ymchwiliad yn 1424–5 ei bod wedi dal yng Ngŵyr draean o Abertawe a Chilfái, castell Casllwchwr, fforest Clun ac ‘Anglishire comitatus de Pennard’, sir Seisnig Pennard.[[cite:cb05-cartae-1425]] Mae’r ymadrodd yn ein hatgoffa sut yr oedd Pennard wedi dod yn galon Gŵyr Seisnig.",
        "## Y Tywod",
        "Yna daeth y tywod. Ysgrifennodd Lewis y credid i Bennard fod unwaith yn fwy ac yn bwysicach, a bod adfeilion y castell, yr hen eglwys a sylfeini llawer o adeiladau bellach yn gorwedd ymysg y tywod.[[cite:cb05-lewis-pennard]] Credai pobl fod tref wedi sefyll lle’r oedd y twyni. I’r de roedd pentref bychan a elwid Southgate o hyd, ac i’r gogledd fferm a gadwai’r hen enw Norton, North-town.[[cite:cb05-lewis-pennard]]",
        "Roedd rhan fawr o’r plwyf, ysgrifennodd Lewis, wedi’i gorchuddio â thywod ac ni ellid ei ffermio mwyach.[[cite:cb05-lewis-pennard]] Symudodd yr eglwys hefyd. Roedd eglwys y Santes Fair a adwaenai Lewis wedi’i chodi tua dau gan mlynedd ynghynt, ar fryn tua hanner milltir o’r hen un.[[cite:cb05-lewis-pennard]] Dywedodd arweinlyfr 1920 fod y castell ‘wedi’i hanner guddio gan y tywod sydd wedi bod yn ei gladdu’n araf ers canrifoedd’.[[cite:cb05-guide-1920]]",
        "## Ogofâu dan y Clogwyni",
        "Mae clogwyni Pennard yn dal hanesion llawer hŷn. Ysgrifennodd Lewis am ddwy ogof hynod yn y calchfaen ar hyd de’r plwyf, lle cafwyd esgyrn llawer math o anifeiliaid. Dim ond ar hyd llwybr serth i lawr o ben y clogwyn y gellid cyrraedd un ohonynt, Bacon’s Hole.[[cite:cb05-lewis-pennard]] Ychwanegodd arweinlyfr 1920 fod Bacon Hole a Mitchin Hole wedi rhoi nifer fawr o esgyrn, ysgithrau a chyrn y mamoth ac anifeiliaid hynafol eraill, gyda darnau o grochenwaith cynnar, a’r rhan fwyaf yn cael eu cadw yn Amgueddfa Abertawe.[[cite:cb05-guide-1920]]",
        "## Pennard Heddiw",
        "Heddiw saif y castell wrth gwrs golff Pennard, uwchben traeth Bae’r Tri Chlogwyn.[[cite:cb05-guide-1920]] Nododd Lewis y calchfaen da a gloddid yn y plwyf a’i gludo ar longau i Gernyw a Dyfnaint, a’r dafarn newydd a godwyd i’r teithwyr a ddeuai bellach i weld yr arfordir.[[cite:cb05-lewis-pennard]]",
        "Mae gan Bennard ei fardd hefyd. Ymsefydlodd Vernon Watkins, a alwodd Dylan Thomas yn ‘y Cymro mwyaf dwys a medrus sy’n ysgrifennu cerddi yn Saesneg’, ym Mhennard wedi priodi yn 1944, gan fyw ar Glogwyni Pennard.[[cite:g55-wo-vwat,pm-vwat-dwb]] O’i gartref edrychai allan dros yr un bae ag y mae’r castell yn ei wylio.",
        "-> person-vernon-watkins.html | Vernon Watkins, bardd Gŵyr",
        "Safwch yn y porth heddiw ac mae holl hanes Gŵyr fel petai’n gorwedd o’ch cwmpas. Islaw mae’r gilfach lle deuai cychod i mewn gynt. Tu hwnt i’r bae mae bryniau Gŵyr Gymreig, lle cadwodd y Cymry eu tir eu hunain. Rywle dan y twyni mae caeau ffi Pennard a’r hen eglwys. Ac o gwmpas, mae’r tywod yn dal ati gyda’i waith araf.[[cite:cb05-lewis-pennard,cb05-lloyd-gower,cb05-guide-1920]]",
        "## Rhagor i’w Ddarllen",
        "-> place-kidwelly.html | Castell Cydweli",
        "-> event-gwenllian-and-the-great-revolt.html | Gwenllian a gwrthryfel mawr 1136",
    ])


PLACES = [
    ("llawhaden-castle", "Llawhaden Castle", "Castell Llanhuadain", "medieval", 51.82237, -4.79762, "c. 1115", "castle", "",
     "The castle-palace of the bishops of St Davids above the Cleddau, taken by the Lord Rhys in 1192 and razed by his sons in 1193, its great gatehouse front still standing.",
     "Castell-balas esgobion Tyddewi uwchben Cleddau, a gipiwyd gan yr Arglwydd Rhys yn 1192 ac a chwalwyd gan ei feibion yn 1193, a blaen ei borthdy mawr yn dal i sefyll."),
    ("newcastle-castle-bridgend", "Newcastle Castle, Bridgend", "Y Castell Newydd, Pen-y-bont ar Ogwr", "medieval", 51.50886, -3.58325, "by 1106", "castle", "",
     "A walled castle above the Ogmore at Bridgend, rebuilt for Henry II in the 1180s, with one of the finest Norman doorways in Wales.",
     "Castell â mur uwchben Ogwr ym Mhen-y-bont, a ailgodwyd i Harri II yn yr 1180au, gydag un o’r drysau Normanaidd gorau yng Nghymru."),
    ("ogmore-castle", "Ogmore Castle", "Castell Ogwr", "medieval", 51.4806, -3.61149, "c. 1106", "castle", "",
     "The castle of the de Londres family by the stepping stones over the Ewenni, with one of the earliest stone keeps in Wales and the Arthmael stone.",
     "Castell teulu de Londres wrth y cerrig sarn dros Ewenni, gydag un o’r gorthwrau carreg cynharaf yng Nghymru a charreg Arthmael."),
    ("pennard-castle", "Pennard Castle", "Castell Pennard", "medieval", 51.57651, -4.10205, "13th century", "castle", "",
     "A small walled castle on the cliff above Three Cliffs Bay in Gower, where the county court of Gower once sat, slowly buried by blown sand.",
     "Castell bychan â mur ar y clogwyn uwchben Bae’r Tri Chlogwyn yng Ngŵyr, lle bu llys sir Gŵyr yn eistedd unwaith, ac sy’n cael ei gladdu’n araf gan dywod."),
]


# Pictures (chosen by the lead, 30 Nov 2026; author and licence read from each Commons file page)
PHOTOS = {
    "llawhaden-castle": ("Approaching Llawhaden Castle from the village - geograph.org.uk - 1019890.jpg", "Llawhaden Castle, the bishops' castle, seen from the village", "Castell Llanhuadain, castell yr esgobion, o'r pentref", "Andrew Hill, CC BY-SA 2.0"),
    "ogmore-castle": ("Ogmore Castle 5085.jpg", "Ogmore Castle beside the river, with its stepping stones", "Castell Ogwr wrth yr afon, gyda'i gerrig camu", "Ewan Topping, CC BY 2.0"),
    "pennard-castle": ("Pennard Castle - geograph.org.uk - 870027.jpg", "The ruins of Pennard Castle above Three Cliffs Bay in Gower", "Adfeilion Castell Pennard uwchben Bae’r Tri Chlogwyn yng Ngŵyr", "Graham Taylor, CC BY-SA 2.0"),
    "newcastle-castle-bridgend": ("Newcastle Castle Bridgend.jpg", "Newcastle Castle on its hill above Bridgend", "Castell y Castellnewydd ar ei fryn uwchben Pen-y-bont ar Ogwr", "MRNasher, public domain"),
}
