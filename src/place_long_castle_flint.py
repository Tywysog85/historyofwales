"""Castell y Fflint, Flint Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page,
with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "flint-castle"
(new in src/places2.py), so the page is place-flint-castle.html. The town has its own page, town-flint.html, which is
left as it was and linked from here.

The new sources for the whole Flint set (the castle, Palm Sunday 1282 in src/battle_long_castle_flint.py, and Richard II
at Flint in src/event_long_castle_flint.py) are all kept here, prefix fl2-: Henry Taylor's Historic Notices of Flint
(1883), which prints the builders' pay-roll of 1277, the charters and the Chester rolls; John Webb's translation of
Creton's metrical history (Archaeologia XX, 1824); Adam of Usk (Thompson, 1904); Holinshed in W. G. Boswell-Stone's
Shakespeare's Holinshed (1907); J. E. Morris, The Welsh Wars of Edward I (1901); J. H. Wylie, Henry the Fourth, vol. I
(1884); A. G. Bradley, Owen Glyndwr (1901); J. R. Phillips, Memoirs of the Civil War in Wales and the Marches (1874);
and Cadw. Older keys (cw-, rh-, ha-, g05-, g07-, g19-, g24-, g31-, t3a-, b3g-, gl-) are reused where they were.
House rules (EDITORIAL.md): the Welsh princes and Owain Glyndŵr told proudly. Left out: Taylor's and Bradley's hard words
for Richard II and for Owain, Morris's remarks on the Welsh character, the charter's clause against the Jews, and
Taylor's undated claims (Gaveston at Flint in "1321", Owain's knighthood). There is not enough on the Civil War sieges of
Flint alone for a ten-minute page, so they are told here, in the main page."""
from person_long_common import src

LONG, CITES = {}, {}

_TAY = "https://archive.org/details/historicnoticesw00tayl"
_TAY_BY = ("Henry Taylor, Elliot Stock, London, 1883; Internet Archive", "Henry Taylor, Elliot Stock, Llundain, 1883; Internet Archive")
_TAY_T = "Historic Notices of the Borough and County-Town of Flint"
_MO = "https://archive.org/details/welshwarsofedwar00morr"
_MO_BY = ("John E. Morris, Clarendon Press, Oxford, 1901; Internet Archive", "John E. Morris, Clarendon Press, Rhydychen, 1901; Internet Archive")
_PHIL1 = "https://archive.org/details/memoirsofcivilwa01philiala"
_PHIL2 = "https://archive.org/details/memoirsofcivilwa02philiala"
_PHIL_BY = ("John Roland Phillips, Longmans, Green, London, 1874; Internet Archive",
            "John Roland Phillips, Longmans, Green, Llundain, 1874; Internet Archive")

CITES["fl2-taylor-site"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter II, pp. 15–19", _TAY_BY[0], _TAY_BY[1],
    "In July 1277 Edward I summoned his vassals to Chester; by a Harleian manuscript he crossed the Dee estuary on horseback "
    "at ‘Shotwick Forde’; he advanced to Flint and on the low freestone rock which juts out into the river, commanding the old "
    "Roman ford, built the castle; a roll at the Public Record Office records payments ‘for the construction of the castle of "
    "Flind’ from Sunday 25 July to 28 August 1277, in all more than £922; of this over £600 went to the dykers, paid "
    "threepence a day, their ‘twenty-men’ or foremen fourpence; the carpenters had £162 14s 8d at fourpence a day, the masons "
    "£31 6s 4d, the woodcutters about £100, the smiths fourpence a day and their boys twopence; the engineer or architect, "
    "paid a shilling a day, was Richard L’Engenour, who built the Dee Mills and weir at Chester and was Mayor of Chester in "
    "1304; Edward pitched his camp at Basingwerk at the end of July and stayed while the castle was being built, and the "
    "roll records a payment ‘to certain dykers working well … of the gift of the King’.",
    "Yng Ngorffennaf 1277 galwodd Edward I ei ddeiliaid i Gaer; yn ôl llawysgrif Harley croesodd aber Dyfrdwy ar gefn ceffyl "
    "yn ‘Shotwick Forde’; aeth ymlaen i’r Fflint ac ar y graig isel o dywodfaen sy’n ymwthio i’r afon, uwchben yr hen ryd "
    "Rufeinig, cododd y castell; mae rhòl yn y Swyddfa Gofnodion yn cofnodi taliadau ‘for the construction of the castle of "
    "Flind’ o ddydd Sul 25 Gorffennaf hyd 28 Awst 1277, dros £922 i gyd; aeth dros £600 o hyn i’r ffoswyr, ar dair ceiniog y "
    "dydd, a’u ‘twenty-men’ neu fformyn ar bedair; cafodd y seiri coed £162 14s 8c ar bedair ceiniog y dydd, y seiri maen "
    "£31 6s 4c, y torwyr coed tua £100, y gofaint bedair ceiniog y dydd a’u bechgyn ddwy; y peiriannydd neu’r pensaer, ar "
    "swllt y dydd, oedd Richard L’Engenour, a gododd Felinau a chored Dyfrdwy yng Nghaer ac a fu’n Faer Caer yn 1304; "
    "gwersyllodd Edward yn Ninas Basing ddiwedd Gorffennaf ac aros tra codid y castell, ac mae’r rhòl yn cofnodi tâl ‘to "
    "certain dykers working well … of the gift of the King’.", _TAY)
CITES["fl2-taylor-roll"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter II, pp. 19–24 (the pay-roll of 1277)", _TAY_BY[0], _TAY_BY[1],
    "The roll in full, in translation: on Sunday 25 July, 720 dykers, 36 of them twenty-men, under a master dyker at 6d a day; "
    "100 carpenters sent into the forest to fell trees ‘for the construction of the Castle of Flind’; ‘Richard the engineer of "
    "Chester’; 230 carpenters staying with the army; 200 masons under Thomas de Graham their master; 320 wood-cutters; then "
    "1,160 dykers in the week from 1 August, 1,500 dykers in the week before the feast of St Laurence, 1,340 on the morrow of "
    "the Assumption and 1,300 a few days later, 300 dykers ‘coming from the parts of Hoyland’; carbonarii (charcoal men), "
    "smiths and their boys, ‘two boys, set to mind the implements of the dykers’, a clerk ‘assigned to the keeping of the "
    "picks’, 45 quarry-men from 22 August, and ‘2 smiths and their 6 boys going with the King’; endorsed as the ‘Roll of the "
    "wages of carpenters, masons, smiths, dykers and other workmen who were in the King’s army at Flind and Rodelan … in the "
    "fifth year of the reign of King Edward’, paid by Master Thomas Beke, Keeper of the Wardrobe.",
    "Y rhòl yn llawn, wedi’i chyfieithu: ddydd Sul 25 Gorffennaf, 720 o ffoswyr, 36 ohonynt yn ‘twenty-men’, dan feistr "
    "ffoswr ar 6c y dydd; 100 o seiri coed a anfonwyd i’r goedwig i dorri coed ‘for the construction of the Castle of Flind’; "
    "‘Richard the engineer of Chester’; 230 o seiri coed gyda’r fyddin; 200 o seiri maen dan Thomas de Graham eu meistr; 320 "
    "o dorwyr coed; yna 1,160 o ffoswyr yn yr wythnos o 1 Awst, 1,500 yn yr wythnos cyn gŵyl San Lawrens, 1,340 drannoeth "
    "gŵyl y Dyrchafael a 1,300 ychydig ddyddiau wedyn, 300 o ffoswyr ‘coming from the parts of Hoyland’; carbonarii (dynion "
    "golosg), gofaint a’u bechgyn, dau fachgen i warchod offer y ffoswyr, clerc i gadw’r ceibiau, 45 o chwarelwyr o 22 Awst, "
    "a dau of a chwe bachgen ‘going with the King’; ar ei chefn, ‘Roll of the wages of carpenters, masons, smiths, dykers and "
    "other workmen who were in the King’s army at Flind and Rodelan … in the fifth year of the reign of King Edward’, a "
    "dalwyd gan Feistr Thomas Beke, Ceidwad y Wardrob.", _TAY)
CITES["fl2-taylor-plan"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter II, pp. 24–27 (the castle described)", _TAY_BY[0], _TAY_BY[1],
    "The castle was square, strengthened by four large round towers; the one at the south stood apart, joined to the rest by "
    "a drawbridge, and was called the keep or donjon; it was larger than the others, two concentric walls each six feet thick "
    "with a gallery between them to which the garrison might retire as a last resort, its windows all on the upper floors, "
    "which probably held the state apartments; the castle covered about half an acre; on the south an outwork, the barbican, "
    "led to a bridge joining the castle to the town; from Archaeologia Cambrensis, 1847: like Rhuddlan and Beaumaris one of "
    "the regularly formed buildings of the military architects of the thirteenth century, a square with truncated corners, "
    "‘remarkable from having its Keep detached from the Citadel, and lying actually outside it’; the keep ‘has, as it were, "
    "one circular tower inside another’; ‘the ashler work of the whole castle has been very fine’; in 1847 the sea at high "
    "tide washed the base of the wall on two sides; quoins and dressed stones had been carried off for building; since then "
    "the county had built a stone wall round the unprotected parts, and the constable had put up a cottage for a keeper.",
    "Roedd y castell yn sgwâr, wedi’i gryfhau â phedwar tŵr crwn mawr; safai’r un yn y de ar wahân, wedi’i gysylltu â’r gweddill "
    "gan bont godi, a’i alw’n orthwr neu’n ddonjon; roedd yn fwy na’r lleill, dau fur consentrig chwe throedfedd o drwch gydag "
    "oriel rhyngddynt y gallai’r garsiwn gilio iddi yn y pen draw, a’i ffenestri i gyd ar y lloriau uchaf, lle’r oedd yr "
    "ystafelloedd gwladol mae’n debyg; roedd y castell yn rhyw hanner erw; ar y de arweiniai allanfur, y barbican, at bont "
    "rhwng y castell a’r dref; o Archaeologia Cambrensis, 1847: fel Rhuddlan a Biwmares, un o adeiladau rheolaidd penseiri "
    "milwrol y drydedd ganrif ar ddeg, sgwâr â’i gonglau wedi’u torri, a’i orthwr ar wahân i’r castell ac yn wir y tu allan "
    "iddo; mae gan y gorthwr, fel petai, un tŵr crwn y tu mewn i un arall; roedd gwaith nadd y castell cyfan yn gain iawn; "
    "yn 1847 golchai’r môr ar benllanw waelod y mur ar ddwy ochr; cariwyd ymaith gonglfeini a cherrig nadd i adeiladu; wedyn "
    "cododd y sir fur carreg o gwmpas y rhannau agored, a chododd y cwnstabl fwthyn i geidwad.", _TAY)
CITES["fl2-taylor-town"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter II, pp. 27–33 (the town and its first charters)", _TAY_BY[0], _TAY_BY[1],
    "On 4 February 1278, at Dover, Edward granted Flint a market every Thursday and a fair of nine days at Pentecost; in 1280 "
    "an order was issued for the custody of the gate, when the castle was probably first garrisoned, and the constable was "
    "appointed at £10 a year, ‘the amount now paid to the present Constable’; in 1281 the men of Flint complained ‘that the "
    "King builded the Castell on their soil’, and though the justices had the king’s order to give them ground as good, they "
    "received ‘neither land nor monie’; after surprising Hawarden, Prince David joined his brother Llywelyn and invested Flint "
    "and Rhuddlan, the only fortresses then held by the English, and Edward sent part of his forces to raise the sieges; he "
    "was at Flint at the beginning of July 1282 and went on to Rhuddlan, his headquarters until 11 March 1283; a roll of his expenses records eight constables and "
    "a hundred archers ‘being in the fortification of the Castle of Flint’ in the autumn of 1282, and carts hired to carry "
    "the baggage of the queen’s daughter from Rhuddlan to Flint and Chester; on 8 September 1284 Edward, at Flint, made the "
    "town a free borough, its men free burgesses, the constable of the castle its mayor, with two bailiffs chosen each "
    "Michaelmas, its own prison, and a guild merchant; similar charters to Rhuddlan and Caernarfon are dated at Flint the "
    "same day.",
    "Ar 4 Chwefror 1278, yn Dover, rhoddodd Edward farchnad bob dydd Iau i’r Fflint a ffair naw diwrnod adeg y Sulgwyn; yn "
    "1280 rhoddwyd gorchymyn am warchod y porth, pan roddwyd garsiwn yn y castell gyntaf mae’n debyg, a phenodwyd y cwnstabl "
    "ar £10 y flwyddyn, ‘the amount now paid to the present Constable’; yn 1281 cwynodd gwŷr y Fflint ‘that the King builded "
    "the Castell on their soil’, ac er bod gan yr ustusiaid orchymyn y brenin i roi tir cystal iddynt, ni chawsant ‘neither "
    "land nor monie’; wedi cipio Penarlâg, ymunodd y Tywysog Dafydd â’i frawd Llywelyn a gwarchae ar y Fflint a Rhuddlan, yr "
    "unig gaerau yn nwylo’r Saeson ar y pryd, ac anfonodd Edward ran o’i luoedd i godi’r gwarchaeau; bu yn y Fflint ddechrau "
    "Gorffennaf 1282 ac aeth ymlaen i Ruddlan, ei bencadlys hyd 11 Mawrth 1283; mae rhòl o’i dreuliau’n cofnodi wyth cwnstabl a chant o saethwyr yn amddiffynfa "
    "Castell y Fflint yn hydref 1282, a cheirt a logwyd i gario paciau merch y frenhines o Ruddlan i’r Fflint a Chaer; ar 8 "
    "Medi 1284 gwnaeth Edward, yn y Fflint, y dref yn fwrdeistref rydd, ei gwŷr yn fwrdeisiaid rhydd, cwnstabl y castell yn "
    "faer iddi, gyda dau feili a ddewisid bob Gŵyl Fihangel, ei charchar ei hun, ac urdd fasnach; mae siarteri tebyg i "
    "Ruddlan a Chaernarfon wedi’u dyddio yn y Fflint yr un diwrnod.", _TAY)
