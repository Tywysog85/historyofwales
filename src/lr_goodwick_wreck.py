"""The Goodwick wreck: a long read (story-goodwick-wreck.html, /en/long-reads/goodwick-wreck, /cy/erthyglau/llongddrylliad-wdig).
The small trading ship of about 1588 to 1624 on the beach at Goodwick, scheduled on 19 August 2026.

Read for this page: Coflein NPRN 416723 (Julian Whitewright, September 2026); Cadw's scheduled monument report PE577;
the Royal Commission's news of 7 September 2026; Dyfed Archaeological Trust, Arfordir report 2012-13, pp. 8-10; George
Owen, The Description of Penbrokshire (1603), Cymmrodorion Record Series 1, 1892, on Fishguard and the herring; E. A.
Lewis, The Welsh Port Books 1550-1603 (1927), introduction. Where the Commission's news and Coflein differ on carvel
building, Coflein and Cadw are followed. The short section on the Fishguard page (src/five_ten_disc1221a.py) links here.
"""
from lrkit import PD, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gow-")
_COF = "https://coflein.gov.uk/en/sites/416723"
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=4463"
_NEWS = "https://rcahmw.gov.uk/new-protection-for-an-old-ship-goodwick-wreck-secured-for-future-generations/"
_ARF = "https://heneb.org.uk/archive/dyfed/arfordir/reports/arfordirreport2012-13.pdf"
_OWEN = "https://archive.org/details/11481237bsb"
_WPB = "https://archive.org/details/welsh-port-books-1550-1603"
_SPEED = "Penbrokshyre described and the sittuations both of Penbroke and St. Davids shewed in due form as they were taken by - John Speed ; Jodocus Hondius caelavit - btv1b53056282s (1 of 2).jpg"

FIGS = {
    "gow-map": fig(_SPEED, "John Speed and Jodocus Hondius (Bibliothèque nationale de France)", PD,
        "Pembrokeshire as John Speed mapped it in the years when the Goodwick ship was sailing: Fishguard lies on the north coast, looking to Ireland",
        "Sir Benfro fel y mapiwyd hi gan John Speed yn y blynyddoedd pan oedd llong Wdig yn hwylio: saif Abergwaun ar arfordir y gogledd, yn wynebu Iwerddon", 6768, 5288),
    "gow-sands": fig("Groyne, Goodwick Sands - geograph.org.uk - 4528857.jpg", "Derek Harper", SA2,
        "Goodwick Sands and Fishguard Bay: the ship lies buried in the foreshore of this harbour",
        "Traeth Wdig a Bae Abergwaun: mae’r llong wedi’i chladdu ym mlaendraeth yr harbwr hwn", 1920, 1265),
    "gow-harbour": fig("Goodwick Harbour and East Breakwater - geograph.org.uk - 2651630.jpg", "Stuart Logan", SA2,
        "Goodwick harbour and its breakwater today, built long after the little ship was lost",
        "Harbwr Wdig a’i forglawdd heddiw, a godwyd ymhell ar ôl colli’r llong fach", 3648, 2736),
}

