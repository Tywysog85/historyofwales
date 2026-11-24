"""Castell Dolwyddelan: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole
Dolwyddelan set (the castle, the fall of 1283, Llywelyn Fawr, "Llywelyn Fawr supreme" and "Dafydd fights on") are all
kept here, prefix dw-. Told proudly as a castle of the princes of Gwynedd (EDITORIAL.md)."""
from person_long_common import src
from refs import B, P

LONG, CITES = {}, {}

_ARCH = "https://archive.org/details/"


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


# ---------------------------------------------------------------- reading-list entries for the set
WYNN_GWYDIR = (P, "Sir John Wynn", "The History of the Gwydir Family", "ed. Askew Roberts and W. W. E. Wynne, Oswestry, 1878",
               "Written about 1600 by the grandson of Maredudd ab Ieuan, who lived in Dolwyddelan Castle about 1490.",
               "Wedi’i hysgrifennu tua 1600 gan ŵyr Maredudd ab Ieuan, a fu’n byw yng Nghastell Dolwyddelan tua 1490.")
PENNANT_TOURS = (B, "Thomas Pennant", "Tours in Wales", "ed. John Rhys, Caernarvon, 1883 (first published 1778–83)",
                 "The great eighteenth-century traveller’s visit to Dolwyddelan, Penamnen and Gwydir.",
                 "Ymweliad y teithiwr mawr o’r ddeunawfed ganrif â Dolwyddelan, Penamnen a Gwydir.")
MORRIS_WARS = (B, "John E. Morris", "The Welsh Wars of Edward I", "Clarendon Press, Oxford, 1901",
               "The wars of 1277, 1282–83 and 1294–95, told from the pay rolls and letters.",
               "Rhyfeloedd 1277, 1282–83 a 1294–95, o’r rholiau cyflog a’r llythyrau.")
ANNALES = (P, "John Williams ab Ithel (ed.)", "Annales Cambriae", "Rolls Series, 1860",
           "The Latin annals of Wales, kept year by year until 1288.",
           "Blwyddnodion Lladin Cymru, a gadwyd flwyddyn wrth flwyddyn hyd 1288.")

# ---------------------------------------------------------------- the sources (dw-)
CITES["dw-wynn-iorwerth"] = _s(
    "Wynn, Gwydir", "Wynn, Gwydir",
    "The History of the Gwydir Family, p. 15 and note",
    "Sir John Wynn (written about 1600; ed. Askew Roberts and W. W. E. Wynne, Oswestry, 1878), Internet Archive",
    "Syr John Wynn (ysgrifennwyd tua 1600; gol. Askew Roberts a W. W. E. Wynne, Croesoswallt, 1878), Internet Archive",
    ("Iorwerth Drwyndwn, eldest son of Owain Gwynedd by Gwladus daughter of Llywarch ap Trahaearn, had for his part of his "
     "father’s inheritance the hundreds of Nanconwy and Ardudwy; ‘He dwelled at the castle of Dolwyddelan, where it is thought "
     "credible his son Llewelyn the Great, or prince Llewelyn, was borne, whose mother was Maryett the daughter of Madog ap "
     "Meredydd prince of Powys’. An editor’s note records a charter of Llywelyn son of Gruffudd, ‘Prince of Wales and Lord of "
     "Snaudon’, dated at Dolwyddelan on the Thursday before the feast of St Lawrence (Record of Caernarvon, p. 211).",
     "Cafodd Iorwerth Drwyndwn, mab hynaf Owain Gwynedd o Wladus ferch Llywarch ap Trahaearn, gantrefi Nanconwy ac Ardudwy yn "
     "rhan o etifeddiaeth ei dad; ‘Trigai yng nghastell Dolwyddelan, lle credir yn gredadwy y ganed ei fab Llywelyn Fawr, y "
     "tywysog Llywelyn, a’i fam oedd Marared ferch Madog ap Maredudd tywysog Powys’. Mae nodyn golygydd yn cofnodi siarter "
     "gan Lywelyn ap Gruffudd, ‘Tywysog Cymru ac Arglwydd Eryri’, wedi’i dyddio yn Nolwyddelan ar y dydd Iau cyn gŵyl San "
     "Lawrens (Record of Caernarvon, t. 211)."),
    url=_ARCH + "cu31924029787490")

CITES["dw-wynn-maredudd"] = _s(
    "Wynn, Gwydir", "Wynn, Gwydir",
    "The History of the Gwydir Family, pp. 73–77",
    "Sir John Wynn (written about 1600; ed. Askew Roberts and W. W. E. Wynne, Oswestry, 1878), Internet Archive",
    "Syr John Wynn (ysgrifennwyd tua 1600; gol. Askew Roberts a W. W. E. Wynne, Croesoswallt, 1878), Internet Archive",
    ("Maredudd ab Ieuan ap Robert, minded not to go back to the feuds of Eifionydd, bought a lease of ‘the castle and frithes "
     "of Dolwyddelan’ from the executors of Sir Ralph Berkinnet of Cheshire, chamberlain of North Wales, whose lease from "
     "Richard III had been excepted from Henry VII’s act of resumption; he moved his dwelling to the castle, ‘which at that "
     "time was in part thereof habitable’, where Hywel ap Ieuan ap Rhys Gethin, ‘captaine of the countrey’, had dwelt early "
     "in Edward IV’s reign; Hywel, driven to Ireland by Dafydd ap Siencyn, came home in summer with all his followers clad in "
     "green, and those who saw them said they were the fairies; after Owain Glyndŵr’s wars green grass grew on the market place "
     "of Llanrwst and deer fled into the churchyard; in the Wars of the Roses Dafydd ap Siencyn held the rock of Carreg y "
     "Gwalch for Lancaster; Maredudd moved about his twenty-fourth year, early in Henry VII’s reign, saying ‘that he had rather "
     "fight with outlawes and thieves, than with his owne blood and kindred’.",
     "Prynodd Maredudd ab Ieuan ap Robert, rhag mynd yn ôl i gynhennau Eifionydd, les ‘castell a ffriddoedd Dolwyddelan’ gan "
     "ysgutorion Syr Ralph Berkinnet o Swydd Gaer, siambrlen Gogledd Cymru, y cadwyd ei les gan Risiart III rhag deddf "
     "adfeddiannu Harri VII; symudodd i fyw i’r castell, a oedd ‘ar y pryd yn rhannol gyfannedd’, lle buasai Hywel ap Ieuan "
     "ap Rhys Gethin, ‘capten y wlad’, yn byw ar ddechrau teyrnasiad Edward IV; dychwelodd Hywel, a yrrwyd i Iwerddon gan "
     "Ddafydd ap Siencyn, yn yr haf gyda’i holl ddilynwyr mewn gwyrdd, a dywedai’r rhai a’u gwelodd mai’r tylwyth teg oeddynt; "
     "wedi rhyfeloedd Owain Glyndŵr tyfai glaswellt ar sgwâr marchnad Llanrwst a ffoai ceirw i’r fynwent; yn Rhyfeloedd y "
     "Rhosynnau daliodd Dafydd ap Siencyn graig Carreg y Gwalch dros Lancaster; symudodd Maredudd tua’i bedwaredd flwydd ar "
     "hugain, ar ddechrau teyrnasiad Harri VII, gan ddweud y byddai’n well ganddo ymladd ag herwyr a lladron nag â’i waed a’i "
     "dylwyth ei hun."),
    url=_ARCH + "cu31924029787490")

CITES["dw-wynn-penamnen"] = _s(
    "Wynn, Gwydir", "Wynn, Gwydir",
    "The History of the Gwydir Family, pp. 80–84 and notes",
    "Sir John Wynn (written about 1600; ed. Askew Roberts and W. W. E. Wynne, Oswestry, 1878), Internet Archive",
    "Syr John Wynn (ysgrifennwyd tua 1600; gol. Askew Roberts a W. W. E. Wynne, Croesoswallt, 1878), Internet Archive",
    ("After living some years at Dolwyddelan castle, Maredudd built the house of Penamnen, ‘the principal best ground in "
     "Dolwyddelan’, and moved the church from Bryn y Bedd to its present place and built it new; by a glass window it seemed "
     "built in 1512; ‘The church, which is very strongly built, the castle, and his house of Penanmen stand three square, like "
     "a trivett, either a mile distant from each other’, for he needed ‘diverse places of retreat’; going to church he left "
     "the house guarded, and a watchman at the Garreg big, and went with ‘twenty tall archers’; he settled tall and able men "
     "in the empty holdings, until he could make ‘seven score tall bowmen’, each with a jacket, a steel cap, a short sword and "
     "dagger and his bow and arrows; he later bought Gwydir and died there on 18 March 1525, aged about sixty-five, and was "
     "buried in the church he had built at Dolwyddelan; his will of 1525 left Gwydir and his lands in Nantconwy, Dolwyddelan and "
     "Llanfrothen to his son John Wynn; his brass, kneeling in armour, is in Dolwyddelan church (p. xiv).",
     "Wedi byw rhai blynyddoedd yng nghastell Dolwyddelan, cododd Maredudd dŷ Penamnen, ‘y tir gorau yn Nolwyddelan’, a "
     "symudodd yr eglwys o Fryn y Bedd i’w lle presennol a’i chodi o’r newydd; yn ôl ffenestr wydr fe’i codwyd yn 1512; "
     "‘Saif yr eglwys, sydd wedi’i chodi’n gryf iawn, y castell a’i dŷ ym Mhenamnen yn dri sgwâr, fel trybedd, filltir oddi "
     "wrth ei gilydd’, am fod angen ‘amryw fannau i encilio iddynt’; wrth fynd i’r eglwys gadawai warchodlu yn y tŷ, a gwyliwr "
     "ar y Garreg Big, ac âi gydag ugain o saethwyr bwa hir tal; gosododd wŷr tal a galluog yn y daliadau gwag, nes y gallai godi ‘saith "
     "ugain o saethwyr bwa hir tal’, pob un â siaced, cap dur, cleddyf byr a dagr a’i fwa a’i saethau; prynodd Wydir wedyn a bu "
     "farw yno ar 18 Mawrth 1525, tua phump a thrigain oed, a’i gladdu yn yr eglwys a gododd yn Nolwyddelan; gadawodd yn ei "
     "ewyllys Wydir a’i diroedd yn Nanconwy, Dolwyddelan a Llanfrothen i’w fab John Wynn; mae ei bres, yn penlinio mewn arfwisg, "
     "yn eglwys Dolwyddelan (t. xiv)."),
    url=_ARCH + "cu31924029787490")

CITES["dw-wynn-1878"] = _s(
    "Wynn, Gwydir, 1878", "Wynn, Gwydir, 1878",
    "The History of the Gwydir Family: dedication and preface",
    "Sir John Wynn, ed. Askew Roberts and W. W. E. Wynne (Oswestry, 1878), Internet Archive",
    "Syr John Wynn, gol. Askew Roberts a W. W. E. Wynne (Croesoswallt, 1878), Internet Archive",
    ("The edition is dedicated to Clementina, Baroness Willoughby de Eresby, ‘the representative of the old Gwydir stock and "
     "the owner of the estate’; the preface says that no work on North Wales has been more esteemed for centuries, that many "
     "made fair copies of the manuscript, and that it was first printed by Daines Barrington in 1770.",
     "Cyflwynir yr argraffiad i Clementina, y Farwnes Willoughby de Eresby, ‘cynrychiolydd hen dras Gwydir a pherchennog yr "
     "ystad’; dywed y rhagair na fu’r un gwaith ar Ogledd Cymru yn uwch ei barch ers canrifoedd, i lawer wneud copïau teg o’r "
     "llawysgrif, ac i Daines Barrington ei hargraffu gyntaf yn 1770."),
    url=_ARCH + "cu31924029787490")