CITES["fl2-taylor-const"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter III, pp. 37–40", _TAY_BY[0], _TAY_BY[1],
    "A roll of 32 Edward I shows there was a chapel in the donjon of the castle; in 1336 the young Black Prince, as Earl of "
    "Chester, was ordered to take the castles of Flint and Rhuddlan into custody and furnish them with men and provisions, and "
    "the order was repeated in 1337, ‘but there was evidently no foundation for the King’s alarm for the loyalty of his Welsh "
    "subjects’; on 30 September 1351 Ithel ap Cynwrig Sais (‘Ith’ ap Ken’ Seys’) was given the offices of Constable of the "
    "Castle and Sheriff of Flint for five years; on 30 September 1357 the Black Prince leased the same offices to Rhys ap "
    "Robert (‘Rees ap Ropp’t’) for three years, and on 30 September 1360 to Cynwrig ap Robert (‘Kenard ap Roppert’) for "
    "three years, each to name an Englishman as his deputy in the castle.",
    "Mae rhòl o 32 Edward I yn dangos bod capel yn nonjon y castell; yn 1336 gorchmynnwyd y Tywysog Du ifanc, fel Iarll Caer, "
    "i gymryd castelli’r Fflint a Rhuddlan i’w ofal a rhoi gwŷr a bwyd ynddynt, ac ailadroddwyd y gorchymyn yn 1337, ond nid "
    "oedd sail, medd Taylor, i ofn y brenin am deyrngarwch y Cymry; ar 30 Medi 1351 cafodd Ithel ap Cynwrig Sais swyddi "
    "Cwnstabl y Castell a Siryf y Fflint am bum mlynedd; ar 30 Medi 1357 rhoddodd y Tywysog Du yr un swyddi ar les i Rys ap "
    "Robert am dair blynedd, ac ar 30 Medi 1360 i Gynwrig ap Robert am dair blynedd, pob un i enwi Sais yn ddirprwy yn y "
    "castell.", _TAY)
CITES["fl2-taylor-1399"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter IV, pp. 67–80: King Richard II deposed in Flint Castle", _TAY_BY[0], _TAY_BY[1],
    "From the Chester rolls: John Golofre, ‘Nostre chambre’, made Sheriff of Flint and Constable of the Castle for life on 30 "
    "July 1390; Nicholas Hauberk appointed Constable and Sheriff for life on 19 December 1396; on 21 August 1397 his deputy "
    "John de Helegh was ordered to enter the castle with his family and stay there for its custody and defence; in 1385 the "
    "king had granted the castle of Flint, with the chief justiceship of Chester, to Robert de Vere, Earl of Oxford; after "
    "his attainder it was granted to Percy, Earl of Northumberland; Percy met Richard at Conwy and swore to him at the altar; "
    "near Penmaen Rhos the king saw the Northumberland banners, and after a halt at Rhuddlan he was brought to Flint; Taylor "
    "then prints Webb’s translation of Creton for the scene in the castle, quotes Froissart in Lord Berners’s English on "
    "Richard’s greyhound Mathe, ‘it is a great good token to you, and an evyll sygne to me’, which left the king for the "
    "Duke, and refers readers to Shakespeare’s Richard II, Act III, scene iii, ‘Wales: Before Flint Castle’.",
    "O roliau Caer: gwnaed John Golofre, ‘Nostre chambre’, yn Siryf y Fflint ac yn Gwnstabl y Castell am oes ar 30 Gorffennaf "
    "1390; penodwyd Nicholas Hauberk yn Gwnstabl ac yn Siryf am oes ar 19 Rhagfyr 1396; ar 21 Awst 1397 gorchmynnwyd ei "
    "ddirprwy John de Helegh i fynd i’r castell gyda’i deulu ac aros yno i’w warchod a’i amddiffyn; yn 1385 roedd y brenin "
    "wedi rhoi castell y Fflint, gyda phrif ustusiaeth Caer, i Robert de Vere, Iarll Rhydychen; wedi ei ddifreinio fe’i "
    "rhoddwyd i Percy, Iarll Northumberland; cyfarfu Percy â Rhisiart yng Nghonwy a thyngu iddo wrth yr allor; ger Penmaen "
    "Rhos gwelodd y brenin faneri Northumberland, ac wedi aros yn Rhuddlan fe’i dygwyd i’r Fflint; yna mae Taylor yn argraffu "
    "cyfieithiad Webb o Creton am yr olygfa yn y castell, yn dyfynnu Froissart yn Saesneg yr Arglwydd Berners am filgi "
    "Rhisiart, Mathe, a adawodd y brenin am y Dug, ac yn cyfeirio’r darllenydd at Richard II Shakespeare, Act III, golygfa "
    "iii, ‘Wales: Before Flint Castle’.", _TAY)
CITES["fl2-taylor-glyndwr"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter V, pp. 83–95: Flint during the rising of Owain Glyndŵr", _TAY_BY[0], _TAY_BY[1],
    "Taylor writes that Owain had served Richard II as one of his squires and was with him when he was taken in Flint Castle; "
    "from the Chester rolls: on 2 November 1399 Prince Henry confirmed Nicholas Hauberk as Constable of Flint, who kept the "
    "castle with four men-at-arms and twelve archers at £146 a year, and his deputy John de Helegh; on 15 November 1399 the "
    "prince ordered the repair of ‘all castles, houses, and mills in the counties of Chester, Flint, and North Wales’; on 11 "
    "July 1402 collectors were named for a subsidy of twenty marks granted by the burgesses of Flint; in May 1403 the town of "
    "Hope was burned by the Welsh; on 14 June 1403 watchers were set in the commote of Coleshill against Owain’s men ‘lying "
    "in wait in the Marches of the County of Flint’, about the time when Owain held Moel y Gaer and his captain Hywel Gwynedd "
    "was taken by men from the town of Flint and beheaded; on 5 November 1403 John de Helegh’s lands were granted away because "
    "he had joined the rising of Henry Percy, though he was pardoned the next March and restored; in December 1407 Prince "
    "Henry gave a commission to pardon all rebels in Denbigh, Dyffryn Clwyd and the county of Flint who sought grace; on 30 "
    "November 1413 a general pardon was granted to the commonalty of the county of Flint for a fine of 500 marks.",
    "Mae Taylor yn ysgrifennu bod Owain wedi gwasanaethu Rhisiart II fel un o’i ysweiniaid a’i fod gydag ef pan ddaliwyd ef "
    "yng Nghastell y Fflint; o roliau Caer: ar 2 Tachwedd 1399 cadarnhaodd y Tywysog Harri Nicholas Hauberk yn Gwnstabl y "
    "Fflint, a gadwai’r castell gyda phedwar gŵr arfog a deuddeg saethwr am £146 y flwyddyn, a’i ddirprwy John de Helegh; ar "
    "15 Tachwedd 1399 gorchmynnodd y tywysog drwsio ‘all castles, houses, and mills in the counties of Chester, Flint, and "
    "North Wales’; ar 11 Gorffennaf 1402 enwyd casglwyr cymhorthdal o ugain marc a roddodd bwrdeisiaid y Fflint; ym Mai 1403 "
    "llosgwyd tref yr Hob gan y Cymry; ar 14 Mehefin 1403 gosodwyd gwylwyr yng nghwmwd Cwnsyllt rhag gwŷr Owain a oedd ‘lying "
    "in wait in the Marches of the County of Flint’, tua’r adeg y daliai Owain Foel y Gaer ac y daliwyd ei gapten Hywel Gwynedd "
    "gan wŷr o dref y Fflint a’i ddienyddio; ar 5 Tachwedd 1403 rhoddwyd tiroedd John de Helegh i arall am iddo ymuno â "
    "gwrthryfel Henry Percy, er iddo gael pardwn y mis Mawrth wedyn a’i adfer; yn Rhagfyr 1407 rhoddodd y Tywysog Harri "
    "gomisiwn i roi pardwn i bawb yn Ninbych, Dyffryn Clwyd a sir y Fflint a geisiai ras; ar 30 Tachwedd 1413 rhoddwyd pardwn "
    "cyffredinol i gymuned sir y Fflint am ddirwy o 500 marc.", _TAY)
CITES["fl2-taylor-civil"] = src("Taylor, Historic Notices of Flint", "Taylor, Historic Notices of Flint",
    _TAY_T + ", chapter VIII, pp. 133–140: the Civil War, the siege and slighting of Flint Castle", _TAY_BY[0], _TAY_BY[1],
    "In 1642 the gentry, ministers and freeholders of the county of Flint sent the king at York a petition of loyalty; Sir "
    "Roger Mostyn raised 1,500 men for the king in a very short time and kept them at his own cost, took Hawarden, and was "
    "made Governor of Flint Castle, which he repaired and garrisoned at his own expense; a manuscript of the time calls Flint "
    "‘ye King’s own Castle’; from Whitelocke’s Memorials, under 1643: the castle was besieged by Sir William Brereton and Sir "
    "Thomas Myddelton, and the governor ‘held it out till all provisions, even to Horses, failing him, and then rendered it "
    "up upon honourable terms’; Whitelocke, Mostyn’s uncle, wrote that ‘in twelve hours he raised 1,500 men for the King, "
    "and was well beloved there, living very nobly’; Flint was retaken for the king under Sir William Vaughan in September "
    "1645 and reinforced in November by the garrison of Beeston Castle, who marched in with the honours of war; Whitelocke, "
    "1646: on 1 June Mytton besieged Caernarfon, Denbigh, Flint and Holt; on 3 August Flint ‘seemed tractable to come to a "
    "Treaty’; on 29 August came news of its surrender; on 22 December the House voted that Holt, Flint, Hawarden, Rhuddlan "
    "and Ruthin be slighted; the slighting at Flint ‘was done effectually’; John Taylor the water-poet found the castle in "
    "1652 almost buried in its own ruins and the town without even an alehouse; for many years the ruins gave stone for "
    "houses in the town; the parish register records no unusual number of burials during the siege.",
    "Yn 1642 anfonodd bonedd, gweinidogion a rhydd-ddeiliaid sir y Fflint ddeiseb o deyrngarwch at y brenin yng Nghaerefrog; "
    "cododd Syr Roger Mostyn 1,500 o wŷr dros y brenin mewn byr amser a’u cynnal ar ei gost ei hun, cipiodd Benarlâg, a’i "
    "wneud yn Llywodraethwr Castell y Fflint, a drwsiodd ac y rhoddodd garsiwn ynddo ar ei draul ei hun; geilw llawysgrif o’r "
    "cyfnod y Fflint yn ‘ye King’s own Castle’; o Memorials Whitelocke, dan 1643: gwarchaewyd ar y castell gan Syr William "
    "Brereton a Syr Thomas Myddelton, a daliodd y llywodraethwr ef nes i’r holl fwyd, hyd yn oed y ceffylau, ddarfod, ac yna "
    "ei ildio ar delerau anrhydeddus; ysgrifennodd Whitelocke, ewythr Mostyn, iddo godi 1,500 o wŷr dros y brenin mewn deuddeg "
    "awr, a’i fod yn annwyl iawn yno; ailgipiwyd y Fflint dros y brenin dan Syr William Vaughan ym Medi 1645 a’i atgyfnerthu "
    "yn Nhachwedd gan garsiwn Castell Beeston, a gerddodd i mewn gydag anrhydeddau rhyfel; Whitelocke, 1646: ar 1 Mehefin "
    "gwarchaeodd Mytton ar Gaernarfon, Dinbych, y Fflint a Holt; ar 3 Awst roedd y Fflint fel petai’n barod i drafod; ar 29 "
    "Awst daeth y newydd iddo ildio; ar 22 Rhagfyr pleidleisiodd y Tŷ i ddatgymalu Holt, y Fflint, Penarlâg, Rhuddlan a "
    "Rhuthun; gwnaed hynny yn y Fflint yn drwyadl; cafodd John Taylor, y bardd dŵr, y castell yn 1652 bron wedi’i gladdu yn ei "
    "adfeilion ei hun a’r dref heb hyd yn oed dafarn; am flynyddoedd lawer bu’r adfeilion yn rhoi cerrig i dai’r dref; nid yw "
    "cofrestr y plwyf yn dangos nifer anarferol o gladdedigaethau adeg y gwarchae.", _TAY)
