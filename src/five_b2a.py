"""Five-minute top-ups, batch b2a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f2a-nmw-holt", ("Amgueddfa Cymru", "Amgueddfa Cymru"),
   "Roman glazed pottery from North Wales",
   ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
   ("Holt supplied the legionary fortress at Chester with pottery and building materials; its main production was "
    "between AD 87 and AD 135, when the fortress was rebuilt, and probably went on into the 3rd century; glazed wares, "
    "rare in Roman Britain, were made in small numbers at Holt and Caerleon, dipped in a lead-oxide glaze and fired on a "
    "prop inside a sealed clay box, a saggar; an antefix from Holt bears the stamp LEG XX with a wild boar and a "
    "standard; Mr Acton found a pottery kiln at Holt before the First World War.",
    "Roedd Holt yn cyflenwi crochenwaith a deunyddiau adeiladu i gaer y lleng yng Nghaer; roedd y prif gynhyrchu rhwng "
    "87 OC a 135 OC, pan ailadeiladwyd y gaer, ac mae’n debyg iddo barhau i’r 3edd ganrif; gwnaed llestri gwydrog, prin "
    "ym Mhrydain Rufeinig, mewn niferoedd bychain yn Holt ac yng Nghaerllion, wedi’u trochi mewn gwydredd ocsid plwm a’u "
    "tanio ar bropyn mewn blwch clai caeedig, saggar; mae antefix o Holt yn dwyn stamp LEG XX gyda baedd gwyllt a "
    "lluman; cafodd Mr Acton hyd i odyn grochenwaith yn Holt cyn y Rhyfel Byd Cyntaf."),
   "https://museum.wales/articles/1327/Roman-glazed-pottery-from-North-Wales")

_c("f2a-uefa-nl", ("UEFA", "UEFA"),
   "Wales 0-3 Netherlands: Vivianne Miedema scores 100th international goal as Oranje start in style at Women's EURO 2025",
   ("UEFA, Mark Pitman, 5 July 2025", "UEFA, Mark Pitman, 5 Gorffennaf 2025"),
   ("Saturday 5 July 2025 at the Allmend Stadion Luzern: Wales, debutants at the tournament, lost 3–0 after a "
    "defensively solid opening half, conceding just before half-time; Jess Fishlock, at 38, became the second-oldest "
    "player to make a Women’s EURO debut; Rhian Wilkinson said the team really stepped up in the last 20 or 25 minutes.",
    "Dydd Sadwrn 5 Gorffennaf 2025 yn yr Allmend Stadion yn Luzern: collodd Cymru, ar eu tro cyntaf yn y twrnamaint, "
    "o 3–0 ar ôl hanner cyntaf cadarn yn amddiffynnol, gan ildio ychydig cyn hanner amser; Jess Fishlock, yn 38 oed, "
    "oedd yr ail chwaraewr hynaf i chwarae am y tro cyntaf mewn EURO Merched; dywedodd Rhian Wilkinson i’r tîm godi "
    "eu gêm yn wirioneddol yn yr 20 neu 25 munud olaf."),
   "https://www.uefa.com/womenseuro/news/029b-1e2a4ac974dc-ced50f33df54-1000--wales-0-3-netherlands-vivianne-miedema-scores-100th-inte")

_c("f2a-uefa-eng", ("UEFA", "UEFA"),
   "England 6-1 Wales: holders turn on style to sweep into Women's EURO quarter-finals",
   ("UEFA, Mark Pitman, 13 July 2025", "UEFA, Mark Pitman, 13 Gorffennaf 2025"),
   ("Sunday 13 July 2025 at the Arena St.Gallen: England 6, Wales 1; Hannah Cain scored for Wales in the 76th minute "
    "after Jess Fishlock carried the ball from just inside the England half and played a weighted pass; Wales fans "
    "travelled to Switzerland in their thousands, and the captain Angharad James thanked them, saying the team had "
    "heard them; Rhian Wilkinson said Wales were not quite ready yet but had to start somewhere; the squad had inspired "
    "a generation of players, and the progress would be felt across Welsh women’s football for years; England went "
    "through from Group D.",
    "Dydd Sul 13 Gorffennaf 2025 yn Arena St.Gallen: Lloegr 6, Cymru 1; sgoriodd Hannah Cain i Gymru yn y 76fed munud "
    "ar ôl i Jess Fishlock gario’r bêl o ychydig y tu mewn i hanner Lloegr a rhoi pas berffaith; teithiodd cefnogwyr "
    "Cymru i’r Swistir yn eu miloedd, a diolchodd y capten Angharad James iddynt, gan ddweud bod y tîm wedi eu clywed; "
    "dywedodd Rhian Wilkinson nad oedd Cymru’n hollol barod eto ond bod rhaid dechrau yn rhywle; roedd y garfan wedi "
    "ysbrydoli cenhedlaeth o chwaraewyr, a byddai’r cynnydd i’w deimlo ar draws pêl-droed merched Cymru am flynyddoedd; "
    "aeth Lloegr drwodd o Grŵp D."),
   "https://www.uefa.com/womenseuro/news/029b-1e3a9e5873ed-6b2cf153355f-1000--england-6-1-wales-holders-turn-on-style-to-sweep-into-wo")

_c("f2a-faw-slovakia", ("FAW", "CBDC"),
   "Cymru set-up EURO play-off final match against ROI",
   ("Football Association of Wales, 29 October 2024", "Cymdeithas Bêl-droed Cymru, 29 Hydref 2024"),
   ("Slovakia won the first leg 2–1; in the second leg in Cardiff Jess Fishlock levelled the tie shortly before "
    "half-time, set up by Angharad James, extra time was needed, and Ceri Holland scored the winner; Cymru won 2–0 on "
    "the night and 3–2 on aggregate, to meet the Republic of Ireland in the play-off final.",
    "Enillodd Slofacia’r cymal cyntaf o 2–1; yn yr ail gymal yng Nghaerdydd unionodd Jess Fishlock y sgôr ychydig cyn "
    "hanner amser, wedi i Angharad James ei chreu, bu angen amser ychwanegol, a sgoriodd Ceri Holland y gôl fuddugol; "
    "enillodd Cymru o 2–0 ar y noson a 3–2 dros y ddau gymal, i gwrdd â Gweriniaeth Iwerddon yn y rownd derfynol."),
   "https://faw.cymru/?p=19971")

_c("f2a-lloyd2-1157", ("Lloyd", "Lloyd"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 496–498",
   ("J. E. Lloyd, Longmans, Green (2nd edition, 1912)", "J. E. Lloyd, Longmans, Green (ail argraffiad, 1912)"),
   ("Owain posted himself at Basingwerk, the old stronghold at the northern end of Wat’s Dyke that barred the road to "
    "Rhuddlan, while his sons Dafydd and Cynan held the great wood to the west, on the higher ground as far south as "
    "Hawarden; Henry sent his main army along the coast and led light troops into the forest himself; MS C of Brut y "
    "Tywysogion has ‘Koet Kennadlaoc’, probably for Pennardd Alaog, Hawarden; Gerald, the Chester annals and Jocelyn of "
    "Brakelond place the fight near Coleshill, and Powel and the Gwentian Brut have ‘Coed Eulo’; Gerald tells of a "
    "greyhound that guarded the body of its master, a young Welshman slain in the battle, for more than a week.",
    "Safodd Owain yn Ninas Basing, yr hen gadarnle ym mhen gogleddol Clawdd Wat a gaeai’r ffordd i Ruddlan, tra daliai "
    "ei feibion Dafydd a Chynan y goedwig fawr i’r gorllewin, ar y tir uchel cyn belled i’r de â Phenarlâg; anfonodd "
    "Harri ei brif fyddin ar hyd yr arfordir ac arwain milwyr ysgafn i’r goedwig ei hun; mae llawysgrif C o Frut y "
    "Tywysogion yn rhoi ‘Koet Kennadlaoc’, am Bennardd Alaog, Penarlâg, mae’n debyg; mae Gerallt, annalau Caer a "
    "Jocelyn o Brakelond yn gosod y frwydr ger Cwnsyllt, a Powel a Brut Gwent yn rhoi ‘Coed Eulo’; mae Gerallt yn sôn "
    "am filgi a warchododd gorff ei feistr, Cymro ifanc a laddwyd yn y frwydr, am fwy nag wythnos."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")

_c("f2a-lloyd2-1256", ("Lloyd", "Lloyd"),
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 716–717",
   ("J. E. Lloyd, Longmans, Green (2nd edition, 1912)", "J. E. Lloyd, Longmans, Green (ail argraffiad, 1912)"),
   ("At the end of 1256 there was a revolution in the Middle Country: Edward had visited Chester and his castles of "
    "Diserth and Degannwy that summer; after he left, the Welsh of the four cantrefs, under the harsh rule of Geoffrey "
    "Langley, rose and called the prince of Gwynedd to their aid; Llywelyn crossed the Conwy and within one week had "
    "extended Gwynedd to its old bounds, carrying his arms almost as far as Chester itself; the winter was wet and "
    "stormy.",
    "Ar ddiwedd 1256 bu chwyldro yn y Berfeddwlad: roedd Edward wedi ymweld â Chaer a’i gestyll yn Nyserth a Degannwy "
    "yr haf hwnnw; wedi iddo adael, cododd Cymry’r pedwar cantref, dan reolaeth galed Geoffrey Langley, a galw tywysog "
    "Gwynedd i’w cynorthwyo; croesodd Llywelyn afon Conwy ac o fewn wythnos roedd wedi estyn Gwynedd i’w hen ffiniau, "
    "gan ddwyn ei arfau bron hyd at Gaer ei hun; gaeaf gwlyb a stormus oedd hi."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")

_c("f2a-lewis-stissells", ("Lewis 1849", "Lewis 1849"),
   "Issel’s, St. (St. Issell), in A Topographical Dictionary of Wales",
   ("Samuel Lewis (1849), British History Online", "Samuel Lewis (1849), British History Online"),
   ("A parish with Saundersfoot of 1,552 people; steep hills and deep wooded dingles in contrast to the coal-mines; "
    "Hean Castle, once of the Wogans of Wiston, on a wooded hill with wide sea views; Kilgetty, birthplace of the late "
    "Lord Milford; a few families came in summer for quiet, preferring its inns to the gaieties of Tenby, and the sands "
    "were good for sea-bathing; shells on the beach and fossils in the mines, among them the ‘turtle’ or ‘scorpion’ "
    "stone, which took a fine polish; anthracite of ninety-five per cent carbon, with ironstone and limestone, the "
    "ironstone once worked by the Penbrey Iron Company; the harbour company of 1829, its tramways to the collieries of "
    "St Issell’s and Begelly; the 1846 act for the Tenby, Saundersfoot and South Wales railway, not yet begun; John "
    "Jones’s bequest of £300 in 1712 to teach fifteen poor boys and fifteen girls, now supporting a National school in "
    "the churchyard; three Sunday schools; the church romantically set in one of the wooded dells, with a square "
    "embattled tower seen above the wood.",
    "Plwyf, gyda Saundersfoot, o 1,552 o bobl; bryniau serth a phantiau coediog dwfn yn wrthgyferbyniad i’r pyllau glo; "
    "Hean Castle, a fu gynt yn eiddo i deulu Wogan o Gas-wis, ar fryn coediog â golygfeydd eang dros y môr; Kilgetty, "
    "man geni’r diweddar Arglwydd Milford; deuai ambell deulu yn yr haf am lonyddwch, gan ffafrio’i thafarnau i "
    "rialtwch Dinbych-y-pysgod, ac roedd y traethau’n dda i ymdrochi; cregyn ar y traeth a ffosilau yn y pyllau, yn eu "
    "plith y garreg ‘crwban’ neu ‘sgorpion’, a gymerai sglein hardd; glo carreg o naw deg pump y cant o garbon, gyda "
    "mwyn haearn a chalchfaen, y mwyn haearn wedi’i weithio gynt gan Gwmni Haearn Pen-bre; cwmni’r harbwr o 1829, a’i "
    "dramffyrdd i lofeydd Llanusyllt a Begeli; deddf 1846 rheilffordd Dinbych-y-pysgod, Saundersfoot a De Cymru, heb "
    "ei dechrau eto; cymynrodd John Jones o £300 yn 1712 i ddysgu pymtheg o fechgyn a phymtheg o ferched tlawd, bellach "
    "yn cynnal ysgol Genedlaethol yn y fynwent; tair ysgol Sul; yr eglwys yn rhamantus mewn pant coediog, a’i thŵr "
    "sgwâr â bylchfuriau i’w weld uwchben y coed."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp440-443")

_c("f2a-rafbu-jantzen", ("RAF Beach Units", "Unedau Traeth yr RAF"),
   "Exercise Jantzen",
   ("RAF Beach Units history site, from the units’ records and the observer’s report to the Air Ministry",
    "Gwefan hanes Unedau Traeth yr RAF, o gofnodion yr unedau ac adroddiad y sylwedydd i’r Weinyddiaeth Awyr"),
   ("Exercise Jantzen in South Wales, summer 1943: D-Day of the exercise 22 July, ending 5 August; troops and vessels "
    "loaded at Port Talbot, Swansea and Tenby, and landed on the beaches north of Tenby, at Saundersfoot; its object "
    "was to practise beach maintenance, including an Advanced Landing Ground; Nos. 5 and 6 Beach Groups with RAF Beach "
    "Units; landing craft and barges, 36 coasters and 16 Alligator amphibians; for want of landing craft many units "
    "came to the beach by road.",
    "Ymarfer Jantzen yn ne Cymru, haf 1943: diwrnod glanio’r ymarfer 22 Gorffennaf, gan orffen 5 Awst; llwythwyd "
    "milwyr a llongau ym Mhort Talbot, Abertawe a Dinbych-y-pysgod, a glaniwyd ar y traethau i’r gogledd o "
    "Ddinbych-y-pysgod, yn Saundersfoot; ei nod oedd ymarfer cynnal byddin ar draeth, gan gynnwys maes glanio "
    "blaen; Grwpiau Traeth rhif 5 a 6 gydag Unedau Traeth yr RAF; badau a cheiliogod glanio, 36 o longau arfordir ac "
    "16 o gerbydau amffibiaid Alligator; am fod badau glanio’n brin daeth llawer o unedau i’r traeth ar y ffordd."),
   "https://rafbeachunits.info/exercises/jantzen/")


# ---------------------------------------------------------------- Castles trail
ADD["trail:castles"] = dict(
    en=[
        "## A prince’s gatehouse at Criccieth",
        "Dolwyddelan, Dolbadarn and Castell y Bere guarded the passes of the mountains, but the princes built by the sea as well. Criccieth Castle was begun by Llywelyn ap Iorwerth in the 1230s, and its twin-towered gatehouse used the newest military ideas of the day. It stood as a proud statement of his power as the foremost native ruler in Wales.[[cite:cr-cadw-lp]]",
        "The first mention of it comes in Brut y Tywysogyon, under the year 1239, and his grandson Llywelyn ap Gruffudd added the outer ward with its two strong towers. After Edward I took it in 1283 his masons repaired and rebuilt it, and remodelled the north tower so that a stone-throwing engine could stand on its roof. About 1359 Syr Hywel y Fwyall became its first Welsh constable, and in 1403 the forces of Owain Glyndŵr laid siege to it.[[cite:cr-cadw-lp]]",
        "## Kidwelly, won and won again",
        "In the south the Welsh fought for the castles of the March again and again. Kidwelly, on its bluff above the Gwendraeth Fach, was founded about 1106 by Bishop Roger of Salisbury. It came back into Welsh hands under the Lord Rhys about 1159, and Rhys is said to have built a castle here in 1190. Rhys Gryg won it again in 1215, and Llywelyn the Great in 1231.[[cite:kw-cadw-lb]]",
        "Its great south gatehouse was begun in the early 1300s and was still unfinished in 1403, when Henry Dwnn besieged the castle in the name of Glyndŵr; it was completed only in 1422. Cadw counts Kidwelly among the finest castles in Wales.[[cite:kw-cadw-lb]]",
        "## Owain’s court at Harlech",
        "By 1403 the great castles of Edward I were lonely outposts in a land that had risen with Owain. An inventory taken at Harlech that June found just three shields, eight helmets, six lances and four guns. After long sieges Harlech and Aberystwyth fell to the Welsh, probably in the last months of 1404.[[cite:ha-tay-glyndwr]]",
        "Harlech then became the home of Owain’s court and family, and with Machynlleth one of the two places where he called his parliaments. By tradition he was crowned Prince of Wales before envoys of Scotland, France and Spain, and Harlech is perhaps the more likely place. The Welsh garrison held out through 1408 and into 1409 under heavy cannon fire, and one great English gun, called ‘the king’s daughter’, burst. Harlech seems to have fallen early in February 1409, from want of supplies and exhaustion as much as from the guns.[[cite:ha-tay-glyndwr]]",
        "A harness ornament bearing Glyndŵr’s arms was found at the castle in 1923, and it is kept today by the National Museum of Wales.[[cite:ha-tay-glyndwr]]",
        "## Raglan and the last sieges",
        "Later castles were palaces as much as fortresses, and one of the grandest was built by Welshmen. About 1435 Sir William ap Thomas, who had fought in the French wars, began Raglan, and from 1461 his son William Herbert raised a lavish new castle around its courts.[[cite:lp-rhaglan-coflein]] The poet Dafydd Llwyd praised its ‘hundred rooms filled with festive fare’, and the young Harri Tudur was brought up within its walls.[[cite:gl-raglan-cadw]]",
        "The castles had one last war to fight. In the Civil War Raglan was besieged for ten weeks in 1646.[[cite:lp-rhaglan-coflein]] Harlech was held for the king by its constable, Colonel William Owen of Brogyntyn, and when its garrison surrendered to Major-General Thomas Mytton on 15 March 1647 it was the last royalist stronghold of all to be lost. Its fall marked the end of the war.[[cite:ha-tay-civil]] At Pembroke, the castle given to Jasper Tudor in 1454, a siege of two months in 1648 ended with the towers of the south front blown open with gunpowder.[[cite:pb-trust-timeline]] From Criccieth to Pembroke, each of these walls is a record of somebody trying to take Wales or to hold it, and of the Welsh who would not let it go.",
    ],
    cy=[
        "## Porthdy tywysog yng Nghricieth",
        "Gwarchodai Dolwyddelan, Dolbadarn a Chastell y Bere fylchau’r mynyddoedd, ond codai’r tywysogion gestyll ger y môr hefyd. Dechreuwyd Castell Cricieth gan Lywelyn ap Iorwerth yn y 1230au, ac roedd ei borthdy â dau dŵr yn defnyddio syniadau milwrol diweddaraf y dydd. Safai’n ddatganiad balch o’i rym fel prif reolwr brodorol Cymru.[[cite:cr-cadw-lp]]",
        "Daw’r sôn cyntaf amdano yn Brut y Tywysogyon, dan y flwyddyn 1239, ac ychwanegodd ei ŵyr Llywelyn ap Gruffudd y ward allanol â’i dau dŵr cadarn. Wedi i Edward I ei gipio yn 1283 bu ei seiri maen yn ei atgyweirio a’i ailadeiladu, ac ail-luniwyd y tŵr gogleddol fel y gallai peiriant taflu cerrig sefyll ar ei do. Tua 1359 daeth Syr Hywel y Fwyall yn gwnstabl Cymreig cyntaf arno, ac yn 1403 gwarchaeodd lluoedd Owain Glyndŵr arno.[[cite:cr-cadw-lp]]",
        "## Cydweli, a enillwyd dro ar ôl tro",
        "Yn y de ymladdodd y Cymry am gestyll y Mers dro ar ôl tro. Sefydlwyd Cydweli, ar ei glogwyn uwchben y Gwendraeth Fach, tua 1106 gan yr Esgob Roger o Salisbury. Daeth yn ôl i ddwylo’r Cymry dan yr Arglwydd Rhys tua 1159, a dywedir i Rhys godi castell yma yn 1190. Enillodd Rhys Gryg ef eto yn 1215, a Llywelyn Fawr yn 1231.[[cite:kw-cadw-lb]]",
        "Dechreuwyd ei borthdy deheuol mawr yn gynnar yn y 1300au ac nid oedd wedi’i orffen yn 1403, pan warchaeodd Henry Dwnn ar y castell yn enw Glyndŵr; ni chafodd ei gwblhau tan 1422. Mae Cadw yn cyfrif Cydweli ymhlith cestyll gorau Cymru.[[cite:kw-cadw-lb]]",
        "## Llys Owain yn Harlech",
        "Erbyn 1403 roedd cestyll mawr Edward I yn gadarnleoedd unig mewn gwlad a gododd gydag Owain. Ni chafodd rhestr a wnaed yn Harlech y mis Mehefin hwnnw ond tair tarian, wyth helmed, chwe gwaywffon a phedwar gwn. Wedi gwarchaeau hir syrthiodd Harlech ac Aberystwyth i’r Cymry, yn ystod misoedd olaf 1404 yn ôl pob tebyg.[[cite:ha-tay-glyndwr]]",
        "Daeth Harlech wedyn yn gartref i lys a theulu Owain, ac, ynghyd â Machynlleth, yn un o’r ddau le y galwodd ei seneddau. Yn ôl traddodiad fe’i coronwyd yn Dywysog Cymru gerbron cenhadon o’r Alban, Ffrainc a Sbaen, a Harlech efallai yw’r lle mwyaf tebygol. Daliodd y gwarchodlu Cymreig ei dir drwy 1408 ac i mewn i 1409 dan dân magnelau trwm, a ffrwydrodd un gwn Seisnig mawr, a elwid ‘merch y brenin’. Mae’n ymddangos i Harlech syrthio yn gynnar ym mis Chwefror 1409, oherwydd prinder bwyd a lludded cymaint ag oherwydd y gynnau.[[cite:ha-tay-glyndwr]]",
        "Cafwyd addurn harnais yn dwyn arfbais Glyndŵr yn y castell yn 1923, ac fe’i cedwir heddiw gan Amgueddfa Genedlaethol Cymru.[[cite:ha-tay-glyndwr]]",
        "## Rhaglan a’r gwarchaeau olaf",
        "Roedd y cestyll diweddarach yn balasau cymaint ag yn amddiffynfeydd, a Chymry a gododd un o’r rhai mwyaf ysblennydd. Tua 1435 dechreuodd Syr William ap Thomas, a fu’n ymladd yn rhyfeloedd Ffrainc, adeiladu Rhaglan, ac o 1461 cododd ei fab William Herbert gastell newydd moethus o amgylch ei gyrtiau.[[cite:lp-rhaglan-coflein]] Canmolodd y bardd Dafydd Llwyd ei ‘gant o ystafelloedd yn llawn gwledd’, a magwyd Harri Tudur ifanc o fewn ei furiau.[[cite:gl-raglan-cadw]]",
        "Roedd gan y cestyll un rhyfel olaf i’w ymladd. Yn y Rhyfel Cartref bu gwarchae ar Raglan am ddeng wythnos yn 1646.[[cite:lp-rhaglan-coflein]] Daliwyd Harlech dros y brenin gan ei gwnstabl, y Cyrnol William Owen o Frogyntyn, a phan ildiodd ei gwarchodlu i’r Uwchfrigadydd Thomas Mytton ar 15 Mawrth 1647 hi oedd y cadarnle brenhinol olaf un i’w golli. Roedd ei chwymp yn nodi diwedd y rhyfel.[[cite:ha-tay-civil]] Ym Mhenfro, y castell a roddwyd i Siasbar Tudur yn 1454, daeth gwarchae deufis yn 1648 i ben gyda thyrau’r ffrynt deheuol wedi’u chwythu’n agored â phowdr gwn.[[cite:pb-trust-timeline]] O Gricieth i Benfro, mae pob un o’r muriau hyn yn gofnod o rywun yn ceisio cipio Cymru neu ei dal, ac o’r Cymry na fynnent ei gollwng.",
    ],
)


# ---------------------------------------------------------------- Tonypandy
ADD["battle:tonypandy"] = dict(
    en=[
        "## Dunraven Street",
        "To see why the valleys still remember, go back to the town itself. In 1910 Tonypandy was a busy, thriving town. That autumn twelve thousand mid-Rhondda miners were on strike, and every colliery from Porth to Ystrad stood still. Its main street, Dunraven Street, was the shopping centre of the valley, lined with milliners, drapers, flannel merchants, outfitters, ironmongers and boot shops.[[cite:tm5-nation-tp1]]",
        "One of its chemists was Willie Llewellyn, who had played for Wales against the All Blacks of 1905, in the famous victory over New Zealand. When the crowd was pushed back into the square on the night of 8 November, his shop was one of the very few left untouched.[[cite:tm5-bbc-carradice,tm5-nation-tp2]]",
        "## Paid by the ton",
        "The quarrel went back to how a collier earned his bread. The men were paid by the weight of saleable coal they cut, and in the Rhondda that coal lay in thin seams between hard rock, broken in the harder places by faults, stone and water.[[cite:tm5-nation-tp1]]",
        "The Combine was the work of D. A. Thomas, later Viscount Rhondda, who had gone to Clydach Vale at twenty-three to learn coal mining at first hand. After the election of 1906 he gave all his energy to the Cambrian collieries, and a series of shrewd deals built the Cambrian Combine, with a capital of £2,000,000. His taste for sharp argument brought him into frequent clashes with the leaders of the Miners’ Federation.[[cite:tm5-dwb-dathomas]]",
        "Mabon, William Abraham, believed in working with the owners. When the men of the other Combine pits first came out beside the Ely men, he sent them back, since they had no legal right to strike without notice, and so the lodges gave notice to end on 1 November. The other coal-owners, for their part, agreed to make good the Combine’s losses.[[cite:tm5-nation-tp1]]",
        "## Hungry as Lions",
        "The nights at Llwynypia had a cost. Nearly eighty police and more than five hundred others were hurt. The miner Samuel Rays died of his injuries, and the inquest jury found that he had been struck by a blunt instrument on 8 November; Keir Hardie told the Commons, on the word of the strike committee, that it had been a blow from a police truncheon.[[cite:pg5-nation-tonypandy]]",
        "Through the winter families kept going on very little, and the children were fed in soup kitchens. When the thirteen men of Gilfach Goch were tried at Pontypridd in December, the men marched behind drum and fife bands in a procession a mile long, under a banner that read ‘Hungry as Lions’.[[cite:tm5-nation-tp2]]",
        "When the men at last went back, after ten long months, it was at no more than the rate Mabon had won before the strike. About a million pounds had been lost in wages, and the owners said that 3,000 men, a quarter of the mid-Rhondda workforce, were no longer needed.[[cite:tm5-nation-tp3]]",
        "## The Miners’ Next Step",
        "Yet the strike changed the coalfield and beyond. It began a debate across Britain, and in 1912 the government brought in the Minimum Wage Act.[[cite:tm5-nation-tp3]] Noah Ablett, who had come to the fore in the dispute, drafted The Miners’ Next Step, published at Tonypandy in 1912 by an unofficial committee with A. J. Cook and others. It called for one union for the whole industry and for the mines to be controlled by the miners themselves.[[cite:tm5-dwb-ablett,tm5-nation-tp3,pg5-smith-riots]]",
        "One of its lines was long remembered: ‘No man was ever good enough, or strong enough, to have such power at his disposal, as real leadership implies.’[[cite:tm5-nation-tp3]]",
        "In 2010, a hundred years on, hundreds of schoolchildren walked in the footsteps of their great-grandparents. They held their own meeting in Dunraven Street and said that ‘the true price of coal was the sacrifice made and the hardship endured by the miners so that others could enjoy warmth and power’.[[cite:tm5-nation-tp1,tm5-nation-tp3]]",
    ],
    cy=[
        "## Stryd Dunraven",
        "I weld pam na anghofiodd y cymoedd, rhaid mynd yn ôl i’r dref ei hun. Yn 1910 roedd Tonypandy yn dref brysur, lewyrchus. Yr hydref hwnnw roedd deuddeng mil o lowyr canol y Rhondda ar streic, a phob glofa o’r Porth i Ystrad yn llonydd. Ei phrif stryd, Stryd Dunraven, oedd canolfan siopa’r cwm, gyda gwneuthurwyr hetiau, dilladwyr, masnachwyr gwlanen, gwerthwyr dillad, siopau haearn a siopau esgidiau o boptu.[[cite:tm5-nation-tp1]]",
        "Un o’i fferyllwyr oedd Willie Llewellyn, a chwaraeodd i Gymru yn erbyn Crysau Duon 1905, yn y fuddugoliaeth enwog dros Seland Newydd. Pan wthiwyd y dorf yn ôl i’r sgwâr ar noson 8 Tachwedd, roedd ei siop yn un o’r ychydig iawn a adawyd heb ei chyffwrdd.[[cite:tm5-bbc-carradice,tm5-nation-tp2]]",
        "## Talu wrth y dunnell",
        "Roedd y ffrae yn mynd yn ôl at y modd yr enillai coliar ei fara. Telid y dynion wrth bwysau’r glo gwerthadwy a dorrent, ac yn y Rhondda gorweddai’r glo hwnnw mewn gwythiennau tenau rhwng craig galed, wedi’u torri yn y mannau anoddaf gan ffawtiau, carreg a dŵr.[[cite:tm5-nation-tp1]]",
        "Gwaith D. A. Thomas, Is-iarll Rhondda yn ddiweddarach, oedd y Combine. Aeth i Gwm Clydach yn dair ar hugain oed i ddysgu am gloddio glo â’i lygaid ei hun. Wedi etholiad 1906 rhoddodd ei holl egni i lofeydd y Cambrian, a thrwy gyfres o fargeinion craff adeiladodd y Cambrian Combine, gyda chyfalaf o £2,000,000. Daeth ei hoffter o ddadl siarp ag ef i wrthdaro’n aml ag arweinwyr Ffederasiwn y Glowyr.[[cite:tm5-dwb-dathomas]]",
        "Credai Mabon, William Abraham, mewn cydweithio â’r perchnogion. Pan ddaeth dynion pyllau eraill y Combine allan gyntaf gyda dynion yr Ely, fe’u hanfonodd yn ôl, gan nad oedd ganddynt hawl gyfreithiol i streicio heb rybudd, ac felly rhoddodd y cyfrinfeydd rybudd i ddod i ben ar 1 Tachwedd. Cytunodd y perchnogion glo eraill, o’u rhan hwy, i wneud iawn am golledion y Combine.[[cite:tm5-nation-tp1]]",
        "## Llwglyd fel Llewod",
        "Bu cost i’r nosweithiau yn Llwynypia. Anafwyd bron i bedwar ugain o heddlu a mwy na phum cant o bobl eraill. Bu farw’r glöwr Samuel Rays o’i anafiadau, a chafodd rheithgor y cwest iddo gael ei daro gan erfyn di-fin ar 8 Tachwedd; dywedodd Keir Hardie wrth Dŷ’r Cyffredin, ar air pwyllgor y streic, mai ergyd gan bastwn plismon ydoedd.[[cite:pg5-nation-tonypandy]]",
        "Drwy’r gaeaf daliodd teuluoedd i fynd ar ychydig iawn, a bwydwyd y plant mewn ceginau cawl. Pan brofwyd tri dyn ar ddeg o’r Gilfach Goch ym Mhontypridd ym mis Rhagfyr, cerddodd y gorymdeithwyr y tu ôl i fandiau drwm a ffliwt mewn gorymdaith filltir o hyd, dan faner a ddywedai ‘Hungry as Lions’, ‘Llwglyd fel Llewod’.[[cite:tm5-nation-tp2]]",
        "Pan aeth y dynion yn ôl o’r diwedd, wedi deng mis hir, nid oedd ond ar y gyfradd a enillodd Mabon cyn y streic. Collwyd tua miliwn o bunnoedd mewn cyflogau, a dywedodd y perchnogion nad oedd angen 3,000 o ddynion mwyach, chwarter gweithlu canol y Rhondda.[[cite:tm5-nation-tp3]]",
        "## The Miners’ Next Step",
        "Eto newidiodd y streic y maes glo a thu hwnt. Dechreuodd ddadl ar draws Prydain, ac yn 1912 cyflwynodd y llywodraeth Ddeddf yr Isafswm Cyflog.[[cite:tm5-nation-tp3]] Lluniodd Noah Ablett, a ddaeth i’r amlwg yn yr anghydfod, The Miners’ Next Step, a gyhoeddwyd yn Nhonypandy yn 1912 gan bwyllgor answyddogol gydag A. J. Cook ac eraill. Galwai am un undeb i’r diwydiant cyfan ac i’r pyllau gael eu rheoli gan y glowyr eu hunain.[[cite:tm5-dwb-ablett,tm5-nation-tp3,pg5-smith-riots]]",
        "Cofiwyd un o’i frawddegau am hir: ‘Ni fu neb erioed yn ddigon da, nac yn ddigon cryf, i gael y fath rym at ei alwad ag y mae gwir arweinyddiaeth yn ei olygu.’[[cite:tm5-nation-tp3]]",
        "Yn 2010, ganrif yn ddiweddarach, cerddodd cannoedd o blant ysgol yn ôl traed eu hen deidiau a’u hen neiniau. Cynhaliasant eu cyfarfod eu hunain yn Stryd Dunraven a dweud mai ‘gwir bris y glo oedd yr aberth a wnaed a’r caledi a ddioddefwyd gan y glowyr er mwyn i eraill gael mwynhau gwres a phŵer’.[[cite:tm5-nation-tp1,tm5-nation-tp3]]",
    ],
)


# ---------------------------------------------------------------- Holt
ADD["town:town-holt"] = dict(
    en=[
        "## Before the earl: Dinas Brân",
        "The borough of the 1840s still dated its charter from the earl’s ‘castle of Lyons’, but the story of this stretch of the Dee begins before the earl. Before Earl Warenne came, this was the country of the princes of northern Powys. Their chief castle stood high on Dinas Brân above Llangollen: a timber castle of the late twelfth century, probably rebuilt in stone by Gruffudd ap Madog about 1270, and magnificent, as befitted the main home of a prince.[[cite:g73-coflein-dinasbran,lp-dinasbran-coflein]]",
        "In 1270 the sons of Gruffudd Maelor met there to grant the lands of Maelor Saesneg for the keep of their mother, Emma Audley.[[cite:g70-cpat-dinasbran]] When Henry de Lacy came against it for Edward I in 1277, the Welsh defenders set it on fire so that the English could make no use of it.[[cite:g73-coflein-dinasbran]] After 1282 Dinas Brân was left empty, and the new castle at Holt on the Dee became the centre of a new lordship.[[cite:g19-coflein-dinasbran]] The story of Holt begins where the story of the princes of Powys Fadog ends.",
        "## The legion’s potters",
        "Long before the castle, the banks of the Dee here were busy with Roman work. The works lay just north-west of the later town, and made tiles and pottery from the 1st to the 3rd century.[[cite:g24-cpat-holt]] Holt supplied the legionary fortress at Chester with pottery and building materials, and its busiest years were between AD 87 and AD 135, when the fortress at Chester was rebuilt.[[cite:f2a-nmw-holt]]",
        "Its potters were highly skilled. Glazed wares were rare in Roman Britain, yet a few glazed vessels were made at Holt, as at Caerleon. Each pot was dipped in a glaze made with lead oxide and fired on a prop inside a sealed clay box, a saggar, which kept it from the gases of the kiln.[[cite:f2a-nmw-holt]]",
        "One of its roof ornaments, an antefix that closed the end of a row of roof tiles, bears the stamp of the Twentieth Legion, LEG XX, with a wild boar and a standard. A Mr Acton found one of its pottery kilns before the First World War, and the dig of 2024 turned up another stamped legionary tile beside the Roman settlement.[[cite:f2a-nmw-holt,g24-chester-holt]]",
        "## Holte, yr holt",
        "The written record of the place begins with the castle. It is first recorded in 1304, and its Latin name, Castrum Leonis, appears in 1316. The town is Holte in 1326 and yr holt in the 1560s, a name from the Old English holt, ‘a wood’.[[cite:g24-cpat-holt]]",
        "Its place on the border brought it into the great rising of 1400. Owain Glyndŵr was proclaimed Prince of Wales at Glyndyfrdwy on 16 September, and between 18 and 23 September his men attacked Ruthin, Denbigh, Rhuddlan, Flint, Hawarden, Holt, Oswestry and Welshpool, one after another.[[cite:b3h-ogs-1400]] Holt was then a royal treasure house, where Richard II had kept his plate, jewels and coin only the year before.[[cite:t3a-lewis-holt]]",
        "## The castle opened again",
        "After centuries as a ruin, the castle is cared for once more. Wrexham Heritage Service spent four years conserving what is left of Warenne’s castle, with its five round towers about a five-sided courtyard, and then opened it to the public again.[[cite:g24-wrexhamcom-holtcastle]] Below it the bridge of eight arches, built in the 1400s or early 1500s in place of the first bridge of 1338, still joins Wales to England across the river.[[cite:g24-cpat-holt]] Today the planted town, its bridge, its church and the stones of Castrum Leonis can all be seen in a single walk beside the Dee.",
    ],
    cy=[
        "## Cyn yr iarll: Dinas Brân",
        "Roedd bwrdeistref y 1840au yn dal i ddyddio’i siarter o ‘gastell Lyons’ yr iarll, ond mae hanes y darn hwn o Ddyfrdwy yn dechrau cyn yr iarll. Cyn i’r Iarll Warenne ddod, gwlad tywysogion gogledd Powys oedd hon. Safai eu prif gastell yn uchel ar Ddinas Brân uwchben Llangollen: castell pren o ddiwedd y ddeuddegfed ganrif, a ailadeiladwyd mewn carreg gan Ruffudd ap Madog tua 1270 yn ôl pob tebyg, ac ysblennydd, fel y gweddai i brif gartref tywysog.[[cite:g73-coflein-dinasbran,lp-dinasbran-coflein]]",
        "Yn 1270 cyfarfu meibion Gruffudd Maelor yno i roi tiroedd Maelor Saesneg at gynhaliaeth eu mam, Emma Audley.[[cite:g70-cpat-dinasbran]] Pan ddaeth Henry de Lacy yn ei erbyn dros Edward I yn 1277, rhoddodd yr amddiffynwyr Cymreig ef ar dân rhag i’r Saeson gael unrhyw ddefnydd ohono.[[cite:g73-coflein-dinasbran]] Wedi 1282 gadawyd Dinas Brân yn wag, a daeth y castell newydd yn Holt ar lan Dyfrdwy yn ganolfan arglwyddiaeth newydd.[[cite:g19-coflein-dinasbran]] Mae hanes Holt yn dechrau lle mae hanes tywysogion Powys Fadog yn dod i ben.",
        "## Crochenwyr y lleng",
        "Ymhell cyn y castell, roedd glannau Dyfrdwy yma’n brysur â gwaith Rhufeinig. Safai’r gweithfeydd ychydig i’r gogledd-orllewin o’r dref ddiweddarach, a gwnaent deils a chrochenwaith o’r ganrif 1af hyd y 3edd.[[cite:g24-cpat-holt]] Roedd Holt yn cyflenwi crochenwaith a deunyddiau adeiladu i gaer y lleng yng Nghaer, a’i blynyddoedd prysuraf oedd rhwng 87 OC a 135 OC, pan ailadeiladwyd y gaer yng Nghaer.[[cite:f2a-nmw-holt]]",
        "Roedd ei grochenwyr yn fedrus iawn. Roedd llestri gwydrog yn brin ym Mhrydain Rufeinig, ac eto gwnaed ychydig o lestri gwydrog yn Holt, fel yng Nghaerllion. Trochid pob pot mewn gwydredd wedi’i wneud ag ocsid plwm a’i danio ar bropyn mewn blwch clai caeedig, saggar, a’i cadwai rhag nwyon yr odyn.[[cite:f2a-nmw-holt]]",
        "Mae un o’i haddurniadau to, antefix a gaeai ben rhes o deils to, yn dwyn stamp yr Ugeinfed Lleng, LEG XX, gyda baedd gwyllt a lluman. Cafodd rhyw Mr Acton hyd i un o’i odynau crochenwaith cyn y Rhyfel Byd Cyntaf, a daeth cloddio 2024 o hyd i deilsen arall â stamp y lleng ger yr anheddiad Rhufeinig.[[cite:f2a-nmw-holt,g24-chester-holt]]",
        "## Holte, yr holt",
        "Mae cofnod ysgrifenedig y lle yn dechrau gyda’r castell. Fe’i cofnodir gyntaf yn 1304, ac mae ei enw Lladin, Castrum Leonis, yn ymddangos yn 1316. Holte yw’r dref yn 1326 ac yr holt yn y 1560au, enw o’r Hen Saesneg holt, ‘coedwig’.[[cite:g24-cpat-holt]]",
        "Daeth ei lle ar y ffin â hi i ganol gwrthryfel mawr 1400. Cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru yng Nglyndyfrdwy ar 16 Medi, a rhwng 18 a 23 Medi ymosododd ei wŷr ar Ruthun, Dinbych, Rhuddlan, y Fflint, Penarlâg, Holt, Croesoswallt a’r Trallwng, y naill ar ôl y llall.[[cite:b3h-ogs-1400]] Roedd Holt bryd hynny yn drysordy brenhinol, lle cadwodd Rhisiart II ei lestri arian, ei emau a’i arian bath y flwyddyn gynt.[[cite:t3a-lewis-holt]]",
        "## Y castell ar agor eto",
        "Wedi canrifoedd yn adfail, mae gofal am y castell unwaith eto. Treuliodd Gwasanaeth Treftadaeth Wrecsam bedair blynedd yn diogelu’r hyn sy’n weddill o gastell Warenne, gyda’i bum tŵr crwn o amgylch cwrt pum ochr, ac yna ei agor i’r cyhoedd eto.[[cite:g24-wrexhamcom-holtcastle]] Islaw iddo mae’r bont wyth bwa, a godwyd yn y 1400au neu’n gynnar yn y 1500au yn lle’r bont gyntaf o 1338, yn dal i uno Cymru a Lloegr dros yr afon.[[cite:g24-cpat-holt]] Heddiw gellir gweld y dref blanedig, ei phont, ei heglwys a cherrig Castrum Leonis i gyd mewn un daith gerdded ar lan Dyfrdwy.",
    ],
)


# ---------------------------------------------------------------- Wales women at the Euros
ADD["event:Wales women at the Euros"] = dict(
    en=[
        "## The road to Dublin",
        "Fishlock’s farewell closed a journey that had begun in earnest the autumn before. The road to Switzerland ran through two rounds of play-offs. In the first, against Slovakia, Wales lost the opening leg 2–1 and came home to Cardiff needing to win. Just before half-time Jess Fishlock levelled the tie, set up by Angharad James, and the game went to extra time, where Ceri Holland scored the winner. Wales won 2–0 on the night and 3–2 over the two legs, and went on to meet the Republic of Ireland in the final.[[cite:f2a-faw-slovakia]]",
        "## Lucerne, 5 July 2025",
        "Wales’s first ever game at a major women’s tournament was against the Netherlands, at the Allmend Stadion in Lucerne, on Saturday 5 July 2025. That day Jess Fishlock, at thirty-eight, became the second-oldest player ever to make her debut at a Women’s EURO.[[cite:f2a-uefa-nl]]",
        "Wales held firm through a solid first half but conceded just before the break, and lost 3–0; the first Dutch goal was Vivianne Miedema’s hundredth for her country.[[cite:f2a-uefa-nl]] Rhian Wilkinson said that her side had really stepped up in the last twenty or twenty-five minutes, and that was the spirit they carried on to St Gallen, where France waited on the Wednesday, and to Fishlock’s goal.[[cite:f2a-uefa-nl]]",
        "## Against the holders",
        "The last group game, on Sunday 13 July, was against England, the holders, at the Arena St.Gallen. Fishlock started, and in the first half she set up Angharad James for a shot that forced a save from Hannah Hampton. England won 6–1, but Wales scored again. In the 76th minute Fishlock carried the ball from just inside the England half and played a weighted pass for Hannah Cain to finish, the same Hannah Cain whose penalty had opened the scoring in Dublin. England went on to the knockout rounds, and the Welsh campaign was over.[[cite:f2a-uefa-eng]]",
        "The Wales supporters had travelled to Switzerland in their thousands. At the end the captain, Angharad James, thanked them and told them that the players had heard them. Rhian Wilkinson said plainly that Wales were not quite ready yet, but that they had to start somewhere.[[cite:f2a-uefa-eng]]",
        "## A generation inspired",
        "UEFA’s own reporter wrote that the squad had inspired a generation of players, and that the progress made would be felt across Welsh women’s football for years to come.[[cite:f2a-uefa-eng]] For a team at its first major tournament, Switzerland was a beginning, not an end.",
        "The journey had been a long one. The first Welsh women’s team, mostly teenage girls in a borrowed men’s kit, had played Ireland at Stebonheath in Llanelli in May 1973.[[cite:g18-faw-1973]] Fifty-two years later their successors walked out in Lucerne and St Gallen, with Y Wal Goch singing in the stands, and scored at a major tournament for the first time.[[cite:tx-ww-faw]]",
    ],
    cy=[
        "## Y ffordd i Ddulyn",
        "Daeth ffarwel Fishlock â thaith i ben a oedd wedi dechrau o ddifrif yr hydref cynt. Roedd y ffordd i’r Swistir yn mynd drwy ddwy rownd o gemau ail gyfle. Yn y gyntaf, yn erbyn Slofacia, collodd Cymru’r cymal cyntaf o 2–1 a dod adref i Gaerdydd ag angen ennill. Ychydig cyn hanner amser unionodd Jess Fishlock y sgôr, wedi i Angharad James ei chreu, ac aeth y gêm i amser ychwanegol, lle sgoriodd Ceri Holland y gôl fuddugol. Enillodd Cymru o 2–0 ar y noson a 3–2 dros y ddau gymal, ac aethant ymlaen i gwrdd â Gweriniaeth Iwerddon yn y rownd derfynol.[[cite:f2a-faw-slovakia]]",
        "## Luzern, 5 Gorffennaf 2025",
        "Roedd gêm gyntaf erioed Cymru mewn twrnamaint mawr i ferched yn erbyn yr Iseldiroedd, yn yr Allmend Stadion yn Luzern, ddydd Sadwrn 5 Gorffennaf 2025. Y diwrnod hwnnw daeth Jess Fishlock, yn dri deg wyth oed, yr ail chwaraewr hynaf erioed i chwarae am y tro cyntaf mewn EURO Merched.[[cite:f2a-uefa-nl]]",
        "Safodd Cymru’n gadarn drwy hanner cyntaf solet ond ildio ychydig cyn yr egwyl, a cholli o 3–0; gôl gyntaf yr Iseldiroedd oedd canfed gôl Vivianne Miedema dros ei gwlad.[[cite:f2a-uefa-nl]] Dywedodd Rhian Wilkinson i’w thîm godi eu gêm yn wirioneddol yn yr ugain neu bum munud ar hugain olaf, a dyna’r ysbryd a gariwyd ymlaen i St Gallen, lle’r oedd Ffrainc yn aros ar y dydd Mercher, ac i gôl Fishlock.[[cite:f2a-uefa-nl]]",
        "## Yn erbyn y deiliaid",
        "Roedd gêm olaf y grŵp, ddydd Sul 13 Gorffennaf, yn erbyn Lloegr, y deiliaid, yn Arena St.Gallen. Dechreuodd Fishlock, ac yn yr hanner cyntaf creodd gyfle i Angharad James am ergyd a orfododd Hannah Hampton i arbed. Enillodd Lloegr o 6–1, ond sgoriodd Cymru eto. Yn y 76fed munud cariodd Fishlock y bêl o ychydig y tu mewn i hanner Lloegr a rhoi pas berffaith i Hannah Cain orffen, yr un Hannah Cain y bu ei chic o’r smotyn yn agor y sgorio yn Nulyn. Aeth Lloegr ymlaen i’r rowndiau terfynol, ac roedd ymgyrch Cymru ar ben.[[cite:f2a-uefa-eng]]",
        "Roedd cefnogwyr Cymru wedi teithio i’r Swistir yn eu miloedd. Ar y diwedd diolchodd y capten, Angharad James, iddynt a dweud wrthynt fod y chwaraewyr wedi eu clywed. Dywedodd Rhian Wilkinson yn blaen nad oedd Cymru’n hollol barod eto, ond bod rhaid dechrau yn rhywle.[[cite:f2a-uefa-eng]]",
        "## Ysbrydoli cenhedlaeth",
        "Ysgrifennodd gohebydd UEFA ei hun fod y garfan wedi ysbrydoli cenhedlaeth o chwaraewyr, ac y byddai’r cynnydd a wnaed i’w deimlo ar draws pêl-droed merched Cymru am flynyddoedd i ddod.[[cite:f2a-uefa-eng]] I dîm yn ei dwrnamaint mawr cyntaf, dechrau oedd y Swistir, nid diwedd.",
        "Bu’n daith hir. Roedd tîm merched cyntaf Cymru, merched yn eu harddegau gan mwyaf mewn cit dynion wedi’i fenthyg, wedi chwarae Iwerddon ar Stebonheath yn Llanelli ym mis Mai 1973.[[cite:g18-faw-1973]] Hanner can mlynedd a dwy yn ddiweddarach camodd eu holynwyr allan yn Luzern a St Gallen, gyda’r Wal Goch yn canu yn yr eisteddle, a sgorio mewn twrnamaint mawr am y tro cyntaf.[[cite:tx-ww-faw]]",
    ],
)


# ---------------------------------------------------------------- Efrog
ADD["realm:efrog"] = dict(
    en=[
        "## Caer Greu, AD 580",
        "Ida’s Angles pressed hard from the north, and when the end came for the sons of Eliffer, the Welsh annals told it in a single line. Under AD 580 they record that Gwrgi and Peredur died; a later manuscript adds that they were the sons of Elifert.[[cite:b3a-ac-arfderydd]] The two brothers are remembered as famous princes of the North, who fell together in the same year.[[cite:g65-wcd-eliffer]]",
        "Welsh tradition kept the memory of how they fell. A triad tells that they were to fight Eda Glinfawr at Caer Greu, that their war-band left them there, and that both brothers were slain; it counts that war-band among the Three Faithless War-Bands of the Island of Britain.[[cite:g65-wcd-eliffer]] The brothers’ own courage was never in doubt: they stood their ground when their men did not.",
        "## Gwgon, son of Peredur",
        "Peredur left a son. Gwgon Gwron son of Peredur son of Eliffer was counted among the Three Prostrate Chieftains of the Island of Britain, and the versions of the triad in the White Book and the Red Book tell why: they would not seek a dominion, and so no one rose against them.[[cite:g65-wcd-gwgon]]",
        "Peredur himself nearly always appears beside his twin, Gwrgi, and in the Welsh tradition he is a prince of North Britain who fought against Gwenddolau. Geoffrey of Monmouth also names a Peredur among the princes at Arthur’s crowning, and in the Welsh version of his history in the Red Book he is Peredur son of Elidyr, probably for Peredur map Eleuther, the old form of the name that became Eliffer.[[cite:g65-wcd-gwgon]]",
        "## The field of Arfderydd",
        "The battle of AD 573 was fought far to the north-west of Caer Efrog. The historian W. F. Skene took Carwinley, about ten miles north of Carlisle and close to Arthuret, the old Arfderydd, to be Caer Wenddoleu, Gwenddolau’s fort; an earlier form of the name was Caerwyndlo.[[cite:b3a-wcd-gwenddolau]]",
        "Gwenddolau was a real king of the North, and his men were remembered for their loyalty. The triads say that his war-band of twenty-one hundred men fought on for a fortnight and a month after their lord was slain, one of the Three Faithful War-Bands of the Island of Britain. They also give him a gwyddbwyll board of silver whose golden men played by themselves, one of the Thirteen Treasures of Britain.[[cite:b3a-wcd-gwenddolau]]",
        "In Welsh tradition Myrddin was his bard, and in the poem ‘Hoianau’ he mourns him as ‘the chief of the kings of the north, of greatest generosity’.[[cite:b3a-wcd-gwenddolau]] So the war between the sons of Eliffer and Gwenddolau, two houses of the Men of the North, became part of the oldest poetry in Welsh.",
        "## Elfed, and Cadwallon in the North",
        "After Efrog passed to the Angles, a kingdom of the Britons still held out close by, in Elfed. Bede, telling the life of St Hilda, says that her father Hereric lived in exile under Cerdic, king of the Britons, and Hilda was born in AD 614. Some manuscripts of the Historia Brittonum give the name as Cerdicelmet, which suggests that he was known as Ceredig of Elfed, and Plummer took him to be the Ceretic whose death the Welsh annals record in AD 616.[[cite:r3a-wcd-ceredig]]",
        "Seventeen years later a king of the Britons struck at the heart of Northumbria. In AD 633 Cadwallon ap Cadfan of Gwynedd, with Penda of Mercia beside him, met Edwin at Haethfelth, probably Hatfield Chase in Yorkshire, where Edwin was slain and his army scattered. Osric of Deira fell soon after, and Cadwallon carried the war through the North until he fell near Hexham in AD 634.[[cite:b3a-wcd-cadwallon]] Caer Efrog never came back to the Britons, but its kings, the sons of Eliffer, live on in the triads and poems that the Welsh have kept ever since.",
    ],
    cy=[
        "## Caer Greu, 580 OC",
        "Pwysai Eingl Ida’n drwm o’r gogledd, a phan ddaeth y diwedd i feibion Eliffer, fe’i hadroddwyd gan annalau Cymru mewn un llinell. Dan 580 OC cofnodant i Wrgi a Pheredur farw; mae llawysgrif ddiweddarach yn ychwanegu mai meibion Elifert oeddynt.[[cite:b3a-ac-arfderydd]] Cofir y ddau frawd fel tywysogion enwog y Gogledd, a syrthiodd gyda’i gilydd yn yr un flwyddyn.[[cite:g65-wcd-eliffer]]",
        "Cadwodd traddodiad Cymru’r cof am sut y syrthiasant. Dywed triawd eu bod i ymladd ag Eda Glinfawr yng Nghaer Greu, i’w gosgordd eu gadael yno, ac i’r ddau frawd gael eu lladd; mae’n cyfrif y osgordd honno ymhlith Tair Anniwair Osgordd Ynys Prydain.[[cite:g65-wcd-eliffer]] Ni bu amheuaeth erioed am wroldeb y brodyr eu hunain: safasant eu tir pan na wnaeth eu gwŷr.",
        "## Gwgon fab Peredur",
        "Gadawodd Peredur fab. Cyfrifid Gwgon Gwron fab Peredur fab Eliffer ymhlith Tri Unben Ynys Prydain a orweddai, a dywed fersiynau’r triawd yn y Llyfr Gwyn a’r Llyfr Coch pam: ni cheisient arglwyddiaeth, ac felly ni chododd neb yn eu herbyn.[[cite:g65-wcd-gwgon]]",
        "Mae Peredur ei hun bron bob amser yn ymddangos wrth ochr ei efaill, Gwrgi, ac yn nhraddodiad Cymru tywysog o Ogledd Prydain ydyw a ymladdodd yn erbyn Gwenddolau. Mae Sieffre o Fynwy hefyd yn enwi Peredur ymhlith y tywysogion yng nghoroni Arthur, ac yn fersiwn Cymraeg ei hanes yn y Llyfr Coch Peredur fab Elidyr ydyw, am Peredur map Eleuther yn ôl pob tebyg, hen ffurf yr enw a ddaeth yn Eliffer.[[cite:g65-wcd-gwgon]]",
        "## Maes Arfderydd",
        "Ymladdwyd brwydr 573 OC ymhell i’r gogledd-orllewin o Gaer Efrog. Credai’r hanesydd W. F. Skene mai Carwinley, tua deng milltir i’r gogledd o Gaerliwelydd ac yn agos at Arthuret, yr hen Arfderydd, oedd Caer Wenddoleu, caer Gwenddolau; ffurf gynharach ar yr enw oedd Caerwyndlo.[[cite:b3a-wcd-gwenddolau]]",
        "Roedd Gwenddolau yn frenin go iawn yn y Gogledd, a chofid ei wŷr am eu ffyddlondeb. Dywed y trioedd i’w osgordd o un cant ar hugain o wŷr ddal i ymladd am bythefnos a mis wedi lladd eu harglwydd, un o Dair Gosgordd Ffyddlon Ynys Prydain. Rhoddant iddo hefyd fwrdd gwyddbwyll o arian â’i wŷr o aur yn chwarae ohonynt eu hunain, un o Dri Thlws ar Ddeg Ynys Prydain.[[cite:b3a-wcd-gwenddolau]]",
        "Yn nhraddodiad Cymru Myrddin oedd ei fardd, ac yn y gerdd ‘Hoianau’ mae’n galaru amdano fel ‘pennaf brenhinoedd y gogledd, mwyaf ei haelioni’.[[cite:b3a-wcd-gwenddolau]] Felly daeth y rhyfel rhwng meibion Eliffer a Gwenddolau, dau dŷ o Wŷr y Gogledd, yn rhan o’r farddoniaeth hynaf yn Gymraeg.",
        "## Elfed, a Chadwallon yn y Gogledd",
        "Wedi i Efrog fynd i’r Eingl, daliai teyrnas o’r Brythoniaid ei thir gerllaw, yn Elfed. Dywed Beda, wrth adrodd buchedd y Santes Hilda, i’w thad Hereric fyw yn alltud dan Cerdic, brenin y Brythoniaid, a ganwyd Hilda yn 614 OC. Mae rhai o lawysgrifau’r Historia Brittonum yn rhoi’r enw fel Cerdicelmet, sy’n awgrymu iddo gael ei adnabod fel Ceredig Elfed, a chredai Plummer mai ef oedd y Ceretic y mae annalau Cymru yn cofnodi ei farw yn 616 OC.[[cite:r3a-wcd-ceredig]]",
        "Ddwy flynedd ar bymtheg yn ddiweddarach trawodd brenin o’r Brythoniaid galon Northumbria. Yn 633 OC cyfarfu Cadwallon ap Cadfan o Wynedd, gyda Phenda o Mersia wrth ei ochr, ag Edwin yn Haethfelth, Hatfield Chase yn Swydd Efrog yn ôl pob tebyg, lle lladdwyd Edwin a gwasgaru ei fyddin. Syrthiodd Osric o Deifr yn fuan wedyn, a dygodd Cadwallon y rhyfel drwy’r Gogledd nes iddo syrthio ger Hexham yn 634 OC.[[cite:b3a-wcd-cadwallon]] Ni ddaeth Caer Efrog yn ôl i’r Brythoniaid, ond mae ei brenhinoedd, meibion Eliffer, yn fyw yn y trioedd a’r cerddi a gadwodd y Cymry byth oddi ar hynny.",
    ],
)


# ---------------------------------------------------------------- Trawsfynydd
ADD["town:town-trawsfynydd"] = dict(
    en=[
        "## The amphitheatre on the moor",
        "High above the lake lies the oldest story of the parish, at Tomen y Mur. The fort there was far more than a camp. Around it the earthworks of a whole Roman landscape survive, among the most impressive Roman sites in Britain: a bath-house, a mansio for travellers, a parade ground about 120 metres square, leats, roads, burial monuments, the abutment of a bridge, and a small amphitheatre about 25 metres across, unique in Britain.[[cite:g79-heneb-tomen]]",
        "When the fort was rebuilt in stone under Hadrian, the work was recorded on ten centurial stones found in the 19th century, some of them now in the National Museum.[[cite:g79-heneb-tomen]] Six stones with Latin inscriptions, said to have come from the fort, were built into the walls of Harlech Castle. The Roman name of the fort is not known; Tomen y Mur, ‘the mound of the wall’, comes from the Norman motte raised inside its banks.[[cite:g73-rb-tomenymur]]",
        "## The shepherd of Yr Ysgwrn",
        "Below the Roman hill lies the farm where the parish’s best-loved son grew up. Hedd Wyn was the first of the eleven children of Evan and Mary Evans, and the family moved to Yr Ysgwrn in the spring of the year he was born.[[cite:bt2-ysgwrn]] When he was eleven his father bought him a book on the rules of strict-metre verse, and he wrote his first englyn before his twelfth birthday. He loved looking after the sheep on the mountain, where the quiet gave him time to think and to write.[[cite:g14-conv-heddwyn]] He took the bardic name Hedd Wyn, ‘blessed peace’, in 1910.[[cite:g52-visitwales-heddwyn]]",
        "When conscription came, a farming family had to send one son. Hedd Wyn, a Christian pacifist who had not enlisted, went himself at the age of twenty-nine, to spare his younger brother Robert.[[cite:bt2-ysgwrn,g52-visitwales-heddwyn]] He joined the Royal Welsh Fusiliers at Litherland in February 1917, and he sent his awdl from France under the pen-name Fleur de Lys. He lies in the Artillery Wood cemetery in Belgium.[[cite:bt2-ysgwrn]]",
        "## After the Black Chair",
        "His poems were gathered in Cerddi’r Bugail, ‘the shepherd’s poems’, whose first 1,000 copies sold in five days, and then all 4,000 of the first edition. After a petition to the Imperial War Graves Commission his headstone was given the words Y Prifardd Hedd Wyn, and his mother unveiled Merrifield’s statue in the village in 1923.[[cite:g14-conv-heddwyn]]",
        "His englyn for Lieutenant D. O. Evans of Blaenau Ffestiniog became an elegy for all the young men who fell. In 1993 the film Hedd Wyn became the first Welsh film to be nominated for the Oscar for best foreign language film.[[cite:g14-conv-heddwyn]] In 2019 the restoration of Yr Ysgwrn won a European Heritage Award, a Europa Nostra Award, and Hedd Wyn’s nephew, Gerald Williams, was consulted at every stage.[[cite:lp-yrysgwrn-europa]]",
        "## The power station by the lake",
        "The lake that the dams made in the 1920s brought a new industry forty years later. Building began on Trawsfynydd nuclear power station in July 1959, beside Llyn Trawsfynydd, and it opened in 1965, the first inland power station of its kind built in the United Kingdom.[[cite:g73-wo-trawsnuclear]]",
        "At its peak it employed about 600 people, and it gave work to many as the slate and mining industries declined. It closed in 1991, and its decommissioning has now lasted longer than its working life.[[cite:g73-wo-trawsnuclear]] A slate plaque on the dam building, ‘Trydan Niwclear / Nuclear Electric: Argae Newydd Maentwrog New Dam 1992’, still records the link between the lake and the station.[[cite:g73-coflein-maentwrogdam]] Across the water from the reactors the lane still climbs to Yr Ysgwrn, where the Black Chair stands in the farmhouse of the shepherd poet.",
    ],
    cy=[
        "## Yr amffitheatr ar y rhos",
        "Yn uchel uwchben y llyn mae stori hynaf y plwyf, yn Nhomen y Mur. Roedd y gaer yno’n llawer mwy na gwersyll. O’i chwmpas mae gwrthgloddiau tirwedd Rufeinig gyfan wedi goroesi, ymhlith y safleoedd Rhufeinig mwyaf trawiadol ym Mhrydain: baddondy, mansio i deithwyr, maes parêd tua 120 metr sgwâr, ffosydd dŵr, ffyrdd, cofadeiladau claddu, ateg pont, ac amffitheatr fechan tua 25 metr ar draws, yr unig un o’i bath ym Mhrydain.[[cite:g79-heneb-tomen]]",
        "Pan ailadeiladwyd y gaer mewn carreg dan Hadrian, cofnodwyd y gwaith ar ddeg o gerrig canwriad a gafwyd yn y 19eg ganrif, rhai ohonynt bellach yn yr Amgueddfa Genedlaethol.[[cite:g79-heneb-tomen]] Adeiladwyd chwe charreg ag arysgrifau Lladin, y dywedir iddynt ddod o’r gaer, i furiau Castell Harlech. Nid yw enw Rhufeinig y gaer yn hysbys; daw Tomen y Mur o’r domen Normanaidd a godwyd y tu mewn i’w chloddiau.[[cite:g73-rb-tomenymur]]",
        "## Bugail yr Ysgwrn",
        "Islaw’r bryn Rhufeinig mae’r fferm lle magwyd mab anwylaf y plwyf. Hedd Wyn oedd y cyntaf o un ar ddeg o blant Evan a Mary Evans, a symudodd y teulu i’r Ysgwrn yng ngwanwyn y flwyddyn y’i ganwyd.[[cite:bt2-ysgwrn]] Pan oedd yn un ar ddeg oed prynodd ei dad lyfr iddo ar reolau’r mesurau caeth, ac ysgrifennodd ei englyn cyntaf cyn ei ben-blwydd yn ddeuddeg. Carai ofalu am y defaid ar y mynydd, lle rhoddai’r tawelwch amser iddo fyfyrio ac ysgrifennu.[[cite:g14-conv-heddwyn]] Cymerodd yr enw barddol Hedd Wyn yn 1910.[[cite:g52-visitwales-heddwyn]]",
        "Pan ddaeth gorfodaeth filwrol, roedd rhaid i deulu fferm anfon un mab. Aeth Hedd Wyn, heddychwr Cristnogol nad oedd wedi ymrestru, ei hun yn naw ar hugain oed, i arbed ei frawd iau Robert.[[cite:bt2-ysgwrn,g52-visitwales-heddwyn]] Ymunodd â’r Ffiwsilwyr Cymreig Brenhinol yn Litherland ym mis Chwefror 1917, ac anfonodd ei awdl o Ffrainc dan yr enw Fleur de Lys. Mae’n gorwedd ym mynwent Artillery Wood yng Ngwlad Belg.[[cite:bt2-ysgwrn]]",
        "## Wedi’r Gadair Ddu",
        "Casglwyd ei gerddi yn Cerddi’r Bugail, a gwerthodd ei 1,000 copi cyntaf mewn pum diwrnod, ac yna’r 4,000 i gyd o’r argraffiad cyntaf. Wedi deiseb i Gomisiwn Beddau Rhyfel yr Ymerodraeth rhoddwyd y geiriau Y Prifardd Hedd Wyn ar ei garreg fedd, a dadorchuddiodd ei fam gerflun Merrifield yn y pentref yn 1923.[[cite:g14-conv-heddwyn]]",
        "Daeth ei englyn i’r Is-gapten D. O. Evans o Flaenau Ffestiniog yn alargerdd i’r holl wŷr ifanc a syrthiodd. Yn 1993 daeth y ffilm Hedd Wyn y ffilm Gymraeg gyntaf i’w henwebu am Oscar y ffilm orau mewn iaith dramor.[[cite:g14-conv-heddwyn]] Yn 2019 enillodd adfer yr Ysgwrn Wobr Treftadaeth Ewropeaidd, Gwobr Europa Nostra, ac ymgynghorwyd â nai Hedd Wyn, Gerald Williams, ar bob cam.[[cite:lp-yrysgwrn-europa]]",
        "## Yr atomfa ger y llyn",
        "Daeth y llyn a wnaed gan yr argaeau yn y 1920au â diwydiant newydd ddeugain mlynedd yn ddiweddarach. Dechreuwyd adeiladu atomfa Trawsfynydd ym mis Gorffennaf 1959, ar lan Llyn Trawsfynydd, ac agorodd yn 1965, yr orsaf bŵer gyntaf o’i bath i’w chodi yn y mewndir yn y Deyrnas Unedig.[[cite:g73-wo-trawsnuclear]]",
        "Ar ei hanterth cyflogai tua 600 o bobl, a rhoddodd waith i lawer wrth i’r diwydiannau llechi a mwyngloddio ddirywio. Caeodd yn 1991, ac mae’r gwaith o’i datgomisiynu bellach wedi para’n hwy na’i hoes waith.[[cite:g73-wo-trawsnuclear]] Mae plac llechen ar adeilad yr argae, ‘Trydan Niwclear / Nuclear Electric: Argae Newydd Maentwrog New Dam 1992’, yn dal i gofnodi’r cysylltiad rhwng y llyn a’r atomfa.[[cite:g73-coflein-maentwrogdam]] Dros y dŵr o’r adweithyddion mae’r lôn yn dal i ddringo i’r Ysgwrn, lle saif y Gadair Ddu yn ffermdy’r bardd o fugail.",
    ],
)


# ---------------------------------------------------------------- Ewloe
ADD["place:ewloe"] = dict(
    en=[
        "## Where was Coed Eulo?",
        "The castle stands close to the wood of Owain’s victory, but where exactly was that battle fought? The victory of 1157 has more than one name. The historian J. E. Lloyd noted that one manuscript of Brut y Tywysogion calls the place Koet Kennadlaoc, probably for Pennardd Alaog, that is Hawarden, while Gerald of Wales, the Chester annals and Jocelyn of Brakelond place the fight near Coleshill. It was David Powel and the Gwentian Brut that gave it the name Coed Eulo.[[cite:f2a-lloyd2-1157]]",
        "Lloyd also set out Owain’s plan. Owain held Basingwerk, the old stronghold at the northern end of Wat’s Dyke, which barred the road to Rhuddlan, while his sons Dafydd and Cynan held the great wood to the west, on the higher ground as far south as Hawarden. When Henry sent his main army along the coast and led his light troops into the forest himself, he walked straight into the trap.[[cite:f2a-lloyd2-1157]]",
        "Gerald of Wales remembered one of the fallen. He wrote of a greyhound that guarded the body of its master, a young Welshman killed in the battle, for more than a week, keeping off the beasts and birds of the forest.[[cite:f2a-lloyd2-1157]]",
        "## The Middle Country, 1256",
        "Ewloe lay in Tegeingl, the fourth cantref of the Middle Country, the Perfeddwlad, which under the later princes of Gwynedd took in the whole of Flintshire as far south as Connah’s Quay and Cilcain.[[cite:t3a-lloyd-tegeingl]]",
        "In the summer of 1256 the Lord Edward, heir to the English crown, came to see his castles of Diserth and Deganwy. Soon after he left, the Welsh of the four cantrefs rose against the harsh rule of his officer Geoffrey Langley and called the prince of Gwynedd to their aid. Llywelyn ap Gruffudd crossed the Conwy and within a single week had restored Gwynedd to its old bounds, carrying his arms almost to the gates of Chester.[[cite:f2a-lloyd2-1256]] Ewloe was the site of his family’s manor, and it was after this victory that he built his castle in the wood.[[cite:g04-coflein-ewloe]]",
        "## Prince of Wales",
        "Eleven years later Llywelyn’s work was crowned. On 29 September 1267, at Rhyd Chwima, the ford of Montgomery, he did homage to Henry III as prince of Wales. J. E. Lloyd called the Treaty of Montgomery ‘a remarkable triumph for Llywelyn, in the completeness with which it recognised his claims’.[[cite:g07-lloyd-montgomery]] For those years Ewloe was a castle of a Prince of Wales whose title the English crown itself had accepted.",
        "Its days as a Welsh stronghold ended with the war of 1277. That year Edward I began Flint Castle, a short way along the estuary, the first castle he founded in his campaign against Llywelyn ap Gruffudd.[[cite:fl2-cadw-visit]] Ewloe fell to the English after the war, and it was never used as a stronghold again.[[cite:g04-coflein-ewloe]] Yet it still stands in the woods of Wepre, a cry of independence raised by two princes named Llywelyn.",
    ],
    cy=[
        "## Ble roedd Coed Eulo?",
        "Saif y castell yn agos at goedwig buddugoliaeth Owain, ond ble yn union yr ymladdwyd y frwydr honno? Mae gan fuddugoliaeth 1157 fwy nag un enw. Nododd yr hanesydd J. E. Lloyd fod un o lawysgrifau Brut y Tywysogion yn galw’r lle yn Koet Kennadlaoc, am Bennardd Alaog yn ôl pob tebyg, sef Penarlâg, tra bo Gerallt Gymro, annalau Caer a Jocelyn o Brakelond yn gosod y frwydr ger Cwnsyllt. David Powel a Brut Gwent a roddodd iddi’r enw Coed Eulo.[[cite:f2a-lloyd2-1157]]",
        "Gosododd Lloyd gynllun Owain allan hefyd. Daliai Owain Ddinas Basing, yr hen gadarnle ym mhen gogleddol Clawdd Wat, a gaeai’r ffordd i Ruddlan, tra daliai ei feibion Dafydd a Chynan y goedwig fawr i’r gorllewin, ar y tir uchel cyn belled i’r de â Phenarlâg. Pan anfonodd Harri ei brif fyddin ar hyd yr arfordir ac arwain ei filwyr ysgafn i’r goedwig ei hun, cerddodd yn syth i’r fagl.[[cite:f2a-lloyd2-1157]]",
        "Cofiodd Gerallt Gymro un o’r rhai a syrthiodd. Ysgrifennodd am filgi a warchododd gorff ei feistr, Cymro ifanc a laddwyd yn y frwydr, am fwy nag wythnos, gan gadw bwystfilod ac adar y goedwig draw.[[cite:f2a-lloyd2-1157]]",
        "## Y Berfeddwlad, 1256",
        "Roedd Ewlo yn Nhegeingl, pedwerydd cantref y Berfeddwlad, a oedd dan dywysogion diweddarach Gwynedd yn cynnwys Sir y Fflint gyfan cyn belled i’r de â Chei Connah a Chilcain.[[cite:t3a-lloyd-tegeingl]]",
        "Yn haf 1256 daeth yr Arglwydd Edward, etifedd coron Lloegr, i weld ei gestyll yn Nyserth a Degannwy. Yn fuan wedi iddo adael, cododd Cymry’r pedwar cantref yn erbyn rheolaeth galed ei swyddog Geoffrey Langley a galw tywysog Gwynedd i’w cynorthwyo. Croesodd Llywelyn ap Gruffudd afon Conwy ac o fewn un wythnos roedd wedi adfer Gwynedd i’w hen ffiniau, gan ddwyn ei arfau bron hyd at byrth Caer.[[cite:f2a-lloyd2-1256]] Yn Ewlo roedd maenor ei deulu, ac wedi’r fuddugoliaeth hon y cododd ei gastell yn y coed.[[cite:g04-coflein-ewloe]]",
        "## Tywysog Cymru",
        "Un mlynedd ar ddeg yn ddiweddarach coronwyd gwaith Llywelyn. Ar 29 Medi 1267, yn Rhyd Chwima, rhyd Trefaldwyn, talodd wrogaeth i Harri III fel tywysog Cymru. Galwodd J. E. Lloyd Gytundeb Trefaldwyn yn ‘fuddugoliaeth ryfeddol i Lywelyn, yng nghyflawnder ei gydnabyddiaeth o’i hawliau’.[[cite:g07-lloyd-montgomery]] Am y blynyddoedd hynny roedd Ewlo yn gastell i Dywysog Cymru y derbyniodd coron Lloegr ei hun ei deitl.",
        "Daeth ei dyddiau fel cadarnle Cymreig i ben gyda rhyfel 1277. Y flwyddyn honno dechreuodd Edward I Gastell y Fflint, ychydig ffordd ar hyd yr aber, y castell cyntaf a sefydlodd yn ei ymgyrch yn erbyn Llywelyn ap Gruffudd.[[cite:fl2-cadw-visit]] Syrthiodd Ewlo i’r Saeson wedi’r rhyfel, ac ni chafodd ei ddefnyddio fel cadarnle byth wedyn.[[cite:g04-coflein-ewloe]] Eto mae’n dal i sefyll yng nghoed Gwepra, yn gri o annibyniaeth a godwyd gan ddau dywysog o’r enw Llywelyn.",
    ],
)


# ---------------------------------------------------------------- The Tywyn stone
ADD["event:The Tywyn stone"] = dict(
    en=[
        "## The church of the clas",
        "Long before the railway and the summer visitors, the town grew round Cadfan’s church, and the stone stands in a church that is itself very old. St Cadfan’s is known as the site of an early clas church, and its nave, with its aisles, arcades and clerestory windows, is that of the first twelfth-century building, a nave unique in Gwynedd. Two effigies of the fourteenth century lie in the chancel, a priest and a knight, by tradition Gruffudd ab Adda of Dolgoch.[[cite:g23-pcw-tywynchurch]]",
        "John Prichard restored the church in 1881–84, and its windows include one of the Virgin Mary with St Peter and St Cadfan, by Herbert Bryans, made in 1909.[[cite:g70-itb-tywyn]]",
        "## A poem for Cadfan",
        "Some three centuries after the stone was carved, a poet of the princes sang to the saint of Tywyn. Canu i Gadfan was probably made by the first Llywelyn Fardd, a poet of Gwynedd who began as a soldier and poet at the court of Owain Gwynedd, soon after 1147. In that year Abbot Morfran tried to hold Castell Cynfael, near Tywyn, for Cadwaladr, and the poem was probably his commission, to remind the new lord of the standing of Cadfan’s church.[[cite:mix5-owen-cadfan]]",
        "It is likely the earliest of the three twelfth-century poems to Welsh saints. It names two of Cadfan’s miracles, the fire carried in his clothing and the ending of a plague, and his relics, a Gospel Book and a crozier that stopped enemies from killing one another. Its only medieval copy is in the Hendregadredd Manuscript, written about 1300.[[cite:mix5-owen-cadfan,mix5-owen-cadfan-mss]]",
        "## Cadfan’s well",
        "Below the church was Cadfan’s Well, known for healing ailments of the skin, and by 1849 it had been made into two baths.[[cite:mix5-owen-cadfan,g23-lewis-towyn]] Samuel Lewis described the stone in those years as seven and a half feet long, bearing several inscriptions in very ancient characters, and noted that it had once stood upright against a tomb in the churchyard.[[cite:g23-lewis-towyn]] The stone, the church, the poem and the well together keep Cadfan’s memory alive in the town that grew round his church.",
    ],
    cy=[
        "## Eglwys y clas",
        "Ymhell cyn y rheilffordd ac ymwelwyr yr haf, tyfodd y dref o amgylch eglwys Cadfan, ac mae’r garreg yn sefyll mewn eglwys sydd ei hun yn hen iawn. Gwyddys mai safle eglwys clas gynnar yw Sant Cadfan, ac mae ei chorff, gyda’i heiliau, ei harcêd a’i ffenestri clerestori, yn perthyn i’r adeilad cyntaf o’r ddeuddegfed ganrif, corff eglwys nad oes ei debyg yng Ngwynedd. Gorwedd dau gerflun beddrod o’r bedwaredd ganrif ar ddeg yn y gangell, offeiriad a marchog, Gruffudd ab Adda o Ddolgoch yn ôl traddodiad.[[cite:g23-pcw-tywynchurch]]",
        "Adferodd John Prichard yr eglwys yn 1881–84, ac mae ei ffenestri’n cynnwys un o’r Forwyn Fair gyda Sant Pedr a Sant Cadfan, gan Herbert Bryans, a wnaed yn 1909.[[cite:g70-itb-tywyn]]",
        "## Cerdd i Gadfan",
        "Tua thair canrif wedi naddu’r garreg, canodd un o feirdd y tywysogion i sant Tywyn. Mae’n debyg mai’r Llywelyn Fardd cyntaf, bardd o Wynedd a ddechreuodd fel milwr a bardd yn llys Owain Gwynedd, a luniodd Canu i Gadfan, yn fuan wedi 1147. Y flwyddyn honno ceisiodd yr Abad Morfran ddal Castell Cynfael, ger Tywyn, dros Gadwaladr, ac mae’n debyg mai ef a gomisiynodd y gerdd, i atgoffa’r arglwydd newydd o statws eglwys Cadfan.[[cite:mix5-owen-cadfan]]",
        "Mae’n debyg mai hi yw’r gynharaf o’r tair cerdd o’r ddeuddegfed ganrif i seintiau Cymru. Mae’n enwi dwy o wyrthiau Cadfan, y tân a gariodd yn ei ddillad a diwedd pla, a’i greiriau, Llyfr Efengylau a bagl a rwystrai elynion rhag lladd ei gilydd. Mae ei hunig gopi canoloesol yn Llawysgrif Hendregadredd, a ysgrifennwyd tua 1300.[[cite:mix5-owen-cadfan,mix5-owen-cadfan-mss]]",
        "## Ffynnon Gadfan",
        "Islaw’r eglwys roedd Ffynnon Gadfan, a oedd yn enwog am wella anhwylderau’r croen, ac erbyn 1849 roedd wedi’i throi’n ddau faddon.[[cite:mix5-owen-cadfan,g23-lewis-towyn]] Disgrifiodd Samuel Lewis y garreg yn y blynyddoedd hynny fel un saith troedfedd a hanner o hyd, yn dwyn sawl arysgrif mewn llythrennau hynafol iawn, a nododd iddi unwaith sefyll ar ei thraed yn erbyn bedd yn y fynwent.[[cite:g23-lewis-towyn]] Gyda’i gilydd mae’r garreg, yr eglwys, y gerdd a’r ffynnon yn cadw cof Cadfan yn fyw yn y dref a dyfodd o amgylch ei eglwys.",
    ],
)


# ---------------------------------------------------------------- Terry Matthews
ADD["person:terry-matthews"] = dict(
    en=[
        "## Coldra House",
        "The Roman road from Caerleon runs past the house where his own story began, and that house has a history of its own. Coldra House was built in the 1860s by the Powell family, and in 1940 it opened as the Lydia Beynon Maternity Hospital. The hospital closed in 1977, and three years later his company bought the house in which he had been born.[[cite:g66-coflein-coldra]] Over twenty years he spent more than £150 million on the site.[[cite:g66-bbccy-tmatthews-cyfoeth]]",
        "## From Dollis Hill to Kanata",
        "Mitel grew fast, and in 1985 Matthews and Cowpland sold 51 per cent of it to BT, the heir of the Post Office whose research laboratories at Dollis Hill had given him his first job at sixteen.[[cite:g66-guardian-tmatthews-2000]] In Canada his businesses grew to include KRP Properties, the Brookstreet Hotel and the Marshes Golf Club at Kanata, near Ottawa.[[cite:g66-obj-mitel]] It was in Ottawa that he had first gone to work, for Microsystems International, in 1969.[[cite:g66-guardian-tmatthews-2000]]",
        "Honours followed. He was appointed OBE in 1994 and knighted in the Queen’s Birthday Honours of 2001.[[cite:g17-swansea-matthews]] In the Sunday Times list of the richest people in Wales he stood at the top once more, worth £1,090 million.[[cite:g66-bbccy-tmatthews-cyfoeth]]",
        "Swansea, where he took his degree in 1969, counted him among its century of inspiring people when the university marked its hundredth year, and named him Wales’s first billionaire.[[cite:g17-swansea-matthews]] When he was seventy-one, and still living in Canada, he was made chairman of the Swansea Bay City Region, the body set up to draw investment to Pembrokeshire, Carmarthenshire, Swansea and Neath Port Talbot.[[cite:g66-bbc-tmatthews-2014]] Even so, the place he gave most of his heart to in Wales was the hillside in Newport where he was born.",
        "## Winning the Ryder Cup for Wales",
        "The greatest prize he brought home was a sporting one. On 28 September 2001, at Wentworth in Surrey, the Ryder Cup of 2010 was given to his resort at Newport, although Scotland had been thought the favourite. The bid was chaired by Tony Lewis. The First Minister, Rhodri Morgan, called it ‘wonderful news for Wales’, and Matthews said that the decision brought ‘a new dimension to the sport by adding another nation into the golfing premier league’.[[cite:tx-ryder-bbc01]]",
        "A new course was made for it. The Twenty Ten course, the work of Ross McMurray of European Golf Design, took nine of the eighteen holes first laid out by Robert Trent Jones Junior and remodelled them almost beyond recognition, at a cost of about £20 million. The viewing banks around its last three holes could hold more people than the Millennium Stadium, and a £2 million bridge was built to reach the practice range.[[cite:tx-ryder-irishtimes]]",
        "## Four days in Newport",
        "Instead of the usual gala dinner, a Welcome to Wales concert was held at the Millennium Stadium on 29 September 2010, with Katherine Jenkins, Catherine Zeta Jones and Only Men Aloud, two days before the first Ryder Cup match ever played on Welsh soil.[[cite:g17-bbc-ryder-concert,g17-wo-ryder-concert]]",
        "Then the rain came. A seven-hour delay on the Friday forced a new format, though when play ended at 18.45 on the Saturday Europe were ahead in all six matches on the course; and on the Sunday more heavy rain pushed the twelve singles matches to the Monday, for the first time in the Cup’s eighty-three years.[[cite:g17-bbc-ryder-sat,g17-bbc-ryder-sun]] Matthews joked that the sponsors had got ‘33% extra for free’.[[cite:g17-guardian-matthews]]",
        "On the Monday, in sunshine at last, Graeme McDowell won the final singles match against Hunter Mahan, and Europe beat the United States by 14½ points to 13½ to win back the Cup, Europe’s fourth victory in the last five.[[cite:g17-bbc-ryder-mon]] Four years later the same resort welcomed the NATO summit, and when Matthews took up his work for the Swansea Bay City Region he said that he would use his global network to bring investment to south-west Wales (Dyfed and Morgannwg).[[cite:g66-bbc-tmatthews-network]]",
    ],
    cy=[
        "## Tŷ Coldra",
        "Mae’r ffordd Rufeinig o Gaerllion yn rhedeg heibio i’r tŷ lle dechreuodd ei stori ei hun, ac mae gan y tŷ hwnnw ei hanes ei hun. Codwyd Tŷ Coldra yn y 1860au gan deulu Powell, ac yn 1940 agorodd fel Ysbyty Mamolaeth Lydia Beynon. Caeodd yr ysbyty yn 1977, a thair blynedd yn ddiweddarach prynodd ei gwmni y tŷ y’i ganwyd ynddo.[[cite:g66-coflein-coldra]] Dros ugain mlynedd gwariodd fwy na £150 miliwn ar y safle.[[cite:g66-bbccy-tmatthews-cyfoeth]]",
        "## O Dollis Hill i Kanata",
        "Tyfodd Mitel yn gyflym, ac yn 1985 gwerthodd Matthews a Cowpland 51 y cant ohono i BT, etifedd Swyddfa’r Post y rhoddodd ei labordai ymchwil yn Dollis Hill ei swydd gyntaf iddo yn un ar bymtheg oed.[[cite:g66-guardian-tmatthews-2000]] Yng Nghanada tyfodd ei fusnesau i gynnwys KRP Properties, Gwesty Brookstreet a Chlwb Golff y Marshes yn Kanata, ger Ottawa.[[cite:g66-obj-mitel]] Yn Ottawa yr aeth i weithio gyntaf, i Microsystems International, yn 1969.[[cite:g66-guardian-tmatthews-2000]]",
        "Dilynodd anrhydeddau. Fe’i gwnaed yn OBE yn 1994 a’i urddo’n farchog yn Anrhydeddau Pen-blwydd y Frenhines yn 2001.[[cite:g17-swansea-matthews]] Yn rhestr y Sunday Times o bobl gyfoethocaf Cymru safai ar y brig unwaith eto, gwerth £1,090 miliwn.[[cite:g66-bbccy-tmatthews-cyfoeth]]",
        "Cyfrifodd Abertawe, lle graddiodd yn 1969, ef ymhlith ei chanrif o bobl ysbrydoledig pan ddathlodd y brifysgol ei chanmlwyddiant, a’i enwi’n biliwnydd cyntaf Cymru.[[cite:g17-swansea-matthews]] Pan oedd yn saith deg un oed, ac yn dal i fyw yng Nghanada, fe’i gwnaed yn gadeirydd Dinas-ranbarth Bae Abertawe, y corff a sefydlwyd i ddenu buddsoddiad i Sir Benfro, Sir Gâr, Abertawe a Chastell-nedd Port Talbot.[[cite:g66-bbc-tmatthews-2014]] Er hynny, y lle a gafodd y rhan fwyaf o’i galon yng Nghymru oedd y llethr yng Nghasnewydd lle’i ganwyd.",
        "## Ennill Cwpan Ryder i Gymru",
        "Un chwaraeon oedd y wobr fwyaf a ddaeth ag ef adref. Ar 28 Medi 2001, yn Wentworth yn Surrey, rhoddwyd Cwpan Ryder 2010 i’w gyrchfan yng Nghasnewydd, er mai’r Alban a ystyrid yn ffefryn. Tony Lewis oedd cadeirydd y cais. Galwodd y Prif Weinidog, Rhodri Morgan, hyn yn ‘newyddion gwych i Gymru’, a dywedodd Matthews fod y penderfyniad yn rhoi ‘dimensiwn newydd i’r gamp drwy ychwanegu cenedl arall at uwch-gynghrair golff’.[[cite:tx-ryder-bbc01]]",
        "Gwnaed cwrs newydd ar ei chyfer. Cymerodd cwrs y Twenty Ten, gwaith Ross McMurray o European Golf Design, naw o’r deunaw twll a osodwyd gyntaf gan Robert Trent Jones Junior a’u hail-lunio bron y tu hwnt i’w hadnabod, ar gost o tua £20 miliwn. Gallai’r llethrau gwylio o amgylch ei dri thwll olaf ddal mwy o bobl na Stadiwm y Mileniwm, a chodwyd pont gwerth £2 filiwn i gyrraedd y maes ymarfer.[[cite:tx-ryder-irishtimes]]",
        "## Pedwar diwrnod yng Nghasnewydd",
        "Yn lle’r cinio gala arferol, cynhaliwyd cyngerdd Croeso i Gymru yn Stadiwm y Mileniwm ar 29 Medi 2010, gyda Katherine Jenkins, Catherine Zeta Jones ac Only Men Aloud, ddeuddydd cyn y gêm Cwpan Ryder gyntaf erioed ar dir Cymru.[[cite:g17-bbc-ryder-concert,g17-wo-ryder-concert]]",
        "Yna daeth y glaw. Gorfododd oedi o saith awr ar y dydd Gwener drefn newydd, er bod Ewrop ar y blaen ym mhob un o’r chwe gêm ar y cwrs pan ddaeth y chwarae i ben am 18.45 ar y dydd Sadwrn; ac ar y dydd Sul gwthiodd rhagor o law trwm y deuddeg gêm sengl i’r dydd Llun, am y tro cyntaf yn wyth deg tair blynedd y Cwpan.[[cite:g17-bbc-ryder-sat,g17-bbc-ryder-sun]] Cellweiriodd Matthews fod y noddwyr wedi cael ‘33% yn ychwanegol am ddim’.[[cite:g17-guardian-matthews]]",
        "Ar y dydd Llun, yn yr haul o’r diwedd, enillodd Graeme McDowell y gêm sengl olaf yn erbyn Hunter Mahan, a churodd Ewrop yr Unol Daleithiau o 14½ pwynt i 13½ i ennill y Cwpan yn ôl, pedwaredd fuddugoliaeth Ewrop yn y pump diwethaf.[[cite:g17-bbc-ryder-mon]] Bedair blynedd yn ddiweddarach croesawodd yr un gyrchfan uwchgynhadledd NATO, a phan ddechreuodd Matthews ar ei waith i Ddinas-ranbarth Bae Abertawe dywedodd y byddai’n defnyddio ei rwydwaith byd-eang i ddod â buddsoddiad i dde-orllewin Cymru (Dyfed a Morgannwg).[[cite:g66-bbc-tmatthews-network]]",
    ],
)


# ---------------------------------------------------------------- Saundersfoot
ADD["town:town-saundersfoot"] = dict(
    en=[
        "## St Issell’s parish in 1849",
        "Bill Frost’s village had grown up around coal, and in his boyhood the parish looked much as Samuel Lewis found it. In 1849 Saundersfoot was a village in the parish of St Issell’s, which with the village had 1,552 people. Samuel Lewis described a land of steep hills and deep wooded dingles, in sharp contrast to the coal workings close by.[[cite:f2a-lewis-stissells]]",
        "Even then the first visitors came. A few families who wanted peace and quiet spent the summer here, preferring the simple inns of the parish to the gaieties of Tenby, and the sands were very good for sea-bathing. The beach was rich in shells, and the miners found fossils deep underground, among them the ‘turtle’ or ‘scorpion’ stone, which took a beautiful polish.[[cite:f2a-lewis-stissells]]",
        "## Coal of the finest kind",
        "The anthracite of the parish, Lewis wrote, was ninety-five per cent carbon, and there was plenty of ironstone and limestone too. The ironstone had once been worked on a large scale by the Penbrey Iron Company, and he expected it soon to be worked again.[[cite:f2a-lewis-stissells]] The harbour company of 1829 joined the port by tramways to the collieries of St Issell’s and of the next parish, Begelly.[[cite:f2a-lewis-stissells]]",
        "In 1846 an Act of Parliament set up the Tenby, Saundersfoot and South Wales railway company, with power to buy the works at Saundersfoot. It planned a line from Tenby, with a short branch to the harbour, to meet the great South Wales railway; but in 1849 it had not even been begun, because the South Wales line was slow to reach the county.[[cite:f2a-lewis-stissells]]",
        "## Hean Castle and the old school",
        "Above the village, Lewis wrote, the greatest ornament of this part of the county was the wooded hill on which stood Hean Castle, with wide views over the sea. Its estate had once belonged to the Wogans of Wiston. Kilgetty, an old mansion in the parish, was the birthplace of the late Lord Milford.[[cite:f2a-lewis-stissells]] The parish church stood, he wrote, romantically in one of the wooded dells, its square embattled tower seen above the trees.[[cite:f2a-lewis-stissells]] A few years later it was restored by J. R. Kempson of Hereford, and it reopened on 30 August 1864.[[cite:g03-cadw-stissell]]",
        "Schooling here had a long history. In 1712 John Jones left £300 so that fifteen boys and fifteen girls of poor families could be taught free, and by 1849 the money helped to keep a National school in a schoolhouse in the churchyard. Three Sunday schools were held as well, for the Church, the Calvinistic Methodists and the Wesleyans.[[cite:f2a-lewis-stissells]]",
        "## Rehearsing for the beaches of 1944",
        "Nearly a century after Lewis wrote, in the summer of 1943, the sands near Saundersfoot saw a rehearsal for war. In Exercise Jantzen, from 22 July to 5 August, troops and vessels were loaded at Port Talbot, Swansea and Tenby and landed on the beaches north of Tenby, at Saundersfoot. Its aim was to practise keeping an army supplied across an open beach, down to building an advanced landing ground for aircraft.[[cite:f2a-rafbu-jantzen]]",
        "Two Beach Groups took part, with RAF Beach Units beside them, and the fleet gathered landing craft, landing barges, thirty-six coasters and sixteen Alligator amphibians. Landing craft were so scarce that many units came to the beach by road instead. An RAF Servicing Commando unit landed from a coaster at Port Talbot and went to work at the advanced landing ground.[[cite:f2a-rafbu-jantzen]] The little harbour built for coal had become, for a few weeks, a school for the greatest landing of the war.",
    ],
    cy=[
        "## Plwyf Llanusyllt yn 1849",
        "Roedd pentref Bill Frost wedi tyfu o amgylch y glo, ac yn ei blentyndod edrychai’r plwyf yn debyg iawn i’r hyn a welodd Samuel Lewis. Yn 1849 pentref ym mhlwyf Llanusyllt oedd Saundersfoot, ac roedd 1,552 o bobl yn y plwyf gyda’r pentref. Disgrifiodd Samuel Lewis wlad o fryniau serth a phantiau coediog dwfn, yn wrthgyferbyniad llwyr i’r gweithfeydd glo gerllaw.[[cite:f2a-lewis-stissells]]",
        "Hyd yn oed bryd hynny deuai’r ymwelwyr cyntaf. Treuliai ambell deulu a chwenychai heddwch a thawelwch yr haf yma, gan ffafrio tafarnau syml y plwyf i rialtwch Dinbych-y-pysgod, ac roedd y traethau’n dda iawn i ymdrochi. Roedd y traeth yn llawn cregyn, a châi’r glowyr ffosilau yn ddwfn dan ddaear, yn eu plith y garreg ‘crwban’ neu ‘sgorpion’, a gymerai sglein hardd.[[cite:f2a-lewis-stissells]]",
        "## Y glo gorau oll",
        "Roedd glo carreg y plwyf, ysgrifennodd Lewis, yn naw deg pump y cant o garbon, ac roedd digon o fwyn haearn a chalchfaen hefyd. Bu Cwmni Haearn Pen-bre yn gweithio’r mwyn haearn ar raddfa fawr unwaith, a disgwyliai ef iddo gael ei weithio eto cyn hir.[[cite:f2a-lewis-stissells]] Cysylltodd cwmni’r harbwr o 1829 y porthladd â thramffyrdd i lofeydd Llanusyllt a’r plwyf nesaf, Begeli.[[cite:f2a-lewis-stissells]]",
        "Yn 1846 sefydlodd Deddf Seneddol gwmni rheilffordd Dinbych-y-pysgod, Saundersfoot a De Cymru, gyda grym i brynu’r gweithfeydd yn Saundersfoot. Bwriadai linell o Ddinbych-y-pysgod, gyda changen fer i’r harbwr, i gwrdd â rheilffordd fawr De Cymru; ond yn 1849 nid oedd wedi’i dechrau hyd yn oed, am fod llinell De Cymru yn araf yn cyrraedd y sir.[[cite:f2a-lewis-stissells]]",
        "## Hean Castle a’r hen ysgol",
        "Uwchben y pentref, ysgrifennodd Lewis, addurn mwyaf y rhan hon o’r sir oedd y bryn coediog y safai Hean Castle arno, â golygfeydd eang dros y môr. Bu ei ystad unwaith yn eiddo i deulu Wogan o Gas-wis. Kilgetty, hen blasty yn y plwyf, oedd man geni’r diweddar Arglwydd Milford.[[cite:f2a-lewis-stissells]] Safai eglwys y plwyf, ysgrifennodd, yn rhamantus yn un o’r pantiau coediog, a’i thŵr sgwâr â bylchfuriau i’w weld uwchben y coed.[[cite:f2a-lewis-stissells]] Ychydig flynyddoedd wedyn fe’i hadferwyd gan J. R. Kempson o Henffordd, ac ailagorodd ar 30 Awst 1864.[[cite:g03-cadw-stissell]]",
        "Roedd gan addysg yma hanes hir. Yn 1712 gadawodd John Jones £300 er mwyn i bymtheg o fechgyn a phymtheg o ferched o deuluoedd tlawd gael eu dysgu am ddim, ac erbyn 1849 roedd yr arian yn helpu i gynnal ysgol Genedlaethol mewn ysgoldy yn y fynwent. Cynhelid tair ysgol Sul hefyd, i’r Eglwys, i’r Methodistiaid Calfinaidd ac i’r Wesleaid.[[cite:f2a-lewis-stissells]]",
        "## Ymarfer ar gyfer traethau 1944",
        "Bron ganrif wedi i Lewis ysgrifennu, yn haf 1943, gwelodd y traethau ger Saundersfoot ymarfer ar gyfer rhyfel. Yn Ymarfer Jantzen, o 22 Gorffennaf hyd 5 Awst, llwythwyd milwyr a llongau ym Mhort Talbot, Abertawe a Dinbych-y-pysgod a’u glanio ar y traethau i’r gogledd o Ddinbych-y-pysgod, yn Saundersfoot. Ei nod oedd ymarfer cadw byddin mewn cyflenwad ar draws traeth agored, hyd at godi maes glanio blaen i awyrennau.[[cite:f2a-rafbu-jantzen]]",
        "Cymerodd dau Grŵp Traeth ran, gydag Unedau Traeth yr RAF wrth eu hochr, a chasglodd y llynges fadau glanio, ceiliogod glanio, tri deg chwech o longau arfordir ac un ar bymtheg o gerbydau amffibiaid Alligator. Roedd badau glanio mor brin nes i lawer o unedau ddod i’r traeth ar y ffordd yn lle hynny. Glaniodd uned Commando Gwasanaethu’r RAF o long arfordir ym Mhort Talbot a mynd i weithio ar y maes glanio blaen.[[cite:f2a-rafbu-jantzen]] Roedd yr harbwr bach a godwyd i’r glo wedi troi, am ychydig wythnosau, yn ysgol ar gyfer glaniad mwyaf y rhyfel.",
    ],
)