CITES = dict([
    _src("cof", "Coflein, Goodwick Wreck 1 (416723)", "Coflein, Llongddrylliad Wdig 1 (416723)",
         "Goodwick Wreck 1", "Julian Whitewright, Royal Commission on the Ancient and Historical Monuments of Wales, NPRN 416723, September 2026", "Julian Whitewright, Comisiwn Brenhinol Henebion Cymru, NPRN 416723, Medi 2026",
         "The full record: the visits from 2012 to 2025, every timber measured, the failed tree-ring test of 2016 and the oxygen isotope date of AD 1588–1624.",
         "Y cofnod llawn: yr ymweliadau o 2012 hyd 2025, pob pren a fesurwyd, prawf cylchoedd coed aflwyddiannus 2016 a’r dyddiad isotop ocsigen, 1588–1624.", _COF),
    _src("cadw", "Cadw, scheduled monument PE577", "Cadw, heneb gofrestredig PE577",
         "Wreck on Goodwick Beach 200m NE of Ocean Lab Building", "Cadw, Scheduled Monuments Full Report, designated 19 August 2026", "Cadw, Adroddiad Llawn Henebion Cofrestredig, dynodwyd 19 Awst 2026",
         "Why the ship is protected: the only one of its kind known in Wales, built of oak, ash and pine; a protected circle 40 metres across.",
         "Pam y gwarchodir y llong: yr unig un o’i bath y gwyddys amdani yng Nghymru, o dderw, ynn a phinwydd; cylch gwarchodedig 40 metr ar draws.", _CADW),
    _src("news", "Royal Commission, Goodwick wreck protected (2026)", "Comisiwn Brenhinol, gwarchod llongddrylliad Wdig (2026)",
         "New Protection for an Old Ship: Goodwick Wreck Secured for Future Generations", "RCAHMW news, 7 September 2026", "Newyddion CBHC, 7 Medi 2026",
         "How the ship was surveyed without digging, and what visitors may and may not do.",
         "Sut yr arolygwyd y llong heb gloddio, a’r hyn y caiff ymwelwyr ei wneud a pheidio â’i wneud.", _NEWS),
    _src("arf", "Dyfed Archaeological Trust, Arfordir 2012–13", "Ymddiriedolaeth Archaeolegol Dyfed, Arfordir 2012–13",
         "Arfordir – Coastal Heritage 2012–2013", "J. Meek and M. Bell, Dyfed Archaeological Trust, report 2013/23, pp. 8–10", "J. Meek ac M. Bell, Ymddiriedolaeth Archaeolegol Dyfed, adroddiad 2013/23, tt. 8–10",
         "The first report: Mr W. C. Philips and the wreck uncovered by the spring tides of May 2012.",
         "Yr adroddiad cyntaf: Mr W. C. Philips a’r llongddrylliad a ddinoethwyd gan orllanw Mai 2012.", _ARF),
    _src("owen", "George Owen, Description of Penbrokshire (1603)", "George Owen, Description of Penbrokshire (1603)",
         "The Description of Penbrokshire", "George Owen of Henllys, 1603, edited by Henry Owen, Cymmrodorion Record Series 1, London, 1892", "George Owen, Henllys, 1603, golygwyd gan Henry Owen, Cymmrodorion Record Series 1, Llundain, 1892",
         "Fishguard as a haven for small ships and a place of herrings, written while the Goodwick ship was new.",
         "Abergwaun yn hafan i longau bach ac yn lle penwaig, a ysgrifennwyd pan oedd llong Wdig yn newydd.", _OWEN),
    _src("wpb", "Lewis, The Welsh Port Books 1550–1603", "Lewis, The Welsh Port Books 1550–1603",
         "The Welsh Port Books (1550–1603)", "Edward Arthur Lewis, Cymmrodorion Record Series 12, London, 1927", "Edward Arthur Lewis, Cymmrodorion Record Series 12, Llundain, 1927",
         "The customs books of the age of Elizabeth: the ships and cargoes of Pembrokeshire, the trade with Wexford, the malt of the Severn and the herring sent north.",
         "Llyfrau tollau oes Elisabeth: llongau a llwythi Sir Benfro, y fasnach â Wexford, brag Hafren a’r penwaig a anfonid i’r gogledd.", _WPB),
])

TITLE = "The Goodwick Wreck: A Pembrokeshire Ship from the Age of Elizabeth"
TITLE_CY = "Llongddrylliad Wdig: Llong o Sir Benfro o Oes Elisabeth"

