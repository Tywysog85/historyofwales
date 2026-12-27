"""Castell Rhuddlan: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with more
pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "rhuddlan" (places2.py),
so the page is place-rhuddlan.html. The town has its own page, town-rhuddlan.html, linked below and left alone.

The set: this page; the battle of Morfa Rhuddlan, AD 796 (battle-morfa-rhuddlan.html), the siege of 1167
(battle-the-siege-of-rhuddlan.html) and Harold's war on Gruffudd ap Llywelyn, 1063, which began with the raid on his
court at Rhuddlan (battle-harolds-war-on-gruffudd-ap-llywelyn.html), all in src/battle_long_castle_rhuddlan.py; and the
Statute of Rhuddlan, 1284 (event-statute-of-rhuddlan.html, src/event_long_castle_rhuddlan.py). This page replaces
LONG["rhuddlan"] in place_long_glyndwr.py and GROW["rhuddlan"] in place_grow_glyndwr.py (their sources stay there).

The new sources for the whole set (prefix rh-) are kept here. Each was opened and read on 23 November 2026: A. J.
Taylor's official handbook Rhuddlan Castle (HMSO, 2nd edition 1956, 1975 impression; the pages for 1284 to 1646 are
missing from the scan, so that stretch rests on other books), Pennant's Tours in Wales (Rhys's edition, 1883), Gerald of
Wales's Itinerary and Description (Colt Hoare's translation, Everyman, 1908), Edward Jones's Musical and Poetical
Relicks of the Welsh Bards (1794), Ieuan Glan Geirionydd's ballad Cyflafan Morfa Rhuddlan (Cardiff University's Welsh
ballads), Bradley's Owen Glyndwr (1901), Bowen's Statutes of Wales (1908) and Lloyd's History of Wales, vol. II (1911).
Left out for want of a source that could be opened: the exact day of the Civil War surrender (Pennant gives July 1646),
and any detail of the 1400 attack beyond the Owain Glyndŵr Society's timeline and Cadw.
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


# ---------------------------------------------------------------- Taylor's official handbook
_TAY = ("Taylor, Rhuddlan Castle", "Taylor, Castell Rhuddlan")
_TAY_BY = ("A. J. Taylor, official handbook (HMSO, 2nd edition 1956)", "A. J. Taylor, llawlyfr swyddogol (HMSO, ail argraffiad 1956)")
_TAY_URL = _AO + "rhuddlan-castle-clwyd-castell-rhuddlan."


def _tay(key, page, note_en, note_cy):
    _s(key, _TAY[0] + ", " + page, _TAY[1] + ", " + page, "Rhuddlan Castle (official handbook), " + page,
       _TAY_BY[0], _TAY_BY[1], note_en, note_cy, _TAY_URL)


_tay("rh-tay-early", "p. 3",
     "Rhuddlan first appears in the record in the last years of the eighth century, when the Clwyd and its marshes barred "
     "the coast road into the mountains of the north; the settlement probably grew from the lowest fording-place on the "
     "river, from which a track led across the marsh. In 796, the year of Offa’s death, the English won a battle at "
     "Rhuddlan, fighting beyond the new frontier of the dyke, and in time held Englefield (Tegeingl); Offa’s successor "
     "Cenwulf died at Basingwerk in 821; the Welsh place-names west of the dyke show that Rhuddlan was never firmly "
     "held by the English. In 1063 it was a royal seat of Gruffudd ap Llywelyn, the base from which he raided English "
     "lands as far as Oswestry and Wrexham, and that year Earl Harold drove him from it and burned his palace.",
     "Mae Rhuddlan yn ymddangos gyntaf yn y cofnod ym mlynyddoedd olaf yr wythfed ganrif, pan oedd afon Clwyd a’i "
     "morfeydd yn cau ffordd yr arfordir i fynyddoedd y gogledd; tyfodd y gymuned yn ôl pob tebyg o ryd isaf yr afon, "
     "ac o’r rhyd honno arweiniai llwybr dros y morfa. Yn 796, blwyddyn marw Offa, enillodd y Saeson frwydr yn "
     "Rhuddlan, gan ymladd y tu hwnt i ffin newydd y clawdd, a daethant i ddal Tegeingl; bu farw Cenwulf, olynydd "
     "Offa, ym Masing yn 821; dengys yr enwau lleoedd Cymraeg i’r gorllewin o’r clawdd na ddaliwyd Rhuddlan yn gadarn "
     "gan y Saeson. Yn 1063 roedd yn sedd frenhinol i Ruffudd ap Llywelyn, y man y cyrchai ohono i diroedd y Saeson "
     "hyd Groesoswallt a Wrecsam, a’r flwyddyn honno gyrrodd yr Iarll Harold ef oddi yno a llosgi ei lys.")
_tay("rh-tay-norman", "pp. 3–4, 15",
     "At William the Conqueror’s command a motte-and-bailey castle was raised at Rhuddlan in 1073 by Robert of Rhuddlan, "
     "kinsman and deputy of Earl Hugh of Chester; his mound, by tradition on the site of Gruffudd ap Llywelyn’s palace, "
     "still rises south of the later castle, about sixty feet above the Clwyd, and once carried a wooden tower. In 1086 "
     "Domesday Book records a small borough beside it whose eighteen burgesses had a church and a mint and the customs "
     "of Hereford; silver coins struck at Rhuddlan from William I to Henry III are in the national collections. Castle "
     "and town changed hands many times in the twelfth and thirteenth centuries; as late as 1241–42 the defences were "
     "still partly of timber, and a wooden chapel was ordered for the castle.",
     "Ar orchymyn Gwilym Goncwerwr codwyd castell mwnt a beili yn Rhuddlan yn 1073 gan Robert o Ruddlan, perthynas a "
     "dirprwy i’r Iarll Hugh o Gaer; saif ei fwnt, yn ôl traddodiad ar safle llys Gruffudd ap Llywelyn, o hyd i’r de o’r "
     "castell diweddarach, tua thrigain troedfedd uwchlaw afon Clwyd, a bu tŵr pren arno unwaith. Yn 1086 cofnoda Llyfr "
     "Domesday fwrdeistref fechan wrth ei ochr, a chan ei deunaw bwrdais roedd eglwys a bathdy ac arferion Henffordd; "
     "mae darnau arian a fathwyd yn Rhuddlan o Wilym I hyd Harri III yn y casgliadau cenedlaethol. Newidiodd castell a "
     "thref ddwylo lawer gwaith yn y ddeuddegfed a’r drydedd ganrif ar ddeg; mor ddiweddar â 1241–42 roedd yr "
     "amddiffynfeydd yn rhannol o bren o hyd, a gorchmynnwyd capel pren i’r castell.")
_tay("rh-tay-1277", "pp. 5–7",
     "Edward I reached Chester on 16 July 1277, went forward to Flint on 22 July and moved his headquarters to Rhuddlan "
     "on or about 22 August, with the twenty-five ships of the Cinque Ports in support; the war ended with Llywelyn’s "
     "submission to the king at Rhuddlan in November. Payments for an entirely new castle, a little north-west of "
     "Robert’s motte, run from 14 September 1277 without pause to March 1282. James of St George, who had learned his "
     "trade under his father building castles for the Counts of Savoy, was chief master mason at Rhuddlan and Flint "
     "from 1278 to 1283, later Master of the King’s Works in Wales. Ditchers came from Yorkshire, Lincolnshire, "
     "Lancashire, Warwickshire and Leicestershire, at least one gang of them pressed men; masons and carpenters from "
     "Lincoln, Nottingham, Gloucester, Oxford, Shropshire, Stafford, Leicester and Warwick. The king and queen spent a "
     "week at Rhuddlan in 1278; by 1280 the towers were taking their lead roofs; in 1281 the King’s Hall was roofed with "
     "shingles; work stopped in mid-March 1282, at the time of the Welsh attack, and repairs followed in 1285. Between "
     "1283 and 1286 large sums went on apartments and a chapel for the queen, and there was a workshop for her "
     "goldsmith; Adam the tailor was paid 64s for red silk for pennons and royal standards.",
     "Cyrhaeddodd Edward I Gaer ar 16 Gorffennaf 1277, aeth ymlaen i’r Fflint ar 22 Gorffennaf a symud ei bencadlys i "
     "Ruddlan tua 22 Awst, gyda phump ar hugain o longau’r Pum Porthladd yn gefn iddo; daeth y rhyfel i ben pan "
     "ymostyngodd Llywelyn i’r brenin yn Rhuddlan ym mis Tachwedd. Mae’r taliadau am gastell newydd sbon, ychydig i’r "
     "gogledd-orllewin o fwnt Robert, yn rhedeg o 14 Medi 1277 yn ddi-dor hyd fis Mawrth 1282. Roedd James o St George, "
     "a ddysgodd ei grefft dan ei dad yn codi cestyll i Iarllod Savoy, yn brif saer maen yn Rhuddlan a’r Fflint o 1278 "
     "hyd 1283, ac wedyn yn Feistr Gweithfeydd y Brenin yng Nghymru. Daeth cloddwyr o Swydd Efrog, Swydd Lincoln, "
     "Swydd Gaerhirfryn, Swydd Warwick a Swydd Gaerlŷr, ac o leiaf un fintai ohonynt dan orfod; seiri maen a seiri coed "
     "o Lincoln, Nottingham, Caerloyw, Rhydychen, Swydd Amwythig, Stafford, Caerlŷr a Warwick. Treuliodd y brenin a’r "
     "frenhines wythnos yn Rhuddlan yn 1278; erbyn 1280 roedd toeau plwm ar y tyrau; yn 1281 toid Neuadd y Brenin ag "
     "estyll; peidiodd y gwaith ganol Mawrth 1282, adeg ymosodiad y Cymry, a bu atgyweirio yn 1285. Rhwng 1283 a 1286 "
     "gwariwyd symiau mawr ar ystafelloedd a chapel i’r frenhines, ac roedd gweithdy i’w gof aur; talwyd 64 swllt i "
     "Adda’r teiliwr am sidan coch i wneud penwnau a baneri brenhinol.")
_tay("rh-tay-town", "pp. 7–8",
     "Beside the castle Edward founded a new chartered borough with burgages let at low rents to English settlers; High "
     "Street, Church Street, Castle Street, Parliament Street and Gwindy Street still follow the lines laid down in "
     "1278. The town was defended on three sides by a bank and ditch with a timber palisade, and the river cliff on the "
     "fourth; neither Rhuddlan nor Flint ever had a stone town wall. A charter of November 1278 gave the burgesses the "
     "privileges of the old borough; by 1282 there were barriers at the town entrances and on the bridge that could be "
     "locked at night, and in December 1282 ships went from Rhuddlan to Chester for timber ‘to enclose his town of "
     "Rhuddlan’.",
     "Wrth ochr y castell sefydlodd Edward fwrdeistref siartr newydd, a’i lleiniau ar osod am rent isel i ymsefydlwyr o "
     "Loegr; mae Stryd Fawr, Stryd yr Eglwys, Stryd y Castell, Stryd y Senedd a Stryd y Gwindy yn dilyn y llinellau a "
     "osodwyd yn 1278 o hyd. Amddiffynnid y dref ar dair ochr gan glawdd a ffos â phalis pren, a chan glogwyn yr afon ar "
     "y bedwaredd; ni chafodd Rhuddlan na’r Fflint erioed fur tref o garreg. Rhoddodd siarter Tachwedd 1278 freintiau’r "
     "hen fwrdeistref i’r bwrdeisiaid; erbyn 1282 roedd rhwystrau wrth fynedfeydd y dref ac ar y bont y gellid eu cloi "
     "liw nos, ac ym mis Rhagfyr 1282 aeth llongau o Ruddlan i Gaer am goed ‘i amgáu ei dref yn Rhuddlan’.")
_tay("rh-tay-river", "pp. 9–10",
     "To give a deep-water channel from the sea to the castle, over two miles, the Clwyd was diverted and canalised, "
     "which is why it now runs almost straight to the sea; the accounts run from November 1277 to November 1280 and call "
     "it ‘the great dyke leading from the sea to the castle’; its cost, £755 5s 3d, was all in ditchers’ wages, an "
     "average of some seventy-seven men working six days a week for three years. In the war of 1282 Rhuddlan took the "
     "place of Chester as the chief base by land and sea. Gruffudd ap Llywelyn’s ships had anchored in the river at "
     "Rhuddlan in 1063. The bridge was of timber in the thirteenth century, rebuilt in stone in 1358 and remodelled in "
     "1595; the town quay below it served coastal shipping until the nineteenth century.",
     "Er mwyn cael sianel ddofn o’r môr at y castell, dros ddwy filltir, gwyrwyd afon Clwyd a’i chamlesu, a dyna pam mae "
     "hi bron yn syth i’r môr heddiw; mae’r cyfrifon yn rhedeg o Dachwedd 1277 hyd Dachwedd 1280 ac yn ei galw ‘y ffos "
     "fawr sy’n arwain o’r môr at y castell’; aeth y gost, £755 5s 3c, i gyd ar gyflogau’r cloddwyr, tua saith deg saith "
     "o ddynion ar gyfartaledd yn gweithio chwe diwrnod yr wythnos am dair blynedd. Yn rhyfel 1282 cymerodd Rhuddlan le "
     "Caer fel y brif ganolfan ar dir a môr. Roedd llongau Gruffudd ap Llywelyn wedi angori yn yr afon yn Rhuddlan yn "
     "1063. Pont bren oedd hi yn y drydedd ganrif ar ddeg; fe’i hailgodwyd mewn carreg yn 1358 a’i hailwampio yn 1595; "
     "bu cei’r dref islaw iddi’n gwasanaethu llongau’r glannau hyd y bedwaredd ganrif ar bymtheg.")
_tay("rh-tay-cost", "p. 10",
     "The surviving accounts show that the whole of the works at Rhuddlan from September 1277 to August 1282, castle, "
     "town defences, bridge and river dyke, cost £9,613 2s 8½d, of which £6,940 went in wages. In 1281 Edward asked Rome "
     "to move the see of St Asaph to his new borough, offering a site and 1,000 marks towards a new cathedral, but the "
     "plan came to nothing.",
     "Dengys y cyfrifon sydd wedi goroesi i holl waith Rhuddlan o Fedi 1277 hyd Awst 1282, castell, amddiffynfeydd y "
     "dref, pont a ffos yr afon, gostio £9,613 2s 8½c, ac aeth £6,940 o hynny ar gyflogau. Yn 1281 gofynnodd Edward i "
     "Rufain symud esgobaeth Llanelwy i’w fwrdeistref newydd, gan gynnig safle a mil o farciau at eglwys gadeiriol "
     "newydd, ond ni ddaeth dim o’r cynllun.")
_tay("rh-tay-friary", "p. 11",
     "The Dominican friary of Rhuddlan was founded in or before 1258 within the old town; in August 1277 Edward gave the "
     "friars 50s to glaze the windows of their church near the altar of the Virgin, and £10 besides; a fragment of the "
     "south cloister range survives in the farm buildings of Plas-newydd.",
     "Sefydlwyd brodordy’r Dominiciaid yn Rhuddlan yn 1258 neu cyn hynny, o fewn yr hen dref; ym mis Awst 1277 rhoddodd "
     "Edward 50 swllt i’r brodyr i wydro ffenestri eu heglwys ger allor y Forwyn, a £10 yn ychwaneg; mae darn o res "
     "ddeheuol y clwystwr wedi goroesi yn adeiladau fferm Plas-newydd.")
_tay("rh-tay-plan", "pp. 16–24",
     "The castle is concentric: an inner ward ringed by an outer ward whose low wall let the bowmen on the inner "
     "wall-tops shoot over it, the whole within a wide moat revetted in stone, its lower end open to the river as a "
     "dock, pierced by some fifty arrow slits. There were four gates, the Town Gate, the Friary Gate (blocked in "
     "1300–02), the River Gate and the Dock Gate, where a ship could berth at high tide beside Gillot’s Tower, perhaps "
     "named after the mason Gillot de Chalons. The inner ward is a square set diagonally, with twin-towered "
     "gatehouses at the east and west angles and single towers at the north and south; its curtains are nine feet "
     "thick, and ‘symmetry and uniformity are the keynotes of the whole design … in a degree not seen in military "
     "fortifications in these islands since Roman times’. Inside stood the King’s Hall and Chamber, the Queen’s Hall "
     "and Chamber, kitchens and chapel, all timber-framed with shingled roofs, and a well some fifty feet deep; in the "
     "outer ward were the granary, stables, forge, treasury and the queen’s goldsmith’s workshop, and the ‘engines’, "
     "whose round stones were brought from Gwespyr in 1303.",
     "Castell consentrig yw: ward fewnol o fewn ward allanol, a mur isel honno’n gadael i’r saethwyr ar furiau’r ward "
     "fewnol saethu drosto, y cyfan o fewn ffos lydan â wyneb carreg, a’i phen isaf yn agored i’r afon yn ddoc, gyda "
     "rhyw hanner cant o saethdyllau. Roedd pedwar porth, Porth y Dref, Porth y Brodordy (a gaewyd yn 1300–02), Porth "
     "yr Afon a Phorth y Doc, lle gallai llong angori ar benllanw wrth Dŵr Gillot, a enwyd efallai ar ôl y saer maen "
     "Gillot de Chalons. Sgwâr wedi’i osod ar ei ogwydd yw’r ward fewnol, â phorthdai deudwr wrth y corneli dwyreiniol "
     "a gorllewinol a thyrau unigol i’r gogledd a’r de; mae ei llenfuriau’n naw troedfedd o drwch, a ‘chymesuredd ac "
     "unffurfiaeth yw nodau’r cynllun cyfan … i raddau na welwyd mewn amddiffynfeydd yn yr ynysoedd hyn ers oes y "
     "Rhufeiniaid’. Y tu mewn safai Neuadd ac Ystafell y Brenin, Neuadd ac Ystafell y Frenhines, ceginau a chapel, oll "
     "o ffrâm bren â thoeau estyll, a ffynnon tua hanner can troedfedd o ddyfnder; yn y ward allanol roedd yr ysgubor "
     "ŷd, y stablau, yr efail, y trysordy a gweithdy gof aur y frenhines, a’r ‘peiriannau’ y daethpwyd â’u meini crwn "
     "o’r Gwesbyr yn 1303.")
_tay("rh-tay-stone", "p. 25",
     "The lower courses of the inner ward are faced with large blocks of dark purple sandstone from Pont-yr-allt-goch, "
     "two miles from St Asaph, bought in 1277–78 from Richard, a canon of St Asaph; the same stone is in the nave of St "
     "Asaph Cathedral. A lighter red Cheshire sandstone frames the windows, yellow sandstone from near Flint is used "
     "higher up, and grey limestone, perhaps from Dyserth or Vaynol, for the curtains and the moat.",
     "Mae cyrsiau isaf y ward fewnol wedi’u hwynebu â blociau mawr o dywodfaen porffor tywyll o Bont-yr-allt-goch, ddwy "
     "filltir o Lanelwy, a brynwyd yn 1277–78 gan Richard, canon yn Llanelwy; mae’r un garreg yng nghorff Eglwys "
     "Gadeiriol Llanelwy. Mae tywodfaen coch golau o Swydd Gaer o gwmpas y ffenestri, tywodfaen melyn o gyffiniau’r "
     "Fflint yn uwch i fyny, a chalchfaen llwyd, o Ddyserth neu’r Faenol efallai, i’r llenfuriau a’r ffos.")
_tay("rh-tay-later", "pp. 14, 26",
     "After the Civil War the House of Commons voted that the castle, with others in Flintshire, be made untenable, and "
     "in May 1648 Roger Hanmer, High Sheriff, was charged with ‘the care of the demolishment’; its ruin dates from then, "
     "and John Taylor the Water Poet found it in 1652 a ‘wind and war-shaken castle’. The summary of dates gives 1646 for "
     "its surrender to the forces of Parliament. In 1944 Admiral Rowley-Conwy, whose family went back to Henry de Conwy, "
     "constable early in the fifteenth century, placed the ruins and Twthill in the guardianship of the Ministry of "
     "Works; conservation began in 1947, the moats were cleared and the courts brought back to their old levels.",
     "Wedi’r Rhyfel Cartref pleidleisiodd Tŷ’r Cyffredin i wneud y castell, gydag eraill yn Sir y Fflint, yn ddiwerth i "
     "filwyr, ac ym mis Mai 1648 rhoddwyd ‘gofal y dymchwel’ i Roger Hanmer, Uchel Siryf; o hynny y daw’r adfail, a "
     "chafodd John Taylor, y Bardd Dŵr, ef yn 1652 yn ‘gastell wedi’i ysgwyd gan wynt a rhyfel’. Mae’r rhestr dyddiadau "
     "yn rhoi 1646 am ei ildio i luoedd y Senedd. Yn 1944 rhoddodd y Llyngesydd Rowley-Conwy, yr âi ei deulu’n ôl at "
     "Henry de Conwy, cwnstabl ar ddechrau’r bymthegfed ganrif, yr adfeilion a Thwtil yng ngwarchodaeth y Weinyddiaeth "
     "Gwaith; dechreuodd y gwaith cadw yn 1947, cliriwyd y ffosydd a dod â’r cyrtiau’n ôl i’w hen lefelau.")

# ---------------------------------------------------------------- Pennant
_PEN_URL = _AO + "toursinwales02penn"
_s("rh-pen-battle", "Pennant, Tours, ii. 116", "Pennant, Tours, ii. 116",
   "Tours in Wales, vol. II (ed. John Rhys, 1883), p. 116", "Thomas Pennant", "Thomas Pennant",
   "Rhuddlan stands high on the red, clayey banks of the Clwyd, above Morfa Rhuddlan, ‘a marsh celebrated for the battle "
   "in 795, between the Saxons and Welsh: our monarch Caradoc fell in the conflict’; Welsh tradition said Offa was slain "
   "there, though the Saxon chronicle puts his death the year before; ‘The fine plaintive Welsh tune, so well known by "
   "the name of Morfa-Rhuddlan, is supposed to have been composed on this occasion: for victories are not the only "
   "subjects for the harp’, and he likens it to David’s lament for the slain on Gilboa, ‘How are the mighty fallen’.",
   "Saif Rhuddlan yn uchel ar lannau cochion cleiog afon Clwyd, uwchlaw Morfa Rhuddlan, ‘morfa sy’n enwog am y frwydr "
   "yn 795 rhwng y Saeson a’r Cymry: syrthiodd ein brenin Caradog yn yr ymladd’; dywedai traddodiad Cymru i Offa gael "
   "ei ladd yno, er bod y cronicl Saesneg yn rhoi ei farw y flwyddyn cynt; ‘tybir mai ar yr achlysur hwn y cyfansoddwyd "
   "yr alaw Gymreig gwynfannus, mor adnabyddus dan yr enw Morfa Rhuddlan: oherwydd nid buddugoliaethau yn unig yw "
   "testunau’r delyn’, ac mae’n ei chymharu â galarnad Dafydd am y lladdedigion ar Gilboa, ‘Pa fodd y cwympodd y "
   "cedyrn’.", _PEN_URL)
_s("rh-pen-castle", "Pennant, Tours, ii. 116–121", "Pennant, Tours, ii. 116–121",
   "Tours in Wales, vol. II (ed. John Rhys, 1883), pp. 116–121", "Thomas Pennant", "Thomas Pennant",
   "The castle, square with a double round tower at two opposite corners and single ones at the others, the ditch "
   "faced with stone; on the river slope a tower called Twr-y-Silod, and in the castle one called Twr-y-Brenhin, the "
   "King’s Tower. Tut-Hill, the great mount a furlong south, ‘is said to have been built by Llewelyn ap Sitsyllt, who "
   "reigned from the year 1015 to 1020’, a residence of the princes from then; Harold burned the palace in 1063. "
   "Robert of Rhuddlan fortified it at William’s command; Gruffudd ap Cynan came to him for help, later burned the "
   "bailey. Henry II strengthened and garrisoned it in 1157; Owain Gwynedd took and dismantled it in 1167; it was later "
   "held by Dafydd ab Owain, who in 1188 entertained Archbishop Baldwin very nobly; Llywelyn ab Iorwerth took it in "
   "1214. In 1277 Edward made it the rendezvous of his forces and the great magazine of provisions; it resisted all the "
   "attacks of Llywelyn and his brother Dafydd, and soon after Dafydd was held there before his end at Shrewsbury. In "
   "the Civil War it was garrisoned for the king, ‘taken by general Mytton in July 1646’, and ordered by Parliament to "
   "be slighted.",
   "Y castell, yn sgwâr â thŵr crwn dwbl ar ddwy gornel gyferbyn a thyrau unigol ar y lleill, a wyneb carreg i’r ffos; "
   "ar lethr yr afon tŵr o’r enw Tŵr y Silod, ac yn y castell un o’r enw Tŵr y Brenin. ‘Dywedir i Lywelyn ap Seisyll, "
   "a deyrnasodd o 1015 hyd 1020, godi’ Twtil, y mwnt mawr ystaden i’r de, ac roedd yn gartref i’r tywysogion o hynny "
   "ymlaen; llosgodd Harold y llys yn 1063. Cadarnhaodd Robert o Ruddlan ef ar orchymyn Gwilym; daeth Gruffudd ap Cynan "
   "ato am gymorth, ac yn ddiweddarach llosgi’r beili. Cryfhaodd Harri II ef a gosod garsiwn ynddo yn 1157; cipiodd "
   "Owain Gwynedd ef a’i ddatgymalu yn 1167; wedyn fe’i daliwyd gan Ddafydd ab Owain, a groesawodd yr Archesgob Baldwin "
   "yn hael iawn yn 1188; cipiodd Llywelyn ab Iorwerth ef yn 1214. Yn 1277 gwnaeth Edward ef yn fan cyfarfod ei luoedd "
   "ac yn brif storfa bwyd ei fyddin; gwrthsafodd holl ymosodiadau Llywelyn a’i frawd Dafydd, ac yn fuan wedyn "
   "cadwyd Dafydd yno cyn ei ddiwedd yn Amwythig. Yn y Rhyfel Cartref roedd garsiwn yno dros y brenin, ‘fe’i cipiwyd "
   "gan y Cadfridog Mytton ym mis Gorffennaf 1646’, a gorchmynnodd y Senedd ei ddatgymalu.", _PEN_URL)
_s("rh-pen-town", "Pennant, Tours, ii. 121–127", "Pennant, Tours, ii. 121–127",
   "Tours in Wales, vol. II (ed. John Rhys, 1883), pp. 121–127", "Thomas Pennant", "Thomas Pennant",
   "Edward I made Rhuddlan a free borough, with the constable of the castle as mayor and bailiffs chosen each "
   "Michaelmas, by a charter given at Flint on 8 September in the twelfth year of his reign. The ‘parlement’ said to "
   "have been held here was more likely a council to divide the conquests into counties and give laws; a commission "
   "under Thomas Bek, bishop of St Davids, had been set up the year before to report on oath on the laws of both "
   "countries, and from its findings came the Statute of Rhuddlan, which brought in sheriffs and coroners and defined "
   "their powers; an old building called the Parliament House still stood in the town. From here the king promised a "
   "prince born in Wales who spoke no English, meaning his son born at Caernarfon in 1284, who was made Prince of Wales in February 1301, aged sixteen. The bridge of two arches was "
   "rebuilt or repaired in 1595, with the arms of St Asaph and the initials of Bishop William Hughes on the "
   "battlements; the tides brought vessels of about seventy tons up to it, and the port was at the Foryd, the sea-ford, "
   "three miles on. Edward and Bishop Anian petitioned the pope to move the see of St Asaph to Rhuddlan, without "
   "effect.",
   "Gwnaeth Edward I Ruddlan yn fwrdeistref rydd, â chwnstabl y castell yn faer a beilïaid wedi’u dewis bob Gŵyl "
   "Fihangel, drwy siarter a roddwyd yn y Fflint ar 8 Medi yn neuddegfed flwyddyn ei deyrnasiad. Mae’n debycach mai "
   "cyngor i rannu’r tiroedd a enillwyd yn siroedd a rhoi deddfau oedd y ‘senedd’ y dywedir iddi gael ei chynnal yma; "
   "roedd comisiwn dan Thomas Bek, esgob Tyddewi, wedi’i sefydlu’r flwyddyn cynt i adrodd ar lw am gyfreithiau’r ddwy "
   "wlad, ac o’i gasgliadau y daeth Statud Rhuddlan, a gyflwynodd siryfion a chrwneriaid a diffinio’u grym; safai hen "
   "adeilad o’r enw Tŷ’r Senedd yn y dref o hyd. Oddi yma yr addawodd y brenin dywysog a aned yng Nghymru heb air o "
   "Saesneg, gan olygu ei fab a aned yng Nghaernarfon yn 1284, a wnaed yn Dywysog Cymru ym mis Chwefror 1301, yn un ar bymtheg oed. Ailgodwyd neu atgyweiriwyd y bont ddau fwa yn 1595, ag "
   "arfau Llanelwy a llythrennau’r Esgob William Hughes ar y canllawiau; dôi’r llanw â llongau tua saith deg tunnell "
   "ati, a’r porthladd oedd y Foryd, rhyd y môr, dair milltir ymlaen. Deisebodd Edward a’r Esgob Anian y pab i symud "
   "esgobaeth Llanelwy i Ruddlan, yn ofer.", _PEN_URL)

# ---------------------------------------------------------------- Gerald of Wales
_GER_URL = _AO + "itinerarythrough00giraiala"
_s("rh-gerald-1188", "Gerald, Itinerary, ii. 10", "Gerallt, Hynt, ii. 10",
   "The Itinerary through Wales, book II, chapter 10 (Everyman, 1908, pp. 128–129)", "Gerald of Wales, trans. Sir Richard Colt Hoare", "Gerallt Gymro, cyf. Syr Richard Colt Hoare",
   "Having crossed the Conwy under Deganwy, ‘we arrived at Ruthlan, a noble castle on the river Cloyd, belonging to "
   "David, the eldest son of Owen, where, at the earnest invitation of David himself, we were handsomely entertained "
   "that night’; a spring near Rhuddlan in Tegeingl ebbs and flows like the sea; next morning many took the cross, and "
   "the travellers went on to the cathedral of Llanelwy and to Basingwerk.",
   "Wedi croesi afon Conwy dan Ddeganwy, ‘cyrhaeddom Ruddlan, castell ardderchog ar afon Clwyd, eiddo Dafydd, mab "
   "hynaf Owain, lle, ar wahoddiad taer Dafydd ei hun, y’n croesawyd yn hael y noson honno’; mae ffynnon ger Rhuddlan "
   "yn Nhegeingl sy’n treio a llenwi fel y môr; fore trannoeth cymerodd llawer y groes, ac aeth y teithwyr ymlaen i "
   "eglwys gadeiriol Llanelwy ac i Fasing.", _GER_URL)
_s("rh-gerald-harold", "Gerald, Description, ii. 7", "Gerallt, Disgrifiad, ii. 7",
   "The Description of Wales, book II, chapter 7 (Everyman, 1908, pp. 197–198)", "Gerald of Wales, trans. Sir Richard Colt Hoare", "Gerallt Gymro, cyf. Syr Richard Colt Hoare",
   "Writing in the 1190s of the English kings before the Normans, Gerald names Offa and his dyke, and ‘lastly Harold, "
   "who himself on foot, with an army of light-armed infantry, and conforming to the customary diet of the country’, "
   "went through every part of Wales; ‘many stones may be found in Wales bearing this inscription: “HIC VICTOR FUIT "
   "HAROLDUS”, “Here Harold conquered”’. The translator notes that no original of these stones is known to survive.",
   "Wrth sôn yn y 1190au am frenhinoedd Lloegr cyn y Normaniaid, mae Gerallt yn enwi Offa a’i glawdd, ac ‘yn olaf "
   "Harold, a aeth ei hun ar droed, gyda byddin o wŷr traed ysgafn, gan gymryd bwyd arferol y wlad’, drwy bob rhan o "
   "Gymru; ‘gellir cael llawer maen yng Nghymru â’r arysgrif hon arno: “HIC VICTOR FUIT HAROLDUS”, “Yma y gorchfygodd "
   "Harold”’. Noda’r cyfieithydd na wyddys am yr un o’r meini hyn wedi goroesi.", _GER_URL)

# ---------------------------------------------------------------- the air and the ballad
_s("rh-jones-relicks", "Edward Jones, Relicks, 1794", "Edward Jones, Relicks, 1794",
   "Musical and Poetical Relicks of the Welsh Bards (2nd edition, 1794)", "Edward Jones, Bardd y Brenin", "Edward Jones, Bardd y Brenin",
   "Jones sorts the old Welsh music by style: the grave and solemn, the martial, the ‘plaintive and expressive of "
   "sorrow, being appropriated to elegies and the celebration of the dead’, the pastoral and the dancing tunes; among "
   "the plaintive airs he lists ‘Morva Rhuddlan’, with Y Galon Drom and Dafydd y Garreg Wen. The book also prints Welsh "
   "verses by Lewis Morris ‘to the tune of Morva Rhuddlan’.",
   "Mae Jones yn dosbarthu hen gerddoriaeth Cymru yn ôl ei harddull: y difrifol a’r urddasol, y rhyfelgar, y ‘lleddf "
   "sy’n mynegi tristwch, a neilltuwyd i farwnadau ac i goffáu’r meirw’, y bugeiliol a’r alawon dawns; ymhlith yr "
   "alawon lleddf mae’n rhestru ‘Morva Rhuddlan’, gyda’r Galon Drom a Dafydd y Garreg Wen. Mae’r llyfr hefyd yn argraffu "
   "penillion Cymraeg gan Lewis Morris ‘ar yr alaw Morva Rhuddlan’.",
   _AO + "musicalandpoeti00jonegoog")
_s("rh-ballad", "Ieuan Glan Geirionydd, Cyflafan Morfa Rhuddlan", "Ieuan Glan Geirionydd, Cyflafan Morfa Rhuddlan",
   "Cyflafan Morfa Rhuddlan (ballad, printed by D. Jones, Amlwch; Cardiff University Welsh ballads)", "Evan Evans, Ieuan Glan Geirionydd (1795–1855)", "Evan Evans, Ieuan Glan Geirionydd (1795–1855)",
   "The poet stands on the marsh at nightfall, ‘Ar y pryd pan fu drud / Waedlyd gyflafan’, thinking of the bloody "
   "slaughter of long ago; he hears the clash of shields and the hiss of arrows, and the cry of Caradog rising to "
   "heaven, and the Britons pray for help; when their leader falls, Caradog’s bard calls for his harp and plays upon it "
   "the old ‘Morfa Rhuddlan’; the poem ends with the poet finding lodging with the vicar beside the church.",
   "Saif y bardd ar y morfa ar fachlud, ‘Ar y pryd pan fu drud / Waedlyd gyflafan’, yn myfyrio ar y lladdfa waedlyd "
   "gynt; mae’n clywed tincian tarianau a sïo saethau, a dolef Caradog yn codi i’r nef, ac mae’r Brythoniaid yn "
   "gweddïo am gymorth; pan syrth eu blaenor, geilw bardd Caradog am ei delyn a chanu arni’r hen ‘Forfa Rhuddlan’; "
   "daw’r gerdd i ben â’r bardd yn cael llety gyda’r ficer wrth yr eglwys.",
   _AO + "wg35-2-920")
_s("rh-ballad-tune", "Welsh ballads: Cyflafan Morfa Rhuddlan", "Baledi Cymraeg: Cyflafan Morfa Rhuddlan",
   "Cyflafan Morfa Rhuddlan: Tôn ‘Morfa Rhuddlan’ (ballad sheets printed at Llanrwst and Caernarfon; Cardiff University Welsh ballads)",
   "Ieuan Glan Geirionydd; printed by O. E. Jones, Llanrwst, and H. Humphreys, Caernarfon", "Ieuan Glan Geirionydd; argraffwyd gan O. E. Jones, Llanrwst, a H. Humphreys, Caernarfon",
   "Further ballad printings of Ieuan Glan Geirionydd’s poem, set to the tune ‘Morfa Rhuddlan’, one of them with "
   "Talhaiarn’s ‘Gelert, ci Llywelyn’ from his Cantata Llywelyn; held in Cardiff University’s collection of Welsh "
   "ballads.",
   "Rhagor o argraffiadau baled o gerdd Ieuan Glan Geirionydd, ar y dôn ‘Morfa Rhuddlan’, ac un ohonynt gyda ‘Gelert, "
   "ci Llywelyn’ Talhaiarn o’i Gantawd Llywelyn; yng nghasgliad baledi Cymraeg Prifysgol Caerdydd.",
   _AO + "wg35-2-3263")

# ---------------------------------------------------------------- Bradley
_BRAD_URL = _AO + "owenglyndwrlasts00brad"
_s("rh-bradley-796", "Bradley, Owen Glyndwr, p. 19", "Bradley, Owen Glyndwr, t. 19",
   "Owen Glyndwr and the Last Struggle for Welsh Independence (1901), p. 19", "A. G. Bradley", "A. G. Bradley",
   "Soon after Offa drove the Welsh behind his dyke came the Saxon victory on Rhuddlan Marsh at the mouth of the "
   "Clwyd, ‘and the wail of the defeated is still sounded in one of the most notable of Welsh airs’; but the dyke had "
   "since been ‘considerably overleaped, and the slaughter of Rhuddlan had been long avenged’.",
   "Yn fuan wedi i Offa yrru’r Cymry y tu ôl i’w glawdd daeth buddugoliaeth y Saeson ar Forfa Rhuddlan wrth aber "
   "Clwyd, ‘a chlywir cwynfan y gorchfygedig o hyd yn un o’r alawon Cymreig enwocaf’; ond roedd y clawdd wedi’i "
   "‘groesi ymhell ers hynny, a lladdfa Rhuddlan wedi’i dial ers tro’.", _BRAD_URL)
_s("rh-bradley-1399", "Bradley, Owen Glyndwr, p. 98", "Bradley, Owen Glyndwr, t. 98",
   "Owen Glyndwr and the Last Struggle for Welsh Independence (1901), p. 98", "A. G. Bradley", "A. G. Bradley",
   "In August 1399 Richard II, taken on the coast road above Old Colwyn, ‘passed on to Rhuddlan and from Rhuddlan to "
   "the strong castle of Flint’, where Henry of Bolingbroke came to him.",
   "Ym mis Awst 1399 aethpwyd â Rhisiart II, wedi’i ddal ar ffordd yr arfordir uwchlaw Hen Golwyn, ‘ymlaen i Ruddlan "
   "ac o Ruddlan i gastell cadarn y Fflint’, lle daeth Harri Bolingbroke ato.", _BRAD_URL)
_s("rh-bradley-1403", "Bradley, Owen Glyndwr, p. 190", "Bradley, Owen Glyndwr, t. 190",
   "Owen Glyndwr and the Last Struggle for Welsh Independence (1901), p. 190", "A. G. Bradley", "A. G. Bradley",
   "In 1403 ‘the castles of Harlech, Criccieth, Conway, Carnarvon, and Rhuddlan were hard pressed’; held and manned at "
   "the royal charge, they felt to the full the pinch of poverty, and Owain was sure of their speedy fall.",
   "Yn 1403 roedd ‘cestyll Harlech, Cricieth, Conwy, Caernarfon a Rhuddlan dan bwysau mawr’; a hwythau’n cael eu dal "
   "a’u gwarchod ar draul y brenin, teimlent wasgfa tlodi i’r eithaf, ac roedd Owain yn sicr y syrthient yn fuan.",
   _BRAD_URL)

# ---------------------------------------------------------------- Bowen, The Statutes of Wales
_BOW_URL = _AO + "statuteswales01bowegoog"
_BOW_BY = ("Ivor Bowen (ed.), The Statutes of Wales (1908)", "Ivor Bowen (gol.), The Statutes of Wales (1908)")


def _bow(key, page, note_en, note_cy):
    _s(key, "Bowen, Statutes of Wales, " + page, "Bowen, Statutes of Wales, " + page,
       "The Statutes of Wales, " + page, _BOW_BY[0], _BOW_BY[1], note_en, note_cy, _BOW_URL)


_bow("rh-bowen-commission", "pp. xxix–xxxi",
     "Llywelyn died on 11 December 1282, and two years later the Statute of Wales was enacted at Rhuddlan on Sunday in "
     "Mid-Lent 1284. It was drafted on the report of a commission dated at Westminster on 4 December 1280, to Thomas "
     "Bek, bishop of St Davids, Reginald de Grey and Walter de Hopton, to examine on oath ‘unsuspected persons both "
     "Welsh and English’ on the laws and usages of Wales; fourteen questions were put to each witness; 172 witnesses "
     "were heard, 19 at Chester, 53 at Rhuddlan, 36 at the White Monastery (probably Oswestry), 22 at Montgomery and 42 "
     "at Llanbadarn Fawr. Bowen judged their evidence ‘neither convincing nor satisfactory’: many said they knew "
     "nothing, and the frequent professions of ignorance suggest the witnesses were carefully chosen or answered from "
     "fear; the survival of Welsh customs into Tudor times bears this out. The commission covered only the Four "
     "Cantrefs, Iâl, Ystrad Alun, Montgomery, Cardigan, part of Carmarthen and the border from Chester to Bishop’s "
     "Castle.",
     "Bu farw Llywelyn ar 11 Rhagfyr 1282, a dwy flynedd wedyn deddfwyd Statud Cymru yn Rhuddlan ar Sul Canol y "
     "Grawys 1284. Fe’i lluniwyd ar sail adroddiad comisiwn a ddyddiwyd yn Westminster ar 4 Rhagfyr 1280, at Thomas "
     "Bek, esgob Tyddewi, Reginald de Grey a Walter de Hopton, i holi ar lw ‘bobl ddiamheuol, yn Gymry ac yn Saeson’ am "
     "gyfreithiau ac arferion Cymru; gofynnwyd pedwar cwestiwn ar ddeg i bob tyst; clywyd 172 o dystion, 19 yng Nghaer, "
     "53 yn Rhuddlan, 36 yn y Fynachlog Wen (Croesoswallt, mae’n debyg), 22 yn Nhrefaldwyn a 42 yn Llanbadarn Fawr. "
     "Barnai Bowen nad oedd eu tystiolaeth ‘yn argyhoeddi nac yn foddhaol’: dywedai llawer na wyddent ddim, ac awgryma’r "
     "honiadau mynych o anwybodaeth i’r tystion gael eu dewis yn ofalus neu iddynt ateb o ofn; mae goroesiad arferion "
     "Cymru hyd oes y Tuduriaid yn cadarnhau hynny. Dim ond y Pedwar Cantref, Iâl, Ystrad Alun, Trefaldwyn, Ceredigion, "
     "rhan o Gaerfyrddin a’r ffin o Gaer hyd Esgob’s Castle oedd o fewn cylch y comisiwn.")
_bow("rh-bowen-charter", "pp. xxxi–xxxii and 2–3",
     "The Statutum Walliae was not a parliamentary statute but the king’s charter ‘to all his subjects of his land of "
     "Snowdon, and of other his lands in Wales’, issued on his sole authority under his own seal, though drawn up by "
     "the advice of the nobles; Pollock and Maitland called it ‘the most comprehensive code that any English legislator "
     "issued during the Middle Ages’. A separate ordinance issued at the same time, regulating the Exchequer, is the "
     "Statute of Rothelan. The preamble says Providence had ‘wholly and entirely transferred under our proper dominion, "
     "the Land of Wales with its Inhabitants’ and annexed it to the Crown ‘as a Member of the same Body’; the laws and "
     "customs in use were rehearsed before the king, and ‘being diligently heard and fully understood’ some were "
     "abolished, some allowed, some corrected and others added. It ends ‘Given at Rothelan on Sunday in Mid Lent in the "
     "twelfth year of our Reign’.",
     "Nid statud seneddol oedd y Statutum Walliae ond siarter y brenin ‘at ei holl ddeiliaid yn ei dir yn Eryri, a’i "
     "diroedd eraill yng Nghymru’, ar ei awdurdod ei hun a than ei sêl ei hun, er iddi gael ei llunio ar gyngor yr "
     "uchelwyr; galwodd Pollock a Maitland hi ‘y cod mwyaf cynhwysfawr a gyhoeddodd unrhyw ddeddfwr o Sais yn yr Oesoedd "
     "Canol’. Ordinhad ar wahân, a gyhoeddwyd yr un pryd i reoli’r Trysorlys, yw Statud Rothelan. Dywed y rhaglith fod "
     "Rhagluniaeth wedi ‘trosglwyddo’n llwyr ac yn gyfan i’n harglwyddiaeth ni Dir Cymru a’i drigolion’ a’i uno â’r Goron "
     "‘fel aelod o’r un corff’; adroddwyd y cyfreithiau a’r arferion a oedd ar waith gerbron y brenin, ac ‘wedi eu clywed "
     "yn ddyfal a’u deall yn llawn’ diddymwyd rhai, caniatawyd rhai, cywirwyd rhai ac ychwanegwyd eraill. Daw i ben "
     "‘Rhoddwyd yn Rhuddlan ar Sul Canol y Grawys yn neuddegfed flwyddyn ein teyrnasiad’.")
_bow("rh-bowen-shires", "pp. 3–4",
     "The text of section II: the Justice of Snowdon keeps the king’s peace in Snowdon; sheriffs, coroners and bailiffs "
     "of commotes are set up; a sheriff of Anglesey; a sheriff of Caernarfon over the cantrefs of Arfon and "
     "Arllechwedd, the commote of Creuddyn, the cantref of Llŷn and the commote of Eifionydd; a sheriff of Merioneth over "
     "the cantref of Meirionnydd and the commotes of Ardudwy, Penllyn and Edeirnion; a sheriff of Flint over the "
     "cantref of Englefield, Maelor Saesneg, Hope ‘and of the Land adjoining to our Castle and Town of Rothelan unto the "
     "Town of Chester’, answering to the Justice of Chester; and sheriffs of Carmarthen and of Cardigan and Llanbadarn.",
     "Testun adran II: mae Ustus Eryri’n cadw heddwch y brenin yn Eryri; sefydlir siryfion, crwneriaid a beilïaid "
     "cymydau; siryf Môn; siryf Caernarfon dros gantrefi Arfon ac Arllechwedd, cwmwd Creuddyn, cantref Llŷn a chwmwd "
     "Eifionydd; siryf Meirionnydd dros gantref Meirionnydd a chymydau Ardudwy, Penllyn ac Edeirnion; siryf y Fflint dros "
     "gantref Tegeingl, Maelor Saesneg, yr Hob ‘a’r tir sy’n ffinio â’n Castell a’n Tref yn Rhuddlan hyd Dref Caer’, yn "
     "ateb i Ustus Caer; a siryfion Caerfyrddin ac Aberteifi a Llanbadarn.")
_bow("rh-bowen-courts", "pp. xxxii–xxxv",
     "Twice a year, after Michaelmas and after Easter, the sheriff held his tourn in every commote, which all "
     "freeholders and landholders of the commote attended except men of religion, clerks and women; the commote was "
     "chosen as ‘the most ancient division of Cymric land’, named in the laws of Hywel Dda. By the oath of twelve "
     "freeholders he inquired into the offences in section 4, among them ‘Whittawers, that is, those that whiten hides "
     "of oxen and horses, knowing the same to have been stolen’, ‘Redubbers of stolen cloths’ who made a coat of a "
     "cloak, those who sheared sheep by night in the folds, those who took the ears of corn by night in autumn, and "
     "those who lodged strangers more than two nights. At least one coroner was chosen in every commote; at an inquest "
     "all persons of twelve and over of the township and the four next townships were summoned. A felon who took "
     "sanctuary abjured the realm at the church door and was sent to an assigned seaport bearing a cross.",
     "Ddwywaith y flwyddyn, wedi Gŵyl Fihangel ac wedi’r Pasg, cynhaliai’r siryf ei dwrn ym mhob cwmwd, a deuai holl "
     "rydd-ddeiliaid a thirddeiliaid y cwmwd iddo ond gwŷr crefydd, clerigwyr a merched; dewiswyd y cwmwd fel ‘y "
     "rhaniad hynaf o dir y Cymry’, a enwir yng nghyfreithiau Hywel Dda. Ar lw deuddeg rhydd-ddeiliad holai am y "
     "troseddau yn adran 4, yn eu plith y ‘gwynwyr crwyn’ a wynnai grwyn ychen a cheffylau gan wybod eu bod wedi’u dwyn, "
     "y rhai a ail-wnâi frethyn wedi’i ddwyn gan droi clogyn yn gôt, y rhai a gneifiai ddefaid liw nos yn y corlannau, y "
     "rhai a gymerai’r tywysennau liw nos yn yr hydref, a’r rhai a letyai ddieithriaid am fwy na dwy noson. Dewisid o "
     "leiaf un crwner ym mhob cwmwd; mewn cwest gelwid pawb deuddeg oed a hŷn o’r drefgordd a’r pedair trefgordd nesaf. "
     "Tyngai ffelon a gymerai noddfa i adael y deyrnas wrth ddrws yr eglwys, a’i yrru i borthladd penodol yn cario croes.")
_bow("rh-bowen-writs", "pp. xxxv–xxxvi",
     "Section 5 sets out the writs, such as novel disseisin and mort d’ancestor, on the English model. Trespasses up to "
     "forty shillings were pleaded before the sheriff in the county court, above that before the Justice; pleas of land "
     "were not to be decided by wager of battle; assizes were taken two to four times a year, and causes tried by "
     "juries; a formal slip in the pleadings was not to spoil a case: ‘He who failed in a syllable was not to fail in "
     "his cause’. A widow’s right to dower, of a third of her husband’s land, had not been recognised in Wales until "
     "this Statute.",
     "Mae adran 5 yn gosod y gwritiau, megis novel disseisin a mort d’ancestor, ar batrwm Lloegr. Plediwyd camweddau hyd "
     "ddeugain swllt gerbron y siryf yn llys y sir, a rhai mwy gerbron yr Ustus; nid oedd ymryson ymladd i benderfynu "
     "achosion tir; cynhelid y brawdlysoedd ddwywaith i bedair gwaith y flwyddyn, a phrofid achosion gan reithgorau; nid "
     "oedd llithriad ffurfiol yn y plediadau i ddifetha achos: ‘ni chollai’r sawl a fethai mewn sillaf ei achos’. Ni "
     "chydnabuwyd hawl gweddw i waddol, traean tir ei gŵr, yng Nghymru hyd y Statud hon.")
_bow("rh-bowen-welsh", "pp. xxxvi–xxxvii",
     "Actions about land were tried by a jury of the neighbourhood, but personal actions ‘according to the Welsh laws, "
     "as the people of Wales had been accustomed’, on the evidence of witnesses or else by purgation; in criminal cases "
     "English law was to be used. By section 13, ‘Edward’s policy of recognizing and perpetuating the ancient laws and "
     "customs of the Welsh is shown’: land was still to be divided equally among the heirs male, as ‘from the time "
     "whereof the memory of man is not to the contrary’, but bastards were not to share and, failing male heirs, women "
     "might inherit. The new legal provisions took a considerable time to replace the old Welsh laws. A Welsh copy in "
     "the Peniarth manuscripts shows that two copies in Latin and one in Welsh were to be kept in every commote. Bowen "
     "calls the Statute ‘definite, well-considered, and effective’ procedure, adapting the English system ‘modified by "
     "pre-existing national customs’; for more than two centuries the Principality stayed separately administered and "
     "legislated for.",
     "Profid achosion am dir gan reithgor o’r gymdogaeth, ond achosion personol ‘yn ôl cyfreithiau Cymru, fel yr "
     "arferasai pobl Cymru’, ar dystiolaeth tystion neu ynteu drwy ddiheurad; mewn achosion troseddol roedd cyfraith "
     "Lloegr i’w defnyddio. Yn adran 13 ‘dangosir polisi Edward o gydnabod a pharhau hen gyfreithiau ac arferion y "
     "Cymry’: roedd tir i’w rannu’n gyfartal rhwng yr etifeddion gwryw o hyd, fel ‘er cyn cof’, ond nid oedd plant "
     "anghyfreithlon i gael rhan, ac os nad oedd etifeddion gwryw gallai merched etifeddu. Cymerodd y darpariaethau "
     "cyfreithiol newydd amser maith i ddisodli hen gyfreithiau Cymru. Dengys copi Cymraeg yn llawysgrifau Peniarth fod "
     "dau gopi Lladin ac un Cymraeg i’w cadw ym mhob cwmwd. Geilw Bowen y Statud yn drefn ‘bendant, ystyriol ac "
     "effeithiol’, yn addasu cyfundrefn Lloegr ‘wedi’i newid gan arferion cenedlaethol a oedd yno eisoes’; am fwy na dwy "
     "ganrif cafodd y Dywysogaeth ei gweinyddu a’i deddfu ar ei phen ei hun.")
_bow("rh-bowen-after", "pp. xxvi–xxix, xxxviii",
     "Aneurin Owen’s Ancient Laws and Institutes of Wales (1841) includes the ‘anomalous laws consisting principally of "
     "institutions which by the Statute of Rhuddlan were admitted to continue in force’; the collection ‘clearly shows "
     "that the Welsh people held most tenaciously to their own laws and customs and to their national independence’. "
     "After the Statute no new lordships marcher were, or could be, created. In September 1284 Edward began a royal "
     "progress through Wales from Flint, settling disputes, and ended in Glamorgan, received by the Earl of Gloucester "
     "‘as if he were a brother potentate’; at the end of the century Wales held about 140 lordships marcher.",
     "Mae Ancient Laws and Institutes of Wales Aneurin Owen (1841) yn cynnwys y ‘cyfreithiau afreolaidd, sef yn bennaf "
     "sefydliadau y caniataodd Statud Rhuddlan iddynt barhau mewn grym’; mae’r casgliad ‘yn dangos yn eglur i bobl Cymru "
     "lynu’n dynn iawn wrth eu cyfreithiau a’u harferion eu hunain ac wrth eu hannibyniaeth genedlaethol’. Wedi’r Statud "
     "ni chrëwyd, ac ni ellid creu, yr un arglwyddiaeth newydd yn y Mers. Ym mis Medi 1284 cychwynnodd Edward ar daith "
     "frenhinol drwy Gymru o’r Fflint, gan setlo anghydfodau, a gorffen ym Morgannwg, lle croesawyd ef gan Iarll "
     "Caerloyw ‘fel pe bai’n frawd o deyrn’; ar ddiwedd y ganrif roedd tua 140 o arglwyddiaethau yn y Mers.")

# ---------------------------------------------------------------- Lloyd, History of Wales, vol. II
_LL_URL = _AO + "historyofwalesfr02lloyuoft"
_LL_BY = ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)")


def _ll(key, page, note_en, note_cy):
    _s(key, "Lloyd, History of Wales, ii. " + page, "Lloyd, History of Wales, ii. " + page,
       "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, " + page,
       _LL_BY[0], _LL_BY[1], note_en, note_cy, _LL_URL)


_ll("rh-lloyd2-court", "pp. 366–369",
    "Rhuddlan on the Clwyd, once held by the earls of Mercia, was in 1063 a royal seat of Gruffudd’s, where his ships "
    "could lie safely in the river mouth, ready to bear the king to any port of his lands. The whole country from here "
    "to the vale of Maelor, as far as Wat’s Dyke, had been cleared by him of English settlers, who no longer tilled the "
    "fields of Preston (Prestatyn), Merton (Mertyn), Whitford, Bruncot (Broncoed) and Hope; at Bistre he had another "
    "residence, to which his vassals of the Alun brought dues of beer and butter; Maelor had been formally granted to "
    "him by Edward the Confessor. About this time he married Ealdgyth, Ælfgar’s daughter, and their daughter Nest was a "
    "pledge of friendship between Gwynedd and Mercia; in 1058 he helped restore Ælfgar again, with some help from the "
    "fleet of Magnus, son of Harold Hardrada of Norway.",
    "Roedd Rhuddlan ar afon Clwyd, a fu unwaith yn nwylo iarllod Mersia, yn 1063 yn sedd frenhinol i Ruffudd, lle gallai "
    "ei longau orwedd yn ddiogel yn aber yr afon, yn barod i gludo’r brenin i unrhyw borthladd yn ei diroedd. Roedd wedi "
    "clirio’r holl wlad oddi yma hyd ddyffryn Maelor, cyn belled â Chlawdd Wat, o ymsefydlwyr Seisnig, nad oeddent "
    "mwyach yn trin caeau Preston (Prestatyn), Merton (Mertyn), Chwitffordd, Bruncot (Broncoed) a’r Hob; ym Mistre roedd "
    "ganddo lys arall, lle dôi ei ddeiliaid o lannau Alun â’u dyledion o gwrw a menyn; roedd Edward y Cyffeswr wedi "
    "rhoi Maelor iddo’n ffurfiol. Tua’r adeg hon priododd Ealdgyth, merch Ælfgar, a bu eu merch Nest yn wystl "
    "cyfeillgarwch rhwng Gwynedd a Mersia; yn 1058 helpodd i adfer Ælfgar eto, gyda pheth cymorth gan lynges Magnus, "
    "mab Harald Hardrada o Norwy.")
_ll("rh-lloyd2-1063", "pp. 369–371",
    "Harold hoped the suddenness of his onslaught on Rhuddlan would let him ‘swoop upon his prey ere it was startled "
    "into flight’; Gruffudd boarded one of the vessels that floated with the tide beneath the ramparts and slipped "
    "through the Forryd into the open sea, and ‘the smoke of his burning ships and houses and halls curling up into "
    "heaven told him afar the story of Harold’s disappointed rage’. In spring Tostig brought cavalry, probably along "
    "the north coast with Anglesey as his goal, while Harold led light-armed troops ‘specially fitted to traverse the "
    "rough Welsh mountains’ from Oxford to Bristol and sailed at the end of May round the greater part of Wales; the "
    "men of Deheubarth gave hostages; the fastnesses of Snowdon were entered and the king driven from one hiding place "
    "to another. Florence of Worcester and the Annals of Ulster put Gruffudd’s death in 1064, but Lloyd follows the "
    "English Chronicle, the Bruts and the Annales Cambriae for 5 August 1063; Gruffudd’s career was ‘recognised alike by "
    "English and Welsh as one of exceptional brilliancy’.",
    "Gobeithiai Harold y byddai suddenrwydd ei ruthr ar Ruddlan yn gadael iddo ‘ddisgyn ar ei brae cyn iddo gael ei "
    "ddychryn i ffoi’; aeth Gruffudd ar fwrdd un o’r llongau a arnofiai ar y llanw dan y rhagfuriau a llithro drwy’r "
    "Foryd i’r môr agored, a ‘mwg ei longau a’i dai a’i neuaddau ar dân yn codi tua’r nef a adroddodd iddo o bell hanes "
    "siom a chynddaredd Harold’. Yn y gwanwyn daeth Tostig â gwŷr meirch, ar hyd arfordir y gogledd mae’n debyg a Môn "
    "yn nod iddo, tra arweiniodd Harold wŷr arfau ysgafn ‘a gymhwyswyd yn arbennig i dramwyo mynyddoedd geirwon Cymru’ o "
    "Rydychen i Fryste a hwylio ddiwedd Mai o gwmpas y rhan fwyaf o Gymru; rhoddodd gwŷr Deheubarth wystlon; treiddiwyd "
    "i gadarnleoedd Eryri a gyrrwyd y brenin o un lloches i’r llall. Rhydd Fflorens o Gaerwrangon ac Annales Ulster "
    "farw Gruffudd yn 1064, ond dilyn Lloyd y Cronicl Saesneg, y Brutiau ac Annales Cambriae am 5 Awst 1063; "
    "cydnabuwyd gyrfa Gruffudd ‘gan Saeson a Chymry fel ei gilydd yn un o ddisgleirdeb eithriadol’.")
_ll("rh-lloyd2-robert", "pp. 381–383, 386, 390",
    "Robert of Rhuddlan, cousin of Earl Hugh, had been trained in arms at the court of Edward the Confessor; at King "
    "William’s command a castle was built ‘on the site of the stronghold of Gruffydd ap Llywelyn at Rhuddlan’ in 1073, "
    "and Robert was placed in charge, to strike first at Rhos and Rhufoniog and later at Anglesey and Snowdonia. In "
    "1075 Gruffudd ap Cynan raided the new castle, destroyed its outworks, slew many defenders and went home with "
    "spoil, ‘but without having captured the solid keep’. Rhuddlan, where Gruffudd ap Llywelyn had held court, was now "
    "the centre of the advance on Gwynedd, with a little borough of eighteen burgesses. In 1088, while Robert was away "
    "at Rochester, the Welsh ravaged the conquered lands and ‘Rhuddlan had suffered severely’.",
    "Roedd Robert o Ruddlan, cefnder i’r Iarll Hugh, wedi’i hyfforddi mewn arfau yn llys Edward y Cyffeswr; ar orchymyn "
    "y Brenin Gwilym codwyd castell ‘ar safle cadarnle Gruffudd ap Llywelyn yn Rhuddlan’ yn 1073, a rhoddwyd Robert yn "
    "ben arno, i daro yn gyntaf at Ros a Rhufoniog ac yn ddiweddarach at Fôn ac Eryri. Yn 1075 ymosododd Gruffudd ap "
    "Cynan ar y castell newydd, dinistrio’i allfuriau, lladd llawer o’r amddiffynwyr a mynd adref ag ysbail, ‘ond heb "
    "gipio’r gorthwr cadarn’. Rhuddlan, lle bu Gruffudd ap Llywelyn yn cynnal llys, oedd bellach canolfan y gwthio ar "
    "Wynedd, gyda bwrdeistref fechan o ddeunaw bwrdais. Yn 1088, tra oedd Robert i ffwrdd yn Rochester, anrheithiodd y "
    "Cymry’r tiroedd a gollwyd ac ‘roedd Rhuddlan wedi dioddef yn drwm’.")
_ll("rh-lloyd2-1157", "pp. 499–500",
    "In 1157, after the fight in the woods, ‘the king’s road was now clear to Rhuddlan, and, as he reached this gate of "
    "the Vale of Clwyd, Owain retreated still further west’; the fleet, which should have met him at Rhuddlan or "
    "Degannwy, had gone to Anglesey instead. By the peace Owain resigned Tegeingl; Rhuddlan Castle again became a border "
    "fortress, entrusted to Hugh of Beauchamp, and Basingwerk was fortified; ‘henceforth Rhuddlan is a royal fortress’, "
    "and Henry also set up a house of Templars between Rhuddlan and Basingwerk, of which all trace is gone.",
    "Yn 1157, wedi’r ymladd yn y coed, ‘roedd ffordd y brenin yn glir bellach i Ruddlan, ac wrth iddo gyrraedd y porth "
    "hwn i Ddyffryn Clwyd, ciliodd Owain ymhellach i’r gorllewin’; roedd y llynges, a ddylai fod wedi cwrdd ag ef yn "
    "Rhuddlan neu Ddegannwy, wedi mynd i Fôn yn hytrach. Yn yr heddwch ildiodd Owain Degeingl; daeth Castell Rhuddlan "
    "yn gaer ar y ffin unwaith eto, yng ngofal Hugh de Beauchamp, a chadarnhawyd Basing; ‘o hyn ymlaen caer frenhinol "
    "yw Rhuddlan’, a sefydlodd Harri hefyd dŷ o’r Temlwyr rhwng Rhuddlan a Basing, ac nid oes olion ohono’n aros.")
_ll("rh-lloyd2-1165", "pp. 515–516",
    "In 1165, returning from France about the middle of May, Henry found the war begun: Owain Gwynedd’s son Dafydd had "
    "crossed the Clwydian range into Tegeingl and carried much plunder back into Dyffryn Clwyd; the castles of Rhuddlan "
    "and Basingwerk were in serious danger, and the king’s first step was a hurried expedition to their relief.",
    "Yn 1165, wrth ddychwelyd o Ffrainc tua chanol Mai, cafodd Harri fod y rhyfel wedi dechrau: roedd Dafydd, mab "
    "Owain Gwynedd, wedi croesi Bryniau Clwyd i Degeingl a chludo llawer o ysbail yn ôl i Ddyffryn Clwyd; roedd cestyll "
    "Rhuddlan a Basing mewn perygl mawr, a cham cyntaf y brenin oedd cyrch brysiog i’w hachub.")
_ll("rh-lloyd2-1213", "pp. 640–641",
    "Early in 1213 the capture of the two castles which still held out for the king in Gwynedd, Rhuddlan and Degannwy, "
    "‘filled to the full Llywelyn’s cup of triumph’.",
    "Yn gynnar yn 1213 bu cipio’r ddau gastell a ddaliai o hyd dros y brenin yng Ngwynedd, Rhuddlan a Degannwy, yn "
    "‘llenwi cwpan buddugoliaeth Llywelyn i’r ymylon’.")
_ll("rh-lloyd2-1241", "pp. 697–699",
    "In August 1241 Henry III invaded Tegeingl and by the end of the month was at Rhuddlan; the summer was one of great "
    "drought, the marshes dried up and the royal troops crossed the great marsh of Rhuddlan so easily that Dafydd ap "
    "Llywelyn was in danger of being cut off from Snowdonia, and on 29 August he made terms with the king at Gwern "
    "Eigron on the Elwy; afterwards a new castle, ‘to take the place of Rhuddlan’, was built on the rock above the "
    "church of Diserth.",
    "Ym mis Awst 1241 goresgynnodd Harri III Degeingl ac erbyn diwedd y mis roedd yn Rhuddlan; haf o sychder mawr "
    "oedd hi, sychodd y morfeydd a chroesodd milwyr y brenin forfa mawr Rhuddlan mor hawdd nes bod Dafydd ap Llywelyn "
    "mewn perygl o gael ei dorri i ffwrdd o Eryri, ac ar 29 Awst daeth i delerau â’r brenin yng Ngwern Eigron ar afon "
    "Elwy; wedyn codwyd castell newydd, ‘yn lle Rhuddlan’, ar y graig uwchlaw eglwys Diserth.")
_ll("rh-lloyd2-1256", "pp. 716–717",
    "At the end of 1256 the men of the Four Cantrefs, weary of Geoffrey Langley’s exactions, rose and called the prince "
    "of Gwynedd to their aid; Llywelyn crossed the Conwy ‘and within one week had extended Gwynedd to its old bounds’, "
    "leaving the castles of Diserth and Degannwy islanded in what was now purely Welsh country, and carried his arms "
    "almost to Chester.",
    "Ar ddiwedd 1256 cododd gwŷr y Pedwar Cantref, wedi blino ar drethi Geoffrey Langley, a galw tywysog Gwynedd i’w "
    "cymorth; croesodd Llywelyn afon Conwy ‘ac o fewn wythnos roedd wedi ymestyn Gwynedd i’w hen derfynau’, gan adael "
    "cestyll Diserth a Degannwy fel ynysoedd mewn gwlad a oedd bellach yn gwbl Gymreig, a dwyn ei arfau bron at Gaer.")
_ll("rh-lloyd2-1278", "p. 761",
    "In 1278 Edward met the prince near Rhuddlan in September, which showed him he had nothing to fear, and on 13 "
    "October Llywelyn married Eleanor de Montfort in Worcester Cathedral.",
    "Yn 1278 cyfarfu Edward â’r tywysog ger Rhuddlan ym mis Medi, a dangosodd hynny iddo nad oedd dim i’w ofni, ac ar "
    "13 Hydref priododd Llywelyn ag Eleanor de Montfort yn Eglwys Gadeiriol Caerwrangon.")


LONG["rhuddlan"] = dict(
    en=[
        "Castell Rhuddlan stands on the red banks of the Clwyd, above the marsh where the river meets the sea. Few places in Wales have seen so much. Welsh tradition holds that Caradog, king of Gwynedd, fell on that marsh in AD 798, Gruffudd ap Llywelyn, king of all Wales, kept his court and his ships here, Owain Gwynedd and the Lord Rhys won it together in 1167, and Llywelyn ap Gruffudd made his peace with Edward I here. The castle Edward built was the first of James of St George’s concentric castles, and the Statute of Rhuddlan was given here.[[cite:g75-cpat-rhuddlan,rh-tay-1277,g24-cadw-rhuddlan-visit,g05-bowen-statutes]]",
        "|| Built | 1277 to 1282, by James of St George[[cite:rh-tay-1277,g05-cadw-rhuddlan]]",
        "|| Cost | £9,613 2s 8½d, castle, town, bridge and river together[[cite:rh-tay-cost]]",
        "|| Inner ward | About 43 metres square, a diamond set on the points of the compass[[cite:lp-rhuddlan-coflein,rh-tay-plan]]",
        "|| Cared for by | Cadw, which calls it Castell Rhuddlan in both languages[[cite:g11-cadw-names]]",
        "## The ford of the red bank",
        "The name joins rhudd, red, and glan, a bank, for the town sits high on the red clay above the river. It grew up at the lowest place where the Clwyd could be forded, which is also the highest point the tide reaches, and from the ford a track ran on across the marsh.[[cite:g75-cpat-rhuddlan,rh-tay-early,rh-pen-battle]] Before Rhyl or the coast road existed, the Clwyd and its marshes barred the way along the north coast into the mountains, so whoever held the ford held the door to Gwynedd.[[cite:rh-tay-early]]",
        "People were here long before any castle. A dig in 2021 on Castle Hill, near Twthill, found more than 300 stone tools and other finds from a camp about 9,000 years old, which archaeologists put on a par with the oldest Middle Stone Age site known in Wales.[[cite:g72-bbc-rhuddlan-tools,heneb-meso]]",
        "East of the river lay the cantref of Tegeingl, one of the four cantrefs of the Middle Country, the Perfeddwlad, between the Conwy and the Dee.[[cite:g81-lloyd1-gwynedd,t3a-lloyd-tegeingl]] For six hundred years this was where the long contest between the Welsh and the English was fought out, and Rhuddlan was always its key.[[cite:rh-tay-early]]",
        "## Morfa Rhuddlan, AD 796",
        "Rhuddlan enters history with a battle. In AD 796, the year that Offa of Mercia died, a battle was fought at Rhuddlan, ‘bellum Rudglann’ in the annals. Two years later the same annals record that Caradog, king of Gwynedd, was killed by the Saxons, and Welsh tradition joined the two into one story: Caradog fell on the marsh of Rhuddlan.[[cite:b3b-ac-rhuddlan,b3b-wcd-caradog,g75-cpat-rhuddlan]]",
        "The day lives on in music. The old harp air ‘Morfa Rhuddlan’ is said to have been made in memory of the fallen, and Thomas Pennant wrote that victories ‘are not the only subjects for the harp’.[[cite:rh-pen-battle,t3a-lewis-rhuddlan]] The battle has its own page below.",
        "## The court of Gruffudd ap Llywelyn",
        "The Welsh did not leave Rhuddlan for long. Llywelyn ap Seisyll, king of Gwynedd, is said to have raised a stronghold here in 1015, and Pennant wrote that the great mound of Twthill was said to be his work.[[cite:g75-cpat-rhuddlan,t3a-lewis-rhuddlan,rh-pen-castle]] It passed to his son Gruffudd ap Llywelyn, whom the Book of Llandaf calls king of all Wales from end to end.[[cite:g11-lloyd-gruffudd,k3-gruffudd-dwb]]",
        "For Gruffudd, Rhuddlan was a royal seat with a harbour. His ships lay safe in the river mouth, ready to carry him to any port of his kingdom, and from here he cleared the English settlers out of Tegeingl as far as Wat’s Dyke.[[cite:rh-lloyd2-court]] It was the base, says the official guide, from which he raided English lands as far as Oswestry and Wrexham.[[cite:rh-tay-early]]",
        "After Christmas 1062 Earl Harold rode from Gloucester to Chester and made a dash for Rhuddlan. Gruffudd had warning in time, boarded a ship below his ramparts and slipped out to sea through the Foryd, the sea-ford of the Clwyd, and Harold could only burn his halls and the ships he left behind.[[cite:b3d-lloyd2-fall,b3d-asc-1063]] That raid, and the war that followed, have their own page below.",
        "## Twthill and Robert of Rhuddlan",
        "In 1073, at King William’s command, a Norman castle was raised on the site of Gruffudd’s stronghold and given to Robert of Rhuddlan, a cousin of Earl Hugh of Chester. His mound still rises about sixty feet above the river, south of the stone castle, and once carried a wooden tower. Cadw calls it Twtil.[[cite:rh-lloyd2-robert,rh-tay-norman,g11-cadw-names]]",
        "Robert did not hold it in peace. In 1075 Gruffudd ap Cynan led a great host to Rhuddlan, took the bailey and burned it, and many of the French knights fell, while only a few escaped into the tower.[[cite:b3e-hgc-4,rh-lloyd2-robert]] When Robert was away in 1088, the Welsh rose, and Rhuddlan suffered severely. Five years later Robert himself was killed on the shore below the Great Orme, fighting the crews of three Welsh ships.[[cite:rh-lloyd2-robert,g24-lloyd-degannwy]]",
        "By 1086 a little borough had grown up beside the mound. Domesday Book gives it eighteen burgesses, a church and a mint, and silver pennies struck at Rhuddlan from the reign of William I to that of Henry III are kept in the national collections.[[cite:rh-tay-norman,g11-lloyd-north]] The short cross pennies of Rhuddlan, struck in the days of the princes, are counted as Welsh coins. One from King John’s time, by the moneyer Simond, reads SIMOD ON RVLA, Simond of Rhuddlan.[[cite:cn-besly-llanfaes,cn-pas-simond]]",
        "## Won back by the princes",
        "In the twelfth and thirteenth centuries the castle changed hands again and again, and each time the Welsh took it back.[[cite:rh-tay-norman,b3f-lloyd-1150]] About 1150 Owain Gwynedd took Rhuddlan and made himself master of Tegeingl.[[cite:b3f-lloyd-1150]]",
        "In 1157 Henry II came with a great army. Owain’s sons Dafydd and Cynan fell on the king in the wood, and Henry barely escaped. The king’s road was then clear to Rhuddlan, and at the peace he made it a royal fortress on the border.[[cite:g04-bj-1155,rh-lloyd2-1157]] Ten years later Owain, his brother Cadwaladr and the Lord Rhys of Deheubarth sat before it for three months, took it and burned it, ‘to the glory of the Welsh’.[[cite:b3f-brut-1167,b3f-lloyd-1165]] That siege has its own page below.",
        "Rhuddlan then became a Welsh prince’s seat once more. In the spring of 1188 Gerald of Wales and Archbishop Baldwin came along the coast and reached ‘Ruthlan, a noble castle on the river Cloyd, belonging to David, the eldest son of Owen’, where Dafydd ab Owain Gwynedd entertained them handsomely for the night.[[cite:rh-gerald-1188,g04-dwb-dafyddab]]",
        "Llywelyn ap Iorwerth, Llywelyn Fawr, won it again. In 1212 he recovered the whole of the Middle Country except Rhuddlan and Degannwy, and early in 1213 he took those two castles as well, which ‘filled to the full Llywelyn’s cup of triumph’.[[cite:b3f-lloyd-1212,rh-lloyd2-1213,cn-brut-rhuddlan1213]]",
        "In the dry summer of 1241 Henry III marched across the great marsh of Rhuddlan, and Dafydd ap Llywelyn made terms with him on the Elwy nearby. Henry built a new castle at Diserth to take Rhuddlan’s place.[[cite:rh-lloyd2-1241]] At the end of 1256 the men of the Four Cantrefs called Llywelyn ap Gruffudd to their aid, and within one week he had carried Gwynedd back to its old bounds.[[cite:rh-lloyd2-1256,g24-cpat-flint]]",
        "## Edward’s castle",
        "In 1277 Edward I came against Llywelyn ap Gruffudd. He reached Chester on 16 July, went forward to Flint, and on or about 22 August moved his headquarters up to Rhuddlan, with the ships of the Cinque Ports beside him.[[cite:rh-tay-1277]] A road was cut through the forests, the harvest of Môn was taken, and Llywelyn, at bay behind the Conwy, came to terms. On the calends of winter he came to the king at Rhuddlan and made his peace.[[cite:cw-morris-1277,cw-brut-1277]] By the treaty he was to swear fealty at Rhuddlan.[[cite:cw-rymer-1277]]",
        "Work on a new castle, a little north-west of Robert’s mound, began straight away. The payments start on 14 September 1277 and run without a break until March 1282.[[cite:rh-tay-1277,ha-tay-rhud]] Its master mason was James of St George, who had learned his trade building castles for the Counts of Savoy, and who went on to build Conwy, Caernarfon, Harlech and Beaumaris.[[cite:rh-tay-1277,ha-tay-rhud]]",
        "Men were brought from far away. Ditchers came from Yorkshire, Lincolnshire, Lancashire, Warwickshire and Leicestershire, and at least one gang of them was forced labour. Masons and carpenters came from Lincoln, Nottingham, Gloucester and Oxford.[[cite:rh-tay-1277]] The king and queen spent a week here in 1278, and that September Edward and Llywelyn met near Rhuddlan, a month before the prince married Eleanor de Montfort at Worcester.[[cite:rh-tay-1277,rh-lloyd2-1278]]",
        "## The diamond castle",
        "Rhuddlan is a castle of walls within walls. The inner ward is a square set on its corner, a diamond, with a great gatehouse of two towers at the east and west corners and a single round tower at the north and south. Around it runs a low outer wall, so that men on both walls could shoot at once, and around that a wide moat faced with stone, open to the river at its lower end.[[cite:rh-tay-plan,g05-cadw-rhuddlan]]",
        "The official guide says that ‘symmetry and uniformity are the keynotes of the whole design … in a degree not seen in military fortifications in these islands since Roman times’.[[cite:rh-tay-plan]] The curtain walls are nine feet thick. Inside stood the King’s Hall, the Queen’s Hall, the kitchens and the chapel, all of timber with shingled roofs, and a well some fifty feet deep still lies near the middle of the court.[[cite:rh-tay-plan]]",
        "The stone came from close at hand. The lower courses are of dark purple sandstone from Pont-yr-allt-goch near St Asaph, bought from a canon of St Asaph, and the same stone can be seen in the cathedral. The grey limestone of the walls came perhaps from Dyserth or Vaynol.[[cite:rh-tay-stone]] Pennant knew one tower as Tŵr y Silod and another as Tŵr y Brenin, the King’s Tower.[[cite:rh-pen-castle]]",
        "## Turning the river",
        "Rhuddlan lies inland, and Edward wanted his castle fed by sea whatever happened on land. So the Clwyd was straightened and dredged for more than two miles, to give ships a deep channel from the sea to the castle walls.[[cite:g19-cadw-rhuddlan-2017,g24-cadw-rhuddlan-visit]] The accounts, from November 1277 to November 1280, call it ‘the great dyke leading from the sea to the castle’. Its cost, £755 5s 3d, went all in wages, about seventy-seven men digging six days a week for three years.[[cite:rh-tay-river]]",
        "That is why the river still runs almost straight from Rhuddlan to the sea. A ship could berth at high tide by the Dock Gate under Gillot’s Tower, and in the war of 1282 Rhuddlan took the place of Chester as the main base by land and sea.[[cite:rh-tay-river,rh-tay-plan]] The whole work, castle, town, bridge and river, cost £9,613 2s 8½d.[[cite:rh-tay-cost,g05-cadw-rhuddlan-more]]",
        "## The new town",
        "Beside the castle Edward laid out a new borough. High Street, Church Street, Castle Street, Parliament Street and Gwindy Street still follow the lines drawn in 1278, and the town was guarded by a bank and ditch with a timber fence, never by a stone wall.[[cite:rh-tay-town,g24-cadw-rhuddlan-visit]] Its charter made the constable of the castle mayor.[[cite:rh-pen-town]]",
        "Edward hoped to make Rhuddlan a cathedral city. In 1281 he asked the pope to move the see of St Asaph here, offering a site and a thousand marks for a new cathedral, but nothing came of it.[[cite:rh-tay-cost,t3a-lewis-rhuddlan]] The Dominican friars already had a house in the old town, founded by 1258, and in 1277 the king gave them money to glaze the windows of their church.[[cite:rh-tay-friary]]",
        "## The war of 1282 and the Statute of 1284",
        "In March 1282 Dafydd ap Gruffudd rose and took Hawarden in a night attack, and the whole of the Four Cantrefs was soon in arms. Building at Rhuddlan stopped that very month, but Flint and Rhuddlan held out.[[cite:b3g-morris-1282a,rh-tay-1277]] For the rest of the war Rhuddlan was Edward’s base. Timber and boats for his bridge to Môn were bought here, and in January 1283 the queen at Rhuddlan paid the messengers who brought news of the fall of Dolwyddelan.[[cite:b3g-morris-moelydon,b3g-morris-dolwyddelan]]",
        "On 25 June 1283, at Rhuddlan, Edward made a grant to the men who had brought him the Croes Naid, the relic of the True Cross that Llywelyn and the princes of Wales before him had owned.[[cite:cw-rymer-1283,cn-friends-1943]] Dafydd, the last prince, was held here, Pennant says, before his end at Shrewsbury.[[cite:rh-pen-castle]]",
        "In 1284, on the Sunday in Mid-Lent, the Statute of Wales was given at Rhuddlan. It made the lands of the princes into shires under English officers, but it kept Welsh law for many cases and kept the sharing of land among sons. It set up a government that lasted until the 1530s.[[cite:g05-bowen-statutes,g05-cadw-rhuddlan-more,g19-cadw-rhuddlan-2017]] It has its own page below. A carved stone on the Parliament House in the town still remembers it.[[cite:g19-cadw-parliamenthouse]]",
        "## Madog and Glyndŵr",
        "The castle soon heard the Welsh again. When Madog ap Llywelyn rose in 1294, Rhuddlan was saved only because Reginald de Grey threw troops into it in time.[[cite:g19-morris-1294]] In August 1399 King Richard II, taken on the coast road, was brought to Rhuddlan and then to Flint, where Henry of Bolingbroke came to him.[[cite:rh-bradley-1399]]",
        "A year later Owain Glyndŵr was proclaimed Prince of Wales. After his first blow at Ruthin on 18 September 1400, his men struck at Denbigh, Rhuddlan, Flint, Hawarden and other border towns in quick succession, all by 23 September.[[cite:g31-ogs-1400,b3h-ogs-1400]] The town was ravaged, but the castle held.[[cite:g05-cadw-rhuddlan-more]] In 1403 Rhuddlan was one of the royal castles hard pressed by Owain, and that year the town was destroyed, though the castle stayed in English hands.[[cite:rh-bradley-1403,g75-cpat-rhuddlan]]",
        "## The Civil War and the ruin",
        "In the Civil War Rhuddlan was held for the king. In 1646 Conwy, Denbigh, Rhuddlan and Harlech were the last places in North Wales still holding out, all under siege.[[cite:ha-phil-1646,lr2-phil-conwy]] Pennant wrote that General Mytton took it in July 1646.[[cite:rh-pen-castle]] Then the House of Commons voted to make it unusable, and in May 1648 Roger Hanmer, the High Sheriff, took charge of ‘the demolishment’. When the Water Poet John Taylor came in 1652, he found a ‘wind and war-shaken castle’.[[cite:rh-tay-later,lp-rhuddlan-coflein]]",
        "## Visiting today",
        "In 1944 Admiral Rowley-Conwy, whose family went back to Henry de Conwy, constable here early in the fifteenth century, gave the ruins and Twthill into the care of the state. Work to conserve them began in 1947, and the moats were cleared and the courts brought back to their old level.[[cite:rh-tay-later]] Today the castle is cared for by Cadw, which uses its Welsh name in English too.[[cite:g11-cadw-names,g24-cadw-rhuddlan-visit]]",
        "Walk round the moat to the river and you can see the dock where Edward’s ships came in, and the straight line of the Clwyd running to the sea. Then look south to the mound of Twthill, on the site, by tradition, of Gruffudd ap Llywelyn’s court, and look back across the marsh where, Welsh tradition holds, Caradog fell. Twelve hundred years of the story of Wales lie in that one view.[[cite:rh-tay-river,rh-tay-norman,g75-cpat-rhuddlan]]",
        "## More on Rhuddlan",
        "-> battle-morfa-rhuddlan.html | The battle of Morfa Rhuddlan, AD 796",
        "-> battle-harolds-war-on-gruffudd-ap-llywelyn.html | Harold’s raid on Gruffudd ap Llywelyn’s court, 1063",
        "-> battle-the-siege-of-rhuddlan.html | Owain Gwynedd and the Lord Rhys take Rhuddlan, 1167",
        "-> event-statute-of-rhuddlan.html | The Statute of Rhuddlan, 1284",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, king of all Wales",
        "-> town-rhuddlan.html | The town of Rhuddlan",
    ],
    cy=[
        "Saif Castell Rhuddlan ar lannau cochion afon Clwyd, uwchlaw’r morfa lle mae’r afon yn cwrdd â’r môr. Ychydig o lefydd yng Nghymru a welodd gymaint. Yn ôl traddodiad Cymru syrthiodd Caradog, brenin Gwynedd, ar y morfa hwnnw yn 798 OC, cadwodd Gruffudd ap Llywelyn, brenin Cymru gyfan, ei lys a’i longau yma, enillodd Owain Gwynedd a’r Arglwydd Rhys ef gyda’i gilydd yn 1167, a gwnaeth Llywelyn ap Gruffudd ei heddwch ag Edward I yma. Y castell a gododd Edward oedd y cyntaf o gestyll consentrig James o St George, ac yma y rhoddwyd Statud Rhuddlan.[[cite:g75-cpat-rhuddlan,rh-tay-1277,g24-cadw-rhuddlan-visit,g05-bowen-statutes]]",
        "|| Codwyd | 1277 hyd 1282, gan James o St George[[cite:rh-tay-1277,g05-cadw-rhuddlan]]",
        "|| Cost | £9,613 2s 8½c, y castell, y dref, y bont a’r afon ynghyd[[cite:rh-tay-cost]]",
        "|| Ward fewnol | Tua 43 metr wrth 43 metr, diemwnt ar bwyntiau’r cwmpawd[[cite:lp-rhuddlan-coflein,rh-tay-plan]]",
        "|| Yng ngofal | Cadw, sy’n ei alw’n Castell Rhuddlan yn y ddwy iaith[[cite:g11-cadw-names]]",
        "## Rhyd y lan goch",
        "Mae’r enw’n cyfuno rhudd a glan, oherwydd saif y dref yn uchel ar y clai coch uwchlaw’r afon. Tyfodd wrth y man isaf lle gellid croesi afon Clwyd ar droed, sydd hefyd y man uchaf y cyrhaedda’r llanw, ac o’r rhyd arweiniai llwybr dros y morfa.[[cite:g75-cpat-rhuddlan,rh-tay-early,rh-pen-battle]] Cyn bod y Rhyl na ffordd yr arfordir, roedd afon Clwyd a’i morfeydd yn cau’r ffordd ar hyd glannau’r gogledd i’r mynyddoedd, felly pwy bynnag a ddaliai’r rhyd a ddaliai ddrws Gwynedd.[[cite:rh-tay-early]]",
        "Roedd pobl yma ymhell cyn unrhyw gastell. Yn 2021 cafodd cloddio ar Fryn y Castell, ger Twtil, dros 300 o offer carreg a darganfyddiadau eraill o wersyll tua 9,000 oed, ac mae archaeolegwyr yn ei osod ochr yn ochr â’r safle hynaf o Oes Ganol y Cerrig sy’n hysbys yng Nghymru.[[cite:g72-bbc-rhuddlan-tools,heneb-meso]]",
        "I’r dwyrain o’r afon roedd cantref Tegeingl, un o bedwar cantref y Berfeddwlad, rhwng Conwy a Dyfrdwy.[[cite:g81-lloyd1-gwynedd,t3a-lloyd-tegeingl]] Am chwe chan mlynedd dyma lle yr ymladdwyd yr ymryson hir rhwng y Cymry a’r Saeson, a Rhuddlan oedd ei allwedd bob amser.[[cite:rh-tay-early]]",
        "## Morfa Rhuddlan, 796 OC",
        "Daw Rhuddlan i hanes gyda brwydr. Yn 796 OC, y flwyddyn y bu farw Offa o Fersia, ymladdwyd brwydr yn Rhuddlan, ‘bellum Rudglann’ yn yr annalau. Ddwy flynedd wedyn mae’r un annalau’n cofnodi i Garadog, brenin Gwynedd, gael ei ladd gan y Saeson, a chyfunodd traddodiad Cymru’r ddau yn un stori: syrthiodd Caradog ar Forfa Rhuddlan.[[cite:b3b-ac-rhuddlan,b3b-wcd-caradog,g75-cpat-rhuddlan]]",
        "Mae’r diwrnod yn byw mewn cerddoriaeth. Dywedir i’r hen alaw delyn ‘Morfa Rhuddlan’ gael ei llunio er cof am y rhai a syrthiodd, ac ysgrifennodd Thomas Pennant nad ‘buddugoliaethau yn unig yw testunau’r delyn’.[[cite:rh-pen-battle,t3a-lewis-rhuddlan]] Mae gan y frwydr ei thudalen ei hun isod.",
        "## Llys Gruffudd ap Llywelyn",
        "Ni adawodd y Cymry Ruddlan yn hir. Dywedir i Lywelyn ap Seisyll, brenin Gwynedd, godi cadarnle yma yn 1015, ac ysgrifennodd Pennant y dywedid mai ei waith ef oedd twmpath mawr Twtil.[[cite:g75-cpat-rhuddlan,t3a-lewis-rhuddlan,rh-pen-castle]] Aeth i’w fab Gruffudd ap Llywelyn, y mae Llyfr Llandaf yn ei alw’n frenin Cymru gyfan o un pen i’r llall.[[cite:g11-lloyd-gruffudd,k3-gruffudd-dwb]]",
        "I Ruffudd, sedd frenhinol â harbwr oedd Rhuddlan. Gorweddai ei longau’n ddiogel yn aber yr afon, yn barod i’w gludo i unrhyw borthladd yn ei deyrnas, ac oddi yma cliriodd ymsefydlwyr Seisnig o Degeingl cyn belled â Chlawdd Wat.[[cite:rh-lloyd2-court]] Dyma’r ganolfan, medd y llawlyfr swyddogol, y cyrchai ohoni i diroedd y Saeson hyd Groesoswallt a Wrecsam.[[cite:rh-tay-early]]",
        "Wedi’r Nadolig 1062 marchogodd yr Iarll Harold o Gaerloyw i Gaer a rhuthro am Ruddlan. Cafodd Gruffudd rybudd mewn pryd, aeth ar long islaw ei ragfuriau a llithro allan i’r môr drwy’r Foryd, rhyd y môr ar afon Clwyd, a’r cyfan a allai Harold ei wneud oedd llosgi ei neuaddau a’r llongau a adawyd ar ôl.[[cite:b3d-lloyd2-fall,b3d-asc-1063]] Mae gan y cyrch hwnnw, a’r rhyfel a’i dilynodd, eu tudalen eu hunain isod.",
        "## Twtil a Robert o Ruddlan",
        "Yn 1073, ar orchymyn y Brenin Gwilym, codwyd castell Normanaidd ar safle cadarnle Gruffudd a’i roi i Robert o Ruddlan, cefnder i’r Iarll Hugh o Gaer. Mae ei fwnt yn codi tua thrigain troedfedd uwchlaw’r afon o hyd, i’r de o’r castell carreg, a bu tŵr pren arno unwaith. Twtil yw enw Cadw arno.[[cite:rh-lloyd2-robert,rh-tay-norman,g11-cadw-names]]",
        "Ni chafodd Robert ei ddal mewn heddwch. Yn 1075 arweiniodd Gruffudd ap Cynan lu mawr i Ruddlan, cipio’r beili a’i losgi, a syrthiodd llawer o’r marchogion Ffrengig, a dim ond ychydig a ddihangodd i’r tŵr.[[cite:b3e-hgc-4,rh-lloyd2-robert]] Pan oedd Robert i ffwrdd yn 1088, cododd y Cymry, a dioddefodd Rhuddlan yn drwm. Bum mlynedd wedyn lladdwyd Robert ei hun ar y traeth dan y Gogarth, yn ymladd criwiau tair llong Gymreig.[[cite:rh-lloyd2-robert,g24-lloyd-degannwy]]",
        "Erbyn 1086 roedd bwrdeistref fechan wedi tyfu wrth y mwnt. Rhydd Llyfr Domesday iddi ddeunaw bwrdais, eglwys a bathdy, a chedwir ceiniogau arian a fathwyd yn Rhuddlan o deyrnasiad Gwilym I hyd deyrnasiad Harri III yn y casgliadau cenedlaethol.[[cite:rh-tay-norman,g11-lloyd-north]] Cyfrifir ceiniogau croes fer Rhuddlan, a fathwyd yn nyddiau’r tywysogion, yn ddarnau arian Cymreig. Mae un o oes y Brenin John, gan y bathwr Simond, yn darllen SIMOD ON RVLA, Simond o Ruddlan.[[cite:cn-besly-llanfaes,cn-pas-simond]]",
        "## Ei hennill yn ôl gan y tywysogion",
        "Yn y ddeuddegfed a’r drydedd ganrif ar ddeg newidiodd y castell ddwylo dro ar ôl tro, a bob tro cipiodd y Cymry ef yn ôl.[[cite:rh-tay-norman,b3f-lloyd-1150]] Tua 1150 cipiodd Owain Gwynedd Ruddlan a’i wneud ei hun yn feistr ar Degeingl.[[cite:b3f-lloyd-1150]]",
        "Yn 1157 daeth Harri II â byddin fawr. Ymosododd meibion Owain, Dafydd a Chynan, ar y brenin yn y coed, a phrin y dihangodd Harri. Wedyn roedd ffordd y brenin yn glir i Ruddlan, ac yn yr heddwch gwnaeth ef yn gaer frenhinol ar y ffin.[[cite:g04-bj-1155,rh-lloyd2-1157]] Ddeng mlynedd wedyn bu Owain, ei frawd Cadwaladr a’r Arglwydd Rhys o Ddeheubarth yn gwarchae arno am dri mis, a’i gipio a’i losgi, ‘er clod i’r Cymry’.[[cite:b3f-brut-1167,b3f-lloyd-1165]] Mae gan y gwarchae hwnnw ei dudalen ei hun isod.",
        "Daeth Rhuddlan yn sedd i dywysog o Gymro unwaith eto. Yng ngwanwyn 1188 daeth Gerallt Gymro a’r Archesgob Baldwin ar hyd yr arfordir a chyrraedd ‘Rhuddlan, castell ardderchog ar afon Clwyd, eiddo Dafydd, mab hynaf Owain’, lle croesawodd Dafydd ab Owain Gwynedd hwy’n hael am y noson.[[cite:rh-gerald-1188,g04-dwb-dafyddab]]",
        "Enillodd Llywelyn ab Iorwerth, Llywelyn Fawr, ef eto. Yn 1212 adferodd y Berfeddwlad gyfan ond Rhuddlan a Degannwy, ac yn gynnar yn 1213 cipiodd y ddau gastell hynny hefyd, a ‘llenwi cwpan buddugoliaeth Llywelyn i’r ymylon’.[[cite:b3f-lloyd-1212,rh-lloyd2-1213,cn-brut-rhuddlan1213]]",
        "Yn haf sych 1241 gorymdeithiodd Harri III dros forfa mawr Rhuddlan, a daeth Dafydd ap Llywelyn i delerau ag ef ar lan afon Elwy gerllaw. Cododd Harri gastell newydd yn Niserth i gymryd lle Rhuddlan.[[cite:rh-lloyd2-1241]] Ar ddiwedd 1256 galwodd gwŷr y Pedwar Cantref Lywelyn ap Gruffudd i’w cymorth, ac o fewn wythnos roedd wedi dwyn Gwynedd yn ôl i’w hen derfynau.[[cite:rh-lloyd2-1256,g24-cpat-flint]]",
        "## Castell Edward",
        "Yn 1277 daeth Edward I yn erbyn Llywelyn ap Gruffudd. Cyrhaeddodd Gaer ar 16 Gorffennaf, aeth ymlaen i’r Fflint, a thua 22 Awst symudodd ei bencadlys i Ruddlan, gyda llongau’r Pum Porthladd wrth ei ochr.[[cite:rh-tay-1277]] Torrwyd ffordd drwy’r fforestydd, cymerwyd cynhaeaf Môn, a daeth Llywelyn, a’i gefn at y wal y tu ôl i afon Conwy, i delerau. Ar galan gaeaf daeth at y brenin yn Rhuddlan a gwneud ei heddwch.[[cite:cw-morris-1277,cw-brut-1277]] Yn ôl y cytundeb roedd i dyngu llw o ffyddlondeb yn Rhuddlan.[[cite:cw-rymer-1277]]",
        "Dechreuodd y gwaith ar gastell newydd, ychydig i’r gogledd-orllewin o fwnt Robert, ar unwaith. Mae’r taliadau’n dechrau ar 14 Medi 1277 ac yn rhedeg yn ddi-dor hyd fis Mawrth 1282.[[cite:rh-tay-1277,ha-tay-rhud]] Ei brif saer maen oedd James o St George, a ddysgodd ei grefft yn codi cestyll i Iarllod Savoy, ac a aeth ymlaen i godi Conwy, Caernarfon, Harlech a Biwmares.[[cite:rh-tay-1277,ha-tay-rhud]]",
        "Daethpwyd â dynion o bell. Daeth cloddwyr o Swydd Efrog, Swydd Lincoln, Swydd Gaerhirfryn, Swydd Warwick a Swydd Gaerlŷr, ac roedd o leiaf un fintai ohonynt yno dan orfod. Daeth seiri maen a seiri coed o Lincoln, Nottingham, Caerloyw a Rhydychen.[[cite:rh-tay-1277]] Treuliodd y brenin a’r frenhines wythnos yma yn 1278, a’r mis Medi hwnnw cyfarfu Edward a Llywelyn ger Rhuddlan, fis cyn i’r tywysog briodi Eleanor de Montfort yng Nghaerwrangon.[[cite:rh-tay-1277,rh-lloyd2-1278]]",
        "## Y castell diemwnt",
        "Castell o furiau o fewn muriau yw Rhuddlan. Sgwâr wedi’i osod ar ei gornel, diemwnt, yw’r ward fewnol, â phorthdy mawr dau dŵr wrth y corneli dwyreiniol a gorllewinol a thŵr crwn unigol i’r gogledd a’r de. O’i chwmpas rhed mur allanol isel, fel y gallai dynion ar y ddau fur saethu yr un pryd, ac o gwmpas hwnnw ffos lydan â wyneb carreg, yn agored i’r afon yn ei phen isaf.[[cite:rh-tay-plan,g05-cadw-rhuddlan]]",
        "Dywed y llawlyfr swyddogol mai ‘cymesuredd ac unffurfiaeth yw nodau’r cynllun cyfan … i raddau na welwyd mewn amddiffynfeydd yn yr ynysoedd hyn ers oes y Rhufeiniaid’.[[cite:rh-tay-plan]] Mae’r llenfuriau’n naw troedfedd o drwch. Y tu mewn safai Neuadd y Brenin, Neuadd y Frenhines, y ceginau a’r capel, oll o bren â thoeau estyll, ac mae ffynnon tua hanner can troedfedd o ddyfnder yn dal ger canol y cwrt.[[cite:rh-tay-plan]]",
        "Daeth y garreg o’r ardal. Mae’r cyrsiau isaf o dywodfaen porffor tywyll o Bont-yr-allt-goch ger Llanelwy, a brynwyd gan un o ganoniaid Llanelwy, ac mae’r un garreg i’w gweld yn yr eglwys gadeiriol. Daeth calchfaen llwyd y muriau o Ddyserth neu’r Faenol efallai.[[cite:rh-tay-stone]] Gwyddai Pennant am un tŵr fel Tŵr y Silod ac un arall fel Tŵr y Brenin.[[cite:rh-pen-castle]]",
        "## Troi’r afon",
        "Mae Rhuddlan yn y tir, ac roedd Edward am i’w gastell gael ei fwydo o’r môr beth bynnag a ddigwyddai ar y tir. Felly sythwyd a dyfnhawyd afon Clwyd am dros ddwy filltir, i roi sianel ddofn i longau o’r môr at furiau’r castell.[[cite:g19-cadw-rhuddlan-2017,g24-cadw-rhuddlan-visit]] Mae’r cyfrifon, o Dachwedd 1277 hyd Dachwedd 1280, yn ei galw ‘y ffos fawr sy’n arwain o’r môr at y castell’. Aeth ei chost, £755 5s 3c, i gyd ar gyflogau, tua saith deg saith o ddynion yn cloddio chwe diwrnod yr wythnos am dair blynedd.[[cite:rh-tay-river]]",
        "Dyna pam mae’r afon yn dal i redeg bron yn syth o Ruddlan i’r môr. Gallai llong angori ar benllanw wrth Borth y Doc dan Dŵr Gillot, ac yn rhyfel 1282 cymerodd Rhuddlan le Caer fel y brif ganolfan ar dir a môr.[[cite:rh-tay-river,rh-tay-plan]] Costiodd yr holl waith, castell, tref, pont ac afon, £9,613 2s 8½c.[[cite:rh-tay-cost,g05-cadw-rhuddlan-more]]",
        "## Y dref newydd",
        "Wrth ochr y castell gosododd Edward fwrdeistref newydd. Mae Stryd Fawr, Stryd yr Eglwys, Stryd y Castell, Stryd y Senedd a Stryd y Gwindy yn dal i ddilyn y llinellau a dynnwyd yn 1278, a gwarchodid y dref gan glawdd a ffos â ffens bren, nid gan fur carreg erioed.[[cite:rh-tay-town,g24-cadw-rhuddlan-visit]] Gwnaeth ei siarter gwnstabl y castell yn faer.[[cite:rh-pen-town]]",
        "Gobeithiai Edward wneud Rhuddlan yn ddinas eglwys gadeiriol. Yn 1281 gofynnodd i’r pab symud esgobaeth Llanelwy yma, gan gynnig safle a mil o farciau at eglwys gadeiriol newydd, ond ni ddaeth dim ohono.[[cite:rh-tay-cost,t3a-lewis-rhuddlan]] Roedd gan y brodyr Dominicaidd dŷ yn yr hen dref eisoes, a sefydlwyd erbyn 1258, ac yn 1277 rhoddodd y brenin arian iddynt i wydro ffenestri eu heglwys.[[cite:rh-tay-friary]]",
        "## Rhyfel 1282 a Statud 1284",
        "Ym mis Mawrth 1282 cododd Dafydd ap Gruffudd a chipio Penarlâg mewn ymosodiad liw nos, ac yn fuan roedd y Pedwar Cantref i gyd dan arfau. Peidiodd y gwaith adeiladu yn Rhuddlan yr union fis hwnnw, ond daliodd y Fflint a Rhuddlan.[[cite:b3g-morris-1282a,rh-tay-1277]] Am weddill y rhyfel Rhuddlan oedd canolfan Edward. Prynwyd coed a chychod at ei bont i Fôn yma, ac ym mis Ionawr 1283 talodd y frenhines yn Rhuddlan y negeswyr a ddaeth â’r newydd fod Dolwyddelan wedi syrthio.[[cite:b3g-morris-moelydon,b3g-morris-dolwyddelan]]",
        "Ar 25 Mehefin 1283, yn Rhuddlan, gwnaeth Edward rodd i’r dynion a ddaethai â’r Groes Naid ato, crair y Wir Groes a fu’n eiddo i Lywelyn ac i dywysogion Cymru o’i flaen.[[cite:cw-rymer-1283,cn-friends-1943]] Cadwyd Dafydd, y tywysog olaf, yma, medd Pennant, cyn ei ddiwedd yn Amwythig.[[cite:rh-pen-castle]]",
        "Yn 1284, ar Sul Canol y Grawys, rhoddwyd Statud Cymru yn Rhuddlan. Trodd diroedd y tywysogion yn siroedd dan swyddogion Seisnig, ond cadwodd gyfraith Cymru mewn llawer achos a chadw rhannu tir rhwng meibion. Sefydlodd drefn lywodraeth a barhaodd hyd y 1530au.[[cite:g05-bowen-statutes,g05-cadw-rhuddlan-more,g19-cadw-rhuddlan-2017]] Mae ganddi ei thudalen ei hun isod. Mae carreg gerfiedig ar Dŷ’r Senedd yn y dref yn ei chofio o hyd.[[cite:g19-cadw-parliamenthouse]]",
        "## Madog a Glyndŵr",
        "Buan y clywodd y castell y Cymry eto. Pan gododd Madog ap Llywelyn yn 1294, achubwyd Rhuddlan dim ond am i Reginald de Grey daflu milwyr i mewn iddi mewn pryd.[[cite:g19-morris-1294]] Ym mis Awst 1399 daethpwyd â’r Brenin Rhisiart II, wedi’i ddal ar ffordd yr arfordir, i Ruddlan ac yna i’r Fflint, lle daeth Harri Bolingbroke ato.[[cite:rh-bradley-1399]]",
        "Flwyddyn yn ddiweddarach cyhoeddwyd Owain Glyndŵr yn Dywysog Cymru. Wedi ei ergyd gyntaf yn Rhuthun ar 18 Medi 1400, trawodd ei wŷr Ddinbych, Rhuddlan, y Fflint, Penarlâg a threfi eraill y ffin y naill ar ôl y llall, a’r cyfan erbyn 23 Medi.[[cite:g31-ogs-1400,b3h-ogs-1400]] Anrheithiwyd y dref, ond daliodd y castell.[[cite:g05-cadw-rhuddlan-more]] Yn 1403 roedd Rhuddlan yn un o’r cestyll brenhinol dan bwysau mawr gan Owain, a’r flwyddyn honno dinistriwyd y dref, er i’r castell aros yn nwylo’r Saeson.[[cite:rh-bradley-1403,g75-cpat-rhuddlan]]",
        "## Y Rhyfel Cartref a’r adfail",
        "Yn y Rhyfel Cartref daliwyd Rhuddlan dros y brenin. Yn 1646 Conwy, Dinbych, Rhuddlan a Harlech oedd y llefydd olaf yn y gogledd a ddaliai allan, a’r cyfan dan warchae.[[cite:ha-phil-1646,lr2-phil-conwy]] Ysgrifennodd Pennant i’r Cadfridog Mytton ei gipio ym mis Gorffennaf 1646.[[cite:rh-pen-castle]] Yna pleidleisiodd Tŷ’r Cyffredin i’w wneud yn ddiwerth, ac ym mis Mai 1648 cymerodd Roger Hanmer, yr Uchel Siryf, ofal ‘y dymchwel’. Pan ddaeth y Bardd Dŵr John Taylor yn 1652, cafodd ‘gastell wedi’i ysgwyd gan wynt a rhyfel’.[[cite:rh-tay-later,lp-rhuddlan-coflein]]",
        "## Ymweld heddiw",
        "Yn 1944 rhoddodd y Llyngesydd Rowley-Conwy, yr âi ei deulu’n ôl at Henry de Conwy, cwnstabl yma ar ddechrau’r bymthegfed ganrif, yr adfeilion a Thwtil yng ngofal y wladwriaeth. Dechreuodd y gwaith o’u cadw yn 1947, cliriwyd y ffosydd a dod â’r cyrtiau’n ôl i’w hen lefel.[[cite:rh-tay-later]] Heddiw mae’r castell yng ngofal Cadw, sy’n defnyddio’i enw Cymraeg yn Saesneg hefyd.[[cite:g11-cadw-names,g24-cadw-rhuddlan-visit]]",
        "Cerddwch o gwmpas y ffos at yr afon a gallwch weld y doc lle dôi llongau Edward i mewn, a llinell syth afon Clwyd yn rhedeg i’r môr. Yna edrychwch tua’r de at dwmpath Twtil, ar safle llys Gruffudd ap Llywelyn yn ôl traddodiad, ac edrychwch yn ôl dros y morfa lle syrthiodd Caradog yn ôl traddodiad Cymru. Mae deuddeg can mlynedd o hanes Cymru yn yr un olygfa honno.[[cite:rh-tay-river,rh-tay-norman,g75-cpat-rhuddlan]]",
        "## Rhagor am Ruddlan",
        "-> battle-morfa-rhuddlan.html | Brwydr Morfa Rhuddlan, 796 OC",
        "-> battle-harolds-war-on-gruffudd-ap-llywelyn.html | Cyrch Harold ar lys Gruffudd ap Llywelyn, 1063",
        "-> battle-the-siege-of-rhuddlan.html | Owain Gwynedd a’r Arglwydd Rhys yn cipio Rhuddlan, 1167",
        "-> event-statute-of-rhuddlan.html | Statud Rhuddlan, 1284",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, brenin Cymru gyfan",
        "-> town-rhuddlan.html | Tref Rhuddlan",
    ],
)