CITES["dw-pennant"] = _s(
    "Pennant, Tours", "Pennant, Teithiau",
    "Tours in Wales, vol. II, pp. 293–296",
    "Thomas Pennant (1778–83; ed. John Rhys, Caernarvon, 1883), Internet Archive",
    "Thomas Pennant (1778–83; gol. John Rhys, Caernarfon, 1883), Internet Archive",
    ("Dolwyddelan castle stands in a rocky valley watered by the Lledr, under ‘the great bending mountain Siabod’, on a high rock "
     "precipitous on one side; two square towers, one forty feet by twenty-five and the other thirty-one by twenty, each "
     "formerly of three floors, of ‘the shattery stone of the country; yet well squared, the masonry good, and the mortar "
     "hard’, with the castle yard between; ‘founded by some of our princes’; Pennant wrote that the Welsh needed few castles, "
     "for nature had made fortifications in the rocks and mountains; ‘Jorwerth Drwyndwn made this place his residence; and "
     "here is said to have been born his son, Llewelyn the Great’; Gruffudd ap Tudur, constable under Edward I, had forty marks "
     "a year paid at the exchequer at Caernarfon; Maredudd ab Ieuan bought the lease, moved there from Eifionydd, built "
     "Penamnen a mile away, kept a watchman on the rock Carreg y Big, and ended ‘his useful life in 1525’; the small church, "
     "once belonging to the priory of Beddgelert, holds a monument to the family.",
     "Saif castell Dolwyddelan mewn dyffryn creigiog a ddyfrheir gan y Lledr, dan ‘fynydd mawr crwm Siabod’, ar graig uchel "
     "serth ar un ochr; dau dŵr sgwâr, un yn ddeugain troedfedd wrth bump ar hugain a’r llall yn un ar ddeg ar hugain wrth "
     "ugain, pob un â thri llawr gynt, o ‘gerrig chwalog y wlad; ond wedi’u sgwario’n dda, y gwaith maen yn dda a’r morter yn "
     "galed’, gyda buarth y castell rhyngddynt; ‘wedi’i sefydlu gan rai o’n tywysogion’; ysgrifennodd Pennant mai ychydig o "
     "gestyll oedd eu hangen ar y Cymry, gan fod natur wedi codi amddiffynfeydd yn y creigiau a’r mynyddoedd; ‘Gwnaeth Iorwerth "
     "Drwyndwn y lle hwn yn gartref iddo; a dywedir mai yma y ganed ei fab, Llywelyn Fawr’; cafodd Gruffudd ap Tudur, cwnstabl "
     "dan Edward I, ddeugain marc y flwyddyn yn nhrysorlys Caernarfon; prynodd Maredudd ab Ieuan y les, symud yno o Eifionydd, "
     "codi Penamnen filltir i ffwrdd, cadw gwyliwr ar graig Carreg y Big, a gorffen ‘ei fywyd defnyddiol yn 1525’; mae yn yr "
     "eglwys fach, a fu’n eiddo i briordy Beddgelert, gofeb i’r teulu."),
    url=_ARCH + "toursinwales02penn")

CITES["dw-lynch"] = _s(
    "Lynch, on Castles of Wales", "Lynch, ar Castles of Wales",
    "Dolwyddelan Castle",
    "Frances Lynch (1995), on Jeffrey L. Thomas’s Castles of Wales (castlewales.com)",
    "Frances Lynch (1995), ar Castles of Wales gan Jeffrey L. Thomas (castlewales.com)",
    ("There is no evidence of building on the present site before the early thirteenth century, when the area came under "
     "Llywelyn’s control; the site covers two routes into Snowdonia; it stayed an important stronghold of Llywelyn ap Gruffudd, "
     "and was taken by the English on 18 January 1283, a turning point of the campaign; Edward repaired and garrisoned it with "
     "men in white tunics, and kept a military presence there until 1290, though his long-term rule relied on centres reached "
     "by sea; rock-cut ditches with counterscarp banks, and a wooden bridge at the north-east; the keep of Llywelyn ap Iorwerth "
     "was at first two storeys, its great room with a large fireplace, a latrine and a steep roof, its first-floor door "
     "defended by a drawbridge at the top of the outer stairs; the west tower, with the only imported sandstone on the site, is "
     "believed to be Edward I’s; Maredudd ab Ieuan, leasing it in 1488, added a third storey to the keep and an outside stair "
     "to the west tower; the nineteenth-century restoration recreated floors, walls and battlements and a row of projecting "
     "stone beams.",
     "Nid oes tystiolaeth o adeiladu ar y safle presennol cyn dechrau’r drydedd ganrif ar ddeg, pan ddaeth yr ardal dan "
     "reolaeth Llywelyn; mae’r safle’n gwarchod dwy ffordd i mewn i Eryri; parhaodd yn gadarnle pwysig i Lywelyn ap Gruffudd, "
     "a chipiwyd ef gan y Saeson ar 18 Ionawr 1283, trobwynt yn yr ymgyrch; trwsiodd Edward ef a’i lenwi â milwyr mewn "
     "tiwnigau gwyn, a chadw milwyr yno hyd 1290, er mai ar ganolfannau y gellid eu cyrraedd o’r môr y dibynnai ei reolaeth "
     "hir; ffosydd wedi’u torri yn y graig gyda glannau gwrthsgarp, a phont bren yn y gogledd-ddwyrain; deulawr oedd gorthwr "
     "Llywelyn ab Iorwerth i ddechrau, a’i ystafell fawr â lle tân mawr, tŷ bach a tho serth, a phont godi ar ben y grisiau "
     "allanol yn gwarchod ei ddrws ar y llawr cyntaf; credir mai Edward I a gododd y tŵr gorllewinol, gyda’r unig dywodfaen "
     "o bell ar y safle; ychwanegodd Maredudd ab Ieuan, a gymerodd les arno yn 1488, drydydd llawr i’r gorthwr a grisiau allanol "
     "i’r tŵr gorllewinol; ail-greodd adferiad y bedwaredd ganrif ar bymtheg loriau, muriau a bylchfuriau a rhes o drawstiau "
     "carreg."),
    url="https://www.castlewales.com/dolw.html")