CITES["fl2-creton"] = src("Creton, trans. Webb", "Creton, cyf. Webb",
    "Translation of a French Metrical History of the Deposition of King Richard the Second, pp. 128–129 and 149–173",
    "Jean Creton, trans. John Webb, Archaeologia, vol. XX, Society of Antiquaries of London, 1824; Internet Archive",
    "Jean Creton, cyf. John Webb, Archaeologia, cyf. XX, Cymdeithas yr Hynafiaethwyr, Llundain, 1824; Internet Archive",
    "Creton, a French squire who was with Richard, wrote as an eye-witness: Northumberland and his men came to ‘a very strong "
    "castle, called Flint’ and ordered it given up in Duke Henry’s name, ‘so King Richard’s people opened the gate to him "
    "through fear’; after dinner at Rhuddlan ‘we went on straight to Flint, where we alighted’, and that night none of the "
    "king’s party slept; Henry set out from Chester ‘with the whole of his force … marching along the sea-shore’; Richard "
    "heard mass with the Earl of Salisbury, the Bishop of Carlisle, Sir Stephen Scrope and Ferriby, then ‘went upon the walls "
    "of the castle, which are large and wide on the inside’ and saw the army coming, the sound of its horns and trumpets heard "
    "even at the castle; his prayer, ‘Good Lord God, I commend myself into Thy holy keeping’; the archbishop of Canterbury and "
    "others ‘went up to the donjon’ and spoke with the king; the army surrounded the castle ‘even to the sea’; the king dined "
    "with his friends, ‘My good, true, and loyal friends … sit ye down with me’; Creton and his companion were brought before "
    "the duke by Lancaster the herald, and Henry promised them their lives in French; the king, who had dined in the donjon, "
    "came down to meet him: ‘Fair cousin of Lancaster, you be right welcome’; Henry answered that the people said Richard had "
    "governed them badly for twenty or twenty-two years, ‘I will help you to govern them better’; ‘Fair cousin, since it "
    "pleaseth you, it pleaseth us well’; Creton says these were the very words, for he heard them himself; two little horses "
    "‘not worth forty franks’ were brought, and ‘we set out from the said Castle of Flint about two hours after midday’ for "
    "Chester, the sea-shore resounding with trumpets; Webb notes that the castle stands upon a rock in a marsh.",
    "Ysgrifennodd Creton, yswain o Ffrainc a oedd gyda Rhisiart, fel llygad-dyst: daeth Northumberland a’i wŷr at gastell cryf "
    "iawn o’r enw Flint a gorchymyn ei ildio yn enw’r Dug Harri, ac agorodd pobl y Brenin Rhisiart y porth iddo rhag ofn; wedi "
    "cinio yn Rhuddlan aethant yn syth i’r Fflint, a’r noson honno ni chysgodd neb o blaid y brenin; cychwynnodd Harri o Gaer "
    "gyda’i holl lu ar hyd glan y môr; clywodd Rhisiart offeren gydag Iarll Salisbury, Esgob Carlisle, Syr Stephen Scrope a "
    "Ferriby, yna aeth i fyny ar furiau’r castell, sy’n fawr ac yn llydan y tu mewn, a gweld y fyddin yn dod, a sŵn ei chyrn "
    "a’i hutgyrn i’w glywed hyd at y castell; ei weddi, ‘Good Lord God, I commend myself into Thy holy keeping’; aeth "
    "archesgob Caergaint ac eraill i fyny i’r donjon a siarad â’r brenin; amgylchynodd y fyddin y castell hyd at y môr; "
    "ciniawodd y brenin gyda’i gyfeillion, ‘My good, true, and loyal friends … sit ye down with me’; dygwyd Creton a’i gyfaill "
    "gerbron y dug gan Lancaster yr herodr, ac addawodd Harri eu bywydau iddynt yn Ffrangeg; daeth y brenin, a giniawodd yn y "
    "donjon, i lawr i’w gyfarfod: ‘Fair cousin of Lancaster, you be right welcome’; atebodd Harri fod y bobl yn dweud i "
    "Risiart eu llywodraethu’n wael am ugain neu ddwy flynedd ar hugain, ac y byddai ef yn ei helpu i’w llywodraethu’n well; "
    "‘Fair cousin, since it pleaseth you, it pleaseth us well’; medd Creton mai dyma’r union eiriau, oherwydd iddo’u clywed ei "
    "hun; dygwyd dau geffyl bach nad oeddent werth deugain ffranc, a chychwynnwyd o Gastell y Fflint tua dwy awr wedi hanner "
    "dydd am Gaer, a glan y môr yn atseinio gan utgyrn; noda Webb fod y castell yn sefyll ar graig mewn cors.",
    "https://archive.org/details/sim_archaeologia-tracts-relating-to-antiquity_1824_20")
CITES["fl2-usk-flint"] = src("Adam of Usk", "Adda o Frynbuga",
    "Chronicon Adae de Usk, A.D. 1377–1421, pp. 177–179 (under 1399), with the editor’s notes",
    "Edward Maunde Thompson (ed. and trans.), second edition, Henry Frowde, London, 1904; Internet Archive",
    "Edward Maunde Thompson (gol. a chyf.), ail argraffiad, Henry Frowde, Llundain, 1904; Internet Archive",
    "Under the heading ‘Capcio regis aput Flynt’: the king, ‘on condition of saving his dignity, promised to surrender to the "
    "duke at the castle of Flint’ and set out for Flint; ‘There the duke coming to him with twenty thousand chosen men … "
    "sought the king within the castle (for he would not come forth), girding it round with his armed men on the one side and "
    "with his archers on the other’, so fulfilling a prophecy, ‘The white king shall array his host in form of a shield’; ‘And "
    "he led him away prisoner to Chester castle’; within fifty days he had won king and kingdom and placed the king in the "
    "Tower; the editor notes that Creton and the Traison et Mort put Northumberland alone at Conwy and the archbishop at Flint.",
    "Dan y pennawd ‘Capcio regis aput Flynt’: addawodd y brenin, ar amod cadw ei urddas, ildio i’r dug yng nghastell y Fflint, "
    "a chychwyn am y Fflint; yno daeth y dug ato gydag ugain mil o wŷr dethol a’i geisio yn y castell, gan nad âi allan, gan "
    "ei amgylchynu â’i wŷr arfog ar un ochr a’i saethwyr ar y llall, a chyflawni proffwydoliaeth, ‘The white king shall array "
    "his host in form of a shield’; ac arweiniodd ef ymaith yn garcharor i gastell Caer; o fewn hanner can niwrnod roedd wedi "
    "ennill brenin a theyrnas a rhoi’r brenin yn y Tŵr; noda’r golygydd fod Creton a’r Traison et Mort yn rhoi Northumberland "
    "ar ei ben ei hun yng Nghonwy a’r archesgob yn y Fflint.",
    "https://archive.org/details/chroniconadaedeu00adamuoft")
CITES["fl2-holinshed"] = src("Holinshed (Boswell-Stone)", "Holinshed (Boswell-Stone)",
    "Shakespeare’s Holinshed: the Chronicle and the Historical Plays Compared, pp. 105–110",
    "W. G. Boswell-Stone, Chatto & Windus, London, 1907 (Holinshed’s Chronicles, 1587, vol. III, pp. 500–501 and 518); Internet Archive",
    "W. G. Boswell-Stone, Chatto & Windus, Llundain, 1907 (Cronicl Holinshed, 1587, cyf. III, tt. 500–501 a 518); Internet Archive",
    "Holinshed: ‘King Richard being thus come vnto the castell of Flint, on the mondaie, the eighteenth of August’, the duke "
    "came there ‘the morow following being tuesdaie, and the nineteenth of August’ and mustered his army before the king, "
    "ordered by Henry Percy as master of the camp; the duke ‘compassed it round about, euen downe to the sea’; the king was "
    "set to dinner, for he was fasting; the duke entered all armed but for his basinet and waited within the first gate till "
    "the king came out into the outer ward; he bowed his knee three times till the king took him by the hand, ‘Deere cousine, "
    "ye are welcome’; the king called for wine, and they rode together to London; of Owain Glyndŵr Holinshed writes that he "
    "studied the laws of the realm and ‘serued king Richard at Flint castell, when he was taken by Henrie duke of "
    "Lancaster’, though others wrote that he had served Henry; Boswell-Stone notes that Creton, Usk and others agree that "
    "Richard left Conwy and met Bolingbroke at Flint, and that the scene of Shakespeare’s Act III, scene iii, is laid before "
    "Flint Castle.",
    "Holinshed: daeth y Brenin Rhisiart i gastell y Fflint ddydd Llun, y deunawfed o Awst, a daeth y dug yno drannoeth, ddydd "
    "Mawrth y pedwerydd ar bymtheg o Awst, a chynnull ei fyddin gerbron y brenin, wedi’i threfnu gan Henry Percy yn feistr y "
    "gwersyll; amgylchynodd y dug y castell hyd at y môr; rhoddwyd y brenin i giniawa, gan ei fod yn ymprydio; aeth y dug i "
    "mewn yn arfog oll ond am ei helm ac aros o fewn y porth cyntaf nes i’r brenin ddod allan i’r ward allanol; plygodd ei "
    "lin dair gwaith nes i’r brenin ei gymryd gerfydd ei law, ‘Deere cousine, ye are welcome’; galwodd y brenin am win, a "
    "marchogodd y ddau gyda’i gilydd i Lundain; am Owain Glyndŵr mae Holinshed yn ysgrifennu iddo astudio cyfreithiau’r deyrnas "
    "a gwasanaethu’r Brenin Rhisiart yng nghastell y Fflint pan ddaliwyd ef gan Harri dug Lancaster, er i eraill ysgrifennu "
    "iddo wasanaethu Harri; noda Boswell-Stone fod Creton, Usk ac eraill yn cytuno i Risiart adael Conwy a chyfarfod â "
    "Bolingbroke yn y Fflint, a bod golygfa Act III, golygfa iii, Shakespeare o flaen Castell y Fflint.",
    "https://archive.org/details/shakespearesholi00bosw")
CITES["fl2-bradley-1399"] = src("Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 97–99",
    "A. G. Bradley, G. P. Putnam’s Sons, New York and London, 1901; Internet Archive",
    "A. G. Bradley, G. P. Putnam’s Sons, Efrog Newydd a Llundain, 1901; Internet Archive",
    "‘According to the Welsh version, Glyndwr must have been present’ when Northumberland came to Richard at Conwy; ‘If we "
    "follow the Welsh tradition, he saw this game of duplicity to the bitter end and made one of the small band of horsemen’ "
    "who rode with the king towards Rhuddlan; the king, seeing the hidden troops on the headland of Rhos above Old Colwyn, "
    "‘passed on to Rhuddlan and from Rhuddlan to the strong castle of Flint’, where Bolingbroke came to him in the morning; "
    "‘If Glyndwr were indeed present it must have been a strange enough sight for him, this meeting of his former patron and "
    "his present master’.",
    "Yn ôl y fersiwn Cymreig, rhaid bod Glyndŵr yno pan ddaeth Northumberland at Risiart yng Nghonwy; os dilynwn y traddodiad "
    "Cymreig, gwelodd y twyll hyd y diwedd chwerw a bu’n un o’r fintai fach o farchogion a reidiodd gyda’r brenin tua "
    "Rhuddlan; aeth y brenin, wedi gweld y milwyr cudd ar bentir Rhos uwchben Hen Golwyn, ymlaen i Ruddlan ac o Ruddlan i "
    "gastell cryf y Fflint, lle daeth Bolingbroke ato yn y bore; os oedd Glyndŵr yno, rhaid ei fod yn olygfa ryfedd iddo, "
    "cyfarfod ei hen noddwr a’i feistr presennol.",
    "https://archive.org/details/owenglyndwrlasts00brad")
CITES["fl2-wylie-1400"] = src("Wylie, Henry IV", "Wylie, Harri IV",
    "History of England under Henry the Fourth, vol. I, pp. 146–148 and 172–173",
    "James Hamilton Wylie, Longmans, Green, London, 1884; Internet Archive",
    "James Hamilton Wylie, Longmans, Green, Llundain, 1884; Internet Archive",
    "In the summer and autumn of 1400 ‘Under the leadership of Owen, the Welsh attacked and burnt towns in which the English "
    "were settled, and took many strong places, driving the English out’, and came down upon Shropshire; Henry came back from "
    "the north, was at Northampton by mid-September and marched with the young Prince of Wales by Coventry and Lichfield to "
    "Shrewsbury; ‘Everywhere the Welsh withdrew before Henry into the mountains, and in less than a month he was compelled by "
    "the weather, and the failure of supplies, to retire from the country’; Owain’s estates were declared forfeit and granted "
    "to the king’s half-brother John Beaufort, and those of Gruffudd Hanmer in Flint passed to John Passenant; on 10 March "
    "1401 Henry issued a general pardon to the people of the counties of Flint, Denbigh, Anglesey, Caernarfon and Merioneth, "
    "‘naming Owen Glendourdy, and Rees, and William ap Tudor, as specially exempted from the benefit’.",
    "Yn haf a hydref 1400, dan arweiniad Owain, ymosododd y Cymry ar y trefi lle’r oedd Saeson wedi ymsefydlu a’u llosgi, a "
    "chipio llawer o gadarnleoedd, gan yrru’r Saeson allan, a disgyn ar Swydd Amwythig; daeth Harri yn ôl o’r gogledd, roedd "
    "yn Northampton erbyn canol Medi a gorymdeithio gyda’r Tywysog Harri ifanc drwy Coventry a Lichfield i’r Amwythig; ym "
    "mhobman ciliodd y Cymry o’i flaen i’r mynyddoedd, ac mewn llai na mis gorfu iddo adael y wlad oherwydd y tywydd a "
    "phrinder bwyd; cyhoeddwyd ystadau Owain yn fforffed a’u rhoi i hanner brawd y brenin, John Beaufort, ac aeth rhai Gruffudd "
    "Hanmer yn y Fflint i John Passenant; ar 10 Mawrth 1401 rhoddodd Harri bardwn cyffredinol i bobl siroedd y Fflint, "
    "Dinbych, Môn, Caernarfon a Meirionnydd, gan enwi Owain Glyndŵr, a Rhys a Gwilym ap Tudur, yn eithriadau.",
    "https://archive.org/details/historyofengland01wyliuoft")