P_EN = _own([
    "Mr W. C. Philips had lived and worked in Goodwick harbour all his life, and he knew every yard of its sand. In May 2012, when the big spring tides had drawn the sea back further than usual, he saw something there that he had never seen before. The ribs and planks of a ship were sticking up out of a shallow pool.[[arf]]",
    "He told the archaeologists. They thought at first that it was a fishing smack of the 1800s, one more among the many lost in that busy bay.[[arf]] They were out by more than two centuries. The ship on Goodwick beach was built of trees felled between 1588, the year of the Spanish Armada, and 1624.[[cof]] It is the only ship of its kind known in Wales, and since August 2026 it has been protected by law.[[cadw]]",
    "|| What | The buried hull of a small wooden trading ship",
    "|| When | Built from oak felled between AD 1588 and 1624",
    "|| Where | On the beach at Goodwick, inside Fishguard harbour, Pembrokeshire",
    "|| Found | Reported by Mr W. C. Philips on 14 May 2012",
    "|| Size | A hull 13 metres long that can be traced in the sand, 4 to 5 metres wide, with more below",
    "|| Now | A scheduled monument, PE577, since 19 August 2026; left buried where it lies",
    "|| How we know | Archaeology: the timbers and the dating of the wood; recorded: George Owen and the customs books on the trade of the bay",
    "!! gow-map",
    "## A Shape in the Pool",
    "The beach at Goodwick is wide and flat, and the tide goes out a long way. The bay has always been a refuge for ships, and a graveyard for some of them. More than forty wrecks are on record in and around the harbour.[[arf]] So when Heneb’s forerunner, Dyfed Archaeological Trust, sent people down at the next low tide, there were plenty of names to choose from.[[arf]]",
    "They went out with Mr Philips and measured what they could see. There was not much of it, a curve of timber ends and some planking, about twelve metres from one end to the other. They looked through the lists of lost smacks for a vessel of the right size.[[arf]] None could be proved to be the one. The sand came and went, the wreck was covered and uncovered, and the ship kept its name to itself. It still does.",
    "In 2021 the Royal Commission on the Ancient and Historical Monuments of Wales went back.[[cof]] Its maritime team has been working its way around the whole coast, and since that year it has surveyed nearly fifty wrecks that lie between high and low water, along with old harbours, fish traps and drowned forests.[[news]] At Goodwick they found the timbers much as they had been in 2012. The more they looked at them, the older they seemed.",
    "## Reading a Ship Without Digging It Up",
    "Old wood that has been kept wet for four hundred years is as soft as cheese. Let it dry and it cracks and crumbles. So the Commission decided to leave the ship in its bed and to learn all it could from outside.[[news]]",
    "In March 2022 overlapping photographs were taken and joined by computer into an exact model of the wreck in three dimensions. Anyone with a telephone or a computer can turn it round and look at it.[[cof,news]] In July 2023 the archaeologists pushed long thin probes down through the sand, over and over, to feel for wood. In the middle of the ship they went down a metre and a quarter, and there was still timber beneath.[[cof]] Instruments that measure magnetism picked out more remains lying near the ends of the hull.[[cadw]]",
    "In August and November 2025 they came back once more and took fourteen small samples of wood, to learn which trees the builders had used.[[cof]] The answer is oak, ash and pine.[[cadw]]",
    "Put together, all this gives a clear picture. The ship is lying on its side. One whole flank of it, from low in the hull to the upper works above the waterline, is probably there still under the sand, along with part of the deck.[[cof]] The upper works of a ship are nearly always the first thing to be lost. At Goodwick the sea laid the ship down and tucked it in.",
    "!! gow-sands",
    "## Beams, Planks and Pegs",
    "Look closely at the measurements and the shipwright’s day begins to come back.",
    "Two stout beams, each about as thick as a man’s thigh, cross the hull 1.8 metres apart.[[cof]] They were the front and back of the cargo hatch, the square opening in the deck through which barrels and sacks were swung down into the hold. Smaller beams run off on either side, about half a metre from one to the next, to carry the deck.[[cof]] You could stand on that deck and hear the cargo shifting under your feet.",
    "The outer planks were an inch and a half thick. They were held to the frames with pegs of wood called treenails, each an inch and a quarter across, spaced four or five inches apart along the rib.[[cof]] A treenail has a great advantage over iron. It swells when it is wet, and it never rusts. Only at the ends of the ship, where the planks came together at the stem or the stern, did the builders use iron nails. The nails have rusted away, but the square holes they left are still sharp enough to measure.[[cof]] A strip of thicker planking, three inches deep, ran along the side as a wale, to stiffen the hull and take the knocks when she came alongside.[[cof]]",
    "Even the enemies of the ship have left their mark. The timbers that stand up out of the sand are riddled with the holes of shipworm.[[cof]] The ones that stayed buried are sound.",
    "## A New Way to Build",
    "The most interesting thing about the Goodwick ship is how her planks were laid. For many centuries the ships of northern Europe were built in clinker fashion. Each plank overlapped the one below, like slates on a roof, and was nailed to it along the edge. The shell was made first, and the ribs were fitted into it afterwards. The great medieval ship found in the river Usk at Newport was built like that.",
    "-> story-newport-ship.html | The Newport Ship",
    "Then a new fashion spread up from the south. In a carvel ship the planks lie edge to edge, quite smooth, and are fastened to the ribs behind them. The result is a stronger hull that can be built bigger, and pierced for guns. In the course of the 1500s the royal navies and the ocean merchants went over to it.[[cadw]] What is much less well known is when and how the ordinary shipwrights of small harbours learned the same trick, for nobody wrote it down, and very few of their ships have been found.[[news,cadw]]",
    "Goodwick supplies an answer. Every one of the outer planks that has been studied is laid in the carvel way, with no sign of the old overlapping.[[cof]] In the years around 1600, then, a modest little trader in the Irish Sea was already being built in the up-to-date style. Julian Whitewright, who leads the Commission’s work at sea, calls the wreck a rare survival from a time of great change in shipbuilding.[[news]]",
    "## The Clock Inside the Oak",
    "How can anyone tell when a tree was felled, if it was four hundred years ago and nobody made a note?",
    "The usual way is to count and measure the rings in the wood. A tree makes a wide ring in a good summer and a narrow one in a bad year, and the pattern can be matched against a long master list. That was tried at Goodwick in 2016. It did not work. The pieces of wood would not match.[[cof]]",
    "Then, in 2025, scientists at Swansea University tried a newer method on a piece left over from the earlier test, working with the tree-ring laboratory of the University of Wales Trinity Saint David.[[cof,news]] Every ring in an oak is made partly from the water the tree drank that summer. The oxygen in rain is not all the same, and the balance shifts a little from a wet summer to a dry one. So each ring holds a chemical trace of its own year’s weather. Match the traces, and you have the date.",
    "This time the answer came. The oak had been cut down between 1588 and 1624.[[cof]] Shipbuilders liked to use their oak green, soon after felling, while it was still easy to shape. So the ship was built in those years, or very soon afterwards.[[cof]] A method worked out in Wales had given a birthday to a ship in Wales.",
    "## What George Owen Saw",
    "We can go further, for as it happens one of the finest writers in Wales was describing this very harbour when the ship was new.",
    "George Owen lived at Henllys, a few miles up the coast near Newport, and in 1603 he finished his great account of Pembrokeshire. He followed the river Gwaun down from the hills, under Fishguard bridge and into the sea, where, he wrote, it made",
    "> a faier havon & good harborowe for barckes & shippes of smale burthen much haunted for store of hearinges taken there yerely | George Owen, The Description of Penbrokshire, 1603",
    "In plain words, it was a fair haven and a good harbour for barks and ships of small burden, crowded every year by those who came for the herring.[[owen]] “Shippes of smale burthen”: it might almost be a description of the wreck.",
    "The herring, Owen says, was called the king of fish. The shoals came in from August until nearly Christmas. The men of the bay shot their nets in the evening, the later the better, and hauled them at dawn with whatever God was pleased to send.[[owen]] Fishguard, Newport and Dinas had had the fish from the very beginning, longer than anywhere else in the county. In 1602 the shoals were so thick all the way from the Teifi to Amroth that it looked to him as if the herring had laid siege to the land by sea.[[owen]]",
    "## Malt, Herring and the Road to Wexford",
    "There is another witness, and a drier one. In the reign of Elizabeth the officers of the customs had to write down the ships that came and went, and what they carried. Their books for Wales survive from 1550 to 1603, and Edward Arthur Lewis published them in 1927.[[wpb]]",
    "They show a coast alive with little ships. Vessels from Milford, Tenby, St Davids and Fishguard carried corn and barley malt from the creeks of the Severn up into Cardigan Bay, and other goods from Bristol.[[wpb]] Towards the end of the century herring was going the other way, from Nefyn, Pwllheli and Barmouth, and from Fishguard too, up to the ports of Chester and Lancashire.[[wpb]] And there was Ireland. Wexford lies straight across the water from Fishguard, and it was the chief port for all the Irish trade of Pembrokeshire, which sent out coal and culm, as the fine hard coal of the county was called.[[wpb]]",
    "None of the ships in those books can be tied to the timbers on the beach. But this is the life the Goodwick ship was made for. Cadw thinks from her size that she worked along the coast, or across to Ireland, or both.[[cadw]] Picture four or five men, with a boy to cook. There was malt in the hold one month and salted herring the next, and a skipper who could find his way into Fishguard in the dark by the shape of the hills. Cymraeg (Welsh) would have been heard on her deck, and Irish and English on the quays where she tied up.",
    "!! gow-harbour",
    "## How Was She Lost?",
    "Nobody knows. There is no record of a wreck that fits, and the sand has not yet told us. She may have dragged her anchor in a northerly gale, which blows straight into the bay. She may have been run ashore to save her crew. Or she may simply have been old, and been left on the beach to end her days. One end of the hull is complete, but it is not even certain yet whether it is the bow or the stern.[[cof]]",
    "The answer may be down there still. Cadw believes there is a strong chance that things belonging to the ship and her crew lie with her in the sand.[[cadw]] A pot, a shoe or a merchant’s seal would say more than any number of planks. One day, perhaps, they will be looked for. In the meantime they are safer where they are.",
    "The bay went on to see a great deal more history. In February 1797 the last invading army ever to land in Britain laid down its arms on Goodwick Sands. The French soldiers who stacked their muskets there cannot have known that a ship from the days of the Armada lay hidden in the same shore. Nor, for that matter, did the people of Fishguard who had come to watch.",
    "## Protected for Wales",
    "In April 2026 the Commission sent its report to Cadw, and on 19 August the wreck was made a scheduled monument, with the same protection in law as a castle or a stone circle.[[news,cadw]] It covers a circle of the beach forty metres across.[[cadw]]",
    "The beach is open to everyone, and so is the wreck, on the days when the sand allows it to be seen.[[news]] But nothing must be touched. To dig there, to take a piece of wood, even to do damage without meaning to, is against the law.[[news]] Most of the time there is only a pool of water and a few dark stumps, or nothing at all. The best view is on a screen, where the Commission’s model shows each timber in its place.",
    "It was a man of the harbour who first saw that something was there and took the trouble to tell somebody. Because of him, Wales has a ship from the age of George Owen, built by craftsmen who had learned the newest way of their trade, and made to carry malt and herring between the harbours of the west. For four hundred years people walked over her at low tide. Now we know what lies under the sand, and she can rest there with her name still kept to herself.",
])

