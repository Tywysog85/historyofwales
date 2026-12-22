"""Five-minute top-ups, batch b11a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_SL = ("Lewis (1849)", "Lewis (1849)")
_LB = ("Cadw listing", "Rhestru Cadw")

_c("f11a-lewis-sully", _SL, "Sully (Sulwy)", _LEWIS,
   ("Sully, a parish on the shore of the Bristol Channel 6½ miles south-south-west of Cardiff, lay in the hundred of "
    "Dinas Powys in the county of Glamorgan.",
    "Roedd Sili, plwyf ar lan Môr Hafren 6½ milltir i’r de-dde-orllewin o Gaerdydd, yng nghantref (hundred) Dinas "
    "Powys yn sir Forgannwg."),
   _BHO + "pp374-384")
_c("f11a-leland-dinaspowys", ("Leland", "Leland"), "The Itinerary in Wales of John Leland, part VI, p. 23",
   ("Lucy Toulmin Smith (ed.), 1906", "Lucy Toulmin Smith (gol.), 1906"),
   ("On the Sully brook: Wenvoe castle, then Greneston castle, then ‘the castel of Dinas Poys’ almost a mile lower, "
    "on a little hill within a stone’s throw of the brook on the west side, ‘al in ruine’ and belonging to the King; "
    "good corn and meadow and good wood on both sides of the brook down to Dinas Powys; Sully village scant a mile "
    "lower, the whole stream about three miles from its head to the sea.",
    "Ar nant Sili: castell Gwenfô, yna castell Greneston, yna ‘the castel of Dinas Poys’ bron filltir yn is, ar fryn "
    "bychan o fewn tafliad carreg i’r nant ar yr ochr orllewinol, ‘al in ruine’ ac yn eiddo i’r Brenin; ŷd a dôl dda "
    "a choed da ar ddwy ochr y nant hyd at Ddinas Powys; pentref Sili prin filltir yn is, a’r holl nant tua thair "
    "milltir o’i tharddiad i’r môr."),
   "https://archive.org/details/itineraryinwales00lelauoft")
_c("f11a-cadw-dinascastle", _LB, "Remains of Dinas Powis Castle (listed building 13624, Grade II)",
   ("Cadw, via British Listed Buildings", "Cadw, drwy British Listed Buildings"),
   ("A masonry castle which replaced the ringwork on the hill-top to the north-west and was the fortified headquarters "
    "of the Somery family in the 12th century, in use through the 13th with some alterations and additions; it stands "
    "at the north-west end of a long narrow ridge in Castle Wood, steep on all sides but the south-east; an enclosure "
    "of 65 m by 53 m within a curtain wall 1.5 m thick, roughly coursed, with the stump of a tower; only in the "
    "south-east corner are window and door dressings left; listed as an ancient castle site with substantial medieval "
    "masonry.",
    "Castell carreg a ddisodlodd y cylchfur ar ben y bryn i’r gogledd-orllewin, pencadlys caerog teulu Somery yn y "
    "12fed ganrif, a fu mewn defnydd drwy’r 13eg gyda rhai newidiadau ac ychwanegiadau; saif ym mhen gogledd-orllewinol "
    "cefnen hir gul yng Nghoed y Castell, yn serth ar bob ochr ond y de-ddwyrain; lloc 65m wrth 53m o fewn llenfur "
    "1.5m o drwch, o gerrig mewn cyrsiau bras, a bonyn tŵr; dim ond yn y gornel dde-ddwyreiniol y mae nadd ffenestri "
    "a drysau ar ôl; rhestrwyd fel safle castell hynafol â gwaith maen canoloesol sylweddol."),
   "https://britishlistedbuildings.co.uk/300013624-remains-of-dinas-powis-castle-dinas-powys")

_c("f11a-lewis-llanllwch", _SL, "Llanllwchaiarn (Llan-Llwch-Aiarn), Cardiganshire", _LEWIS,
   ("Llanllwchaiarn, the parish of New Quay, had 1,475 people and was rapidly growing; about 3,000 acres, some 1,500 arable, 100 meadow and the rest pasture and waste, large open tracts nearly bare of wood but with fine views of the sea, chiefly growing grain; near New Quay a very large "
    "quarry gave blocks thirty feet long and fourteen tons in weight; the port kept a regular trade with Bristol; the "
    "church of St Llwchaiarn, a quarter of a mile from New Quay, was early English, with a nave and chancel parted by "
    "a pointed arch; of the king’s arms once carved in wood only the motto and the date 1621 remained; the square font "
    "of great age had a human head at each corner; the church, 68 feet by 18, held about 350 and was too small for the "
    "growing population; the churchyard looked over the sea to the mountains of Caernarfonshire and held the remains "
    "of a stone cross; there were five Sunday schools; traces of an earthwork called Pencastell.",
    "Roedd gan Lanllwchaearn, plwyf Cei Newydd, 1,475 o bobl ac roedd yn tyfu’n gyflym; tua 3,000 erw, tua 1,500 yn dir âr, 100 yn ddôl a’r gweddill yn borfa a thir diffaith, darnau agored bron yn ddi-goed ond â golygfeydd braf o’r môr, ŷd yn bennaf; ger Cei Newydd roedd chwarel "
    "fawr iawn a roddodd flociau deg troedfedd ar hugain o hyd a phedair tunnell ar ddeg o bwysau; roedd y porthladd "
    "yn masnachu’n gyson â Bryste; roedd eglwys Sant Llwchaearn, chwarter milltir o Gei Newydd, yn yr arddull Seisnig "
    "gynnar, â chorff a changell wedi’u gwahanu gan fwa pigfain; o arfbais y brenin a gerfiwyd mewn pren gynt dim ond "
    "yr arwyddair a’r dyddiad 1621 oedd ar ôl; roedd gan y bedyddfaen sgwâr hynafol ben dynol ar bob cornel; daliai’r "
    "eglwys, 68 troedfedd wrth 18, tua 350, ac roedd yn rhy fach i’r boblogaeth gynyddol; edrychai’r fynwent dros y môr "
    "at fynyddoedd sir Gaernarfon ac ynddi weddillion croes faen; roedd pum ysgol Sul; olion gwrthglawdd o’r enw "
    "Pencastell."),
   _BHO + "pp75-85")
_c("f11a-wdytya-ruth", ("Who Do You Think You Are? Magazine", "Who Do You Think You Are? Magazine"),
   "Ruth Jones on Who Do You Think You Are?: everything you need to know (26 October 2020)",
   ("Who Do You Think You Are? Magazine", "Who Do You Think You Are? Magazine"),
   ("Ruth Jones’s great-great-great-grandfather Evan Jenkins, a mariner born in Llanllwchaiarn near New Quay, rose "
    "from second mate of the Eleanor, sailing between Welsh ports, to captain and shipowner by 1838; in 1846 he bought "
    "land and built a house in New Quay that still stands; he died in 1847 on a voyage to Liverpool; his son David "
    "Jenkins, nineteen and on the crew list with his father, became a captain and sailed to the East Indies, Burma, "
    "Mauritius and the Red Sea; a New Quay studio photograph of the early to mid 1880s probably shows the Jenkins "
    "children together. Her grandfather Henry Richard Jones served in the Navy in the First World War, married "
    "Margaret Anita in 1927, distributed medicine in Neath and was secretary of a local Medical Aid Society, wrote to "
    "Aneurin Bevan about including the Medical Aid Societies in the new NHS, and spent his last years at The Rest, a "
    "convalescent home in Porthcawl.",
    "Roedd hen-hen-daid Ruth Jones, Evan Jenkins, morwr a aned yn Llanllwchaearn ger Cei Newydd, wedi codi o fod yn "
    "ail fêt ar yr Eleanor, a hwyliai rhwng porthladdoedd Cymru, i fod yn gapten ac yn berchennog llongau erbyn 1838; "
    "yn 1846 prynodd dir a chodi tŷ yng Nghei Newydd sy’n dal i sefyll; bu farw yn 1847 ar fordaith i Lerpwl; daeth ei "
    "fab David Jenkins, pedair ar bymtheg oed ac ar restr y criw gyda’i dad, yn gapten a hwyliodd i India’r Dwyrain, "
    "Byrma, Mauritius a’r Môr Coch; mae ffotograff o stiwdio yng Nghei Newydd o ddechrau i ganol yr 1880au yn dangos "
    "plant Jenkins gyda’i gilydd, mae’n debyg. Gwasanaethodd ei thaid Henry Richard Jones yn y Llynges yn y Rhyfel Byd "
    "Cyntaf, priododd Margaret Anita yn 1927, dosbarthai feddyginiaeth yng Nghastell-nedd ac roedd yn ysgrifennydd "
    "Cymdeithas Cymorth Meddygol leol, ysgrifennodd at Aneurin Bevan ynghylch cynnwys y Cymdeithasau Cymorth Meddygol "
    "yn y gwasanaeth iechyd newydd, a threuliodd ei flynyddoedd olaf yn The Rest, cartref ymadfer ym Mhorthcawl."),
   "https://www.whodoyouthinkyouaremagazine.com/episode/ruth-jones-who-do-you-think-you-are/")
_c("f11a-bcg-hattie", ("British Comedy Guide", "British Comedy Guide"), "Hattie (BBC Four, 2011): about",
   ("British Comedy Guide", "British Comedy Guide"),
   ("A one-off drama for BBC Four in 2011, written by Stephen Russell and directed by Dan Zeff for Angel Eye Media, "
    "based on Andy Merriman’s authorised biography of Hattie Jacques; Ruth Jones plays Hattie Jacques, the Carry On "
    "actress, with Robert Bathurst as John Le Mesurier.",
    "Drama unigol i BBC Four yn 2011, a ysgrifennwyd gan Stephen Russell ac a gyfarwyddwyd gan Dan Zeff i Angel Eye "
    "Media, ar sail cofiant awdurdodedig Andy Merriman i Hattie Jacques; mae Ruth Jones yn chwarae Hattie Jacques, "
    "actores y ffilmiau Carry On, gyda Robert Bathurst yn John Le Mesurier."),
   "https://comedy.co.uk/tv/hattie/about")
_c("f11a-sbn-porthcawl", ("Swansea Bay News", "Swansea Bay News"),
   "Ruth Jones returns to her Porthcawl roots with Steve Speirs for new BBC Cymru Wales special (27 September 2025)",
   ("Swansea Bay News", "Swansea Bay News"),
   ("Ruth and Steve: From Porthcawl with Love, a BBC Cymru Wales special marking the town’s 200th anniversary, in "
    "which Ruth Jones, born in Bridgend and raised in Porthcawl, shows her friend the actor Steve Speirs round the "
    "town, revisiting childhood places and people, with never-before-seen home movies; it follows Ruth and Steve: From "
    "Merthyr with Love; she wanted to show ‘all the best bits of my hometown’ and ‘the history of this beautiful "
    "seaside oasis’.",
    "Ruth and Steve: From Porthcawl with Love, rhaglen arbennig BBC Cymru Wales i nodi 200 mlwyddiant y dref, lle mae "
    "Ruth Jones, a aned ym Mhen-y-bont ar Ogwr ac a fagwyd ym Mhorthcawl, yn tywys ei ffrind yr actor Steve Speirs o "
    "gwmpas y dref, gan ailymweld â lleoedd a phobl ei phlentyndod, gyda ffilmiau cartref na welwyd erioed o’r blaen; "
    "mae’n dilyn Ruth and Steve: From Merthyr with Love."),
   "https://swanseabaynews.com/ruth-jones-returns-to-her-porthcawl-roots-with-steve-speirs-for-new-bbc-cymru-wales-special/")
_c("f11a-nation-rapture", ("Nation.Cymru", "Nation.Cymru"),
   "Ruth Jones leaves comedy behind in new psychological thriller praised by viewers (27 July 2026)",
   ("Nation.Cymru", "Nation.Cymru"),
   ("The Rapture, a BBC psychological thriller adapted by Bryony Kimmings and Rebecca Manley from Liz Jensen’s novel, "
    "began on Sunday 26 July 2026; Ruth Jones plays a therapist, a change from comedy roles such as Nessa; the series "
    "was filmed entirely in Wales.",
    "Dechreuodd The Rapture, cyffro seicolegol gan y BBC a addaswyd gan Bryony Kimmings a Rebecca Manley o nofel Liz "
    "Jensen, nos Sul 26 Gorffennaf 2026; mae Ruth Jones yn chwarae therapydd, newid o rannau comedi fel Nessa; "
    "ffilmiwyd y gyfres yn gyfan gwbl yng Nghymru."),
   "https://nation.cymru/culture/ruth-jones-leaves-comedy-behind-in-new-psychological-thriller-praised-by-viewers/")

_c("f11a-lewis-porthcawl", _SL, "Porthcawl", _LEWIS,
   ("Porthcawl, a rising seaport in the parish of Newton Nottage, about five miles west-south-west of Bridgend, the "
    "natural outlet of the Llynfi and other valleys of coal and ironstone and the seaward end of the Llynfi Valley "
    "railway, once the Dyffryn Llynfi and Porthcawl tramway; the beach was good for bathing, with two inns and several "
    "new lodging houses; about twenty-five years before, scarcely any business was done, but in 1827 a breakwater was "
    "built for the coal trade, and the tramway, made about the same time at a cost of £92,000, ran seventeen miles "
    "inland; in 1847 the port shipped 36,705 tons of pig iron and 18,340 tons of coal, and thirteen blast furnaces "
    "worked near the line; the harbour, made by two strong arms of masonry, could hold twenty vessels.",
    "Porthcawl, porthladd ar ei dwf ym mhlwyf Drenewydd yn Notais, tua phum milltir i’r gorllewin-de-orllewin o "
    "Ben-y-bont ar Ogwr, allanfa naturiol cwm Llynfi a chymoedd eraill y glo a’r mwyn haearn, a phen môr rheilffordd "
    "Cwm Llynfi, tramffordd Dyffryn Llynfi a Phorthcawl gynt; roedd y traeth yn dda i ymdrochi, gyda dwy dafarn a "
    "sawl llety newydd; tua phum mlynedd ar hugain cyn hynny prin bod dim masnach, ond yn 1827 codwyd morglawdd ar "
    "gyfer y fasnach lo, a rhedai’r dramffordd, a wnaed tua’r un pryd am £92,000, ddwy filltir ar bymtheg i’r tir; yn "
    "1847 allforiodd y porthladd 36,705 tunnell o haearn crai a 18,340 tunnell o lo, a gweithiai tair ffwrnais chwyth "
    "ar ddeg ger y lein; gallai’r harbwr, a wnaed gan ddwy fraich gref o waith maen, ddal ugain o longau."),
   _BHO + "pp318-324")
_c("f11a-lewis-trefriw", _SL, "Trêvriw (Trêf-Riw)", _LEWIS,
   ("Trefriw, 426 people, on the west bank of the Conwy, up which the tide flows to it; vessels of sixty tons came "
    "bringing coal, lime and other heavy goods for Llanrwst and the parishes around, and took down the slates of the "
    "Llanrhychwyn quarries; lead ore and zinc had been raised to a considerable extent; fairs on 12 May, 3 September "
    "and 7 November; the church of St Mary, a nave, chancel and north aisle, said to have been built by Llywelyn the "
    "Great about 1230 ‘for the ease of his princess, who before was obliged to go on foot to Llanrhychwyn, a long walk "
    "among the mountains’; Llywelyn is said to have had a palace at a place now called Gardd-y-Neuadd, where hewn "
    "stones were found and later built into a wall; Dr Thomas Williams, physician, who compiled a Latin and Welsh "
    "dictionary and other works kept in manuscript, was a native and died here about 1620.",
    "Trefriw, 426 o bobl, ar lan orllewinol afon Conwy, y daw’r llanw i fyny hyd ati; deuai llongau trigain tunnell "
    "â glo, calch a nwyddau trymion eraill i Lanrwst a’r plwyfi o amgylch, a chludo i lawr lechi chwareli "
    "Llanrhychwyn; codwyd mwyn plwm a sinc i raddau helaeth; ffeiriau ar 12 Mai, 3 Medi a 7 Tachwedd; dywedir i eglwys "
    "y Santes Fair gael ei chodi gan Lywelyn Fawr tua 1230 er hwylustod i’w dywysoges, a fu cyn hynny’n gorfod cerdded "
    "i Lanrhychwyn, taith hir ymhlith y mynyddoedd; dywedir bod gan Lywelyn lys mewn lle a elwir bellach Gardd y "
    "Neuadd, lle cafwyd cerrig nadd a ddefnyddiwyd wedyn mewn wal; brodor o’r lle oedd Dr Thomas Williams, meddyg a "
    "luniodd eiriadur Lladin a Chymraeg a gweithiau eraill mewn llawysgrif, a bu farw yma tua 1620."),
   _BHO + "pp405-414")
_c("f11a-cadw-trefriwbath", _LB, "Old Bath House at Trefriw Wells (listed building 16949, Grade II)",
   ("Cadw, via British Listed Buildings", "Cadw, drwy British Listed Buildings"),
   ("A bath house of huge dry-stone ‘cyclopean’ blocks, set into the hillside about 1 mile north of Trefriw behind the "
    "pump house and spa centre, probably built in the late 18th or early 19th century by Lord Gwydir or Lord "
    "Willoughby de Eresby of Gwydir Castle, on whose estate the baths stood; a graffito dated 1820 survives at the "
    "rear; after the pump room and spa house were built in 1874 it was partly made into a reservoir; two paired arched entrances, one with an ex situ oak plank door of the 1600s on decorative wrought-iron hinges, and a rustic crenellated parapet; inside are two "
    "cubicles and a large slate bath trough, under a roof of huge slate slabs; listed as a scarce example of its kind.",
    "Baddondy o flociau sych anferth ‘seiclopaidd’, wedi’i osod yn llethr y bryn tua 1 filltir i’r gogledd o Drefriw y tu "
    "ôl i’r pwmpdy a’r ganolfan sba, a godwyd yn niwedd y 18fed ganrif neu ddechrau’r 19eg, mae’n debyg, gan yr "
    "Arglwydd Gwydir neu’r Arglwydd Willoughby de Eresby o Gastell Gwydir, ar dir eu hystad; mae graffito dyddiedig "
    "1820 yn y cefn; wedi codi’r ystafell bwmp a’r tŷ sba yn 1874 fe’i troswyd yn rhannol yn gronfa ddŵr; dwy fynedfa fwaog, un â hen ddrws planciau derw o’r 1600au ar golynnau haearn gyr addurnedig, a chanllaw bylchog gwladaidd; y tu mewn "
    "mae dwy gell a chafn baddon mawr o lechen, dan do o slabiau llechi anferth; rhestrwyd fel enghraifft brin."),
   "https://britishlistedbuildings.co.uk/300016949-old-bath-house-at-trefriw-wells-trefriw")

_c("f11a-lewis-tregynon", _SL, "Trêgynon (Trêf-Gynon)", _LEWIS,
   ("Tregynon, 709 people, 5½ miles north of Newtown on the road to Llanfair; some 5,000 acres of arable, pasture and "
    "woodland in old enclosures and about 1,336 acres of unenclosed hill grazing; plenty of good oak and fir; the river "
    "Rhiw flows through part of it; Gregynog Hall, a seat of Lord Sudeley, adds to the beauty of the district; turbaries "
    "gave fuel; about 500 acres were enclosed under an act of 1794; the people were weavers and farm labourers; the "
    "church of St Cynon, early English, with a tower apparently of great age, has a white marble monument to the "
    "benevolent Arthur Blayney, at whose cost it was new-pewed; almshouses founded in 1709 by Arthur Weaver at Betws "
    "took four people from Tregynon; a fund for the poor was given out on New Year’s Day and Easter Monday; the Roman "
    "road called Via Devana crossed the parish.",
    "Tregynon, 709 o bobl, 5½ milltir i’r gogledd o’r Drenewydd ar y ffordd i Lanfair; tua 5,000 erw o dir âr, porfa "
    "a choed mewn hen gaeau a thua 1,336 erw o borfa fynydd agored; digonedd o dderw a ffynidwydd da; llifa afon Rhiw "
    "drwy ran ohono; mae Neuadd Gregynog, un o seddau’r Arglwydd Sudeley, yn harddu’r ardal; rhoddai mawnogydd danwydd; "
    "caewyd tua 500 erw dan ddeddf 1794; gwehyddion a gweision fferm oedd y bobl; mae gan eglwys Sant Cynon, yn yr "
    "arddull Seisnig gynnar, â thŵr hynafol iawn yr olwg, gofeb o farmor gwyn i’r hael Arthur Blayney, a dalodd am "
    "seddau newydd; cymerai elusendai a sefydlwyd yn 1709 gan Arthur Weaver yn y Betws bedwar o Dregynon; rhennid "
    "cronfa i’r tlodion ar Ddydd Calan a Llun y Pasg; croesai’r ffordd Rufeinig Via Devana y plwyf."),
   _BHO + "pp396-405")
_c("f11a-cadw-gregynoghall", _LB, "Gregynog Hall, Tregynon (listed building 17256, Grade II*)",
   ("Cadw, via British Listed Buildings", "Cadw, drwy British Listed Buildings"),
   ("A house has stood on or near the site since the Middle Ages; from at least the mid 15th century until 1795 it was "
    "a seat of the Blayney family, then passed to the Tracy, later Hanbury-Tracy, family; the old house was rebuilt "
    "from about 1840, probably to designs of Charles Hanbury-Tracy, 1st Baron Sudeley (plans of 1848–50), and by 1872 "
    "it had its present form, of brick clad in concrete imitating the local timber-framed tradition; the estate is "
    "notable for exceptionally early use of concrete for cottages, farm buildings and bridges; sold in 1893 to Sir "
    "Arthur, later Lord, Joicey, who added the billiard room; bought by the Davies sisters in 1920, who made the "
    "billiard room a music room for the Festivals of Music and Poetry; the dining room (the Blayney Room) has "
    "elaborate 17th-century panelling from the old house, dated 22 June 1636, with heraldry and carved figures; the hall is oak-panelled with a ceiling of moulded plaster beams, the stairs rise in a stair tower with stone treads, the library has a ribbed ceiling of intersecting circles and a small library a ceiling moulded in a star pattern; given "
    "to the University of Wales in 1960; listed II* for its associations with the Gregynog Press and the Davies "
    "sisters and its early use of concrete.",
    "Bu tŷ ar y safle neu’n agos ato ers yr Oesoedd Canol; o ganol y 15fed ganrif o leiaf hyd 1795 roedd yn un o "
    "seddau teulu Blayney, ac yna aeth i deulu Tracy, Hanbury-Tracy yn ddiweddarach; ailgodwyd yr hen dŷ o tua 1840, "
    "i gynlluniau Charles Hanbury-Tracy, y Barwn Sudeley cyntaf, mae’n debyg (cynlluniau 1848–50), ac erbyn 1872 roedd "
    "ar ei ffurf bresennol, o frics dan haen o goncrit yn dynwared y traddodiad lleol o fframiau pren; mae’r ystad yn "
    "nodedig am ddefnyddio concrit yn eithriadol o gynnar i godi bythynnod, adeiladau fferm a phontydd; gwerthwyd yn "
    "1893 i Syr Arthur Joicey, yr Arglwydd Joicey wedyn, a ychwanegodd yr ystafell filiards; prynwyd gan y chwiorydd "
    "Davies yn 1920, a drodd yr ystafell filiards yn ystafell gerdd i’r Gwyliau Cerdd a Barddoniaeth; mae gan yr "
    "ystafell fwyta (Ystafell Blayney) baneli cywrain o’r 17eg ganrif o’r hen dŷ, dyddiedig 22 Mehefin 1636, ag "
    "arfbeisiau a ffigurau cerfiedig; mae’r neuadd wedi’i phanelu â derw dan nenfwd o drawstiau plastr, y grisiau mewn tŵr â gwadnau carreg, nenfwd asennog o gylchoedd yn y llyfrgell a nenfwd seren mewn llyfrgell fechan; rhoddwyd i Brifysgol Cymru yn 1960; rhestrwyd yn II* am ei chysylltiad â Gwasg "
    "Gregynog a’r chwiorydd Davies a’i defnydd cynnar o goncrit."),
   "https://britishlistedbuildings.co.uk/300017256-gregynog-hall-tregynon")

_c("f11a-lewis-borth", _SL, "Llanvihangel-Geneu’r-Glyn, or Llanvihangel-Castell-Gwalter", _LEWIS,
   ("The parish, 3,838 people, lay on the shore with the rivers Leri, Ceulan, Maesmawr, Llyfnant and Dyfi; the "
    "Dyfi divided Cardiganshire from Merioneth and was the boundary of North and South Wales; the flat land near the "
    "coast flooded until the Leri was embanked; Walter l’Espec built a small fort on a high hill near the church, "
    "Castell Gwallter, which gave the parish part of its second name, destroyed in 1135 by Cadwaladr and Owain "
    "Gwynedd, sons of Gruffudd ap Cynan, who also took Aberystwyth castle; its earthworks were almost whole; on Pen "
    "Sarn Ddu was Gwely Taliesin, ‘Taliesin’s bed’, a chest of five stones with a cover stone over six feet long set "
    "aside, within a ring of stones 27 feet across inside another of 31 feet; whoever slept a night in it would become "
    "a poet or a fool; lead ore was mined; trade in lead ore and bark out, timber, coal and limestone in; at Carreg, at "
    "the mouth of the Dyfi, ships of nearly 300 tons could reach the wharfs; Borth was a long street of cottages on the "
    "road from Aberystwyth to Aberdyfi, home of fishermen, coasting sailors and men who cut turf from the bog to sell "
    "in Aberystwyth; fine sands ran north for miles to the Dyfi; the vicar or curate held a service every Sunday in "
    "the schoolhouse at Borth.",
    "Roedd y plwyf, 3,838 o bobl, ar lan y môr gydag afonydd Leri, Ceulan, Maesmawr, Llyfnant a Dyfi; rhannai’r Ddyfi "
    "Geredigion a Meirionnydd ac roedd yn ffin rhwng y Gogledd a’r De; gorlifai’r tir gwastad ger yr arfordir nes "
    "codi clawdd ar y Leri; cododd Walter l’Espec gaer fechan ar fryn uchel ger yr eglwys, Castell Gwallter, a roddodd "
    "ran o’i ail enw i’r plwyf, ac fe’i dinistriwyd yn 1135 gan Gadwaladr ac Owain Gwynedd, meibion Gruffudd ap Cynan, "
    "a gipiodd hefyd gastell Aberystwyth; roedd ei wrthgloddiau bron yn gyfan; ar Ben Sarn Ddu roedd Gwely Taliesin, "
    "cist o bum carreg a’i maen clo dros chwe throedfedd o hyd wedi’i osod o’r neilltu, o fewn cylch o gerrig 27 "
    "troedfedd ar draws y tu mewn i un arall 31 troedfedd; pwy bynnag a gysgai noson ynddo a ddeuai’n fardd neu’n ffŵl; "
    "cloddid mwyn plwm; allforid mwyn plwm a rhisgl, a mewnforid coed, glo a chalchfaen; yng Ngharreg, ar aber y Ddyfi, "
    "gallai llongau o bron 300 tunnell gyrraedd y glanfeydd; stryd hir o fythynnod oedd y Borth ar y ffordd o "
    "Aberystwyth i Aberdyfi, cartref pysgotwyr, morwyr y glannau a dynion a dorrai fawn o’r gors i’w werthu yn "
    "Aberystwyth; ymestynnai tywod braf am filltiroedd tua’r gogledd at y Ddyfi; cynhaliai’r ficer neu’r curad "
    "wasanaeth bob Sul yn ysgoldy’r Borth."),
   _BHO + "pp129-147")

_c("f11a-lbs-elli", ("Baring-Gould and Fisher", "Baring-Gould a Fisher"),
   "The Lives of the British Saints, vol. II, pp. 447–449: S. Elli, Abbot, Confessor",
   ("S. Baring-Gould and J. Fisher, 1908", "S. Baring-Gould a J. Fisher, 1908"),
   ("Cadog sent his three faithful disciples, Finnian, Gnavan and Elli, to his father Gwynllyw, and their mission "
    "succeeded; the cartulary appended to the Life says Elli lived at the White Court, probably Whitton, about a mile "
    "north-east of Llancarfan church, and records that Elli founded ‘a church and houses in the name of the Lord’ and "
    "gave it to Cadog’s community at Llancarfan in Cadog’s lifetime, with three nights’ food-rent (gwestfa) in summer "
    "and winter; which of his churches this was is not known; the bell of about 1440 at Llanelly in Brecknockshire "
    "names the saint; Elli’s feast is 23 January in the calendars of the Iolo MSS, Hafod MS 8, Peniarth MS 219, the "
    "Prymers of 1618 and 1633 and Allwydd Paradwys; Roscarrock calls him ‘scolar of S. Cadoc’; Browne Willis gives 23 January at the two Brecknockshire parishes and 17 January at the Carmarthenshire one; Cadog’s feast falls on "
    "24 January, and the Brecknockshire parishes of Llanelly and Llangattock adjoin; the wake at the Brecknockshire "
    "Llanelly was on the Sunday before 12 August and was given up about 1850; Fenton in 1810 found the people of the "
    "Carmarthenshire Llanelli keeping their feast at Candlemas, and his informant had seen seven parishes meet at the "
    "saint’s feast in January; the holy well at Llanelli was in a field called Cae Ffynnon Elli, which gave its name to "
    "Waun Elli Place at the lower end of the New Road, and was famed for its water; Ffynnonau Elli were held to be "
    "healing in the 1500s and 1600s.",
    "Anfonodd Cadog ei dri disgybl ffyddlon, Ffinian, Gnafan ac Elli, at ei dad Gwynllyw, a llwyddodd eu cenhadaeth; "
    "dywed y siartwlari a atodwyd i’r Fuchedd fod Elli’n byw yn y Llys Gwyn, Whitton mae’n debyg, tua milltir i’r "
    "gogledd-ddwyrain o eglwys Llancarfan, a chofnodir i Elli sefydlu ‘eglwys a thai yn enw’r Arglwydd’ a’i rhoi i "
    "gymuned Cadog yn Llancarfan yn ystod oes Cadog, gyda gwestfa tair noson yn yr haf a’r gaeaf; nid yw’n hysbys pa un "
    "o’i eglwysi oedd hon; mae cloch o tua 1440 yn Llanelli, Brycheiniog, yn enwi’r sant; gŵyl Elli yw 23 Ionawr yng "
    "nghalendrau Llawysgrifau Iolo, Llawysgrif Hafod 8, Peniarth 219, Prymerau 1618 a 1633 ac Allwydd Paradwys; mae "
    "Roscarrock yn ei alw’n ddisgybl i Gadog; rhydd Browne Willis 23 Ionawr yn nau blwyf Brycheiniog a 17 Ionawr yn sir Gaerfyrddin; mae gŵyl Cadog ar 24 Ionawr, ac mae plwyfi Llanelli a Llangatwg ym "
    "Mrycheiniog yn ffinio; roedd gwylmabsant Llanelli, Brycheiniog, ar y Sul cyn 12 Awst, a rhoddwyd y gorau iddi tua "
    "1850; yn 1810 cafodd Fenton bobl Llanelli, sir Gaerfyrddin, yn cadw eu gŵyl ar Ŵyl Fair y Canhwyllau, a gwelsai ei "
    "hysbysydd saith plwyf yn cwrdd ar ŵyl y sant yn Ionawr; roedd y ffynnon sanctaidd yn Llanelli mewn cae o’r enw Cae "
    "Ffynnon Elli, a roddodd ei enw i Waun Elli Place ym mhen isaf y Ffordd Newydd, ac roedd yn enwog am ei dŵr; "
    "credid bod Ffynhonnau Elli yn iachusol yn yr 1500au a’r 1600au."),
   "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f11a-lewis-llanelly", _SL, "Llanelly, Brecknockshire, and Llanelly (Llan-Elli), Carmarthenshire", _LEWIS,
   ("Llanelly in Brecknockshire, named from its church, had nearly 10,000 people in 1847; it lay on the Usk and was "
    "parted by the river Clydach, whose deep wooded vale has the falls of Pwll Crochan and Pwll Cwn, the latter falling thirty feet into a pool among rocks and old yews; coal, iron ore, "
    "limestone and fire-clay abounded, and the Clydach ironworks employed over 1,000 hands, with four blast furnaces; "
    "the Brecknock and Abergavenny canal crossed the Clydach. Llanelly in Carmarthenshire, a seaport and market town "
    "on the Burry, had 11,155 people; before the Reformation there was a chapel in each of its five hamlets; there were "
    "four services in the church on Sunday, two in Welsh and two in English.",
    "Roedd gan Lanelli ym Mrycheiniog, a enwyd ar ôl ei heglwys, bron 10,000 o bobl yn 1847; gorweddai ar afon Wysg "
    "ac fe’i rhennid gan afon Clydach, y mae yn ei dyffryn dwfn coediog raeadrau Pwll Crochan a Phwll Cwn, a’r olaf yn disgyn deg troedfedd ar hugain i bwll ymhlith creigiau a hen ywennod; roedd glo, "
    "mwyn haearn, calchfaen a chlai tân yn helaeth, a chyflogai gwaith haearn Clydach dros 1,000 o ddwylo, â phedair "
    "ffwrnais chwyth; croesai camlas Aberhonddu a’r Fenni afon Clydach. Roedd gan Lanelli yn sir Gaerfyrddin, porthladd "
    "a thref farchnad ar afon Llwchwr, 11,155 o bobl; cyn y Diwygiad roedd capel ym mhob un o’i phum pentrefan; roedd "
    "pedwar gwasanaeth yn yr eglwys ar y Sul, dau yn Gymraeg a dau yn Saesneg."),
   _BHO + "pp1-14")

_c("f11a-lewis-cayo", _SL, "Cayo, otherwise Cynwyl-Gaio", _LEWIS,
   ("Caeo, 2,108 people, seemed once of greater importance; old writings call it Caer Gaio; by tradition a Roman town "
    "of brick stood here, called Y Dref Goch yn Neheubarth, ‘the Red Town in South Wales’, and Roman bricks were "
    "often dug up; near a summit were traces of a mill called Melin Milwyr, ‘the soldiers’ mill’; the Cothi and Twrch "
    "meet in the parish, the Cothi an excellent trout stream; Dolaucothi, the seat of John Johnes, was an elegant "
    "mansion on the Cothi; Pumsaint was the best fishing station in this part of Wales and had an inn; there were "
    "once chapels at Pumsaint and elsewhere; the church of St Cynwyl was spacious with a square embattled tower; two "
    "stones from Pant-y-Polion were moved to Dolaucothi, one inscribed in Latin to Paulinus, ‘keeper of the faith and "
    "lover of his country’; at Cwmcothi were the Ogofau mines, worked by the Romans for gold, with a water-course from "
    "the Cothi to wash the hillside; heaps of quartz broken to the size of a nut were found; the Geological Survey "
    "found free gold in the quartz of a lode, published in 1846; two gold torques, one with a serpent and one with a "
    "dolphin, were ploughed up on the Dolaucothi estate.",
    "Ymddangosai Caeo, 2,108 o bobl, yn bwysicach gynt; mae hen ysgrifau’n ei alw’n Gaer Gaio; yn ôl traddodiad safai "
    "tref Rufeinig o frics yma, a elwid Y Dref Goch yn Neheubarth, a cheid brics Rhufeinig yn aml; ger copa roedd olion "
    "melin o’r enw Melin Milwyr; cyferfydd y Cothi a’r Twrch yn y plwyf, a’r Cothi’n nant brithyll ragorol; plasty "
    "cain ar lan y Cothi oedd Dolaucothi, sedd John Johnes; Pumsaint oedd y man pysgota gorau yn y rhan hon o Gymru, ac "
    "roedd yno dafarn; bu capeli gynt ym Mhumsaint a mannau eraill; roedd eglwys Sant Cynwyl yn eang a thŵr sgwâr "
    "bylchog iddi; symudwyd dwy garreg o Bant-y-Polion i Ddolaucothi, un ag arysgrif Ladin i Paulinus, ceidwad y ffydd "
    "a charwr ei wlad; yng Nghwm Cothi roedd mwynfeydd yr Ogofau, a weithiwyd gan y Rhufeiniaid am aur, gyda ffos ddŵr "
    "o’r Cothi i olchi’r llethr; cafwyd tomenni o gwarts wedi’i dorri i faint cneuen; cafodd yr Arolwg Daearegol aur "
    "rhydd yng nghwarts un wythïen, a gyhoeddwyd yn 1846; aradrwyd dwy dorch aur, un â sarff ac un â dolffin, ar ystad "
    "Dolaucothi."),
   _BHO + "pp228-238")
_c("f11a-lewis-caron", _SL, "Caron-Uwch-Clawdd, or Strata-Florida", _LEWIS,
   ("The chapelry of Strata Florida had 819 people; the abbey’s endowment was confirmed by the sons of the Lord Rhys "
    "in the presence of their army in the church of Rhaeadr, and later by Henry II; the Lord Rhys was buried here in "
    "1196, and many Welsh rulers and nobles were buried here; it gave shelter to learned men, among them Gutun Owain, "
    "poet, herald and historian of the 1400s, who made it his chief home and probably compiled some of his greatest "
    "works here; records of the principality were kept here, among them the chronicle of the princes continued here "
    "and at Conwy until 1270; a mansion was built by John Stedman and passed by marriage to the Powells; the old "
    "building Yr Hen Fynachlog stood about two miles off; the chapelry covers about 18,000 acres, mostly mountain "
    "pasture, and near the hills between Cardigan and Brecknock lies a cluster of six lakes, chief of them Llyn Teifi, "
    "where the Teifi rises; a lead mine had lately been opened; just beyond the chapelry Pontrhydfendigaid, on the "
    "Teifi, was celebrated as a fishing station; the chapel of St Mary was built in 1815; the abbey’s Norman gateway "
    "and part of the north transept remained; carved stone, glazed tiles, painted glass and two seals, one with the "
    "abbey’s arms and one with the Virgin and Child, had been found; the old cemetery was said to cover 120 acres, and "
    "Leland counted thirty-nine yews there.",
    "Roedd gan gapelaeth Ystrad Fflur 819 o bobl; cadarnhawyd gwaddol yr abaty gan feibion yr Arglwydd Rhys yng "
    "ngŵydd eu byddin yn eglwys Rhaeadr, ac wedyn gan Harri II; claddwyd yr Arglwydd Rhys yma yn 1196, a llawer o "
    "dywysogion a boneddigion Cymru; rhoddodd loches i wŷr dysgedig, yn eu plith Gutun Owain, bardd, herodr a hanesydd "
    "o’r 1400au, a wnaeth ei brif gartref yma ac a luniodd rai o’i weithiau mwyaf yma, mae’n debyg; cedwid cofnodion y "
    "dywysogaeth yma, yn eu plith gronicl y tywysogion a barhawyd yma ac yng Nghonwy hyd 1270; codwyd plasty gan John "
    "Stedman ac aeth drwy briodas i’r Poweliaid; safai’r hen adeilad Yr Hen Fynachlog tua dwy filltir i ffwrdd; mae’r "
    "gapelaeth tua 18,000 erw, porfa fynydd gan mwyaf, a ger y bryniau rhwng Ceredigion a Brycheiniog mae clwstwr o "
    "chwe llyn, a’r pennaf ohonynt Llyn Teifi, lle mae’r Teifi’n tarddu; agorwyd mwynglawdd plwm yn ddiweddar; ychydig "
    "y tu hwnt i’r gapelaeth roedd Pontrhydfendigaid, ar y Teifi, yn enwog fel man pysgota; codwyd capel y Santes Fair "
    "yn 1815; roedd porth Normanaidd yr abaty a rhan o’r transept gogleddol ar ôl; cafwyd cerrig cerfiedig, teils "
    "gwydrog, gwydr lliw a dwy sêl, un ag arfau’r abaty ac un â’r Forwyn a’r Plentyn; dywedid bod yr hen fynwent yn 120 "
    "erw, a chyfrifodd Leland naw ywen ar hugain yno."),
   _BHO + "pp228-238")

_c("f11a-dwb-tparry", ("DWB", "Y Bywgraffiadur"),
   "PARRY, Sir THOMAS (1904–1985), scholar, Librarian of the National Library of Wales, University Principal, poet",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born 4 August 1904 at Brynawel, Carmel, eldest son of Richard Edwin Parry, quarryman and smallholder; his grandfather married three times, a son of the first marriage being R. Williams Parry’s father and a son of the second T. H. Parry-Williams’s father, so he was a younger "
    "cousin of both R. Williams Parry and T. H. Parry-Williams, the three forming a notable trinity in twentieth-century "
    "Welsh literature and scholarship; from the infants’ school at Carmel he went to Penfforddelen elementary school, "
    "where John Gwilym Jones, later the playwright, was also a pupil and a lifelong friend, and then to the County "
    "School at Pen-y-groes; in 1922 he won an entrance scholarship to Bangor, and won the Crown at the Inter-collegiate Eisteddfod in 1923 and both Chair and Crown in 1924; Librarian of the National Library of "
    "Wales and a University Principal.",
    "Ganed 4 Awst 1904 ym Mrynawel, Carmel, mab hynaf Richard Edwin Parry, chwarelwr a thyddynnwr; priododd ei daid deirgwaith, a mab o’r briodas gyntaf oedd tad R. Williams Parry a mab o’r ail dad T. H. Parry-Williams, felly roedd yn gefnder iau i R. "
    "Williams Parry a T. H. Parry-Williams, a’r tri’n ffurfio trindod nodedig yn llên ac ysgolheictod Cymru’r ugeinfed "
    "ganrif; o ysgol fabanod Carmel aeth i ysgol elfennol Penfforddelen, lle’r oedd John Gwilym Jones, y dramodydd "
    "wedyn, hefyd yn ddisgybl ac yn gyfaill oes, ac yna i’r Ysgol Sir ym Mhen-y-groes; yn 1922 enillodd ysgoloriaeth "
    "fynediad i Fangor, ac enillodd y Goron yn yr Eisteddfod Ryng-golegol yn 1923 a’r Gadair a’r Goron yn 1924; Llyfrgellydd Llyfrgell Genedlaethol Cymru a Phrifathro prifysgol."),
   "https://biography.wales/article/s6-PARR-THO-1904")

_c("f11a-dwb-rwp", ("DWB", "Y Bywgraffiadur"), "PARRY, ROBERT WILLIAMS (1884–1956), poet, university lecturer",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born 6 March 1884 at Madog View, Tal-y-sarn; educated at Tal-y-sarn elementary school, Caernarfon county school "
    "(1896–98) and the new Pen-y-groes county school for one year, then a pupil-teacher 1899–1902; at Aberystwyth "
    "1902–04 and Bangor from 1907; Welsh and English master at Llanberis (Bryn’refail) county school 1908–10; an M.A. "
    "in 1912 on ‘Some points of contact between Welsh and Breton’, after months in Brittany; lecturer at Bangor from "
    "1922 until he retired in 1944; he began as a strict-metre poet, taught by two Tal-y-sarn poets, Owen Edwards "
    "(‘Anant’), a quarryman, and H. E. Jones (‘Hywel Cefni’), a shopkeeper.",
    "Ganed 6 Mawrth 1884 yn Madog View, Tal-y-sarn; addysgwyd yn ysgol elfennol Tal-y-sarn, ysgol sir Caernarfon "
    "(1896–98) ac ysgol sir newydd Pen-y-groes am flwyddyn, yna’n ddisgybl-athro 1899–1902; yn Aberystwyth 1902–04 ac "
    "ym Mangor o 1907; athro Cymraeg a Saesneg yn ysgol sir Llanberis (Bryn’refail) 1908–10; M.A. yn 1912 ar ‘Some "
    "points of contact between Welsh and Breton’, wedi misoedd yn Llydaw; darlithydd ym Mangor o 1922 hyd ei ymddeoliad "
    "yn 1944; dechreuodd fel bardd caeth, wedi’i hyfforddi gan ddau fardd o Dal-y-sarn, Owen Edwards (‘Anant’), "
    "chwarelwr, a H. E. Jones (‘Hywel Cefni’), siopwr."),
   "https://biography.wales/article/s2-PARR-WIL-1884")
_c("f11a-lewis-amlwch", _SL, "Amlwch", _LEWIS,
   ("Copper ore at Parys was burnt in kilns of four to thirteen hundred tons for nine or ten months to drive off the "
    "sulphur, which was led into chambers and condensed; before 1784 the ore was burnt in open kilns on the hill, and "
    "the fumes made several hundred acres a barren waste, which recovered once the fumes were condensed; water from "
    "the mine, charged with copper, was led through pits in series where old iron was laid in it, and the copper fell "
    "to the bottom as a mud that, dried and smelted, gave copper finer than that from ore; yellow ochre was taken from "
    "the lowest pits and shipped for painters; the smelting houses had many furnaces with chimneys over forty feet "
    "high; men drew up ore in baskets from the edges of the precipices, others hung on ropes halfway down; about 1800 "
    "the mines employed 1,500 men and gave 30,000 tons of ore a year; from 1800 to 1811 the Mona mine was worked at a "
    "loss and the town fell into distress, until a new company took a lease in 1811; part of the Mona mine was 600 "
    "feet below the base of the hill; a pier was built in 1814 and a breakwater in 1822, with a lighthouse, and the "
    "harbour took ships of 300 tons; exports were copper, ochre, salt and corn, imports coal and old iron for the "
    "pits; Amlwch had a literary and scientific institution with monthly lectures, which mechanics could join for two "
    "shillings a year; four cattle fairs; under the Reform Act of 1832 Amlwch became a borough, with Holyhead and "
    "Llangefni, contributory to Beaumaris; a National school of 1821, built partly with subscriptions from the miners, "
    "taught about 140 boys and 100 girls free; in 1829 the mines gave 16,400 tons of ore; the pier and breakwater made the harbour one of the most secure on the coast of North Wales; the ruins of the chapel of Llan-lleianau near the shore; the ancient "
    "well Ffynnon Eleth was once famed for curing illness.",
    "Llosgid mwyn copr Parys mewn odynau o bedwar i dri chant ar ddeg o dunelli am naw neu ddeg mis i yrru’r sylffwr "
    "allan, a arweinid i siambrau a’i gyddwyso; cyn 1784 llosgid y mwyn mewn odynau agored ar y mynydd, a gwnaeth y "
    "mygdarth rai cannoedd o erwau’n ddiffeithwch, a adferodd unwaith y cyddwyswyd y mygdarth; arweinid dŵr y "
    "mwynglawdd, yn llawn copr, drwy byllau mewn cyfres lle gosodid hen haearn ynddo, a syrthiai’r copr i’r gwaelod "
    "fel llaid a roddai, wedi’i sychu a’i doddi, gopr manach na’r hyn o’r mwyn; codid ocr melyn o’r pyllau isaf a’i "
    "anfon at baentwyr; roedd gan y tai toddi lawer o ffwrneisi â simneiau dros ddeugain troedfedd; tynnai dynion fwyn "
    "i fyny mewn basgedi o ymylon y dibynnau, ac eraill yn hongian ar raffau hanner ffordd i lawr; tua 1800 cyflogai’r "
    "mwynfeydd 1,500 o ddynion a rhoi 30,000 tunnell o fwyn y flwyddyn; o 1800 hyd 1811 gweithid mwynglawdd Mona ar "
    "golled ac aeth y dref i gyni, nes i gwmni newydd gymryd prydles yn 1811; roedd rhan o fwynglawdd Mona 600 "
    "troedfedd o dan waelod y mynydd; codwyd pier yn 1814 a morglawdd yn 1822, gyda goleudy, a chymerai’r harbwr longau "
    "300 tunnell; allforid copr, ocr, halen ac ŷd, a mewnforid glo a hen haearn i’r pyllau; roedd gan Amlwch sefydliad "
    "llenyddol a gwyddonol â darlithoedd misol, y gallai crefftwyr ymuno ag ef am ddau swllt y flwyddyn; pedair ffair "
    "wartheg; dan Ddeddf Diwygio 1832 daeth Amlwch yn fwrdeistref, gyda Chaergybi a Llangefni, yn cyfrannu at Fiwmares; "
    "dysgai ysgol Genedlaethol 1821, a godwyd yn rhannol â thanysgrifiadau’r mwynwyr, tua 140 o fechgyn a 100 o "
    "ferched am ddim; yn 1829 rhoddodd y mwynfeydd 16,400 tunnell o fwyn; gwnaeth y pier a’r morglawdd yr harbwr yn un o’r diogelaf ar arfordir y Gogledd; adfeilion capel Llan-lleianau ger y lan; bu’r hen ffynnon Ffynnon Eleth yn enwog am wella "
    "afiechydon."),
   _BHO + "pp25-52")

_c("f11a-lewis-llanwnda", _SL, "Llanwnda (Llan-Wyndaf)", _LEWIS,
   ("Llanwnda, 1,045 people, 2½ miles north-west of Fishguard, a promontory with a bold shore, bounded north by the sea and east by Fishguard bay, with seven to twenty fathoms within half a mile; many old stones led people to think it a favourite resort of the Druids, and spots kept names such as Llan Druidion and Ffynnon Druidion; near Ffynnon Druidion five flint instruments were found, and in the vale below a circular earthwork marked by a single standing stone; about 1076 Trahaearn "
    "ap Caradog, prince of North Wales, met Rhys ab Owain, the reigning prince of the south, at Pwllgwdig, and after a "
    "long fight Rhys was defeated; the spot where the French camped on landing in 1797 was still called ‘The French "
    "Encampment’; the church is dedicated to St Gwyndaf; a chain of forts of British origin ran the length of the "
    "parish, that on Garn Fawr enclosed by strong ramparts of uncemented stones, flanked by outcrops of rock like "
    "bastions; on the summit of the hill above Goodwick pier was a rocking stone of about five tons, moved by the "
    "slightest pressure, and beyond it three cromlechs in a line; another cromlech on the ledge of rock above the "
    "village had a capstone thirteen feet long; Trefasser in the parish was said to be the birthplace of Asser, friend "
    "and biographer of Alfred the Great; Giraldus Cambrensis was for some time incumbent of the parish; by tradition an ancient town called Tref Culhwch stood here, and old foundations still hindered the plough on the farm where it was thought to be; west of it were several cromlechs, one with a capstone fifteen feet long, eight wide and two and a half thick; in 1826, opening a cairn to widen a road near the sea, men found a brass instrument about nine inches long with a ring at one end and a flat triangle at the other; near Trefasser was a tumulus within a moat, which held pieces of urns.",
    "Llanwnda, 1,045 o bobl, 2½ milltir i’r gogledd-orllewin o Abergwaun, penrhyn â glan serth, â’r môr i’r gogledd a bae Abergwaun i’r dwyrain, a saith i ugain gwrhyd o fewn hanner milltir; arweiniodd yr hen gerrig bobl i’w dybio’n hoff le gan y Derwyddon, a chadwai mannau enwau fel Llan Druidion a Ffynnon Druidion; ger Ffynnon Druidion cafwyd pum offeryn callestr, ac yn y cwm islaw wrthglawdd crwn wedi’i nodi gan un maen hir; tua 1076 cyfarfu "
    "Trahaearn ap Caradog, tywysog y Gogledd, â Rhys ab Owain, tywysog y De, ym Mhwllgwdig, ac wedi brwydr hir "
    "gorchfygwyd Rhys; gelwid y fan lle gwersyllodd y Ffrancod wedi glanio yn 1797 yn ‘The French Encampment’; "
    "cysegrwyd yr eglwys i Sant Gwyndaf; rhedai cadwyn o gaerau Brythonig ar hyd y plwyf, a’r un ar Garn Fawr wedi’i "
    "hamgáu gan ragfuriau cryfion o gerrig sych, â brigiadau craig fel bastiynau; ar gopa’r bryn uwchben pier Wdig roedd "
    "maen siglo tua phum tunnell, a symudai dan y pwysau lleiaf, a thu hwnt iddo dair cromlech mewn rhes; roedd gan "
    "gromlech arall ar silff y graig uwchben y pentref faen clo tair troedfedd ar ddeg o hyd; dywedid mai Trefasser yn "
    "y plwyf oedd man geni Asser, cyfaill a chofiannydd Alffred Fawr; bu Gerallt Gymro am beth amser yn beriglor y "
    "plwyf; yn ôl traddodiad safai hen dref o’r enw Tref Culhwch yma, a rhwystrai hen sylfeini’r aradr ar y fferm lle tybid ei bod; i’r gorllewin ohoni roedd sawl cromlech, un â maen clo pymtheg troedfedd o hyd, wyth o led a dwy a hanner o drwch; yn 1826, wrth agor carnedd i ledu ffordd ger y môr, cafwyd offeryn pres tua naw modfedd o hyd â chylch ar un pen a thriongl gwastad ar y llall; ger Trefasser roedd tomen o fewn ffos, a ddaliai ddarnau o yrnau."),
   _BHO + "pp147-157")

_c("f11a-rs-bio", ("Ralph Steadman’s website", "Gwefan Ralph Steadman"), "Ralph Steadman’s Biography",
   ("ralphsteadman.com", "ralphsteadman.com"),
   ("In 1954 he finished National Service and a Percy V. Bradshaw Press Art School correspondence course; his first "
    "cartoon was published in the Manchester Evening Chronicle in 1956; in 1959 he went to East Ham Technical College "
    "and met his mentor Leslie Richardson; first in Punch in 1960; in 1961 at the London College of Printing he wrote "
    "to the editor of Private Eye; he illustrated Fly Away Peter (1964) and wrote and drew The Jelly Book (1967); in "
    "1970 he published Still Life with Raspberry and met Hunter S. Thompson covering the Kentucky Derby for Scanlan’s "
    "Monthly; Fear and Loathing in Las Vegas was serialised in Rolling Stone in 1971–72; Fear and Loathing on the "
    "Campaign Trail ’72, The Curse of Lono (1983); his own books Sigmund Freud (1979), I, Leonardo (1983), That’s My "
    "Dad (1986), No Room to Swing a Cat (1989), Teddy! Where Are You? (1994) and The Big I Am (1998); in 1995 he made "
    "the sets for Gulliver’s Travels at Clwyd Theatr Cymru, and in 2000 sets for a ballet of The Crucible at the Royal "
    "Opera House; hundreds of pictures for the Oddbins catalogues from 1987 to 2000, gathered in The Grapes of Ralph and "
    "Untrodden Grapes, and Still Life with Bottle on whisky; Alice in Wonderland, begun in 1967, won the Frances Williams award in 1972; Polo Is My Life with Thompson (1994); the artwork for the Breaking Bad DVD box set, and at the end of 2018 poster art for the Broadway show Gary; Extinct Boids with Ceri Levy (2012), Nextinction (2015) and Critical Critters (2017); For No Good "
    "Reason premiered at the Toronto Film Festival in 2012.",
    "Yn 1954 gorffennodd ei Wasanaeth Cenedlaethol a chwrs gohebol Ysgol Gelf y Wasg Percy V. Bradshaw; cyhoeddwyd ei "
    "gartŵn cyntaf yn y Manchester Evening Chronicle yn 1956; yn 1959 aeth i Goleg Technegol East Ham a chwrdd â’i "
    "athro Leslie Richardson; yn Punch am y tro cyntaf yn 1960; yn 1961 yng Ngholeg Argraffu Llundain ysgrifennodd at "
    "olygydd Private Eye; darluniodd Fly Away Peter (1964) ac ysgrifennu a darlunio The Jelly Book (1967); yn 1970 "
    "cyhoeddodd Still Life with Raspberry a chwrdd â Hunter S. Thompson wrth ohebu ar y Kentucky Derby i Scanlan’s "
    "Monthly; cyhoeddwyd Fear and Loathing in Las Vegas fesul rhan yn Rolling Stone yn 1971–72; ei lyfrau ei hun "
    "Sigmund Freud (1979), I, Leonardo (1983), That’s My Dad (1986), No Room to Swing a Cat (1989), Teddy! Where Are "
    "You? (1994) a The Big I Am (1998); yn 1995 gwnaeth y setiau i Gulliver’s Travels yn Theatr Clwyd, ac yn 2000 "
    "setiau bale The Crucible yn y Tŷ Opera Brenhinol; cannoedd o luniau i gatalogau Oddbins o 1987 hyd 2000, a "
    "gasglwyd yn The Grapes of Ralph ac Untrodden Grapes, a Still Life with Bottle am wisgi; enillodd Alice in Wonderland, a ddechreuwyd yn 1967, wobr Frances Williams yn 1972; Polo Is My Life gyda Thompson (1994); gwaith celf bocs DVD Breaking Bad, ac ar ddiwedd 2018 lluniau poster i’r sioe Gary ar Broadway; dangoswyd For No Good Reason am y tro cyntaf yn Toronto yn 2012; Extinct Boids gyda Ceri Levy (2012), Nextinction (2015) a "
    "Critical Critters (2017)."),
   "https://www.ralphsteadman.com/biography/")
_c("f11a-audubon-rs", ("Audubon Magazine", "Audubon Magazine"),
   "Inside Ralph Steadman’s Gonzo World of ‘Nextinct’ Birds (10 September 2015)",
   ("National Audubon Society", "National Audubon Society"),
   ("Extinct Boids (2012), made with the film-maker and conservationist Ceri Levy, pictured extinct birds; its sequel "
    "Nextinction (Bloomsbury, 2015) has about 150 pictures of endangered and critically endangered birds; Steadman, "
    "then 79, spoke from his studio in Kent, where he watches blackbirds and bullfinches from his kitchen window.",
    "Roedd Extinct Boids (2012), a wnaed gyda’r gwneuthurwr ffilmiau a’r cadwraethwr Ceri Levy, yn darlunio adar a "
    "ddiflannodd; mae gan ei ddilyniant Nextinction (Bloomsbury, 2015) tua 150 o luniau o adar mewn perygl a pherygl "
    "difrifol; siaradodd Steadman, 79 oed ar y pryd, o’i stiwdio yng Nghaint, lle mae’n gwylio mwyalchod a choch y "
    "berllan o ffenestr ei gegin."),
   "https://www.audubon.org/magazine/inside-ralph-steadmans-gonzo-world-nextinct-birds")

_c("f11a-lewis-llanbadrig", _SL, "Llanbadrig (Llan-Badrig)", _LEWIS,
   ("Llanbadrig, 1,295 people, 5 miles west-north-west of Amlwch; Mr Rowlands derived its name from St Patrick, who, sent by Pope Celestine to preach to the Irish, was detained for a time in Anglesey on his way and founded here in 440 the first Christian church built in the district, while a recent writer held the church was built by Padrig son of Alfryd ap Gronwy; the church was inconveniently situated on the shore; the parish, about six miles long on the shore, was "
    "divided into two parts, Llanbadrig-Clegyrog and Llanbadrig-Cemaes; the great limestone formation that runs from "
    "Flintshire under Beaumaris bay ends at the Middle Mouse, Ynys Badrig, about a mile off; there were veins of ochre "
    "of many colours, a very fine white clay, and some copper; at Cemaes were found blue-veined and white-veined grey "
    "marble and serpentine; the small creek of Cemaes served for landing coal and shipping the marble and minerals of "
    "Llanfechell; the church stood so near the sea that in northerly gales the waves broke over it and interrupted "
    "the service; there were two chapels each for the Calvinistic Methodists, Independents and Baptists, each with a "
    "Sunday school, and a British school; Richard Gwynne founded a school at Llanfechell for poor children of "
    "Llanbadrig in 1723; Owen Williams in 1657 left a gift of bread for the poor on Sundays; the church lands were let "
    "on a mining lease and many tons of ochre were raised from them, an eighth of its value paid to the parish.",
    "Llanbadrig, 1,295 o bobl, 5 milltir i’r gorllewin-gogledd-orllewin o Amlwch; tarddai Mr Rowlands yr enw o Sant Padrig, a anfonwyd gan y Pab Celestine i bregethu i’r Gwyddelod ac a ddaliwyd am gyfnod ym Môn ar ei ffordd ac a sefydlodd yma yn 440 yr eglwys Gristnogol gyntaf yn yr ardal, tra daliai awdur diweddar mai Padrig fab Alfryd ap Gronwy a’i cododd; safai’r eglwys mewn lle anghyfleus ar y lan; rhennid y plwyf, tua chwe milltir o "
    "hyd ar y lan, yn ddwy ran, Llanbadrig-Clegyrog a Llanbadrig-Cemaes; daw’r ffurfiant calchfaen mawr sy’n rhedeg o "
    "sir y Fflint dan fae Biwmares i ben wrth Ynys Badrig, tua milltir o’r lan; roedd gwythiennau o ocr o bob lliw, clai "
    "gwyn main iawn, a pheth copr; yng Nghemaes ceid marmor llwyd â gwythiennau gleision a gwynion, a serpentin; "
    "gwasanaethai cilfach fechan Cemaes i lanio glo ac i allforio marmor a mwynau Llanfechell; safai’r eglwys mor agos "
    "at y môr nes y torrai’r tonnau drosti mewn stormydd o’r gogledd gan darfu ar y gwasanaeth; roedd dau gapel yr un "
    "i’r Methodistiaid Calfinaidd, yr Annibynwyr a’r Bedyddwyr, pob un ag ysgol Sul, ac ysgol Frutanaidd; sefydlodd "
    "Richard Gwynne ysgol yn Llanfechell i blant tlawd Llanbadrig yn 1723; gadawodd Owen Williams yn 1657 rodd o fara "
    "i’r tlodion ar y Sul; gosodwyd tiroedd yr eglwys ar brydles fwyngloddio a chodwyd tunelli lawer o ocr ohonynt, a "
    "thalwyd wythfed ran o’i werth i’r plwyf."),
   _BHO + "pp478-493")

_c("f11a-lewis-ystrad", _SL, "Ystrad-Gunlais (Ystrad-Gynlais)", _LEWIS,
   ("Ystradgynlais, 2,885 people, 14 miles from Swansea; some said the church was dedicated to St Gwynllyw, a prince "
    "of Glywysing who lived here, others to St Mary; 12,000 acres, 5,500 of them common; bounded by the Tawe and the "
    "brook Garwlais; Ynyscedwyn House, once the home of the Aubreys and now of the Goughs, a handsome mansion in the "
    "Vale of Tawe; iron ore, stone-coal and limestone; the Ynyscedwyn ironworks among the oldest in the kingdom, a pig "
    "of iron dated 1612 found in a cinder bank in 1795; seven blast furnaces, blown by a steam engine from the Neath "
    "Abbey company and a machine of 1828 worked by a large water-wheel; about 1836 George Crane, managing partner, found "
    "how to use stone-coal in the blast furnace, and it came into general use in the district; about 1,000 men at the "
    "works and 260 in the collieries; limestone quarried at Cribarth, and tripoli, a fine polishing stone, sent by the "
    "canal to Swansea; the Swansea canal ended at Hen Neuadd, two miles above the church; John Christie’s tramroad of "
    "1825 ran over the forest of Devynock to the Usk; an act of 1847 for the Swansea Valley Railway from Abercraf; "
    "fourteen Sunday schools; the Roman road Sarn Helen along the ridge, and a square camp near Coelbren chapel thought "
    "Roman; near it a cave called Cradock’s Church, which Theophilus Jones thought the cell where Gwynllyw died in the "
    "arms of his son Cadog; the waterfall Sgwd yr Hen Rŷd on the Llech, falling in one sheet from more than 100 feet, broken into foam by a ledge ten or twelve feet below the top and then falling the last ninety feet unbroken into the woods, on its way to the Tawe.",
    "Ystradgynlais, 2,885 o bobl, 14 milltir o Abertawe; dywedai rhai fod yr eglwys wedi’i chysegru i Sant Gwynllyw, "
    "tywysog o Glywysing a drigai yma, eraill i’r Santes Fair; 12,000 erw, 5,500 ohonynt yn gomin; â’r Tawe a nant "
    "Garwlais yn ffiniau; Tŷ Ynyscedwyn, cartref yr Aubreys gynt a’r Goughs bellach, plasty hardd yng Nghwm Tawe; mwyn "
    "haearn, glo carreg a chalchfaen; gwaith haearn Ynyscedwyn ymhlith yr hynaf yn y deyrnas, a chafwyd hwch haearn "
    "dyddiedig 1612 mewn tomen ludw yn 1795; saith ffwrnais chwyth, a chwythid gan beiriant ager o gwmni Abaty Nedd a "
    "pheiriant o 1828 a weithid gan olwyn ddŵr fawr; tua 1836 darganfu George Crane, y partner rheoli, sut i ddefnyddio "
    "glo carreg yn y ffwrnais chwyth, a daeth i ddefnydd cyffredinol yn yr ardal; tua 1,000 o ddynion yn y gwaith a "
    "260 yn y pyllau glo; cloddid calchfaen yng Nghribarth, ac anfonid tripoli, carreg loywi fain, ar hyd y gamlas i "
    "Abertawe; daeth camlas Abertawe i ben yn yr Hen Neuadd, ddwy filltir uwchlaw’r eglwys; rhedai tramffordd John "
    "Christie o 1825 dros fforest Defynnog at Wysg; deddf 1847 i Reilffordd Cwm Tawe o Abercraf; pedair ysgol Sul ar "
    "ddeg; y ffordd Rufeinig Sarn Helen ar hyd y grib, a gwersyll sgwâr ger capel Coelbren a dybid yn Rufeinig; gerllaw "
    "ogof a elwid Eglwys Cradoc, y tybiai Theophilus Jones mai hi oedd y gell lle bu farw Gwynllyw ym mreichiau ei fab "
    "Cadog; rhaeadr Sgwd yr Hen Rŷd ar afon Llech, yn disgyn yn un llen o dros 100 troedfedd, wedi’i thorri’n ewyn gan silff ddeg neu ddeuddeg troedfedd islaw’r brig ac yna’n disgyn y naw deg troedfedd olaf yn ddi-dor i’r coed, ar ei ffordd i’r Tawe."),
   _BHO + "pp438-446")


ADD["town:town-dinas-powys"] = dict(
    en=[
        "## Wine and Fine Tableware From Overseas",
        "Long before the Hursts and the Lees looked out over the Common, the hill in Cwm George held a far grander household, and its lords were in touch with the wider world. Alcock’s finds of the 400s to the 600s, the largest from any site in Wales, include amphorae, the great jars that carried wine and oil across the sea from the Mediterranean, and red-slipped tableware from the same far shores. These belong to the earlier days of the fort. In its later days the goods came from nearer at hand, from western Gaul: pottery and glass that crossed the sea to the coast of Glamorgan.[[cite:dv-dinaspowys]]",
        "The lords of Dinas Powys did not only receive fine things; they had them made. Among the finds are signs of fine metalworking, the work of skilled craftsmen who served the court on the hill. Wine from the south, glass from Gaul and jewellery made on the spot together tell of a rich and confident household, set on a height but open to the trade of the western seas.[[cite:hf-seaman-dinaspowys]]",
        "## The Years of the Court",
        "The new dating of 2023 has given the court its years. Every new radiocarbon date taken from the hill falls between the 400s and the 600s. Put together, the dates show that people began living here between about 510 and 600, and that the life of the court came to an end between about 590 and 680.[[cite:hf-seaman-dinaspowys]] The fort with its several ramparts was begun in the earlier 500s and was still lived in during the 600s.[[cite:dv-dinaspowys]]",
        "Dinas Powys was not alone. In the age after Rome, people across Europe went back up to the hilltops and made their homes there, and that was one of the marks of the time. The place was chosen with care, for from the spur above the gorge its lords could watch over and command the land around. The main banks, which Alcock had taken for the work of the Normans, belong to this early age.[[cite:hf-seaman-dinaspowys]]",
        "## The Stone Castle in Castle Wood",
        "The Normans built here too, on the next ridge. Their first castle was a ringwork on the hill-top, and it was later replaced by a castle of stone at the north-west end of a long, narrow ridge, now in Castle Wood above Lettons Way. It was the fortified headquarters of the Somery family in the 1100s and stayed in use through the 1200s, with signs of changes and additions.[[cite:f11a-cadw-dinascastle]]",
        "The ridge falls steeply on every side but the south-east, and trees and scrub now cover it. What is left is an enclosure about 65 metres by 53, ringed by a curtain wall 1.5 metres thick of roughly coursed stone, with the stump of a tower. Only in the south-east corner do any of the dressed stones of the windows and doors survive. Cadw lists it as an ancient castle site with substantial medieval masonry.[[cite:f11a-cadw-dinascastle]]",
        "## Leland Walks the Sully Brook",
        "In the 1530s and 1540s the antiquary John Leland followed the Sully brook down from its head towards the sea, past the castles of Wenvoe and Greneston. Almost a mile below Greneston he came to ‘the castel of Dinas Poys’, on a little hill within a stone’s throw of the brook on its west side. It was by then all in ruin and belonged to the King. He noted good corn and meadow, and good wood, on both sides of the brook as far as Dinas Powys, and Sully village scant a mile lower, the whole stream about three miles long from its head to the sea.[[cite:f11a-leland-dinaspowys]]",
        "Even after its castle fell, the name kept its standing. By the time Samuel Lewis wrote in 1849, Dinas Powys gave its name to a whole hundred of Glamorgan, one of the old divisions of the county, and the seaside parish of Sully lay within it.[[cite:f11a-lewis-sully]] So the name said to honour a princess of Powys came to stand over a wide stretch of the Vale, from the hill where the lords of the 500s poured their wine down to the shore of the Severn Sea.[[cite:t3e-morgan-dinaspowys,f11a-lewis-sully]]",
    ],
    cy=[
        "## Gwin a llestri cain o dros y môr",
        "Ymhell cyn i’r Hursts a’r Lees edrych allan dros y Comin, roedd y bryn yng Nghwm George yn gartref i lys llawer mwy, ac roedd ei arglwyddi mewn cysylltiad â’r byd mawr. Ymhlith darganfyddiadau Alcock o’r 400au i’r 600au, y casgliad mwyaf o unrhyw safle yng Nghymru, mae amfforâu, y jariau mawr a gludai win ac olew dros y môr o fôr y Canoldir, a llestri bwrdd â haen goch o’r un glannau pell. Perthyn y rhain i ddyddiau cynharaf y gaer. Yn ei dyddiau diweddarach deuai’r nwyddau o le nes at law, o orllewin Gâl: crochenwaith a gwydr a groesodd y môr i arfordir Morgannwg.[[cite:dv-dinaspowys]]",
        "Nid derbyn pethau cain yn unig a wnâi arglwyddi Dinas Powys; caent eu gwneud hefyd. Ymhlith y darganfyddiadau mae olion gwaith metel cain, gwaith crefftwyr medrus a wasanaethai’r llys ar y bryn. Mae gwin o’r de, gwydr o Gâl a thlysau a wnaed yn y fan a’r lle gyda’i gilydd yn sôn am lys cyfoethog a hyderus, ar le uchel ond yn agored i fasnach moroedd y gorllewin.[[cite:hf-seaman-dinaspowys]]",
        "## Blynyddoedd y llys",
        "Mae’r dyddio newydd yn 2023 wedi rhoi i’r llys ei flynyddoedd. Mae pob dyddiad radiocarbon newydd o’r bryn yn disgyn rhwng y 400au a’r 600au. O’u rhoi at ei gilydd, dangosant i bobl ddechrau byw yma rhwng tua 510 a 600, ac i fywyd y llys ddod i ben rhwng tua 590 a 680.[[cite:hf-seaman-dinaspowys]] Dechreuwyd y gaer â’i rhagfuriau lluosog yn gynnar yn y 500au, ac roedd pobl yn dal i fyw ynddi yn y 600au.[[cite:dv-dinaspowys]]",
        "Nid oedd Dinas Powys ar ei phen ei hun. Yn yr oes wedi Rhufain, aeth pobl ar draws Ewrop yn ôl i fyny i bennau’r bryniau a gwneud eu cartrefi yno, ac roedd hynny’n un o nodweddion yr oes. Dewiswyd y lle yn ofalus, oherwydd o’r esgair uwchben y ceunant gallai ei harglwyddi wylio a rheoli’r tir o amgylch. Perthyn y prif gloddiau, a dybiai Alcock yn waith y Normaniaid, i’r oes gynnar hon.[[cite:hf-seaman-dinaspowys]]",
        "## Y castell carreg yng Nghoed y Castell",
        "Adeiladodd y Normaniaid yma hefyd, ar y gefnen nesaf. Cylchfur ar ben y bryn oedd eu castell cyntaf, a disodlwyd ef wedyn gan gastell carreg ym mhen gogledd-orllewinol cefnen hir, gul, sydd bellach yng Nghoed y Castell uwchben Lettons Way. Hwn oedd pencadlys caerog teulu Somery yn yr 1100au, a bu mewn defnydd drwy’r 1200au, gydag olion newidiadau ac ychwanegiadau.[[cite:f11a-cadw-dinascastle]]",
        "Mae’r gefnen yn serth ar bob ochr ond y de-ddwyrain, a choed a phrysgwydd sy’n ei gorchuddio heddiw. Yr hyn sydd ar ôl yw lloc tua 65 metr wrth 53, â llenfur 1.5 metr o drwch o gerrig mewn cyrsiau bras o’i amgylch, a bonyn tŵr. Dim ond yn y gornel dde-ddwyreiniol y goroesodd dim o gerrig nadd y ffenestri a’r drysau. Mae Cadw yn ei restru fel safle castell hynafol â gwaith maen canoloesol sylweddol.[[cite:f11a-cadw-dinascastle]]",
        "## Leland ar hyd nant Sili",
        "Yn yr 1530au a’r 1540au dilynodd yr hynafiaethydd John Leland nant Sili o’i tharddiad tua’r môr, heibio i gestyll Gwenfô a Greneston. Bron filltir islaw Greneston daeth at ‘the castel of Dinas Poys’, ar fryn bychan o fewn tafliad carreg i’r nant ar ei hochr orllewinol. Roedd erbyn hynny’n adfail i gyd ac yn eiddo i’r Brenin. Nododd ŷd a dôl dda, a choed da, ar ddwy ochr y nant hyd at Ddinas Powys, a phentref Sili prin filltir yn is, a’r holl nant tua thair milltir o hyd o’i tharddiad i’r môr.[[cite:f11a-leland-dinaspowys]]",
        "Hyd yn oed wedi i’w gastell syrthio, cadwodd yr enw ei urddas. Erbyn i Samuel Lewis ysgrifennu yn 1849, roedd Dinas Powys yn rhoi ei henw i gantref cyfan ym Morgannwg, un o hen raniadau’r sir, ac roedd plwyf glan môr Sili o’i fewn.[[cite:f11a-lewis-sully]] Felly daeth yr enw y dywedir iddo anrhydeddu tywysoges o Bowys i sefyll dros ddarn eang o’r Fro, o’r bryn lle tywalltai arglwyddi’r 500au eu gwin i lawr at lan Môr Hafren.[[cite:t3e-morgan-dinaspowys,f11a-lewis-sully]]",
    ],
)

ADD["town:town-new-quay"] = dict(
    en=[
        "## A Captain of the 1830s",
        "Dylan Thomas found New Quay a town of sailors, and its sailors had been building it for a century. One of them was Evan Jenkins, born in the parish of Llanllwchaiarn, which holds New Quay. He began as second mate of the Eleanor, a vessel that sailed between the ports of Wales, and by 1838 he was a captain and a shipowner. In 1846 he bought land and built a house in New Quay, and the house still stands.[[cite:f11a-wdytya-ruth]]",
        "His son David Jenkins was on the crew list with his father at nineteen. He became a captain in his turn and sailed far beyond Cardigan Bay, to the East Indies, Burma, Mauritius and the Red Sea. A photograph taken in a New Quay studio in the early to mid 1880s probably shows the Jenkins children together, a family of the sea. The Jenkinses are the ancestors of the actor and writer Ruth Jones, who traced them in 2020.[[cite:f11a-wdytya-ruth]]",
        "## The Parish of Llanllwchaiarn",
        "Samuel Lewis found the parish growing fast in 1849, with 1,475 people (from the census of 1841), risen into notice because of its place by the sea. Near New Quay was a very large quarry of fine building stone, from which blocks had been raised thirty feet long and fourteen tons in weight. The port kept up a regular trade with Bristol, and the shore gave soles, turbot and oysters of the best quality. Inland the parish ran over some 3,000 acres, half of them under the plough and the rest meadow, pasture and waste: large open tracts, nearly bare of trees, but with fine views of the sea, where the chief crop was grain.[[cite:f11a-lewis-llanllwch]] In November 1847 the creek of New Quay, with Aberaeron, was moved from the port of Cardigan to that of Aberystwyth.[[cite:t3b-chs-newquay]]",
        "The old parish church of St Llwchaiarn stood on its own about a quarter of a mile from the harbour. It was a building in the early English style, a nave and chancel parted by a pointed arch, sixty-eight feet long and eighteen wide. Of the king’s arms once carved in wood at the corners of the nave only the motto and the date 1621 remained. Its square font, of great age, had a human head carved at each corner.[[cite:f11a-lewis-llanllwch]]",
        "## A Churchyard Above the Bay",
        "The church held about 350 people, and with the town growing so quickly it was already too small; Lewis wrote that a larger church was needed. The parsonage stood beside it, and the churchyard looked out over the sea to the mountains of Caernarfonshire. In it stood the remains of a stone cross. Near by were faint traces of an old earthwork called Pencastell.[[cite:f11a-lewis-llanllwch]]",
        "Faith in New Quay was not only in the church. There were chapels of the Independents and of the Calvinistic and Wesleyan Methodists, and five Sunday schools, all taught without pay, one of them belonging to the church.[[cite:f11a-lewis-llanllwch]] It was in that world of chapel and Sunday school that Florrie Evans would rise to speak in Tabernacle in 1904, and set the great revival on its way.[[cite:g02-dwb-florrie]]",
        "## The Town the Sailors Built",
        "So the town that Dylan Thomas knew in 1944 had been made by men like Evan Jenkins, who rose from mate to master and built their homes above the harbour with the money of the sea. Their schooners were the sixty that Lewis counted, their sons sailed the square-riggers to the far side of the world, and their houses still climb the hill above the bay.[[cite:f11a-wdytya-ruth,t3b-chs-newquay]] The quarry, the fishing and the trade with Bristol gave the rest of the town its work, and the little church on the hill, with its old font and its view to Eryri, kept watch over it all.[[cite:f11a-lewis-llanllwch]]",
    ],
    cy=[
        "## Capten o’r 1830au",
        "Tref morwyr a gafodd Dylan Thomas yng Nghei Newydd, ac roedd ei morwyr wedi bod yn ei hadeiladu ers canrif. Un ohonynt oedd Evan Jenkins, a aned ym mhlwyf Llanllwchaearn, sy’n cynnwys Cei Newydd. Dechreuodd yn ail fêt ar yr Eleanor, llong a hwyliai rhwng porthladdoedd Cymru, ac erbyn 1838 roedd yn gapten ac yn berchennog llongau. Yn 1846 prynodd dir a chodi tŷ yng Nghei Newydd, ac mae’r tŷ yn dal i sefyll.[[cite:f11a-wdytya-ruth]]",
        "Roedd ei fab David Jenkins ar restr y criw gyda’i dad yn bedair ar bymtheg oed. Daeth yntau’n gapten yn ei dro a hwyliodd ymhell y tu hwnt i Fae Ceredigion, i India’r Dwyrain, Byrma, Mauritius a’r Môr Coch. Mae ffotograff a dynnwyd mewn stiwdio yng Nghei Newydd yn nechrau i ganol yr 1880au yn dangos plant Jenkins gyda’i gilydd, mae’n debyg, teulu’r môr. Y Jenkinsiaid yw hynafiaid yr actores a’r awdur Ruth Jones, a’u holrheiniodd yn 2020.[[cite:f11a-wdytya-ruth]]",
        "## Plwyf Llanllwchaearn",
        "Cafodd Samuel Lewis y plwyf yn tyfu’n gyflym yn 1849, â 1,475 o bobl (yn ôl cyfrifiad 1841), wedi dod i amlygrwydd oherwydd ei le ar lan y môr. Ger Cei Newydd roedd chwarel fawr iawn o gerrig adeiladu da, y codwyd ohoni flociau deg troedfedd ar hugain o hyd a phedair tunnell ar ddeg o bwysau. Masnachai’r porthladd yn gyson â Bryste, a rhoddai’r glannau wadnau, torbytiaid ac wystrys o’r ansawdd gorau. Yn y tir ymestynnai’r plwyf dros ryw 3,000 erw, eu hanner dan yr aradr a’r gweddill yn ddôl, porfa a thir diffaith: darnau agored mawr, bron yn ddi-goed, ond â golygfeydd braf o’r môr, ac ŷd oedd y prif gnwd.[[cite:f11a-lewis-llanllwch]] Ym mis Tachwedd 1847 symudwyd cilfach Cei Newydd, gydag Aberaeron, o borthladd Aberteifi i borthladd Aberystwyth.[[cite:t3b-chs-newquay]]",
        "Safai hen eglwys Sant Llwchaearn tua chwarter milltir o’r harbwr. Adeilad yn yr arddull Seisnig gynnar ydoedd, corff a changell wedi’u gwahanu gan fwa pigfain, wyth troedfedd a thrigain o hyd a deunaw o led. O arfbais y brenin a gerfiwyd mewn pren gynt ar gorneli’r corff dim ond yr arwyddair a’r dyddiad 1621 oedd ar ôl. Roedd pen dynol wedi’i gerfio ar bob cornel o’i bedyddfaen sgwâr hynafol.[[cite:f11a-lewis-llanllwch]]",
        "## Mynwent uwchben y bae",
        "Daliai’r eglwys tua 350 o bobl, a chyda’r dref yn tyfu mor gyflym roedd eisoes yn rhy fach; ysgrifennodd Lewis fod angen eglwys fwy. Safai’r persondy wrth ei hochr, ac edrychai’r fynwent allan dros y môr at fynyddoedd sir Gaernarfon. Ynddi safai gweddillion croes faen. Gerllaw roedd olion gwan hen wrthglawdd o’r enw Pencastell.[[cite:f11a-lewis-llanllwch]]",
        "Nid yn yr eglwys yn unig yr oedd ffydd Cei Newydd. Roedd capeli gan yr Annibynwyr a’r Methodistiaid Calfinaidd a Wesleaidd, a phum ysgol Sul, pob un yn cael ei dysgu’n ddi-dâl, ac un ohonynt yn perthyn i’r eglwys.[[cite:f11a-lewis-llanllwch]] Yn y byd hwnnw o gapel ac ysgol Sul y byddai Florrie Evans yn codi i siarad yn y Tabernacl yn 1904, gan gychwyn y diwygiad mawr ar ei daith.[[cite:g02-dwb-florrie]]",
        "## Y dref a gododd y morwyr",
        "Felly roedd y dref a adwaenai Dylan Thomas yn 1944 wedi’i gwneud gan ddynion fel Evan Jenkins, a gododd o fêt i feistr ac a gododd eu cartrefi uwchben yr harbwr ag arian y môr. Eu sgwneri hwy oedd y trigain a gyfrifodd Lewis, hwyliodd eu meibion y llongau sgwâr i ben draw’r byd, ac mae eu tai yn dal i ddringo’r bryn uwchben y bae.[[cite:f11a-wdytya-ruth,t3b-chs-newquay]] Rhoddai’r chwarel, y pysgota a’r fasnach â Bryste waith i weddill y dref, a’r eglwys fach ar y bryn, â’i hen fedyddfaen a’i golwg at Eryri, yn gwylio dros y cyfan.[[cite:f11a-lewis-llanllwch]]",
    ],
)

ADD["town:town-trefriw"] = dict(
    en=[
        "## The Port at the Head of the Tide",
        "The window of 1533 at Llanrhychwyn looked down on a village that lived by its river. Trefriw stands on the west bank of the Conwy, and the tide flows up to it. In 1849 Samuel Lewis found vessels of sixty tons coming up to the village, bringing coal, lime and other heavy goods for Llanrwst and the parishes around, and carrying down the slates of the Llanrhychwyn quarries on the hills above. Lead ore and zinc had been dug in the parish too, and to a considerable extent.[[cite:f11a-lewis-trefriw]]",
        "Trefriw was then a small parish of 426 people, on the road from Conwy to Llanrwst, two miles from the market town. Three fairs were held in the village each year, on 12 May, 3 September and 7 November. Its rector also served Llanrhychwyn, and the tithes of the two parishes were paid to him together.[[cite:f11a-lewis-trefriw]]",
        "## Llywelyn’s Court and His Princess",
        "The river brought trade, but it had brought a prince first. The church of St Mary at Trefriw, with its nave, chancel and north aisle, was said to have been built by Llywelyn the Great about 1230, ‘for the ease of his princess, who before was obliged to go on foot to Llanrhychwyn, a long walk among the mountains’. Llywelyn was said to have had a palace in the village, at a place still called Gardd-y-Neuadd, the garden of the hall. Hewn stones were found there, and they were built into a wall, where they were pointed out as the last pieces of the royal house.[[cite:f11a-lewis-trefriw]]",
        "So the story of the church on the hill and the church in the village is the story of a household: a prince of Gwynedd with a home beside the Conwy, and a church built near it so that his princess need not climb the mountain to pray.[[cite:f11a-lewis-trefriw,t3d-lloyd-nantconwy]]",
        "## The Doctor and His Dictionary",
        "The Thomas Williams who copied the Life of St Deiniol in 1602 was more than a copyist. Lewis knew him as Dr Thomas Williams, a physician, a native of Trefriw, who compiled a dictionary of Latin and Cymraeg and wrote other works that were kept in manuscript. He died at Trefriw about 1620.[[cite:f11a-lewis-trefriw]] His copies of old texts in the same years, among them the only surviving Life of St Deiniol, show the same scholar at work, gathering the learning of Wales so that it would not be lost.[[cite:t3d-lbs-thomaswilliams]]",
        "## The Wells in the Hillside",
        "Trefriw had one more gift for those who came up the river: its waters. About a mile north of the village, set into the hillside, stands an old bath house built of huge dry-stone blocks, cyclopean work, probably raised in the late 1700s or early 1800s by Lord Gwydir or Lord Willoughby de Eresby of Gwydir Castle, on whose estate the springs lay. A visitor scratched the date 1820 on its rear wall. Inside are two cubicles and a great bath trough of slate, under a roof of huge slate slabs. Its two arched entrances stand side by side, one of them hung with an old oak plank door of the 1600s on decorative wrought-iron hinges, and a rustic crenellated parapet runs along the top, so that the little building looks like a fortress built for bathers.[[cite:f11a-cadw-trefriwbath]]",
        "In 1874 a new pump room and spa house were built in front of it, and the old bath house was partly turned into a reservoir. Cadw lists it as a scarce example of its kind. With the slate boats, the mill on the Crafnant and the wells on the hill, the village where Llywelyn once held court had become a place of work and of healing, and visitors came up the Conwy to take its waters.[[cite:f11a-cadw-trefriwbath,f11a-lewis-trefriw]]",
    ],
    cy=[
        "## Y porthladd ym mhen y llanw",
        "Edrychai ffenestr 1533 yn Llanrhychwyn i lawr ar bentref a fyw wrth ei afon. Saif Trefriw ar lan orllewinol afon Conwy, ac mae’r llanw’n llifo i fyny hyd ato. Yn 1849 gwelodd Samuel Lewis longau trigain tunnell yn dod i fyny at y pentref, yn dod â glo, calch a nwyddau trymion eraill i Lanrwst a’r plwyfi o amgylch, ac yn cludo i lawr lechi chwareli Llanrhychwyn ar y bryniau uwchben. Bu cloddio am fwyn plwm a sinc yn y plwyf hefyd, a hynny i raddau helaeth.[[cite:f11a-lewis-trefriw]]",
        "Plwyf bach o 426 o bobl oedd Trefriw bryd hynny, ar y ffordd o Gonwy i Lanrwst, ddwy filltir o’r dref farchnad. Cynhelid tair ffair yn y pentref bob blwyddyn, ar 12 Mai, 3 Medi a 7 Tachwedd. Gwasanaethai ei reithor Lanrhychwyn hefyd, a thelid degwm y ddau blwyf iddo gyda’i gilydd.[[cite:f11a-lewis-trefriw]]",
        "## Llys Llywelyn a’i dywysoges",
        "Daeth yr afon â masnach, ond roedd wedi dod â thywysog yn gyntaf. Dywedid i eglwys y Santes Fair yn Nhrefriw, â’i chorff, ei changell a’i heil ogleddol, gael ei chodi gan Lywelyn Fawr tua 1230, er hwylustod i’w dywysoges, a fu cyn hynny’n gorfod cerdded i Lanrhychwyn, taith hir ymhlith y mynyddoedd. Dywedid bod gan Lywelyn lys yn y pentref, mewn lle a elwir hyd heddiw Gardd y Neuadd. Cafwyd cerrig nadd yno, a’u codi mewn wal, lle dangosid hwy fel darnau olaf y tŷ brenhinol.[[cite:f11a-lewis-trefriw]]",
        "Felly hanes teulu yw hanes yr eglwys ar y bryn a’r eglwys yn y pentref: tywysog Gwynedd â chartref ar lan Conwy, ac eglwys wedi’i chodi gerllaw rhag i’w dywysoges orfod dringo’r mynydd i weddïo.[[cite:f11a-lewis-trefriw,t3d-lloyd-nantconwy]]",
        "## Y meddyg a’i eiriadur",
        "Roedd y Thomas Williams a gopïodd Fuchedd Sant Deiniol yn 1602 yn fwy na chopïwr. Adwaenai Lewis ef fel Dr Thomas Williams, meddyg, brodor o Drefriw, a luniodd eiriadur Lladin a Chymraeg ac a ysgrifennodd weithiau eraill a gadwyd mewn llawysgrif. Bu farw yn Nhrefriw tua 1620.[[cite:f11a-lewis-trefriw]] Mae ei gopïau o hen destunau yn yr un blynyddoedd, yn eu plith yr unig Fuchedd Sant Deiniol sydd wedi goroesi, yn dangos yr un ysgolhaig wrth ei waith, yn casglu dysg Cymru rhag iddi fynd ar goll.[[cite:t3d-lbs-thomaswilliams]]",
        "## Y ffynhonnau yn y llethr",
        "Roedd gan Drefriw un rhodd arall i’r rhai a ddeuai i fyny’r afon: ei dyfroedd. Tua milltir i’r gogledd o’r pentref, wedi’i osod yn llethr y bryn, saif hen faddondy o flociau sych anferth, gwaith seiclopaidd, a godwyd yn niwedd y 1700au neu ddechrau’r 1800au, mae’n debyg, gan yr Arglwydd Gwydir neu’r Arglwydd Willoughby de Eresby o Gastell Gwydir, ar dir eu hystad. Crafodd ymwelydd y dyddiad 1820 ar ei wal gefn. Y tu mewn mae dwy gell a chafn baddon mawr o lechen, dan do o slabiau llechi anferth. Saif ei ddwy fynedfa fwaog ochr yn ochr, ac ar un ohonynt hen ddrws planciau derw o’r 1600au ar golynnau haearn gyr addurnedig, a rhed canllaw bylchog gwladaidd ar hyd y brig, fel bod yr adeilad bach yn edrych fel caer a godwyd i ymdrochwyr.[[cite:f11a-cadw-trefriwbath]]",
        "Yn 1874 codwyd ystafell bwmp a thŷ sba newydd o’i flaen, a throswyd yr hen faddondy yn rhannol yn gronfa ddŵr. Mae Cadw yn ei restru fel enghraifft brin o’i fath. Gyda’r cychod llechi, y felin ar y Crafnant a’r ffynhonnau ar y bryn, roedd y pentref lle bu Llywelyn yn cynnal llys wedi dod yn lle gwaith ac iachâd, a deuai ymwelwyr i fyny’r Conwy i brofi ei dyfroedd.[[cite:f11a-cadw-trefriwbath,f11a-lewis-trefriw]]",
    ],
)

ADD["town:town-tregynon"] = dict(
    en=[
        "## The Parish Before the Sisters",
        "The sisters’ work at Gregynog grew from a quiet parish with a long past. When Samuel Lewis wrote in 1849, Tregynon had 709 people (from the census of 1841), weavers and farm labourers, five and a half miles north of Newtown on the road to Llanfair. Some 5,000 acres of arable, pasture and woodland lay in old enclosures, with good oak and fir, and about 1,336 acres of open hill gave grazing to sheep and young cattle. The river Rhiw ran through part of the parish, and turbaries gave the people their fuel. About 500 acres had been enclosed under an act of 1794.[[cite:f11a-lewis-tregynon]]",
        "St Cynon’s church, in the early English style, had a tower that seemed of great age, and inside was a monument of white marble to the generous Arthur Blayney, who had paid for new pews and the adorning of the church. Four people from Tregynon could be sent to the almshouses founded at Betws in 1709 by Arthur Weaver, and a fund for the poor was given out on New Year’s Day and Easter Monday. The Roman road called Via Devana crossed the parish, and parts of it could be seen until a few years before.[[cite:f11a-lewis-tregynon]]",
        "## A House of Concrete in the Old Style",
        "Gregynog itself has a longer story than its famous front suggests. A house has stood on or near the site since the Middle Ages, and from at least the middle of the 1400s until 1795 it was a seat of the Blayneys. It then passed to the Tracy family, later the Hanbury-Tracys, and from about 1840 the old house was rebuilt, probably to the designs of Charles Hanbury-Tracy, the first Lord Sudeley. By 1872 it had its present form: a house of brick, clad in concrete moulded and painted black and white to look like the timber-framed houses of Montgomeryshire.[[cite:f11a-cadw-gregynoghall]]",
        "The estate is known for a very early use of concrete, not only for the hall but for cottages, farm buildings and bridges. Cadw lists the hall at Grade II* for that early concrete as well as for the Gregynog Press and the Davies sisters.[[cite:f11a-cadw-gregynoghall]]",
        "## The Blayney Room and the Music Room",
        "Inside, the old house of the Blayneys still speaks to the visitor. The dining room, called the Blayney Room, is fitted with richly carved panelling of the 1600s brought from the earlier house, with heraldry, carved figures and the date 22 June 1636. The hall is panelled in oak under a ceiling of moulded plaster beams, the stairs climb a tower of their own on treads of stone, and the library has a ribbed ceiling of intersecting circles, while a smaller library beside it has a ceiling moulded in the pattern of a star.[[cite:f11a-cadw-gregynoghall]]",
        "In 1893 Gregynog was sold to Sir Arthur Joicey, later Lord Joicey, who added a billiard room. When Gwendoline and Margaret Davies came in 1920 they turned it into a music room, with an open roof of arched trusses and a stage at the north end, and it was there that the Festivals of Music and Poetry were held, with Elgar, Vaughan Williams and Holst among their friends.[[cite:f11a-cadw-gregynoghall]]",
        "## From Weavers to the University",
        "In a century and a half the parish of weavers and farm hands had seen its great house pass from the Blayneys to the Sudeleys, from the Joiceys to the Davies family, and at last, in 1960, to the University of Wales, which added a refectory in 1967.[[cite:f11a-cadw-gregynoghall]] Through all those changes St Cynon’s church kept its old roof and its memorial to Arthur Blayney, and the woods of Tregynon still surround the black and white house where the sisters made a home for the music, the books and the pictures of Wales.[[cite:f11a-lewis-tregynon,g06-cadw-pg-gregynog]]",
    ],
    cy=[
        "## Y plwyf cyn y chwiorydd",
        "Tyfodd gwaith y chwiorydd yng Ngregynog o blwyf tawel â gorffennol hir. Pan ysgrifennodd Samuel Lewis yn 1849, roedd gan Dregynon 709 o bobl (yn ôl cyfrifiad 1841), gwehyddion a gweision fferm, bum milltir a hanner i’r gogledd o’r Drenewydd ar y ffordd i Lanfair. Gorweddai tua 5,000 erw o dir âr, porfa a choed mewn hen gaeau, â derw a ffynidwydd da, a rhoddai tua 1,336 erw o fryn agored borfa i ddefaid a gwartheg ifainc. Llifai afon Rhiw drwy ran o’r plwyf, a rhoddai’r mawnogydd danwydd i’r bobl. Caewyd tua 500 erw dan ddeddf 1794.[[cite:f11a-lewis-tregynon]]",
        "Roedd gan eglwys Sant Cynon, yn yr arddull Seisnig gynnar, dŵr a ymddangosai’n hynafol iawn, a’r tu mewn roedd cofeb o farmor gwyn i’r hael Arthur Blayney, a dalodd am seddau newydd ac addurno’r eglwys. Gellid anfon pedwar o Dregynon i’r elusendai a sefydlwyd yn y Betws yn 1709 gan Arthur Weaver, a rhennid cronfa i’r tlodion ar Ddydd Calan a Llun y Pasg. Croesai’r ffordd Rufeinig a elwid Via Devana y plwyf, a gellid gweld rhannau ohoni hyd ychydig flynyddoedd cyn hynny.[[cite:f11a-lewis-tregynon]]",
        "## Tŷ concrit yn yr hen ddull",
        "Mae gan Gregynog ei hun hanes hwy nag a awgryma ei ffrynt enwog. Bu tŷ ar y safle neu’n agos ato ers yr Oesoedd Canol, ac o ganol y 1400au o leiaf hyd 1795 roedd yn un o seddau’r Blayneys. Aeth wedyn i deulu Tracy, yr Hanbury-Tracys yn ddiweddarach, ac o tua 1840 ailgodwyd yr hen dŷ, i gynlluniau Charles Hanbury-Tracy, yr Arglwydd Sudeley cyntaf, mae’n debyg. Erbyn 1872 roedd ar ei ffurf bresennol: tŷ o frics, dan haen o goncrit wedi’i fowldio a’i baentio’n ddu a gwyn i edrych fel tai ffrâm bren sir Drefaldwyn.[[cite:f11a-cadw-gregynoghall]]",
        "Mae’r ystad yn adnabyddus am ddefnydd cynnar iawn o goncrit, nid yn unig i’r neuadd ond i fythynnod, adeiladau fferm a phontydd. Mae Cadw yn rhestru’r neuadd yn Radd II* am y concrit cynnar hwnnw yn ogystal ag am Wasg Gregynog a’r chwiorydd Davies.[[cite:f11a-cadw-gregynoghall]]",
        "## Ystafell Blayney a’r ystafell gerdd",
        "Y tu mewn, mae hen dŷ’r Blayneys yn dal i lefaru wrth yr ymwelydd. Mae’r ystafell fwyta, a elwir Ystafell Blayney, wedi’i gosod â phaneli cerfiedig cyfoethog o’r 1600au a ddaeth o’r tŷ cynharach, ag arfbeisiau, ffigurau cerfiedig a’r dyddiad 22 Mehefin 1636. Mae’r neuadd wedi’i phanelu â derw dan nenfwd o drawstiau plastr mowldiedig, mae’r grisiau’n dringo tŵr eu hunain ar risiau carreg, ac mae gan y llyfrgell nenfwd asennog o gylchoedd yn croesi, tra bo gan lyfrgell lai wrth ei hochr nenfwd wedi’i fowldio ar batrwm seren.[[cite:f11a-cadw-gregynoghall]]",
        "Yn 1893 gwerthwyd Gregynog i Syr Arthur Joicey, yr Arglwydd Joicey wedyn, a ychwanegodd ystafell filiards. Pan ddaeth Gwendoline a Margaret Davies yn 1920 troesant hi’n ystafell gerdd, â tho agored o gyplau bwaog a llwyfan yn y pen gogleddol, ac yno y cynhaliwyd y Gwyliau Cerdd a Barddoniaeth, gydag Elgar, Vaughan Williams a Holst ymhlith eu cyfeillion.[[cite:f11a-cadw-gregynoghall]]",
        "## O’r gwehyddion i’r brifysgol",
        "Mewn canrif a hanner roedd plwyf y gwehyddion a’r gweision fferm wedi gweld ei blasty’n mynd o’r Blayneys i’r Sudeleys, o’r Joiceys i deulu Davies, ac o’r diwedd, yn 1960, i Brifysgol Cymru, a ychwanegodd ffreutur yn 1967.[[cite:f11a-cadw-gregynoghall]] Drwy’r holl newidiadau hynny cadwodd eglwys Sant Cynon ei hen do a’i chofeb i Arthur Blayney, ac mae coedwigoedd Tregynon yn dal i amgylchynu’r tŷ du a gwyn lle gwnaeth y chwiorydd gartref i gerddoriaeth, llyfrau a lluniau Cymru.[[cite:f11a-lewis-tregynon,g06-cadw-pg-gregynog]]",
    ],
)

ADD["person:ruth-jones"] = dict(
    en=[
        "## The Sea Captains of New Quay",
        "The Rhondda gave Ruth Jones the setting for Stella, but her own family story begins on another coast. In 2020 she traced her roots for the BBC’s Who Do You Think You Are?, and found them in Cardigan Bay. Her great-great-great-grandfather Evan Jenkins was a mariner born in Llanllwchaiarn, near New Quay. He rose from second mate of the Eleanor, sailing between the ports of Wales, to captain and shipowner by 1838, and in 1846 he bought land and built a house in New Quay that still stands.[[cite:f11a-wdytya-ruth]]",
        "His son David was on the crew list with his father at nineteen and became a captain himself, sailing to the East Indies, Burma, Mauritius and the Red Sea. A family photograph from a New Quay studio, taken in the early to mid 1880s, probably shows the Jenkins children gathered together, and her mother Hannah still kept the family Bible that names David Jenkins and his nine children.[[cite:f11a-wdytya-ruth]]",
        "## A Grandfather and the Health Service",
        "On her father’s side the story ran through the valleys and back to Porthcawl. Her grandfather Henry Richard Jones served in the Navy in the First World War and wrote love letters to Margaret Anita, whom he married in 1927. He gave out medicine in Neath and was secretary of a local Medical Aid Society. When the National Health Service was being made, he wrote to Aneurin Bevan about bringing the Medical Aid Societies into it. He spent his last years working at The Rest, a convalescent home in Porthcawl, the town where his granddaughter would grow up.[[cite:f11a-wdytya-ruth]]",
        "## Hattie",
        "Between Gavin & Stacey and Stella came one of her finest roles in drama. In 2011 she played Hattie Jacques, the much-loved actress of the Carry On films, in Hattie, a drama for BBC Four written by Stephen Russell and based on Andy Merriman’s authorised biography, with Robert Bathurst as John Le Mesurier.[[cite:f11a-bcg-hattie]] It showed that the writer of Nessa could carry a serious part.[[cite:f11a-bcg-hattie]]",
        "## From Porthcawl With Love",
        "She has never stopped going home. In 2025 she made Ruth and Steve: From Porthcawl with Love for BBC Cymru Wales, marking the town’s 200th anniversary. In it she showed her friend the actor Steve Speirs round the town where she grew up, visited the places and people of her childhood, and shared home movies never seen before. It followed an earlier journey with him, From Merthyr with Love. She wanted, she said, to show ‘all the best bits of my hometown’ and ‘the history of this beautiful seaside oasis’.[[cite:f11a-sbn-porthcawl]]",
        "The town she was showing off had been made by the sea and the valleys together. When Samuel Lewis wrote in 1849, Porthcawl was a rising seaport where, some twenty-five years before, scarcely any business had been done. In 1827 a breakwater was built for the coal trade, and a tramway, made about the same time at a cost of £92,000, ran seventeen miles inland to the valley of the Llynfi. By 1847 the harbour, made by two strong arms of masonry, was shipping 36,705 tons of pig iron and 18,340 tons of coal, and its beach already had two inns and new lodging houses for those who came to bathe.[[cite:f11a-lewis-porthcawl]]",
        "In July 2026 she turned to a darker kind of drama in The Rapture, a psychological thriller for the BBC adapted by Bryony Kimmings and Rebecca Manley from Liz Jensen’s novel. She played a therapist, far from Nessa, in a series filmed entirely in Wales.[[cite:f11a-nation-rapture]] From the sea captains of New Quay to the stages of Porthcawl and the screens of the world, the story of Ruth Jones has stayed a Welsh story, told by a woman proud to show her country off.[[cite:f11a-wdytya-ruth,f11a-sbn-porthcawl]]",
    ],
    cy=[
        "## Capteiniaid llongau Cei Newydd",
        "Y Rhondda a roddodd i Ruth Jones gefndir Stella, ond ar arfordir arall y dechreua hanes ei theulu ei hun. Yn 2020 olrheiniodd ei gwreiddiau ar gyfer Who Do You Think You Are? y BBC, a’u cael ym Mae Ceredigion. Morwr a aned yn Llanllwchaearn, ger Cei Newydd, oedd ei hen-hen-daid Evan Jenkins. Cododd o fod yn ail fêt ar yr Eleanor, a hwyliai rhwng porthladdoedd Cymru, i fod yn gapten ac yn berchennog llongau erbyn 1838, ac yn 1846 prynodd dir a chodi tŷ yng Nghei Newydd sy’n dal i sefyll.[[cite:f11a-wdytya-ruth]]",
        "Roedd ei fab David ar restr y criw gyda’i dad yn bedair ar bymtheg oed a daeth yntau’n gapten, gan hwylio i India’r Dwyrain, Byrma, Mauritius a’r Môr Coch. Mae ffotograff teuluol o stiwdio yng Nghei Newydd, a dynnwyd yn nechrau i ganol yr 1880au, yn dangos plant Jenkins gyda’i gilydd, mae’n debyg, ac roedd ei mam Hannah yn dal i gadw Beibl y teulu sy’n enwi David Jenkins a’i naw plentyn.[[cite:f11a-wdytya-ruth]]",
        "## Taid a’r gwasanaeth iechyd",
        "Ar ochr ei thad rhedai’r hanes drwy’r cymoedd ac yn ôl i Borthcawl. Gwasanaethodd ei thaid Henry Richard Jones yn y Llynges yn y Rhyfel Byd Cyntaf ac ysgrifennodd lythyrau caru at Margaret Anita, a briododd yn 1927. Dosbarthai feddyginiaeth yng Nghastell-nedd ac roedd yn ysgrifennydd Cymdeithas Cymorth Meddygol leol. Pan oedd y Gwasanaeth Iechyd Gwladol yn cael ei greu, ysgrifennodd at Aneurin Bevan ynghylch dod â’r Cymdeithasau Cymorth Meddygol i mewn iddo. Treuliodd ei flynyddoedd olaf yn gweithio yn The Rest, cartref ymadfer ym Mhorthcawl, y dref lle byddai ei wyres yn tyfu i fyny.[[cite:f11a-wdytya-ruth]]",
        "## Hattie",
        "Rhwng Gavin & Stacey a Stella daeth un o’i rhannau gorau mewn drama. Yn 2011 chwaraeodd Hattie Jacques, actores annwyl y ffilmiau Carry On, yn Hattie, drama i BBC Four a ysgrifennwyd gan Stephen Russell ar sail cofiant awdurdodedig Andy Merriman, gyda Robert Bathurst yn John Le Mesurier.[[cite:f11a-bcg-hattie]] Dangosodd y gallai awdur Nessa gynnal rhan ddifrifol.[[cite:f11a-bcg-hattie]]",
        "## O Borthcawl gyda chariad",
        "Nid yw hi erioed wedi peidio â mynd adref. Yn 2025 gwnaeth Ruth and Steve: From Porthcawl with Love i BBC Cymru Wales, i nodi 200 mlwyddiant y dref. Ynddi tywysodd ei ffrind yr actor Steve Speirs o gwmpas y dref lle magwyd hi, ymwelodd â lleoedd a phobl ei phlentyndod, a rhannu ffilmiau cartref na welwyd erioed o’r blaen. Dilynai daith gynharach gydag ef, From Merthyr with Love. Roedd hi am ddangos, meddai, ‘all the best bits of my hometown’ a ‘the history of this beautiful seaside oasis’.[[cite:f11a-sbn-porthcawl]]",
        "Roedd y dref a ddangosai wedi’i gwneud gan y môr a’r cymoedd gyda’i gilydd. Pan ysgrifennodd Samuel Lewis yn 1849, roedd Porthcawl yn borthladd ar ei dwf lle nad oedd, ryw bum mlynedd ar hugain cyn hynny, prin ddim masnach. Yn 1827 codwyd morglawdd ar gyfer y fasnach lo, a rhedai tramffordd, a wnaed tua’r un pryd am £92,000, ddwy filltir ar bymtheg i’r tir i gwm Llynfi. Erbyn 1847 roedd yr harbwr, a wnaed gan ddwy fraich gref o waith maen, yn allforio 36,705 tunnell o haearn crai a 18,340 tunnell o lo, ac roedd gan ei draeth eisoes ddwy dafarn a llety newydd i’r rhai a ddeuai i ymdrochi.[[cite:f11a-lewis-porthcawl]]",
        "Ym mis Gorffennaf 2026 trodd at ddrama dywyllach yn The Rapture, cyffro seicolegol i’r BBC a addaswyd gan Bryony Kimmings a Rebecca Manley o nofel Liz Jensen. Chwaraeodd therapydd, ymhell o Nessa, mewn cyfres a ffilmiwyd yn gyfan gwbl yng Nghymru.[[cite:f11a-nation-rapture]] O gapteiniaid llongau Cei Newydd i lwyfannau Porthcawl a sgriniau’r byd, mae hanes Ruth Jones wedi aros yn hanes Cymreig, wedi’i adrodd gan fenyw sy’n falch o ddangos ei gwlad.[[cite:f11a-wdytya-ruth,f11a-sbn-porthcawl]]",
    ],
)

ADD["town:town-borth"] = dict(
    en=[
        "## Borth in 1849",
        "The bell on Maen y Clochydd looks out over the drowned land, and behind it runs the village that grew up along the shore. When Samuel Lewis wrote in 1849, Borth was a long, unbroken street of cottages on the road from Aberystwyth to Aberdyfi. Its people were fishermen and sailors of the coasting trade, with others who cut turf from the great bog behind the village and carried it to Aberystwyth to sell. Fine sands ran north from Borth for several miles to the mouth of the Dyfi. The village had no church of its own then, and every Sunday the vicar or his curate came to hold a service in the schoolhouse.[[cite:f11a-lewis-borth]]",
        "Borth lay in the great parish of Llanfihangel Genau’r Glyn, which had 3,838 people and was watered by the Leri, the Ceulan, the Maesmawr, the Llyfnant and the Dyfi. Most of the parish was hilly, but the flat land near the coast had flooded from time to time, until the Leri was given an embankment.[[cite:f11a-lewis-borth]]",
        "## Castell Gwallter",
        "The parish had a second name, Llanfihangel Castell Gwallter, from a fort on a high hill near its church. Walter l’Espec, one of the Norman invaders who won lands in this part of Wales, raised a small castle there to guard what he held. In 1135 it was destroyed by Cadwaladr and Owain Gwynedd, the sons of Gruffudd ap Cynan, who took the castle of Aberystwyth in the same campaign. Lewis found its earthworks, a round camp on the summit, still almost whole.[[cite:f11a-lewis-borth]]",
        "Out at sea, Sarn Cynfelyn, also called Sarn Gwallog, ran from the coast for several miles to the south-west, partly dry and partly covered at low tide by only one or two fathoms, while the water close beside it was three to seven fathoms deep.[[cite:f11a-lewis-borth]] So the causeway that one telling makes the king’s road out of the flood reaches much further than the bank that shows at low water.",
        "## Taliesin’s Bed",
        "On the mountain of Pen Sarn Ddu, in the same parish, stands a monument that the people called Gwely Taliesin, Taliesin’s bed, and the parish was held to be the burial place of the great poet. Five stones are set to form an oblong chest. A sixth, more than six feet long and three and a half feet broad, once covered it and has been moved to one side. The chest stands in the middle of a ring of stones twenty-seven feet across, inside another ring of thirty-one feet. It was said that whoever slept in it for a night would wake either a poet or a fool. Lewis judged the stones to be far older than the poet himself.[[cite:f11a-lewis-borth]]",
        "## The Ships of the Dyfi",
        "North of Borth the river Dyfi divides Cardiganshire from Merioneth, and it was also the boundary between North and South Wales, while the Llyfnant, rising on Pumlumon, parted the parish from Montgomeryshire. The trade of the river was the shipping of lead ore and oak bark, and the bringing in of timber, coal and limestone. At the village of Carreg, at the mouth of the Dyfi, vessels of nearly 300 tons could come up to the wharfs. Lead was mined in the parish, and a little flannel was woven.[[cite:f11a-lewis-borth]]",
        "So the village of turf-cutters and fishermen stood where many worlds met: the bog of Cors Fochno at its back, the sea and the sunken forest at its feet, a poet’s bed on the hill above, and at the river’s mouth the old border of North and South. It is the same coast, and the same life of the shore and the bog, that the museum in the old railway station keeps alive today.[[cite:f11a-lewis-borth,g06-borthmuseum]]",
    ],
    cy=[
        "## Y Borth yn 1849",
        "Mae’r gloch ar Faen y Clochydd yn edrych allan dros y tir a foddwyd, a thu ôl iddi rhed y pentref a dyfodd ar hyd y lan. Pan ysgrifennodd Samuel Lewis yn 1849, stryd hir, ddi-dor o fythynnod oedd y Borth ar y ffordd o Aberystwyth i Aberdyfi. Pysgotwyr a morwyr masnach y glannau oedd ei phobl, gydag eraill a dorrai fawn o’r gors fawr y tu ôl i’r pentref a’i gludo i Aberystwyth i’w werthu. Ymestynnai tywod braf tua’r gogledd o’r Borth am filltiroedd at aber y Ddyfi. Nid oedd gan y pentref eglwys ei hun bryd hynny, a phob Sul deuai’r ficer neu ei gurad i gynnal gwasanaeth yn yr ysgoldy.[[cite:f11a-lewis-borth]]",
        "Roedd y Borth ym mhlwyf mawr Llanfihangel Genau’r Glyn, a oedd â 3,838 o bobl ac a ddyfrhawyd gan y Leri, y Ceulan, y Maesmawr, y Llyfnant a’r Ddyfi. Bryniog oedd y rhan fwyaf o’r plwyf, ond gorlifai’r tir gwastad ger yr arfordir o bryd i’w gilydd, nes codi clawdd ar y Leri.[[cite:f11a-lewis-borth]]",
        "## Castell Gwallter",
        "Roedd gan y plwyf ail enw, Llanfihangel Castell Gwallter, o gaer ar fryn uchel ger ei eglwys. Cododd Walter l’Espec, un o’r goresgynwyr Normanaidd a enillodd diroedd yn y rhan hon o Gymru, gastell bychan yno i warchod yr hyn a feddai. Yn 1135 fe’i dinistriwyd gan Gadwaladr ac Owain Gwynedd, meibion Gruffudd ap Cynan, a gipiodd gastell Aberystwyth yn yr un ymgyrch. Cafodd Lewis ei wrthgloddiau, gwersyll crwn ar y copa, bron yn gyfan o hyd.[[cite:f11a-lewis-borth]]",
        "Allan ar y môr, rhedai Sarn Cynfelyn, a elwir hefyd Sarn Gwallog, o’r arfordir am filltiroedd tua’r de-orllewin, yn rhannol sych ac yn rhannol dan ddim ond un neu ddwy wrhyd o ddŵr ar drai, tra bo’r dŵr yn union wrth ei hochr yn dair i saith gwrhyd o ddyfnder.[[cite:f11a-lewis-borth]] Felly mae’r sarn sydd mewn un fersiwn yn ffordd y brenin allan o’r llif yn ymestyn ymhellach o lawer na’r banc a welir ar drai.",
        "## Gwely Taliesin",
        "Ar fynydd Pen Sarn Ddu, yn yr un plwyf, saif heneb a alwai’r bobl yn Wely Taliesin, a chredid mai’r plwyf oedd man claddu’r bardd mawr. Gosodwyd pum carreg i ffurfio cist hirgul. Gorchuddiai chweched garreg, dros chwe throedfedd o hyd a thair troedfedd a hanner o led, hi unwaith, ac fe’i symudwyd i un ochr. Saif y gist yng nghanol cylch o gerrig saith troedfedd ar hugain ar draws, y tu mewn i gylch arall o un droedfedd ar ddeg ar hugain. Dywedid y byddai pwy bynnag a gysgai ynddi am noson yn deffro naill ai’n fardd neu’n ffŵl. Barnai Lewis fod y cerrig yn llawer hŷn na’r bardd ei hun.[[cite:f11a-lewis-borth]]",
        "## Llongau’r Ddyfi",
        "I’r gogledd o’r Borth mae afon Dyfi yn rhannu Ceredigion a Meirionnydd, ac roedd hefyd yn ffin rhwng y Gogledd a’r De, tra bo’r Llyfnant, sy’n tarddu ar Bumlumon, yn gwahanu’r plwyf oddi wrth sir Drefaldwyn. Masnach yr afon oedd allforio mwyn plwm a rhisgl derw, a dod â choed, glo a chalchfaen i mewn. Ym mhentref Carreg, ar aber y Ddyfi, gallai llongau o bron 300 tunnell ddod at y glanfeydd. Cloddid plwm yn y plwyf, a gwehyddid ychydig o wlanen.[[cite:f11a-lewis-borth]]",
        "Felly safai pentref y torwyr mawn a’r pysgotwyr lle cyfarfyddai sawl byd: cors Fochno y tu ôl iddo, y môr a’r goedwig suddedig wrth ei draed, gwely bardd ar y bryn uwchben, ac yn aber yr afon hen ffin y Gogledd a’r De. Dyma’r un arfordir, a’r un bywyd y glannau a’r gors, y mae’r amgueddfa yn yr hen orsaf reilffordd yn ei gadw’n fyw heddiw.[[cite:f11a-lewis-borth,g06-borthmuseum]]",
    ],
)

ADD["person:elli"] = dict(
    en=[
        "## The Three Disciples",
        "Llancarfan was the school where Elli grew up, and from it Cadog sent him on his first great errand. The Life of Cadog names three faithful disciples, Finnian, Gnavan and Elli, whom Cadog sent to his own father, Gwynllyw, to bring him to the life of faith. Their mission succeeded.[[cite:f11a-lbs-elli]] It was a mark of trust that the young man from the islands of Grimbul should be sent with Cadog’s closest followers to the king of Gwynllŵg himself.",
        "## The White Court",
        "The records kept at Llancarfan tell where Elli lived. The cartulary written at the end of the Life of Cadog says that he dwelt at the White Court, probably Whitton, about a mile north-east of Llancarfan church. Another entry records that Elli founded ‘a church and houses in the name of the Lord’, a monastic church, and gave it, in Cadog’s lifetime, to the community of Cadog at Llancarfan, together with three nights’ food-rent, the gwestfa, to be paid in summer and in winter. Which of his churches this was, the record does not say.[[cite:f11a-lbs-elli]]",
        "In the Life itself the saint’s name is written both as Elli and in Latin as Ellinus, and it is the early form Elli, found in the 1200s, that lives on today in the name of Llanelli.[[cite:f11a-lbs-elli]]",
        "## Two Feasts in January",
        "The old calendars of Wales keep Elli’s day on 23 January: the calendars of the Iolo Manuscripts, Hafod MS 8 and Peniarth MS 219, the Welsh Prymers of 1618 and 1633, and the prayer book Allwydd Paradwys. The Cornish antiquary Nicholas Roscarrock wrote simply, ‘S. Elly, January 23, scolar of S. Cadoc.’ Cadog’s own feast falls the next day, on 24 January, and in Brecknockshire the parishes of Llanelly and Llangattock lie side by side, so that master and pupil are remembered next to each other on the map and in the year. The antiquary Browne Willis gave 23 January as the feast at both the Brecknockshire parishes, but 17 January at Llanelli in Carmarthenshire.[[cite:f11a-lbs-elli]]",
        "The people of the parishes kept the saint’s day in their own ways. The wake at Llanelly in Brecknockshire was held on the Sunday before 12 August, and it was given up about 1850. When the antiquary Richard Fenton visited Llanelli in Carmarthenshire in 1810, he found the people keeping their feast at Candlemas, and the man who told him had seen seven parishes meet there for the saint’s festival in January.[[cite:f11a-lbs-elli]]",
        "## Ffynnon Elli",
        "Llanelli had its saint’s well as well as his church. It stood in a field called Cae Ffynnon Elli, the field of Elli’s well, and the field gave its name to Waun Elli Place, at the lower end of the New Road. The older people of the town praised its water, and in the 1500s and 1600s the wells of Elli were held to have the power to heal.[[cite:f11a-lbs-elli]]",
        "## The Two Towns of Elli",
        "By 1849 both places that bear Elli’s name had become towns of industry. Llanelly in Brecknockshire, on the Usk and the wooded vale of the Clydach, had nearly 10,000 people in 1847, and its Clydach ironworks gave work to more than a thousand. Above the works the Clydach still ran through its deep, wooded vale, and at Pwll Cwn the river fell thirty feet into a pool ringed by rocks and old yew trees. Llanelli in Carmarthenshire, a seaport and market town on the Burry, had 11,155, and in its church there were four services every Sunday, two in Cymraeg and two in English.[[cite:f11a-lewis-llanelly]] So the name of a boy brought home by Cadog and taught at Llancarfan came to be carried by two busy towns, and is spoken every day by thousands who live there.",
    ],
    cy=[
        "## Y tri disgybl",
        "Llancarfan oedd yr ysgol lle tyfodd Elli, ac oddi yno yr anfonodd Cadog ef ar ei neges fawr gyntaf. Mae Buchedd Cadog yn enwi tri disgybl ffyddlon, Ffinian, Gnafan ac Elli, a anfonodd Cadog at ei dad ei hun, Gwynllyw, i’w ddwyn at fywyd y ffydd. Llwyddodd eu cenhadaeth.[[cite:f11a-lbs-elli]] Roedd yn arwydd o ymddiriedaeth fod y llanc o ynysoedd Grimbul yn cael ei anfon gyda dilynwyr ffyddlonaf Cadog at frenin Gwynllŵg ei hun.",
        "## Y Llys Gwyn",
        "Mae’r cofnodion a gedwid yn Llancarfan yn dweud ble roedd Elli’n byw. Dywed y siartwlari a ysgrifennwyd ar ddiwedd Buchedd Cadog ei fod yn trigo yn y Llys Gwyn, Whitton mae’n debyg, tua milltir i’r gogledd-ddwyrain o eglwys Llancarfan. Mae cofnod arall yn dweud i Elli sefydlu ‘eglwys a thai yn enw’r Arglwydd’, eglwys fynachaidd, a’i rhoi, yn ystod oes Cadog, i gymuned Cadog yn Llancarfan, ynghyd â gwestfa tair noson, i’w thalu yn yr haf ac yn y gaeaf. Pa un o’i eglwysi oedd hon, nid yw’r cofnod yn dweud.[[cite:f11a-lbs-elli]]",
        "Yn y Fuchedd ei hun ysgrifennir enw’r sant fel Elli ac yn Lladin fel Ellinus, a’r ffurf gynnar Elli, a geir yn yr 1200au, sy’n byw heddiw yn yr enw Llanelli.[[cite:f11a-lbs-elli]]",
        "## Dwy ŵyl yn Ionawr",
        "Mae hen galendrau Cymru yn cadw dydd Elli ar 23 Ionawr: calendrau Llawysgrifau Iolo, Llawysgrif Hafod 8 a Pheniarth 219, Prymerau Cymraeg 1618 a 1633, a’r llyfr gweddi Allwydd Paradwys. Ysgrifennodd yr hynafiaethydd o Gernyw Nicholas Roscarrock yn syml, ‘S. Elly, January 23, scolar of S. Cadoc.’ Mae gŵyl Cadog ei hun y diwrnod wedyn, ar 24 Ionawr, ac ym Mrycheiniog mae plwyfi Llanelli a Llangatwg ochr yn ochr, fel bod yr athro a’r disgybl yn cael eu cofio wrth ymyl ei gilydd ar y map ac yn y flwyddyn. Rhoddodd yr hynafiaethydd Browne Willis 23 Ionawr fel yr ŵyl yn nau blwyf Brycheiniog, ond 17 Ionawr yn Llanelli yn sir Gaerfyrddin.[[cite:f11a-lbs-elli]]",
        "Cadwai pobl y plwyfi ddydd y sant yn eu ffordd eu hunain. Cynhelid gwylmabsant Llanelli ym Mrycheiniog ar y Sul cyn 12 Awst, a rhoddwyd y gorau iddi tua 1850. Pan ymwelodd yr hynafiaethydd Richard Fenton â Llanelli yn sir Gaerfyrddin yn 1810, cafodd y bobl yn cadw eu gŵyl ar Ŵyl Fair y Canhwyllau, ac roedd y gŵr a ddywedodd wrtho wedi gweld saith plwyf yn cwrdd yno ar ŵyl y sant yn Ionawr.[[cite:f11a-lbs-elli]]",
        "## Ffynnon Elli",
        "Roedd gan Lanelli ffynnon ei sant yn ogystal â’i eglwys. Safai mewn cae o’r enw Cae Ffynnon Elli, a rhoddodd y cae ei enw i Waun Elli Place, ym mhen isaf y Ffordd Newydd. Canmolai hen bobl y dref ei dŵr, ac yn yr 1500au a’r 1600au credid bod gan ffynhonnau Elli y gallu i iacháu.[[cite:f11a-lbs-elli]]",
        "## Dwy dref Elli",
        "Erbyn 1849 roedd y ddau le sy’n dwyn enw Elli wedi dod yn drefi diwydiant. Roedd gan Lanelli ym Mrycheiniog, ar afon Wysg a dyffryn coediog Clydach, bron 10,000 o bobl yn 1847, a rhoddai ei gwaith haearn yng Nghlydach waith i fwy na mil. Uwchlaw’r gwaith rhedai’r Clydach o hyd drwy ei dyffryn dwfn coediog, ac ym Mhwll Cwn disgynnai’r afon ddeg troedfedd ar hugain i bwll wedi’i amgylchynu gan greigiau a hen ywennod. Roedd gan Lanelli yn sir Gaerfyrddin, porthladd a thref farchnad ar afon Llwchwr, 11,155, ac yn ei heglwys roedd pedwar gwasanaeth bob Sul, dau yn Gymraeg a dau yn Saesneg.[[cite:f11a-lewis-llanelly]] Felly daeth enw bachgen a ddygwyd adref gan Gadog ac a ddysgwyd yn Llancarfan i gael ei gario gan ddwy dref brysur, ac mae miloedd sy’n byw yno yn ei ddweud bob dydd.",
    ],
)

ADD["town:town-pumsaint"] = dict(
    en=[
        "## Caer Gaio and the Red Town",
        "The stories of the five saints and of Gweno belong to a parish that remembered a greater past. Pumsaint lies in Caeo, which in some old writings is called Caer Gaio, a name that tells of a castle or fort. By tradition the Romans built a large town here, and because its houses were mostly of brick it was called Y Dref Goch yn Neheubarth, the Red Town in South Wales. When Samuel Lewis wrote in 1849, Roman bricks were still often dug up in the fields around, and near the top of a hill were the remains of a mill called Melin Milwyr, the soldiers’ mill.[[cite:f11a-lewis-cayo]]",
        "The parish was large, with 2,108 people, and the rivers Cothi and Twrch meet within it. Its church of St Cynwyl was a spacious building with a square embattled tower, so large that some thought a religious house had once stood beside it. There were once chapels of ease too, among them one at Pumsaint, but by 1849 nothing of them could be seen.[[cite:f11a-lewis-cayo]]",
        "## The Stone of Paulinus",
        "At a place called Pant-y-Polion there once stood two memorial stones, and they were moved to Dolaucothi to keep them safe. One bore a Latin inscription in verse: ‘Servator fidei, patriaeque semper amator, hic Paulinus jacet, cultor pientissimus aequi’. In English it reads: keeper of the faith and ever a lover of his country, here lies Paulinus, a most devoted follower of what is right. Its words were sent by Mr Saunders of Jesus College, Oxford, to Bishop Gibson and printed in the additions to Camden’s Britannia.[[cite:f11a-lewis-cayo]]",
        "Here, in a quiet valley long known for its Roman gold, a Briton of the age after Rome was praised not for his wealth but for his faith and his love of his country.",
        "## Gold Found Again",
        "The Ogofau puzzled the visitors of Lewis’s day. They found the old workings, and beside them the marks of a Roman water-course that led the water of the Cothi into the hill to wash the waste away from the ore. Yet the only ore they could see was iron pyrites, with great heaps of what seemed pure quartz, broken with care to the size of a common nut. The answer came from the men of the Geological Survey of Great Britain, who found a piece of free gold in the quartz of one of the lodes, and so proved that the Romans had worked the mines for gold. Their account was published in the first volume of the Memoirs of the Survey in 1846.[[cite:f11a-lewis-cayo]]",
        "The fields gave up gold as well. Two beautiful torques of gold were ploughed up on the Dolaucothi estate and kept in the cabinet of Mr Johnes. To one was fixed the figure of a serpent, finely worked, and to the other a dolphin.[[cite:f11a-lewis-cayo]]",
        "## The Inn by the Cothi",
        "Dolaucothi itself was then the home of John Johnes, an elegant mansion finely placed on the banks of the Cothi, from which it took its name. A little higher up the vale stood Bryn Nant. The Cothi was an excellent trout stream, and Pumsaint, with its inn, was the best fishing station in that part of Wales. Three fairs were held in the parish each year, on 30 May, 21 August and 6 October.[[cite:f11a-lewis-cayo]]",
        "So the anglers who came to the inn at Pumsaint in 1849 fished below the hill where the Romans had dug for gold, beside a house that kept their treasures and the stone of Paulinus. In time the same estate of Dolaucothi, with its mines, passed to the National Trust, which keeps the story of the gold for all who come.[[cite:f11a-lewis-cayo,lp-dolaucothi-coflein]]",
    ],
    cy=[
        "## Caer Gaio a’r Dref Goch",
        "Perthyn hanesion y pum sant a Gweno i blwyf a gofiai orffennol mwy. Saif Pumsaint yng Nghaeo, a elwir mewn rhai hen ysgrifau yn Gaer Gaio, enw sy’n sôn am gastell neu gaer. Yn ôl traddodiad cododd y Rhufeiniaid dref fawr yma, ac am fod ei thai o frics gan mwyaf fe’i galwyd Y Dref Goch yn Neheubarth. Pan ysgrifennodd Samuel Lewis yn 1849, ceid brics Rhufeinig yn aml yn y caeau o amgylch o hyd, a ger copa bryn roedd olion melin o’r enw Melin Milwyr.[[cite:f11a-lewis-cayo]]",
        "Roedd y plwyf yn fawr, â 2,108 o bobl, ac mae afonydd Cothi a Thwrch yn cyfarfod ynddo. Roedd ei eglwys, eglwys Sant Cynwyl, yn adeilad eang â thŵr sgwâr bylchog, mor fawr nes i rai dybio bod tŷ crefydd wedi sefyll wrth ei hochr unwaith. Bu capeli anwes hefyd, yn eu plith un ym Mhumsaint, ond erbyn 1849 nid oedd dim ohonynt i’w weld.[[cite:f11a-lewis-cayo]]",
        "## Carreg Paulinus",
        "Mewn lle o’r enw Pant-y-Polion safai dwy garreg goffa unwaith, a symudwyd hwy i Ddolaucothi i’w cadw’n ddiogel. Roedd ar un arysgrif Ladin ar fydr: ‘Servator fidei, patriaeque semper amator, hic Paulinus jacet, cultor pientissimus aequi’. Yn Gymraeg: ceidwad y ffydd a charwr ei wlad bob amser, yma y gorwedd Paulinus, dilynwr ffyddlonaf yr hyn sy’n iawn. Anfonwyd ei geiriau gan Mr Saunders o Goleg Iesu, Rhydychen, at yr Esgob Gibson a’u hargraffu yn yr ychwanegiadau at Britannia Camden.[[cite:f11a-lewis-cayo]]",
        "Yma, mewn cwm tawel a fu’n enwog ers tro am aur Rhufain, canmolwyd Brython o’r oes wedi Rhufain nid am ei gyfoeth ond am ei ffydd a’i gariad at ei wlad.",
        "## Cael aur eto",
        "Roedd yr Ogofau yn ddirgelwch i ymwelwyr oes Lewis. Caent yr hen weithfeydd, ac wrth eu hymyl olion ffos ddŵr Rufeinig a arweiniai ddŵr y Cothi i’r bryn i olchi’r gwastraff oddi ar y mwyn. Eto’r unig fwyn a welent oedd pyrit haearn, gyda thomenni mawr o’r hyn a ymddangosai’n gwarts pur, wedi’i dorri’n ofalus i faint cneuen gyffredin. Daeth yr ateb gan ddynion Arolwg Daearegol Prydain, a gafodd ddarn o aur rhydd yng nghwarts un o’r gwythiennau, a phrofi felly mai am aur y gweithiodd y Rhufeiniaid y mwynfeydd. Cyhoeddwyd eu hadroddiad yng nghyfrol gyntaf Cofnodion yr Arolwg yn 1846.[[cite:f11a-lewis-cayo]]",
        "Rhoddodd y caeau aur hefyd. Aradrwyd dwy dorch aur hardd ar ystad Dolaucothi a’u cadw yng nghabinet Mr Johnes. Ar un roedd ffigur sarff, wedi’i weithio’n gain, ac ar y llall ddolffin.[[cite:f11a-lewis-cayo]]",
        "## Y dafarn ar lan y Cothi",
        "Dolaucothi ei hun oedd cartref John Johnes bryd hynny, plasty cain mewn lle braf ar lan y Cothi, y cafodd ei enw ohoni. Ychydig yn uwch i fyny’r cwm safai Bryn Nant. Roedd y Cothi yn nant brithyll ragorol, a Phumsaint, â’i dafarn, oedd y man pysgota gorau yn y rhan honno o Gymru. Cynhelid tair ffair yn y plwyf bob blwyddyn, ar 30 Mai, 21 Awst a 6 Hydref.[[cite:f11a-lewis-cayo]]",
        "Felly pysgotai’r genweirwyr a ddeuai i’r dafarn ym Mhumsaint yn 1849 islaw’r bryn lle bu’r Rhufeiniaid yn cloddio am aur, wrth ymyl tŷ a gadwai eu trysorau a charreg Paulinus. Ymhen amser aeth yr un ystad, Dolaucothi, â’i mwynfeydd, i’r Ymddiriedolaeth Genedlaethol, sy’n cadw hanes yr aur i bawb a ddaw.[[cite:f11a-lewis-cayo,lp-dolaucothi-coflein]]",
    ],
)

ADD["town:town-pontrhydfendigaid"] = dict(
    en=[
        "## The Village on the Teifi",
        "The village had long lived in the shadow of the abbey. When Samuel Lewis wrote in 1849, Pontrhydfendigaid stood just beyond the bounds of the chapelry of Strata Florida, on the bank of the Teifi, and it was already celebrated as a fishing station. The chapelry had 819 people and covered about 18,000 acres, a seventh of it ploughed, some 300 acres of wood, oak, birch and fir, and the rest pasture and waste, most of it mountain. A lead mine had lately been opened and gave work to a few hands.[[cite:f11a-lewis-caron]]",
        "The chapel of St Mary, built in 1815, was a small, plain building, fifty-four feet long inside and twenty-one wide, with 400 seats. Beside the abbey ruins stood a mansion that John Stedman had built after the abbey was closed, and which had passed by marriage to the Powell family; by Lewis’s time a farmer lived in it.[[cite:f11a-lewis-caron]]",
        "## The Lakes Where the Teifi Rises",
        "Above the village the land climbs to the wild moors where the river begins. Near the top of the chain of hills that parts Cardiganshire from Brecknockshire, in the middle of a lonely tract of moorland, lies a cluster of six lakes, and the chief of them is Llyn Teifi, where the Teifi has its source. In the vale of the Tywi, on the far side of the chapelry, Lewis found the scenery very grand.[[cite:f11a-lewis-caron]] From those lakes the river runs down past the abbey and under the bridge of the village on its long road to Cardigan, and it was the fishing of the Teifi that made Pontrhydfendigaid so well known among anglers.[[cite:f11a-lewis-caron]]",
        "## The Lord Rhys and Gutun Owain",
        "The abbey’s founding gift was guarded with care. Its lands were confirmed by Henry II, and by the sons of the Lord Rhys in the presence of their army in the church of Rhaeadr. Rhys himself died in 1197 and was buried at St Davids, but many rulers and nobles of Wales were buried at Strata Florida before and after him.[[cite:f11a-lewis-caron,td2611l-dwb-rhys]][[cite:f11a-lewis-caron]]",
        "The abbey was a home for learned men through the ages that followed. Among them was Gutun Owain, poet, herald and historian of the 1400s, who made it his chief dwelling and probably wrote some of his greatest works there. Records of Wales were kept in the abbey, as they were at Conwy, and among them was the chronicle of the princes of Wales, carried on in the two houses until 1270.[[cite:f11a-lewis-caron]]",
        "## What the Ground Gave Back",
        "In 1849 the abbey stood among barren hills on three sides, looking out over the vale of the Teifi. What remained was a gateway arch of Norman work, unlike any other of its style and of great beauty, and part of the north transept, still lofty. Over the years carved freestone, glazed tiles and painted glass had been dug up, and in the half-century before Lewis wrote two seals were found in the grounds, one round, about the size of a crown piece, with the arms of the abbey, and one oval, showing the Virgin and Child.[[cite:f11a-lewis-caron]]",
        "The old cemetery was enclosed by a rough stone wall and was said to cover 120 acres. Leaden coffins had often been dug up there, and Leland counted thirty-nine yew trees in it, though others counted twenty-four; under one of them, people said, lay Dafydd ap Gwilym.[[cite:f11a-lewis-caron]] So the village on the Teifi grew up beside a place where princes, poets and chroniclers rested, and it was fitting that Sir David James, who gave so much to it, should come to rest there too.[[cite:g06-dwb-djjames]]",
    ],
    cy=[
        "## Y pentref ar y Teifi",
        "Rhoddwyd Syr David James i orffwys yn y fynwent wrth ymyl yr abaty, ac roedd y pentref a garai mor fawr wedi byw yn ei gysgod ers amser maith. Pan ysgrifennodd Samuel Lewis yn 1849, safai Pontrhydfendigaid ychydig y tu hwnt i ffiniau capelaeth Ystrad Fflur, ar lan y Teifi, ac roedd eisoes yn enwog fel man pysgota. Roedd gan y gapelaeth 819 o bobl ac ymestynnai dros tua 18,000 erw, a seithfed ran ohoni dan yr aradr, tua 300 erw o goed, derw, bedw a ffynidwydd, a’r gweddill yn borfa a thir diffaith, mynydd gan mwyaf. Roedd mwynglawdd plwm newydd ei agor ac yn rhoi gwaith i ychydig ddwylo.[[cite:f11a-lewis-caron]]",
        "Roedd capel y Santes Fair, a godwyd yn 1815, yn adeilad bach plaen, pedair troedfedd ar ddeg a deugain o hyd y tu mewn ac un ar hugain o led, â 400 o seddau. Wrth ymyl adfeilion yr abaty safai plasty a gododd John Stedman wedi cau’r abaty, ac a aeth drwy briodas i deulu Powell; erbyn oes Lewis ffermwr oedd yn byw ynddo.[[cite:f11a-lewis-caron]]",
        "## Y llynnoedd lle mae’r Teifi’n tarddu",
        "Uwchlaw’r pentref mae’r tir yn dringo i’r rhosydd gwyllt lle mae’r afon yn dechrau. Ger copa’r gadwyn o fryniau sy’n gwahanu Ceredigion a Brycheiniog, yng nghanol rhostir unig, mae clwstwr o chwe llyn, a’r pennaf ohonynt yw Llyn Teifi, lle mae’r Teifi’n tarddu. Yng nghwm Tywi, ar ochr draw’r gapelaeth, cafodd Lewis olygfeydd mawreddog iawn.[[cite:f11a-lewis-caron]] O’r llynnoedd hynny rhed yr afon i lawr heibio i’r abaty ac o dan bont y pentref ar ei ffordd hir i Aberteifi, a physgota’r Teifi a wnaeth Bontrhydfendigaid mor adnabyddus ymhlith genweirwyr.[[cite:f11a-lewis-caron]]",
        "## Yr Arglwydd Rhys a Gutun Owain",
        "Gwarchodwyd rhodd sefydlu’r abaty yn ofalus. Cadarnhawyd ei diroedd gan Harri II, a chan feibion yr Arglwydd Rhys yng ngŵydd eu byddin yn eglwys Rhaeadr. Bu farw Rhys ei hun yn 1197 a’i gladdu yn Nhyddewi, ond claddwyd llawer o dywysogion a boneddigion Cymru yn Ystrad Fflur o’i flaen ac ar ei ôl.[[cite:f11a-lewis-caron,td2611l-dwb-rhys]][[cite:f11a-lewis-caron]]",
        "Bu’r abaty’n gartref i wŷr dysgedig drwy’r oesoedd a ddilynodd. Yn eu plith roedd Gutun Owain, bardd, herodr a hanesydd o’r 1400au, a wnaeth ei brif gartref yno ac a ysgrifennodd rai o’i weithiau mwyaf yno, mae’n debyg. Cedwid cofnodion Cymru yn yr abaty, fel yng Nghonwy, ac yn eu plith roedd cronicl tywysogion Cymru, a barhawyd yn y ddau dŷ hyd 1270.[[cite:f11a-lewis-caron]]",
        "## Yr hyn a roddodd y ddaear yn ôl",
        "Yn 1849 safai’r abaty ymhlith bryniau moel ar dair ochr, yn edrych allan dros ddyffryn Teifi. Yr hyn oedd ar ôl oedd bwa porth o waith Normanaidd, yn wahanol i bob un arall o’r arddull ac yn hardd iawn, a rhan o’r transept gogleddol, yn uchel o hyd. Dros y blynyddoedd cloddiwyd cerrig nadd cerfiedig, teils gwydrog a gwydr lliw, ac yn yr hanner canrif cyn i Lewis ysgrifennu cafwyd dwy sêl yn y tir, un gron, tua maint coron, ag arfau’r abaty, ac un hirgrwn, yn dangos y Forwyn a’r Plentyn.[[cite:f11a-lewis-caron]]",
        "Amgaewyd yr hen fynwent gan wal gerrig arw, a dywedid ei bod yn 120 erw. Cloddiwyd eirch plwm yno’n aml, a chyfrifodd Leland naw ywen ar hugain ynddi, er i eraill gyfrif pedair ar hugain; o dan un ohonynt, meddai pobl, y gorwedd Dafydd ap Gwilym.[[cite:f11a-lewis-caron]] Felly tyfodd y pentref ar y Teifi wrth ymyl lle y gorffwysai tywysogion, beirdd a chroniclwyr, ac roedd yn addas i Syr David James, a roddodd gymaint iddo, ddod i orffwys yno hefyd.[[cite:g06-dwb-djjames]]",
    ],
)

ADD["town:town-penygroes"] = dict(
    en=[
        "## The Railway of 1828",
        "The slate and copper that Lewis saw in the parish needed a road to the sea, and the valley found one early. In 1828 the Nantlle Railway opened, a line drawn by horses, of three feet six inches gauge, with wheels flanged on both sides, to link the slate quarries of Nantlle with the quay at Caernarfon, some eight miles away. In the 1860s the Caernarvonshire Railway turned most of it into a standard-gauge line running south towards Afon Wen, and the old tramway was cut back to serve a new place for moving the slate onto the trains at Tal-y-sarn, until it closed in the 1960s. A bridge and two tunnels of the old route still survive between Dinas and Caernarfon.[[cite:t3d-festrail-nantlle]]",
        "## Dorothea",
        "The greatest of the quarries the railway served was Dorothea, at the head of the valley above Penygroes. It opened in 1829, and over the years smaller quarries grew together into one giant pit, which is flooded today. Work there came to an end in 1970, after some 140 years. Its Cornish beam engine, which pumped the water from the pit, was one of the last ever installed, and it is the youngest that survives in Britain. In July 2021 Dorothea became part of the Slate Landscape of Northwest Wales World Heritage Site.[[cite:g25-coflein-dorothea]]",
        "## The County School at Pen-y-groes",
        "The quarrymen of the valley wanted learning for their children, and the county school at Pen-y-groes, new in the late 1890s, gave it to them. One of its first pupils was the poet Robert Williams Parry, born at Tal-y-sarn in 1884, who came to the new school for one year after his time at the county school in Caernarfon, from 1896 to 1898, and then became a pupil-teacher.[[cite:f11a-dwb-rwp]]",
        "The valley had already taught him his craft. He began as a poet of the strict metres, and his teachers were two poets of Tal-y-sarn: Owen Edwards, known as Anant, a quarryman, and H. E. Jones, known as Hywel Cefni, who kept a shop. From the valley he went on to Aberystwyth and Bangor, taught at the county school at Llanberis, spent months in Brittany for his master’s degree of 1912 on the links between Cymraeg and Breton, and from 1922 until he retired in 1944 taught at the college in Bangor.[[cite:f11a-dwb-rwp]]",
        "A generation later came his younger cousin Thomas Parry, born on 4 August 1904 at Brynawel, Carmel, the eldest son of a quarryman and smallholder. From the infants’ school at Carmel he went to the elementary school at Penfforddelen, where his lifelong friend John Gwilym Jones, later the playwright, was also a pupil, and from there to the County School at Pen-y-groes. In 1922 he won an entrance scholarship to the University College at Bangor, and there he won the Crown at the Inter-college Eisteddfod in 1923, and both the Chair and the Crown in 1924.[[cite:f11a-dwb-tparry]]",
        "## Three Cousins of the Valley",
        "Thomas Parry, Robert Williams Parry and T. H. Parry-Williams were all grandsons of one man of Carmel, through his three marriages, and together they formed a notable trinity in the Welsh literature and scholarship of the twentieth century.[[cite:f11a-dwb-tparry]] Robert Williams Parry became one of the great poets of Cymraeg, and Thomas Parry rose to be Librarian of the National Library of Wales and a university principal.[[cite:pm-rwp-dwb,f11a-dwb-tparry]]",
        "So the school that taught them stands in a long line. From the county school where the quarrymen’s sons were taught to Ysgol Dyffryn Nantlle today, which teaches the young people of the valley, from eleven to nineteen years old, through the medium of Cymraeg, Penygroes has kept faith with the language that the poets of the valley gave so much to.[[cite:g25-mls-dyffrynnantlle,g25-gwynedd-census2021]]",
    ],
    cy=[
        "## Rheilffordd 1828",
        "Roedd angen ffordd i’r môr ar y llechi a’r copr a welodd Lewis yn y plwyf, a chafodd y dyffryn un yn gynnar. Yn 1828 agorwyd Rheilffordd Nantlle, lein a dynnid gan geffylau, o led tair troedfedd chwe modfedd, â fflans ar ddwy ochr yr olwynion, i gysylltu chwareli llechi Nantlle â’r cei yng Nghaernarfon, tua wyth milltir i ffwrdd. Yn yr 1860au trodd Rheilffordd Sir Gaernarfon y rhan fwyaf ohoni’n lein lled safonol yn rhedeg tua’r de at Afon Wen, a byrhawyd yr hen dramffordd i wasanaethu lle newydd i drosglwyddo’r llechi i’r trenau yn Nhal-y-sarn, hyd nes iddi gau yn yr 1960au. Mae pont a dau dwnnel o’r hen lwybr yn dal i oroesi rhwng Dinas a Chaernarfon.[[cite:t3d-festrail-nantlle]]",
        "## Dorothea",
        "Y fwyaf o’r chwareli a wasanaethai’r rheilffordd oedd Dorothea, ym mhen y dyffryn uwchlaw Penygroes. Agorodd yn 1829, a thros y blynyddoedd tyfodd chwareli llai at ei gilydd yn un pwll anferth, sydd dan ddŵr heddiw. Daeth y gwaith yno i ben yn 1970, wedi tua 140 o flynyddoedd. Roedd ei beiriant trawst Cernywaidd, a bwmpiai’r dŵr o’r pwll, yn un o’r rhai olaf erioed i’w gosod, a dyma’r ieuengaf sydd wedi goroesi ym Mhrydain. Ym mis Gorffennaf 2021 daeth Dorothea yn rhan o Safle Treftadaeth y Byd Tirwedd Llechi Gogledd-orllewin Cymru.[[cite:g25-coflein-dorothea]]",
        "## Yr Ysgol Sir ym Mhen-y-groes",
        "Roedd chwarelwyr y dyffryn am gael dysg i’w plant, a rhoddodd yr ysgol sir ym Mhen-y-groes, a oedd yn newydd ar ddiwedd yr 1890au, hynny iddynt. Un o’i disgyblion cyntaf oedd y bardd Robert Williams Parry, a aned yn Nhal-y-sarn yn 1884, a ddaeth i’r ysgol newydd am flwyddyn wedi ei gyfnod yn ysgol sir Caernarfon, o 1896 hyd 1898, ac a ddaeth wedyn yn ddisgybl-athro.[[cite:f11a-dwb-rwp]]",
        "Roedd y dyffryn eisoes wedi dysgu ei grefft iddo. Dechreuodd fel bardd y mesurau caeth, a’i athrawon oedd dau fardd o Dal-y-sarn: Owen Edwards, a adwaenid fel Anant, chwarelwr, a H. E. Jones, a adwaenid fel Hywel Cefni, a gadwai siop. O’r dyffryn aeth ymlaen i Aberystwyth a Bangor, bu’n dysgu yn ysgol sir Llanberis, treuliodd fisoedd yn Llydaw ar gyfer ei radd meistr yn 1912 ar y cysylltiadau rhwng y Gymraeg a’r Llydaweg, ac o 1922 hyd ei ymddeoliad yn 1944 bu’n dysgu yn y coleg ym Mangor.[[cite:f11a-dwb-rwp]]",
        "Genhedlaeth yn ddiweddarach daeth ei gefnder iau Thomas Parry, a aned ar 4 Awst 1904 ym Mrynawel, Carmel, mab hynaf chwarelwr a thyddynnwr. O ysgol fabanod Carmel aeth i ysgol elfennol Penfforddelen, lle’r oedd ei gyfaill oes John Gwilym Jones, y dramodydd wedyn, hefyd yn ddisgybl, ac oddi yno i’r Ysgol Sir ym Mhen-y-groes. Yn 1922 enillodd ysgoloriaeth fynediad i’r Coleg Prifysgol ym Mangor, ac yno enillodd y Goron yn yr Eisteddfod Ryng-golegol yn 1923, a’r Gadair a’r Goron yn 1924.[[cite:f11a-dwb-tparry]]",
        "## Tri chefnder y dyffryn",
        "Roedd Thomas Parry, Robert Williams Parry a T. H. Parry-Williams i gyd yn wyrion i un gŵr o Garmel, drwy ei dair priodas, a gyda’i gilydd ffurfient drindod nodedig yn llên ac ysgolheictod Cymraeg yr ugeinfed ganrif.[[cite:f11a-dwb-tparry]] Daeth Robert Williams Parry yn un o feirdd mawr y Gymraeg, a chododd Thomas Parry i fod yn Llyfrgellydd Llyfrgell Genedlaethol Cymru ac yn brifathro prifysgol.[[cite:pm-rwp-dwb,f11a-dwb-tparry]]",
        "Felly saif yr ysgol a’u dysgodd mewn llinach hir. O’r ysgol sir lle dysgid meibion y chwarelwyr i Ysgol Dyffryn Nantlle heddiw, sy’n dysgu pobl ifanc y dyffryn, o un ar ddeg i bedair ar bymtheg oed, drwy gyfrwng y Gymraeg, mae Penygroes wedi cadw’r ffydd â’r iaith y rhoddodd beirdd y dyffryn gymaint iddi.[[cite:g25-mls-dyffrynnantlle,g25-gwynedd-census2021]]",
    ],
)

ADD["town:town-amlwch"] = dict(
    en=[
        "## Fire and Sulphur on the Mountain",
        "The Druid pennies paid the men, and the work they paid for was hard and strange. When Samuel Lewis wrote in 1849, the copper ore of Parys was first broken into small lumps and then burnt slowly in long kilns, which held from four hundred to thirteen hundred tons at a time. Piled high and sealed with stones and clay, the ore smouldered for nine or ten months, and the sulphur driven out of it was led through flues into chambers, where it was gathered. It had once been made into rolls of brimstone and sent to London; by Lewis’s day it was used to make sulphuric acid.[[cite:f11a-lewis-amlwch]]",
        "Before 1784 the ore had been burnt in open kilns on top of the hill, and the fumes laid waste several hundred acres between the mountain and the sea. Once the fumes were caught in the chambers, that land came back to something like its old fertility.[[cite:f11a-lewis-amlwch]]",
        "## Copper From Water and Old Iron",
        "The mountain gave copper even in its water. The water of the mine, sharp with acid, carried copper in it, and it was raised into a long series of pits, one below another down the slope. Old iron was laid in the pits, and the copper fell out of the water to the bottom as a fine mud. Dried and smelted, a ton of this mud could give about twelve hundredweight of pure copper, softer and finer than the copper from ore. From the lowest pits came yellow ochre, which was dried and shipped for painters. So Amlwch imported old iron by the shipload to feed its pits.[[cite:f11a-lewis-amlwch]]",
        "## The Men on the Ropes",
        "Lewis left a picture of the great days at the end of the 1700s. Men stood on the edges of tremendous precipices drawing up the broken ore in baskets, while others hung on ropes half way down the sides of the pit, cutting footholds and then breaking away great masses of ore that fell with a roar to the bottom. In those years the Parys and Mona mines gave 30,000 tons of ore a year and employed 1,500 men.[[cite:f11a-lewis-amlwch]]",
        "Hard years followed. From 1800 to 1811 the Mona mine was worked at a loss, and the town fell into great distress, until in 1811 a new company took a lease of the Mona mine and brought in fresh money and skilled agents. After that the mines were worked underground, by shafts and levels, and one part of the Mona mine went down 600 feet below the foot of the hill. In 1829 the mines gave 16,400 tons of ore.[[cite:f11a-lewis-amlwch]]",
        "## Harbour, School and Borough",
        "Under the act of 1793 a pier was built in 1814 and a breakwater in 1822, with a lighthouse at the entrance, making the harbour one of the safest on the coast of North Wales. Ships of 300 tons could enter, and thirty or forty vessels carried out copper, ochre, salt and corn and brought in coal and old iron.[[cite:f11a-lewis-amlwch]]",
        "The town grew in mind as well as in trade. A literary and scientific institution held lectures every month, and working men could join it for two shillings a year. The National school, built in 1821 partly with money given by the miners, taught about 140 boys and 100 girls free of charge. Under the Reform Act of 1832 Amlwch became a parliamentary borough, sharing with Holyhead and Llangefni in the choice of the member for Beaumaris.[[cite:f11a-lewis-amlwch]] So the hamlet of fishermen had become, within a lifetime, a borough with its own harbour, schools and learned society, all built on the red rock of Parys, while the old well of Ffynnon Eleth was still remembered for its healing water.[[cite:f11a-lewis-amlwch]]",
    ],
    cy=[
        "## Tân a sylffwr ar y mynydd",
        "Talai ceiniogau’r Derwydd y dynion, ac roedd y gwaith y talent amdano yn galed ac yn rhyfedd. Pan ysgrifennodd Samuel Lewis yn 1849, torrid mwyn copr Parys yn gyntaf yn dalpiau bach ac yna’i losgi’n araf mewn odynau hir, a ddaliai o bedwar cant i dri chant ar ddeg o dunelli ar y tro. Wedi’i bentyrru’n uchel a’i selio â cherrig a chlai, mudlosgai’r mwyn am naw neu ddeg mis, ac arweinid y sylffwr a yrrid ohono drwy ffliwiau i siambrau, lle’i casglid. Fe’i gwnaed gynt yn rholiau o frwmstan a’u hanfon i Lundain; erbyn oes Lewis fe’i defnyddid i wneud asid sylffwrig.[[cite:f11a-lewis-amlwch]]",
        "Cyn 1784 llosgid y mwyn mewn odynau agored ar ben y mynydd, a difethodd y mygdarth rai cannoedd o erwau rhwng y mynydd a’r môr. Unwaith y daliwyd y mygdarth yn y siambrau, daeth y tir hwnnw’n ôl i rywbeth tebyg i’w hen ffrwythlondeb.[[cite:f11a-lewis-amlwch]]",
        "## Copr o ddŵr a hen haearn",
        "Rhoddai’r mynydd gopr hyd yn oed yn ei ddŵr. Cariai dŵr y mwynglawdd, yn siarp gan asid, gopr ynddo, a chodid ef i gyfres hir o byllau, un islaw’r llall i lawr y llethr. Gosodid hen haearn yn y pyllau, a syrthiai’r copr o’r dŵr i’r gwaelod fel llaid mân. Wedi’i sychu a’i doddi, gallai tunnell o’r llaid hwn roi tua deuddeg canpwys o gopr pur, meddalach a manach na chopr y mwyn. O’r pyllau isaf deuai ocr melyn, a sychid ac a anfonid at baentwyr. Felly mewnforiai Amlwch hen haearn wrth y llwyth i fwydo ei phyllau.[[cite:f11a-lewis-amlwch]]",
        "## Y dynion ar y rhaffau",
        "Gadawodd Lewis ddarlun o’r dyddiau mawr ar ddiwedd y 1700au. Safai dynion ar ymylon dibynnau dychrynllyd yn tynnu’r mwyn toredig i fyny mewn basgedi, tra hongiai eraill ar raffau hanner ffordd i lawr ochrau’r pwll, yn torri lle i’w traed ac yna’n torri talpiau mawr o fwyn a syrthiai â rhu i’r gwaelod. Yn y blynyddoedd hynny rhoddai mwynfeydd Parys a Mona 30,000 tunnell o fwyn y flwyddyn a chyflogi 1,500 o ddynion.[[cite:f11a-lewis-amlwch]]",
        "Dilynodd blynyddoedd caled. O 1800 hyd 1811 gweithid mwynglawdd Mona ar golled, ac aeth y dref i gyni mawr, nes i gwmni newydd gymryd prydles ar fwynglawdd Mona yn 1811 a dod ag arian newydd ac asiantau medrus. Wedi hynny gweithid y mwynfeydd dan ddaear, drwy siafftiau a lefelau, ac aeth un rhan o fwynglawdd Mona 600 troedfedd islaw troed y mynydd. Yn 1829 rhoddodd y mwynfeydd 16,400 tunnell o fwyn.[[cite:f11a-lewis-amlwch]]",
        "## Harbwr, ysgol a bwrdeistref",
        "Dan ddeddf 1793 codwyd pier yn 1814 a morglawdd yn 1822, gyda goleudy wrth y fynedfa, gan wneud yr harbwr yn un o’r diogelaf ar arfordir y Gogledd. Gallai llongau 300 tunnell ddod i mewn, a chludai deg ar hugain neu ddeugain o longau gopr, ocr, halen ac ŷd allan a dod â glo a hen haearn i mewn.[[cite:f11a-lewis-amlwch]]",
        "Tyfodd y dref mewn meddwl yn ogystal â mewn masnach. Cynhaliai sefydliad llenyddol a gwyddonol ddarlithoedd bob mis, a gallai gweithwyr ymuno ag ef am ddau swllt y flwyddyn. Dysgai’r ysgol Genedlaethol, a godwyd yn 1821 yn rhannol ag arian a roddodd y mwynwyr, tua 140 o fechgyn a 100 o ferched yn ddi-dâl. Dan Ddeddf Diwygio 1832 daeth Amlwch yn fwrdeistref seneddol, yn rhannu gyda Chaergybi a Llangefni yn y dewis o aelod Biwmares.[[cite:f11a-lewis-amlwch]] Felly roedd pentrefan y pysgotwyr wedi dod, o fewn un oes, yn fwrdeistref â’i harbwr, ei hysgolion a’i chymdeithas ddysgedig, i gyd wedi’u codi ar graig goch Parys, tra cofid hen ffynnon Ffynnon Eleth o hyd am ei dŵr iachusol.[[cite:f11a-lewis-amlwch]]",
    ],
)

ADD["town:town-goodwick"] = dict(
    en=[
        "## Stones Above the Pier",
        "Travellers bound for London in five hours stepped ashore beneath a hill that was old long before the railway came. Goodwick lies in the parish of Llanwnda, which had 1,045 people in 1841, a headland with a bold, steep shore. On the top of the hill above Goodwick pier, Samuel Lewis wrote, was a rocking stone of about five tons, so finely balanced that the lightest push would move it. A little beyond it were three cromlechs in a line; two had been overturned, but one still stood as it was built. Another cromlech stood on the ledge of rock just above the village, its capstone thirteen feet long, more than nine and a half feet wide and two feet thick.[[cite:f11a-lewis-llanwnda]]",
        "The parish was bounded on the north by the open sea and on the east by Fishguard Bay, its shore cut by small bays, with seven to twenty fathoms of water within half a mile of the coast. So many old stones lay about it that people took it for a favourite place of the Druids, and spots nearby kept names such as Llan Druidion and Ffynnon Druidion. Near Ffynnon Druidion five tools of flint were found, and in the vale below was a round earthwork marked by a single standing stone.[[cite:f11a-lewis-llanwnda]]",
        "## Garn Fawr and the Chain of Forts",
        "Westward the parish was guarded by a chain of strong forts, running from east to west along its whole length, and held to be the work of the Britons. The greatest was on the rock of Garn Fawr: a wide area enclosed by strong ramparts of stones laid without mortar on the easier sides, flanked by outcrops of the rock that stood out like bastions.[[cite:f11a-lewis-llanwnda]]",
        "The ground kept other memories. By tradition an ancient town called Tref Culhwch stood in the parish, and the old foundations on the farm where it was thought to lie still got in the way of the plough. West of it were the remains of several more cromlechs, the most perfect with a capstone fifteen feet long. In 1826, when a cairn near the sea was opened to widen a road, the men found a brass instrument about nine inches long, with a ring at one end and a flat triangle at the other, whose use no one could explain. Near Trefasser a mound within a moat was found to hold pieces of urns.[[cite:f11a-lewis-llanwnda]]",
        "## Asser and Gerald",
        "Two great scholars are tied to this parish. Trefasser was said to be the birthplace of Asser, the friend and biographer of Alfred the Great. And Giraldus Cambrensis, Gerald of Wales, who rode with Archbishop Baldwin round Wales preaching the crusade and is remembered for his books, was for a time the incumbent of Llanwnda.[[cite:f11a-lewis-llanwnda]] The parish church is dedicated to St Gwyndaf.[[cite:f11a-lewis-llanwnda]]",
        "## Pwllgwdig and the French Encampment",
        "The headland saw war more than once. About 1076, as Lewis gives it, Trahaearn ap Caradog, king of Gwynedd, led his forces into the south and met Rhys ab Owain, the reigning king of Deheubarth, at Pwllgwdig in this parish, and after a long and hard battle Rhys was defeated.[[cite:f11a-lewis-llanwnda]]",
        "Seven centuries later the invaders came by sea. When the French landed on this coast in 1797, the place where their soldiers made camp was remembered, and in Lewis’s time it was still called ‘The French Encampment’.[[cite:f11a-lewis-llanwnda]] So the hill above the harbour holds the whole story of Goodwick: the stones of the first farmers, the forts of the Britons, the scholars and kings of the Middle Ages, the French landing of 1797, and below them all the pier where the liners and the ferries came in.[[cite:f11a-lewis-llanwnda,g03-coflein-fg-breakwater]]",
    ],
    cy=[
        "## Cerrig uwchben y pier",
        "Camai teithwyr ar eu ffordd i Lundain mewn pum awr i’r lan islaw bryn a oedd yn hen ymhell cyn i’r rheilffordd ddod. Saif Wdig ym mhlwyf Llanwnda, a oedd â 1,045 o bobl yn 1841, penrhyn â glan serth, feiddgar. Ar ben y bryn uwchben pier Wdig, ysgrifennodd Samuel Lewis, roedd maen siglo tua phum tunnell, wedi’i gydbwyso mor gain nes y symudai dan y gwthiad lleiaf. Ychydig y tu hwnt iddo roedd tair cromlech mewn rhes; dymchwelwyd dwy, ond safai un o hyd fel y’i codwyd. Safai cromlech arall ar silff y graig ychydig uwchben y pentref, a’i maen clo yn dair troedfedd ar ddeg o hyd, dros naw troedfedd a hanner o led a dwy droedfedd o drwch.[[cite:f11a-lewis-llanwnda]]",
        "Ffiniai’r plwyf â’r môr agored ar y gogledd ac â Bae Abergwaun ar y dwyrain, a’i lan wedi’i thorri gan gilfachau bychain, â saith i ugain gwrhyd o ddŵr o fewn hanner milltir i’r lan. Roedd cynifer o hen gerrig o’i gwmpas nes i bobl ei dybio’n hoff le gan y Derwyddon, a chadwai mannau gerllaw enwau fel Llan Druidion a Ffynnon Druidion. Ger Ffynnon Druidion cafwyd pum offeryn callestr, ac yn y cwm islaw roedd gwrthglawdd crwn wedi’i nodi gan un maen hir.[[cite:f11a-lewis-llanwnda]]",
        "## Garn Fawr a’r gadwyn o gaerau",
        "Tua’r gorllewin gwarchodid y plwyf gan gadwyn o gaerau cryfion, yn rhedeg o’r dwyrain i’r gorllewin ar ei hyd, a dybid yn waith y Brythoniaid. Y fwyaf oedd ar graig Garn Fawr: darn eang wedi’i amgáu gan ragfuriau cryfion o gerrig a osodwyd heb forter ar yr ochrau hawsaf, â brigiadau’r graig yn sefyll allan fel bastiynau o’u boptu.[[cite:f11a-lewis-llanwnda]]",
        "Cadwai’r tir atgofion eraill. Yn ôl traddodiad safai hen dref o’r enw Tref Culhwch yn y plwyf, ac roedd yr hen sylfeini ar y fferm lle tybid ei bod yn dal i rwystro’r aradr. I’r gorllewin ohoni roedd gweddillion sawl cromlech arall, a’r berffeithiaf â maen clo pymtheg troedfedd o hyd. Yn 1826, pan agorwyd carnedd ger y môr i ledu ffordd, cafodd y dynion offeryn pres tua naw modfedd o hyd, â chylch ar un pen a thriongl gwastad ar y llall, na allai neb egluro’i ddiben. Ger Trefasser cafwyd bod tomen o fewn ffos yn dal darnau o yrnau.[[cite:f11a-lewis-llanwnda]]",
        "## Asser a Gerallt",
        "Mae dau ysgolhaig mawr ynghlwm wrth y plwyf hwn. Dywedid mai Trefasser oedd man geni Asser, cyfaill a chofiannydd Alffred Fawr. A bu Giraldus Cambrensis, Gerallt Gymro, a farchogodd gyda’r Archesgob Baldwin o amgylch Cymru yn pregethu’r groesgad ac a gofir am ei lyfrau, am gyfnod yn beriglor Llanwnda.[[cite:f11a-lewis-llanwnda]] Cysegrwyd eglwys y plwyf i Sant Gwyndaf.[[cite:f11a-lewis-llanwnda]]",
        "## Pwllgwdig a’r gwersyll Ffrengig",
        "Gwelodd y penrhyn ryfel fwy nag unwaith. Tua 1076, fel y rhydd Lewis ef, arweiniodd Trahaearn ap Caradog, brenin Gwynedd, ei luoedd i’r de a chyfarfod â Rhys ab Owain, brenin Deheubarth ar y pryd, ym Mhwllgwdig yn y plwyf hwn, ac wedi brwydr hir a chaled gorchfygwyd Rhys.[[cite:f11a-lewis-llanwnda]]",
        "Saith canrif yn ddiweddarach daeth y goresgynwyr dros y môr. Pan laniodd y Ffrancod ar yr arfordir hwn yn 1797, cofiwyd y lle y gwersyllodd eu milwyr, ac yn oes Lewis fe’i gelwid o hyd yn ‘The French Encampment’.[[cite:f11a-lewis-llanwnda]] Felly mae’r bryn uwchben yr harbwr yn dal holl hanes Wdig: cerrig y ffermwyr cyntaf, caerau’r Brythoniaid, ysgolheigion a brenhinoedd yr Oesoedd Canol, glaniad y Ffrancod yn 1797, ac islaw’r cyfan y pier lle deuai’r llongau mawr a’r fferïau i mewn.[[cite:f11a-lewis-llanwnda,g03-coflein-fg-breakwater]]",
    ],
)

ADD["person:ralph-steadman"] = dict(
    en=[
        "## First Steps in Print",
        "The boy who grew up below Gwrych Castle came to his craft slowly, and by hard work. In 1954 he finished his National Service and, at the same time, a correspondence course with the Percy V. Bradshaw Press Art School. Two years later, in 1956, his first cartoon was published, in the Manchester Evening Chronicle.[[cite:f11a-rs-bio]]",
        "In 1959 he went to East Ham Technical College, where he met his mentor, Leslie Richardson. His first drawing appeared in Punch in 1960, and in 1961, while studying at the London College of Printing, he wrote to the editor of Private Eye. Through the 1960s he illustrated books for children too, among them Fly Away Peter in 1964, and in 1967 he wrote and drew The Jelly Book and began his famous Alice in Wonderland.[[cite:f11a-rs-bio]]",
        "## The Kentucky Derby",
        "The year 1970 changed his life. He published Still Life with Raspberry, and he was sent to the Kentucky Derby for Scanlan’s Monthly, and there he met Hunter S. Thompson. Out of that meeting came their long partnership: Fear and Loathing in Las Vegas, serialised in Rolling Stone in 1971 and 1972, Fear and Loathing on the Campaign Trail ’72, The Curse of Lono in 1983 and Polo Is My Life in 1994.[[cite:f11a-rs-bio]]",
        "His work for Thompson made his name across America, and the Americans kept coming back to him. He made the artwork for the DVD box set of the television drama Breaking Bad, and at the end of 2018 he was drawing the poster art for the Broadway play Gary. In 2012 the film of his life, For No Good Reason, had its first showing at the Toronto Film Festival.[[cite:f11a-rs-bio]] In 1972 his Alice in Wonderland, begun five years before, won the Francis Williams award for illustration, a prize for the book that he had first started drawing as a young cartoonist in London.[[cite:f11a-rs-bio]]",
        "## Books of His Own",
        "He was never only an illustrator of other men’s words. He wrote and drew books of his own about great figures of the past: Sigmund Freud in 1979, and I, Leonardo in 1983. For children he made That’s My Dad in 1986, No Room to Swing a Cat in 1989 and Teddy! Where Are You? in 1994, and in 1998 came The Big I Am.[[cite:f11a-rs-bio]]",
        "From 1987 to 2000 he drew hundreds of pictures for the catalogues of Oddbins, the wine merchants, and the pictures were gathered into the books The Grapes of Ralph and Untrodden Grapes, which both won prizes, and Still Life with Bottle, about whisky.[[cite:f11a-rs-bio]]",
        "## Gulliver in Wales and the Lost Birds",
        "In 1995 his work came home to North Wales, the country of his boyhood, when he made the sets for a production of Gulliver’s Travels at Clwyd Theatr Cymru. In 2000 he designed the sets for a ballet of The Crucible at the Royal Opera House in London, so that within five years his drawings had filled two great stages.[[cite:f11a-rs-bio]]",
        "In later life he turned his ink to the birds of the world. With the film-maker and conservationist Ceri Levy he made Extinct Boids in 2012, pictures of birds that are gone forever. It was followed by Nextinction in 2015, with some 150 pictures of birds in danger of dying out, and by Critical Critters in 2017.[[cite:f11a-audubon-rs,f11a-rs-bio]] At nearly eighty he was still at work in his studio in Kent, watching the blackbirds and bullfinches from his kitchen window.[[cite:f11a-audubon-rs]] From the model-maker of Abergele Grammar School to the stages of Clwyd and the birds of the world, the splashes of his ink have carried something of the boy who grew up at the mouth of the Gele.[[cite:f11a-rs-bio]]",
    ],
    cy=[
        "## Camau cyntaf mewn print",
        "Daeth y bachgen a fagwyd islaw Castell Gwrych at ei grefft yn araf, a thrwy waith caled. Yn 1954 gorffennodd ei Wasanaeth Cenedlaethol ac, ar yr un pryd, gwrs gohebol gydag Ysgol Gelf y Wasg Percy V. Bradshaw. Ddwy flynedd yn ddiweddarach, yn 1956, cyhoeddwyd ei gartŵn cyntaf, yn y Manchester Evening Chronicle.[[cite:f11a-rs-bio]]",
        "Yn 1959 aeth i Goleg Technegol East Ham, lle cyfarfu â’i fentor, Leslie Richardson. Ymddangosodd ei lun cyntaf yn Punch yn 1960, ac yn 1961, wrth astudio yng Ngholeg Argraffu Llundain, ysgrifennodd at olygydd Private Eye. Drwy’r 1960au darluniodd lyfrau i blant hefyd, yn eu plith Fly Away Peter yn 1964, ac yn 1967 ysgrifennodd a darluniodd The Jelly Book a dechrau ar ei Alice in Wonderland enwog.[[cite:f11a-rs-bio]]",
        "## Y Kentucky Derby",
        "Newidiodd y flwyddyn 1970 ei fywyd. Cyhoeddodd Still Life with Raspberry, ac fe’i hanfonwyd i’r Kentucky Derby i Scanlan’s Monthly, ac yno cyfarfu â Hunter S. Thompson. O’r cyfarfod hwnnw daeth eu partneriaeth hir: Fear and Loathing in Las Vegas, a gyhoeddwyd fesul rhan yn Rolling Stone yn 1971 a 1972, Fear and Loathing on the Campaign Trail ’72, The Curse of Lono yn 1983 a Polo Is My Life yn 1994.[[cite:f11a-rs-bio]]",
        "Gwnaeth ei waith i Thompson ei enw ar draws America, a daliai’r Americanwyr i ddod yn ôl ato. Gwnaeth y gwaith celf ar gyfer bocs DVD y ddrama deledu Breaking Bad, ac ar ddiwedd 2018 roedd yn tynnu lluniau poster i’r ddrama Gary ar Broadway. Yn 2012 dangoswyd ffilm ei fywyd, For No Good Reason, am y tro cyntaf yng Ngŵyl Ffilmiau Toronto.[[cite:f11a-rs-bio]] Yn 1972 enillodd ei Alice in Wonderland, a ddechreuwyd bum mlynedd ynghynt, wobr Francis Williams am ddarlunio, gwobr i’r llyfr y dechreuodd ei dynnu yn gartwnydd ifanc yn Llundain.[[cite:f11a-rs-bio]]",
        "## Llyfrau ei hun",
        "Nid darlunydd geiriau dynion eraill yn unig ydoedd erioed. Ysgrifennodd a darluniodd lyfrau ei hun am ffigurau mawr y gorffennol: Sigmund Freud yn 1979, ac I, Leonardo yn 1983. I blant gwnaeth That’s My Dad yn 1986, No Room to Swing a Cat yn 1989 a Teddy! Where Are You? yn 1994, ac yn 1998 daeth The Big I Am.[[cite:f11a-rs-bio]]",
        "O 1987 hyd 2000 tynnodd gannoedd o luniau i gatalogau Oddbins, y masnachwyr gwin, a chasglwyd y lluniau yn y llyfrau The Grapes of Ralph ac Untrodden Grapes, a enillodd wobrau ill dau, a Still Life with Bottle, am wisgi.[[cite:f11a-rs-bio]]",
        "## Gulliver yng Nghymru a’r adar coll",
        "Yn 1995 daeth ei waith adref i’r Gogledd, gwlad ei blentyndod, pan wnaeth y setiau ar gyfer cynhyrchiad o Gulliver’s Travels yn Theatr Clwyd. Yn 2000 cynlluniodd y setiau ar gyfer bale The Crucible yn y Tŷ Opera Brenhinol yn Llundain, fel bod ei luniau o fewn pum mlynedd wedi llenwi dau lwyfan mawr.[[cite:f11a-rs-bio]]",
        "Yn ddiweddarach yn ei fywyd trodd ei inc at adar y byd. Gyda’r gwneuthurwr ffilmiau a’r cadwraethwr Ceri Levy gwnaeth Extinct Boids yn 2012, lluniau o adar sydd wedi mynd am byth. Fe’i dilynwyd gan Nextinction yn 2015, â rhyw 150 o luniau o adar mewn perygl o ddiflannu, a chan Critical Critters yn 2017.[[cite:f11a-audubon-rs,f11a-rs-bio]] Yn agos at bedwar ugain oed roedd wrth ei waith o hyd yn ei stiwdio yng Nghaint, yn gwylio’r mwyalchod a choch y berllan o ffenestr ei gegin.[[cite:f11a-audubon-rs]] O wneuthurwr modelau Ysgol Ramadeg Abergele i lwyfannau Clwyd ac adar y byd, mae sblasiadau ei inc wedi cario rhywbeth o’r bachgen a fagwyd yn aber y Gele.[[cite:f11a-rs-bio]]",
    ],
)

ADD["town:town-cemaes"] = dict(
    en=[
        "## Two Halves of One Parish",
        "Beyond the terns of Cemlyn and the high field of the name lay a parish that lived by the land and by the rock beneath it. When Samuel Lewis wrote in 1849, Llanbadrig had 1,295 people (from the census of 1841) and lay five miles west-north-west of Amlwch, on the shore of the Irish Sea. The parish was about six miles long and was divided into two unequal parts, Llanbadrig-Clegyrog and Llanbadrig-Cemaes. Its lands were enclosed and well farmed, and the soil was good.[[cite:f11a-lewis-llanbadrig]]",
        "The parish took its name from its church, and in Lewis’s day there were two views of its founder. Mr Rowlands held that St Patrick, sent by Pope Celestine to preach to the Irish, was held up for a time in Anglesey on his way and founded here, in the year 440, the first Christian church built in the district. A more recent writer gave it instead to Padrig, son of Alfryd ap Gronwy.[[cite:f11a-lewis-llanbadrig]]",
        "## Marble, Ochre and White Clay",
        "Under the fields lay a wealth of stone. The great band of limestone that runs from Flintshire through Denbighshire and on beneath the bay of Beaumaris comes to its end here, at the Middle Mouse, the little island about a mile offshore that is also called Ynys Badrig, from the old belief that St Patrick sailed from it for Ireland. In the parish were strong veins of ochre of many colours and a very fine white clay, and some copper ore had been found, though not enough to start a mine.[[cite:f11a-lewis-llanbadrig]]",
        "At Cemaes itself were found grey marble with blue veins and with white veins, and the hard old rock called serpentine. Even the church had its share: its few acres of land had been let on a mining lease of twenty-one years, under which many tons of ochre had been raised, and an eighth of the value was paid to the parish.[[cite:f11a-lewis-llanbadrig]]",
        "## The Creek of Cemaes",
        "The stone needed a way to the sea, and Cemaes gave it one. The little creek of Cemaes made it easy to land coal and other goods, and it was of great value for shipping the marble and the other minerals of the neighbouring parish of Llanfechell.[[cite:f11a-lewis-llanbadrig]] So the bay below the village, today a quiet harbour, was then a working creek where the small ships of the coast came in with coal and went out heavy with stone.",
        "## A Church in the Spray",
        "Lewis saw the old church of St Padrig as the sea saw it. It stood on the shore, so close to the water that in northerly or north-westerly gales the waves broke over it with such force that the service was sometimes stopped, and at such times the church could be reached only with difficulty.[[cite:f11a-lewis-llanbadrig]] To Lewis it seemed a church awkwardly placed, out on the shore, yet it stood on the very cliff that the old accounts tied to the saint himself.[[cite:f11a-lewis-llanbadrig,t3d-lbs-padrig]]",
        "The chapels were as strong as the church. There were two places of worship each for the Calvinistic Methodists, the Independents and the Baptists, and every one of them held a Sunday school; a British school had also been built. Learning had come early: in 1723 Richard Gwynne founded a school at Llanfechell for the poor children of Llanbadrig, and he also left money that was given out as cloth to the poor at Christmas. In 1657 Owen Williams had left a gift for bread for the poor on Sundays.[[cite:f11a-lewis-llanbadrig]]",
        "So the most northerly parish in Wales was a place of saints and of stone: the island from which Patrick was said to have sailed, the marble and ochre of its rocks, the creek that shipped them, and the church on the cliff that braved the northern sea.[[cite:f11a-lewis-llanbadrig,g25-cemaes-heritage]]",
    ],
    cy=[
        "## Dau hanner un plwyf",
        "Y tu hwnt i fôr-wenoliaid Cemlyn a’r maes uchel yn yr enw gorweddai plwyf a fyw wrth y tir a’r graig oddi tano. Pan ysgrifennodd Samuel Lewis yn 1849, roedd gan Lanbadrig 1,295 o bobl (yn ôl cyfrifiad 1841), a gorweddai bum milltir i’r gorllewin-gogledd-orllewin o Amlwch, ar lan Môr Iwerddon. Roedd y plwyf tua chwe milltir o hyd ac fe’i rhennid yn ddwy ran anghyfartal, Llanbadrig-Clegyrog a Llanbadrig-Cemaes. Roedd ei diroedd wedi’u cau a’u ffermio’n dda, a’r pridd yn dda.[[cite:f11a-lewis-llanbadrig]]",
        "Cafodd y plwyf ei enw o’i eglwys, ac yn oes Lewis roedd dwy farn am ei sylfaenydd. Daliai Mr Rowlands fod Sant Padrig, a anfonwyd gan y Pab Celestine i bregethu i’r Gwyddelod, wedi’i ddal am gyfnod ym Môn ar ei ffordd ac wedi sefydlu yma, yn y flwyddyn 440, yr eglwys Gristnogol gyntaf a godwyd yn yr ardal. Rhoddai awdur diweddarach hi yn hytrach i Badrig fab Alfryd ap Gronwy.[[cite:f11a-lewis-llanbadrig]]",
        "## Marmor, ocr a chlai gwyn",
        "O dan y caeau gorweddai cyfoeth o gerrig. Daw’r band mawr o galchfaen sy’n rhedeg o sir y Fflint drwy sir Ddinbych ac ymlaen dan fae Biwmares i ben yma, wrth Ynys Badrig, yr ynys fechan tua milltir o’r lan, a enwyd felly o’r hen gred i Badrig hwylio ohoni i Iwerddon. Yn y plwyf roedd gwythiennau cryfion o ocr o bob lliw a chlai gwyn main iawn, a chafwyd peth mwyn copr, er nad digon i agor mwynglawdd.[[cite:f11a-lewis-llanbadrig]]",
        "Yng Nghemaes ei hun ceid marmor llwyd â gwythiennau gleision ac â gwythiennau gwynion, a’r hen graig galed a elwir serpentin. Cafodd hyd yn oed yr eglwys ei chyfran: gosodwyd ei hychydig erwau o dir ar brydles fwyngloddio un mlynedd ar hugain, a than honno codwyd tunelli lawer o ocr, a thalwyd wythfed ran o’r gwerth i’r plwyf.[[cite:f11a-lewis-llanbadrig]]",
        "## Cilfach Cemaes",
        "Roedd angen ffordd i’r môr ar y cerrig, a rhoddodd Cemaes un iddynt. Gwnâi cilfach fechan Cemaes hi’n hawdd glanio glo a nwyddau eraill, ac roedd o werth mawr i allforio marmor a mwynau eraill plwyf cyfagos Llanfechell.[[cite:f11a-lewis-llanbadrig]] Felly roedd y bae islaw’r pentref, harbwr tawel heddiw, yn gilfach waith bryd hynny, lle deuai llongau bach y glannau i mewn â glo ac allan yn drwm gan gerrig.",
        "## Eglwys yn yr ewyn",
        "Gwelodd Lewis hen eglwys Sant Padrig fel y’i gwelai’r môr. Safai ar y lan, mor agos at y dŵr nes y torrai’r tonnau drosti mewn stormydd o’r gogledd neu’r gogledd-orllewin mor ffyrnig nes atal y gwasanaeth weithiau, a phryd hynny prin y gellid cyrraedd yr eglwys.[[cite:f11a-lewis-llanbadrig]] I Lewis roedd yn eglwys mewn lle anghyfleus, allan ar y lan, ac eto safai ar yr union glogwyn a gysylltai’r hen adroddiadau â’r sant ei hun.[[cite:f11a-lewis-llanbadrig,t3d-lbs-padrig]]",
        "Roedd y capeli cyn gryfed â’r eglwys. Roedd dau addoldy yr un i’r Methodistiaid Calfinaidd, yr Annibynwyr a’r Bedyddwyr, a chynhaliai pob un ohonynt ysgol Sul; codwyd ysgol Frutanaidd hefyd. Daeth dysg yn gynnar: yn 1723 sefydlodd Richard Gwynne ysgol yn Llanfechell i blant tlawd Llanbadrig, a gadawodd hefyd arian a rennid fel brethyn i’r tlodion adeg y Nadolig. Yn 1657 gadawodd Owen Williams rodd o fara i’r tlodion ar y Sul.[[cite:f11a-lewis-llanbadrig]]",
        "Felly roedd plwyf mwyaf gogleddol Cymru yn lle seintiau a cherrig: yr ynys y dywedid i Badrig hwylio ohoni, marmor ac ocr ei chreigiau, y gilfach a’u hallforiai, a’r eglwys ar y clogwyn a herai fôr y gogledd.[[cite:f11a-lewis-llanbadrig,g25-cemaes-heritage]]",
    ],
)

ADD["town:town-ystradgynlais"] = dict(
    en=[
        "## The Parish in 1849",
        "Protheroe went out from a parish that was already one of the busiest in Brecknockshire. When Samuel Lewis wrote in 1849, Ystradgynlais had 2,885 people (from the census of 1841), fourteen miles from Swansea, with the river Tawe on its south-east and the brook Garwlais on its south-west, and the road from Swansea to Brecon running through it. Of its 12,000 acres, 5,500 were common or waste. Some held that its church was dedicated to Gwynllyw, the prince of Glywysing and father of Cadog, who had lived here and given his name to the vale; others said St Mary.[[cite:f11a-lewis-ystrad]]",
        "The chief house of the parish was Ynyscedwyn House, once the home of the Aubreys and then, through marriage with the heiress of that old family, of the Goughs: a handsome mansion in a lovely part of the Vale of Tawe. In the upper part of the parish stood the old seat of Glynllech Isaf.[[cite:f11a-lewis-ystrad]]",
        "## The Works at Ynyscedwyn",
        "The ironworks were thought to be among the oldest still working in the kingdom, and their age was proved in 1795, when an old pig of iron dated 1612 was found in a bank of cinders. By 1849 they had seven blast furnaces, with furnaces and cupolas for castings and fineries that made refined iron for the tinplate makers. The furnaces were blown by a great steam engine built by the Neath Abbey company and by a machine of 1828 turned by a large water-wheel. Ore, limestone and coal all came from the parish itself.[[cite:f11a-lewis-ystrad]]",
        "Lewis writes that stone coal, the anthracite of the valley, had once been thought unfit for smelting iron, until about 1836 George Crane, the managing partner of the Ynyscedwyn company, found a way to use it in the blast furnaces; after that it came into general use throughout the district.[[cite:f11a-lewis-ystrad]] It was at those furnaces that David Thomas, their manager, made the anthracite iron that he would carry to America.[[cite:pi-dthomas-dwb]] When working fully, the works gave employment to about a thousand men, and another 260 worked in the collieries of the parish.[[cite:f11a-lewis-ystrad]]",
        "## Limestone, Tripoli and the Tramroads",
        "Great quantities of limestone were quarried at the Cribarth rock and sold to farmers along the canal to burn for their land. North of the rock was found tripoli, a very pure polishing stone, which went by canal to Swansea and then by ship to England, to burnish metals. The Swansea Canal ended at Hen Neuadd, two miles above the church, and many tramroads ran down to it. In 1825 John Christie laid a long tramroad over the forest of Devynock to the Usk, linking the valley to the heart of Brecknockshire, and in 1847 an act was passed for the Swansea Valley Railway, from Abercraf to Swansea.[[cite:f11a-lewis-ystrad]]",
        "## Sarn Helen and the Falls",
        "The old roads were still there to be seen. Sarn Helen, the Roman road, ran along a high ridge of rock towards Neath, and near Coelbren chapel was a square camp, thought to be Roman. Near it, in the limestone, was a small cave called Cradock’s Church, which the Brecknockshire historian Theophilus Jones took to be the cell where Gwynllyw died in the arms of his son Cadog.[[cite:f11a-lewis-ystrad]]",
        "Three-quarters of a mile east of Coelbren chapel, the little river Llech plunges into a wooded glen in one unbroken sheet from more than a hundred feet, the fall that Lewis called Sgwd yr Hen Rŷd. A ledge of rock ten or twelve feet below the top breaks it into foam, and then it falls the last ninety feet unbroken and is lost among the trees of its steep banks on its way to the Tawe.[[cite:f11a-lewis-ystrad]] So the valley that Josef Herman painted, with its miners outlined against the sunset, had been a place of iron, coal and stone for centuries, and of saints and Roman roads before that.[[cite:f11a-lewis-ystrad,g02-dwb-herman]]",
    ],
    cy=[
        "## Y plwyf yn 1849",
        "Aeth Protheroe allan o blwyf a oedd eisoes yn un o’r prysuraf ym Mrycheiniog. Pan ysgrifennodd Samuel Lewis yn 1849, roedd gan Ystradgynlais 2,885 o bobl (yn ôl cyfrifiad 1841), bedair milltir ar ddeg o Abertawe, â’r Tawe ar ei ochr dde-ddwyreiniol a nant Garwlais ar ei ochr dde-orllewinol, a’r ffordd o Abertawe i Aberhonddu yn rhedeg drwyddo. O’i 12,000 erw, roedd 5,500 yn gomin neu’n dir diffaith. Daliai rhai fod ei eglwys wedi’i chysegru i Wynllyw, tywysog Glywysing a thad Cadog, a fu’n byw yma ac a roddodd ei enw i’r ystrad; dywedai eraill y Santes Fair.[[cite:f11a-lewis-ystrad]]",
        "Prif dŷ’r plwyf oedd Tŷ Ynyscedwyn, cartref yr Aubreys gynt ac wedyn, drwy briodas ag aeres yr hen deulu hwnnw, y Goughs: plasty hardd mewn rhan hyfryd o Gwm Tawe. Yn rhan uchaf y plwyf safai hen sedd Glynllech Isaf.[[cite:f11a-lewis-ystrad]]",
        "## Y gwaith yn Ynyscedwyn",
        "Credid bod y gwaith haearn ymhlith yr hynaf a oedd yn dal i weithio yn y deyrnas, a phrofwyd ei oed yn 1795, pan gafwyd hen hwch haearn dyddiedig 1612 mewn tomen ludw. Erbyn 1849 roedd ganddo saith ffwrnais chwyth, gyda ffwrneisi a chwpolâu i fwrw haearn a ffineri a wnâi haearn coeth i’r gwneuthurwyr tunplat. Chwythid y ffwrneisi gan beiriant ager mawr a wnaed gan gwmni Abaty Nedd a chan beiriant o 1828 a droid gan olwyn ddŵr fawr. Deuai’r mwyn, y calchfaen a’r glo i gyd o’r plwyf ei hun.[[cite:f11a-lewis-ystrad]]",
        "Dywed Lewis y tybid gynt nad oedd glo carreg, glo caled y cwm, yn addas i doddi haearn, nes i George Crane, partner rheoli cwmni Ynyscedwyn, tua 1836, ddod o hyd i ffordd i’w ddefnyddio yn y ffwrneisi chwyth; wedi hynny daeth i ddefnydd cyffredinol drwy’r ardal.[[cite:f11a-lewis-ystrad]] Wrth y ffwrneisi hynny y gwnaeth David Thomas, eu rheolwr, yr haearn glo caled y byddai’n ei gario i America.[[cite:pi-dthomas-dwb]] Pan weithiai’n llawn, rhoddai’r gwaith waith i tua mil o ddynion, a gweithiai 260 arall ym mhyllau glo’r plwyf.[[cite:f11a-lewis-ystrad]]",
        "## Calchfaen, tripoli a’r tramffyrdd",
        "Cloddid llawer iawn o galchfaen yng nghraig Cribarth a’i werthu i ffermwyr ar hyd y gamlas i’w losgi ar gyfer eu tir. I’r gogledd o’r graig ceid tripoli, carreg loywi bur iawn, a âi ar y gamlas i Abertawe ac yna ar long i Loegr, i loywi metelau. Daeth Camlas Abertawe i ben yn yr Hen Neuadd, ddwy filltir uwchlaw’r eglwys, a rhedai llawer o dramffyrdd i lawr ati. Yn 1825 gosododd John Christie dramffordd hir dros fforest Defynnog at Wysg, gan gysylltu’r cwm â chalon Brycheiniog, ac yn 1847 pasiwyd deddf ar gyfer Rheilffordd Cwm Tawe, o Abercraf i Abertawe.[[cite:f11a-lewis-ystrad]]",
        "## Sarn Helen a’r rhaeadr",
        "Roedd yr hen ffyrdd yno i’w gweld o hyd. Rhedai Sarn Helen, y ffordd Rufeinig, ar hyd crib uchel o graig tua Chastell-nedd, a ger capel Coelbren roedd gwersyll sgwâr, a dybid yn Rufeinig. Gerllaw iddo, yn y calchfaen, roedd ogof fechan a elwid Eglwys Cradoc, y tybiai hanesydd Brycheiniog, Theophilus Jones, mai hi oedd y gell lle bu farw Gwynllyw ym mreichiau ei fab Cadog.[[cite:f11a-lewis-ystrad]]",
        "Dri chwarter milltir i’r dwyrain o gapel Coelbren, mae afon fechan Llech yn plymio i geunant coediog mewn un llen ddi-dor o dros gant o droedfeddi, y rhaeadr a alwai Lewis yn Sgwd yr Hen Rŷd. Mae silff o graig ddeg neu ddeuddeg troedfedd islaw’r brig yn ei thorri’n ewyn, ac yna disgyn y naw deg troedfedd olaf yn ddi-dor a diflannu ymhlith coed ei glannau serth ar ei ffordd i’r Tawe.[[cite:f11a-lewis-ystrad]] Felly roedd y cwm a beintiodd Josef Herman, â’i lowyr yn amlinell yn erbyn y machlud, wedi bod yn lle haearn, glo a cherrig ers canrifoedd, ac yn lle seintiau a ffyrdd Rhufeinig cyn hynny.[[cite:f11a-lewis-ystrad,g02-dwb-herman]]",
    ],
)