CITES["fl2-morris-flint"] = src("Morris, Welsh Wars", "Morris, Welsh Wars",
    "The Welsh Wars of Edward I, chapter III, pp. 129–133 and 144: Flint in 1277", _MO_BY[0], _MO_BY[1],
    "From Chester Edward cut a broad road through the forest, and ‘Within ten days he worked along the coast-line up to "
    "Flint, where headquarters were fixed on July 26, through the country which had been the scene of the disaster of Henry "
    "II’; he made a base at ‘Flint, near Basingwerk’, as the documents style it, and for over three weeks worked on it; "
    "enormous quantities of timber came chiefly by sea from Chester, with ammunition and supplies; ‘the works were but "
    "temporary and of wood, for there was no time to prepare stone’; the justiciar Guncelin de Badlesmere and the leading men "
    "of Chester were employed there; Imbert, with his crossbows and the Macclesfield archers, defended the works, and many "
    "quarrels were bought, ‘so there was plenty to do in the way of beating off the Welsh’; on 16 August Edward, back at "
    "Flint, made a compact with David that he should share in whatever land was conquered from Llywelyn; a garrison was left "
    "at Flint, and Reginald de Grey with a strong force of horse and foot held Flint and patrolled the forest road; David’s own 200 foot served with the king’s army; ‘We have "
    "already seen how Flint was securely held from the August of 1277 by Grey … and the work of construction then began’; "
    "not much more than £1,200 can be found spent in wages; the Justiciar of Chester had full control of it; David held only the two "
    "cantrefs of Rhufoniog and Dyffryn Clwyd, and Denbigh and Hope were his castles, while in Rhos and Tegeingl a royal bailiff ruled "
    "under the justiciar’s supervision.",
    "O Gaer torrodd Edward ffordd lydan drwy’r goedwig, ac o fewn deng niwrnod gweithiodd ar hyd yr arfordir hyd y Fflint, lle "
    "gosodwyd y pencadlys ar 26 Gorffennaf, drwy’r wlad lle bu trychineb Harri II; gwnaeth sylfaen yn ‘Flint, near "
    "Basingwerk’, fel y geilw’r dogfennau hi, a gweithio arni am dros dair wythnos; daeth meintiau anferth o goed ar y môr o "
    "Gaer yn bennaf, gydag arfau a chyflenwadau; dros dro ac o bren oedd y gwaith, gan nad oedd amser i baratoi carreg; "
    "cyflogwyd yr ustus Guncelin de Badlesmere a gwŷr blaenllaw Caer yno; amddiffynnodd Imbert, gyda’i fwâu croes a saethwyr "
    "Macclesfield, y gwaith, a phrynwyd llawer o folltau, felly roedd digon i’w wneud yn curo’r Cymry’n ôl; ar 16 Awst, yn ôl "
    "yn y Fflint, gwnaeth Edward gytundeb â Dafydd y câi ran o ba dir bynnag a enillid oddi ar Lywelyn; gadawyd garsiwn yn y "
    "Fflint, a daliai Reginald de Grey gyda llu cryf o wŷr meirch a thraed y Fflint a gwylio’r ffordd drwy’r goedwig; bu 200 o wŷr traed Dafydd ei hun gyda byddin y brenin; o "
    "Awst 1277 y dechreuodd y gwaith adeiladu; prin dros £1,200 a welir wedi’i wario ar gyflogau; roedd gan Ustus Caer reolaeth "
    "lawn arno; dim ond dau gantref Rhufoniog a Dyffryn Clwyd a ddaliai Dafydd, a Dinbych a’r Hob oedd ei gestyll, tra rheolai beili "
    "brenhinol yn Rhos a Thegeingl dan oruchwyliaeth yr ustus.", _MO)
CITES["fl2-morris-1282b"] = src("Morris, Welsh Wars", "Morris, Welsh Wars",
    "The Welsh Wars of Edward I, chapter IV, pp. 153–155 and 160–163: the war of 1282", _MO_BY[0], _MO_BY[1],
    "On 21 March 1282 David ‘swooped down on Hawarden’; ‘The chroniclers seem to have confused what happened next, and thought "
    "that Flint and Rhuddlan were also captured. But Edward’s proclamation of the 25th refers only to a slaughter in the town "
    "of Flint, and the castles were certainly not lost’; the king knew of Hawarden by 25 March and ordered Reginald de Grey to "
    "take command at Chester; a council met at Devizes on 5 April; loans of 12,000 marks were raised from Italian firms; the "
    "household knights under Amadeus of Savoy were sent to Chester in April; the army gathered round Chester, at Shotwick on "
    "the Dee and at Newton and Shocklach; ‘The king’s advance was along the coast to Flint and Rhuddlan, but first David’s "
    "forces, whose base was at Denbigh and outposts at Dinas Bran and Hope and Hawarden, had to be contained or crushed’; "
    "Grey worked up the Dee; ‘David, true to his tactics and refusing to let himself be caught in a castle as in a trap, fell "
    "back at once from Hope, but not before he had partially dismantled the fortress and stopped up the wells’; Grey held "
    "Hope on 16 June, with 2,600 archers to beat off attacks from the hills; Hawarden was probably given up by David in July; "
    "‘the main army operated between Chester and Flint’; ‘The king reached Flint on July 7, Rhuddlan on the 12th’, and neither "
    "castle had been in danger of capture, ‘though perhaps the towns adjoining had been pillaged’.",
    "Ar 21 Mawrth 1282 disgynnodd Dafydd ar Benarlâg; ymddengys i’r croniclwyr gymysgu’r hyn a ddigwyddodd wedyn, a thybio i’r "
    "Fflint a Rhuddlan hefyd gael eu cipio, ond nid yw cyhoeddiad Edward ar y 25ain yn sôn ond am laddfa yn nhref y Fflint, ac "
    "yn sicr ni chollwyd y cestyll; gwyddai’r brenin am Benarlâg erbyn 25 Mawrth a gorchymyn Reginald de Grey i gymryd yr "
    "awenau yng Nghaer; cyfarfu cyngor yn Devizes ar 5 Ebrill; codwyd benthyciadau o 12,000 o farciau gan gwmnïau o’r Eidal; "
    "anfonwyd marchogion y llys dan Amadeus o Safwy i Gaer yn Ebrill; ymgasglodd y fyddin o gwmpas Caer, yn Shotwick ar "
    "Ddyfrdwy ac yn Newton a Shocklach; ar hyd yr arfordir i’r Fflint a Rhuddlan yr âi’r brenin, ond yn gyntaf rhaid oedd "
    "dal neu drechu lluoedd Dafydd, a’u sylfaen yn Ninbych a’u gwylfeydd yn Ninas Brân, yr Hob a Phenarlâg; aeth Grey i fyny "
    "Dyfrdwy; ciliodd Dafydd, yn driw i’w ddull ac yn gwrthod cael ei ddal mewn castell fel mewn trap, o’r Hob ar unwaith, ond "
    "nid cyn datgymalu’r gaer yn rhannol a chau’r ffynhonnau; daliai Grey yr Hob ar 16 Mehefin, gyda 2,600 o saethwyr i guro "
    "ymosodiadau o’r bryniau’n ôl; gadawodd Dafydd Benarlâg ym mis Gorffennaf mae’n debyg; rhwng Caer a’r Fflint y bu’r brif "
    "fyddin; cyrhaeddodd y brenin y Fflint ar 7 Gorffennaf a Rhuddlan ar y 12fed, ac ni fu’r naill gastell na’r llall mewn "
    "perygl o’i gipio, er efallai i’r trefi gerllaw gael eu hysbeilio.", _MO)
CITES["fl2-morris-1282c"] = src("Morris, Welsh Wars", "Morris, Welsh Wars",
    "The Welsh Wars of Edward I, pp. 144–145 and 161: Reginald de Grey, and the repair of Hope in 1282", _MO_BY[0], _MO_BY[1],
    "The new Justiciar of Chester, who succeeded Guncelin de Badlesmere in 1281, was Grey: ‘His sway extended from Chester over "
    "Flint, Rhos, and Tegeingl, the revenues of which he farmed for 1,000 marcs’, and Grey ‘was a strong man and a good "
    "soldier’; at Hope in 1282 great numbers of workmen were brought up, chiefly in gangs of twenty, from the northern and "
    "midland counties: 430 woodmen at first and another 300 in July, 340 carpenters and forty masons, ‘throwing down an unsafe "
    "tower, clearing out the wells, and so on’ through July and August; at the end of June Richard de Grey with six lances "
    "occupied a castle which, ‘though the entry is difficult to read, seems to have been Ewloe, lying considerably to the north "
    "and close to the estuary of the Dee’.",
    "Ustus newydd Caer, a ddilynodd Guncelin de Badlesmere yn 1281, oedd Grey: ymestynnai ei awdurdod o Gaer dros y Fflint, "
    "Rhos a Thegeingl, a chymerai eu refeniw ar fferm am 1,000 o farciau, ac roedd Grey yn ŵr cryf ac yn filwr da; yn yr Hob "
    "yn 1282 dygwyd niferoedd mawr o weithwyr, mewn minteioedd o ugain gan mwyaf, o siroedd y gogledd a’r canolbarth: 430 o "
    "goedwigwyr ar y dechrau a 300 arall yng Ngorffennaf, 340 o seiri coed a deugain saer maen, yn tynnu tŵr peryglus i lawr, "
    "yn clirio’r ffynhonnau ac ati drwy Orffennaf ac Awst; ddiwedd Mehefin meddiannodd Richard de Grey gyda chwe gŵr arfog "
    "gastell a oedd, er bod y cofnod yn anodd ei ddarllen, fel petai’n Ewlo, ymhellach i’r gogledd ac yn agos at aber Dyfrdwy.", _MO)
CITES["fl2-morris-1284"] = src("Morris, Welsh Wars", "Morris, Welsh Wars",
    "The Welsh Wars of Edward I, chapter V, pp. 199–200: the peace settlement of 1284", _MO_BY[0], _MO_BY[1],
    "In March 1284 the northern counties were settled: ‘The Four Cantreds, the castles of Rhuddlan and Flint, and the county "
    "of Flintshire came under the Justiciar of Chester, Reginald de Grey’; in September Edward began a royal progress through "
    "Wales, ‘starting from Flint’; that month Flint and Rhuddlan, Conwy and Caernarfon were made free boroughs, ‘the "
    "population of such new places being largely English; in each case the constable of the castle was to be ex-officio "
    "mayor’.",
    "Ym Mawrth 1284 trefnwyd siroedd y gogledd: daeth y Pedwar Cantref, castelli Rhuddlan a’r Fflint, a sir y Fflint dan Ustus "
    "Caer, Reginald de Grey; ym Medi dechreuodd Edward daith frenhinol drwy Gymru, gan gychwyn o’r Fflint; y mis hwnnw "
    "gwnaed y Fflint a Rhuddlan, Conwy a Chaernarfon yn fwrdeistrefi rhydd, a’u pobl newydd yn Saeson gan mwyaf; ym mhob un "
    "cwnstabl y castell oedd y maer yn rhinwedd ei swydd.", _MO)
CITES["fl2-phillips-1643"] = src("Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
    "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 180–185", _PHIL_BY[0], _PHIL_BY[1],
    "In November 1643 Sir Thomas Myddelton and Sir William Brereton crossed into north-east Wales; Hawarden Castle fell into "
    "their hands without a blow; ‘Flint Castle could not hold out long, and prudently gave in’; Mostyn, town and castle, ‘notwithstanding "
    "all the loyal efforts of the worthy family who derive their name therefrom’, was surrendered with four pieces of "
    "ordnance, and Mold and Holywell fared no better; Chester was nearly blocked up; then the soldiers recalled from Ireland "
    "for the king landed at Mostyn on 18 November, about 2,500 of them, and ‘Immediately upon their landing, Brereton and "
    "Myddelton withdrew from Mostyn, Flint, and Holywell, to Wrexham’.",
    "Yn Nhachwedd 1643 croesodd Syr Thomas Myddelton a Syr William Brereton i’r gogledd-ddwyrain; syrthiodd Castell Penarlâg "
    "i’w dwylo heb ergyd; ni allai Castell y Fflint ddal yn hir, ac ildiodd yn ddoeth; ildiwyd Mostyn, tref a chastell, er "
    "holl ymdrechion teyrngar y teulu sy’n dwyn ei enw, gyda phedwar gwn mawr, ac ni chafodd yr Wyddgrug a Threffynnon well "
    "hwyl; bu Caer bron dan warchae; yna glaniodd y milwyr a alwyd yn ôl o Iwerddon dros y brenin ym Mostyn ar 18 Tachwedd, "
    "tua 2,500 ohonynt, ac yn syth wedi iddynt lanio ciliodd Brereton a Myddelton o Fostyn, y Fflint a Threffynnon i "
    "Wrecsam.", _PHIL1)