P_CY = _own([
    "Bu Mr W. C. Philips yn byw ac yn gweithio yn harbwr Wdig ar hyd ei oes, ac adwaenai bob llathen o’i dywod. Ym mis Mai 2012, pan oedd y gorllanw mawr wedi tynnu’r môr yn ôl ymhellach nag arfer, gwelodd rywbeth yno nas gwelsai erioed o’r blaen. Roedd asennau a phlanciau llong yn codi o bwll bas.[[arf]]",
    "Rhoddodd wybod i’r archaeolegwyr. Meddylient ar y dechrau mai smac bysgota o’r 1800au oedd hi, un arall o’r llu a gollwyd yn y bae prysur hwnnw.[[arf]] Roeddent fwy na dwy ganrif ohoni. Codwyd y llong ar draeth Wdig o goed a gwympwyd rhwng 1588, blwyddyn Armada Sbaen, a 1624.[[cof]] Hi yw’r unig long o’i bath y gwyddys amdani yng Nghymru, ac ers Awst 2026 mae’r gyfraith yn ei gwarchod.[[cadw]]",
    "|| Beth | Corff claddedig llong fasnach fach o bren",
    "|| Pryd | Codwyd o dderw a gwympwyd rhwng 1588 a 1624 OC",
    "|| Ble | Ar y traeth yn Wdig, y tu mewn i harbwr Abergwaun, Sir Benfro",
    "|| Darganfuwyd | Rhoddodd Mr W. C. Philips wybod amdani ar 14 Mai 2012",
    "|| Maint | Corff 13 metr o hyd y gellir ei olrhain yn y tywod, 4 i 5 metr o led, a rhagor oddi tano",
    "|| Heddiw | Heneb gofrestredig, PE577, ers 19 Awst 2026; wedi’i gadael wedi’i chladdu lle mae",
    "|| Sut y gwyddom | Archaeoleg: y coed a dyddio’r pren; wedi’i gofnodi: George Owen a’r llyfrau tollau ar fasnach y bae",
    "!! gow-map",
    "## Siâp yn y Pwll",
    "Mae traeth Wdig yn llydan ac yn wastad, ac mae’r llanw’n mynd allan ymhell. Bu’r bae erioed yn lloches i longau, ac yn fynwent i rai ohonynt. Mae mwy na deugain o longddrylliadau ar gofnod yn yr harbwr ac o’i amgylch.[[arf]] Felly pan anfonodd rhagflaenydd Heneb, Ymddiriedolaeth Archaeolegol Dyfed, bobl i lawr ar y trai nesaf, roedd digon o enwau i ddewis o’u plith.[[arf]]",
    "Aethant allan gyda Mr Philips a mesur yr hyn a allent ei weld. Nid oedd llawer ohoni, cromlin o bennau coed a pheth plancio, tua deuddeg metr o’r naill ben i’r llall. Edrychasant drwy’r rhestrau o smaciau coll am long o’r maint iawn.[[arf]] Ni ellid profi mai’r un oedd dim un ohonynt. Daeth y tywod ac aeth, gorchuddiwyd y llongddrylliad a’i ddinoethi, a chadwodd y llong ei henw iddi’i hun. Mae’n dal i wneud.",
    "Yn 2021 aeth Comisiwn Brenhinol Henebion Cymru yn ôl.[[cof]] Mae ei dîm morwrol wedi bod yn gweithio’i ffordd o amgylch yr holl arfordir, ac ers y flwyddyn honno mae wedi arolygu bron i hanner cant o longddrylliadau sy’n gorwedd rhwng penllanw a distyll, ynghyd â hen harbyrau, trapiau pysgod a choedwigoedd boddedig.[[news]] Yn Wdig cawsant y coed yn ddigon tebyg i fel yr oeddent yn 2012. Po fwyaf yr edrychent arnynt, hynaf yn y byd yr ymddangosent.",
    "## Darllen Llong heb ei Chodi",
    "Mae hen bren a gadwyd yn wlyb am bedwar can mlynedd mor feddal â chaws. Gadewch iddo sychu ac mae’n cracio ac yn chwalu. Felly penderfynodd y Comisiwn adael y llong yn ei gwely a dysgu cymaint ag y gallai o’r tu allan.[[news]]",
    "Ym mis Mawrth 2022 tynnwyd lluniau sy’n gorgyffwrdd a’u cysylltu â chyfrifiadur yn fodel tri dimensiwn manwl o’r llongddrylliad. Gall unrhyw un â ffôn neu gyfrifiadur ei droi ac edrych arno.[[cof,news]] Yng Ngorffennaf 2023 gwthiodd yr archaeolegwyr chwiliedyddion hir tenau i lawr drwy’r tywod, drosodd a throsodd, i deimlo am bren. Yng nghanol y llong aethant i lawr fetr a chwarter, ac roedd coed yno o hyd oddi tano.[[cof]] Cododd offer sy’n mesur magnetedd ragor o olion yn gorwedd ger pennau’r corff.[[cadw]]",
    "Yn Awst a Thachwedd 2025 daethant yn ôl unwaith eto a chymryd pedwar sampl ar ddeg bach o bren, i ddysgu pa goed a ddefnyddiodd yr adeiladwyr.[[cof]] Derw, ynn a phinwydd yw’r ateb.[[cadw]]",
    "O roi hyn i gyd at ei gilydd ceir darlun clir. Mae’r llong yn gorwedd ar ei hochr. Mae un ystlys gyfan ohoni, o waelod y corff hyd y rhannau uchaf uwchben y llinell ddŵr, yno o hyd o dan y tywod yn ôl pob tebyg, gyda rhan o’r dec.[[cof]] Rhannau uchaf llong yw’r peth cyntaf i’w golli bron bob tro. Yn Wdig rhoddodd y môr y llong i orwedd a’i lapio’n glyd.",
    "!! gow-sands",
    "## Trawstiau, Planciau a Phegiau",
    "Edrychwch yn fanwl ar y mesuriadau ac mae diwrnod gwaith y saer llongau’n dechrau dod yn ôl.",
    "Mae dau drawst cadarn, pob un tua’r un trwch â chlun dyn, yn croesi’r corff 1.8 metr oddi wrth ei gilydd.[[cof]] Dyna flaen a chefn hatsh y cargo, yr agoriad sgwâr yn y dec y câi casgenni a sachau eu gostwng drwyddo i’r howld. Mae trawstiau llai’n rhedeg ymlaen bob ochr, tua hanner metr o’r naill i’r llall, i gynnal y dec.[[cof]] Gallech sefyll ar y dec hwnnw a chlywed y llwyth yn symud o dan eich traed.",
    "Roedd y planciau allanol yn fodfedd a hanner o drwch. Fe’u daliwyd wrth yr asennau â phegiau pren, neu hoelion pren, pob un yn fodfedd a chwarter ar draws, bedair neu bum modfedd ar wahân ar hyd yr asen.[[cof]] Mae gan hoelen bren fantais fawr dros haearn. Mae’n chwyddo pan fydd yn wlyb, ac nid yw byth yn rhydu. Dim ond ym mhennau’r llong, lle deuai’r planciau at ei gilydd wrth y pen blaen neu’r starn, y defnyddiodd yr adeiladwyr hoelion haearn. Mae’r hoelion wedi rhydu ymaith, ond mae’r tyllau sgwâr a adawsant yn ddigon miniog i’w mesur o hyd.[[cof]] Rhedai stribed o blancio tewach, tair modfedd o drwch, ar hyd yr ochr i gryfhau’r corff ac i gymryd yr ergydion pan ddeuai at y cei.[[cof]]",
    "Mae hyd yn oed gelynion y llong wedi gadael eu hôl. Mae’r coed sy’n codi o’r tywod yn dyllau i gyd gan bryfed llongau.[[cof]] Mae’r rhai a arhosodd wedi’u claddu yn gadarn.",
    "## Ffordd Newydd o Adeiladu",
    "Y peth mwyaf diddorol am long Wdig yw sut y gosodwyd ei phlanciau. Am ganrifoedd lawer codid llongau gogledd Ewrop yn y dull clincer. Gorgyffyrddai pob planc â’r un islaw, fel llechi ar do, a’i hoelio wrtho ar hyd yr ymyl. Gwneid y gragen yn gyntaf, a gosodid yr asennau ynddi wedyn. Felly y codwyd y llong ganoloesol fawr a gafwyd yn afon Wysg yng Nghasnewydd.",
    "-> story-newport-ship.html | Llong Casnewydd",
    "Yna ymledodd ffasiwn newydd o’r de. Mewn llong garfel mae’r planciau’n gorwedd ymyl wrth ymyl, yn gwbl lyfn, ac wedi’u clymu wrth yr asennau y tu ôl iddynt. Y canlyniad yw corff cryfach y gellir ei adeiladu’n fwy, a’i dyllu ar gyfer gynnau. Yn ystod y 1500au trodd y llyngesau brenhinol a masnachwyr y cefnfor ato.[[cadw]] Yr hyn sy’n llawer llai hysbys yw pryd a sut y dysgodd seiri llongau cyffredin yr harbyrau bach yr un gamp, oherwydd nid ysgrifennodd neb hynny i lawr, ac ychydig iawn o’u llongau a gafwyd.[[news,cadw]]",
    "Mae Wdig yn cynnig ateb. Mae pob un o’r planciau allanol a astudiwyd wedi’i osod yn y dull carfel, heb arwydd o’r hen orgyffwrdd.[[cof]] Yn y blynyddoedd o gwmpas 1600, felly, roedd llong fasnach fach ddigon cyffredin ym Môr Iwerddon eisoes yn cael ei chodi yn y dull diweddaraf. Mae Julian Whitewright, sy’n arwain gwaith y Comisiwn ar y môr, yn galw’r llongddrylliad yn oroesiad prin o gyfnod o newid mawr mewn adeiladu llongau.[[news]]",
    "## Y Cloc y Tu Mewn i’r Dderwen",
    "Sut y gall neb ddweud pryd y cwympwyd coeden, os oedd hynny bedwar can mlynedd yn ôl ac na wnaeth neb nodyn?",
    "Y ffordd arferol yw cyfrif a mesur y cylchoedd yn y pren. Mae coeden yn gwneud cylch llydan mewn haf da ac un cul mewn blwyddyn wael, a gellir cymharu’r patrwm â rhestr hir. Rhoddwyd cynnig ar hynny yn Wdig yn 2016. Ni weithiodd. Nid oedd y darnau pren yn cyfateb.[[cof]]",
    "Yna, yn 2025, rhoddodd gwyddonwyr ym Mhrifysgol Abertawe gynnig ar ddull newydd ar ddarn a oedd ar ôl o’r prawf cynharach, gan weithio gyda labordy cylchoedd coed Prifysgol Cymru Y Drindod Dewi Sant.[[cof,news]] Gwneir pob cylch mewn derwen yn rhannol o’r dŵr a yfodd y goeden yr haf hwnnw. Nid yr un yw’r ocsigen mewn glaw bob amser, ac mae’r cydbwysedd yn symud ychydig o haf gwlyb i un sych. Felly mae pob cylch yn dal ôl cemegol tywydd ei flwyddyn ei hun. Cymharwch yr olion, a dyna’r dyddiad.",
    "Y tro hwn daeth yr ateb. Roedd y dderwen wedi’i chwympo rhwng 1588 a 1624.[[cof]] Hoffai seiri llongau ddefnyddio eu derw’n ir, yn fuan wedi’i gwympo, tra oedd yn dal yn hawdd ei drin. Felly codwyd y llong yn y blynyddoedd hynny, neu’n fuan iawn wedyn.[[cof]] Roedd gwyddonwyr yng Nghymru wedi rhoi dyddiad geni i long yng Nghymru.",
    "## Yr Hyn a Welodd George Owen",
    "Gallwn fynd ymhellach, oherwydd fel mae’n digwydd roedd un o awduron gorau Cymru’n disgrifio’r union harbwr hwn pan oedd y llong yn newydd.",
    "Roedd George Owen yn byw yn Henllys, ychydig filltiroedd i fyny’r arfordir ger Trefdraeth, ac yn 1603 gorffennodd ei hanes mawr o Sir Benfro. Dilynodd afon Gwaun i lawr o’r bryniau, o dan bont Abergwaun ac i’r môr, lle’r oedd, meddai, yn gwneud",
    "> a faier havon & good harborowe for barckes & shippes of smale burthen much haunted for store of hearinges taken there yerely | George Owen, The Description of Penbrokshire, 1603",
    "Mewn geiriau eraill, roedd yn hafan deg ac yn harbwr da i farciau a llongau bach, a heidiai pobl yno bob blwyddyn am y penwaig a ddelid yno.[[owen]] “Shippes of smale burthen”, llongau bach eu llwyth: gallai bron fod yn ddisgrifiad o’r llongddrylliad.",
    "Brenin y pysgod, medd Owen, y gelwid y pennog. Deuai’r heigiau i mewn o Awst hyd yn agos i’r Nadolig. Gosodai dynion y bae eu rhwydi fin nos, gorau po hwyraf, a’u codi gyda’r wawr â beth bynnag y gwelai Duw’n dda ei anfon.[[owen]] Bu’r pysgod gan Abergwaun, Trefdraeth a Dinas o’r dechrau un, yn hwy nag unman arall yn y sir. Yn 1602 roedd yr heigiau mor drwchus yr holl ffordd o Deifi i Amroth nes yr ymddangosai iddo fod y penwaig wedi gosod gwarchae ar y wlad o’r môr.[[owen]]",
    "## Brag, Penwaig a’r Ffordd i Wexford",
    "Mae tyst arall, ac un sychach. Yn nheyrnasiad Elisabeth roedd yn rhaid i swyddogion y tollau ysgrifennu pa longau a ddeuai ac a âi, a’r hyn a gludent. Mae eu llyfrau ar gyfer Cymru wedi goroesi o 1550 hyd 1603, a chyhoeddodd Edward Arthur Lewis hwy yn 1927.[[wpb]]",
    "Dangosant arfordir yn fyw gan longau bach. Cludai llongau o Aberdaugleddau, Dinbych-y-pysgod, Tyddewi ac Abergwaun ŷd a brag haidd o gilfachau Hafren i fyny i Fae Ceredigion, a nwyddau eraill o Fryste.[[wpb]] Tua diwedd y ganrif âi penwaig y ffordd arall, o Nefyn, Pwllheli ac Abermaw, ac o Abergwaun hefyd, i fyny i borthladdoedd Caer a Swydd Gaerhirfryn.[[wpb]] Ac roedd Iwerddon. Mae Wexford yn union ar draws y dŵr o Abergwaun, a hi oedd prif borthladd holl fasnach Wyddelig Sir Benfro, a anfonai lo a chwlwm allan, fel y gelwid glo caled mân y sir.[[wpb]]",
    "Ni ellir cysylltu’r un o’r llongau yn y llyfrau hynny â’r coed ar y traeth. Ond dyma’r bywyd y gwnaed llong Wdig ar ei gyfer. Mae Cadw’n credu o’i maint ei bod yn gweithio ar hyd yr arfordir, neu draw i Iwerddon, neu’r ddau.[[cadw]] Dychmygwch bedwar neu bump o ddynion, a bachgen i goginio. Brag yn yr howld un mis a phenwaig hallt y nesaf, a chapten a allai gael hyd i’w ffordd i Abergwaun yn y tywyllwch wrth siâp y bryniau. Byddai Cymraeg i’w chlywed ar ei dec, a Gwyddeleg a Saesneg ar y ceiau lle clymai.",
    "!! gow-harbour",
    "## Sut y Collwyd Hi?",
    "Ni ŵyr neb. Nid oes cofnod o longddrylliad sy’n cyfateb, ac nid yw’r tywod wedi dweud wrthym eto. Efallai iddi lusgo’i hangor mewn storm o’r gogledd, sy’n chwythu’n syth i’r bae. Efallai iddi gael ei gyrru i’r lan i achub ei chriw. Neu efallai mai hen oedd hi, ac iddi gael ei gadael ar y traeth i orffen ei hoes. Mae un pen i’r corff yn gyflawn, ond nid yw’n sicr eto hyd yn oed ai’r pen blaen ai’r starn ydyw.[[cof]]",
    "Efallai fod yr ateb i lawr yno o hyd. Mae Cadw’n credu bod siawns gref fod pethau a berthynai i’r llong a’i chriw’n gorwedd gyda hi yn y tywod.[[cadw]] Byddai pot, esgid neu sêl masnachwr yn dweud mwy nag unrhyw nifer o blanciau. Ryw ddydd, efallai, chwilir amdanynt. Yn y cyfamser maent yn fwy diogel lle maent.",
    "Aeth y bae yn ei flaen i weld llawer mwy o hanes. Ym mis Chwefror 1797 gosododd y fyddin oresgynnol olaf erioed i lanio ym Mhrydain ei harfau i lawr ar Draeth Wdig. Ni allai’r milwyr Ffrengig a bentyrrodd eu mysgedau yno wybod bod llong o ddyddiau’r Armada yn gorwedd o’r golwg yn yr un traeth. Na phobl Abergwaun a ddaethai i wylio, o ran hynny.",
    "## Ei Gwarchod i Gymru",
    "Ym mis Ebrill 2026 anfonodd y Comisiwn ei adroddiad at Cadw, ac ar 19 Awst gwnaed y llongddrylliad yn heneb gofrestredig, â’r un warchodaeth mewn cyfraith â chastell neu gylch cerrig.[[news,cadw]] Mae’n cwmpasu cylch o’r traeth ddeugain metr ar draws.[[cadw]]",
    "Mae’r traeth yn agored i bawb, ac felly hefyd y llongddrylliad, ar y dyddiau pan fydd y tywod yn caniatáu ei weld.[[news]] Ond rhaid peidio â chyffwrdd â dim. Mae cloddio yno, mynd â darn o bren, hyd yn oed gwneud difrod heb fwriadu, yn erbyn y gyfraith.[[news]] Gan amlaf nid oes ond pwll o ddŵr ac ychydig stympiau tywyll, neu ddim byd o gwbl. Ar sgrin y ceir yr olygfa orau, lle mae model y Comisiwn yn dangos pob pren yn ei le.",
    "Dyn o’r harbwr a welodd gyntaf fod rhywbeth yno ac a aeth i’r drafferth o ddweud wrth rywun. O’i herwydd ef mae gan Gymru long o oes George Owen, a godwyd gan grefftwyr a oedd wedi dysgu dull diweddaraf eu crefft, ac a wnaed i gludo brag a phenwaig rhwng harbyrau’r gorllewin. Am bedwar can mlynedd cerddodd pobl drosti ar y trai. Bellach gwyddom beth sydd o dan y tywod, a gall orffwys yno â’i henw’n dal yn gyfrinach iddi’i hun.",
])

