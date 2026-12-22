"""Five-minute top-ups, batch b3c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
         "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")

_c("f3c-nmrs-nav", ("NMRS", "NMRS"), "Nixon’s Navigation Colliery, Mountain Ash, Cynon Valley",
   ("Northern Mine Research Society", "Northern Mine Research Society"),
   ("John Nixon, in the Merthyr Guardian of 12 May 1860, told how in 1840 on a London penny boat he saw a stoker’s coal "
    "burn without smoke, paid him a shilling and learned it came from ‘Meartheere’ in Wales; there was then no railway to "
    "Aberdare and the coal went by canal; he offered to find a market in France for Thomas Powell’s Duffryn coal, and in "
    "1840 the first cargo went to Nantes and was given away, followed by a contract for 3,000 tons; he expected Mountain "
    "Ash to outlast Aberdare in prosperity; he leased mineral rights from the Marquess of Bute and sank the Werfa pit; the "
    "Navigation took seven years to reach the Four Feet seam, cost £113,772 and was in production by 1860; the South Pit, "
    "18 feet across, was first sunk to 1,095 feet and later deepened to 1,350 feet, with double-decked cages winding in 75 "
    "seconds; twelve seams in about 375 feet of ground gave dry steam coal for ships’ and locomotives’ boilers; 1,898 men "
    "in 1916; coal production ended in 1941, the pit kept for pumping and ventilation for Deep Duffryn, and after 1947 a "
    "National Coal Board maintenance depot; Nixon retired in 1894, died in 1899 and left £1,155,069.",
    "Adroddodd John Nixon, yn y Merthyr Guardian ar 12 Mai 1860, sut y gwelodd yn 1840 ar un o gychod ceiniog Llundain "
    "lo taniwr yn llosgi heb fwg, talu swllt iddo a chlywed mai o ‘Meartheere’ yng Nghymru y daeth; nid oedd rheilffordd i "
    "Aberdâr bryd hynny ac âi’r glo ar y gamlas; cynigiodd gael marchnad yn Ffrainc i lo Thomas Powell o’r Dyffryn, ac yn "
    "1840 aeth y llwyth cyntaf i Nantes a’i roi am ddim, ac yna gontract am 3,000 o dunelli; disgwyliai i Aberpennar "
    "ragori ar Aberdâr mewn llwyddiant; cymerodd hawliau’r mwynau ar les gan Ardalydd Bute a suddo pwll y Werfa; cymerodd "
    "y Navigation saith mlynedd i gyrraedd y wythïen Pedair Troedfedd, costiodd £113,772 ac roedd yn cynhyrchu erbyn 1860; "
    "suddwyd y Pwll De, 18 troedfedd ar draws, i 1,095 troedfedd ac yna i 1,350 troedfedd, gyda chewyll deulawr yn weindio "
    "mewn 75 eiliad; rhoddai deuddeg gwythïen mewn tua 375 troedfedd o dir lo ager sych i foeleri llongau ac injans; 1,898 "
    "o ddynion yn 1916; daeth y cynhyrchu glo i ben yn 1941, cadwyd y pwll i bwmpio ac awyru Deep Duffryn, ac wedi 1947 "
    "roedd yn weithdy i’r Bwrdd Glo; ymddeolodd Nixon yn 1894, bu farw yn 1899 a gadael £1,155,069."),
   "https://nmrs.org.uk/mines-map/coal-mining-in-the-british-isles/swales/abercannaid/nixons-navigation-colliery/")

_c("f3c-dwb-bruce", ("DWB", "Y Bywgraffiadur"), "BRUCE, HENRY AUSTIN (1815–1895), first baron Aberdare", DWB,
   ("Born at Duffryn, Aberdare, 16 April 1815; stipendiary magistrate for Merthyr Tydfil and Aberdare; returned unopposed "
    "as Liberal member for Merthyr Tydfil in 1852; invited by Gladstone into the Cabinet as Home Secretary; Lord President "
    "of the Council and raised to the peerage in 1873; chairman in 1880 of the committee on intermediate and higher "
    "education in Wales and Monmouthshire, whose report was the basis of the Welsh Intermediate Education Act of 1889; "
    "first president of the University College of South Wales and Monmouthshire in 1883, when he said Welsh education would "
    "not be complete without a university of Wales; first chancellor of the University; died a fortnight later, 25 "
    "February 1895; he knew Welsh and translated poems of Taliesin ab Iolo and Owen Gruffydd into English.",
    "Ganed yn y Dyffryn, Aberdâr, 16 Ebrill 1815; ynad cyflogedig Merthyr Tudful ac Aberdâr; etholwyd yn ddiwrthwynebiad "
    "yn aelod Rhyddfrydol dros Ferthyr Tudful yn 1852; gwahoddwyd gan Gladstone i’r Cabinet yn Ysgrifennydd Cartref; "
    "Arglwydd Lywydd y Cyngor a’i ddyrchafu’n arglwydd yn 1873; cadeirydd yn 1880 y pwyllgor ar addysg ganolradd ac uwch "
    "yng Nghymru a Mynwy, a’i adroddiad yn sail i Ddeddf Addysg Ganolradd Cymru 1889; llywydd cyntaf Coleg Prifysgol De "
    "Cymru a Mynwy yn 1883, pan ddywedodd na fyddai addysg Cymru’n gyflawn heb brifysgol i Gymru; canghellor cyntaf y "
    "Brifysgol; bu farw bythefnos wedyn, 25 Chwefror 1895; medrai Gymraeg a chyfieithodd gerddi Taliesin ab Iolo ac Owen "
    "Gruffydd i’r Saesneg."),
   "https://biography.wales/article/s-BRUC-AUS-1815")

_c("f3c-dwb-stradling", ("DWB", "Y Bywgraffiadur"), "STRADLING family, of St Donat’s", DWB,
   ("Sir Edward Stradling, born 1601 and educated at Oxford, MP for Glamorgan in 1640, colonel of a regiment of foot at "
    "Edgehill in 1642 with his brother Thomas an officer under him; taken prisoner, he died at Oxford and was buried in "
    "Jesus College chapel on 21 June 1644; his wife Mary, daughter of Sir Thomas Mansel of Margam, gave refuge to "
    "Archbishop Ussher at St Donat’s in 1645; his brother Sir Harry was one of the two naval officers who refused to join "
    "Parliament; John and Thomas took a leading part in the Glamorgan risings of 1647–8; John was taken prisoner at St "
    "Fagans and died in Windsor Castle; Thomas was knighted by James II and died at Merthyr Mawr; Sir Edward (V), born about "
    "1672, MP for Cardiff and sheriff of Glamorgan 1709–10; his eldest son Edward, born 1699, when Hopkin the Weaver composed "
    "englynion, MP for Cardiff 1722, died 1726, his elegy by Llywelyn ab Ifan; the heir Sir Thomas (born 1710) died at "
    "Montpellier on 27 September 1738; the title became extinct, the estates after long litigation were divided in three, "
    "and towards the end of the 18th century the fine library at St Donat’s was sold and many of its treasures disappeared.",
    "Syr Edward Stradling, ganed 1601 ac addysgwyd yn Rhydychen, AS Morgannwg yn 1640, cyrnol catrawd o wŷr traed yn "
    "Edgehill yn 1642 a’i frawd Thomas yn swyddog odano; daliwyd ef yn garcharor, bu farw yn Rhydychen a’i gladdu yng "
    "nghapel Coleg Iesu ar 21 Mehefin 1644; rhoddodd ei wraig Mary, merch Syr Thomas Mansel o Fargam, loches i’r Archesgob "
    "Ussher yn Sain Dunwyd yn 1645; ei frawd Syr Harry oedd un o’r ddau swyddog llynges a wrthododd ymuno â’r Senedd; bu "
    "John a Thomas yn amlwg yng ngwrthryfeloedd Morgannwg 1647–8; daliwyd John yn Sain Ffagan a bu farw yng Nghastell "
    "Windsor; urddwyd Thomas yn farchog gan Iago II a bu farw ym Merthyr Mawr; Syr Edward (V), ganed tua 1672, AS Caerdydd "
    "a siryf Morgannwg 1709–10; ei fab hynaf Edward, ganed 1699, pan ganodd Hopcyn y Gwehydd englynion, AS Caerdydd 1722, "
    "bu farw 1726, a’i farwnad gan Lywelyn ab Ifan; bu farw’r etifedd Syr Thomas (ganed 1710) ym Montpellier ar 27 Medi "
    "1738; darfu’r teitl, rhannwyd yr ystadau’n dair wedi cyfraith hir, ac at ddiwedd y 18fed ganrif gwerthwyd llyfrgell "
    "wych Sain Dunwyd a diflannodd llawer o’i thrysorau."),
   "https://biography.wales/article/s-STRA-MOR-1275")

_c("f3c-lewis-stdonats", ("Lewis 1849", "Lewis 1849"), "Donatt’s (St.)", LEWIS,
   ("A parish of 151 people, 6½ miles south-west of Cowbridge; the castle on the coast, a great quadrangle with the arms "
    "of the Stradlings over its gate, the park to the west and the gardens on terraces down to the Bristol Channel; a tall "
    "square watch-tower in the park; a large cave nearby, reached at low water, visited in summer by parties who dine on "
    "the rocks; the church beautifully set beneath the castle in a dell full of fine timber, with, in a small chapel of the "
    "castle’s owner, handsome monuments of the Stradlings, a white marble sarcophagus to the last of the name, who died "
    "abroad, and paintings of the fifteenth century of members of the family; in the churchyard a cross of elaborate "
    "design and workmanship.",
    "Plwyf o 151 o bobl, 6½ milltir i’r de-orllewin o’r Bont-faen; y castell ar y glannau, pedrongl fawr ag arfbais y "
    "Stradlingiaid uwch ei phorth, y parc i’r gorllewin a’r gerddi’n derasau i lawr at Fôr Hafren; tŵr gwylio sgwâr uchel "
    "yn y parc; ogof fawr gerllaw, y gellir ei chyrraedd ar drai, yr âi ymwelwyr iddi yn yr haf a chiniawa ar y creigiau; "
    "yr eglwys mewn pant coediog hardd o dan y castell, ac mewn capel bychan perchennog y castell gofebau hardd i’r "
    "Stradlingiaid, arch o farmor gwyn i’r olaf o’r enw, a fu farw dramor, a darluniau o’r bymthegfed ganrif o aelodau’r "
    "teulu; yn y fynwent groes o gynllun a chrefft gywrain."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp304-317")

_c("f3c-dwb-laugharne", ("DWB", "Y Bywgraffiadur"), "LAUGHARNE, ROWLAND (died 1676?), Parliamentary major-general", DWB,
   ("Son of John Laugharne of St Brides, Pembrokeshire; page in his youth to Robert Devereux, third earl of Essex, who "
    "became commander-in-chief of Parliament’s forces and had an estate at Lamphey near Pembroke; with Poyer and Rice Powell "
    "he held Pembroke when Carbery entered the county in 1643; with Parliament’s ships he took the fort at Pill on 23 "
    "February 1644 and recovered Haverfordwest and Tenby; routed the Royalists on Colby Moor on 1 August 1645; with "
    "Aberystwyth castle’s surrender on 12 April 1646 all west Wales was his; in February 1646 he relieved Cardiff castle "
    "against the gentry of the Vale; made commander-in-chief in Pembroke, Cardigan, Carmarthen and Glamorgan; after St "
    "Fagans he held Pembroke against Cromwell in the hope of help from Prince Charles and surrendered on 11 July 1648; "
    "condemned with Poyer and Powell, he was pardoned; fined £712 on 6 November 1649, remitted on 25 December 1655 because "
    "of debts incurred in Parliament’s cause; at the Restoration MP for Pembroke borough with a small pension; on 19 March "
    "1662 he said he had lost £37,650 in the war.",
    "Mab John Laugharne o Sain Ffraid, Sir Benfro; yn ei ieuenctid yn was i Robert Devereux, trydydd iarll Essex, a ddaeth "
    "yn bencadlywydd lluoedd y Senedd ac a oedd ag ystâd yn Llandyfái ger Penfro; gyda Poyer a Rice Powell daliodd Benfro "
    "pan ddaeth Carbery i’r sir yn 1643; gyda llongau’r Senedd cipiodd y gaer ym Mhil ar 23 Chwefror 1644 ac adennill "
    "Hwlffordd a Dinbych-y-pysgod; trechodd y Brenhinwyr ar Ros Colby ar 1 Awst 1645; pan ildiodd castell Aberystwyth ar 12 "
    "Ebrill 1646 roedd holl orllewin Cymru yn ei law; yn Chwefror 1646 achubodd gastell Caerdydd rhag boneddigion y Fro; "
    "fe’i gwnaed yn bencadlywydd ym Mhenfro, Ceredigion, Caerfyrddin a Morgannwg; wedi Sain Ffagan daliodd Benfro yn erbyn "
    "Cromwell gan obeithio am gymorth y Tywysog Siarl ac ildiodd ar 11 Gorffennaf 1648; condemniwyd ef gyda Poyer a Powell, "
    "a chafodd bardwn; dirwy o £712 ar 6 Tachwedd 1649, a ddilëwyd ar 25 Rhagfyr 1655 oherwydd y dyledion a gododd dros y "
    "Senedd; adeg yr Adferiad yn AS bwrdeistref Penfro gyda phensiwn bach; ar 19 Mawrth 1662 dywedodd iddo golli £37,650 yn "
    "y rhyfel."),
   "https://biography.wales/article/s-LAUG-ROW-1676")

_c("f3c-dwb-poyer", ("DWB", "Y Bywgraffiadur"), "POYER, JOHN (died 1649), mayor of Pembroke", DWB,
   ("A leading merchant of Pembroke; on the outbreak of the Civil War he organised the defence of Pembroke town and castle "
    "and was joined by Laugharne and Rice Powell; he captured Carew castle on 10 March 1644; he received a commission from "
    "Prince Charles issued at St Germain on 3 April 1648; after St Fagans the remnant held Pembroke against Cromwell until 11 "
    "July; Poyer, Laugharne and Powell were condemned to death, but lots were drawn as to which should be executed; Poyer "
    "drew the fatal blank and was shot at Covent Garden on the morning of 25 April 1649; his wife Elizabeth petitioned "
    "Charles II, saying he had lost £8,000 in the royal cause, and was given £3,000, payable at £300 a year.",
    "Un o brif fasnachwyr Penfro; ar ddechrau’r Rhyfel Cartref trefnodd amddiffyn tref a chastell Penfro a daeth Laugharne a "
    "Rice Powell ato; cipiodd gastell Caeriw ar 10 Mawrth 1644; cafodd gomisiwn gan y Tywysog Siarl a roddwyd yn St Germain "
    "ar 3 Ebrill 1648; wedi Sain Ffagan daliodd y gweddill Benfro yn erbyn Cromwell tan 11 Gorffennaf; condemniwyd Poyer, "
    "Laugharne a Powell i farwolaeth, ond tynnwyd coelbren i benderfynu pa un a ddienyddid; tynnodd Poyer y papur gwag a’i "
    "saethu yn Covent Garden fore 25 Ebrill 1649; deisebodd ei wraig Elizabeth Siarl II, gan ddweud iddo golli £8,000 yn "
    "achos y brenin, a chafodd £3,000, i’w talu ar £300 y flwyddyn."),
   "https://biography.wales/article/s-POYE-JOH-1649")

_c("f3c-dwb-rfs", ("DWB", "Y Bywgraffiadur"), "FITZSTEPHEN, ROBERT (died c. 1183), one of the conquerors of Ireland", DWB,
   ("Son of Stephen, constable of Cardigan castle in 1136, by Nest, daughter of Rhys ap Tewdwr; he had lands in Cemais and "
    "succeeded his father as constable of Cardigan, which he held for the Clares for a long period, even against Hywel ab "
    "Owain in 1145, until 1165; in 1177 he received a joint grant of the kingdom of Cork, where he ruled until his death, "
    "c. 1183; the abbey of Strata Florida was founded in 1164 on land given to the monks by Robert; he also gave "
    "Llanfyrnach on the Taf to the knights of Slebech.",
    "Mab Stephen, cwnstabl castell Aberteifi yn 1136, a Nest, merch Rhys ap Tewdwr; roedd ganddo diroedd yng Nghemais a "
    "dilynodd ei dad yn gwnstabl Aberteifi, a’i ddal i’r Clariaid am amser hir, hyd yn oed yn erbyn Hywel ab Owain yn 1145, "
    "hyd 1165; yn 1177 cafodd ran yng ngrant teyrnas Corc, lle bu’n llywodraethu hyd ei farw, tua 1183; sefydlwyd abaty "
    "Ystrad Fflur yn 1164 ar dir a roddodd Robert i’r mynachod; rhoddodd hefyd Lanfyrnach ar Daf i farchogion Slebets."),
   "https://biography.wales/article/s-FITZ-ROB-1183")

_c("f3c-webb-rfs", ("Webb 1878", "Webb 1878"), "Robert FitzStephen",
   ("Alfred Webb, A Compendium of Irish Biography (Dublin, 1878), Library Ireland",
    "Alfred Webb, A Compendium of Irish Biography (Dulyn, 1878), Library Ireland"),
   ("In May 1169 FitzStephen embarked at Milford in three ships; on Henry II’s departure in April 1172 FitzStephen was made joint warden of Dublin with FitzGerald; the king granted "
    "him and Milo de Cogan the southern part of Munster west of Lismore, excepting the city of Cork; they went north with "
    "de Braose to put him in possession of Limerick, but the people fired the city and the allies withdrew; Webb calls him "
    "the first and the bravest of the little band; Gerald’s words: ‘O excellent man, the true pattern of singular courage "
    "and unparalleled enterprise’, another Marius, none more fortunate in prosperity nor more tried in misfortune; ‘stout "
    "in person, with a handsome countenance, and stature somewhat above the middle height; he was bountiful, generous, and "
    "pleasant’.",
    "Ym mis Mai 1169 hwyliodd FitzStephen o Aberdaugleddau mewn tair llong; pan adawodd Harri II ym mis Ebrill 1172 gwnaed FitzStephen yn warden Dulyn ar y cyd â FitzGerald; rhoddodd y brenin "
    "iddo ef a Milo de Cogan ran ddeheuol Munster i’r gorllewin o Lismore, heb ddinas Corc; aethant i’r gogledd gyda de "
    "Braose i’w osod ar Limerick, ond rhoddodd y bobl y ddinas ar dân a chiliodd y cynghreiriaid; geilw Webb ef yn gyntaf "
    "a dewraf y fintai fach; geiriau Gerallt: ‘O ŵr rhagorol, gwir batrwm dewrder unigryw a menter ddigymar’, Marius "
    "arall, neb mwy ffodus yn ei lwydd na mwy profedig yn ei adfyd; ‘cadarn o gorff, wyneb glandeg, ac ychydig yn dalach "
    "na’r cyffredin; hael, haelionus a hynaws’."),
   "https://www.libraryireland.com/biography/RobertFitzStephen.php")

_c("f3c-lloyd-montgomery", ("Lloyd", "Lloyd"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 739–741",
   ("J. E. Lloyd (London, 1911), Internet Archive", "J. E. Lloyd (Llundain, 1911), Internet Archive"),
   ("In the autumn of 1267 the eleven years’ war was closed: Henry III and Cardinal Ottobon at Shrewsbury, after a month’s "
    "negotiation, agreed on 25 September to terms which met Llywelyn’s wishes; on the 29th the prince of Wales did homage "
    "and swore fealty at Rhyd Chwima, the ford of Montgomery, and Ottobon, rejoicing at the reconciliation with this ‘great "
    "and puissant member of the English realm’, issued a document of the compact; the treaty was ‘a remarkable triumph’, "
    "not far short of the Treaty of Pipton; the crown acknowledged his right to the title of prince of Wales, confirmed to "
    "him and his heirs, with overlordship of the other Welsh lords except Maredudd ap Rhys, who stayed a direct vassal of "
    "the king; the four cantrefs of the Perfeddwlad were resigned to him, with Whittington, Kerry, Cydewain, Builth, "
    "Gwerthrynion and Brycheiniog, and even Maelienydd if he could prove his right; he was to pay 25,000 marks by yearly "
    "instalments; since the coming of the Normans no Welsh prince had attained such a height of authority and landed "
    "influence; Llywelyn the Great had held Cardigan and Montgomery but had no such position along the southern march from "
    "Kerry to Crickhowell.",
    "Yn hydref 1267 daeth rhyfel yr un mlynedd ar ddeg i ben: cytunodd Harri III a’r Cardinal Ottobon yn Amwythig, wedi mis "
    "o drafod, ar 25 Medi i delerau a fodlonai Lywelyn; ar y 29ain gwnaeth tywysog Cymru wrogaeth a thyngu llw yn Rhyd "
    "Chwima, rhyd Trefaldwyn, a chyhoeddodd Ottobon, yn llawenhau wrth gymodi â’r ‘aelod mawr a nerthol hwn o deyrnas "
    "Lloegr’, ddogfen o’r cytundeb; roedd y cytundeb yn ‘fuddugoliaeth hynod’, heb fod ymhell y tu ôl i Gytundeb Pipton; "
    "cydnabu’r goron ei hawl i deitl tywysog Cymru, wedi’i gadarnhau iddo ef a’i etifeddion, gydag arglwyddiaeth ar "
    "arglwyddi eraill Cymru ond Maredudd ap Rhys, a arhosodd yn ddeiliad uniongyrchol i’r brenin; ildiwyd iddo bedwar "
    "cantref y Berfeddwlad, gyda Whittington, Ceri, Cydewain, Buellt, Gwrtheyrnion a Brycheiniog, a hyd yn oed Maelienydd "
    "pe profai ei hawl; roedd i dalu 25,000 o farciau fesul rhandaliad blynyddol; er dyfod y Normaniaid ni chyrhaeddodd "
    "unrhyw dywysog Cymreig y fath uchder o awdurdod a dylanwad tiriogaethol; daliai Llywelyn Fawr Aberteifi a Threfaldwyn "
    "ond nid oedd ganddo’r fath safle ar hyd y gororau deheuol o Geri i Grucywel."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_c("f3c-dwb-meredith", ("DWB", "Y Bywgraffiadur"), "MEREDITH, WILLIAM (‘BILLY’; 1874–1958), footballer", DWB,
   ("Born 28 July 1874 at Chirk, one of ten children; trained by his teacher at Chirk school, Thomas E. Thomas, first "
    "executive president of the Welsh Football Association; worked at Parc Du colliery like his father; his brother Samuel played for Stoke City and Leyton and won eight caps for Wales; first game for "
    "Manchester City on 27 October 1894; 36 goals in 33 games in 1898–99, still a record for a winger; in 1904 he scored "
    "the goal that won the FA Cup for City, the first Welshman to captain a Cup-winning side; with Manchester United, "
    "champions in 1908 and 1911 and Cup winners in 1909; left the game on 29 April 1925, aged fifty, having played 1,568 "
    "games and scored 470 goals; first choice right winger for Wales 1895–1920, 48 caps; beat England on their ground only "
    "in his last game, 2–1 on 15 March 1920; though shy, he stood bravely for his rights and worked to have football "
    "recognised as a profession with worthy pay.",
    "Ganed 28 Gorffennaf 1874 yn y Waun, un o ddeg o blant; hyfforddwyd gan ei athro yn ysgol y Waun, Thomas E. Thomas, "
    "llywydd gweithredol cyntaf Cymdeithas Bêl-droed Cymru; gweithiodd ym mhwll glo Parc Du fel ei dad; chwaraeodd ei frawd Samuel i Stoke City a Leyton ac ennill wyth cap i Gymru; gêm gyntaf i "
    "Manchester City ar 27 Hydref 1894; 36 gôl mewn 33 gêm yn 1898–99, record i asgellwr o hyd; yn 1904 sgoriodd y gôl a "
    "enillodd Gwpan FA i City, y Cymro cyntaf i fod yn gapten ar dîm a enillodd y Cwpan; gyda Manchester United, pencampwyr "
    "yn 1908 ac 1911 ac enillwyr y Cwpan yn 1909; gadawodd y gêm ar 29 Ebrill 1925, yn hanner cant oed, wedi chwarae 1,568 "
    "o gemau a sgorio 470 o goliau; dewis cyntaf ar yr asgell dde i Gymru 1895–1920, 48 cap; curo Lloegr ar eu tir eu "
    "hunain yn unig yn ei gêm olaf, 2–1 ar 15 Mawrth 1920; er yn swil, safodd yn ddewr dros ei hawliau a gweithio i gael "
    "cydnabod pêl-droed yn broffesiwn â chyflog teilwng."),
   "https://biography.wales/article/s2-MERE-WIL-1874")

_c("f3c-dwb-driscoll", ("DWB", "Y Bywgraffiadur"), "DRISCOLL, JAMES (1880–1925), boxer", DWB,
   ("Born at Newton, Cardiff, 15 December 1880, of Irish parentage; bantamweight champion of England in 1906; world "
    "featherweight champion in New York in 1909; on his return he won outright the first Lord Lonsdale belt for the "
    "featherweight division and was declared British champion in 1910; European champion in 1912; in the 1914–18 war he "
    "served with the Welsh Horse and became chief instructor to the Army gymnastic staff; died at Cardiff, 30 January 1925.",
    "Ganed yn Newton, Caerdydd, 15 Rhagfyr 1880, o rieni Gwyddelig; pencampwr pwysau bantam Lloegr yn 1906; pencampwr pwysau "
    "plu’r byd yn Efrog Newydd yn 1909; wedi dychwelyd enillodd yn llwyr wregys cyntaf yr Arglwydd Lonsdale i’r pwysau plu "
    "a’i gyhoeddi’n bencampwr Prydain yn 1910; pencampwr Ewrop yn 1912; yn rhyfel 1914–18 gwasanaethodd gyda’r Welsh Horse "
    "a dod yn brif hyfforddwr staff gymnasteg y Fyddin; bu farw yng Nghaerdydd, 30 Ionawr 1925."),
   "https://biography.wales/article/s-DRIS-JAM-1880")

_c("f3c-rct-farr", ("RCT Libraries", "Llyfrgelloedd RhCT"), "Tommy Farr",
   ("Rhondda Cynon Taf Libraries, Heritage Trail", "Llyfrgelloedd Rhondda Cynon Taf, Llwybr Treftadaeth"),
   ("Born at Railway Terrace, Clydach Vale, on 12 March 1913, one of eight children; left school young to work in the "
    "mines; his friend Joby Churchill, a former miner, sent him to Joe Gess’s boxing booth at Tylorstown; worked the boxing booths of south Wales from 16 to 18, fighting four or five times a day against all comers; "
    "Welsh light heavyweight champion on 22 July 1933 at Tonypandy; Welsh heavyweight champion in 1936 and British "
    "heavyweight champion against Ben Foord in May 1937; beat Max Baer; fought Joe Louis for the world heavyweight title at "
    "Yankee Stadium on 30 August 1937 before 36,000; thousands in the Rhondda stayed up for the 3 a.m. broadcast; he went "
    "the full fifteen rounds and lost on points; Louis called him the toughest fighter he ever met; he died on St David’s "
    "Day 1986 and his ashes lie with his parents at Trealaw cemetery.",
    "Ganed yn Railway Terrace, Cwm Clydach, ar 12 Mawrth 1913, un o wyth o blant; gadawodd yr ysgol yn ifanc i weithio yn "
    "y pyllau; ei gyfaill Joby Churchill, cyn-löwr, a’i hanfonodd i fwth bocsio Joe Gess yn Tylorstown; bu yn y bythod bocsio yn y de rhwng 16 a 18 oed, yn ymladd bedair neu bum gwaith y dydd yn erbyn pawb a ddôi; "
    "pencampwr pwysau godrwm ysgafn Cymru ar 22 Gorffennaf 1933 yn Nhonypandy; pencampwr pwysau trwm Cymru yn 1936 a "
    "Phrydain yn erbyn Ben Foord ym Mai 1937; curodd Max Baer; ymladdodd Joe Louis am bencampwriaeth pwysau trwm y byd yn "
    "Stadiwm Yankee ar 30 Awst 1937 o flaen 36,000; arhosodd miloedd yn y Rhondda ar eu traed i wrando ar y darllediad am "
    "3 y bore; aeth y pymtheg rownd lawn a cholli ar bwyntiau; dywedodd Louis mai ef oedd yr ymladdwr caletaf a wynebodd "
    "erioed; bu farw ar Ddydd Gŵyl Dewi 1986 ac mae ei lwch gyda’i rieni ym mynwent Trealaw."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/tommyfarr.html")

_c("f3c-lewis-stasaph2", ("Lewis 1849", "Lewis 1849"), "Asaph (St.): the city and the see", LEWIS,
   ("Asaph, a native of North Wales known for his piety, died in 596 and was buried in the cathedral, probably rebuilt in "
    "stone in his time, and his remains added greatly to its prosperity and sanctity; the records of his successors for "
    "nearly 500 years are lost; in 1016 the cathedral church began to be rebuilt of stone, chiefly by the gifts of King Ethelred and the Archbishop of Canterbury, and was completed by Canute; the bishop of St Asaph was among the bishops who met Augustine in 601; Wynne names Chebur, "
    "who went with learned men to Rome in 940 to obtain the pope’s ratification of the laws of Hywel Dda, at the making of "
    "which a bishop of St Asaph assisted; in 1157 Owain Gwynedd encamped at a hamlet of the parish afterwards called Cil "
    "Owain, ‘Owain’s retreat’, then moved to Bryn-y-Pin, five miles west, from which he often descended to skirmish with "
    "the English; Reyner, bishop in 1188, went with Archbishop Baldwin preaching the crusade; in 1241 the bishops of Bangor "
    "and St Asaph signed for Dafydd ap Llywelyn the treaty with Henry III at Alnet on the Elwy; in 1247 both took part with "
    "their countrymen, their churches were destroyed and their lands laid waste, and they lived on alms, the bishop of St "
    "Asaph dying at Osney abbey, Oxford; Anian (Einion) consecrated 1249; his second successor Anian, a Dominican friar of "
    "Nannau, called y Brawd Du o Nannau, gained in 1271 from John Fitz Alan 100 acres at St Martin’s for a pair of gilt "
    "spurs yearly at Midsummer, and in 1278 Gruffudd Fychan, lord of Yale, settled on the bishops the manor of Llandegla; "
    "in 1282 the cathedral and the clergy’s houses were burnt by English forces; Anian wished to move the see to Rhuddlan "
    "and Edward I offered a site and a thousand marks, but the move was not made, perhaps from reluctance to leave the "
    "resting place of St Asaph; in 1284 the main part of the present building was erected.",
    "Bu Asaff, brodor o Ogledd Cymru a nodedig am ei dduwioldeb, farw yn 596 a’i gladdu yn yr eglwys gadeiriol, a ailgodwyd "
    "o garreg yn ei amser mae’n debyg, a chwanegodd ei weddillion yn fawr at ei llwyddiant a’i sancteiddrwydd; collwyd "
    "cofnodion ei olynwyr am bron 500 mlynedd; yn 1016 dechreuwyd ailgodi’r eglwys gadeiriol o garreg, yn bennaf trwy roddion y Brenin Ethelred ac Archesgob Caergaint, a’i chwblhau gan Canute; roedd esgob Llanelwy ymhlith yr esgobion a gyfarfu ag Awstin yn 601; enwa "
    "Wynne Chebur, a aeth gyda gwŷr dysgedig i Rufain yn 940 i gael y pab i gadarnhau cyfreithiau Hywel Dda, y bu esgob "
    "Llanelwy’n cynorthwyo i’w llunio; yn 1157 gwersyllodd Owain Gwynedd mewn treflan yn y plwyf a elwid wedyn yn Gil "
    "Owain, yna symud i Fryn-y-Pin, bum milltir i’r gorllewin, ac oddi yno disgynnai’n fynych i ymladd â’r Saeson; aeth "
    "Reyner, esgob yn 1188, gyda’r Archesgob Baldwin yn pregethu’r groesgad; yn 1241 llofnododd esgobion Bangor a Llanelwy "
    "dros Ddafydd ap Llywelyn y cytundeb â Harri III yn Alnet ar Elwy; yn 1247 safodd y ddau gyda’u cydwladwyr, dinistriwyd "
    "eu heglwysi a diffeithio’u tiroedd, a buont fyw ar elusen, a bu esgob Llanelwy farw yn abaty Osney, Rhydychen; "
    "cysegrwyd Anian (Einion) yn 1249; cafodd ei ail olynydd Anian, brawd Dominicaidd o Nannau, a elwid y Brawd Du o "
    "Nannau, yn 1271 gan John Fitz Alan 100 erw yn St Martin’s am bâr o ysbardunau euraid bob Gŵyl Ifan, ac yn 1278 "
    "rhoddodd Gruffudd Fychan, arglwydd Iâl, faenor Llandegla i’r esgobion; yn 1282 llosgwyd yr eglwys gadeiriol a thai’r "
    "clerigwyr gan luoedd Seisnig; dymunai Anian symud yr esgobaeth i Ruddlan a chynigiodd Edward I safle a mil o farciau, "
    "ond ni symudwyd, efallai am na fynnid gadael gorffwysfa Asaff; yn 1284 codwyd prif ran yr adeilad presennol."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp25-52")


# ---------------------------------------------------------------- Mountain Ash
ADD["town:town-mountain-ash"] = dict(
    en=[
        "## Coal that burned without smoke",
        "The torch of Nos Galan is carried down into a town that coal built, and the story of that coal begins on a river "
        "boat in London. In 1840 John Nixon, a young mining engineer from the north of England, went on board one of the "
        "little penny boats on the Thames. He watched the stoker throw coal into the furnace, looked up at the funnel, and "
        "saw no smoke at all. He gave the stoker a shilling, fed the fire himself, and asked where the coal came from. "
        "The man answered that it came from ‘Meartheere’ in Wales: he could not say Merthyr.[[cite:f3c-nmrs-nav]]",
        "Nixon came down to Wales at once. There was no railway to Aberdare yet, and the coal went down to the sea by "
        "canal. He offered to find a market in France for Thomas Powell’s coal from Duffryn, and that same year the first "
        "cargo was taken to Nantes and given away, to win the French over. A contract for 3,000 tons followed. Speaking in "
        "1860, Nixon said that he expected Mountain Ash to outlast even Aberdare in prosperity.[[cite:f3c-nmrs-nav]]",
        "## The Navigation pit",
        "With the money he made selling coal, Nixon leased the mineral rights around Mountain Ash from the Marquess of "
        "Bute and sank the Werfa pit. Then he took his greatest gamble. The sinking of the Navigation Colliery took seven "
        "years to reach the Four Feet seam and cost £113,772, and the pit was at work by 1860.[[cite:f3c-nmrs-nav]]",
        "Its South Pit was eighteen feet across. It was first sunk to the Four Feet seam at 1,095 feet and later deepened "
        "to 1,350 feet, and its double-decked cages could finish a wind in seventy-five seconds. Twelve seams lay here in "
        "about 375 feet of ground, and their dry steam coal was burned in the boilers of ships and railway engines all over "
        "the world. In 1916 the colliery employed 1,898 men. It stopped raising coal in 1941, but it was kept to pump water "
        "and send air to Deep Duffryn, and after 1947 the National Coal Board used it as a workshop. When Nixon died in "
        "1899 he left an estate of more than a million pounds.[[cite:f3c-nmrs-nav]]",
        "## From the Cynon to the Chubut",
        "Not everyone who came to the valley for work stayed there. On 28 May 1865 the Mimosa set sail for Patagonia, and "
        "among her passengers were families from Mountain Ash: Aaron and Rachel Jenkins, and Daniel and Mary Evans with "
        "their son John Daniel, aged three. Many of those on board had already left their farms and villages for the "
        "coalfields, and the voyage took exactly two months, without touching land.[[cite:wl-howat]]",
        "On the way, on 26 June 1865, Aaron and Rachel’s daughter Rachel was born on board. A second daughter, Arianwen, "
        "was born in the new colony on 11 April 1868.[[cite:ov-rj-births]] The timeline on this page tells what Aaron "
        "Jenkins of Mountain Ash did next, on the banks of the Camwy.",
        "## Lord Aberdare of Duffryn",
        "Back in the Cynon valley, the family at Duffryn House gave Wales one of its leading statesmen. Henry Austin Bruce "
        "was born at Duffryn on 16 April 1815. He became stipendiary magistrate for Merthyr Tydfil and Aberdare, and in "
        "1852 he was returned unopposed as Liberal member for Merthyr Tydfil. Gladstone brought him into the Cabinet as "
        "Home Secretary, and in 1873 he became Lord President of the Council and was raised to the peerage as Lord "
        "Aberdare.[[cite:f3c-dwb-bruce]]",
        "Education was the great work of his later life. In 1880 he chaired the committee on intermediate and higher "
        "education in Wales and Monmouthshire, whose report was the basis of the Welsh Intermediate Education Act of 1889. "
        "When the University College of South Wales and Monmouthshire was founded in 1883 he was its first president, and "
        "he said that Welsh education would not be complete until there was a University of Wales. He lived to see it, and "
        "was chosen as its first chancellor; he died a fortnight later, on 25 February 1895. Lord Aberdare knew Welsh, and "
        "he put poems of Taliesin ab Iolo and Owen Gruffydd into English.[[cite:f3c-dwb-bruce]] So the house that later "
        "became the town’s grammar school was the home of a man who did as much as anyone to give Wales its schools and "
        "its university.",
    ],
    cy=[
        "## Glo a losgai heb fwg",
        "Caiff ffagl Nos Galan ei chario i lawr i dref a godwyd gan lo, ac mae hanes y glo hwnnw’n dechrau ar gwch afon yn "
        "Llundain. Yn 1840 aeth John Nixon, peiriannydd mwyngloddio ifanc o ogledd Lloegr, ar fwrdd un o gychod ceiniog "
        "bychain afon Tafwys. Gwyliodd y taniwr yn taflu glo i’r ffwrnais, edrychodd i fyny ar y simnai, a gwelodd ddim mwg "
        "o gwbl. Rhoddodd swllt i’r taniwr, bwydo’r tân ei hun, a gofyn o ble y daeth y glo. Atebodd y dyn mai o "
        "‘Meartheere’ yng Nghymru y daeth: ni fedrai ddweud Merthyr.[[cite:f3c-nmrs-nav]]",
        "Daeth Nixon i lawr i Gymru ar unwaith. Nid oedd rheilffordd i Aberdâr eto, ac âi’r glo i lawr i’r môr ar y gamlas. "
        "Cynigiodd gael marchnad yn Ffrainc i lo Thomas Powell o’r Dyffryn, a’r un flwyddyn aed â’r llwyth cyntaf i Nantes "
        "a’i roi am ddim, i ennill y Ffrancwyr. Dilynodd contract am 3,000 o dunelli. Wrth siarad yn 1860, dywedodd Nixon "
        "ei fod yn disgwyl i Aberpennar ragori hyd yn oed ar Aberdâr mewn llwyddiant.[[cite:f3c-nmrs-nav]]",
        "## Pwll y Navigation",
        "Gyda’r arian a wnaeth wrth werthu glo, cymerodd Nixon hawliau’r mwynau o gwmpas Aberpennar ar les gan Ardalydd "
        "Bute a suddo pwll y Werfa. Yna mentrodd y fenter fwyaf oll. Cymerodd suddo Glofa’r Navigation saith mlynedd i "
        "gyrraedd y wythïen Pedair Troedfedd a chostio £113,772, ac roedd y pwll yn gweithio erbyn 1860.[[cite:f3c-nmrs-nav]]",
        "Roedd ei Bwll De yn ddeunaw troedfedd ar draws. Fe’i suddwyd gyntaf i’r wythïen Pedair Troedfedd ar 1,095 troedfedd "
        "a’i ddyfnhau wedyn i 1,350 troedfedd, a gallai ei gewyll deulawr orffen weindio mewn saith deg pum eiliad. Roedd "
        "deuddeg gwythïen yma mewn tua 375 troedfedd o dir, a llosgid eu glo ager sych ym moeleri llongau ac injans rheilffordd "
        "drwy’r byd. Yn 1916 roedd 1,898 o ddynion yn gweithio yn y lofa. Peidiodd â chodi glo yn 1941, ond fe’i cadwyd i "
        "bwmpio dŵr ac anfon awyr i Deep Duffryn, ac wedi 1947 defnyddiodd y Bwrdd Glo ef yn weithdy. Pan fu farw Nixon yn "
        "1899 gadawodd ystâd o fwy na miliwn o bunnoedd.[[cite:f3c-nmrs-nav]]",
        "## O Gynon i Gamwy",
        "Nid arhosodd pawb a ddaeth i’r cwm am waith yno. Ar 28 Mai 1865 hwyliodd y Mimosa am Batagonia, ac ymhlith ei "
        "theithwyr roedd teuluoedd o Aberpennar: Aaron a Rachel Jenkins, a Daniel a Mary Evans gyda’u mab John Daniel, yn "
        "dair oed. Roedd llawer o’r rhai ar fwrdd y llong eisoes wedi gadael eu ffermydd a’u pentrefi am y meysydd glo, a "
        "chymerodd y fordaith ddeufis union, heb gyffwrdd â thir.[[cite:wl-howat]]",
        "Ar y ffordd, ar 26 Mehefin 1865, ganed Rachel, merch Aaron a Rachel, ar fwrdd y llong. Ganed ail ferch, Arianwen, "
        "yn y wladfa newydd ar 11 Ebrill 1868.[[cite:ov-rj-births]] Mae’r llinell amser ar y dudalen hon yn adrodd beth a "
        "wnaeth Aaron Jenkins o Aberpennar nesaf, ar lannau’r Camwy.",
        "## Arglwydd Aberdâr o’r Dyffryn",
        "Yn ôl yng Nghwm Cynon, rhoddodd y teulu yn Nhŷ’r Dyffryn un o’i phrif wladweinwyr i Gymru. Ganed Henry Austin Bruce "
        "yn y Dyffryn ar 16 Ebrill 1815. Daeth yn ynad cyflogedig Merthyr Tudful ac Aberdâr, ac yn 1852 fe’i hetholwyd yn "
        "ddiwrthwynebiad yn aelod Rhyddfrydol dros Ferthyr Tudful. Daeth Gladstone ag ef i’r Cabinet yn Ysgrifennydd Cartref, "
        "ac yn 1873 daeth yn Arglwydd Lywydd y Cyngor a’i ddyrchafu’n Arglwydd Aberdâr.[[cite:f3c-dwb-bruce]]",
        "Addysg oedd gwaith mawr ei flynyddoedd olaf. Yn 1880 bu’n gadeirydd y pwyllgor ar addysg ganolradd ac uwch yng "
        "Nghymru a Mynwy, a’i adroddiad yn sail i Ddeddf Addysg Ganolradd Cymru 1889. Pan sefydlwyd Coleg Prifysgol De Cymru "
        "a Mynwy yn 1883 ef oedd ei lywydd cyntaf, a dywedodd na fyddai addysg Cymru’n gyflawn nes bod Prifysgol i Gymru. "
        "Bu fyw i’w gweld, a’i ddewis yn ganghellor cyntaf iddi; bu farw bythefnos wedyn, ar 25 Chwefror 1895. Medrai "
        "Arglwydd Aberdâr Gymraeg, a throdd gerddi Taliesin ab Iolo ac Owen Gruffydd i’r Saesneg.[[cite:f3c-dwb-bruce]] Felly "
        "roedd y tŷ a ddaeth wedyn yn ysgol ramadeg y dref yn gartref i ŵr a wnaeth gymaint â neb i roi i Gymru ei hysgolion "
        "a’i phrifysgol.",
    ],
)

# ---------------------------------------------------------------- St Donat's
ADD["town:town-st-donats"] = dict(
    en=[
        "## For the King",
        "Long before the Hearst years, St Donat’s had lived through civil war. Sir Edward Stradling, born in 1601 and "
        "educated at Oxford, was member of Parliament for Glamorgan in 1640. When the war began he led a regiment of foot "
        "for the King at Edgehill in 1642, with his brother Thomas serving as an officer under him. He was taken prisoner, "
        "and he died at Oxford, where he was buried in the chapel of Jesus College on 21 June 1644.[[cite:f3c-dwb-stradling]]",
        "His widow Mary, a daughter of Sir Thomas Mansel of Margam, gave refuge at St Donat’s in 1645 to Archbishop James "
        "Ussher, one of the great scholars of his age. Another brother, Sir Harry Stradling, was one of the two naval "
        "officers who refused to join Parliament. The brothers John and Thomas took a leading part in the Glamorgan risings "
        "of 1647 and 1648. John was taken prisoner at the battle of St Fagans and died in Windsor Castle; Thomas lived to be "
        "knighted by James II, and died at Merthyr Mawr.[[cite:f3c-dwb-stradling]]",
        "## The last of the Stradlings",
        "After the wars the family kept its place in the Vale, and the poets of Glamorgan still sang for it. Sir Edward "
        "Stradling, born about 1672, was member of Parliament for Cardiff and sheriff of Glamorgan in 1709–10. When his "
        "eldest son, another Edward, was born in 1699, Hopkin the Weaver composed englynion to mark the day. That son was "
        "elected member for Cardiff in 1722 but died in 1726, before his father, and Llywelyn ab Ifan wrote his "
        "elegy.[[cite:f3c-dwb-stradling]]",
        "The heir was his brother, Sir Thomas Stradling, born in 1710, and with his death at Montpellier on 27 September "
        "1738 the line came to an end. The title ended with him, and after long years in the courts the estates were divided "
        "into three parts. Towards the end of the eighteenth century the fine library of St Donat’s, which the scholar Sir "
        "Edward had made famous, was sold, and many of its treasures have been scattered and lost.[[cite:f3c-dwb-stradling]]",
        "## The church in the dell",
        "The Stradlings lie below their castle. Samuel Lewis, writing in 1849, found the church of St Donat’s beautifully "
        "set beneath the castle, in a dell full of fine trees. In a small chapel belonging to the owner of the castle were "
        "handsome monuments of the Stradlings, a sarcophagus of white marble to the memory of the last of the name, who had "
        "died abroad, and paintings of the fifteenth century in memory of members of the family. In the churchyard stood a "
        "cross of rich design and fine workmanship.[[cite:f3c-lewis-stdonats]]",
        "Lewis also describes the castle as he knew it, with the Stradling arms over the gate into its great courtyard, the "
        "park to the west, and the gardens laid out in terraces down to the shore of the Bristol Channel, with a fine view "
        "over the sea. In the park stood a tall square watch-tower, and nearby was a great cave, reached at low tide, which "
        "summer visitors came to see before dining on the rocks. In his day the parish held just 151 "
        "people.[[cite:f3c-lewis-stdonats]] So the little parish on the cliffs keeps, in its church and on its terraces, the "
        "memory of the family who held it for more than four hundred years, long before the young people of the world came "
        "to it to study at Atlantic College.",
    ],
    cy=[
        "## Dros y Brenin",
        "Ymhell cyn dyddiau Hearst, roedd Sain Dunwyd wedi byw drwy ryfel cartref. Roedd Syr Edward Stradling, a aned yn 1601 "
        "ac a addysgwyd yn Rhydychen, yn aelod seneddol dros Forgannwg yn 1640. Pan ddechreuodd y rhyfel arweiniodd gatrawd o "
        "wŷr traed dros y Brenin yn Edgehill yn 1642, a’i frawd Thomas yn swyddog odano. Fe’i daliwyd yn garcharor, a bu farw "
        "yn Rhydychen, lle claddwyd ef yng nghapel Coleg Iesu ar 21 Mehefin 1644.[[cite:f3c-dwb-stradling]]",
        "Rhoddodd ei weddw Mary, merch Syr Thomas Mansel o Fargam, loches yn Sain Dunwyd yn 1645 i’r Archesgob James Ussher, "
        "un o ysgolheigion mawr ei oes. Roedd brawd arall, Syr Harry Stradling, yn un o’r ddau swyddog llynges a wrthododd "
        "ymuno â’r Senedd. Bu’r brodyr John a Thomas yn flaenllaw yng ngwrthryfeloedd Morgannwg yn 1647 ac 1648. Daliwyd John "
        "ym mrwydr Sain Ffagan a bu farw yng Nghastell Windsor; bu Thomas fyw i gael ei urddo’n farchog gan Iago II, a bu "
        "farw ym Merthyr Mawr.[[cite:f3c-dwb-stradling]]",
        "## Yr olaf o’r Stradlingiaid",
        "Wedi’r rhyfeloedd cadwodd y teulu ei le yn y Fro, a pharhâi beirdd Morgannwg i ganu iddo. Roedd Syr Edward "
        "Stradling, a aned tua 1672, yn aelod seneddol dros Gaerdydd ac yn siryf Morgannwg yn 1709–10. Pan aned ei fab hynaf, "
        "Edward arall, yn 1699, canodd Hopcyn y Gwehydd englynion i nodi’r dydd. Etholwyd y mab hwnnw’n aelod dros Gaerdydd "
        "yn 1722 ond bu farw yn 1726, o flaen ei dad, a Llywelyn ab Ifan a ganodd ei farwnad.[[cite:f3c-dwb-stradling]]",
        "Yr etifedd oedd ei frawd, Syr Thomas Stradling, a aned yn 1710, a chyda’i farw ym Montpellier ar 27 Medi 1738 daeth "
        "y llinach i ben. Darfu’r teitl gydag ef, ac wedi blynyddoedd hir yn y llysoedd rhannwyd yr ystadau’n dair rhan. At "
        "ddiwedd y ddeunawfed ganrif gwerthwyd llyfrgell wych Sain Dunwyd, a wnaed yn enwog gan yr ysgolhaig Syr Edward, ac "
        "mae llawer o’i thrysorau wedi’u gwasgaru a’u colli.[[cite:f3c-dwb-stradling]]",
        "## Yr eglwys yn y pant",
        "Mae’r Stradlingiaid yn gorwedd islaw eu castell. Cafodd Samuel Lewis, yn ysgrifennu yn 1849, eglwys Sain Dunwyd mewn "
        "lle hardd o dan y castell, mewn pant llawn coed braf. Mewn capel bychan a berthynai i berchennog y castell roedd "
        "cofebau hardd i’r Stradlingiaid, arch o farmor gwyn er cof am yr olaf o’r enw, a fu farw dramor, a darluniau o’r "
        "bymthegfed ganrif er cof am aelodau o’r teulu. Yn y fynwent safai croes o gynllun cyfoethog a chrefft "
        "gain.[[cite:f3c-lewis-stdonats]]",
        "Mae Lewis hefyd yn disgrifio’r castell fel yr adwaenai ef, gydag arfbais y Stradlingiaid uwch y porth i’w gwrt mawr, "
        "y parc i’r gorllewin, a’r gerddi wedi’u gosod yn derasau i lawr at lan Môr Hafren, gyda golygfa braf dros y môr. Yn "
        "y parc safai tŵr gwylio sgwâr uchel, a gerllaw roedd ogof fawr, y gellid ei chyrraedd ar drai, y dôi ymwelwyr yr haf "
        "i’w gweld cyn ciniawa ar y creigiau. Yn ei ddydd dim ond 151 o bobl oedd yn y plwyf.[[cite:f3c-lewis-stdonats]] Felly "
        "mae’r plwyf bach ar y clogwyni yn cadw, yn ei eglwys ac ar ei derasau, gof am y teulu a’i daliodd am fwy na phedwar "
        "can mlynedd, ymhell cyn i bobl ifanc y byd ddod yno i astudio yng Ngholeg yr Iwerydd.",
    ],
)

# ---------------------------------------------------------------- St Fagans
ADD["battle:stfagans"] = dict(
    en=[
        "## Men who had fought for Parliament",
        "The museum at St Fagans keeps the story of the people of Wales, and the men who led the Welsh army here belong to "
        "that story too. Many of them had first won fame on the other side. Rowland Laugharne, son of John Laugharne of St "
        "Brides in Pembrokeshire, had been page in his youth to the Earl of Essex, and when the war came Essex was "
        "commander-in-chief of Parliament’s armies and held an estate at Lamphey, near Pembroke. In 1643, when the "
        "Royalists entered Pembrokeshire, Laugharne joined John Poyer and Rice Powell in holding Pembroke for "
        "Parliament.[[cite:f3c-dwb-laugharne]] Poyer, a leading merchant of the town, had taken charge of its defence, and "
        "on 10 March 1644 he captured Carew castle.[[cite:f3c-dwb-poyer]]",
        "Laugharne then carried the war to the King’s men. With the help of Parliament’s ships he took the Royalist fort at "
        "Pill on 23 February 1644, and won back Haverfordwest and Tenby. On 1 August 1645 he routed the King’s forces on "
        "Colby Moor, and when Aberystwyth castle surrendered on 12 April 1646 all west Wales was in his hands. That February "
        "he had gone to the help of Cardiff castle against a rising of the Royalist gentry of the Vale, and Parliament made "
        "him commander-in-chief in Pembroke, Cardigan, Carmarthen and Glamorgan.[[cite:f3c-dwb-laugharne]]",
        "## Pembroke and the drawing of lots",
        "After St Fagans the wounded Laugharne made his last stand at Pembroke, where he held out against Oliver Cromwell "
        "himself, in the hope of help from the exiled Prince Charles.[[cite:f3c-dwb-laugharne]] Poyer had already received a "
        "commission from the prince, issued at St Germain on 3 April 1648.[[cite:f3c-dwb-poyer]] At last, with the garrison "
        "greatly weakened and no help coming, Laugharne surrendered on 11 July 1648.[[cite:f3c-dwb-laugharne]]",
        "Laugharne, Poyer and Powell were tried by court martial, and all three were sentenced to death. Only one was to "
        "die, and lots were drawn to decide which. Poyer drew the fatal blank, and he was shot at Covent Garden on the "
        "morning of 25 April 1649. His widow, Elizabeth, later asked Charles II for help, saying that her husband had lost "
        "£8,000 in the royal cause, and she was granted £3,000, paid at £300 a year.[[cite:f3c-dwb-poyer]]",
        "## Laugharne after the war",
        "Laugharne was pardoned. In November 1649 he was allowed to settle with Parliament for a fine of £712, and on 25 "
        "December 1655 even that was set aside, because of the debts he had run up in Parliament’s own "
        "cause.[[cite:f3c-dwb-laugharne]] When the monarchy was restored he was elected member of Parliament for the "
        "borough of Pembroke and granted a small pension, and in 1662 he stated that the war had cost him "
        "£37,650.[[cite:f3c-dwb-laugharne]] So the general who led the largest army ever to fight a battle in Wales ended "
        "his days in Parliament for the town he had once held for Parliament, and the field where his army broke is today "
        "the place where the whole story of the Welsh people is kept.",
    ],
    cy=[
        "## Dynion a fu’n ymladd dros y Senedd",
        "Mae’r amgueddfa yn Sain Ffagan yn cadw hanes pobl Cymru, ac mae’r dynion a arweiniodd y fyddin Gymreig yma yn rhan "
        "o’r hanes hwnnw hefyd. Roedd llawer ohonynt wedi ennill enw gyntaf ar yr ochr arall. Bu Rowland Laugharne, mab John "
        "Laugharne o Sain Ffraid yn Sir Benfro, yn was i Iarll Essex yn ei ieuenctid, a phan ddaeth y rhyfel Essex oedd "
        "pencadlywydd byddinoedd y Senedd, ac roedd ganddo ystâd yn Llandyfái, ger Penfro. Yn 1643, pan ddaeth y Brenhinwyr i "
        "Sir Benfro, ymunodd Laugharne â John Poyer a Rice Powell i ddal Penfro dros y Senedd.[[cite:f3c-dwb-laugharne]] Roedd "
        "Poyer, un o brif fasnachwyr y dref, wedi cymryd gofal o’i hamddiffyn, ac ar 10 Mawrth 1644 cipiodd gastell "
        "Caeriw.[[cite:f3c-dwb-poyer]]",
        "Yna aeth Laugharne â’r rhyfel at wŷr y Brenin. Gyda chymorth llongau’r Senedd cipiodd gaer y Brenhinwyr ym Mhil ar "
        "23 Chwefror 1644, ac adennill Hwlffordd a Dinbych-y-pysgod. Ar 1 Awst 1645 chwalodd luoedd y Brenin ar Ros Colby, a "
        "phan ildiodd castell Aberystwyth ar 12 Ebrill 1646 roedd holl orllewin Cymru yn ei law. Y mis Chwefror hwnnw roedd "
        "wedi mynd i achub castell Caerdydd rhag gwrthryfel gan foneddigion Brenhinol y Fro, a gwnaeth y Senedd ef yn "
        "bencadlywydd ym Mhenfro, Ceredigion, Caerfyrddin a Morgannwg.[[cite:f3c-dwb-laugharne]]",
        "## Penfro a’r coelbren",
        "Wedi Sain Ffagan safodd Laugharne, a’i glwyfau arno, am y tro olaf ym Mhenfro, lle daliodd allan yn erbyn Oliver "
        "Cromwell ei hun, gan obeithio am gymorth gan y Tywysog Siarl alltud.[[cite:f3c-dwb-laugharne]] Roedd Poyer eisoes "
        "wedi cael comisiwn gan y tywysog, a roddwyd yn St Germain ar 3 Ebrill 1648.[[cite:f3c-dwb-poyer]] O’r diwedd, a’r "
        "garsiwn wedi’i wanhau’n fawr a dim help yn dod, ildiodd Laugharne ar 11 Gorffennaf 1648.[[cite:f3c-dwb-laugharne]]",
        "Profwyd Laugharne, Poyer a Powell gan lys milwrol, a dedfrydwyd y tri i farwolaeth. Dim ond un oedd i farw, a "
        "thynnwyd coelbren i benderfynu pa un. Tynnodd Poyer y papur gwag, a’i saethu yn Covent Garden fore 25 Ebrill 1649. "
        "Gofynnodd ei weddw, Elizabeth, yn ddiweddarach i Siarl II am gymorth, gan ddweud bod ei gŵr wedi colli £8,000 yn "
        "achos y brenin, a chafodd £3,000, i’w talu ar £300 y flwyddyn.[[cite:f3c-dwb-poyer]]",
        "## Laugharne wedi’r rhyfel",
        "Cafodd Laugharne bardwn. Ym mis Tachwedd 1649 caniatawyd iddo setlo â’r Senedd am ddirwy o £712, ac ar 25 Rhagfyr "
        "1655 rhoddwyd hyd yn oed honno o’r neilltu, oherwydd y dyledion a gododd yn achos y Senedd ei "
        "hun.[[cite:f3c-dwb-laugharne]] Pan adferwyd y frenhiniaeth fe’i hetholwyd yn aelod seneddol dros fwrdeistref Penfro "
        "a chael pensiwn bychan, ac yn 1662 dywedodd fod y rhyfel wedi costio £37,650 iddo.[[cite:f3c-dwb-laugharne]] Felly "
        "treuliodd y cadfridog a arweiniodd y fyddin fwyaf erioed i ymladd brwydr yng Nghymru ei ddyddiau olaf yn y Senedd dros "
        "y dref a ddaliodd unwaith dros y Senedd, a’r maes lle torrodd ei fyddin yw’r lle heddiw lle cedwir holl hanes pobl "
        "Cymru.",
    ],
)

# ---------------------------------------------------------------- Saints of Ceredigion
ADD["saints:ceredigion"] = dict(
    en=[
        "## The Life of Dewi",
        "Of all the Lives of the saints of Wales, the best known was written by a son of Ceredigion. Rhygyfarch was the "
        "eldest of Sulien’s four sons, and it was said that his only teacher was his father. He was probably a priest at "
        "St Davids. His Latin Life of Saint David, written about 1090, has sixty-eight chapters, which he says he drew from "
        "‘very old manuscripts’, found mainly at St Davids itself. A short Latin poem, the Lament, is also said to be his "
        "work.[[cite:k3-rhyg2-dwb]]",
        "Rhygyfarch died in his forty-third year, in 1099. His son, another Sulien, was brought up by the clergy of "
        "Llanbadarn Fawr and became known as a teacher there, so the learning of the house went on into a third "
        "generation.[[cite:k3-rhyg2-dwb]] Padarn’s clas had been famous since the age of the saints, and its fame lived on "
        "into Norman times.[[cite:bk3-dwb-padarn]]",
        "## The anchorite of Llanddewi Brefi",
        "Up the Teifi valley, Llanddewi Brefi kept the memory of the synod where Dewi preached. Its church holds a carved "
        "stone of the ninth century, the Idnert stone. It was recorded whole in the 1690s, but only two pieces of it "
        "survive today, built into the west wall of the nave.[[cite:st-idnert]]",
        "In 1346 an anchorite, a holy man who lived apart in prayer, had his cell at Llanddewi Brefi. Gruffudd ap Llywelyn "
        "ap Phylip ap Trahaearn, of Cantref Mawr, had him write out a book of Welsh religious texts, known ever since as the "
        "Book of the Anchorite of Llanddewi Brefi. Among its seventeen texts are the Lives of Dewi and of Beuno, Hystoria o "
        "Uuched Dewi and Hystoria o Uuched Beuno, written in Welsh. If a later heading to a cywydd can be trusted, the man "
        "who paid for the book was an uncle of Ifor Hael. The little vellum book was given to Jesus College, Oxford, in "
        "1684, and when it strayed it was restored to the college in 1806.[[cite:bk3-ancr-1894]]",
        "## A poet at Llanbadarn",
        "Ifor Hael was the patron of Dafydd ap Gwilym, the greatest poet of medieval Wales, and Dafydd knew Padarn’s church "
        "well.[[cite:bk3-ancr-1894]] In his poem Merched Llanbadarn, the Girls of Llanbadarn, he tells how every Sunday in "
        "Llanbadarn church he stood facing the girls of the parish, with his back to God, while two of them whispered about "
        "him.[[cite:dg-p137]]",
        "It is a merry poem, and it shows something more besides. Eight hundred years after Padarn, the church he founded "
        "above the Rheidol was still the heart of its parish, where the young people gathered every Sunday and where a great "
        "poet found his subject. From Padarn and Sulien to Rhygyfarch and Dafydd ap Gwilym, the llannau of Ceredigion were "
        "places of learning and of song as well as of prayer.",
    ],
    cy=[
        "## Buchedd Dewi",
        "O holl Fucheddau saint Cymru, ysgrifennwyd yr enwocaf gan un o feibion Ceredigion. Rhygyfarch oedd yr hynaf o "
        "bedwar mab Sulien, a dywedid mai ei dad oedd ei unig athro. Mae’n debyg ei fod yn offeiriad yn Nhyddewi. Mae i’w "
        "Fuchedd Ladin i Ddewi Sant, a ysgrifennwyd tua 1090, drigain ac wyth o benodau, a dynnodd, meddai, o "
        "‘hen lawysgrifau’, a gafwyd yn bennaf yn Nhyddewi ei hun. Dywedir hefyd mai ef a luniodd gerdd fer Ladin, y "
        "Galarnad.[[cite:k3-rhyg2-dwb]]",
        "Bu Rhygyfarch farw yn ei drydedd flwyddyn a deugain, yn 1099. Magwyd ei fab, Sulien arall, gan glerigwyr Llanbadarn "
        "Fawr a daeth yn adnabyddus fel athro yno, fel bod dysg y tŷ wedi parhau i’r drydedd genhedlaeth.[[cite:k3-rhyg2-dwb]] "
        "Bu clas Padarn yn enwog er oes y saint, a pharhaodd ei fri hyd gyfnod y Normaniaid.[[cite:bk3-dwb-padarn]]",
        "## Ancr Llanddewi Brefi",
        "I fyny dyffryn Teifi, cadwodd Llanddewi Brefi y cof am y synod lle pregethodd Dewi. Yn ei heglwys mae carreg gerfiedig "
        "o’r nawfed ganrif, carreg Idnert. Fe’i cofnodwyd yn gyfan yn y 1690au, ond dim ond dau ddarn ohoni sydd wedi goroesi "
        "heddiw, wedi’u gosod ym mur gorllewinol corff yr eglwys.[[cite:st-idnert]]",
        "Yn 1346 roedd ancr, gŵr sanctaidd a oedd yn byw ar wahân mewn gweddi, yn ei gell yn Llanddewi Brefi. Peri iddo "
        "ysgrifennu llyfr o destunau crefyddol Cymraeg a wnaeth Gruffudd ap Llywelyn ap Phylip ap Trahaearn, o’r Cantref Mawr, "
        "ac fe’i gelwir byth wedyn yn Llyfr Ancr Llanddewi Brefi. Ymhlith ei ddau destun ar bymtheg mae Bucheddau Dewi a "
        "Beuno, Hystoria o Uuched Dewi a Hystoria o Uuched Beuno, yn Gymraeg. Os gellir ymddiried mewn pennawd diweddarach i "
        "gywydd, ewythr i Ifor Hael oedd y gŵr a dalodd am y llyfr. Rhoddwyd y llyfr bach memrwn i Goleg Iesu, Rhydychen, yn "
        "1684, a phan aeth ar goll fe’i hadferwyd i’r coleg yn 1806.[[cite:bk3-ancr-1894]]",
        "## Bardd yn Llanbadarn",
        "Ifor Hael oedd noddwr Dafydd ap Gwilym, bardd mwyaf Cymru’r Oesoedd Canol, ac roedd Dafydd yn adnabod eglwys Padarn "
        "yn dda.[[cite:bk3-ancr-1894]] Yn ei gerdd Merched Llanbadarn mae’n adrodd sut y safai bob Sul yn eglwys Llanbadarn "
        "yn wynebu merched y plwyf, a’i gefn at Dduw, tra sibrydai dwy ohonynt amdano.[[cite:dg-p137]]",
        "Cerdd lawen yw hi, ac mae’n dangos rhywbeth mwy hefyd. Wyth can mlynedd wedi Padarn, roedd yr eglwys a sefydlodd "
        "uwchben y Rheidol yn dal yn galon ei phlwyf, lle casglai’r bobl ifanc bob Sul a lle cafodd bardd mawr ei destun. O "
        "Badarn a Sulien i Rygyfarch a Dafydd ap Gwilym, roedd llannau Ceredigion yn lleoedd dysg a chân yn ogystal â gweddi.",
    ],
)

# ---------------------------------------------------------------- Nest's sons
ADD["event:Nest’s sons sail for Ireland"] = dict(
    en=[
        "## A lord in Cemais",
        "The Geraldines grew great in Ireland, but Robert FitzStephen’s own roots were in west Wales. He was the son of "
        "Stephen, constable of Cardigan castle in 1136, and of Nest, daughter of Rhys ap Tewdwr. He held lands in Cemais, "
        "in north Pembrokeshire, and followed his father as constable of Cardigan, which he held for the Clares for many "
        "years, even against the attack of Hywel ab Owain in 1145, until it fell in 1165.[[cite:f3c-dwb-rfs]]",
        "He gave land to the church as well. The abbey of Strata Florida was founded in 1164 on land that Robert gave to "
        "the monks, and he gave Llanfyrnach on the Taf to the knights of Slebech.[[cite:f3c-dwb-rfs]] So a grandson of Rhys "
        "ap Tewdwr stands at the very beginning of Strata Florida, the abbey where the Welsh chronicles were later kept.",
        "## The kingdom of Cork",
        "When Henry II left Ireland in April 1172, Robert and his half-brother Maurice FitzGerald were made joint wardens "
        "of Dublin.[[cite:f3c-webb-rfs]] In 1177 the king granted Robert and Miles de Cogan the old kingdom of Cork, the "
        "southern part of Munster west of Lismore, though not the city of Cork itself.[[cite:f3c-dwb-rfs,f3c-webb-rfs]] "
        "From there they marched north with de Braose to put him in possession of Limerick, but the people of Limerick set "
        "fire to their own city, and the allies turned back.[[cite:f3c-webb-rfs]] Robert ruled his share of Cork until his "
        "death, about 1183.[[cite:f3c-dwb-rfs]] It was a long road from the May morning in 1169 when he had set out from Milford with his men in just three ships.[[cite:f3c-webb-rfs]]",
        "## Gerald’s farewell",
        "His nephew, Gerald of Wales, wrote of him with love and pride. ‘O excellent man,’ he wrote, ‘the true pattern of "
        "singular courage and unparalleled enterprise.’ He compared him to Marius of Rome, for no one had known better "
        "fortune, and no one had borne harder times. Gerald describes him as stout, with a handsome face, a little above "
        "the middle height, and ‘bountiful, generous, and pleasant’. Alfred Webb, writing his Irish biographies in 1878, "
        "called him the first and the bravest of that small band.[[cite:f3c-webb-rfs]]",
        "So the story that began with a prisoner set free from Cardigan ended with a lord of Cork. Of all Nest’s sons it "
        "was Robert who was first across the sea in 1169, and it is through Gerald’s pages that Wales and Ireland still "
        "remember him.",
    ],
    cy=[
        "## Arglwydd yng Nghemais",
        "Tyfodd y Geraltiaid yn fawr yn Iwerddon, ond yng ngorllewin Cymru yr oedd gwreiddiau Robert FitzStephen ei hun. Roedd "
        "yn fab i Stephen, cwnstabl castell Aberteifi yn 1136, ac i Nest, merch Rhys ap Tewdwr. Daliai diroedd yng Nghemais, "
        "yng ngogledd Sir Benfro, a dilynodd ei dad yn gwnstabl Aberteifi, a’i ddal i’r Clariaid am flynyddoedd lawer, hyd "
        "yn oed yn erbyn ymosodiad Hywel ab Owain yn 1145, nes iddo syrthio yn 1165.[[cite:f3c-dwb-rfs]]",
        "Rhoddodd dir i’r eglwys hefyd. Sefydlwyd abaty Ystrad Fflur yn 1164 ar dir a roddodd Robert i’r mynachod, a rhoddodd "
        "Lanfyrnach ar Daf i farchogion Slebets.[[cite:f3c-dwb-rfs]] Felly mae ŵyr i Rys ap Tewdwr yn sefyll wrth union "
        "ddechrau Ystrad Fflur, yr abaty lle cadwyd cronicl y Cymry yn ddiweddarach.",
        "## Teyrnas Corc",
        "Pan adawodd Harri II Iwerddon ym mis Ebrill 1172, gwnaed Robert a’i hanner brawd Maurice FitzGerald yn wardeniaid "
        "Dulyn ar y cyd.[[cite:f3c-webb-rfs]] Yn 1177 rhoddodd y brenin hen deyrnas Corc i Robert a Miles de Cogan, rhan "
        "ddeheuol Munster i’r gorllewin o Lismore, ond heb ddinas Corc ei hun.[[cite:f3c-dwb-rfs,f3c-webb-rfs]] Oddi yno "
        "aethant i’r gogledd gyda de Braose i’w osod ar Limerick, ond rhoddodd pobl Limerick eu dinas eu hunain ar dân, a "
        "throdd y cynghreiriaid yn ôl.[[cite:f3c-webb-rfs]] Bu Robert yn llywodraethu ei ran o Gorc hyd ei farw, tua "
        "1183.[[cite:f3c-dwb-rfs]] Roedd yn ffordd hir o’r bore ym mis Mai 1169 pan gychwynnodd o Aberdaugleddau gyda’i wŷr mewn dim ond tair llong.[[cite:f3c-webb-rfs]]",
        "## Ffarwél Gerallt",
        "Ysgrifennodd ei nai, Gerallt Gymro, amdano gyda chariad a balchder. ‘O ŵr rhagorol,’ meddai, ‘gwir batrwm dewrder "
        "unigryw a menter ddigymar.’ Cymharodd ef â Marius o Rufain, oherwydd ni chafodd neb well ffawd, ac ni ddioddefodd "
        "neb amserau caletach. Disgrifia Gerallt ef yn gadarn o gorff, ag wyneb glandeg, ychydig yn dalach na’r cyffredin, "
        "ac yn ‘hael, haelionus a hynaws’. Galwodd Alfred Webb, wrth ysgrifennu ei fywgraffiadau Gwyddelig yn 1878, ef yn "
        "gyntaf a dewraf y fintai fach honno.[[cite:f3c-webb-rfs]]",
        "Felly daeth yr hanes a ddechreuodd gyda charcharor a ryddhawyd o Aberteifi i ben gydag arglwydd Corc. O holl feibion "
        "Nest, Robert oedd y cyntaf dros y môr yn 1169, a thrwy dudalennau Gerallt y mae Cymru ac Iwerddon yn ei gofio o hyd.",
    ],
)

# ---------------------------------------------------------------- Prince of Wales
ADD["event:Prince of Wales"] = dict(
    en=[
        "## The ford of Montgomery",
        "The title Edward I gave his son in 1301 had first been won by Llywelyn, and it was at its height in the autumn of "
        "1267. After eleven years of war, Henry III and the papal legate, Cardinal Ottobuono, came to Shrewsbury, and after "
        "a month of talks they agreed on 25 September to terms that met Llywelyn’s wishes. On the 29th the prince of Wales "
        "did homage and swore fealty to the king at Rhyd Chwima, the ford of Montgomery. The cardinal, rejoicing at the "
        "peace, set down its terms in writing, and called Llywelyn ‘a great and puissant member of the English "
        "realm’.[[cite:f3c-lloyd-montgomery]]",
        "## What the treaty gave",
        "The first and greatest gain was the crown’s acknowledgement of Llywelyn’s right to the title of prince of Wales, "
        "confirmed to him and to his heirs. With the title came overlordship of the other Welsh lords, all but Maredudd ap "
        "Rhys, who was allowed to remain the king’s own vassal.[[cite:f3c-lloyd-montgomery]] The four cantrefs of the "
        "Perfeddwlad were given up to him, and he was to have Whittington, Kerry, Cydewain, Builth, Gwrtheyrnion and "
        "Brycheiniog, and even Maelienydd if he could show his right to it. In return he was to pay the king 25,000 marks, "
        "by instalments year by year.[[cite:f3c-lloyd-montgomery]]",
        "## Higher than any since the Normans",
        "J. E. Lloyd judged the treaty a remarkable triumph, so complete in recognising Llywelyn’s claims that it gave "
        "almost as much as Simon de Montfort had promised at Pipton. Since the coming of the Normans, he wrote, no Welsh "
        "prince had reached such a height of authority and power over the land. Llywelyn the Great had held places such as "
        "Cardigan and Montgomery, but he had never held the whole southern march from Kerry to Crickhowell, as his grandson "
        "now did, standing firm against Roger Mortimer at every point of the border.[[cite:f3c-lloyd-montgomery]]",
        "So the title Llywelyn first claimed in 1258 was, nine years later, recognised by the king of England himself, "
        "and confirmed to his heirs for ever. It was the crown of all the work of the years told on this page, from the "
        "agreement with the Scots to the fall of the king’s castles.",
    ],
    cy=[
        "## Rhyd Trefaldwyn",
        "Llywelyn a enillodd gyntaf y teitl a roddodd Edward I i’w fab yn 1301, ac roedd ar ei anterth yn hydref 1267. Wedi "
        "un mlynedd ar ddeg o ryfel, daeth Harri III a llysgennad y pab, y Cardinal Ottobuono, i Amwythig, ac wedi mis o "
        "drafod cytunasant ar 25 Medi i delerau a fodlonai Lywelyn. Ar y 29ain gwnaeth tywysog Cymru wrogaeth a thyngu llw "
        "i’r brenin yn Rhyd Chwima, rhyd Trefaldwyn. Cofnododd y cardinal, yn llawenhau yn yr heddwch, ei delerau’n "
        "ysgrifenedig, a galw Llywelyn yn ‘aelod mawr a nerthol o deyrnas Lloegr’.[[cite:f3c-lloyd-montgomery]]",
        "## Beth a roddodd y cytundeb",
        "Yr ennill cyntaf a mwyaf oedd cydnabyddiaeth y goron i hawl Llywelyn i deitl tywysog Cymru, wedi’i gadarnhau iddo ef "
        "a’i etifeddion. Gyda’r teitl daeth arglwyddiaeth ar arglwyddi eraill Cymru, pawb ond Maredudd ap Rhys, a gafodd aros "
        "yn ddeiliad i’r brenin ei hun.[[cite:f3c-lloyd-montgomery]] Ildiwyd iddo bedwar cantref y Berfeddwlad, ac roedd i "
        "gael Whittington, Ceri, Cydewain, Buellt, Gwrtheyrnion a Brycheiniog, a hyd yn oed Maelienydd pe gallai ddangos ei "
        "hawl iddi. Yn gyfnewid roedd i dalu 25,000 o farciau i’r brenin, fesul rhandaliad o flwyddyn i "
        "flwyddyn.[[cite:f3c-lloyd-montgomery]]",
        "## Yn uwch na neb er y Normaniaid",
        "Barnodd J. E. Lloyd fod y cytundeb yn fuddugoliaeth hynod, mor gyflawn wrth gydnabod hawliau Llywelyn nes iddo roi "
        "bron cymaint ag a addawsai Simon de Montfort yn Pipton. Er dyfod y Normaniaid, meddai, nid oedd yr un tywysog "
        "Cymreig wedi cyrraedd y fath uchder o awdurdod a grym dros y tir. Daliasai Llywelyn Fawr leoedd megis Aberteifi a "
        "Threfaldwyn, ond ni ddaliodd erioed yr holl ororau deheuol o Geri i Grucywel, fel y gwnâi ei ŵyr yn awr, yn sefyll yn "
        "gadarn yn erbyn Roger Mortimer ym mhob man ar y ffin.[[cite:f3c-lloyd-montgomery]]",
        "Felly cafodd y teitl a hawliodd Llywelyn gyntaf yn 1258 ei gydnabod, naw mlynedd yn ddiweddarach, gan frenin Lloegr "
        "ei hun, a’i gadarnhau i’w etifeddion am byth. Dyna goron holl waith y blynyddoedd a adroddir ar y dudalen hon, o’r "
        "cytundeb â’r Albanwyr hyd at gwymp cestyll y brenin.",
    ],
)

# ---------------------------------------------------------------- Saints trail
ADD["trail:saints"] = dict(
    en=[
        "## Kings on the pilgrim road",
        "The saints left more than their names on the map. Their churches drew pilgrims, and some of those pilgrims were "
        "kings. Cyngen, the last of the old royal line of Powys, ended his life as a pilgrim at Rome in AD 855, the first "
        "Welsh ruler known to have made that journey after Wales accepted the Roman Easter. It was Cyngen who raised the "
        "great cross in the valley of Iâl that later took the name Valle Crucis, in honour of his great-grandfather "
        "Elise.[[cite:pk-cyngen-dwb]]",
        "Hywel Dda went to Rome in AD 928, and after his pilgrimage the laws of Wales were set down, probably about AD 945 "
        "at Whitland, Tŷ Gwyn ar Daf.[[cite:k3-hywel-dwb]] Pilgrims came into Wales as well. Brut y Tywysogion records that "
        "in 1081 William, king of the Saxons, the French and the Britons, came to Menevia, St Davids, to pray as a "
        "pilgrim.[[cite:cn-brut-menevia]]",
        "## Enlli, island of the saints",
        "For the pilgrims of the north the road ended at Ynys Enlli, off the tip of Llŷn. Tradition gives Saint Cadfan the "
        "credit for founding the monastic settlement on the island. Cadfan came over from Brittany with other monks, many of "
        "them his kin, to preach, and his chief work was the clas at Tywyn in Meirionnydd, which still had an abbot in 1147 "
        "and was the mother church of all Meirionnydd south of the Dysynni.[[cite:ps-cadfan]]",
        "Twrog, it is said, came to Wales with Cadfan and became a disciple of Beuno, and it was said that he wrote the Book "
        "of Saint Beuno, the Tiboeth, which was kept at Clynnog. The church at Clynnog is said to have burned three times, "
        "and each time the book escaped the fire, cased in iron; that is how it got its name, di-boeth, ‘unburnt’. Sir "
        "Thomas Williams saw it there in 1594.[[cite:sp-twrog-lbs]]",
        "## Beuno’s country",
        "Clynnog Fawr was the greatest of Beuno’s churches, but his name is remembered right across north Wales, from "
        "Aberffraw and Trefdraeth in Anglesey to Berriew and Betws Cedewain in Powys. At Clynnog, Bedd Beuno marked his "
        "grave, Ffynnon Beuno was his healing well, and Cyff Beuno his strong oak chest, and cattle given to him were marked "
        "with Nod Beuno, a notch on the ear.[[cite:ps-beuno]]",
        "His one Life is a Welsh summary of about 1350 in the Book of the Anchorite of Llanddewi Brefi. It follows him from "
        "his birth by the Severn in Powys, through Berriew, Gwyddelwern and Holywell, where he has his place in the story of "
        "Gwenffrewi, to Clynnog, where he died. His feast is kept on 21 April, perhaps the day of his death in AD "
        "642.[[cite:ps-beuno]]",
        "## Teilo and the Book of Saint Chad",
        "In the south, Teilo’s memory is as old as any written record. The Gospel Book of Saint Chad, once at Llandaf and "
        "now at Lichfield, shows in its margins that in the ninth century Teilo was still honoured as the founder of a "
        "monastery, almost certainly Llandeilo Fawr.[[cite:ps-teilo]] Those margins record gifts of land to God and to Saint "
        "Eliud, as Teilo was also called. Rhys and the kindred of Grethi gave Trefwyddog, whose render was forty loaves and "
        "a ram in summer, and in winter forty loaves, a sow and forty sheaves, with a blessing on all who kept the "
        "gift.[[cite:bk3b-lloyd1-chad]]",
        "Teilo’s Life records that he was born near Penally, studied with Paulinus, where he came to know Dewi, and went with "
        "his followers through Cornwall to Brittany when the yellow plague came, before coming home to die in his monastery "
        "on the banks of the Tywi. His churches, chapels and holy wells, many of them in south-west Wales (Dyfed), still show his "
        "link with Llandeilo Fawr, and place-names in Cornouaille tell of his cult in Brittany.[[cite:ps-teilo]] From the "
        "Book of Chad to the Tiboeth and the Book of the Anchorite, the saints of Wales lived on in books as well as in their "
        "llannau, and every stop on this trail is a page of that long story.",
    ],
    cy=[
        "## Brenhinoedd ar lwybr y pererin",
        "Gadawodd y saint fwy na’u henwau ar y map. Denai eu heglwysi bererinion, a brenhinoedd oedd rhai o’r pererinion "
        "hynny. Daeth Cyngen, yr olaf o hen linach frenhinol Powys, â’i oes i ben yn bererin yn Rhufain yn 855 OC, y "
        "rheolwr Cymreig cyntaf y gwyddys iddo wneud y daith wedi i Gymru dderbyn y Pasg Rhufeinig. Cyngen a gododd y groes "
        "fawr yn nyffryn Iâl a gafodd wedyn yr enw Glyn y Groes, er anrhydedd i’w hen daid Elise.[[cite:pk-cyngen-dwb]]",
        "Aeth Hywel Dda i Rufain yn 928 OC, ac wedi ei bererindod gosodwyd cyfreithiau Cymru ar glawr, tua 945 OC mae’n "
        "debyg, yn Nhŷ Gwyn ar Daf.[[cite:k3-hywel-dwb]] Deuai pererinion i Gymru hefyd. Cofnoda Brut y Tywysogion i "
        "Wilym, brenin y Saeson a’r Ffrancod a’r Brythoniaid, ddod yn 1081 i Fynyw, Tyddewi, i weddïo’n "
        "bererin.[[cite:cn-brut-menevia]]",
        "## Enlli, ynys y saint",
        "I bererinion y gogledd, ar Ynys Enlli, oddi ar flaen Llŷn, y daeth y ffordd i ben. Mae traddodiad yn rhoi’r clod i "
        "Sant Cadfan am sefydlu’r gymuned fynachaidd ar yr ynys. Daeth Cadfan drosodd o Lydaw gyda mynaich eraill, llawer "
        "ohonynt yn perthyn iddo, i bregethu, a’i brif waith oedd clas Tywyn ym Meirionnydd, a oedd ag abad o hyd yn 1147 ac "
        "a oedd yn fam-eglwys i holl Feirionnydd i’r de o Ddysynni.[[cite:ps-cadfan]]",
        "Dywedir i Dwrog ddod i Gymru gyda Chadfan a dod yn ddisgybl i Feuno, a dywedid mai ef a ysgrifennodd Lyfr Sant "
        "Beuno, y Tiboeth, a gedwid yng Nghlynnog. Dywedir i eglwys Clynnog losgi deirgwaith, a bob tro dihangodd y llyfr "
        "o’r tân, mewn cas o haearn; dyna sut y cafodd ei enw, di-boeth. Gwelodd Syr Thomas Williams ef yno yn "
        "1594.[[cite:sp-twrog-lbs]]",
        "## Gwlad Beuno",
        "Clynnog Fawr oedd y bwysicaf o eglwysi Beuno, ond cofir ei enw ar draws gogledd Cymru, o Aberffraw a Threfdraeth ym "
        "Môn i Aberriw a Betws Cedewain ym Mhowys. Yng Nghlynnog, Bedd Beuno oedd yn nodi ei fedd, Ffynnon Beuno oedd ei "
        "ffynnon iacháu, a Chyff Beuno ei gist dderw gref, a nodid gwartheg a roddid iddo â Nod Beuno, hollt yn y "
        "glust.[[cite:ps-beuno]]",
        "Ei unig Fuchedd yw crynodeb Cymraeg o tua 1350 yn Llyfr Ancr Llanddewi Brefi. Mae’n ei ddilyn o’i eni ar lan Hafren "
        "ym Mhowys, trwy Aberriw, Gwyddelwern a Threffynnon, lle mae ganddo ei le yn hanes Gwenffrewi, i Glynnog, lle bu "
        "farw. Cedwir ei ŵyl ar 21 Ebrill, efallai dydd ei farw yn 642 OC.[[cite:ps-beuno]]",
        "## Teilo a Llyfr Sant Chad",
        "Yn y de, mae’r cof am Deilo cyn hyned ag unrhyw gofnod ysgrifenedig. Mae Llyfr Efengylau Sant Chad, a fu unwaith yn "
        "Llandaf ac sydd bellach yng Nghaerlwytgoed, yn dangos yn ei ymylon fod Teilo yn y nawfed ganrif yn dal i gael ei "
        "anrhydeddu fel sylfaenydd mynachlog, Llandeilo Fawr bron yn sicr.[[cite:ps-teilo]] Mae’r ymylon hynny’n cofnodi "
        "rhoddion o dir i Dduw ac i Sant Eliud, fel y gelwid Teilo hefyd. Rhoddodd Rhys a thylwyth Grethi Drefwyddog, a’i "
        "gwestfa’n ddeugain torth a hwrdd yn yr haf, ac yn y gaeaf ddeugain torth, hwch a deugain ysgub, gyda bendith ar bawb "
        "a gadwai’r rhodd.[[cite:bk3b-lloyd1-chad]]",
        "Mae Buchedd Teilo yn adrodd iddo gael ei eni ger Penalun, astudio gyda Pheulin, lle daeth i adnabod Dewi, a mynd "
        "gyda’i ddilynwyr trwy Gernyw i Lydaw pan ddaeth y fad felen, cyn dod adref i farw yn ei fynachlog ar lan Tywi. Mae "
        "ei eglwysi, ei gapeli a’i ffynhonnau sanctaidd, llawer ohonynt yn ne-orllewin Cymru, yn dangos o hyd ei gyswllt â "
        "Llandeilo Fawr, ac mae enwau lleoedd yng Nghernyw Llydaw yn sôn am ei gwlt yn Llydaw.[[cite:ps-teilo]] O Lyfr Chad "
        "i’r Tiboeth a Llyfr yr Ancr, bu saint Cymru fyw mewn llyfrau yn ogystal ag yn eu llannau, ac mae pob arhosfan ar y "
        "llwybr hwn yn dudalen o’r hanes hir hwnnw.",
    ],
)

# ---------------------------------------------------------------- Sport trail
ADD["trail:sport"] = dict(
    en=[
        "## The wizard of the wing",
        "Long before the women’s team went to the Euros, Welsh football had its first great star. Billy Meredith was born "
        "at Chirk on 28 July 1874, one of ten children. He learned the game from his teacher at Chirk school, Thomas E. "
        "Thomas, the first executive president of the Football Association of Wales, and after school he worked at the "
        "Parc Du colliery, as his father did. Football ran in the family: his brother Samuel played for Stoke City and Leyton, and won eight caps for Wales.[[cite:f3c-dwb-meredith]]",
        "He played his first game for Manchester City on 27 October 1894. In the season 1898–99 he scored 36 goals in 33 "
        "games, still a record for a winger, and in 1904 he scored the goal that won the FA Cup for City, the first "
        "Welshman to captain a Cup-winning side. With Manchester United he won the First Division in 1908 and 1911 and the "
        "Cup in 1909. He played on until 29 April 1925, when he was fifty, and in those thirty years he played 1,568 games "
        "and scored 470 goals.[[cite:f3c-dwb-meredith]]",
        "For Wales he was first choice on the right wing from 1895 to 1920, and won 48 caps. He had to wait until his last "
        "game to beat England on their own ground, 2–1 on 15 March 1920. He was a shy man, but he stood up bravely for the "
        "players, and worked to have football recognised as a profession with fair pay.[[cite:f3c-dwb-meredith]]",
        "## Peerless Jim",
        "While Meredith was winning cups in Manchester, a young man from Cardiff was making his name in the ring. Jim "
        "Driscoll was born at Newton, Cardiff, on 15 December 1880, of Irish parents. He won the bantamweight championship "
        "of England in 1906, and in 1909 he won the world featherweight championship in New York.[[cite:f3c-dwb-driscoll]]",
        "Back home he won outright the first Lord Lonsdale belt for the featherweight division, was declared British "
        "champion in 1910, and won the European title in 1912. In the First World War he served with the Welsh Horse and "
        "became chief instructor to the Army’s gymnastic staff. He died at Cardiff on 30 January "
        "1925.[[cite:f3c-dwb-driscoll]]",
        "## The Tonypandy Terror",
        "New York saw another Welsh boxer at his finest in 1937. Tommy Farr was born at Railway Terrace, Clydach Vale, on 12 "
        "March 1913, one of eight children, and he left school young to work in the mines. He learned his trade in the "
        "boxing booths of south Wales, fighting four or five times a day against all comers. It was his friend Joby Churchill, a former miner, who first sent him to Joe Gess’s booth at Tylorstown. On 22 July 1933 he became Welsh "
        "light heavyweight champion at Tonypandy. He went on to win the Welsh heavyweight title in 1936 and the British title "
        "against Ben Foord in March 1937, and then beat the former world champion Max Baer.[[cite:f3c-rct-farr]]",
        "On 30 August 1937 he fought Joe Louis for the heavyweight championship of the world at Yankee Stadium, before "
        "36,000 people, and thousands in the Rhondda stayed up to hear it on the radio at three in the morning. Farr took "
        "the champion the full fifteen rounds and lost only on points, and Louis later called him the toughest fighter he "
        "had ever met. Tommy Farr died on St David’s Day 1986, and his ashes lie with his parents at "
        "Trealaw.[[cite:f3c-rct-farr]] From Chirk to Newton and Clydach Vale, men like these are why so small a nation has "
        "won so much, and why every stop on this trail is cheered as loudly as it is.",
    ],
    cy=[
        "## Dewin yr asgell",
        "Ymhell cyn i dîm y merched fynd i’r Ewros, roedd gan bêl-droed Cymru ei seren fawr gyntaf. Ganed Billy Meredith yn "
        "y Waun ar 28 Gorffennaf 1874, un o ddeg o blant. Dysgodd y gêm gan ei athro yn ysgol y Waun, Thomas E. Thomas, "
        "llywydd gweithredol cyntaf Cymdeithas Bêl-droed Cymru, ac ar ôl gadael yr ysgol bu’n gweithio ym mhwll glo Parc Du, "
        "fel ei dad. Roedd pêl-droed yn y teulu: chwaraeodd ei frawd Samuel i Stoke City a Leyton, ac ennill wyth cap i Gymru.[[cite:f3c-dwb-meredith]]",
        "Chwaraeodd ei gêm gyntaf i Manchester City ar 27 Hydref 1894. Yn nhymor 1898–99 sgoriodd 36 gôl mewn 33 gêm, record "
        "i asgellwr o hyd, ac yn 1904 sgoriodd y gôl a enillodd Gwpan FA i City, y Cymro cyntaf i fod yn gapten ar dîm a "
        "enillodd y Cwpan. Gyda Manchester United enillodd yr Adran Gyntaf yn 1908 ac 1911 a’r Cwpan yn 1909. Daliodd ati i "
        "chwarae hyd 29 Ebrill 1925, pan oedd yn hanner cant oed, ac yn y deng mlynedd ar hugain hynny chwaraeodd 1,568 o "
        "gemau a sgorio 470 o goliau.[[cite:f3c-dwb-meredith]]",
        "I Gymru ef oedd y dewis cyntaf ar yr asgell dde o 1895 hyd 1920, ac enillodd 48 cap. Bu’n rhaid iddo aros tan ei "
        "gêm olaf i guro Lloegr ar eu tir eu hunain, 2–1 ar 15 Mawrth 1920. Dyn swil ydoedd, ond safodd yn ddewr dros y "
        "chwaraewyr, a gweithio i gael cydnabod pêl-droed yn broffesiwn â chyflog teg.[[cite:f3c-dwb-meredith]]",
        "## Jim Ddigymar",
        "Tra oedd Meredith yn ennill cwpanau ym Manceinion, roedd gŵr ifanc o Gaerdydd yn gwneud ei enw yn y sgwâr bocsio. "
        "Ganed Jim Driscoll yn Newton, Caerdydd, ar 15 Rhagfyr 1880, o rieni Gwyddelig. Enillodd bencampwriaeth pwysau bantam "
        "Lloegr yn 1906, ac yn 1909 enillodd bencampwriaeth pwysau plu’r byd yn Efrog Newydd.[[cite:f3c-dwb-driscoll]]",
        "Yn ôl gartref enillodd yn llwyr wregys cyntaf yr Arglwydd Lonsdale i’r pwysau plu, ei gyhoeddi’n bencampwr Prydain "
        "yn 1910, ac ennill teitl Ewrop yn 1912. Yn y Rhyfel Byd Cyntaf gwasanaethodd gyda’r Welsh Horse a dod yn brif "
        "hyfforddwr staff gymnasteg y Fyddin. Bu farw yng Nghaerdydd ar 30 Ionawr 1925.[[cite:f3c-dwb-driscoll]]",
        "## Terfysgwr Tonypandy",
        "Gwelodd Efrog Newydd focsiwr Cymreig arall ar ei orau yn 1937. Ganed Tommy Farr yn Railway Terrace, Cwm Clydach, ar "
        "12 Mawrth 1913, un o wyth o blant, a gadawodd yr ysgol yn ifanc i weithio yn y pyllau. Dysgodd ei grefft yn y bythod "
        "bocsio yn y de, yn ymladd bedair neu bum gwaith y dydd yn erbyn pawb a ddôi. Ei gyfaill Joby Churchill, cyn-löwr, a’i hanfonodd gyntaf i fwth Joe Gess yn Tylorstown. Ar 22 Gorffennaf 1933 daeth yn bencampwr "
        "pwysau godrwm ysgafn Cymru yn Nhonypandy. Aeth ymlaen i ennill teitl pwysau trwm Cymru yn 1936 a theitl Prydain yn "
        "erbyn Ben Foord ym mis Mawrth 1937, ac yna curo cyn-bencampwr y byd, Max Baer.[[cite:f3c-rct-farr]]",
        "Ar 30 Awst 1937 ymladdodd Joe Louis am bencampwriaeth pwysau trwm y byd yn Stadiwm Yankee, o flaen 36,000 o bobl, ac "
        "arhosodd miloedd yn y Rhondda ar eu traed i wrando arni ar y radio am dri o’r gloch y bore. Aeth Farr y pymtheg "
        "rownd lawn gyda’r pencampwr a cholli ar bwyntiau yn unig, a dywedodd Louis wedyn mai ef oedd yr ymladdwr caletaf a "
        "wynebodd erioed. Bu farw Tommy Farr ar Ddydd Gŵyl Dewi 1986, ac mae ei lwch gyda’i rieni yn "
        "Nhrealaw.[[cite:f3c-rct-farr]] O’r Waun i Newton a Chwm Clydach, dynion fel y rhain yw’r rheswm pam fod cenedl mor "
        "fach wedi ennill cymaint, a pham y cymeradwyir pob arhosfan ar y llwybr hwn mor uchel.",
    ],
)

# ---------------------------------------------------------------- St Asaph
ADD["town:town-st-asaph"] = dict(
    en=[
        "## Asaph and the first bishops",
        "Bishop Dafydd and his bridge stood at the end of a long line of bishops that reached back to Asaph himself. Asaph "
        "was a native of north Wales, known for his holiness, and when he died in AD 596 he was buried in his church, which "
        "had probably been rebuilt in stone in his time. His resting place made the church famous for its holiness, and "
        "helped it to prosper.[[cite:f3c-lewis-stasaph2]]",
        "Lewis notes that the records of Asaph’s successors for nearly five hundred years are lost, though the church itself lived on: in 1016 it began to be rebuilt in stone, chiefly with gifts from King Ethelred and the Archbishop of Canterbury, and Canute completed the work. Yet the Welsh chronicles "
        "say that the bishop of St Asaph was among the bishops who met Augustine in AD 601, and a bishop of St Asaph is said "
        "to have helped Hywel Dda to make his laws. Wynne’s History of Wales names a bishop Chebur, who went to Rome in AD "
        "940 with the learned men sent to ask the Pope to approve the laws of Hywel.[[cite:f3c-lewis-stasaph2]]",
        "## Owain Gwynedd at Cil Owain",
        "St Asaph stood on the road of armies. When Henry II invaded north Wales in 1157, Owain Gwynedd camped his forces for "
        "a time at a hamlet in this parish, called ever after Cil Owain, ‘Owain’s retreat’. As the enemy drew near he moved "
        "to a stronger position at Bryn-y-Pin, five miles west of the city, and from there he came down again and again to "
        "fight the English.[[cite:f3c-lewis-stasaph2]]",
        "The bishops shared the fortunes of their people. Reyner, bishop in 1188, went with Archbishop Baldwin when he "
        "preached the crusade through Wales. In 1241 the bishops of Bangor and St Asaph signed for Dafydd ap Llywelyn, "
        "prince of North Wales, the peace he made with Henry III at Alnet on the Elwy, near the city. When war came again in "
        "1247 both bishops stood with their own countrymen. Their churches were destroyed and their lands laid waste, and "
        "they were left to live on alms; the bishop of St Asaph went to Osney Abbey at Oxford, where he soon "
        "died.[[cite:f3c-lewis-stasaph2]]",
        "## The cathedral rebuilt",
        "In 1249 Anian, or Einion, became bishop. His second successor, also called Anian, had been a Dominican friar of "
        "Nannau, and so the Welsh called him y Brawd Du o Nannau, ‘the black friar of Nannau’. In 1271 he won for his church "
        "a hundred acres at St Martin’s from John Fitz Alan, lord of Oswestry, for which he gave each Midsummer a pair of "
        "gilt spurs, and in 1278 Gruffudd Fychan, lord of Iâl, gave the bishops the manor of "
        "Llandegla.[[cite:f3c-lewis-stasaph2]]",
        "In the war of 1282 the cathedral and the houses of the clergy were burned to the ground by English forces. Anian "
        "wished to move his seat to Rhuddlan, where the castle could protect it, and Edward I offered a site and a thousand "
        "marks for the building. But the move was never made, perhaps because no one would leave the place that held the "
        "ashes of Saint Asaph, and in 1284 the building that forms the main part of today’s cathedral was "
        "raised.[[cite:f3c-lewis-stasaph2]] So the church on the Elwy stayed where Cyndeyrn and Asaph had founded it, and "
        "it stands there still, the heart of one of the smallest cities in Britain, where William Morgan would one day be "
        "bishop.",
    ],
    cy=[
        "## Asaff a’r esgobion cyntaf",
        "Safai’r Esgob Dafydd a’i bont ar ddiwedd llinach hir o esgobion a ymestynnai’n ôl at Asaff ei hun. Brodor o ogledd "
        "Cymru oedd Asaff, yn enwog am ei sancteiddrwydd, a phan fu farw yn 596 OC fe’i claddwyd yn ei eglwys, a ailgodwyd o "
        "garreg yn ei amser ef mae’n debyg. Gwnaeth ei orffwysfa’r eglwys yn enwog am ei sancteiddrwydd, a’i helpu i "
        "ffynnu.[[cite:f3c-lewis-stasaph2]]",
        "Noda Lewis fod cofnodion olynwyr Asaff am bron i bum can mlynedd wedi’u colli, er i’r eglwys ei hun fyw ymlaen: yn 1016 dechreuwyd ei hailgodi o garreg, yn bennaf â rhoddion y Brenin Ethelred ac Archesgob Caergaint, a Canute a gwblhaodd y gwaith. Eto dywed y croniclau Cymreig fod "
        "esgob Llanelwy ymhlith yr esgobion a gyfarfu ag Awstin yn 601 OC, a dywedir i esgob Llanelwy helpu Hywel Dda i lunio "
        "ei gyfreithiau. Mae History of Wales Wynne yn enwi esgob o’r enw Chebur, a aeth i Rufain yn 940 OC gyda’r gwŷr "
        "dysgedig a anfonwyd i ofyn i’r Pab gymeradwyo cyfreithiau Hywel.[[cite:f3c-lewis-stasaph2]]",
        "## Owain Gwynedd yng Nghil Owain",
        "Safai Llanelwy ar ffordd y byddinoedd. Pan ymosododd Harri II ar ogledd Cymru yn 1157, gwersyllodd Owain Gwynedd ei "
        "luoedd am gyfnod mewn treflan yn y plwyf hwn, a elwir byth wedyn yn Gil Owain. Wrth i’r gelyn nesáu symudodd i "
        "safle cryfach ym Mryn-y-Pin, bum milltir i’r gorllewin o’r ddinas, ac oddi yno disgynnai dro ar ôl tro i ymladd â’r "
        "Saeson.[[cite:f3c-lewis-stasaph2]]",
        "Rhannai’r esgobion ffawd eu pobl. Aeth Reyner, esgob yn 1188, gyda’r Archesgob Baldwin pan bregethodd y groesgad "
        "drwy Gymru. Yn 1241 llofnododd esgobion Bangor a Llanelwy dros Ddafydd ap Llywelyn, tywysog Gogledd Cymru, yr "
        "heddwch a wnaeth â Harri III yn Alnet ar Elwy, ger y ddinas. Pan ddaeth rhyfel eto yn 1247 safodd y ddau esgob gyda’u "
        "cydwladwyr. Dinistriwyd eu heglwysi a diffeithiwyd eu tiroedd, a gadawyd hwy i fyw ar elusen; aeth esgob Llanelwy i "
        "abaty Osney yn Rhydychen, lle bu farw’n fuan.[[cite:f3c-lewis-stasaph2]]",
        "## Ailgodi’r eglwys gadeiriol",
        "Yn 1249 daeth Anian, neu Einion, yn esgob. Bu ei ail olynydd, Anian hefyd, yn frawd Dominicaidd o Nannau, ac felly "
        "galwai’r Cymry ef y Brawd Du o Nannau. Yn 1271 enillodd i’w eglwys gan erw yn St Martin’s gan John Fitz Alan, "
        "arglwydd Croesoswallt, gan roi am hynny bâr o ysbardunau euraid bob Gŵyl Ifan, ac yn 1278 rhoddodd Gruffudd Fychan, "
        "arglwydd Iâl, faenor Llandegla i’r esgobion.[[cite:f3c-lewis-stasaph2]]",
        "Yn rhyfel 1282 llosgwyd yr eglwys gadeiriol a thai’r clerigwyr i’r llawr gan luoedd Seisnig. Dymunai Anian symud ei "
        "sedd i Ruddlan, lle gallai’r castell ei hamddiffyn, a chynigiodd Edward I safle a mil o farciau at yr adeiladu. Ond "
        "ni symudwyd erioed, efallai am na fynnai neb adael y lle a gadwai lwch Sant Asaff, ac yn 1284 codwyd yr adeilad sy’n "
        "brif ran yr eglwys gadeiriol heddiw.[[cite:f3c-lewis-stasaph2]] Felly arhosodd yr eglwys ar Elwy lle sefydlodd "
        "Cyndeyrn ac Asaff hi, ac yno y saif o hyd, calon un o ddinasoedd lleiaf Prydain, lle byddai William Morgan un dydd "
        "yn esgob.",
    ],
)

# ---------------------------------------------------------------- Cynfelyn
ADD["person:cynfelyn"] = dict(
    en=[
        "## Barley and the horse",
        "The Welsh pedigree remembers his name, but his own coins still speak for him. A gold stater of Cunobelinus, struck "
        "between about AD 8 and AD 41 and recorded by the Portable Antiquities Scheme, carries an ear of barley with the "
        "letters CA and MV, for Camulodunum, and on the other side a horse with the letters CVNO, for the king "
        "himself.[[cite:cn-pas-cunobelinus]]",
        "His sons struck coins too. In November 2019 a gold stater was found near Newbury bearing both CVNO and CARAT, and "
        "it showed that the coins marked CARA belonged to Caratacus, the son of Cunobelinus. It sold for £88,000, a record "
        "for a coin of Iron Age Britain. The silver coins of Caratacus show a head in a lion skin and an "
        "eagle.[[cite:cn-atg-caratacus]] The lion skin is the dress of Hercules, and a coin of his with Hercules and the "
        "letters CARA can still be seen.[[cite:g62-er-caratacus]]",
        "## The coming of Claudius",
        "J. E. Lloyd shows from the coins that Cunobelinus ruled the south-east of Britain for a long time from his capital, "
        "Camulodunum, ‘a powerful, wealthy ruler’. He is last heard of in AD 40, when he drove out his son Amminius, and his "
        "death must have brought great confusion; that, Lloyd judged, was ‘the moment chosen by the Romans’. In AD 43 an army "
        "of four legions, the Second Augusta, the Ninth, the Fourteenth and the Twentieth, with a great body of auxiliaries, "
        "not less than 50,000 men, crossed under Aulus Plautius.[[cite:g43-lloyd-claudius]]",
        "Cassius Dio tells what followed. Plautius ‘first defeated Caratacus and then Togodumnus, the sons of Cynobellinus, "
        "who was dead’. At one river he sent over German troops who could swim in full armour, and still the Britons fought "
        "again the next day, before they fell back to the Thames, where Togodumnus soon perished. The emperor Claudius came "
        "in person, with elephants among the equipment gathered for the war, and took ‘Camulodunum, the capital of "
        "Cynobellinus’, having spent only sixteen days in Britain.[[cite:ro-dio60]] Camulodunum became the centre of the new "
        "Roman province, with a temple to the deified Claudius and a colony of old soldiers.[[cite:g43-lloyd-claudius]]",
        "## Cynfelyn’s son in Wales",
        "The fall of Camulodunum did not end the fight of Cynfelyn’s house. Caratacus went west, and for some three years he "
        "led the Silures and the Ordovices of Wales against Rome. The name Caer Caradog, borne by hill-forts in southern "
        "Shropshire, may keep a faint memory of that struggle. In AD 47 Plautius went home, and Ostorius Scapula, who took his place, struck at the Decangi and came almost to the shores of the Irish Sea. In AD 51 Caratacus was beaten at a hill-fort of the Ordovices, "
        "guarded by a river, whose place can no longer be known for certain: the Gaer Ditches near Clun, Coxwall Knoll, Cefn "
        "Carnedd near Llanidloes and the Breiddin have all been put forward.[[cite:g37-lloyd-conquest]]",
        "He was taken to Rome, and there Claudius pardoned him.[[cite:g62-er-caratacus]] The war did not end with him. The "
        "Silures fought on, and it took Rome ‘an obstinate struggle of rather more than thirty years’ to bring the western "
        "peoples under its rule.[[cite:g37-lloyd-conquest]] So the king of Camulodunum, Cynfelyn in the Welsh Brut, is "
        "remembered in Wales above all as the father of Caradog, whose stand in the hills of Wales is told in the full story "
        "below.",
    ],
    cy=[
        "## Yr haidd a’r march",
        "Mae’r ach Gymreig yn cofio ei enw, ond mae ei ddarnau arian ei hun yn dal i siarad drosto. Mae stater aur o eiddo "
        "Cunobelinus, a fathwyd rhwng tua 8 OC a 41 OC ac a gofnodwyd gan y Cynllun Hynafiaethau Cludadwy, yn dwyn tywysen "
        "o haidd gyda’r llythrennau CA ac MV, am Camulodunum, ac ar yr ochr arall farch gyda’r llythrennau CVNO, am y brenin "
        "ei hun.[[cite:cn-pas-cunobelinus]]",
        "Bathodd ei feibion arian hefyd. Ym mis Tachwedd 2019 cafwyd stater aur ger Newbury yn dwyn CVNO a CARAT ill dau, a "
        "dangosodd mai i Garatacus, mab Cunobelinus, y perthynai’r darnau a nodwyd CARA. Fe’i gwerthwyd am £88,000, record am "
        "ddarn arian o Brydain Oes yr Haearn. Mae darnau arian Caratacus yn dangos pen mewn croen llew ac eryr.[[cite:cn-atg-caratacus]] "
        "Croen y llew yw gwisg Ercwlff, a gellir gweld o hyd ddarn o’i eiddo gydag Ercwlff a’r llythrennau "
        "CARA.[[cite:g62-er-caratacus]]",
        "## Dyfodiad Clawdiws",
        "Dengys J. E. Lloyd o’r darnau arian fod Cunobelinus wedi rheoli de-ddwyrain Prydain am amser hir o’i brifddinas, "
        "Camulodunum, ‘rheolwr nerthol a chyfoethog’. Clywir amdano ddiwethaf yn 40 OC, pan yrrodd ei fab Amminius ymaith, a "
        "rhaid bod ei farw wedi peri dryswch mawr; dyna, barnai Lloyd, ‘yr adeg a ddewisodd y Rhufeiniaid’. Yn 43 OC croesodd "
        "byddin o bedair lleng, yr Ail Augusta, y Nawfed, y Bedwaredd ar Ddeg a’r Ugeinfed, gyda llu mawr o filwyr cynorthwyol, "
        "dim llai na 50,000 o wŷr, dan Aulus Plautius.[[cite:g43-lloyd-claudius]]",
        "Mae Cassius Dio yn adrodd yr hyn a ddilynodd. Trechodd Plautius ‘yn gyntaf Garatacus ac yna Togodumnus, meibion "
        "Cynobellinus, a oedd wedi marw’. Wrth un afon anfonodd drosodd filwyr Almaenig a fedrai nofio yn eu harfwisg lawn, ac "
        "eto ymladdodd y Brythoniaid drachefn drannoeth, cyn cilio at afon Tafwys, lle trengodd Togodumnus yn fuan. Daeth yr "
        "ymerawdwr Clawdiws ei hun, gydag eliffantod ymhlith y cyfarpar a gasglwyd i’r rhyfel, a chipio ‘Camulodunum, "
        "prifddinas Cynobellinus’, wedi treulio dim ond un diwrnod ar bymtheg ym Mhrydain.[[cite:ro-dio60]] Daeth Camulodunum "
        "yn ganolfan y dalaith Rufeinig newydd, gyda theml i’r duw Clawdiws a gwladfa o hen filwyr.[[cite:g43-lloyd-claudius]]",
        "## Mab Cynfelyn yng Nghymru",
        "Ni ddaeth cwymp Camulodunum â brwydr tŷ Cynfelyn i ben. Aeth Caratacus tua’r gorllewin, ac am ryw dair blynedd bu’n "
        "arwain Silwriaid ac Ordoficiaid Cymru yn erbyn Rhufain. Efallai fod yr enw Caer Caradog, a roddir i fryngaerau yn ne "
        "Swydd Amwythig, yn cadw cof gwan am y frwydr honno. Yn 47 OC aeth Plautius adref, a tharodd Ostorius Scapula, a ddaeth yn ei le, ar y Decangi a dod bron hyd at lannau Môr Iwerddon. Yn 51 OC trechwyd Caratacus mewn bryngaer o eiddo’r Ordoficiaid, wedi’i "
        "gwarchod gan afon, na ellir bellach wybod ei lle i sicrwydd: cynigiwyd Gaer Ditches ger Clun, Coxwall Knoll, Cefn "
        "Carnedd ger Llanidloes a’r Breiddin i gyd.[[cite:g37-lloyd-conquest]]",
        "Aed ag ef i Rufain, ac yno rhoddodd Clawdiws bardwn iddo.[[cite:g62-er-caratacus]] Ni ddaeth y rhyfel i ben gydag "
        "ef. Ymladdodd y Silwriaid ymlaen, a chymerodd ‘frwydr ystyfnig o ychydig dros ddeng mlynedd ar hugain’ i Rufain ddod "
        "â phobloedd y gorllewin dan ei rheolaeth.[[cite:g37-lloyd-conquest]] Felly cofir brenin Camulodunum, Cynfelyn yn y "
        "Brut Cymraeg, yng Nghymru yn anad dim fel tad Caradog, yr adroddir hanes ei safiad ym mryniau Cymru yn y stori lawn "
        "isod.",
    ],
)