CITES["fl2-phillips-1646"] = src("Phillips, Civil War in Wales", "Phillips, Civil War in Wales",
    "Memoirs of the Civil War in Wales and the Marches, vol. I, p. 365, and vol. II, pp. 306–308 (document XCII)",
    _PHIL_BY[0], _PHIL_BY[1],
    "After the fall of Chester in 1646 ‘Flint Castle was in the hands of the Royalists’; ‘Flint Castle, too, was under "
    "siege. On the 22nd of May, at midnight, it was deserted by a large party’, some going over to the Parliament forces at "
    "Hawarden, some to Chester, and the Welshmen to their homes; on the 23rd the flag of defiance was taken down, and soon "
    "after the place was surrendered; a letter of late May 1646 from Mytton’s officers: ‘We have closely besieged Holt "
    "Castle, Denbigh, Carnarvon, and Flint, all places of exceeding great strength’, ‘well-manned and victualled’; ‘Our "
    "hopes must be of starving, not storming any of them’; ‘Flint Castle. — Two days after the siege was laid, 46 of the "
    "enemy’s horse broke away’, sixteen coming in to Hawarden, about ten to Chester, ‘and the rest, being Welshmen, are gone "
    "to their homes’; no hold in North Wales was free from a siege but Conwy, Harlech and Rhuddlan.",
    "Wedi cwymp Caer yn 1646 roedd Castell y Fflint yn nwylo’r Brenhinwyr; roedd Castell y Fflint hefyd dan warchae; ar 22 Mai, "
    "am hanner nos, gadawyd ef gan fintai fawr, rhai’n mynd drosodd at luoedd y Senedd ym Mhenarlâg, rhai i Gaer, a’r Cymry "
    "adref; ar y 23ain tynnwyd baner yr her i lawr, a chyn hir ildiwyd y lle; llythyr o ddiwedd Mai 1646 gan swyddogion "
    "Mytton: roeddent wedi gwarchae’n dynn ar Holt, Dinbych, Caernarfon a’r Fflint, oll yn lleoedd cryf iawn, gyda digon o "
    "wŷr a bwyd; ‘Our hopes must be of starving, not storming any of them’; ddeuddydd wedi dechrau’r gwarchae ar y Fflint "
    "torrodd 46 o wŷr meirch y gelyn allan, un ar bymtheg yn dod i Benarlâg, tua deg i Gaer, a’r gweddill, yn Gymry, wedi "
    "mynd adref; nid oedd caer yng Ngogledd Cymru heb warchae ond Conwy, Harlech a Rhuddlan.", _PHIL2)
CITES["fl2-cadw-visit"] = src("Cadw", "Cadw", "Flint Castle (visit page)", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "‘The earliest and most unusual of Wales’ English-built castles’: the first castle founded in Edward I’s campaign against "
    "Llywelyn ap Gruffudd in north Wales, ‘started in 1277 and largely completed by 1284’, with ‘a unique and unusually "
    "sophisticated design’; it is dominated by the great tower (or donjon) at its south-east corner, ‘Surrounded by its own "
    "moat and accessed via a drawbridge, it’s essentially a castle within a castle’, with exceptionally thick walls, "
    "‘presumably intended to be a final refuge in the event of an attack’; the meeting of 1399 between Richard II and Henry "
    "Bolingbroke; free entry, open 10am to 4pm all year, postcode CH6 5PH, public car parks in the town, dogs on short leads "
    "welcome on the ground floor levels.",
    "‘Y cynharaf a’r mwyaf anarferol o gestyll Seisnig Cymru’: y castell cyntaf a sefydlwyd yn ymgyrch Edward I yn erbyn "
    "Llywelyn ap Gruffudd yn y gogledd, a ddechreuwyd yn 1277 ac a gwblhawyd i raddau helaeth erbyn 1284, gyda chynllun "
    "unigryw a soffistigedig; y tŵr mawr (neu’r donjon) yn ei gornel dde-ddwyreiniol sy’n ei reoli, wedi’i amgylchynu gan ei "
    "ffos ei hun a’i gyrraedd dros bont godi, castell o fewn castell, a’i furiau’n eithriadol o drwchus, i fod yn lloches olaf "
    "rhag ymosodiad mae’n debyg; cyfarfod 1399 rhwng Rhisiart II a Harri Bolingbroke; mynediad am ddim, ar agor 10am hyd 4pm "
    "drwy’r flwyddyn, cod post CH6 5PH, meysydd parcio cyhoeddus yn y dref, croeso i gŵn ar dennyn byr ar y lloriau isaf.",
    "https://cadw.gov.wales/visit/places-to-visit/flint-castle")