STORY = dict(id="goodwick-wreck", era="tudor", art="ship", mins=13, figs=FIGS, people=["george-owen-henllys"], places=[],
  links=[("town-fishguard.html", "Fishguard", "Abergwaun"),
         ("story-shipwrecks.html", "The shipwrecks of Wales", "Llongddrylliadau Cymru"),
         ("story-newport-ship.html", "The Newport Ship", "Llong Casnewydd"),
         ("story-ann-francis.html", "The Ann Francis", "Yr Ann Francis")],
  en=TITLE, cy=TITLE_CY,
  sumEn="A little trading ship built between the Armada and the 1620s lies on her side under the sand at Goodwick: the only one of her kind known in Wales, and now protected by law.",
  sumCy="Mae llong fasnach fach a godwyd rhwng yr Armada a’r 1620au yn gorwedd ar ei hochr o dan dywod Wdig: yr unig un o’i bath y gwyddys amdani yng Nghymru, ac a warchodir bellach gan y gyfraith.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"goodwick-wreck": dict(cy_slug="llongddrylliad-wdig", picture="c:Goodwick Harbour and East Breakwater - geograph.org.uk - 2651630.jpg",
    related=["shipwrecks", "newport-ship", "ann-francis"], subjects=["industry"], dwb=[],
    refs=[
      (_W, "Julian Whitewright, Royal Commission on the Ancient and Historical Monuments of Wales", "Goodwick Wreck 1", "Coflein, NPRN 416723, September 2026",
       "The full record of the ship and its dating.", "Cofnod llawn y llong a’i dyddio.", _COF),
      (_W, "Cadw", "Wreck on Goodwick Beach, scheduled monument PE577", "Designated 19 August 2026",
       "What is protected, and why.", "Yr hyn a warchodir, a pham.", _CADW),
      (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "New Protection for an Old Ship", "7 September 2026",
       "The survey work and the advice to visitors.", "Y gwaith arolygu a’r cyngor i ymwelwyr.", _NEWS),
      (_W, "J. Meek and M. Bell", "Arfordir – Coastal Heritage 2012–2013", "Dyfed Archaeological Trust, report 2013/23, pp. 8–10 (PDF)",
       "The first report of the wreck.", "Yr adroddiad cyntaf ar y llongddrylliad.", _ARF),
      (_B, "George Owen of Henllys", "The Description of Penbrokshire", "1603; Cymmrodorion Record Series 1, edited by Henry Owen, London, 1892 (Internet Archive)",
       "Fishguard haven and the herring fishery in the ship’s own day.", "Hafan Abergwaun a’r bysgodfa benwaig yn nyddiau’r llong ei hun.", _OWEN),
      (_B, "Edward Arthur Lewis", "The Welsh Port Books (1550–1603)", "Cymmrodorion Record Series 12, London, 1927 (Internet Archive)",
       "The ships and cargoes of Elizabethan Wales.", "Llongau a llwythi Cymru yn oes Elisabeth.", _WPB),
    ])}