CITES["dw-cadw-visit"] = dict(
    short=("Cadw", "Cadw"), t="Castell Dolwyddelan (visitor page)",
    by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
    note=("‘Dolwyddelan is as Welsh as the rugged mountains of Eryri (Snowdonia) that provide its spectacular backdrop’; a lasting "
          "memorial to Llywelyn the Great, ‘the undisputed ruler of Gwynedd from 1201 to his death in 1240’; after it fell in 1283 "
          "Edward gave the garrison white tunics for winter war, raised the keep, built a new tower and installed a siege engine "
          "with stone balls; a romantic ruin popular with artists by the early nineteenth century, then given battlements by Lord "
          "Willoughby de Eresby; the inside is open from April to September on Fridays, Saturdays, Sundays and bank holidays, "
          "10am to 4pm, and seen from outside on other days; no car park of its own, but a layby on the A470 about 500 m to the "
          "east, a walk of about fifteen minutes by farm tracks and small wooden bridges, and a steep stone stair to the wall walks; "
          "the railway station of Dolwyddelan, on the line from Llandudno to Blaenau Ffestiniog, is 2 km away.",
          "‘Mae Dolwyddelan mor Gymreig â mynyddoedd garw Eryri sy’n gefndir ysblennydd iddo’; cofeb barhaol i Lywelyn Fawr, "
          "‘rheolwr diamheuol Gwynedd o 1201 hyd ei farw yn 1240’; wedi iddo syrthio yn 1283 rhoddodd Edward diwnigau gwyn i’r "
          "garsiwn ar gyfer rhyfel gaeaf, codi’r gorthwr yn uwch, adeiladu tŵr newydd a gosod peiriant gwarchae â pheli carreg; "
          "adfail rhamantus a hoffai’r arlunwyr erbyn dechrau’r bedwaredd ganrif ar bymtheg, yna cafodd fylchfuriau gan yr "
          "Arglwydd Willoughby de Eresby; mae’r tu mewn ar agor o Ebrill i Fedi ar ddyddiau Gwener, Sadwrn, Sul a gwyliau banc, "
          "10am i 4pm, a gellir ei weld o’r tu allan ar ddyddiau eraill; dim maes parcio iddo’i hun, ond cilfan ar yr A470 tua 500 m "
          "i’r dwyrain, taith gerdded o tua chwarter awr ar hyd llwybrau fferm a phontydd pren bach, a grisiau carreg serth i’r "
          "llwybrau ar ben y muriau; mae gorsaf reilffordd Dolwyddelan, ar y lein o Landudno i Flaenau Ffestiniog, 2 km i ffwrdd."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-dolwyddelan", lang="en")

CITES["dw-morris-1277"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, ch. III, p. 134",
    "John E. Morris (Oxford: Clarendon Press, 1901), Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901), Internet Archive",
    ("In August 1277, with Edward at Deganwy, Llywelyn ‘was now at bay to defend his inner mountain citadel’: the Conwy covered "
     "his front, the heights of Penmaenmawr were behind him, and ‘further away to his right and rear the castle of "
     "Dolwyddelan, guarding the upper Vale of Conway, and the great mountain of Snowdon itself’.",
     "Ym mis Awst 1277, ac Edward yn Negannwy, roedd Llywelyn ‘bellach yn sefyll i amddiffyn ei gaer fynyddig fewnol’: "
     "Afon Conwy o’i flaen, uchelderau Penmaen-mawr y tu ôl iddo, ac ymhellach ar y dde a’r tu cefn ‘gastell Dolwyddelan, yn "
     "gwarchod rhan uchaf Dyffryn Conwy, a mynydd mawr yr Wyddfa ei hun’."),
    url=_ARCH + "welshwarsofedwar00morr")

CITES["dw-morris-1283"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, ch. V, pp. 188–191",
    "John E. Morris (Oxford: Clarendon Press, 1901), Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901), Internet Archive",
    ("After Llywelyn’s death Dafydd ‘is said to have called a Parliament of Welsh to Denbigh’; if it met after Llywelyn’s death "
     "it must have been ‘to some other place, say Dolwyddelan’; in January 1283 the army crossed from the Clwyd by Llangernyw, "
     "made a base at Betws-y-Coed and laid siege to Dolwyddelan, avoiding the tidal estuary of the Conwy and able to work "
     "afterwards down the left bank; Otto de Grandison’s division in Anglesey was too far off to join, but could draw the "
     "Welsh by demonstrations from Bangor; there are no traces of any longer siege; Edward dismissed most of the infantry after "
     "three weeks; many of the Gascons left in February when their contracts ran out; in March he moved to Conwy, which was "
     "his headquarters for the rest of the war.",
     "Wedi marw Llywelyn ‘dywedir i Ddafydd alw Senedd o Gymry i Ddinbych’; os cyfarfu wedi marw Llywelyn, rhaid mai ‘i ryw "
     "le arall, dyweder Dolwyddelan’ y bu hynny; yn Ionawr 1283 croesodd y fyddin o Ddyffryn Clwyd heibio Llangernyw, gwneud "
     "canolfan ym Metws-y-coed a gwarchae ar Ddolwyddelan, gan osgoi aber lanwol y Conwy a gallu gweithio wedyn i lawr y lan "
     "chwith; roedd adran Otto de Grandison ym Môn yn rhy bell i ymuno, ond gallai dynnu sylw’r Cymry o Fangor; nid oes ôl "
     "gwarchae hwy; anfonodd Edward y rhan fwyaf o’r gwŷr traed adref wedi tair wythnos; gadawodd llawer o’r Gwasgwyniaid ym "
     "mis Chwefror pan ddaeth eu cytundebau i ben; ym mis Mawrth symudodd i Gonwy, ei bencadlys am weddill y rhyfel."),
    url=_ARCH + "welshwarsofedwar00morr")

CITES["dw-morris-dafydd"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, ch. V, pp. 192–195",
    "John E. Morris (Oxford: Clarendon Press, 1901), Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901), Internet Archive",
    ("Dafydd ‘suddenly broke from Snowdonia into the even wilder country of Cader Idris’ and made a new centre of resistance at "
     "Bere; ‘it seemed as if another war had begun’, and Edward ordered his feudal lords to meet him at Montgomery early in May; "
     "two small flying corps scoured the mountains for Dafydd, ‘who had not shut himself up in the castle’; the Welsh of Bere, "
     "hemmed in by over 3,000 men, surrendered on 25 April; Dafydd went back from Meirionnydd to Snowdonia; Edward, leaving his "
     "brother Edmund at Conwy, went up from Llanrwst and Betws into Snowdon with 7,000 foot, and through May and June 3,000 to "
     "4,000 were still kept searching for him; many hostages were given up; Edward announced the capture in writs of 28 June "
     "summoning his barons to Shrewsbury; early in September Dafydd was taken through Rhuddlan under escort, and his two sons, "
     "Owain and Llywelyn, were sent to Bristol; in the south, Gruffudd and Llywelyn Fychan, on the upper Tywi, surrendered to the "
     "Earl of Hereford only in the summer, after news came of Dafydd’s capture.",
     "Torrodd Dafydd ‘yn sydyn o Eryri i wlad wylltach fyth Cadair Idris’ a gwneud canolfan wrthsafiad newydd yn y Bere; "
     "‘ymddangosai fel petai rhyfel arall wedi dechrau’, a gorchmynnodd Edward i’w arglwyddi ffiwdal ei gyfarfod yn "
     "Nhrefaldwyn ddechrau Mai; bu dwy fintai fechan yn chwilio’r mynyddoedd am Ddafydd, ‘nad oedd wedi’i gau ei hun yn y "
     "castell’; ildiodd Cymry’r Bere, wedi’u hamgylchynu gan dros 3,000 o wŷr, ar 25 Ebrill; aeth Dafydd yn ôl o Feirionnydd i "
     "Eryri; aeth Edward, gan adael ei frawd Edmwnd yng Nghonwy, i fyny o Lanrwst a Betws i Eryri gyda 7,000 o wŷr traed, a "
     "thrwy Fai a Mehefin cadwyd 3,000 i 4,000 yn chwilio amdano; rhoddwyd llawer o wystlon; cyhoeddodd Edward y dal mewn "
     "gwritiau ar 28 Mehefin yn galw ei farwniaid i Amwythig; ddechrau Medi aed â Dafydd dan osgordd drwy Ruddlan, ac anfonwyd "
     "ei ddau fab, Owain a Llywelyn, i Fryste; yn y de, ildiodd Gruffudd a Llywelyn Fychan, ar flaenau’r Tywi, i Iarll Henffordd "
     "dim ond yn yr haf, wedi i’r newydd am ddal Dafydd gyrraedd."),
    url=_ARCH + "welshwarsofedwar00morr")

CITES["dw-ac-1283"] = _s(
    "Annales Cambriae", "Annales Cambriae",
    "Annales Cambriae, years 1282 and 1283, p. 107",
    "ed. John Williams ab Ithel (Rolls Series, 1860), Internet Archive",
    "gol. John Williams ab Ithel (Cyfres y Rolls, 1860), Internet Archive",
    ("Llywelyn, prince of North Wales, was killed in battle near Llanfair in Builth on 11 December; his wife, daughter of Earl "
     "Simon, had died the summer before in giving birth to a daughter, who was taken to England; in 1283 Dafydd, with his two "
     "sons, his wife and his daughters, was taken ‘fraude nepotum’, by the treachery of kinsmen, about the feast of the "
     "Nativity of St John the Baptist, and imprisoned; after Michaelmas he was put to death at Shrewsbury, and his head was "
     "taken to London and fixed on the high tower beside the head of Llywelyn his brother; his quarters were hung at "
     "Shrewsbury, Lincoln, Bristol, where his two sons were held in prison, and Winchester; the annal for the year of Llywelyn’s death adds that King Edward subdued all Snowdon and that the castle of Aberconwy was built.",
     "Lladdwyd Llywelyn, tywysog Gogledd Cymru, mewn brwydr ger Llanfair-ym-Muallt ar 11 Rhagfyr; buasai ei wraig, merch yr "
     "Iarll Simon, farw’r haf cynt wrth eni merch, a aed â hi i Loegr; yn 1283 daliwyd Dafydd, gyda’i ddau fab, ei wraig a’i "
     "ferched, ‘fraude nepotum’, drwy frad ei geraint, tua gŵyl Geni Ioan Fedyddiwr, a’i garcharu; wedi gŵyl Fihangel fe’i "
     "rhoddwyd i farwolaeth yn Amwythig, ac aed â’i ben i Lundain a’i osod ar y tŵr uchel wrth ben Llywelyn ei frawd; crogwyd ei "
     "chwarteri yn Amwythig, Lincoln, Bryste, lle cedwid ei ddau fab yn y carchar, a Chaerwynt; ychwanega cofnod blwyddyn marw Llywelyn i’r Brenin Edward "
     "ddarostwng Eryri gyfan ac i gastell Aberconwy gael ei godi."),
    url=_ARCH + "annalescambri20will")

CITES["dw-lloyd-1282"] = _s(
    "Lloyd, 1911", "Lloyd, 1911",
    "A History of Wales, vol. II, pp. 761–762",
    "J. E. Lloyd (London: Longmans, Green, 1911), Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911), Internet Archive",
    ("The cause of the war of 1282 was ‘the oppressive rule of the royal officials’ in the lands taken from Llywelyn, and the "
     "prince was drawn in less by his own wrongs than by those of his former subjects; Dafydd, deeply dissatisfied in his "
     "lordships of Denbigh and Hope, ‘first threw down the gage of battle’ and on the eve of Palm Sunday took the castle of "
     "Hawarden; in the week after, by previous arrangement, the leaders of the south attacked Aberystwyth, Llandovery and Carreg "
     "Cennen, and ‘the whole country was aflame’; on 16 June the Earl of Gloucester was beaten near Llandeilo Fawr, and on 6 "
     "November the knights crossing the bridge of boats near Bangor were overwhelmed; Llywelyn rejected Archbishop Peckham’s "
     "offer of an English estate worth £1,000 a year.",
     "Achos rhyfel 1282 oedd ‘rheolaeth ormesol swyddogion y brenin’ yn y tiroedd a gymerwyd oddi ar Lywelyn, a thynnwyd y "
     "tywysog i mewn yn llai gan ei gamweddau ei hun na chan rai ei hen ddeiliaid; Dafydd, yn anfodlon iawn yn ei arglwyddiaethau "
     "yn Ninbych a’r Hob, a ‘daflodd yr her gyntaf’ a chipio castell Penarlâg ar noswyl Sul y Blodau; yn yr wythnos wedyn, "
     "drwy drefniant blaenorol, ymosododd arweinwyr y de ar Aberystwyth, Llanymddyfri a Charreg Cennen, ac ‘roedd yr holl wlad "
     "yn wenfflam’; ar 16 Mehefin trechwyd Iarll Caerloyw ger Llandeilo Fawr, ac ar 6 Tachwedd llethwyd y marchogion a groesai’r "
     "bont gychod ger Bangor; gwrthododd Llywelyn gynnig yr Archesgob Peckham o ystad yn Lloegr gwerth £1,000 y flwyddyn."),
    url=_ARCH + "historyofwalesfr02lloyuoft")

CITES["dw-lloyd-1218"] = _s(
    "Lloyd, 1911", "Lloyd, 1911",
    "A History of Wales, vol. II, pp. 652–656",
    "J. E. Lloyd (London: Longmans, Green, 1911), Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911), Internet Archive",
    ("In 1217 Llywelyn invaded Brecknock, where the burgesses gave hostages for 100 marks, crossed the Black Mountains to Gower, "
     "where Reginald de Breos surrendered Swansea, and made for Rhos, until Bishop Iorwerth of St Davids made peace at "
     "Haverford for twenty-four hostages; the Treaty of Lambeth (11 September 1217) offered the Welsh peace only if they gave up "
     "their conquests, and they refused; in March 1218, after long talks, Llywelyn did homage to the young Henry III at "
     "Worcester before the legate Guala, the Earl Marshal and the magnates, and was confirmed in all his conquests; the royal "
     "castles of Cardigan and Carmarthen were put in his keeping at his own charge until the king came of age, and the lands of "
     "Gwenwynwyn, with Montgomery, until the heirs were of age; he did not get Caerleon; the lesser princes followed him in "
     "homage; Earl Ranulf of Chester left him Mold; ‘The year 1218 closed in profounder peace between English and Welsh than had "
     "been seen for many a long year’; from Worcester to his death in 1240 he was ‘a prince who was supreme beyond challenge in "
     "his hereditary dominions’, ‘the strongest ruler Wales had known since the Norman Conquest’; at Shrewsbury in May 1220 the "
     "king’s council recognised his son Dafydd as his heir.",
     "Yn 1217 goresgynnodd Llywelyn Frycheiniog, lle rhoddodd y bwrdeisiaid wystlon am 100 marc, croesi’r Mynyddoedd Duon i "
     "Benrhyn Gŵyr, lle ildiodd Reginald de Breos Abertawe, a throi am Ros, nes i’r Esgob Iorwerth o Dyddewi wneud heddwch yn "
     "Hwlffordd am bedwar ar hugain o wystlon; cynigiodd Cytundeb Lambeth (11 Medi 1217) heddwch i’r Cymry dim ond os rhoddent "
     "eu concwestau i fyny, a gwrthodasant; ym Mawrth 1218, wedi trafod hir, gwnaeth Llywelyn wrogaeth i’r Harri III ifanc yng "
     "Nghaerwrangon gerbron y llegad Guala, yr Iarll Marshal a’r mawrion, a chadarnhawyd ei holl goncwestau iddo; rhoddwyd "
     "cestyll brenhinol Aberteifi a Chaerfyrddin yn ei ofal ar ei gost ei hun nes y deuai’r brenin i oed, a thiroedd "
     "Gwenwynwyn, gyda Threfaldwyn, nes y deuai’r etifeddion i oed; ni chafodd Gaerllion; dilynodd y tywysogion llai ef mewn "
     "gwrogaeth; gadawodd yr Iarll Ranulf o Gaer yr Wyddgrug iddo; ‘Daeth 1218 i ben mewn heddwch dyfnach rhwng Saeson a Chymry "
     "nag a welwyd ers blynyddoedd lawer’; o Gaerwrangon hyd ei farw yn 1240 roedd yn ‘dywysog goruchaf heb neb i’w herio yn ei "
     "diroedd etifeddol’, ‘y rheolwr cryfaf a welsai Cymru ers y Goresgyniad Normanaidd’; yn Amwythig ym Mai 1220 cydnabu cyngor "
     "y brenin ei fab Dafydd yn etifedd iddo."),
    url=_ARCH + "historyofwalesfr02lloyuoft")

CITES["dw-lloyd-1219"] = _s(
    "Lloyd, 1911", "Lloyd, 1911",
    "A History of Wales, vol. II, pp. 655–661",
    "J. E. Lloyd (London: Longmans, Green, 1911), Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911), Internet Archive",
    ("The Peace of Worcester rested on the idea that Llywelyn was to be won to loyalty ‘by the fullest recognition of his "
     "predominance in Wales’; the legate Pandulf and the justiciar Hubert de Burgh kept that footing, and there was no breach "
     "until 1223; Pandulf met him amicably at Shrewsbury on 10 July 1219; at a border council at Shrewsbury in May 1220 he was "
     "granted a market for his manor of Bidford and his son Dafydd was recognised as his heir; in July 1221 at Shrewsbury he "
     "yielded the point in a dispute with Rhys Ieuanc over Cardigan; when Rhys Ieuanc died in August 1222 he took charge of his "
     "lands with royal authority and divided them between Maelgwn and Owain ap Gruffudd; ‘He was still treated by the crown as "
     "its best friend and supporter in all dealings with the princes of Wales’; Earl Ranulf of Chester was his firm ally, they "
     "met at Chester on 16 August 1220, and in 1222 Ranulf’s nephew and heir John the Scot married Llywelyn’s daughter Helen, "
     "who was given Bidford, Suckley and Willington, with Ednyfed Fychan and his son Goronwy among the witnesses; in 1219 he gave "
     "his daughter Margaret to John de Breos and gave John Gower; in 1220, after complaining of the earl’s tenants in "
     "Pembrokeshire, who raided the Welsh of Dyfed, lifted their cattle and burned their churches, he marched south, destroyed "
     "Narberth and Wiston, burned Haverford, and the men of Pembroke, ‘that fortress which had never yet been the prize of a "
     "Welsh victory’, bought him off with a promise of £100; in 1223 he took Kinnerley and Whittington, and the Earl Marshal, "
     "landing near St Davids on 15 April with an army from Ireland, took Cardigan on the 24th and then Carmarthen; Llywelyn sent "
     "his son Gruffudd with an army to stop him.",
     "Seiliwyd Heddwch Caerwrangon ar y syniad fod Llywelyn i’w ennill i ffyddlondeb ‘drwy’r gydnabyddiaeth lawnaf o’i "
     "oruchafiaeth yng Nghymru’; cadwodd y llegad Pandulf a’r ustus Hubert de Burgh y sail honno, ac ni fu toriad hyd 1223; "
     "cyfarfu Pandulf ag ef yn gyfeillgar yn Amwythig ar 10 Gorffennaf 1219; mewn cyngor ar y gororau yn Amwythig ym Mai 1220 "
     "cafodd farchnad i’w faenor yn Bidford a chydnabuwyd ei fab Dafydd yn etifedd iddo; yng Ngorffennaf 1221 yn Amwythig ildiodd "
     "y pwynt mewn anghydfod â Rhys Ieuanc ynghylch Aberteifi; pan fu farw Rhys Ieuanc yn Awst 1222 cymerodd ofal ei diroedd ag "
     "awdurdod y brenin a’u rhannu rhwng Maelgwn ac Owain ap Gruffudd; ‘Fe’i trinnid o hyd gan y goron fel ei chyfaill a’i "
     "chefnogwr gorau ym mhob ymwneud â thywysogion Cymru’; roedd yr Iarll Ranulf o Gaer yn gynghreiriad cadarn iddo, "
     "cyfarfuont yng Nghaer ar 16 Awst 1220, ac yn 1222 priododd nai ac etifedd Ranulf, John yr Albanwr, ag Elen, merch "
     "Llywelyn, a gafodd Bidford, Suckley a Willington, gydag Ednyfed Fychan a’i fab Goronwy ymhlith y tystion; yn 1219 rhoddodd "
     "ei ferch Marged i John de Breos a rhoi Gŵyr i John; yn 1220, wedi cwyno am denantiaid yr iarll yn sir Benfro, a "
     "ymosodai ar Gymry Dyfed, dwyn eu gwartheg a llosgi eu heglwysi, gorymdeithiodd i’r de, dinistrio Arberth a Chas-wis, llosgi "
     "Hwlffordd, a phrynodd gwŷr Penfro, ‘y gaer honno na fu erioed yn wobr buddugoliaeth Gymreig’, ef i ffwrdd ag addewid o "
     "£100; yn 1223 cipiodd Kinnerley a Whittington, a glaniodd yr Iarll Marsial ger Tyddewi ar 15 Ebrill gyda byddin o "
     "Iwerddon, cymryd Aberteifi ar y 24ain ac wedyn Gaerfyrddin; anfonodd Llywelyn ei fab Gruffudd â byddin i’w atal."),
    url=_ARCH + "historyofwalesfr02lloyuoft")

CITES["dw-lloyd-rule"] = _s(
    "Lloyd, 1911", "Lloyd, 1911",
    "A History of Wales, vol. II, pp. 682–685",
    "J. E. Lloyd (London: Longmans, Green, 1911), Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911), Internet Archive",
    ("While Llywelyn bargained and fought with the king and the March, ‘the realms of Gwynedd and Powys lay in profoundest "
     "peace’, and ‘Welsh literature, law and religion quietly prospered’; his authority stretched ‘from Cardigan to Mold and "
     "from Builth to Anglesey’; the style ‘prince of Aberffraw and lord of Snowdon’ claimed the primacy of the chief seat of "
     "Wales, for Gwynedd law held that gold was paid as sarhad to no one but the king of Aberffraw; his bard Llywarch ap "
     "Llywelyn sang ‘The South — dost thou not rule it as rightful lord?’; in the north the other princes, of Cydewain, "
     "Mechain, Edeirnion and Meirionnydd, were his vassals, chief among them Madog ap Gruffudd, founder of Valle Crucis, "
     "unswervingly faithful to him from the Peace of Worcester to his death in 1236; Ednyfed Fychan, distain from about 1215, "
     "was his chief counsellor and envoy, and from him sprang by direct male descent the House of Tudor.",
     "Tra bargeiniai ac ymladdai Llywelyn â’r brenin a’r Mers, ‘gorweddai teyrnasoedd Gwynedd a Phowys mewn heddwch dyfnaf’, a "
     "‘ffynnai llenyddiaeth, cyfraith a chrefydd Cymru yn dawel’; ymestynnai ei awdurdod ‘o Aberteifi i’r Wyddgrug ac o Fuellt "
     "i Fôn’; hawliai’r teitl ‘tywysog Aberffraw ac arglwydd Eryri’ flaenoriaeth prif lys Cymru, gan fod cyfraith Gwynedd yn "
     "dal na thelid aur yn sarhad i neb ond brenin Aberffraw; canodd ei fardd Llywarch ap Llywelyn ‘Y De — onid ti a’i rheoli "
     "fel arglwydd cyfiawn?’; yn y gogledd roedd y tywysogion eraill, o Gedewain, Mechain, Edeirnion a Meirionnydd, yn "
     "ddeiliaid iddo, a’r pennaf ohonynt Madog ap Gruffudd, sylfaenydd Glyn y Groes, yn gwbl ffyddlon iddo o Heddwch "
     "Caerwrangon hyd ei farw yn 1236; Ednyfed Fychan, distain o tua 1215, oedd ei brif gynghorwr a’i gennad, ac ohono ef, "
     "yn llinach uniongyrchol y tad, y tarddodd Tŷ’r Tuduriaid."),
    url=_ARCH + "historyofwalesfr02lloyuoft")


# ---------------------------------------------------------------- the castle page
_P = [
    ("Castell Dolwyddelan stands on a ridge of rock above the river Lledr, under Moel Siabod, in the heart of Eryri. Cadw says it is ‘as Welsh as the rugged mountains of Eryri’ around it, and it is a lasting memorial to Llywelyn Fawr, the undisputed ruler of Gwynedd from 1201 to 1240. This page tells its whole story, from the older castle where Llywelyn was most probably born, through the keep he built and the war of 1283, to the Tudor squire who made it his home and the castle that stands today.[[cite:dw-cadw-visit,g05-cadw-dolwyddelan,g30-cadw-sam-dolw]]",
     "Saif Castell Dolwyddelan ar grib o graig uwchben afon Lledr, dan Foel Siabod, yng nghalon Eryri. Dywed Cadw ei fod ‘mor Gymreig â mynyddoedd garw Eryri’ o’i gwmpas, ac mae’n gofeb barhaol i Lywelyn Fawr, rheolwr diamheuol Gwynedd o 1201 hyd 1240. Mae’r dudalen hon yn adrodd ei holl hanes, o’r castell hŷn lle ganed Llywelyn yn ôl pob tebyg, drwy’r gorthwr a gododd a rhyfel 1283, at y sgweier Tuduraidd a’i gwnaeth yn gartref iddo a’r castell sy’n sefyll heddiw.[[cite:dw-cadw-visit,g05-cadw-dolwyddelan,g30-cadw-sam-dolw]]"),
    ("|| Before it | Tomen Castell, a stone tower of the late twelfth century[[cite:ct-coflein-tomen]]",
     "|| Cyn hynny | Tomen Castell, tŵr carreg o ddiwedd y ddeuddegfed ganrif[[cite:ct-coflein-tomen]]"),
    ("|| The keep | Llywelyn ab Iorwerth, most probably between 1210 and 1240[[cite:g05-cadw-dolwyddelan]]",
     "|| Y gorthwr | Llywelyn ab Iorwerth, rhwng 1210 a 1240 yn ôl pob tebyg[[cite:g05-cadw-dolwyddelan]]"),
    ("|| Taken | January 1283, by the army of Edward I[[cite:b3g-morris-dolwyddelan,dw-lynch]]",
     "|| Cipiwyd | Ionawr 1283, gan fyddin Edward I[[cite:b3g-morris-dolwyddelan,dw-lynch]]"),
    ("|| A home again | Maredudd ab Ieuan, from about 1489[[cite:g30-dwb-wynn,dw-wynn-maredudd]]",
     "|| Cartref eto | Maredudd ab Ieuan, o tua 1489[[cite:g30-dwb-wynn,dw-wynn-maredudd]]"),
    ("|| Restored | 1848–50, by Lord Willoughby de Eresby[[cite:g05-cadw-dolwyddelan]]",
     "|| Adferwyd | 1848–50, gan yr Arglwydd Willoughby de Eresby[[cite:g05-cadw-dolwyddelan]]"),
    ("|| Today | Grade I, in the care of Cadw[[cite:g05-cadw-dolwyddelan,dw-cadw-visit]]",
     "|| Heddiw | Gradd I, yng ngofal Cadw[[cite:g05-cadw-dolwyddelan,dw-cadw-visit]]"),
    ("## The meadow of Gwyddelan",
     "## Dôl Gwyddelan"),
    ("The castle takes its name from the village a mile and a half to the east, and the village takes its name from a saint. Dolwyddelan is the meadow, the dôl, of Gwyddelan, ‘the little Irishman’, a missionary who came to Britain about the year 600 and, it is said, set up a preaching cross on a hill near the church. A handbell in the church, dated to about 800, is one of the very few Irish bells of that age to survive.[[cite:g24-hp-dolwyddelan,g05-cadw-dolwyddelan]]",
     "Mae’r castell yn cymryd ei enw o’r pentref filltir a hanner i’r dwyrain, a’r pentref yn cymryd ei enw o sant. Dolwyddelan yw dôl Gwyddelan, ‘y Gwyddel bach’, cenhadwr a ddaeth i Brydain tua’r flwyddyn 600 ac a gododd, meddir, groes bregethu ar fryn ger yr eglwys. Mae cloch law yn yr eglwys, a ddyddir i tua 800, yn un o’r ychydig iawn o glychau Gwyddelig o’r oes honno sydd wedi goroesi.[[cite:g24-hp-dolwyddelan,g05-cadw-dolwyddelan]]"),
    ("The valley around it is narrow and wild. When Thomas Pennant came here in the eighteenth century he found the castle ‘seated in a rocky valley, sprinkled over with stunted trees, and watered by the Lleder’, with rough mountains all round, and above them all ‘the great bending mountain Siabod’.[[cite:dw-pennant]]",
     "Mae’r dyffryn o’i gwmpas yn gul ac yn wyllt. Pan ddaeth Thomas Pennant yma yn y ddeunawfed ganrif cafodd y castell mewn dyffryn creigiog, a choed crebachlyd drosto, a’r Lledr yn ei ddyfrhau, gyda mynyddoedd garw o bob tu, ac uwchben y cwbl ‘fynydd mawr crwm Siabod’.[[cite:dw-pennant]]"),
    ("## The road through the mountains",
     "## Y ffordd drwy’r mynyddoedd"),
    ("Why build a castle here? Because of the road. Dolwyddelan stands on a rocky knoll on the southern slopes of Moel Siabod, guarding the old road from Nant Conwy, the upper valley of the Conwy, over the hills to Meirionnydd. Frances Lynch notes that the site covers two routes into Snowdonia at once.[[cite:g30-cadw-sam-dolw,dw-lynch]]",
     "Pam codi castell yma? Oherwydd y ffordd. Saif Dolwyddelan ar fryncyn creigiog ar lethrau deheuol Moel Siabod, yn gwarchod yr hen ffordd o Nant Conwy, rhan uchaf dyffryn Conwy, dros y bryniau i Feirionnydd. Noda Frances Lynch fod y safle’n gwarchod dwy ffordd i mewn i Eryri ar unwaith.[[cite:g30-cadw-sam-dolw,dw-lynch]]"),
    ("The road was old long before the princes. The Roman road known as Sarn Helen ran as a clear track over the hills between Dolwyddelan and Ffestiniog, on its way south to the fort of Tomen y Mur. Below the castle the clapper bridge of Pont Sarn-Ddu, eight spans of stone over the Lledr, marks the old crossing of that road, and its piers may be medieval or older still.[[cite:g25-lloyd1-tomen,g24-cadw-sarnddu]]",
     "Roedd y ffordd yn hen ymhell cyn y tywysogion. Rhedai’r ffordd Rufeinig a elwir Sarn Helen yn llwybr clir dros y bryniau rhwng Dolwyddelan a Ffestiniog, ar ei ffordd i’r de at gaer Tomen y Mur. Islaw’r castell mae Pont Sarn-Ddu, pont slabiau o wyth rhychwant carreg dros y Lledr, yn nodi hen groesfan y ffordd honno, a gall ei phileri fod o’r Oesoedd Canol neu’n hŷn fyth.[[cite:g25-lloyd1-tomen,g24-cadw-sarnddu]]"),
    ("Whoever held this pass held one of the gates of Gwynedd. With Dolbadarn above Llyn Padarn and Castell y Bere under Cadair Idris, Dolwyddelan would one day guard the main routes through the mountains, the inner citadel of the princes.[[cite:ct-coflein-dolwyddelan,lp-dolbadarn-coflein]]",
     "Pwy bynnag a ddaliai’r bwlch hwn a ddaliai un o byrth Gwynedd. Gyda Dolbadarn uwchben Llyn Padarn a Chastell y Bere dan Gadair Idris, byddai Dolwyddelan un diwrnod yn gwarchod y prif ffyrdd drwy’r mynyddoedd, caer fewnol y tywysogion.[[cite:ct-coflein-dolwyddelan,lp-dolbadarn-coflein]]"),
    ("## Tomen Castell and Iorwerth Drwyndwn",
     "## Tomen Castell ac Iorwerth Drwyndwn"),
    ("The first castle was not on the ridge but in the valley floor. On a rocky outcrop above the flood plain, beside the mountain road from Conwy to Ardudwy, stand the remains of Tomen Castell. When it was dug in 1962 and 1963 it proved to be a stone keep about 8.8 by 9.5 metres, with walls nearly three metres thick and a ditch at the foot of the rock. Coflein counts it among a small group of early stone castles of Gwynedd from the end of the twelfth century.[[cite:ct-coflein-tomen]]",
     "Nid ar y grib yr oedd y castell cyntaf ond ar lawr y dyffryn. Ar frigiad o graig uwchben y gorlifdir, wrth ffordd y mynydd o Gonwy i Ardudwy, saif olion Tomen Castell. Pan gloddiwyd ef yn 1962 a 1963 gwelwyd mai gorthwr carreg tua 8.8 wrth 9.5 metr ydoedd, â muriau bron dri metr o drwch a ffos wrth droed y graig. Mae Coflein yn ei gyfrif ymhlith grŵp bach o gestyll carreg cynnar Gwynedd o ddiwedd y ddeuddegfed ganrif.[[cite:ct-coflein-tomen]]"),
    ("Its lord was Iorwerth, called Drwyndwn, the eldest son of Owain Gwynedd by his first wife Gwladus, daughter of Llywarch ap Trahaearn. When Owain’s lands were shared out after his death in 1170, Iorwerth received Arfon and probably Nant Conwy.[[cite:g04-dwb-iorwerth,t3d-lloyd-iorwerth]]",
     "Ei arglwydd oedd Iorwerth, a elwid yn Drwyndwn, mab hynaf Owain Gwynedd o’i wraig gyntaf Gwladus, merch Llywarch ap Trahaearn. Pan rannwyd tiroedd Owain wedi ei farw yn 1170, cafodd Iorwerth Arfon a Nant Conwy yn ôl pob tebyg.[[cite:g04-dwb-iorwerth,t3d-lloyd-iorwerth]]"),
    ("J. E. Lloyd wrote that tradition held, with good ground, that Iorwerth had the commote of Nant Conwy with its castle of Dolwyddelan. The poet Seisyll Bryffwrch mourned him as ruler of Arfon, and his grave is said to be at Penmachno, at the head of the Conwy valley, only a few miles over the hill.[[cite:t3d-lloyd-iorwerth]]",
     "Ysgrifennodd J. E. Lloyd fod traddodiad, ar sail dda, yn dal mai Iorwerth oedd piau cwmwd Nant Conwy a’i gastell yn Nolwyddelan. Galarodd y bardd Seisyll Bryffwrch amdano fel rheolwr Arfon, a dywedir bod ei fedd ym Mhenmachno, ym mhen uchaf dyffryn Conwy, ychydig filltiroedd dros y bryn.[[cite:t3d-lloyd-iorwerth]]"),
    ("Sir John Wynn of Gwydir, writing about 1600, put it plainly. Iorwerth had for his share of his father’s land the hundreds of Nanconwy and Ardudwy, and ‘He dwelled at the castle of Dolwyddelan’. His wife was Marared, daughter of Madog ap Maredudd, the last king of all Powys.[[cite:dw-wynn-iorwerth,g04-dwb-iorwerth]]",
     "Dywedodd Syr John Wynn o Wydir, gan ysgrifennu tua 1600, yn blaen. Cafodd Iorwerth yn rhan o dir ei dad gantrefi Nanconwy ac Ardudwy, a ‘Trigai yng nghastell Dolwyddelan’. Ei wraig oedd Marared, merch Madog ap Maredudd, brenin olaf Powys gyfan.[[cite:dw-wynn-iorwerth,g04-dwb-iorwerth]]"),
    ("## Where Llywelyn Fawr was born",
     "## Lle ganed Llywelyn Fawr"),
    ("Their only son was born in the early part of 1173. He was Llywelyn ab Iorwerth, who would become Llywelyn Fawr, Llywelyn the Great.[[cite:t3a-lloyd-llywelyn-young,g04-dwb-iorwerth]]",
     "Ganed eu hunig fab yn rhan gyntaf 1173. Ef oedd Llywelyn ab Iorwerth, a ddeuai’n Llywelyn Fawr.[[cite:t3a-lloyd-llywelyn-young,g04-dwb-iorwerth]]"),
    ("Wynn wrote that at Dolwyddelan ‘it is thought credible his son Llewelyn the Great’ was born. Pennant agreed: ‘Jorwerth Drwyndwn made this place his residence; and here is said to have been born his son, Llewelyn the Great’. Coflein and Cadw both think the birthplace was most probably the older castle of Tomen Castell in the valley below, and the Dictionary of Welsh Biography says that he may have been born at Dolwyddelan. Either way, this valley was his first home.[[cite:dw-wynn-iorwerth,dw-pennant,ct-coflein-tomen,g05-cadw-dolwyddelan,me-llew-dwb]]",
     "Ysgrifennodd Wynn y credir yn gredadwy mai yn Nolwyddelan y ganed ei fab Llywelyn Fawr. Cytunai Pennant: ‘Gwnaeth Iorwerth Drwyndwn y lle hwn yn gartref iddo; a dywedir mai yma y ganed ei fab, Llywelyn Fawr’. Mae Coflein a Cadw ill dau yn tybio mai’r castell hŷn, Tomen Castell yn y dyffryn islaw, oedd y man geni yn ôl pob tebyg, a dywed y Bywgraffiadur y gallai fod wedi’i eni yn Nolwyddelan. Y naill ffordd neu’r llall, y dyffryn hwn oedd ei gartref cyntaf.[[cite:dw-wynn-iorwerth,dw-pennant,ct-coflein-tomen,g05-cadw-dolwyddelan,me-llew-dwb]]"),
    ("His father seems to have died while he was still an infant, and the boy was taken for safety from Dolwyddelan to his mother’s land of Powys. There, Lloyd wrote, he grew up and learnt of the inheritance that was his by right.[[cite:t3a-lloyd-llywelyn-young]]",
     "Mae’n ymddangos i’w dad farw pan oedd yn faban, ac aed â’r bachgen er diogelwch o Ddolwyddelan i wlad ei fam ym Mhowys. Yno, yn ôl Lloyd, y tyfodd i fyny a dysgu am yr etifeddiaeth a oedd yn eiddo iddo drwy hawl.[[cite:t3a-lloyd-llywelyn-young]]"),
    ("He came back to win it. In 1194 he beat his uncle Dafydd ab Owain in a fiercely fought battle at the mouth of the Conwy, and the poets were loud in praise of his courage. Between 1199 and 1203 he restored his grandfather’s rule over the whole of Gwynedd.[[cite:b3f-lloyd-1194,me-llew-dwb]]",
     "Daeth yn ôl i’w hennill. Yn 1194 trechodd ei ewythr Dafydd ab Owain mewn brwydr ffyrnig yn aber afon Conwy, a chanai’r beirdd yn uchel glod ei ddewrder. Rhwng 1199 a 1203 adferodd reolaeth ei daid dros Wynedd gyfan.[[cite:b3f-lloyd-1194,me-llew-dwb]]"),
    ("-> person-llywelyn-fawr.html | Llywelyn Fawr: his whole life",
     "-> person-llywelyn-fawr.html | Llywelyn Fawr: ei holl fywyd"),
    ("## Llywelyn’s keep",
     "## Gorthwr Llywelyn"),
    ("When the boy from Dolwyddelan had become the master of Wales, he built a new castle on the ridge above his birthplace. Cadw dates the keep most probably to between 1210 and 1240, and Frances Lynch notes that there is no sign of any building on the ridge before the early thirteenth century, when Llywelyn ruled the valley.[[cite:g05-cadw-dolwyddelan,dw-lynch]]",
     "Wedi i’r bachgen o Ddolwyddelan ddod yn feistr ar Gymru, cododd gastell newydd ar y grib uwchben man ei eni. Mae Cadw yn dyddio’r gorthwr rhwng 1210 a 1240 yn ôl pob tebyg, a noda Frances Lynch nad oes ôl unrhyw adeilad ar y grib cyn dechrau’r drydedd ganrif ar ddeg, pan oedd Llywelyn yn rheoli’r dyffryn.[[cite:g05-cadw-dolwyddelan,dw-lynch]]"),
    ("It began as a squat stone keep on the highest point of a narrow ridge, and it took the place of Tomen Castell below. The keep was built of the local grit and slate, on a gently sloping base set on the bare rock. It had two great rooms, one above the other, over a basement once reached only through a trapdoor.[[cite:ct-coflein-dolwyddelan,ct-gatehouse-dolwyddelan,g05-cadw-dolwyddelan]]",
     "Dechreuodd fel gorthwr carreg sgwat ar fan uchaf crib gul, a chymerodd le Tomen Castell islaw. Codwyd y gorthwr o’r grit a’r llechfaen lleol, ar sylfaen sy’n goleddu’n ysgafn ar y graig noeth. Roedd ganddo ddwy ystafell fawr, y naill uwchben y llall, dros seler na ellid ei chyrraedd gynt ond drwy ddrws trap.[[cite:ct-coflein-dolwyddelan,ct-gatehouse-dolwyddelan,g05-cadw-dolwyddelan]]"),
    ("The way in was well guarded. A flight of stone steps outside led up to a door on the first floor, and at the top of the steps a drawbridge, in a covered porch, could be raised. The porch has fallen, and the pit of the drawbridge can be seen today. Inside, the great room was warmed by a large fireplace, had its own latrine in the thickness of the wall, and was covered by a steep roof whose line still shows on the south wall.[[cite:dw-lynch,ct-castlewales-dolw,g05-cadw-dolwyddelan]]",
     "Roedd y fynedfa wedi’i gwarchod yn dda. Arweiniai grisiau carreg y tu allan at ddrws ar y llawr cyntaf, ac ar ben y grisiau gellid codi pont godi mewn cyntedd dan do. Mae’r cyntedd wedi syrthio, a gellir gweld pwll y bont godi heddiw. Y tu mewn, câi’r ystafell fawr ei chynhesu gan le tân mawr, roedd ganddi ei thŷ bach ei hun yn nhrwch y mur, a tho serth drosti y mae ei linell i’w gweld o hyd ar y mur deheuol.[[cite:dw-lynch,ct-castlewales-dolw,g05-cadw-dolwyddelan]]"),
    ("Round the top of the ridge ran a curtain wall that follows the shape of the rock, between four and a half and five and a half feet thick, with a small postern. Ditches cut in the solid rock, with banks beyond them, cut the castle off from the rest of the ridge, and the gate was reached by a wooden bridge at the north-east corner, where visitors still come in.[[cite:g30-cadw-sam-dolw,dw-lynch]]",
     "O gwmpas pen y grib rhedai llenfur sy’n dilyn siâp y graig, rhwng pedair troedfedd a hanner a phum troedfedd a hanner o drwch, gyda phorth cefn bach. Torrai ffosydd yn y graig solet, a glannau y tu hwnt iddynt, y castell oddi wrth weddill y grib, a chyrhaeddid y porth dros bont bren yn y gornel ogledd-ddwyreiniol, lle daw ymwelwyr i mewn o hyd.[[cite:g30-cadw-sam-dolw,dw-lynch]]"),
    ("Pennant admired the work. The stone, he wrote, was ‘the shattery stone of the country; yet well squared, the masonry good, and the mortar hard’. He thought the castle ‘founded by some of our princes’, and added that the Welsh had needed few castles, for nature had made fortifications enough in their rocks and mountains.[[cite:dw-pennant]]",
     "Edmygai Pennant y gwaith. Y garreg, meddai, oedd cerrig chwalog y wlad, ond wedi’u sgwario’n dda, a’r gwaith maen yn dda a’r morter yn galed. Credai fod y castell wedi’i sefydlu gan rai o’n tywysogion, ac ychwanegodd mai ychydig o gestyll oedd eu hangen ar y Cymry, gan fod natur wedi codi digon o amddiffynfeydd yn eu creigiau a’u mynyddoedd.[[cite:dw-pennant]]"),
    ("Dolwyddelan was one of a family of castles. Llywelyn began Castell y Bere in 1221 to guard the southern edge of his lands, added the great round keep at Dolbadarn in the 1230s, and built Criccieth on its crag by the sea as the centre of Eifionydd. Dolwyddelan’s rectangular keep is a true Welsh tower, built by a Welsh prince to hold a Welsh state.[[cite:lp-ybere-coflein,lp-dolbadarn-coflein,lp-cricieth-coflein,ct-coflein-dolwyddelan]]",
     "Roedd Dolwyddelan yn un o deulu o gestyll. Dechreuodd Llywelyn Gastell y Bere yn 1221 i warchod ffin ddeheuol ei diroedd, ychwanegodd y gorthwr crwn mawr yn Nolbadarn yn y 1230au, a chododd Gricieth ar ei graig wrth y môr yn ganolfan i Eifionydd. Mae gorthwr petryal Dolwyddelan yn dŵr Cymreig go iawn, a godwyd gan dywysog o Gymro i ddal gwladwriaeth Gymreig.[[cite:lp-ybere-coflein,lp-dolbadarn-coflein,lp-cricieth-coflein,ct-coflein-dolwyddelan]]"),
    ("## A castle of the last prince",
     "## Castell y tywysog olaf"),
    ("After Llywelyn Fawr, Dolwyddelan passed down his line. It became one of the chief seats of his grandson, Llywelyn ap Gruffudd, the last prince of independent Wales.[[cite:g05-cadw-dolwyddelan,dw-lynch]]",
     "Wedi Llywelyn Fawr, aeth Dolwyddelan i lawr ei linach. Daeth yn un o brif lysoedd ei ŵyr, Llywelyn ap Gruffudd, tywysog olaf Cymru annibynnol.[[cite:g05-cadw-dolwyddelan,dw-lynch]]"),
    ("The prince’s business was done here. An editor of Wynn’s history noted a charter of Llywelyn son of Gruffudd, ‘Prince of Wales and Lord of Snaudon’, dated at Dolwyddelan in the week before the feast of St Lawrence in August.[[cite:dw-wynn-iorwerth]]",
     "Gwneid busnes y tywysog yma. Nododd un o olygyddion hanes Wynn siarter gan Lywelyn ap Gruffudd, ‘Tywysog Cymru ac Arglwydd Eryri’, wedi’i dyddio yn Nolwyddelan yn yr wythnos cyn gŵyl San Lawrens ym mis Awst.[[cite:dw-wynn-iorwerth]]"),
    ("In the war of 1277 the castle stood in the second line of the mountain defence. With Edward I camped at Deganwy, the historian J. E. Morris described Llywelyn at bay in his inner mountain citadel: the Conwy before him, the heights of Penmaenmawr behind, and ‘further away to his right and rear the castle of Dolwyddelan, guarding the upper Vale of Conway, and the great mountain of Snowdon itself’.[[cite:dw-morris-1277]]",
     "Yn rhyfel 1277 safai’r castell yn ail linell amddiffyn y mynyddoedd. Ac Edward I yn gwersylla yn Negannwy, disgrifiodd yr hanesydd J. E. Morris Lywelyn yn sefyll yn ei gaer fynyddig fewnol: afon Conwy o’i flaen, uchelderau Penmaen-mawr y tu ôl iddo, ac ymhellach ar y dde a’r tu cefn iddo gastell Dolwyddelan, yn gwarchod rhan uchaf Dyffryn Conwy, a mynydd mawr yr Wyddfa ei hun.[[cite:dw-morris-1277]]"),
    ("## January 1283",
     "## Ionawr 1283"),
    ("Five years later the war came again. On 11 December 1282 Llywelyn ap Gruffudd was killed near the Irfon in Buellt, and his brother Dafydd took up the fight as Prince of Wales. Morris thought that Dafydd may have called the Welsh to a parliament that winter, and that if it met after Llywelyn’s death, it may well have met at Dolwyddelan.[[cite:b3g-lloyd-1283,g05-dwb-dafydd3,dw-morris-1283]]",
     "Bum mlynedd yn ddiweddarach daeth y rhyfel eto. Ar 11 Rhagfyr 1282 lladdwyd Llywelyn ap Gruffudd ger Irfon ym Muellt, a chododd ei frawd Dafydd y frwydr fel Tywysog Cymru. Credai Morris y gallai Dafydd fod wedi galw’r Cymry i senedd y gaeaf hwnnw, ac os cyfarfu wedi marw Llywelyn, mai yn Nolwyddelan y cyfarfu, efallai.[[cite:b3g-lloyd-1283,g05-dwb-dafydd3,dw-morris-1283]]"),
    ("In the third week of January Edward I struck at the heart of Gwynedd. His army, some 5,000 foot with about 400 knights and men-at-arms, 1,500 Gascons and Picards from overseas and 800 woodmen to clear the way, crossed from the Vale of Clwyd by Llangernyw, made a base at Betws-y-Coed and closed round Dolwyddelan. By coming in from the south it avoided the tidal estuary of the Conwy.[[cite:b3g-morris-dolwyddelan,dw-morris-1283]]",
     "Yn nhrydedd wythnos Ionawr trawodd Edward I at galon Gwynedd. Croesodd ei fyddin, tua 5,000 o wŷr traed gyda thua 400 o farchogion a gwŷr arfog, 1,500 o Wasgwyniaid a Picardiaid o dros y môr ac 800 o gymynwyr i glirio’r ffordd, o Ddyffryn Clwyd heibio Llangernyw, gwneud canolfan ym Metws-y-coed a chau am Ddolwyddelan. Drwy ddod i mewn o’r de osgôdd aber lanwol y Conwy.[[cite:b3g-morris-dolwyddelan,dw-morris-1283]]"),
    ("The castle was taken on 18 January 1283. On 24 January the queen, waiting at Rhuddlan, paid two messengers who brought word of its fall. Morris found no trace of any longer siege, and he felt the weight of the moment: ‘a sacred spot, the birthplace of Llewelyn the Great, had been captured’.[[cite:dw-lynch,b3g-morris-dolwyddelan]]",
     "Cipiwyd y castell ar 18 Ionawr 1283. Ar 24 Ionawr talodd y frenhines, a oedd yn aros yn Rhuddlan, ddau negesydd a ddaeth â’r newydd ei fod wedi syrthio. Ni chafodd Morris ôl unrhyw warchae hwy, a theimlodd bwysau’r foment: roedd lle cysegredig, man geni Llywelyn Fawr, wedi’i gipio.[[cite:dw-lynch,b3g-morris-dolwyddelan]]"),
    ("-> battle-dolwyddelan.html | The fall of Dolwyddelan, 1283",
     "-> battle-dolwyddelan.html | Cwymp Dolwyddelan, 1283"),
    ("## What the English did with it",
     "## Beth a wnaeth y Saeson ag ef"),
    ("Edward set his own stamp on the castle at once. Cadw tells how the new garrison was hastily given white tunics, camouflage for a winter war in the mountains. William le Vavassour drew pay for crossbowmen and foot in garrison there.[[cite:dw-cadw-visit,b3g-morris-dolwyddelan]]",
     "Rhoddodd Edward ei stamp ei hun ar y castell ar unwaith. Mae Cadw yn adrodd sut y cafodd y garsiwn newydd diwnigau gwyn ar frys, cuddliw ar gyfer rhyfel gaeaf yn y mynyddoedd. Tynnodd William le Vavassour dâl am wŷr bwa croes a gwŷr traed yn y garsiwn yno.[[cite:dw-cadw-visit,b3g-morris-dolwyddelan]]"),
    ("He raised the keep higher, set up a siege engine with stone balls, and built a new tower on the west side of the ward. That west tower, a little larger than the keep but less strongly defended, is built against the older curtain, with straight joints at both ends, and its door and windows have sandstone surrounds, the only stone on the site brought from elsewhere.[[cite:dw-cadw-visit,g30-cadw-sam-dolw,dw-lynch]]",
     "Cododd y gorthwr yn uwch, gosod peiriant gwarchae â pheli carreg, a chodi tŵr newydd ar ochr orllewinol y ward. Mae’r tŵr gorllewinol hwnnw, ychydig yn fwy na’r gorthwr ond heb ei amddiffyn mor gryf, wedi’i godi yn erbyn y llenfur hŷn, gydag uniadau syth yn y ddau ben, ac mae gan ei ddrws a’i ffenestri ymylon o dywodfaen, yr unig garreg ar y safle a ddaeth o bell.[[cite:dw-cadw-visit,g30-cadw-sam-dolw,dw-lynch]]"),
    ("The castle was given into the keeping of a Welshman, Gruffudd ap Tudur, who had commanded there in 1283. Pennant found that as constable he had forty marks a year, paid in two parts at the king’s exchequer at Caernarfon.[[cite:t3a-morris-dolwyddelan,dw-pennant]]",
     "Rhoddwyd y castell yng ngofal Cymro, Gruffudd ap Tudur, a fu’n arwain yno yn 1283. Canfu Pennant ei fod, yn gwnstabl, yn cael deugain marc y flwyddyn, wedi’u talu mewn dwy ran yn nhrysorlys y brenin yng Nghaernarfon.[[cite:t3a-morris-dolwyddelan,dw-pennant]]"),
    ("The English kept soldiers at Dolwyddelan until about 1290. But their lasting hold on Gwynedd rested on the new castles by the sea, at Conwy, Caernarfon and Harlech, which ships could reach, and a castle in the mountains mattered less and less. Dafydd ap Gruffudd, meanwhile, fought on from the mountains into the summer of 1283.[[cite:dw-lynch,dw-morris-1283]]",
     "Cadwodd y Saeson filwyr yn Nolwyddelan tan tua 1290. Ond ar y cestyll newydd wrth y môr, yng Nghonwy, Caernarfon a Harlech, y gallai llongau eu cyrraedd, y gorffwysai eu gafael hir ar Wynedd, ac roedd castell yn y mynyddoedd yn cyfrif llai a llai. Yn y cyfamser ymladdodd Dafydd ap Gruffudd ymlaen o’r mynyddoedd hyd haf 1283.[[cite:dw-lynch,dw-morris-1283]]"),
    ("-> event-dafydd-fights-on.html | Dafydd fights on, 1283",
     "-> event-dafydd-fights-on.html | Dafydd yn ymladd ymlaen, 1283"),
    ("## A wasted valley",
     "## Dyffryn diffaith"),
    ("For two hundred years the castle drops out of the records. Sir John Wynn tells why the valley around it became so empty. During Owain Glyndŵr’s war, which began in 1400, green grass grew on the market place of Llanrwst and the deer fled into the churchyard. Then came the Wars of the Roses, when Dafydd ap Siencyn held his rock of Carreg y Gwalch for the house of Lancaster, and the king’s captains came against him.[[cite:dw-wynn-maredudd]]",
     "Am ddau gan mlynedd mae’r castell yn diflannu o’r cofnodion. Esbonia Syr John Wynn pam yr aeth y dyffryn o’i gwmpas mor wag. Yn ystod rhyfel Owain Glyndŵr, a ddechreuodd yn 1400, tyfai glaswellt ar sgwâr marchnad Llanrwst a ffoai’r ceirw i’r fynwent. Yna daeth Rhyfeloedd y Rhosynnau, pan ddaliodd Dafydd ap Siencyn ei graig yng Ngharreg y Gwalch dros dŷ Lancaster, a daeth capteiniaid y brenin yn ei erbyn.[[cite:dw-wynn-maredudd]]"),
    ("Early in the reign of Edward IV a local captain, Hywel ap Ieuan ap Rhys Gethin, lived in the castle. Wynn tells that after a time in Ireland Hywel came home in summer with all his men dressed in green, hiding by day and moving by night, so that the country people who saw them said they were the fairies.[[cite:dw-wynn-maredudd]]",
     "Yn gynnar yn nheyrnasiad Edward IV roedd capten lleol, Hywel ap Ieuan ap Rhys Gethin, yn byw yn y castell. Adrodda Wynn i Hywel, wedi cyfnod yn Iwerddon, ddod adref yn yr haf a’i holl wŷr mewn gwyrdd, yn cuddio liw dydd ac yn symud liw nos, fel y dywedai pobl y wlad a’u gwelodd mai’r tylwyth teg oeddynt.[[cite:dw-wynn-maredudd]]"),
    ("## Maredudd ab Ieuan comes to Dolwyddelan",
     "## Maredudd ab Ieuan yn dod i Ddolwyddelan"),
    ("Then, about 1489, Dolwyddelan found a new master. Maredudd ab Ieuan ap Robert, a gentleman of Eifionydd, bought the lease of ‘the castle and frithes of Dolwyddelan’ from the executors of Sir Ralph Berkinnet, chamberlain of North Wales. The castle, Wynn says, was then ‘in part thereof habitable’, and Maredudd moved his home into it.[[cite:g30-dwb-wynn,dw-wynn-maredudd]]",
     "Yna, tua 1489, cafodd Dolwyddelan feistr newydd. Prynodd Maredudd ab Ieuan ap Robert, bonheddwr o Eifionydd, les castell a ffriddoedd Dolwyddelan gan ysgutorion Syr Ralph Berkinnet, siambrlen Gogledd Cymru. Roedd y castell, medd Wynn, yn rhannol gyfannedd bryd hynny, a symudodd Maredudd ei gartref iddo.[[cite:g30-dwb-wynn,dw-wynn-maredudd]]"),
    ("His friends asked why he would leave his old home for a wild valley. His answer, as his grandson set it down, was that he would rather ‘fight with outlawes and thieves, than with his owne blood and kindred’. In Eifionydd the gentry were at feud, and Maredudd chose to build a new life rather than be drawn into the quarrels of his own family.[[cite:dw-wynn-maredudd,dw-pennant]]",
     "Holodd ei gyfeillion pam y gadawai ei hen gartref am ddyffryn gwyllt. Ei ateb, fel y’i cofnododd ei ŵyr, oedd y byddai’n well ganddo ymladd ag herwyr a lladron nag â’i waed a’i dylwyth ei hun. Yn Eifionydd roedd y bonedd yn ymgecru, a dewisodd Maredudd godi bywyd newydd yn hytrach na chael ei dynnu i gynhennau ei deulu ei hun.[[cite:dw-wynn-maredudd,dw-pennant]]"),
    ("He made the old castle fit to live in. He added a third storey to Llywelyn’s keep, giving another large room, and built an outside stair to the upper floor of the west tower.[[cite:dw-lynch]]",
     "Gwnaeth yr hen gastell yn addas i fyw ynddo. Ychwanegodd drydydd llawr at orthwr Llywelyn, gan roi ystafell fawr arall, a chododd risiau allanol at lawr uchaf y tŵr gorllewinol.[[cite:dw-lynch]]"),
    ("Then he built anew. He raised a house at Penamnen, the best ground in Dolwyddelan, and he moved the parish church from Bryn y Bedd to an open place and built it afresh, so strongly that it could serve as a refuge. A date of 1512 was in one of its windows. Church, castle and house stood, Wynn wrote, ‘three square, like a trivett, either a mile distant from each other’.[[cite:dw-wynn-penamnen,t3a-hp-dolwyddelan-church]]",
     "Yna cododd o’r newydd. Cododd dŷ ym Mhenamnen, y tir gorau yn Nolwyddelan, a symudodd eglwys y plwyf o Fryn y Bedd i le agored a’i chodi o’r newydd, mor gryf fel y gallai fod yn lloches. Roedd y dyddiad 1512 yn un o’i ffenestri. Safai’r eglwys, y castell a’r tŷ, meddai Wynn, yn dri sgwâr fel trybedd, filltir oddi wrth ei gilydd.[[cite:dw-wynn-penamnen,t3a-hp-dolwyddelan-church]]"),
    ("In those first years he went to church with a guard of twenty longbowmen, and a watchman stood on the rock of Carreg y Big, where he could see both church and house and raise the cry. Little by little Maredudd filled the empty farms with strong families from all round, until he could call out ‘seven score tall bowmen’, each with a jacket, a steel cap, a short sword and dagger, and his bow.[[cite:dw-wynn-penamnen,dw-pennant]]",
     "Yn y blynyddoedd cyntaf hynny âi i’r eglwys gyda gosgordd o ugain o saethwyr bwa hir, a safai gwyliwr ar graig Carreg y Big, lle gallai weld yr eglwys a’r tŷ a chodi’r gri. Fesul tipyn llanwodd Maredudd y ffermydd gwag â theuluoedd cryf o bob cwr, nes y gallai alw allan saith ugain o saethwyr bwa hir tal, pob un â siaced, cap dur, cleddyf byr a dagr, a’i fwa.[[cite:dw-wynn-penamnen,dw-pennant]]"),
    ("St Gwyddelan’s Church still stands as he built it, about 1500. Two windows keep their sixteenth-century glass, a beam in the chancel is carved with the Dolwyddelan Dragon, and his memorial brass shows him kneeling in armour.[[cite:g24-hp-dolwyddelan,dw-wynn-penamnen]]",
     "Mae Eglwys Gwyddelan yn sefyll o hyd fel y’i cododd, tua 1500. Mae dwy ffenestr yn cadw eu gwydr o’r unfed ganrif ar bymtheg, mae trawst yn y gangell wedi’i gerfio â Draig Dolwyddelan, ac mae ei gofeb bres yn ei ddangos yn penlinio mewn arfwisg.[[cite:g24-hp-dolwyddelan,dw-wynn-penamnen]]"),
    ("## From Dolwyddelan to Gwydir",
     "## O Ddolwyddelan i Wydir"),
    ("About 1500 Maredudd bought Gwydir, by the Conwy near Llanrwst, and moved there. He died at Gwydir on 18 March 1525, about sixty-five years old, and was buried in the church he had built at Dolwyddelan. His son John Wyn ap Maredudd held Gwydir, Nant Conwy, Dolwyddelan and Llanfrothen, and the family became the Wynns of Gwydir, one of the great houses of north Wales.[[cite:g30-dwb-wynn,dw-wynn-penamnen]]",
     "Tua 1500 prynodd Maredudd Wydir, wrth afon Conwy ger Llanrwst, a symud yno. Bu farw yng Ngwydir ar 18 Mawrth 1525, tua phump a thrigain oed, a’i gladdu yn yr eglwys a gododd yn Nolwyddelan. Daliai ei fab John Wyn ap Maredudd Wydir, Nant Conwy, Dolwyddelan a Llanfrothen, a daeth y teulu yn Wyniaid Gwydir, un o dai mawr gogledd Cymru.[[cite:g30-dwb-wynn,dw-wynn-penamnen]]"),
    ("His great-grandson, Sir John Wynn, wrote The History of the Gwydir Family about 1600, and it is from that book that the story of Maredudd and the castle comes. For more than a century people in north Wales prized it so much that they made fair copies of it by hand, and it was first printed in 1770.[[cite:dw-wynn-1878]]",
     "Ysgrifennodd ei or-ŵyr, Syr John Wynn, The History of the Gwydir Family tua 1600, ac o’r llyfr hwnnw y daw hanes Maredudd a’r castell. Am dros ganrif roedd pobl gogledd Cymru yn ei drysori gymaint nes iddynt wneud copïau teg ohono â llaw, ac fe’i hargraffwyd gyntaf yn 1770.[[cite:dw-wynn-1878]]"),
    ("In time the Gwydir lands passed by descent to the Barons Willoughby de Eresby. In 1878 an edition of Wynn’s book was dedicated to Clementina, Baroness Willoughby de Eresby, ‘the representative of the old Gwydir stock and the owner of the estate’.[[cite:dw-wynn-1878]]",
     "Ymhen amser aeth tiroedd Gwydir drwy etifeddiaeth i’r Barwniaid Willoughby de Eresby. Yn 1878 cyflwynwyd argraffiad o lyfr Wynn i Clementina, y Farwnes Willoughby de Eresby, cynrychiolydd hen dras Gwydir a pherchennog yr ystad.[[cite:dw-wynn-1878]]"),
    ("## Ruin and restoration",
     "## Adfail ac adfer"),
    ("By the early nineteenth century Dolwyddelan was a romantic ruin, a favourite of landscape artists. Pennant had measured its two towers, one forty feet by twenty-five and the other thirty-one by twenty, each with three floors in its day, and the castle yard between them.[[cite:dw-cadw-visit,dw-pennant]]",
     "Erbyn dechrau’r bedwaredd ganrif ar bymtheg roedd Dolwyddelan yn adfail rhamantus, yn ffefryn gan arlunwyr tirlun. Roedd Pennant wedi mesur ei ddau dŵr, un yn ddeugain troedfedd wrth bump ar hugain a’r llall yn un ar ddeg ar hugain wrth ugain, pob un â thri llawr yn ei ddydd, a buarth y castell rhyngddynt.[[cite:dw-cadw-visit,dw-pennant]]"),
    ("Then, in 1848 to 1850, Lord Willoughby de Eresby restored the keep. Floors, walls and battlements were made again, with a row of projecting stone beams. You can still see clearly where his work meets the genuine handiwork of Llywelyn Fawr beneath it.[[cite:g05-cadw-dolwyddelan,dw-lynch,dw-cadw-visit]]",
     "Yna, yn 1848 i 1850, adferodd yr Arglwydd Willoughby de Eresby y gorthwr. Gwnaed y lloriau, y muriau a’r bylchfuriau eto, gyda rhes o drawstiau carreg yn ymwthio allan. Gellir gweld yn glir o hyd ble mae ei waith ef yn cyfarfod â gwaith dilys Llywelyn Fawr oddi tano.[[cite:g05-cadw-dolwyddelan,dw-lynch,dw-cadw-visit]]"),
    ("Today the castle is listed at Grade I as a royal Welsh castle closely linked with Llywelyn Fawr and his line. Since 2024 Cadw has called it by its Welsh name, Castell Dolwyddelan, in English as well.[[cite:g05-cadw-dolwyddelan,g77-gov-cadwnames]]",
     "Heddiw mae’r castell wedi’i restru’n Radd I fel castell brenhinol Cymreig sydd â chysylltiad agos â Llywelyn Fawr a’i linach. Er 2024 mae Cadw yn ei alw wrth ei enw Cymraeg, Castell Dolwyddelan, yn Saesneg hefyd.[[cite:g05-cadw-dolwyddelan,g77-gov-cadwnames]]"),
    ("## Visiting Dolwyddelan",
     "## Ymweld â Dolwyddelan"),
    ("The castle stands high above the A470 between Betws-y-Coed and Blaenau Ffestiniog. There is no car park of its own: Cadw asks visitors to use the layby on the A470 about 500 metres to the east, and not the farm’s yard. From there a walk of about a quarter of an hour by farm tracks and small wooden bridges leads up to the castle. The station of Dolwyddelan, on the line from Llandudno to Blaenau Ffestiniog, is about two kilometres away.[[cite:dw-cadw-visit]]",
     "Saif y castell yn uchel uwchben yr A470 rhwng Betws-y-coed a Blaenau Ffestiniog. Nid oes maes parcio iddo’i hun: mae Cadw yn gofyn i ymwelwyr ddefnyddio’r gilfan ar yr A470 tua 500 metr i’r dwyrain, nid buarth y fferm. Oddi yno mae taith o tua chwarter awr ar hyd llwybrau fferm a phontydd pren bach yn arwain i fyny at y castell. Mae gorsaf Dolwyddelan, ar y lein o Landudno i Flaenau Ffestiniog, tua dau gilometr i ffwrdd.[[cite:dw-cadw-visit]]"),
    ("The inside of the castle is open from April to September on Fridays, Saturdays, Sundays and bank holidays, from 10am to 4pm, and on other days it can be seen from outside. Inside, a steep stone stair climbs to the wall walks, and from there the whole valley lies below you, with Moel Siabod above. The ground around belongs to the farm, so take care among the sheep.[[cite:dw-cadw-visit]]",
     "Mae tu mewn y castell ar agor o Ebrill i Fedi ar ddyddiau Gwener, Sadwrn, Sul a gwyliau banc, o 10am hyd 4pm, ac ar ddyddiau eraill gellir ei weld o’r tu allan. Y tu mewn, mae grisiau carreg serth yn dringo at y llwybrau ar ben y muriau, ac oddi yno mae’r dyffryn i gyd odanoch, a Moel Siabod uwchben. Mae’r tir o gwmpas yn perthyn i’r fferm, felly cymerwch ofal ymysg y defaid.[[cite:dw-cadw-visit]]"),
    ("I have built the castle again in 3D, as it might have looked about 1280, in the days of Llywelyn ap Gruffudd: the ditches cut in the rock, the bridge and gate, the keep with its stair, and Tomen Castell in the valley below. You can walk through it stop by stop.",
     "Rwyf wedi codi’r castell eto mewn 3D, fel y gallai fod wedi edrych tua 1280, yn nyddiau Llywelyn ap Gruffudd: y ffosydd yn y graig, y bont a’r porth, y gorthwr a’i risiau, a Thomen Castell yn y dyffryn islaw. Gallwch gerdded drwyddo fesul arhosfan."),
    ("-> court-dolwyddelan.html | Walk through Dolwyddelan in 3D",
     "-> court-dolwyddelan.html | Cerdded drwy Ddolwyddelan mewn 3D"),
    ("-> courts.html | All the castles and courts in 3D",
     "-> courts.html | Yr holl gestyll a llysoedd mewn 3D"),
    ("-> town-dolwyddelan.html | The village of Dolwyddelan",
     "-> town-dolwyddelan.html | Pentref Dolwyddelan"),
    ("## More on Dolwyddelan",
     "## Rhagor am Ddolwyddelan"),
    ("The story of the castle runs on into the lives of the princes who held it and the war that ended their rule. Each of these pages tells one part of it in full.",
     "Mae hanes y castell yn rhedeg ymlaen i fywydau’r tywysogion a’i daliodd a’r rhyfel a ddaeth â’u teyrnasiad i ben. Mae pob un o’r tudalennau hyn yn adrodd un rhan ohono’n llawn."),
    ("-> person-llywelyn-fawr.html | Llywelyn Fawr, born in this valley",
     "-> person-llywelyn-fawr.html | Llywelyn Fawr, a aned yn y dyffryn hwn"),
    ("-> event-llywelyn-fawr-supreme.html | Llywelyn Fawr supreme, 1218–1240",
     "-> event-llywelyn-fawr-supreme.html | Llywelyn Fawr yn ben, 1218–1240"),
    ("-> battle-dolwyddelan.html | The fall of Dolwyddelan, January 1283",
     "-> battle-dolwyddelan.html | Cwymp Dolwyddelan, Ionawr 1283"),
    ("-> event-dafydd-fights-on.html | Dafydd fights on: the last war of the princes",
     "-> event-dafydd-fights-on.html | Dafydd yn ymladd ymlaen: rhyfel olaf y tywysogion"),
]

LONG["dolwyddelan"] = dict(en=[a for a, b in _P], cy=[b for a, b in _P])