_P = [
    ("Castell y Fflint stands on a low rock of sandstone at the edge of the Dee estuary, where the marsh meets the sea and the shore of England lies in sight across the water.[[cite:fl2-taylor-site,fl2-creton]] It was the first castle that Edward I began in his war against Llywelyn ap Gruffudd, Prince of Wales, in 1277, and Cadw calls it the earliest and most unusual of the castles the English crown built in Wales.[[cite:fl2-cadw-visit,g05-cadw-flint-more]] Its great round tower stands apart from the rest, a castle within a castle. In 1399 a king of England was taken prisoner inside its walls, and the next year Owain Glyndŵr’s men came to its gates.[[cite:fl2-cadw-visit,fl2-usk-flint,g31-ogs-1400]]",
     "Saif Castell y Fflint ar graig isel o dywodfaen ar ymyl aber Dyfrdwy, lle mae’r gors yn cwrdd â’r môr a glan Lloegr i’w gweld ar draws y dŵr.[[cite:fl2-taylor-site,fl2-creton]] Hwn oedd y castell cyntaf a ddechreuodd Edward I yn ei ryfel yn erbyn Llywelyn ap Gruffudd, Tywysog Cymru, yn 1277, a geilw Cadw ef y cynharaf a’r mwyaf anarferol o’r cestyll a gododd coron Lloegr yng Nghymru.[[cite:fl2-cadw-visit,g05-cadw-flint-more]] Saif ei dŵr crwn mawr ar wahân i’r gweddill, castell o fewn castell. Yn 1399 daliwyd brenin Lloegr yn garcharor o fewn ei furiau, a’r flwyddyn wedyn daeth gwŷr Owain Glyndŵr at ei byrth.[[cite:fl2-cadw-visit,fl2-usk-flint,g31-ogs-1400]]"),
    ("|| Begun | 25 July 1277, by Edward I[[cite:fl2-taylor-site,fl2-morris-flint]]",
     "|| Dechrau | 25 Gorffennaf 1277, gan Edward I[[cite:fl2-taylor-site,fl2-morris-flint]]"),
    ("|| Builders | Richard L’Engenour of Chester; Master James of St George[[cite:fl2-taylor-site,ha-tay-rhud]]",
     "|| Adeiladwyr | Richard L’Engenour o Gaer; Meistr James o St George[[cite:fl2-taylor-site,ha-tay-rhud]]"),
    ("|| The great tower | The donjon, standing apart in its own moat[[cite:fl2-cadw-visit]]",
     "|| Y tŵr mawr | Y donjon, ar wahân yn ei ffos ei hun[[cite:fl2-cadw-visit]]"),
    ("|| Borough charter | 8 September 1284[[cite:fl2-taylor-town]]",
     "|| Siarter y fwrdeistref | 8 Medi 1284[[cite:fl2-taylor-town]]"),
    ("|| Richard II taken | August 1399[[cite:fl2-usk-flint,fl2-holinshed]]",
     "|| Dal Rhisiart II | Awst 1399[[cite:fl2-usk-flint,fl2-holinshed]]"),
    ("|| Last siege | Surrendered August 1646, slighted after[[cite:fl2-taylor-civil]]",
     "|| Gwarchae olaf | Ildiwyd Awst 1646, a’i ddatgymalu wedyn[[cite:fl2-taylor-civil]]"),
    ("## Tegeingl before the castle",
     "## Tegeingl cyn y castell"),
    ("Long before there was a castle here, this shore was Welsh ground. Flint lies in the old cantref of Tegeingl, one of the four cantrefs of the Perfeddwlad, ‘the middle country’ between the Conwy and the Dee.[[cite:g24-cpat-flint]] The Romans had worked lead beside the estuary at Pentre Ffwrndan, and the old ford across the sands below the rock was still remembered when the castle was built.[[cite:g24-cpat-flint,fl2-taylor-site]]",
     "Ymhell cyn bod castell yma, tir Cymreig oedd y lan hon. Saif y Fflint yn hen gantref Tegeingl, un o bedwar cantref y Berfeddwlad rhwng Conwy a Dyfrdwy.[[cite:g24-cpat-flint]] Bu’r Rhufeiniaid yn gweithio plwm ger yr aber ym Mhentre Ffwrndan, ac roedd cof am yr hen ryd ar draws y tywod islaw’r graig pan godwyd y castell.[[cite:g24-cpat-flint,fl2-taylor-site]]"),
    ("The princes of Gwynedd fought hard for this land, and won it more than once. Samuel Lewis tells how, in Rhodri the Great’s division of his kingdom, quarrels between Gwynedd and Powys were to be settled at Morfa Rhianedd on the Dee near Flint. In 1150 Owain Gwynedd utterly defeated Ranulf, Earl of Chester, at Coleshill just west of the town, and few of the earl’s men escaped.[[cite:t3a-lewis-flint]] In 1157 Owain turned back the army of Henry II in the woods of Coed Ewloe, which stretched from Hawarden to Coleshill.[[cite:g24-cpat-flint]] A century later, in 1256, Llywelyn ap Gruffudd won the whole Perfeddwlad back for Gwynedd.[[cite:g24-cpat-flint]]",
     "Ymladdodd tywysogion Gwynedd yn galed am y tir hwn, a’i ennill fwy nag unwaith. Mae Samuel Lewis yn adrodd sut, yn rhaniad Rhodri Fawr o’i deyrnas, y setlid cwerylon rhwng Gwynedd a Phowys ym Morfa Rhianedd ar Ddyfrdwy ger y Fflint. Yn 1150 trechodd Owain Gwynedd Ranulf, Iarll Caer, yn llwyr yng Nghwnsyllt ychydig i’r gorllewin o’r dref, a phrin y dihangodd neb o wŷr yr iarll.[[cite:t3a-lewis-flint]] Yn 1157 trodd Owain fyddin Harri II yn ôl yng nghoedwig Coed Ewlo, a ymestynnai o Benarlâg i Gwnsyllt.[[cite:g24-cpat-flint]] Ganrif yn ddiweddarach, yn 1256, enillodd Llywelyn ap Gruffudd y Berfeddwlad gyfan yn ôl i Wynedd.[[cite:g24-cpat-flint]]"),
    ("So when Edward I came west in 1277, he was marching into a country that had beaten English armies before, in the very woods his road had to cross. Morris, who worked through the king’s pay-rolls, saw that Edward had learned from Henry II’s defeat. He would not plunge into the hills. He would go along the coast, cut his road as he went, and make a strong base at every stage, with his ships beside him on the water.[[cite:fl2-morris-flint,cw-morris-1277]]",
     "Felly pan ddaeth Edward I tua’r gorllewin yn 1277, roedd yn gorymdeithio i wlad a oedd wedi trechu byddinoedd Lloegr o’r blaen, yn yr union goedwig yr oedd rhaid i’w ffordd ei chroesi. Gwelodd Morris, a aeth drwy roliau tâl y brenin, fod Edward wedi dysgu o golled Harri II. Ni fynnai ruthro i’r bryniau. Âi ar hyd yr arfordir, gan dorri ei ffordd wrth fynd, a gwneud sylfaen gref ar bob cam, gyda’i longau wrth ei ochr ar y dŵr.[[cite:fl2-morris-flint,cw-morris-1277]]"),
    ("## The summer of 1277",
     "## Haf 1277"),
    ("In July 1277 Edward summoned his army to Chester. An old manuscript records that he crossed the Dee estuary on horseback at Shotwick ford, and Rhuddlan’s historian Arnold Taylor found that he came forward to Flint on 22 July.[[cite:fl2-taylor-site,rh-tay-1277]] Within ten days his woodmen had cut a broad road through the forest along the coast, and by 26 July his headquarters were at Flint, in the country where Henry II had come to grief.[[cite:fl2-morris-flint]]",
     "Yng Ngorffennaf 1277 galwodd Edward ei fyddin i Gaer. Mae hen lawysgrif yn adrodd iddo groesi aber Dyfrdwy ar gefn ceffyl yn rhyd Shotwick, a chafodd Arnold Taylor, hanesydd Rhuddlan, iddo ddod ymlaen i’r Fflint ar 22 Gorffennaf.[[cite:fl2-taylor-site,rh-tay-1277]] O fewn deng niwrnod roedd ei goedwigwyr wedi torri ffordd lydan drwy’r goedwig ar hyd yr arfordir, ac erbyn 26 Gorffennaf roedd ei bencadlys yn y Fflint, yn y wlad lle daeth Harri II i drybini.[[cite:fl2-morris-flint]]"),
    ("He chose a low rock of freestone that juts out into the river, commanding the old ford. The documents call the place ‘Flint, near Basingwerk’, and the king pitched his camp by the abbey of Basingwerk while the work went on.[[cite:fl2-taylor-site,fl2-morris-flint]] The Welsh chronicle remembered what he did: the king, says Brut y Tywysogion, ‘fortified a court at Flint, surrounded with vast dykes’, and then did the same at Rhuddlan.[[cite:cw-brut-1277]]",
     "Dewisodd graig isel o dywodfaen sy’n ymwthio i’r afon, uwchben yr hen ryd. Geilw’r dogfennau’r lle yn ‘Flint, near Basingwerk’, a gwersyllodd y brenin wrth abaty Dinas Basing tra âi’r gwaith rhagddo.[[cite:fl2-taylor-site,fl2-morris-flint]] Cofiodd y cronicl Cymraeg yr hyn a wnaeth: cadarnhaodd y brenin, medd Brut y Tywysogion, lys yn y Fflint a’i amgylchynu â ffosydd mawrion, ac yna gwnaeth yr un peth yn Rhuddlan.[[cite:cw-brut-1277]]"),
    ("The first works were of timber and earth, for there was no time yet to prepare stone. Enormous loads of timber came by sea from Chester, with weapons and food. The justiciar of Chester and the leading men of the city were set to the work, and a company of crossbowmen with longbowmen from Macclesfield guarded it. So many crossbow bolts were bought, Morris noted, that there was plainly plenty to do in beating off the Welsh.[[cite:fl2-morris-flint]]",
     "Gwaith o bren a phridd oedd y gwaith cyntaf, gan nad oedd amser eto i baratoi carreg. Daeth llwythi anferth o goed ar y môr o Gaer, gydag arfau a bwyd. Rhoddwyd ustus Caer a gwŷr blaenllaw’r ddinas ar y gwaith, a gwarchodid ef gan gwmni o wŷr bwa croes a saethwyr bwa hir o Macclesfield. Prynwyd cymaint o folltau bwa croes, sylwodd Morris, nes ei bod yn amlwg fod digon i’w wneud yn curo’r Cymry’n ôl.[[cite:fl2-morris-flint]]"),
    ("On 16 August, back at Flint, Edward made a compact with Dafydd ap Gruffudd, Llywelyn’s brother, that Dafydd should have a share of whatever land was won. That promise, made on this spot, would matter a great deal five years later.[[cite:fl2-morris-flint,b3g-morris-1282a]] A few days afterwards the king moved on to Rhuddlan, leaving a garrison and a strong force of horse and foot under Reginald de Grey to hold Flint and guard the forest road behind him.[[cite:fl2-morris-flint,rh-tay-1277]]",
     "Ar 16 Awst, yn ôl yn y Fflint, gwnaeth Edward gytundeb â Dafydd ap Gruffudd, brawd Llywelyn, y câi Dafydd ran o ba dir bynnag a enillid. Byddai’r addewid hwnnw, a wnaed yn y fan hon, yn bwysig iawn bum mlynedd yn ddiweddarach.[[cite:fl2-morris-flint,b3g-morris-1282a]] Ychydig ddyddiau wedyn symudodd y brenin ymlaen i Ruddlan, gan adael garsiwn a llu cryf o wŷr meirch a thraed dan Reginald de Grey i ddal y Fflint a gwarchod y ffordd drwy’r goedwig y tu ôl iddo.[[cite:fl2-morris-flint,rh-tay-1277]]"),
    ("## An army of diggers",
     "## Byddin o ffoswyr"),
    ("How the castle was begun is known because the wage roll survives. Henry Taylor, the historian of Flint, found it in the Public Record Office and printed it in full in 1883. It is headed ‘Flynd’, and it runs from Sunday 25 July 1277 to the end of August.[[cite:fl2-taylor-site,fl2-taylor-roll]]",
     "Gwyddom sut y dechreuwyd y castell am fod y rhòl gyflogau wedi goroesi. Cafodd Henry Taylor, hanesydd y Fflint, hi yn y Swyddfa Gofnodion Gyhoeddus a’i hargraffu’n llawn yn 1883. Mae’n dwyn y pennawd ‘Flynd’, ac mae’n rhedeg o ddydd Sul 25 Gorffennaf 1277 hyd ddiwedd Awst.[[cite:fl2-taylor-site,fl2-taylor-roll]]"),
    ("On that first Sunday the clerks paid 720 dykers, with a foreman for every twenty men and a master dyker over them all. A hundred carpenters went into the forest to fell trees ‘for the construction of the Castle of Flind’, and 230 more stayed with the army. There were 200 masons under their master, Thomas de Graham, and 320 woodcutters.[[cite:fl2-taylor-roll]]",
     "Ar y Sul cyntaf hwnnw talodd y clercod 720 o ffoswyr, gyda fforman i bob ugain dyn a meistr ffoswr drostynt oll. Aeth cant o seiri coed i’r goedwig i dorri coed ar gyfer codi Castell y Fflint, ac arhosodd 230 arall gyda’r fyddin. Roedd 200 o seiri maen dan eu meistr, Thomas de Graham, a 320 o dorwyr coed.[[cite:fl2-taylor-roll]]"),
    ("The numbers grew week by week. In the week before St Laurence’s day in August there were 1,500 dykers at work, and after the feast of the Assumption, 1,340. One gang of 300 came all the way from Holland in Lincolnshire. There were charcoal men and smiths with their boys, two boys paid to mind the diggers’ tools, a clerk to keep count of the picks, and from 22 August, 45 quarrymen.[[cite:fl2-taylor-roll,ha-tay-rhud]]",
     "Tyfodd y niferoedd o wythnos i wythnos. Yn yr wythnos cyn gŵyl San Lawrens ym mis Awst roedd 1,500 o ffoswyr wrth eu gwaith, ac wedi gŵyl y Dyrchafael, 1,340. Daeth un fintai o 300 yr holl ffordd o Holland yn Swydd Lincoln. Roedd dynion golosg a gofaint gyda’u bechgyn, dau fachgen a delid i warchod offer y ffoswyr, clerc i gadw cyfrif o’r ceibiau, ac o 22 Awst, 45 o chwarelwyr.[[cite:fl2-taylor-roll,ha-tay-rhud]]"),
    ("A dyker earned threepence a day and his foreman fourpence; carpenters and masons earned fourpence. In the five weeks the roll covers, more than £922 was paid out, and over £600 of it went to the men with spades.[[cite:fl2-taylor-site]] The digging was the heart of the work: the great ditches round the castle and round the new town, which Taylor could still trace in his own day, wide and deep.[[cite:fl2-taylor-site,cw-brut-1277]]",
     "Enillai ffoswr dair ceiniog y dydd a’i fforman bedair; enillai seiri coed a seiri maen bedair. Yn y pum wythnos y mae’r rhòl yn eu cwmpasu talwyd dros £922, ac aeth dros £600 ohono i’r dynion â rhawiau.[[cite:fl2-taylor-site]] Y cloddio oedd calon y gwaith: y ffosydd mawr o gwmpas y castell ac o gwmpas y dref newydd, y gallai Taylor eu holrhain o hyd yn ei ddydd ei hun, yn llydan ac yn ddwfn.[[cite:fl2-taylor-site,cw-brut-1277]]"),
    ("The king watched closely. The roll records small sums paid ‘to certain dykers working well … of the gift of the King’, and two smiths with their six boys ‘going with the King’ when he left for Rhuddlan.[[cite:fl2-taylor-site,fl2-taylor-roll]] Its endorsement calls it the roll of the wages of the workmen ‘who were in the King’s army at Flind and Rodelan’, paid by Thomas Beke, keeper of the king’s wardrobe.[[cite:fl2-taylor-roll]]",
     "Gwyliai’r brenin yn fanwl. Mae’r rhòl yn cofnodi symiau bach a dalwyd i rai ffoswyr a weithiai’n dda, yn rhodd gan y brenin, a dau of a’u chwe bachgen a aeth gyda’r brenin pan adawodd am Ruddlan.[[cite:fl2-taylor-site,fl2-taylor-roll]] Ar ei chefn fe’i gelwir yn rhòl cyflogau’r gweithwyr a oedd ym myddin y brenin yn y Fflint a Rhuddlan, a dalwyd gan Thomas Beke, ceidwad wardrob y brenin.[[cite:fl2-taylor-roll]]"),
    ("## The builders: Richard of Chester and James of St George",
     "## Yr adeiladwyr: Richard o Gaer a James o St George"),
    ("One man on the roll was paid a shilling a day, three times a mason’s wage: ‘Richard the engineer of Chester’. Taylor identified him as Richard L’Engenour, the king’s engineer, who built the Dee Mills and the weir at Chester and was mayor of that city in 1304.[[cite:fl2-taylor-site,fl2-taylor-roll]] He laid out the first works at Flint in the summer of 1277. Cadw names a Richard of Chester, master engineer, as the man under whom the rock-cut ditches of Conwy were later dug.[[cite:fl2-taylor-site,g16-cadw-conwy]]",
     "Telid swllt y dydd i un dyn ar y rhòl, tair gwaith cyflog saer maen: ‘Richard the engineer of Chester’. Adnabu Taylor ef fel Richard L’Engenour, peiriannydd y brenin, a gododd Felinau Dyfrdwy a’r gored yng Nghaer ac a fu’n faer y ddinas honno yn 1304.[[cite:fl2-taylor-site,fl2-taylor-roll]] Ef a osododd y gwaith cyntaf yn y Fflint yn haf 1277. Mae Cadw yn enwi Richard o Gaer, prif beiriannydd, fel y gŵr y cloddiwyd ffosydd craig Conwy dano yn ddiweddarach.[[cite:fl2-taylor-site,g16-cadw-conwy]]"),
    ("The stone castle that followed was the work of a greater master. James of St George had learned his craft under his father, building castles for the Counts of Savoy in the Alps, and he took his name from the palace of St Georges-d’Espéranche that he built for Count Philip.[[cite:ha-tay-rhud,ha-tay-caern]] From 1278 to 1283 he was chief master mason at Rhuddlan and Flint. Afterwards, as master of the king’s works in Wales, he raised Conwy, Caernarfon, Harlech and Beaumaris, and the king rewarded him with the manor of Mostyn, a few miles up the coast from Flint.[[cite:ha-tay-rhud,rh-tay-1277]]",
     "Gwaith meistr mwy oedd y castell carreg a ddilynodd. Dysgodd James o St George ei grefft dan ei dad, yn codi cestyll i Iarllod Safwy yn yr Alpau, a chymerodd ei enw o balas St Georges-d’Espéranche a gododd i’r Iarll Philip.[[cite:ha-tay-rhud,ha-tay-caern]] O 1278 hyd 1283 ef oedd prif saer maen Rhuddlan a’r Fflint. Wedyn, fel meistr gwaith y brenin yng Nghymru, cododd Gonwy, Caernarfon, Harlech a Biwmares, a gwobrwyodd y brenin ef â maenor Mostyn, ychydig filltiroedd i fyny’r arfordir o’r Fflint.[[cite:ha-tay-rhud,rh-tay-1277]]"),
    ("Flint was cheaper than its neighbour. Morris could find not much more than £1,200 spent in wages there, against close on £9,000 for the masons at Rhuddlan, and the justiciar of Chester kept full control of the work.[[cite:fl2-morris-flint,cw-morris-1277]] Even so, Cadw says, the castle was largely finished by 1284.[[cite:fl2-cadw-visit]]",
     "Roedd y Fflint yn rhatach na’i chymydog. Prin y gallai Morris gael mwy na £1,200 wedi’i wario ar gyflogau yno, o’i gymharu â bron £9,000 i’r seiri maen yn Rhuddlan, a chadwodd ustus Caer reolaeth lawn ar y gwaith.[[cite:fl2-morris-flint,cw-morris-1277]] Er hynny, medd Cadw, roedd y castell wedi’i orffen i raddau helaeth erbyn 1284.[[cite:fl2-cadw-visit]]"),
    ("## A castle within a castle",
     "## Castell o fewn castell"),
    ("The plan is simple and strong. The inner ward is a square of about half an acre, with a large round tower at three of its corners.[[cite:fl2-taylor-plan]] At the fourth corner, on the south-east, stands the great tower, the donjon. It is not joined to the walls at all. It stands outside them, in its own moat, reached only by a drawbridge.[[cite:fl2-cadw-visit,fl2-taylor-plan]]",
     "Mae’r cynllun yn syml ac yn gryf. Sgwâr o ryw hanner erw yw’r ward fewnol, gyda thŵr crwn mawr ar dair o’i chonglau.[[cite:fl2-taylor-plan]] Ar y bedwaredd gongl, yn y de-ddwyrain, saif y tŵr mawr, y donjon. Nid yw ynghlwm wrth y muriau o gwbl. Saif y tu allan iddynt, yn ei ffos ei hun, a dim ond pont godi’n arwain ato.[[cite:fl2-cadw-visit,fl2-taylor-plan]]"),
    ("The donjon was the strongest place of all. Writers of 1847 described it as one round tower inside another: two thick walls, with a gallery running round between them, where the garrison could fall back as a last resort. The windows were all on the upper floors, where the finest rooms probably were, and a roll of Edward I’s time shows a chapel inside it.[[cite:fl2-taylor-plan,fl2-taylor-const]] Cadw thinks it was built to be a final refuge if the rest were lost.[[cite:fl2-cadw-visit]]",
     "Y donjon oedd y lle cryfaf oll. Disgrifiodd awduron 1847 ef fel un tŵr crwn y tu mewn i un arall: dau fur trwchus, ac oriel yn rhedeg rhyngddynt, lle gallai’r garsiwn gilio yn y pen draw. Roedd y ffenestri i gyd ar y lloriau uchaf, lle’r oedd yr ystafelloedd gorau mae’n debyg, ac mae rhòl o oes Edward I yn dangos capel ynddo.[[cite:fl2-taylor-plan,fl2-taylor-const]] Cred Cadw iddo gael ei godi’n lloches olaf pe collid y gweddill.[[cite:fl2-cadw-visit]]"),
    ("Nothing quite like it was built anywhere else in Britain. Cadw calls the round donjon, set apart from the inner ward, unique in design.[[cite:g05-cadw-flint-more]] The antiquaries of 1847 put Flint beside Rhuddlan and Beaumaris as one of the regular castles of the great military builders of the thirteenth century, planned to a design rather than fitted to the ground, and they praised its fine, even stonework.[[cite:fl2-taylor-plan]]",
     "Ni chodwyd dim yn union fel hyn yn unman arall ym Mhrydain. Geilw Cadw y donjon crwn, ar wahân i’r ward fewnol, yn unigryw ei gynllun.[[cite:g05-cadw-flint-more]] Rhoddodd hynafiaethwyr 1847 y Fflint ochr yn ochr â Rhuddlan a Biwmares fel un o gestyll rheolaidd adeiladwyr milwrol mawr y drydedd ganrif ar ddeg, wedi’u cynllunio i batrwm yn hytrach na’u ffitio i’r tir, a chanmol ei waith carreg cain a gwastad.[[cite:fl2-taylor-plan]]"),
    ("The sea came right to its feet. In 1847 the high tides still washed the base of the walls on two sides, and ships could come up to the castle from Chester, which is how so much timber reached it.[[cite:fl2-taylor-plan,fl2-morris-flint]] A Frenchman who saw it in 1399 wrote that its walls were large and wide on the inside, so that a king could walk along them and watch an army coming down the shore.[[cite:fl2-creton]]",
     "Deuai’r môr at ei draed. Yn 1847 golchai’r llanw uchel waelod y muriau ar ddwy ochr o hyd, a gallai llongau ddod at y castell o Gaer, a dyna sut y cyrhaeddodd cymaint o goed.[[cite:fl2-taylor-plan,fl2-morris-flint]] Ysgrifennodd Ffrancwr a’i gwelodd yn 1399 fod ei furiau’n fawr ac yn llydan y tu mewn, fel y gallai brenin gerdded ar eu hyd a gwylio byddin yn dod i lawr y traeth.[[cite:fl2-creton]]"),
    ("## The new town",
     "## Y dref newydd"),
    ("Beside the castle Edward planted a town, as he did at Rhuddlan, Conwy and Caernarfon. On 4 February 1278 he granted Flint a market every Thursday and a fair of nine days at Pentecost.[[cite:fl2-taylor-town]] In 1280 the castle had its first constable, paid £10 a year. Taylor noted that the constable of his own day, six hundred years later, was paid the very same sum.[[cite:fl2-taylor-town]]",
     "Wrth ymyl y castell plannodd Edward dref, fel y gwnaeth yn Rhuddlan, Conwy a Chaernarfon. Ar 4 Chwefror 1278 rhoddodd farchnad bob dydd Iau i’r Fflint a ffair naw diwrnod adeg y Sulgwyn.[[cite:fl2-taylor-town]] Yn 1280 cafodd y castell ei gwnstabl cyntaf, ar £10 y flwyddyn. Nododd Taylor fod cwnstabl ei ddydd ei hun, chwe chan mlynedd wedyn, yn cael yr un swm yn union.[[cite:fl2-taylor-town]]"),
    ("The Welsh of Tegeingl remembered whose land it had been. In 1281 the men of Flint complained ‘that the King builded the Castell on their soil’. The justices had the king’s order to give them other land as good, but they received ‘neither land nor monie’.[[cite:fl2-taylor-town]] It was one of many such grievances in the four cantrefs, and the next spring they would boil over.[[cite:fl2-taylor-town,b3g-lloyd-1282]]",
     "Cofiai Cymry Tegeingl dir pwy ydoedd. Yn 1281 cwynodd gwŷr y Fflint fod y brenin wedi codi’r castell ar eu tir. Roedd gan yr ustusiaid orchymyn y brenin i roi tir arall cystal iddynt, ond ni chawsant na thir nac arian.[[cite:fl2-taylor-town]] Un o lawer o gwynion tebyg yn y pedwar cantref oedd hwn, a’r gwanwyn nesaf byddent yn berwi drosodd.[[cite:fl2-taylor-town,b3g-lloyd-1282]]"),
    ("When the war was over, Edward came back. On 8 September 1284, at Flint, he made the town a free borough and its men free burgesses, with the constable of the castle as their mayor and two bailiffs chosen every Michaelmas. Charters of the same kind for Rhuddlan and Caernarfon are dated at Flint on the same day.[[cite:fl2-taylor-town,fl2-morris-1284]] That March the castles of Flint and Rhuddlan and the new county of Flintshire had been put under the justiciar of Chester, and it was from Flint that the king set out that September on his progress through conquered Wales.[[cite:fl2-morris-1284,g05-cadw-rhuddlan-more]]",
     "Wedi i’r rhyfel ddod i ben, daeth Edward yn ôl. Ar 8 Medi 1284, yn y Fflint, gwnaeth y dref yn fwrdeistref rydd a’i gwŷr yn fwrdeisiaid rhydd, gyda chwnstabl y castell yn faer iddynt a dau feili’n cael eu dewis bob Gŵyl Fihangel. Mae siarteri o’r un math i Ruddlan a Chaernarfon wedi’u dyddio yn y Fflint yr un diwrnod.[[cite:fl2-taylor-town,fl2-morris-1284]] Y mis Mawrth hwnnw rhoddwyd castelli’r Fflint a Rhuddlan a sir newydd y Fflint dan ustus Caer, ac o’r Fflint y cychwynnodd y brenin y mis Medi hwnnw ar ei daith drwy Gymru orchfygedig.[[cite:fl2-morris-1284,g05-cadw-rhuddlan-more]]"),
    ("## Palm Sunday 1282",
     "## Sul y Blodau 1282"),
    ("The castle was barely five years old when the Welsh rose. On the eve of Palm Sunday 1282 Dafydd ap Gruffudd took Hawarden by night, and the whole of the four cantrefs rose with him.[[cite:b3g-brut-1282,b3g-lloyd-1282]] Taylor read that Dafydd and Llywelyn laid siege to Flint and Rhuddlan, the only castles the English still held, until the king’s forces came to raise the sieges.[[cite:fl2-taylor-town]] Morris, reading Edward’s own proclamation of 25 March, found that it spoke of a slaughter in the town of Flint, and that the castles held.[[cite:fl2-morris-1282b]]",
     "Prin bum mlwydd oed oedd y castell pan gododd y Cymry. Ar noswyl Sul y Blodau 1282 cipiodd Dafydd ap Gruffudd Benarlâg liw nos, a chododd y pedwar cantref i gyd gydag ef.[[cite:b3g-brut-1282,b3g-lloyd-1282]] Darllenodd Taylor i Ddafydd a Llywelyn warchae ar y Fflint a Rhuddlan, yr unig gestyll a ddaliai’r Saeson o hyd, nes i luoedd y brenin ddod i godi’r gwarchaeau.[[cite:fl2-taylor-town]] Cafodd Morris, wrth ddarllen cyhoeddiad Edward ei hun ar 25 Mawrth, ei fod yn sôn am laddfa yn nhref y Fflint, a bod y cestyll wedi dal.[[cite:fl2-morris-1282b]]"),
    ("The king himself came to Flint on 7 July 1282, and went on to Rhuddlan, where he made his headquarters for the rest of the war.[[cite:fl2-morris-1282b,fl2-taylor-town]] That autumn eight constables and a hundred longbowmen were paid for holding ‘the fortification of the Castle of Flint’.[[cite:fl2-taylor-town]] The full story of Palm Sunday and the war that followed has its own page, below.",
     "Daeth y brenin ei hun i’r Fflint ar 7 Gorffennaf 1282, ac aeth ymlaen i Ruddlan, lle gwnaeth ei bencadlys am weddill y rhyfel.[[cite:fl2-morris-1282b,fl2-taylor-town]] Yr hydref hwnnw talwyd wyth cwnstabl a chant o saethwyr bwa hir am ddal amddiffynfa Castell y Fflint.[[cite:fl2-taylor-town]] Mae gan hanes llawn Sul y Blodau a’r rhyfel a’i dilynodd ei dudalen ei hun, isod."),
    ("## Madog’s rising and the Welsh of Flint",
     "## Gwrthryfel Madog a Chymry’r Fflint"),
    ("In the autumn of 1294 Wales rose again, under Madog ap Llywelyn. Caernarfon fell, but at Flint and Rhuddlan Reginald de Grey threw extra men into the castles in time, and they held.[[cite:g19-morris-1294]]",
     "Yn hydref 1294 cododd Cymru eto, dan Fadog ap Llywelyn. Syrthiodd Caernarfon, ond yn y Fflint a Rhuddlan rhoddodd Reginald de Grey ragor o wŷr yn y cestyll mewn pryd, a daliasant.[[cite:g19-morris-1294]]"),
    ("In the century that followed, the castle belonged to the earldom of Chester, and in 1336 the young Black Prince, as earl, was ordered to take charge of Flint and Rhuddlan and furnish them with men. Taylor remarked that there was no cause for the king’s alarm about the Welsh.[[cite:g19-lewis-flint,fl2-taylor-const]] Flint’s own Welsh longbowmen served that prince: in 1346 cloth was bought to make jackets and hoods for the Welsh bowmen of Flint in his service.[[cite:gl-bowman]]",
     "Yn y ganrif a ddilynodd, perthynai’r castell i iarllaeth Caer, ac yn 1336 gorchmynnwyd y Tywysog Du ifanc, fel iarll, i gymryd gofal o’r Fflint a Rhuddlan a rhoi gwŷr ynddynt. Sylwodd Taylor nad oedd achos i ofn y brenin am y Cymry.[[cite:g19-lewis-flint,fl2-taylor-const]] Gwasanaethodd saethwyr bwa hir Cymreig y Fflint ei hun y tywysog hwnnw: yn 1346 prynwyd brethyn i wneud siacedi a chyflau i saethwyr bwa hir Cymreig y Fflint yn ei wasanaeth.[[cite:gl-bowman]]"),
    ("And for a time Welshmen kept the castle itself. In 1351 Ithel ap Cynwrig Sais was made constable of Flint castle and sheriff of the county for five years. In 1357 the Black Prince gave the same offices to Rhys ap Robert, and in 1360 to Cynwrig ap Robert, though each had to name an Englishman as his deputy inside the walls.[[cite:fl2-taylor-const]]",
     "Ac am gyfnod Cymry a gadwai’r castell ei hun. Yn 1351 gwnaed Ithel ap Cynwrig Sais yn gwnstabl castell y Fflint ac yn siryf y sir am bum mlynedd. Yn 1357 rhoddodd y Tywysog Du yr un swyddi i Rys ap Robert, ac yn 1360 i Gynwrig ap Robert, er bod rhaid i bob un enwi Sais yn ddirprwy o fewn y muriau.[[cite:fl2-taylor-const]]"),
    ("## A king taken, 1399",
     "## Dal brenin, 1399"),
    ("Flint’s most famous day came in August 1399. Richard II, back from Ireland, had shut himself up in Conwy while his cousin Henry Bolingbroke gathered an army at Chester. Promised safety, Richard rode out, was ambushed on the coast road and brought to Flint.[[cite:fl2-usk-flint,fl2-taylor-1399]] Next day Henry’s army came along the shore and surrounded the castle, even to the sea. Richard watched from the walls, then came down from the donjon to meet his cousin, and rode out of Flint a prisoner.[[cite:fl2-creton,fl2-holinshed]] The whole story, told by a Frenchman who was there, has its own page.",
     "Daeth diwrnod enwocaf y Fflint ym mis Awst 1399. Roedd Rhisiart II, yn ôl o Iwerddon, wedi cau ei hun yng Nghonwy tra casglai ei gefnder Harri Bolingbroke fyddin yng Nghaer. Wedi addo diogelwch iddo, marchogodd Rhisiart allan, cafodd ei ddal mewn cudd-ymosod ar ffordd yr arfordir a’i ddwyn i’r Fflint.[[cite:fl2-usk-flint,fl2-taylor-1399]] Drannoeth daeth byddin Harri ar hyd y traeth ac amgylchynu’r castell, hyd at y môr. Gwyliodd Rhisiart o’r muriau, yna daeth i lawr o’r donjon i gyfarfod ei gefnder, a marchogaeth allan o’r Fflint yn garcharor.[[cite:fl2-creton,fl2-holinshed]] Mae gan yr hanes cyfan, fel yr adroddodd Ffrancwr a oedd yno, ei dudalen ei hun."),
    ("Welsh tradition holds that Owain Glyndŵr, who had served the king, was with Richard that day. A year later Owain was proclaimed Prince of Wales, and within a week his men had struck at Flint and the other English towns of the north-east.[[cite:fl2-holinshed,fl2-bradley-1399,g31-ogs-1400]] Samuel Lewis writes that the Welsh of the borough joined their countrymen and made many attempts on the castle, and that when the rising was over, Prince Henry won a free pardon for every burgess of Flint who had followed Owain.[[cite:t3a-lewis-flint]]",
     "Yn ôl traddodiad Cymreig roedd Owain Glyndŵr, a fu’n gwasanaethu’r brenin, gyda Rhisiart y diwrnod hwnnw. Flwyddyn yn ddiweddarach cyhoeddwyd Owain yn Dywysog Cymru, ac o fewn wythnos roedd ei wŷr wedi taro’r Fflint a threfi Seisnig eraill y gogledd-ddwyrain.[[cite:fl2-holinshed,fl2-bradley-1399,g31-ogs-1400]] Mae Samuel Lewis yn adrodd i Gymry’r fwrdeistref ymuno â’u cydwladwyr ac ymosod droeon ar y castell, ac wedi i’r gwrthryfel ddod i ben, i’r Tywysog Harri ennill pardwn llawn i bob bwrdais o’r Fflint a ddilynodd Owain.[[cite:t3a-lewis-flint]]"),
    ("## The Civil War",
     "## Y Rhyfel Cartref"),
    ("Three hundred years later the old castle went to war once more. When the Civil War began in 1642, the gentry and freeholders of Flintshire sent King Charles a petition of loyalty. Sir Roger Mostyn of Mostyn raised 1,500 men for the king, it was said in twelve hours, and kept them at his own cost. He was made governor of Flint Castle, and repaired it and garrisoned it at his own expense. A paper of the time calls it ‘ye King’s own Castle’.[[cite:fl2-taylor-civil,t3a-lewis-flint]]",
     "Dri chan mlynedd wedyn aeth yr hen gastell i ryfel unwaith eto. Pan ddechreuodd y Rhyfel Cartref yn 1642, anfonodd bonedd a rhydd-ddeiliaid Sir y Fflint ddeiseb o deyrngarwch at y Brenin Siarl. Cododd Syr Roger Mostyn o Fostyn 1,500 o wŷr dros y brenin, mewn deuddeg awr meddid, a’u cynnal ar ei gost ei hun. Fe’i gwnaed yn llywodraethwr Castell y Fflint, a’i drwsio a rhoi garsiwn ynddo ar ei draul ei hun. Geilw papur o’r cyfnod ef yn ‘ye King’s own Castle’.[[cite:fl2-taylor-civil,t3a-lewis-flint]]"),
    ("In November 1643 the Parliament’s commanders, Sir Thomas Myddelton and Sir William Brereton, crossed the Dee. Hawarden fell without a blow, and Flint, J. R. Phillips writes, could not hold out long. But a few days later the king’s soldiers home from Ireland landed at Mostyn, some 2,500 of them, and the Parliament men drew back at once from Mostyn, Flint and Holywell to Wrexham.[[cite:fl2-phillips-1643]] Bulstrode Whitelocke, Mostyn’s uncle, remembered a siege in 1643 in which the governor held Flint until every scrap of food, even the horses, was gone, and then gave it up on honourable terms.[[cite:fl2-taylor-civil,t3a-lewis-flint]]",
     "Yn Nhachwedd 1643 croesodd cadlywyddion y Senedd, Syr Thomas Myddelton a Syr William Brereton, afon Dyfrdwy. Syrthiodd Penarlâg heb ergyd, ac ni allai’r Fflint, medd J. R. Phillips, ddal yn hir. Ond ychydig ddyddiau wedyn glaniodd milwyr y brenin, yn ôl o Iwerddon, ym Mostyn, rhyw 2,500 ohonynt, a chiliodd gwŷr y Senedd ar unwaith o Fostyn, y Fflint a Threffynnon i Wrecsam.[[cite:fl2-phillips-1643]] Cofiai Bulstrode Whitelocke, ewythr Mostyn, warchae yn 1643 pan ddaliodd y llywodraethwr y Fflint nes i bob tamaid o fwyd, hyd yn oed y ceffylau, ddarfod, ac yna ei ildio ar delerau anrhydeddus.[[cite:fl2-taylor-civil,t3a-lewis-flint]]"),
    ("The castle changed hands again. In September 1645 the king’s men under Sir William Vaughan won it back, and that November the garrison of Beeston Castle, which had surrendered after a gallant defence, marched into Flint with the honours of war.[[cite:fl2-taylor-civil]] When Chester fell in 1646, Flint was one of the last royal castles in the north. Major-General Mytton’s officers wrote that they had closely besieged Holt, Denbigh, Caernarfon and Flint, ‘all places of exceeding great strength’, and that they hoped to starve them out, not storm them.[[cite:fl2-phillips-1646]]",
     "Newidiodd y castell ddwylo eto. Ym Medi 1645 enillodd gwŷr y brenin dan Syr William Vaughan ef yn ôl, a’r mis Tachwedd hwnnw gorymdeithiodd garsiwn Castell Beeston, a oedd wedi ildio wedi amddiffyniad dewr, i mewn i’r Fflint gydag anrhydeddau rhyfel.[[cite:fl2-taylor-civil]] Pan syrthiodd Caer yn 1646, roedd y Fflint yn un o’r cestyll brenhinol olaf yn y gogledd. Ysgrifennodd swyddogion yr Uwchfrigadydd Mytton eu bod wedi gwarchae’n dynn ar Holt, Dinbych, Caernarfon a’r Fflint, ‘all places of exceeding great strength’, a’u bod yn gobeithio eu newynu, nid eu cymryd drwy ymosod.[[cite:fl2-phillips-1646]]"),
    ("Two days after the siege was laid, 46 of the garrison’s horsemen broke out by night. Some went over to the Parliament at Hawarden, some to Chester, and the Welshmen among them simply went home.[[cite:fl2-phillips-1646]] Phillips read that on 23 May the garrison took down its flag of defiance. Whitelocke’s record has the castle still holding out in the summer: on 3 August it ‘seemed tractable to come to a Treaty’, and on 29 August news reached London that Flint had surrendered to Mytton.[[cite:fl2-phillips-1646,fl2-taylor-civil]] Taylor searched the parish register and found no unusual number of burials during the siege.[[cite:fl2-taylor-civil]]",
     "Ddeuddydd wedi dechrau’r gwarchae, torrodd 46 o farchogion y garsiwn allan liw nos. Aeth rhai drosodd at y Senedd ym Mhenarlâg, rhai i Gaer, ac aeth y Cymry yn eu plith adref.[[cite:fl2-phillips-1646]] Darllenodd Phillips i’r garsiwn dynnu baner yr her i lawr ar 23 Mai. Yng nghofnod Whitelocke mae’r castell yn dal allan o hyd yn yr haf: ar 3 Awst roedd fel petai’n barod i drafod, ac ar 29 Awst cyrhaeddodd y newydd Lundain fod y Fflint wedi ildio i Mytton.[[cite:fl2-phillips-1646,fl2-taylor-civil]] Chwiliodd Taylor gofrestr y plwyf ac ni chafodd nifer anarferol o gladdedigaethau adeg y gwarchae.[[cite:fl2-taylor-civil]]"),
    ("On 22 December 1646 Parliament voted that Holt, Flint, Hawarden, Rhuddlan and Ruthin castles should be slighted, and at Flint it was done thoroughly.[[cite:fl2-taylor-civil,t3a-lewis-flint]] When John Taylor, the water-poet, came by in 1652, he found the castle almost buried in its own ruins and the town so empty that it had not even an alehouse. For many years after, the people of Flint took stone from the ruins to build their houses.[[cite:fl2-taylor-civil]]",
     "Ar 22 Rhagfyr 1646 pleidleisiodd y Senedd i ddatgymalu cestyll Holt, y Fflint, Penarlâg, Rhuddlan a Rhuthun, ac yn y Fflint gwnaed hynny’n drwyadl.[[cite:fl2-taylor-civil,t3a-lewis-flint]] Pan ddaeth John Taylor, y bardd dŵr, heibio yn 1652, cafodd y castell bron wedi’i gladdu yn ei adfeilion ei hun a’r dref mor wag fel nad oedd ynddi hyd yn oed dafarn. Am flynyddoedd lawer wedyn cymerai pobl y Fflint gerrig o’r adfeilion i godi eu tai.[[cite:fl2-taylor-civil]]"),
    ("## The ruin and its keepers",
     "## Yr adfail a’i geidwaid"),
    ("The ruins kept their old dignity. Flint still had a constable of the castle, and in 1883 he was paid the same £10 a year as the first constable of 1280.[[cite:fl2-taylor-town]] In 1847 the antiquaries found the corner stones carried off, the sea eating at two towers and the curtain between the east tower and the donjon gone, and they asked for the ruin to be saved stone by stone, as had been done at Caernarfon.[[cite:fl2-taylor-plan]]",
     "Cadwodd yr adfeilion eu hen urddas. Roedd gan y Fflint gwnstabl y castell o hyd, ac yn 1883 câi’r un £10 y flwyddyn â chwnstabl cyntaf 1280.[[cite:fl2-taylor-town]] Yn 1847 cafodd yr hynafiaethwyr y conglfeini wedi’u cario ymaith, y môr yn bwyta i mewn i ddau dŵr a’r llenfur rhwng y tŵr dwyreiniol a’r donjon wedi mynd, a gofynasant am achub yr adfail garreg wrth garreg, fel a wnaed yng Nghaernarfon.[[cite:fl2-taylor-plan]]"),
    ("Slowly the ruin was cared for. The county built a strong stone wall round its open sides, sand banks gathered against its foundations, and the constable put up a small cottage inside the walls for a keeper and his wife, who looked after the grounds.[[cite:fl2-taylor-plan]] Today the castle is cared for by Cadw, and anyone may walk into it.[[cite:fl2-cadw-visit]]",
     "Yn araf cafodd yr adfail ofal. Cododd y sir fur carreg cryf o gwmpas ei ochrau agored, casglodd banciau tywod yn erbyn ei sylfeini, a chododd y cwnstabl fwthyn bach o fewn y muriau i geidwad a’i wraig, a ofalai am y tir.[[cite:fl2-taylor-plan]] Heddiw Cadw sy’n gofalu am y castell, a gall unrhyw un gerdded i mewn iddo.[[cite:fl2-cadw-visit]]"),
    ("## Visiting Flint Castle",
     "## Ymweld â Chastell y Fflint"),
    ("The castle stands on the shore below the town centre of Flint, postcode CH6 5PH, with public car parks signposted in the town. Entry is free, and it is open from 10am to 4pm all year, though it closes over Christmas and on New Year’s Day. Dogs on short leads are welcome on the ground floor levels.[[cite:fl2-cadw-visit]]",
     "Saif y castell ar y lan islaw canol tref y Fflint, cod post CH6 5PH, gydag arwyddion at feysydd parcio cyhoeddus yn y dref. Mae mynediad am ddim, ac mae ar agor o 10am hyd 4pm drwy’r flwyddyn, er ei fod ar gau dros y Nadolig ac ar Ddydd Calan. Mae croeso i gŵn ar dennyn byr ar y lloriau isaf.[[cite:fl2-cadw-visit]]"),
    ("Stand inside the great tower and look out over the estuary. On a clear day the Wirral lies across the water, and it is easy to picture Richard II on these walls, watching his cousin’s army come along the sands from Chester.[[cite:fl2-creton,fl2-taylor-plan]] And remember the 720 diggers who came with their spades on the first Sunday of the work, in July 1277, to cut the ditches that still ring the castle.[[cite:fl2-taylor-roll]]",
     "Safwch y tu mewn i’r tŵr mawr ac edrych allan dros yr aber. Ar ddiwrnod clir mae Cilgwri ar draws y dŵr, ac mae’n hawdd dychmygu Rhisiart II ar y muriau hyn, yn gwylio byddin ei gefnder yn dod ar hyd y tywod o Gaer.[[cite:fl2-creton,fl2-taylor-plan]] A chofiwch y 720 o ffoswyr a ddaeth â’u rhawiau ar Sul cyntaf y gwaith, yng Ngorffennaf 1277, i dorri’r ffosydd sy’n dal i amgylchynu’r castell.[[cite:fl2-taylor-roll]]"),
    ("## More on Flint",
     "## Rhagor am y Fflint"),
    ("-> battle-hawarden.html | Palm Sunday 1282: Hawarden, Flint and Rhuddlan",
     "-> battle-hawarden.html | Sul y Blodau 1282: Penarlâg, y Fflint a Rhuddlan"),
    ("-> event-richard-ii-at-flint.html | Richard II at Flint, 1399, and Owain Glyndŵr",
     "-> event-richard-ii-at-flint.html | Rhisiart II yn y Fflint, 1399, ac Owain Glyndŵr"),
    ("-> town-flint.html | The town of Flint",
     "-> town-flint.html | Tref y Fflint"),
    ("-> place-rhuddlan.html | Rhuddlan Castle, Flint’s neighbour",
     "-> place-rhuddlan.html | Castell Rhuddlan, cymydog y Fflint"),
    ("-> person-james-of-st-george.html | Master James of St George",
     "-> person-james-of-st-george.html | Meistr James o St George"),
    ("-> event-edwards-ring-of-iron.html | Edward’s ring of iron",
     "-> event-edwards-ring-of-iron.html | Cylch haearn Edward"),
    ("-> event-glyndwrs-rising.html | Owain Glyndŵr’s rising",
     "-> event-glyndwrs-rising.html | Gwrthryfel Owain Glyndŵr"),
]

LONG["flint-castle"] = dict(en=[a for a, b in _P], cy=[b for a, b in _P])
