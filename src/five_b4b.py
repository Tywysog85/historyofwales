"""Five-minute top-ups, batch b4b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("f4b-llwyd-1653", ("Llwyd 1653", "Llwyd 1653"),
   "Llyfr y Tri Aderyn, neu Arwydd i annerch y Cymry: a literal reprint of the first edition (London: J. M. Dent; Bangor: Jarvis & Foster, 1900)",
   ("Morgan Llwyd o Wynedd; digitised copy at the Internet Archive", "Morgan Llwyd o Wynedd; copi digidol yn yr Internet Archive"),
   ("The title page of 1653: ‘Dirgelwch i rai iw ddeall ac i eraill iw watwar, sef Tri aderyn yn ymddiddan, yr Eryr, "
    "a’r Golomen, a’r Gigfran. Neu Arwydd i annerch y Cymry’, in the year 1653, ‘cyn dyfod 666’, printed in London. The "
    "dialogue opens with the Eagle asking the black Raven where she is flying, and whether she is not the bird that Noah "
    "sent out of his ship, who never came back to him; the Eagle says Noah has bidden him keep the Raven quiet and keep "
    "the peace among the birds, and that as eagles are stronger than ravens, so good is stronger than evil; the Eagle "
    "asks the Dove the mystery of Noah’s Ark, and when the flood, the war, the troubles and the woe will end; the Dove "
    "answers that the secret of the Ark is shown to some, and speaks of the green leaf and the good news, that the "
    "waters will cease when the everlasting gospel is preached through all the earth.",
    "Wynebddalen 1653: ‘Dirgelwch i rai iw ddeall ac i eraill iw watwar, sef Tri aderyn yn ymddiddan, yr Eryr, a’r "
    "Golomen, a’r Gigfran. Neu Arwydd i annerch y Cymry’, yn y flwyddyn 1653, ‘cyn dyfod 666’, wedi’i argraffu yn "
    "Llundain. Mae’r ymddiddan yn agor â’r Eryr yn gofyn i’r Gigfran ddu i ble y mae’n ehedeg, ac onid hi yw’r aderyn a "
    "ddanfonodd Noa allan o’i long na ddaeth yn ôl fyth ato; dywed yr Eryr fod Noa wedi peri iddo lonyddu’r Gigfran a "
    "chadw heddwch ymysg yr adar, ac fel y mae’r eryrod yn gryfach na’r cigfrain, felly mae’r da yn gryfach na’r drwg; "
    "gofyn yr Eryr i’r Golomen beth yw dirgelwch Arch Noa, a pha bryd y daw diwedd ar y diluw, y rhyfel, y trafferthion "
    "a’r gwae; ateb y Golomen mai cyfrinach i’w dangos i rai yw Arch Noa, a sonia am y ddeilen werdd a’r newydd da, y "
    "peidia dŵr y diluw pan bregethir yr efengyl dragwyddol drwy’r holl ddaear."),
   "https://archive.org/details/llyfrytriaderyn00llwygoog")

_c("f4b-llwyd-reprints", ("Internet Archive", "Internet Archive"),
   "Dirgelwch i rai iw ddeall ac i eraill iw watwar, sef tri aderyn yn ymddiddan … neu arwydd i annerch y Cymru (editions of 1714 and 1778)",
   ("Eighteenth-century printed books, digitised at the Internet Archive", "Llyfrau printiedig y ddeunawfed ganrif, wedi’u digido yn yr Internet Archive"),
   ("Two eighteenth-century printings of Morgan Llwyd’s book of the three birds talking, one of 1714 and one of 1778, "
    "both keeping the date of the first edition, 1653.",
    "Dau argraffiad o’r ddeunawfed ganrif o lyfr Morgan Llwyd am y tri aderyn yn ymddiddan, un o 1714 ac un o 1778, y "
    "ddau’n cadw dyddiad yr argraffiad cyntaf, 1653."),
   "https://archive.org/details/bim_eighteenth-century_dirgelwch-i-rai-iw-ddeal_llwyd-morgan_1778")


# ---------------------------------------------------------------- The Ryder Cup in Wales
ADD["event:The Ryder Cup in Wales"] = dict(
    en=[
        "## Welsh golfers in the Cup",
        "Sir Terry’s extra day was a gift to the sponsors, but for Wales the Cup was something older and deeper: a "
        "homecoming for a game in which Welsh golfers had already made their mark. The greatest of the early ones was "
        "Dai Rees. He was born on 31 March 1913 at Font-y-gary near Barry, the son of the professional at the Leys Golf "
        "Club, and he began to play at the age of five. In 1925 the family moved to Aberdare, where his father took "
        "charge of the club at Abernant, and there in 1929 the young Dai began as his father’s deputy.[[cite:pm-drees-dwb]]",
        "Dai Rees played in nine Ryder Cups from 1937 to 1961. He captained the team five times, in 1955, 1957, 1959, "
        "1961 and 1967, the last as non-playing captain. The height of his career came at Lindrick in Yorkshire in 1957, when his side beat the United "
        "States by 7½ points to 4½. It was the only time that Britain and Ireland beat the Americans between 1933 and "
        "1985, and that year he was voted BBC Sports Personality of the Year. In 1958 he was made a CBE, a rare honour "
        "for a sportsman then, and all his life he was proud of his Welsh roots.[[cite:pm-drees-dwb,g55-wo-drees]]",
        "A generation later came Ian Woosnam. He won the Masters at Augusta in 1991 and was the best golfer in the "
        "world for fifty weeks in 1991 and 1992. He played in eight Ryder Cups in a row, from 1983 to 1997, and was on "
        "the winning side in four of them. In 2006, only four years before the Cup came to Newport, he captained Europe "
        "to an 18½ to 9½ victory over the United States at the K Club in Ireland.[[cite:g60-wshof-woosnam,g60-bbc-woosnam-captain]]",
        "## From Coldra House to the Twenty Ten",
        "The ground on which Europe won in 2010 had a long story of its own. Coldra House, the old house at the heart "
        "of the resort, was built in the 1860s by the Powell family. In 1940 it opened as the Lydia Beynon Maternity "
        "Hospital, where Terry Matthews was born three years later. The hospital closed in 1977, and in 1980 his "
        "company bought the empty house in which he had come into the world.[[cite:g66-coflein-coldra]]",
        "It grew step by step. A hotel of seventeen bedrooms opened in 1982, and from 1983 it was named the best hotel "
        "in Wales by the Egon Ronay guide five years running. The Roman Road was its first championship course, and in "
        "1999 a great five-star hotel was added. Before the Ryder Cup came, the resort had already staged the Wales "
        "Open.[[cite:g66-celtic-story]]",
        "The Twenty Ten itself was built on the bones of an older course. Nine of its holes came from the eighteen laid "
        "out by Robert Trent Jones Junior, but they were so much remodelled that they were hard to know, and a bridge "
        "costing £2 million was built to carry players to the practice range.[[cite:tx-ryder-irishtimes]]",
        "## After the Cup",
        "Four years after McDowell’s last putt, the same hotel was host to a different kind of gathering. On 4 and 5 "
        "September 2014 the leaders of the twenty-eight member states of NATO met in Wales, at the resort near "
        "Newport, the largest gathering of world leaders ever held in the United Kingdom.[[cite:g18-crs-nato,g66-celtic-story]]",
        "It was the first time in a generation that Britain had welcomed the leaders of the alliance, the last time "
        "being in London twenty-four years before. Some sixty heads of government came, with 4,000 delegates and "
        "officials, and Cardiff Castle, the Royal Welsh College of Music and Drama and Tredegar House were used for "
        "their dinners and receptions.[[cite:g18-bbc-nato-numbers]]",
        "Sir Terry had always hoped for such a day. “I think the resort can act as a magnet,” he said, “to draw new "
        "investment into Wales from across the UK and overseas.” When he later took the lead of the Swansea Bay City "
        "Region, it was the Ryder Cup and the NATO summit that had put his Newport venue before the eyes of the "
        "world.[[cite:g66-celtic-story,g66-bbc-tmatthews-network]] Tony Lewis had wished for a growth of "
        "self-confidence in Wales. From Dai Rees at Lindrick to the rain-soaked Monday at Newport, the Cup had given "
        "Wales a place on the world’s stage, and Wales had shown that it could fill it.[[cite:tx-ryder-bbc01]]",
    ],
    cy=[
        "## Golffwyr Cymru yn y Cwpan",
        "Rhodd i’r noddwyr oedd diwrnod ychwanegol Syr Terry, ond i Gymru yr oedd y Cwpan yn rhywbeth hŷn a dyfnach: "
        "dod adref i gamp yr oedd golffwyr Cymru eisoes wedi gadael eu hôl arni. Y mwyaf o’r rhai cynnar oedd Dai Rees. "
        "Fe’i ganed ar 31 Mawrth 1913 yn Ffont-y-gari ger y Barri, yn fab i broffesiynolwr Clwb Golff y Leys, a dechreuodd "
        "chwarae yn bump oed. Yn 1925 symudodd y teulu i Aberdâr, lle cafodd ei dad ofal y clwb yn Abernant, ac yno yn "
        "1929 y dechreuodd y Dai ifanc fel dirprwy i’w dad.[[cite:pm-drees-dwb]]",
        "Chwaraeodd Dai Rees mewn naw Cwpan Ryder rhwng 1937 ac 1961. Bu’n gapten bum gwaith, yn 1955, 1957, "
        "1959, 1961 a 1967, y tro olaf pan oedd yn gapten heb chwarae. Daeth uchafbwynt ei yrfa yn Lindrick yn Swydd Efrog yn 1957, pan gurodd ei dîm yr Unol "
        "Daleithiau o 7½ pwynt i 4½. Dyna’r unig dro i Brydain ac Iwerddon guro’r Americanwyr rhwng 1933 a 1985, a’r "
        "flwyddyn honno fe’i dewiswyd yn Bersonoliaeth Chwaraeon y Flwyddyn y BBC. Yn 1958 fe’i gwnaed yn CBE, anrhydedd "
        "brin i chwaraewr bryd hynny, a thrwy gydol ei oes yr oedd yn falch o’i wreiddiau Cymreig.[[cite:pm-drees-dwb,g55-wo-drees]]",
        "Genhedlaeth yn ddiweddarach daeth Ian Woosnam. Enillodd y Meistri yn Augusta yn 1991, a bu’n golffiwr gorau’r "
        "byd am hanner can wythnos yn 1991 a 1992. Chwaraeodd mewn wyth Cwpan Ryder yn olynol, o 1983 hyd 1997, ac yr "
        "oedd ar yr ochr fuddugol mewn pedwar ohonynt. Yn 2006, bedair blynedd yn unig cyn i’r Cwpan ddod i Gasnewydd, "
        "arweiniodd Ewrop yn gapten i fuddugoliaeth o 18½ i 9½ dros yr Unol Daleithiau yn y K Club yn Iwerddon.[[cite:g60-wshof-woosnam,g60-bbc-woosnam-captain]]",
        "## O Dŷ Coldra i’r Twenty Ten",
        "Yr oedd gan y tir lle’r enillodd Ewrop yn 2010 ei hanes hir ei hun. Codwyd Tŷ Coldra, yr hen dŷ yng nghanol y "
        "gyrchfan, yn y 1860au gan deulu Powell. Yn 1940 agorodd yn Ysbyty Mamolaeth Lydia Beynon, lle ganed Terry "
        "Matthews dair blynedd yn ddiweddarach. Caeodd yr ysbyty yn 1977, ac yn 1980 prynodd ei gwmni ef y tŷ gwag lle "
        "daethai i’r byd.[[cite:g66-coflein-coldra]]",
        "Tyfodd gam wrth gam. Agorodd gwesty o ddwy ystafell wely ar bymtheg yn 1982, ac o 1983 fe’i henwyd yn westy "
        "gorau Cymru gan arweinlyfr Egon Ronay bum mlynedd yn olynol. Y Roman Road oedd ei gwrs pencampwriaeth cyntaf, "
        "ac yn 1999 ychwanegwyd gwesty mawr pum seren. Cyn i Gwpan Ryder ddod, yr oedd y gyrchfan eisoes wedi cynnal "
        "Pencampwriaeth Agored Cymru.[[cite:g66-celtic-story]]",
        "Codwyd y Twenty Ten ei hun ar esgyrn cwrs hŷn. Daeth naw o’i dyllau o’r deunaw a osodwyd gan Robert Trent Jones "
        "Iau, ond fe’u hailluniwyd gymaint nes eu bod yn anodd eu hadnabod, a chodwyd pont a gostiodd £2 filiwn i gludo’r "
        "chwaraewyr i’r maes ymarfer.[[cite:tx-ryder-irishtimes]]",
        "## Wedi’r Cwpan",
        "Bedair blynedd ar ôl pyt olaf McDowell, croesawodd yr un gwesty gynulliad o fath gwahanol. Ar 4 a 5 Medi 2014 "
        "cyfarfu arweinwyr wyth aelod-wladwriaeth ar hugain NATO yng Nghymru, yn y gyrchfan ger Casnewydd, y cynulliad "
        "mwyaf o arweinwyr y byd a gynhaliwyd erioed yn y Deyrnas Unedig.[[cite:g18-crs-nato,g66-celtic-story]]",
        "Dyma’r tro cyntaf ers cenhedlaeth i Brydain groesawu arweinwyr y gynghrair, a’r tro diwethaf yn Llundain bedair "
        "blynedd ar hugain ynghynt. Daeth tua thrigain o benaethiaid llywodraeth, gyda 4,000 o gynrychiolwyr a "
        "swyddogion, a defnyddiwyd Castell Caerdydd, Coleg Brenhinol Cerdd a Drama Cymru a Thŷ Tredegar ar gyfer eu "
        "ciniawau a’u derbyniadau.[[cite:g18-bbc-nato-numbers]]",
        "Yr oedd Syr Terry wedi gobeithio erioed am ddiwrnod o’r fath. “Credaf y gall y gyrchfan fod yn fagnet,” meddai, "
        "“i ddenu buddsoddiad newydd i Gymru o bob rhan o’r Deyrnas Unedig a thramor.” Pan gymerodd yn ddiweddarach "
        "awenau Dinas-Ranbarth Bae Abertawe, Cwpan Ryder ac uwchgynhadledd NATO oedd wedi dod â’i gyrchfan yng "
        "Nghasnewydd o flaen llygaid y byd.[[cite:g66-celtic-story,g66-bbc-tmatthews-network]] Yr oedd Tony Lewis wedi "
        "dymuno gweld hunanhyder Cymru’n tyfu. O Dai Rees yn Lindrick i’r dydd Llun gwlyb yng Nghasnewydd, rhoddodd y "
        "Cwpan le i Gymru ar lwyfan y byd, a dangosodd Cymru y gallai ei lenwi.[[cite:tx-ryder-bbc01]]",
    ],
)


# ---------------------------------------------------------------- Cantre'r Gwaelod
ADD["legend:cantre"] = dict(
    en=[
        "## The scholars and the sluice gates",
        "The poets sang of Gwyddno’s loss; the scholars who came after them tried to find it on the map. In 1662 "
        "Robert Vaughan of Hengwrt wrote of the Lowland Hundred ‘overwhelmed by the sea and drowned’, where ‘still a "
        "great stone wall, made as a fence against the sea may be clearly seen… called Sarn Badric’. Lewis Morris held "
        "that there had been dams between the land and the sea, and that the floodgates were left open by drunkenness. "
        "He placed Caer Wyddno at a patch of rough ground seven miles west-north-west of Aberystwyth, at the end of Sarn "
        "Gynfelyn.[[cite:g65-wcd-gwyddno]]",
        "Iolo Morganwg laid the blame on Seithennin, and in 1803 William Owen Pughe was the first to make Seithennin the "
        "keeper of the sea walls and the floodgates. So the shape in which the story is told at the top of this page, "
        "the wall, the gates and the keeper at the feast, was settled only some two hundred years ago, on top of the "
        "far older poem of the maiden and the fountain.[[cite:g65-wcd-gwyddno]]",
        "By then the drowned land had a place in the gazetteers too. Samuel Lewis described a tract ‘of great fertility "
        "and beauty’, with sixteen fortified towns under Gwyddno Garanhir, lying between Aberdyfi and Harlech and "
        "swallowed by the sea about AD 500.[[cite:g23-lewis-aberdovey]] In 1785 Charles Dibdin wrote the song The Bells "
        "of Aberdovey for his opera Liberty Hall, and carried the drowned bells of the bay to stages far beyond "
        "Wales.[[cite:g05-countryfile-aberdovey]]",
        "## Gwyddno’s hamper and weir",
        "Gwyddno is more than the king of a lost country. In Culhwch and Olwen the giant Ysbaddaden asks for the hamper "
        "of Gwyddno Garanhir to feed the guests at his daughter’s wedding. It is one of the Thirteen Treasures of the "
        "Island of Britain: put food for one man into it, and food for a hundred will be found.[[cite:g65-wcd-gwyddno]]",
        "In Hanes Taliesin it is Gwyddno who owns the weir, Cored Wyddno, the fish trap on the shore where the child "
        "Taliesin was found. The genealogists gave him a family too. Some copies of Bonedd Gwŷr y Gogledd make him "
        "Gwyddno ap Cawrdaf, while Ieuan Brechfa, about 1500, and the genealogies of the sixteenth century make him "
        "Gwyddno ap Clydno of Meirionnydd and lord of Cantref y Gwaelod; others call him lord of Ceredigion. In the "
        "dialogue of the Black Book, Gwyddno is given quarter by Gwyn ap Nudd.[[cite:g65-wcd-gwyddno]]",
        "## Helig and the sands of the north",
        "Gwyddno was not alone. On the other side of Eryri the same fate was told of Helig ap Glannog, and the old "
        "pedigrees name the two together as the men ‘whose territory the sea over-ran’. Helig’s land, Tyno Helig, was a "
        "low-lying tract on the north coast from Ynys Seiriol to Penmaenmawr, of which the Lavan Sands are a part, and "
        "his father Glannog gave his name to Ynys Glannog, the old name of Ynys Seiriol.[[cite:sp-helig-lbs]]",
        "Between 1621 and 1626 Sir John Wynn of Gwydir wrote of Helig’s ‘moste fruytfulle and pleasant vale’, and of his "
        "palace whose ruins could be seen two miles out in the sea. When the sea came in suddenly, he wrote, Helig and "
        "his people ran to the hill, wringing their hands and calling to God for mercy, and the point of that hill is "
        "still called Trwyn yr Wylfa, the point of mourning.[[cite:sp-helig-lbs]]",
        "Sailors said that they could trace the ruins of Llys Helig in calm weather, midway between Penmaenmawr and the "
        "Great Orme. They were inspected in 1864 and again between 1906 and 1909, and in September 1908 W. Ashton saw "
        "straight lines of tumbled walls, 400 to 500 yards round. Helig is remembered too as the father of saints, and "
        "the older pedigrees name Boda, Gwynin and Brothen as his grandsons.[[cite:sp-helig-lbs]]",
        "## What the peat remembers",
        "Back in Cardigan Bay, the shore itself has begun to tell what lay beneath the water. A study from Lampeter in "
        "1985 showed that the drowned forest at Borth grew between 5,000 and 4,500 years ago, before the peat covered "
        "it, and found a hearth of about 4,000 years ago, a tool of antler, flints and part of an aurochs. In 2011 and "
        "2012 the footprints of people and animals, post holes and burnt stones were found in the hardened peat at "
        "Upper Borth, and in January 2014 the storms laid bare a walkway of woven, coppiced timber.[[cite:t3e-rcahmw-cantre]]",
        "The CHERISH project found that about 5,000 years ago much of this land was a forest of pine and oak, drowned as "
        "the water rose and the great bog of Cors Fochno began to form. In 2022 researchers from Swansea University and "
        "the University of Oxford pointed to two round islands off Ceredigion on the Gough Map of about 1360, each about "
        "half the size of Anglesey, and asked whether they could be the last of the lost land.[[cite:t3e-rcahmw-cantre]]",
        "On the sea front at Borth now stands Maen y Clochydd, the Bell-ringer’s Stone, made by Ben Dearnley in 2014. It "
        "carries a bronze ship’s bell, a carving of the drowning of Maes Gwyddno and a couplet from J. J. Williams’ poem "
        "‘Clychau Cantre’r Gwaelod’. From the Black Book to the bell at Borth, the people of this coast have never let "
        "the country of Gwyddno be forgotten.[[cite:t3e-rcahmw-cantre]]",
    ],
    cy=[
        "## Yr ysgolheigion a’r llifddorau",
        "Canodd y beirdd am golled Gwyddno; ceisiodd yr ysgolheigion a ddaeth ar eu hôl ei chanfod ar y map. Yn 1662 "
        "ysgrifennodd Robert Vaughan o’r Hengwrt am y Cantref Gwaelod a orlifwyd gan y môr a’i foddi, lle gellid gweld yn "
        "eglur o hyd fur mawr o gerrig a wnaed yn glawdd rhag y môr, a elwid Sarn Badrig. Credai Lewis Morris fod argaeau "
        "wedi bod rhwng y tir a’r môr, a bod y llifddorau wedi’u gadael ar agor drwy feddwdod. Gosododd Gaer Wyddno ar "
        "ddarn o dir garw saith milltir i’r gorllewin-ogledd-orllewin o Aberystwyth, ar ben Sarn Gynfelyn.[[cite:g65-wcd-gwyddno]]",
        "Rhoddodd Iolo Morganwg y bai ar Seithennin, ac yn 1803 William Owen Pughe oedd y cyntaf i wneud Seithennin yn "
        "geidwad y morgloddiau a’r llifddorau. Felly dim ond tua dau gan mlynedd yn ôl y setlwyd y ffurf y dywedir yr "
        "hanes ynddi ar frig y dudalen hon, y mur, y dorau a’r ceidwad yn y wledd, ar ben y gerdd lawer hŷn am y forwyn "
        "a’r ffynnon.[[cite:g65-wcd-gwyddno]]",
        "Erbyn hynny yr oedd gan y tir a foddwyd le yn y geiriaduron daearyddol hefyd. Disgrifiodd Samuel Lewis dir o "
        "ffrwythlondeb a harddwch mawr, ag un dref gaerog ar bymtheg dan Wyddno Garanhir, yn gorwedd rhwng Aberdyfi a "
        "Harlech ac wedi’i lyncu gan y môr tua 500 OC.[[cite:g23-lewis-aberdovey]] Yn 1785 ysgrifennodd Charles Dibdin y "
        "gân The Bells of Aberdovey ar gyfer ei opera Liberty Hall, a chludo clychau boddedig y bae i lwyfannau ymhell "
        "y tu hwnt i Gymru.[[cite:g05-countryfile-aberdovey]]",
        "## Mwys a chored Gwyddno",
        "Mae Gwyddno yn fwy na brenin gwlad goll. Yn Culhwch ac Olwen mae’r cawr Ysbaddaden yn gofyn am fwys Gwyddno "
        "Garanhir i fwydo’r gwesteion ym mhriodas ei ferch. Mae’n un o Dri Thlws ar Ddeg Ynys Prydain: rhowch ynddo fwyd "
        "i un dyn, a cheir ynddo fwyd i gant.[[cite:g65-wcd-gwyddno]]",
        "Yn Hanes Taliesin, Gwyddno biau’r gored, Cored Wyddno, y trap pysgod ar y lan lle cafwyd y plentyn Taliesin. "
        "Rhoddodd yr achwyr deulu iddo hefyd. Mae rhai copïau o Fonedd Gwŷr y Gogledd yn ei wneud yn Wyddno ap Cawrdaf, "
        "tra bo Ieuan Brechfa, tua 1500, ac achau’r unfed ganrif ar bymtheg yn ei wneud yn Wyddno ap Clydno o "
        "Feirionnydd ac yn arglwydd Cantref y Gwaelod; geilw eraill ef yn arglwydd Ceredigion. Yn ymddiddan y Llyfr Du, "
        "rhoddir nawdd i Wyddno gan Wyn ap Nudd.[[cite:g65-wcd-gwyddno]]",
        "## Helig a thywod y gogledd",
        "Nid Gwyddno oedd yr unig un. Yr ochr arall i Eryri adroddid yr un dynged am Helig ap Glannog, ac mae’r hen achau "
        "yn enwi’r ddau gyda’i gilydd fel y gwŷr y gorlifodd y môr eu tir. Gwastatir isel ar arfordir y gogledd o Ynys "
        "Seiriol i Benmaenmawr oedd tir Helig, Tyno Helig, a Thraeth Lafan yn rhan ohono, a rhoddodd ei dad Glannog ei "
        "enw i Ynys Glannog, hen enw Ynys Seiriol.[[cite:sp-helig-lbs]]",
        "Rhwng 1621 a 1626 ysgrifennodd Syr John Wynn o Wydir am ddyffryn ffrwythlon a hyfryd Helig, ac am ei lys y "
        "gellid gweld ei adfeilion ddwy filltir allan yn y môr. Pan ddaeth y môr i mewn yn ddisymwth, meddai, rhedodd "
        "Helig a’i bobl i’r bryn, gan wasgu eu dwylo a galw ar Dduw am drugaredd, a gelwir trwyn y bryn hwnnw hyd heddiw "
        "yn Drwyn yr Wylfa, trwyn y galar.[[cite:sp-helig-lbs]]",
        "Dywedai morwyr y gallent ddilyn adfeilion Llys Helig mewn tywydd tawel, hanner ffordd rhwng Penmaenmawr a’r "
        "Gogarth. Fe’u harchwiliwyd yn 1864 ac eto rhwng 1906 a 1909, ac ym mis Medi 1908 gwelodd W. Ashton linellau "
        "syth o furiau wedi cwympo, 400 i 500 llath o gylch. Cofir Helig hefyd fel tad saint, ac mae’r achau hŷn yn enwi "
        "Boda, Gwynin a Brothen yn wyrion iddo.[[cite:sp-helig-lbs]]",
        "## Yr hyn a gofia’r mawn",
        "Yn ôl ym Mae Ceredigion, mae’r lan ei hun wedi dechrau dweud beth oedd dan y dŵr. Dangosodd astudiaeth o "
        "Lanbedr Pont Steffan yn 1985 fod y goedwig foddedig yn y Borth wedi tyfu rhwng 5,000 a 4,500 o flynyddoedd yn "
        "ôl, cyn i’r mawn ei gorchuddio, a chafwyd aelwyd o tua 4,000 o flynyddoedd yn ôl, offeryn o gorn carw, cerrig "
        "fflint a rhan o fual. Yn 2011 a 2012 cafwyd olion traed pobl ac anifeiliaid, tyllau pyst a cherrig llosg yn y "
        "mawn caled yn y Borth Uchaf, ac ym mis Ionawr 2014 dinoethodd y stormydd lwybr o goed prysg wedi’u plethu.[[cite:t3e-rcahmw-cantre]]",
        "Canfu prosiect CHERISH fod llawer o’r tir hwn tua 5,000 o flynyddoedd yn ôl yn goedwig o binwydd a derw, a "
        "foddwyd wrth i’r dŵr godi ac i gors fawr Cors Fochno ddechrau ffurfio. Yn 2022 tynnodd ymchwilwyr o Brifysgol "
        "Abertawe a Phrifysgol Rhydychen sylw at ddwy ynys gron oddi ar Geredigion ar Fap Gough o tua 1360, pob un tua "
        "hanner maint Môn, a gofyn ai gweddillion olaf y tir coll y gallent fod.[[cite:t3e-rcahmw-cantre]]",
        "Ar lan y môr yn y Borth heddiw saif Maen y Clochydd, a wnaed gan Ben Dearnley yn 2014. Mae arno gloch llong o "
        "efydd, cerfiad o foddi Maes Gwyddno a chwpled o gerdd J. J. Williams, ‘Clychau Cantre’r Gwaelod’. O’r Llyfr Du "
        "i’r gloch yn y Borth, nid yw pobl yr arfordir hwn erioed wedi gadael i wlad Gwyddno fynd yn angof.[[cite:t3e-rcahmw-cantre]]",
    ],
)


# ---------------------------------------------------------------- Sir Robert Jones
ADD["person:robert-jones-surgeon"] = dict(
    en=[
        "## A family of bonesetters",
        "The splint that saved so many soldiers in France, and the skill that Robert Jones carried to it, had their "
        "roots on Anglesey. In the eighteenth century a boy was the only one saved from a shipwreck off "
        "Llanfairynghornwy. He spoke only Spanish, and a childless couple named Thomas of Maes took him in. He became "
        "the first of a line of meddygon esgyrn, bonesetters, and for at least twelve generations one of his "
        "descendants or more has worked in the care of bones.[[cite:pi-hot-dwb,g48-bbc-hot-dna]]",
        "Evan Thomas, who lived from 1735 to 1814, won a great name across north Wales and the border, and Viscount "
        "Bulkeley set up a memorial to him at Llanfairynghornwy as a benefactor of the people. His grandson, another "
        "Evan Thomas, moved to Liverpool about 1835 and treated diseases of the bones and joints with long rest, so that "
        "many a limb was saved from the knife. All five of his sons became doctors.[[cite:pi-hot-dwb]]",
        "The eldest of them was Hugh Owen Thomas, born at Bodedern on 23 August 1834. He studied at Edinburgh and in "
        "London and Paris, and in 1866 he set up at 11 Nelson Street, the house where his nephew Robert would later "
        "live. There he had a workshop in which a smith and a leather worker made splints to his own design. In 1875 "
        "his book Diseases of the Hip, Knee, and Ankle Joints first described the splints for the hip and knee that "
        "made his name known around the world.[[cite:pi-hot-dwb]]",
        "## Carrying on the work",
        "So the young man who came to Nelson Street at sixteen was learning a craft handed down through his own "
        "family for well over a century. In 1889 Robert Jones became a Fellow of the Royal College of Surgeons of "
        "Edinburgh, and in the same year honorary surgeon to the Royal Southern Hospital in Liverpool.[[cite:g49-rjah-factsheet,pi-rjs-dwb]]",
        "Hugh Owen Thomas died on 6 January 1891, at the age of fifty-seven, and the grief in Liverpool was "
        "astonishing. No other pioneer did so much to lay down the principles of orthopaedic surgery, and it was his "
        "nephew, whom he had trained, who brought his teaching and his splints before the whole medical profession.[[cite:pi-hot-dwb]]",
        "## What the splint achieved",
        "It was the war that proved how much that teaching was worth. Robert Jones was the first orthopaedic surgeon to "
        "join the Army Medical Staff, and he trained surgeons who came to him from Europe, New Zealand, Australia and "
        "the United States.[[cite:g49-rcs-jones]] His Notes on Military Orthopaedics, of 1917, became a book that no army "
        "surgeon could do without, and in the same year he was knighted.[[cite:g49-pmc-jones,g49-rjah-factsheet]]",
        "The figures tell the story. Before the Thomas splint, some eighty men in every hundred with a compound fracture "
        "died of it; with the splint the toll fell to about twenty.[[cite:g49-rcs-jones]] One later account "
        "puts the fall even lower, from eighty in the hundred in 1916 to eight by the end of the war.[[cite:g48-bbc-hot-dna]] "
        "When the fighting was over, orthopaedic hospitals built on his ideas were opened across Britain.[[cite:g49-rcs-jones]]",
        "## From Baschurch to Oswestry",
        "Among them all, the hospital closest to his heart was the one he had built with Agnes Hunt. He first met her in "
        "1903, and in 1904 he became honorary surgeon to her home at Baschurch. In 1921 the home moved to Oswestry, a few "
        "miles from the Welsh border, as the Shropshire Orthopaedic Hospital.[[cite:g49-rjah-factsheet]]",
        "Sir Robert died in 1933, at the age of seventy-five, and that same year the hospital took the name it bears "
        "today, the Robert Jones and Agnes Hunt Orthopaedic Hospital. The boy from Rhyl, heir to the bonesetters of "
        "Anglesey, is still remembered every day in the work of the hospital that carries his name.[[cite:g49-rjah-factsheet]]",
    ],
    cy=[
        "## Teulu o feddygon esgyrn",
        "Yr oedd gwreiddiau’r sblint a achubodd gynifer o filwyr yn Ffrainc, a’r ddawn a ddygodd Robert Jones ati, ym "
        "Môn. Yn y ddeunawfed ganrif bachgen oedd yr unig un a achubwyd o long a ddrylliwyd ger Llanfairynghornwy. "
        "Sbaeneg yn unig a siaradai, a chymerwyd ef i mewn gan bâr di-blant o’r enw Thomas o’r Maes. Daeth yn gyntaf o "
        "linach o feddygon esgyrn, ac am o leiaf ddeuddeg cenhedlaeth bu un neu ragor o’i ddisgynyddion yn gweithio ym "
        "maes gofal esgyrn.[[cite:pi-hot-dwb,g48-bbc-hot-dna]]",
        "Enillodd Evan Thomas, a fu fyw o 1735 hyd 1814, enw mawr drwy ogledd Cymru a’r gororau, a chododd yr Is-iarll "
        "Bulkeley gofeb iddo yn Llanfairynghornwy fel cymwynaswr i’r bobl. Symudodd ei ŵyr, Evan Thomas arall, i Lerpwl "
        "tua 1835 a thrin clefydau’r esgyrn a’r cymalau â gorffwys hir, fel yr achubwyd llawer aelod rhag y gyllell. Daeth "
        "pob un o’i bum mab yn feddyg.[[cite:pi-hot-dwb]]",
        "Yr hynaf ohonynt oedd Hugh Owen Thomas, a aned ym Modedern ar 23 Awst 1834. Astudiodd yng Nghaeredin ac yn "
        "Llundain a Pharis, ac yn 1866 sefydlodd yn 11 Nelson Street, y tŷ lle byddai ei nai Robert yn byw yn "
        "ddiweddarach. Yno yr oedd ganddo weithdy lle gwnâi gof a gweithiwr lledr sblintiau i’w gynllun ei hun. Yn 1875 "
        "disgrifiodd ei lyfr Diseases of the Hip, Knee, and Ankle Joints am y tro cyntaf y sblintiau i’r glun a’r pen-glin "
        "a wnaeth ei enw’n hysbys drwy’r byd.[[cite:pi-hot-dwb]]",
        "## Parhau’r gwaith",
        "Felly yr oedd y llanc a ddaeth i Nelson Street yn un ar bymtheg oed yn dysgu crefft a drosglwyddwyd yn ei "
        "deulu ei hun ers ymhell dros ganrif. Yn 1889 daeth Robert Jones yn Gymrawd o Goleg Brenhinol Llawfeddygon "
        "Caeredin, a’r un flwyddyn yn llawfeddyg mygedol i Ysbyty’r Royal Southern yn Lerpwl.[[cite:g49-rjah-factsheet,pi-rjs-dwb]]",
        "Bu farw Hugh Owen Thomas ar 6 Ionawr 1891, yn hanner cant a saith oed, ac yr oedd y galar yn Lerpwl yn "
        "rhyfeddol. Ni wnaeth yr un arloeswr arall gymaint i osod egwyddorion llawfeddygaeth orthopedig, a’i nai, a "
        "hyfforddwyd ganddo, a ddug ei ddysgeidiaeth a’i sblintiau gerbron yr holl alwedigaeth feddygol.[[cite:pi-hot-dwb]]",
        "## Yr hyn a gyflawnodd y sblint",
        "Y rhyfel a brofodd gymaint oedd gwerth y ddysgeidiaeth honno. Robert Jones oedd y llawfeddyg orthopedig cyntaf "
        "i ymuno â Staff Meddygol y Fyddin, a hyfforddodd lawfeddygon a ddaeth ato o Ewrop, Seland Newydd, Awstralia a’r "
        "Unol Daleithiau.[[cite:g49-rcs-jones]] Daeth ei Notes on Military Orthopaedics, o 1917, yn llyfr na allai’r un "
        "llawfeddyg yn y fyddin wneud hebddo, a’r un flwyddyn cafodd ei urddo’n farchog.[[cite:g49-pmc-jones,g49-rjah-factsheet]]",
        "Mae’r ffigurau’n adrodd yr hanes. Cyn sblint Thomas, byddai tua phedwar ugain o bob cant o’r dynion â thoriad "
        "agored yn marw ohono; gyda’r sblint disgynnodd y nifer i tua ugain.[[cite:g49-rcs-jones]] Mae "
        "un hanes diweddarach yn rhoi’r cwymp yn is fyth, o bedwar ugain o bob cant yn 1916 i wyth erbyn diwedd y "
        "rhyfel.[[cite:g48-bbc-hot-dna]] Wedi i’r ymladd ddod i ben, agorwyd ysbytai orthopedig ar sail ei syniadau ar "
        "draws Prydain.[[cite:g49-rcs-jones]]",
        "## O Baschurch i Groesoswallt",
        "O’r rhain i gyd, yr ysbyty agosaf at ei galon oedd yr un a gododd gydag Agnes Hunt. Fe’i cyfarfu gyntaf yn "
        "1903, ac yn 1904 daeth yn llawfeddyg mygedol i’w chartref yn Baschurch. Yn 1921 symudodd y cartref i "
        "Groesoswallt, ychydig filltiroedd o’r ffin â Chymru, fel Ysbyty Orthopedig Swydd Amwythig.[[cite:g49-rjah-factsheet]]",
        "Bu farw Syr Robert yn 1933, yn saith deg a phump oed, a’r un flwyddyn cymerodd yr ysbyty yr enw sydd arno "
        "heddiw, Ysbyty Orthopedig Robert Jones ac Agnes Hunt. Cofir y bachgen o’r Rhyl, etifedd meddygon esgyrn Môn, "
        "bob dydd o hyd yng ngwaith yr ysbyty sy’n dwyn ei enw.[[cite:g49-rjah-factsheet]]",
    ],
)


# ---------------------------------------------------------------- Early written Welsh
ADD["event:Early written Welsh"] = dict(
    en=[
        "## The first poems and the scholars’ notes",
        "The prose came first, and the poetry was not far behind. Two sets of englynion, the oldest Welsh poetry to "
        "survive in a manuscript, were added to a copy of the Latin poet Juvencus, now at Cambridge, in the late ninth "
        "or early tenth century.[[cite:bk3-huws-five]] It was Sir Ifor Williams, the son of a quarryman of Tregarth, who "
        "worked out what those verses meant.[[cite:bk3-ifor-dwb,pm-ifw-dwb]]",
        "Juvencus was not the only book the monks of Wales were reading. Copies of Ovid, of Juvencus and of Martianus "
        "Capella survive with many words explained in the margins in Old Welsh of the ninth century. They show, in the "
        "words of J. E. Lloyd, that the studies of the monks were not confined to the Scriptures, but ‘ranged over a "
        "fairly wide field’.[[cite:bk3-lloyd-glosses]]",
        "From Wales too comes the Computus Fragment, written in the tenth century, probably before AD 930, a page of a "
        "Welsh computus with part of a calendar.[[cite:gneuss-computus]] It is a piece of running Old Welsh prose that "
        "explains a chapter of Bede on the reckoning of time, and Ifor Williams edited it between 1925 and 1927.[[cite:owgueleri]]",
        "## Written in stone at Tywyn",
        "Not all the early Welsh was written on vellum. For many centuries the stone memorials of Wales spoke only in "
        "Latin. The one great exception stands in the church of St Cadfan at Tywyn in Meirionnydd, a stone of perhaps "
        "the early ninth century, which remembers Tengrumui, wife of Adgan, and Cun, wife of Celen, with a poetic phrase "
        "in Old Welsh: tricet nitanam, ‘the grief and loss remain’.[[cite:g29-pcw-inscriptions]]",
        "The Cadfan Stone is a pillar 172 centimetres high, with a cross cut at the top of one face. Its four "
        "inscriptions are among the earliest written Welsh known, and the only early medieval inscriptions in Old Welsh "
        "that are more than names. It has had a hard life. It was first noted standing in the churchyard in 1698, was "
        "used as a gatepost before 1761, and in 1821 was said to be in a gentleman’s grotto nearby; it came back to the "
        "church in two pieces, and after 1914 it was set up where it stands today.[[cite:g29-coflein-302689]]",
        "## Three hundred quiet years",
        "After these first witnesses, the record falls almost silent. For more than three hundred years the "
        "manuscripts offer nothing larger, and Welsh prose survives only in short pieces and glosses. Then, about the "
        "middle of the thirteenth century, books in Welsh ‘crowd in’: more than fifty survive from between about 1250 "
        "and 1350.[[cite:bk3-huws-five]]",
        "The silence does not mean that nothing was written. Old spellings and misread letters in the later books show "
        "that older books once existed, and fine Insular script was still being written at Llanbadarn Fawr about 1100. "
        "But Wales had no unbroken run of libraries, unless it was at St Davids, where most of the books seem to have "
        "been lost soon after the Reformation.[[cite:bk3-huws-five]]",
        "The thread back to Teilo was never quite broken. When the Book of Llandaf was gathered in the 1120s and early 1130s, it kept the "
        "bounds of the church’s lands ‘written in the ancient British tongue’, and beside the Life of Teilo it holds a "
        "statement of his privileges in Welsh, Braint Teilo.[[cite:g07-evans-llandav,g83-guy-braint]] Three centuries "
        "after a scribe at Llandeilo Fawr wrote of a quarrel over land, Teilo’s church was still setting down its rights "
        "in Welsh.",
    ],
    cy=[
        "## Y cerddi cyntaf a nodiadau’r ysgolheigion",
        "Daeth y rhyddiaith yn gyntaf, ac nid oedd y farddoniaeth ymhell ar ei hôl. Ychwanegwyd dwy gyfres o englynion, "
        "y farddoniaeth Gymraeg hynaf i oroesi mewn llawysgrif, at gopi o’r bardd Lladin Juvencus, sydd yng Nghaergrawnt "
        "heddiw, ar ddiwedd y nawfed ganrif neu ddechrau’r ddegfed.[[cite:bk3-huws-five]] Syr Ifor Williams, mab i "
        "chwarelwr o Dregarth, a ddehonglodd ystyr y penillion hynny.[[cite:bk3-ifor-dwb,pm-ifw-dwb]]",
        "Nid Juvencus oedd yr unig lyfr a ddarllenai mynaich Cymru. Mae copïau o Ofydd, o Juvencus ac o Martianus "
        "Capella wedi goroesi â llawer o eiriau wedi’u hesbonio ar ymyl y ddalen mewn Hen Gymraeg o’r nawfed ganrif. "
        "Dangosant, yng ngeiriau J. E. Lloyd, nad oedd astudiaethau’r mynaich wedi’u cyfyngu i’r Ysgrythurau, ond eu bod "
        "yn crwydro dros faes go eang.[[cite:bk3-lloyd-glosses]]",
        "O Gymru hefyd y daw’r Darn Cyfrifiadol, a ysgrifennwyd yn y ddegfed ganrif, cyn 930 OC yn ôl pob tebyg, tudalen o "
        "gyfrifiadur Cymreig â rhan o galendr.[[cite:gneuss-computus]] Darn o ryddiaith Hen Gymraeg ddi-dor ydyw sy’n "
        "esbonio pennod o Beda ar gyfrif amser, a golygodd Ifor Williams ef rhwng 1925 a 1927.[[cite:owgueleri]]",
        "## Wedi’i hysgrifennu mewn carreg yn Nhywyn",
        "Nid ar femrwn yr ysgrifennwyd yr holl Gymraeg gynnar. Am ganrifoedd lawer, Lladin yn unig a siaradai cofebau "
        "carreg Cymru. Saif yr un eithriad mawr yn eglwys Sant Cadfan yn Nhywyn ym Meirionnydd, carreg o ddechrau’r "
        "nawfed ganrif efallai, sy’n cofio Tengrumui, gwraig Adgan, a Cun, gwraig Celen, ag ymadrodd barddol mewn Hen "
        "Gymraeg: tricet nitanam, ‘erys y galar a’r golled’.[[cite:g29-pcw-inscriptions]]",
        "Colofn 172 centimetr o uchder yw Carreg Cadfan, â chroes wedi’i thorri ar frig un wyneb. Mae ei phedwar arysgrif "
        "ymhlith yr ysgrifen Gymraeg gynharaf a wyddys, a’r unig arysgrifau canoloesol cynnar mewn Hen Gymraeg sy’n fwy "
        "nag enwau. Cafodd fywyd caled. Fe’i nodwyd gyntaf yn sefyll yn y fynwent yn 1698, fe’i defnyddiwyd yn bost giât "
        "cyn 1761, ac yn 1821 dywedid ei bod mewn groto gŵr bonheddig gerllaw; daeth yn ôl i’r eglwys yn ddau ddarn, ac ar "
        "ôl 1914 fe’i gosodwyd lle saif heddiw.[[cite:g29-coflein-302689]]",
        "## Tri chan mlynedd tawel",
        "Ar ôl y tystion cyntaf hyn, mae’r cofnod yn tawelu bron yn llwyr. Am dros dri chan mlynedd nid yw’r llawysgrifau "
        "yn cynnig dim mwy sylweddol, a dim ond mewn darnau byr a glosau y goroesa rhyddiaith Gymraeg. Yna, tua chanol y "
        "drydedd ganrif ar ddeg, mae llyfrau Cymraeg yn heidio i mewn: mae dros hanner cant wedi goroesi o rhwng tua "
        "1250 a 1350.[[cite:bk3-huws-five]]",
        "Nid yw’r tawelwch yn golygu nad ysgrifennwyd dim. Dengys hen sillafiadau a llythrennau a gamddarllenwyd yn y "
        "llyfrau diweddarach fod llyfrau hŷn wedi bod unwaith, ac yr oedd llawysgrifen Ynysol gain yn dal i gael ei "
        "hysgrifennu yn Llanbadarn Fawr tua 1100. Ond nid oedd gan Gymru gyfres ddi-dor o lyfrgelloedd, oni bai yn "
        "Nhyddewi, lle collwyd y rhan fwyaf o’r llyfrau, mae’n debyg, yn fuan wedi’r Diwygiad Protestannaidd.[[cite:bk3-huws-five]]",
        "Ni thorrwyd yr edau yn ôl at Deilo yn llwyr erioed. Pan gasglwyd Llyfr Llandaf yn y 1120au a dechrau’r 1130au, cadwodd derfynau "
        "tiroedd yr eglwys wedi’u hysgrifennu yn yr hen iaith Frythoneg, ac wrth ochr Buchedd Teilo mae ganddo ddatganiad "
        "o’i freintiau yn Gymraeg, Braint Teilo.[[cite:g07-evans-llandav,g83-guy-braint]] Dair canrif ar ôl i ysgrifydd "
        "yn Llandeilo Fawr gofnodi cweryl am dir, yr oedd eglwys Teilo yn dal i osod ei hawliau i lawr yn Gymraeg.",
    ],
)


# ---------------------------------------------------------------- Cadwallon
ADD["event:Cadwallon defeats Northumbria"] = dict(
    en=[
        "## The house of Cadfan",
        "Cadwallon’s pride in his line, and his claim to lead the Britons, came to him from his father. Cadfan ap Iago "
        "was king of Gwynedd before him, and time has spared his tombstone. It long served as the lintel of the south "
        "door of the church of Llangadwaladr in Anglesey, and now stands inside it. It reads ‘Catamanus rex "
        "sapientisimus opinatisimus omnium regum’: King Cadfan, the wisest and most renowned of all kings.[[cite:g29-lloyd-cadfan,g29-nct-llangadwaladr]]",
        "The lettering points clearly to the seventh century, and the stone is dated to about AD 625, the very years "
        "when Cadwallon followed his father as king.[[cite:g29-lloyd-cadfan,in-catamanus]] J. E. Lloyd took its words to "
        "mean that Cadfan claimed a first place among all the rulers of the Cymry.[[cite:g29-lloyd-cadfan]] By the "
        "genealogies Cadwallon’s mother was Tandreg, daughter of Cynan Garwyn, so that the blood of the kings of Powys "
        "ran in him too, and Cadfan is remembered as a giver of land to Saint Beuno.[[cite:g64-wcd-cadfan]]",
        "## The last battle by the Wall",
        "From that proud house Cadwallon went north, and in the north he fell. Bede writes that Oswald came against him "
        "with a small army. Before the battle Oswald set up a wooden cross, held it with his own hands while it was "
        "fixed in the ground, and had his men kneel; with the first light of day they advanced, and Cadwallon was slain "
        "at the place Bede calls Denises-burn.[[cite:bt5-bede-3]]",
        "The ground near the Wall where the cross had stood was given the name Heavenfield. It was held in honour for "
        "centuries, the brothers of Hexham kept a vigil there every year, and a church was built on the spot.[[cite:bt5-bede-3]] "
        "So the year in which a king of the Britons had ruled the Northumbrians ended where it had begun, in the borders "
        "of the north.",
        "## Cadwaladr at Eglwys Ael",
        "The family of Cadwallon went on. His son Cadwaladr, called the Blessed, is thought to have ended his days as a "
        "monk at the royal monastery that the kings of Gwynedd had founded about AD 615 at Eglwys Ael, where his "
        "grandfather lay. When he died his body was brought back there, and the church was renamed Llangadwaladr in his "
        "honour.[[cite:g29-nct-llangadwaladr]]",
        "The church stayed in the hands of the crown until 1920. Its east window, almost the only medieval stained glass "
        "on Anglesey, shows Cadwaladr at its centre.[[cite:g29-nct-llangadwaladr]] There, under one roof, lie the stone of "
        "Cadfan the wise, the memory of his son Cadwallon, who brought Northumbria to its knees, and the glass of "
        "Cadwaladr, the last king of the Britons, whom the poets said would come again.",
    ],
    cy=[
        "## Tŷ Cadfan",
        "Daeth balchder Cadwallon yn ei linach, a’i hawl i arwain y Brythoniaid, iddo oddi wrth ei dad. Cadfan ap Iago "
        "oedd brenin Gwynedd o’i flaen, ac arbedodd amser ei garreg fedd. Bu’n gapan drws deheuol eglwys Llangadwaladr "
        "ym Môn am amser maith, a saif yn awr y tu mewn iddi. Darllena ‘Catamanus rex sapientisimus opinatisimus omnium "
        "regum’: Y Brenin Cadfan, doethaf ac enwocaf o’r holl frenhinoedd.[[cite:g29-lloyd-cadfan,g29-nct-llangadwaladr]]",
        "Mae’r llythrennau’n pwyntio’n eglur at y seithfed ganrif, ac mae’r garreg wedi’i dyddio i tua 625 OC, yr union "
        "flynyddoedd pan ddilynodd Cadwallon ei dad yn frenin.[[cite:g29-lloyd-cadfan,in-catamanus]] Deallodd J. E. Lloyd "
        "ei geiriau i olygu bod Cadfan yn hawlio’r lle blaenaf ymhlith holl reolwyr y Cymry.[[cite:g29-lloyd-cadfan]] Yn ôl "
        "yr achau mam Cadwallon oedd Tandreg ferch Cynan Garwyn, fel bod gwaed brenhinoedd Powys ynddo yntau, a chofir "
        "Cadfan fel un a roddodd dir i Sant Beuno.[[cite:g64-wcd-cadfan]]",
        "## Y frwydr olaf wrth y Mur",
        "O’r tŷ balch hwnnw aeth Cadwallon i’r gogledd, ac yn y gogledd y syrthiodd. Dywed Beda i Oswallt ddod yn ei "
        "erbyn â byddin fechan. Cyn y frwydr cododd Oswallt groes bren, a’i dal â’i ddwylo ei hun tra gosodid hi yn y "
        "ddaear, a pheri i’w wŷr benlinio; gyda’r golau cyntaf aethant ymlaen, a lladdwyd Cadwallon yn y lle a eilw Beda "
        "yn Denises-burn.[[cite:bt5-bede-3]]",
        "Rhoddwyd yr enw Heavenfield i’r tir ger y Mur lle safasai’r groes. Fe’i parchwyd am ganrifoedd, cadwai brodyr "
        "Hexham wylnos yno bob blwyddyn, a chodwyd eglwys ar y fan.[[cite:bt5-bede-3]] Felly daeth y flwyddyn y bu brenin "
        "y Brythoniaid yn rheoli’r Northumbriaid i ben lle y dechreuodd, ar oror y gogledd.",
        "## Cadwaladr yn Eglwys Ael",
        "Aeth teulu Cadwallon yn ei flaen. Credir i’w fab Cadwaladr, a elwid y Bendigaid, orffen ei ddyddiau yn fynach yn "
        "y fynachlog frenhinol a sefydlodd brenhinoedd Gwynedd tua 615 OC yn Eglwys Ael, lle gorweddai ei daid. Pan fu "
        "farw dygwyd ei gorff yn ôl yno, ac ailenwyd yr eglwys yn Llangadwaladr er anrhydedd iddo.[[cite:g29-nct-llangadwaladr]]",
        "Arhosodd yr eglwys yn nwylo’r goron hyd 1920. Mae ei ffenestr ddwyreiniol, bron yr unig wydr lliw canoloesol ym "
        "Môn, yn dangos Cadwaladr yn ei chanol.[[cite:g29-nct-llangadwaladr]] Yno, dan yr un to, y mae carreg Cadfan ddoeth, "
        "cof am ei fab Cadwallon, a ddaeth â Northumbria ar ei gliniau, a gwydr Cadwaladr, brenin olaf y Brythoniaid, y "
        "dywedai’r beirdd y deuai eto.",
    ],
)


# ---------------------------------------------------------------- Tryweryn
ADD["event:Tryweryn"] = dict(
    en=[
        "## A village marches to Liverpool",
        "The words on the wall at Llanrhystud remember a fight that the people of the valley began themselves, years "
        "before the water came. In the 1950s Liverpool City Council was looking for more water for its people and its "
        "industries, and its eyes fell on Cwm Tryweryn. On 21 November 1956 all but five of the people of the "
        "community marched through the streets of Liverpool, carrying banners against the plan.[[cite:mx-celyn-nlw2]]",
        "Gwynfor Evans, the President of Plaid Cymru, was there with them, and the photographer Geoff Charles caught him "
        "that day talking with a policeman in the city streets.[[cite:mx-celyn-pc,pm-gwev-dwb]] Back in the valley, Martha "
        "Roberts, the headteacher of Ysgol Capel Celyn, shielded her pupils from their fears, and a little girl, Eurgain "
        "Prysor, was only three when she joined the protest in Liverpool.[[cite:tx-cof-nation]]",
        "## An Act of Parliament",
        "The people of the valley had no say in the end. In 1957 Liverpool brought a special Act of its own before "
        "Parliament, so that it would not need the leave of any authority in Wales. The Bill passed its third reading "
        "on 31 July 1957 by a majority of ninety-six, and it had the royal assent the very next day.[[cite:mx-celyn-nlw2,nlw-tryweryn]]",
        "## Three minutes at the dam",
        "Eight years later, on 21 October 1965, the city came to open its new lake. Liverpool Corporation sent its "
        "people, invitations went to all who had family ties with the valley, and many police stood waiting for "
        "trouble. Hundreds came from every part of Wales, chanting ‘Drown your own valleys’. The wires of the "
        "microphones had been cut, and the ceremony lasted less than three minutes; the Lord Mayor, Alderman David "
        "Cowley, could be heard by hardly anyone.[[cite:g15-dailypost-opening]]",
        "The year after the opening, Gwynfor Evans was elected member of Parliament for Carmarthen.[[cite:pm-gwev-dwb]] "
        "And the story has not stopped. In 2019 the words of the wall at Llanrhystud reached more than thirty places, "
        "from Monmouth to Anglesey, and at the Sain studio at Llandwrog Huw Jones recorded his song Dŵr. The poet Emyr "
        "Oernant called Tryweryn ‘the home of hiraeth’, and as Mari Emlyn wrote, children in Gwent have taken to their "
        "hearts a story that began in Meirionnydd.[[cite:tx-cof-nation]]",
    ],
    cy=[
        "## Pentref yn gorymdeithio i Lerpwl",
        "Mae’r geiriau ar y wal yn Llanrhystud yn cofio brwydr a ddechreuodd pobl y cwm eu hunain, flynyddoedd cyn i’r "
        "dŵr ddod. Yn y 1950au yr oedd Cyngor Dinas Lerpwl yn chwilio am ragor o ddŵr i’w phobl a’i diwydiannau, a "
        "syrthiodd ei llygaid ar Gwm Tryweryn. Ar 21 Tachwedd 1956 gorymdeithiodd pawb ond pump o bobl y gymuned drwy "
        "strydoedd Lerpwl, yn cario baneri yn erbyn y cynllun.[[cite:mx-celyn-nlw2]]",
        "Yr oedd Gwynfor Evans, Llywydd Plaid Cymru, yno gyda hwy, a daliodd y ffotograffydd Geoff Charles ef y diwrnod "
        "hwnnw yn siarad â phlismon yn strydoedd y ddinas.[[cite:mx-celyn-pc,pm-gwev-dwb]] Yn ôl yn y cwm, cysgododd "
        "Martha Roberts, prifathrawes Ysgol Capel Celyn, ei disgyblion rhag eu hofnau, a dim ond tair oed oedd merch fach, "
        "Eurgain Prysor, pan ymunodd â’r brotest yn Lerpwl.[[cite:tx-cof-nation]]",
        "## Deddf Seneddol",
        "Nid oedd gan bobl y cwm lais yn y diwedd. Yn 1957 dug Lerpwl ei Deddf arbennig ei hun gerbron y Senedd, fel na "
        "fyddai angen caniatâd unrhyw awdurdod yng Nghymru. Pasiodd y Mesur ei drydydd darlleniad ar 31 Gorffennaf 1957 "
        "â mwyafrif o naw deg a chwech, a chafodd gydsyniad brenhinol drannoeth.[[cite:mx-celyn-nlw2,nlw-tryweryn]]",
        "## Tri munud wrth yr argae",
        "Wyth mlynedd yn ddiweddarach, ar 21 Hydref 1965, daeth y ddinas i agor ei llyn newydd. Anfonodd Corfforaeth "
        "Lerpwl ei phobl, aeth gwahoddiadau i bawb â chysylltiad teuluol â’r cwm, ac yr oedd llawer o heddlu’n disgwyl "
        "helynt. Daeth cannoedd o bob rhan o Gymru, gan lafarganu ‘Drown your own valleys’. Yr oedd gwifrau’r meicroffonau "
        "wedi’u torri, a pharodd y seremoni lai na thri munud; prin y gallai neb glywed yr Arglwydd Faer, yr Henadur "
        "David Cowley.[[cite:g15-dailypost-opening]]",
        "Y flwyddyn ar ôl yr agoriad, etholwyd Gwynfor Evans yn aelod seneddol dros Gaerfyrddin.[[cite:pm-gwev-dwb]] "
        "Ac nid yw’r hanes wedi dod i ben. Yn 2019 cyrhaeddodd geiriau’r wal yn Llanrhystud dros ddeg ar hugain o "
        "leoedd, o Fynwy i Fôn, ac yn stiwdio Sain yn Llandwrog recordiodd Huw Jones ei gân Dŵr. Galwodd y bardd Emyr "
        "Oernant Dryweryn yn ‘gartref hiraeth’, ac fel yr ysgrifennodd Mari Emlyn, mae plant yng Ngwent wedi cofleidio "
        "stori a ddechreuodd ym Meirionnydd.[[cite:tx-cof-nation]]",
    ],
)


# ---------------------------------------------------------------- The castles become World Heritage
ADD["event:The castles become World Heritage"] = dict(
    en=[
        "## Master James of Savoy",
        "UNESCO named one man above all as the maker of these castles, and his own story reaches far beyond Wales. "
        "James of St George was born about 1235, and before he came to Wales he had spent at least sixteen years as "
        "chief architect to the Counts of Savoy, Peter II and Philip, building castles across their Alpine lands from "
        "the Rhône to Turin. He took his surname from Philip’s palace of St Georges-d’Espéranche, built under his "
        "direction between 1268 and 1274, and he may have worked at Chillon on Lake Geneva.[[cite:ha-tay-caern,ha-tay-james]]",
        "Edward secured his services by arrangement with Count Philip, and by March 1278 he was in Wales. Besides the "
        "four castles of the World Heritage Site he controlled the building of Flint, Rhuddlan, Aberystwyth and Builth, "
        "and under him ‘a veritable army’ of quarriers, masons, smiths, carpenters, plumbers and labourers did the "
        "work.[[cite:ha-tay-caern]] Others from Savoy worked beside him, among them John Francis at Conwy.[[cite:g16-cadw-conwy]]",
        "In July 1290 the king made him constable of Harlech, and for three years he lived there with his wife, Ambrosia, "
        "most likely in the great gatehouse. In 1295 he was given a pension for life and the manor of Mostyn, and by May "
        "1309 he had died.[[cite:ha-tay-james,g05-cadw-harlech]]",
        "## Harlech, a prince’s court",
        "The castle where Master James had made his home was to have a Welsh chapter of its own. Harlech was built "
        "mainly between 1283 and 1289, at a recorded cost of about £9,500, and it is a textbook example of the "
        "concentric castle. In the spring of 1404 Owain Glyndŵr took it, and for five years it was his court and his "
        "capital.[[cite:g05-cadw-harlech]]",
        "Beaumaris, begun in 1295, was the last of the ring: four rings of defence, the moat, the outer curtain, the "
        "outer ward and the inner curtain, set out on a flat site by the sea. Its Llanfaes Gate was never "
        "finished.[[cite:g05-cadw-beaumaris]]",
        "## Four castles, one story",
        "Conwy rose fast, and its castle and town wall were largely complete by 1287. It passed to the town in 1865 and "
        "to the care of the state in 1953.[[cite:g16-cadw-conwy]] So when UNESCO took the four into its list in 1986, it "
        "honoured not only the stone of Master James, but every chapter written on it: the princes’ ground on which "
        "they stand, the Welsh who rose against them, and Owain Glyndŵr, who held his court in one of them.",
    ],
    cy=[
        "## Meistr James o Safwy",
        "Enwodd UNESCO un dyn uwchlaw pawb fel gwneuthurwr y cestyll hyn, ac mae ei hanes ei hun yn ymestyn ymhell y tu "
        "hwnt i Gymru. Ganed James o St George tua 1235, a chyn dod i Gymru treuliasai o leiaf un mlynedd ar bymtheg yn "
        "brif bensaer i Ieirll Safwy, Pedr II a Philip, yn codi cestyll ar draws eu tiroedd Alpaidd o’r Rhône i Turin. "
        "Cymerodd ei gyfenw o balas Philip yn St Georges-d’Espéranche, a godwyd dan ei gyfarwyddyd rhwng 1268 a 1274, ac "
        "efallai iddo weithio yn Chillon ar Lyn Genefa.[[cite:ha-tay-caern,ha-tay-james]]",
        "Sicrhaodd Edward ei wasanaeth drwy drefniant â’r Iarll Philip, ac erbyn Mawrth 1278 yr oedd yng Nghymru. Yn "
        "ogystal â phedwar castell y Safle Treftadaeth y Byd, rheolai’r gwaith o godi’r Fflint, Rhuddlan, Aberystwyth a "
        "Llanfair-ym-Muallt, a dan ei ofal gwnaed y gwaith gan ‘fyddin go iawn’ o chwarelwyr, seiri maen, gofaint, "
        "seiri coed, plymwyr a labrwyr.[[cite:ha-tay-caern]] Gweithiai eraill o Safwy wrth ei ochr, yn eu plith John "
        "Francis yng Nghonwy.[[cite:g16-cadw-conwy]]",
        "Ym mis Gorffennaf 1290 gwnaeth y brenin ef yn gwnstabl Harlech, a bu’n byw yno am dair blynedd gyda’i wraig, "
        "Ambrosia, yn y porthdy mawr yn ôl pob tebyg. Yn 1295 cafodd bensiwn am oes a maenor Mostyn, ac erbyn Mai 1309 yr "
        "oedd wedi marw.[[cite:ha-tay-james,g05-cadw-harlech]]",
        "## Harlech, llys tywysog",
        "Yr oedd y castell lle gwnaethai Meistr James ei gartref i gael pennod Gymreig ei hun. Codwyd Harlech yn bennaf "
        "rhwng 1283 a 1289, am gost a gofnodwyd o tua £9,500, ac mae’n enghraifft berffaith o’r castell consentrig. Yng "
        "ngwanwyn 1404 cipiodd Owain Glyndŵr ef, ac am bum mlynedd bu’n llys ac yn brifddinas iddo.[[cite:g05-cadw-harlech]]",
        "Biwmares, a ddechreuwyd yn 1295, oedd yr olaf o’r cylch: pedwar cylch o amddiffynfeydd, y ffos, y llenfur "
        "allanol, y ward allanol a’r llenfur mewnol, wedi’u gosod ar safle gwastad ger y môr. Ni orffennwyd ei Borth "
        "Llan-faes erioed.[[cite:g05-cadw-beaumaris]]",
        "## Pedwar castell, un hanes",
        "Cododd Conwy yn gyflym, ac yr oedd ei gastell a mur y dref wedi’u cwblhau i raddau helaeth erbyn 1287. Aeth i "
        "ddwylo’r dref yn 1865 ac i ofal y wladwriaeth yn 1953.[[cite:g16-cadw-conwy]] Felly pan gymerodd UNESCO y pedwar "
        "i’w restr yn 1986, anrhydeddodd nid yn unig gerrig Meistr James, ond pob pennod a ysgrifennwyd arnynt: tir y "
        "tywysogion y safant arno, y Cymry a gododd yn eu herbyn, ac Owain Glyndŵr, a gadwodd ei lys yn un ohonynt.",
    ],
)


# ---------------------------------------------------------------- The Book of the Three Birds
ADD["event:The Book of the Three Birds"] = dict(
    en=[
        "## The Eagle, the Dove and the Raven",
        "The classic that bears his name is, in truth, the book this page has already met under another title. The "
        "title page of 1653 reads ‘Dirgelwch i rai iw ddeall ac i eraill iw watwar’, a mystery for some to understand "
        "and for others to mock, ‘that is, Three birds talking, the Eagle, the Dove and the Raven, or a sign to greet "
        "the Welsh’. It was printed in London, and it is dated in the year 1653, ‘before 666 comes’.[[cite:f4b-llwyd-1653]]",
        "The book opens with the Eagle asking the black Raven where she is flying, and whether she is not the bird that "
        "Noah sent out of the ark, who never came back to him. Noah, says the Eagle, has bidden him keep the Raven quiet "
        "and keep the peace among the birds, and as eagles are stronger than ravens, so good is stronger than "
        "evil.[[cite:f4b-llwyd-1653]]",
        "Then the Eagle turns to the Dove. He asks her the mystery of Noah’s Ark, and when the flood, the war, the "
        "troubles and the woe that have lasted so long upon the earth will come to an end. The Dove answers that the "
        "secret of the Ark is shown to some, and speaks of the green leaf and the good news: the waters of the flood "
        "will cease when the everlasting gospel is preached through all the earth.[[cite:f4b-llwyd-1653]]",
        "## A book that would not die",
        "The Welsh kept on reading it long after the Commonwealth was gone. It was printed again in 1714 and again in "
        "1778, both times keeping its first date of 1653.[[cite:f4b-llwyd-reprints]] In 1900 a page-for-page reprint "
        "of the first edition was published in London and Bangor, under the name its author had used, Morgan Llwyd o "
        "Wynedd.[[cite:f4b-llwyd-1653]]",
        "From the school at Wrexham to the burial ground at Rhos-ddu, Morgan Llwyd’s life was short, but his three "
        "birds have gone on talking for more than three and a half centuries, and they still speak to the Welsh in "
        "their own tongue.[[cite:pt-mllwyd-dwb]]",
    ],
    cy=[
        "## Yr Eryr, y Golomen a’r Gigfran",
        "Y clasur sy’n dwyn ei enw yw, mewn gwirionedd, y llyfr y mae’r dudalen hon eisoes wedi’i gyfarfod dan deitl "
        "arall. Mae wynebddalen 1653 yn darllen ‘Dirgelwch i rai iw ddeall ac i eraill iw watwar, sef Tri aderyn yn "
        "ymddiddan, yr Eryr, a’r Golomen, a’r Gigfran. Neu Arwydd i annerch y Cymry’. Fe’i hargraffwyd yn Llundain, ac "
        "mae wedi’i ddyddio yn y flwyddyn 1653, ‘cyn dyfod 666’.[[cite:f4b-llwyd-1653]]",
        "Mae’r llyfr yn agor â’r Eryr yn gofyn i’r Gigfran ddu i ble y mae’n ehedeg, ac onid hi yw’r aderyn a ddanfonodd "
        "Noa allan o’r arch, na ddaeth yn ôl fyth ato. Mae Noa, medd yr Eryr, wedi peri iddo lonyddu’r Gigfran a chadw "
        "heddwch ymysg yr adar, ac fel y mae’r eryrod yn gryfach na’r cigfrain, felly mae’r da yn gryfach na’r drwg.[[cite:f4b-llwyd-1653]]",
        "Yna try’r Eryr at y Golomen. Gofynna iddi beth yw dirgelwch Arch Noa, a pha bryd y daw diwedd ar y diluw, y "
        "rhyfel, y trafferthion a’r gwae a barhaodd cyhyd ar y ddaear. Etyb y Golomen mai cyfrinach i’w dangos i rai yw "
        "Arch Noa, a sonia am y ddeilen werdd a’r newydd da: fe beidia dŵr y diluw pan bregethir yr efengyl dragwyddol "
        "drwy’r holl ddaear.[[cite:f4b-llwyd-1653]]",
        "## Llyfr na fynnai farw",
        "Daliodd y Cymry i’w ddarllen ymhell wedi i’r Werinlywodraeth fynd heibio. Fe’i hargraffwyd eto yn 1714 ac eto "
        "yn 1778, gan gadw ei ddyddiad cyntaf, 1653, y ddau dro.[[cite:f4b-llwyd-reprints]] Yn 1900 cyhoeddwyd adargraffiad "
        "tudalen wrth dudalen o’r argraffiad cyntaf yn Llundain a Bangor, dan yr enw a ddefnyddiodd ei awdur, Morgan "
        "Llwyd o Wynedd.[[cite:f4b-llwyd-1653]]",
        "O’r ysgol yn Wrecsam i’r gladdfa yn Rhos-ddu, byr fu bywyd Morgan Llwyd, ond mae ei dri aderyn wedi dal i "
        "ymddiddan am dros dair canrif a hanner, ac maent yn dal i siarad â’r Cymry yn eu hiaith eu hunain.[[cite:pt-mllwyd-dwb]]",
    ],
)


# ---------------------------------------------------------------- Dinorwig
ADD["place:dinorwig"] = dict(
    en=[
        "## Homes on the mountain",
        "Long before the turbines turned inside Elidir, the mountain was home to the families who worked it. Plots "
        "were leased for quarrymen’s homes along the road to the upper quarry, and the villages of Deiniolen and Clwt y "
        "Bont grew up there, their houses owned by the quarrymen themselves. Men from further away, many perhaps from "
        "Anglesey, lived through the week in barracks, and the Anglesey barracks were in use until 1937.[[cite:g42-llechi-unionrock]]",
        "## The Union Rock",
        "Those homes of their own gave the men the heart to speak for themselves. They met at Penllyn, well away from "
        "the quarry’s land, and in this valley in 1874 the North Wales Quarrymen’s Union was founded, one of the first "
        "trade unions in Wales. The spot is now called Craig yr Undeb, the Union Rock, and at the union’s gatherings the "
        "men sang the hymn ‘Yn wyneb pob caledi’.[[cite:g42-llechi-unionrock]]",
        "The wealth of the quarry raised the great house of the Faenol, whose estate grew enormously on the slate of "
        "Dinorwig. Much of it was sold in 1967 and the rest after 1980, around the years when the quarry fell silent.[[cite:t5-coflein-vaynol]] "
        "But the galleries, the villages and the rock where the union was born still stand on Elidir, and they are the "
        "heart of the World Heritage Site today.",
    ],
    cy=[
        "## Cartrefi ar y mynydd",
        "Ymhell cyn i’r tyrbinau droi y tu mewn i Elidir, yr oedd y mynydd yn gartref i’r teuluoedd a’i gweithiai. "
        "Prydleswyd lleiniau ar gyfer tai chwarelwyr ar hyd y ffordd i’r chwarel uchaf, a thyfodd pentrefi Deiniolen a "
        "Chlwt-y-bont yno, a’r chwarelwyr eu hunain biau eu tai. Byddai dynion o bellach, llawer o Fôn efallai, yn byw "
        "drwy’r wythnos mewn barics, a bu barics Môn yn cael eu defnyddio hyd 1937.[[cite:g42-llechi-unionrock]]",
        "## Craig yr Undeb",
        "Rhoddodd y cartrefi hynny o’u heiddo eu hunain galon i’r dynion siarad drostynt eu hunain. Cyfarfyddent ym "
        "Mhenllyn, ymhell o dir y chwarel, ac yn y dyffryn hwn yn 1874 sefydlwyd Undeb Chwarelwyr Gogledd Cymru, un o’r "
        "undebau llafur cyntaf yng Nghymru. Gelwir y fan heddiw yn Graig yr Undeb, ac yng nghyfarfodydd yr undeb canai’r "
        "dynion yr emyn ‘Yn wyneb pob caledi’.[[cite:g42-llechi-unionrock]]",
        "Cododd cyfoeth y chwarel blasty mawr y Faenol, a dyfodd ei stad yn aruthrol ar lechi Dinorwig. Gwerthwyd llawer "
        "ohoni yn 1967 a’r gweddill wedi 1980, tua’r blynyddoedd pan dawelodd y chwarel.[[cite:t5-coflein-vaynol]] Ond mae’r "
        "ponciau, y pentrefi a’r graig lle ganed yr undeb yn dal i sefyll ar Elidir, a hwy yw calon y Safle Treftadaeth y "
        "Byd heddiw.",
    ],
)


# ---------------------------------------------------------------- Montgomery
ADD["town:town-montgomery"] = dict(
    en=[
        "## Rhyd Chwima, the ford of Montgomery",
        "Below the church and the castle, down in the meadows of the Severn, lies the place that made Montgomery famous "
        "to the Welsh: Rhyd Chwima, the ford of Montgomery, which J. E. Lloyd called the ford ‘which witnessed so many "
        "compacts’. Here on 25 June 1259 a truce was agreed with Llywelyn ap Gruffudd, and on 22 August 1260 his envoys, "
        "the bishop of Bangor and the abbot of Aberconwy, met the king’s men at the ford and renewed it for two "
        "years.[[cite:mg-lloyd-1259]]",
        "The greatest day at the ford came in 1267. On 25 September Henry III and the papal legate Ottobon, at "
        "Shrewsbury, agreed terms that met Llywelyn’s wishes, and on the 29th the prince of Wales did homage at Rhyd "
        "Chwima. The crown recognised his title as prince of Wales for himself and his heirs, with lordship over the "
        "other Welsh lords. The Four Cantrefs between the Conwy and the Dee were his, with Kerry, Cydewain, Builth, "
        "Gwerthrynion and Brycheiniog, and he was to pay 25,000 marks by yearly instalments.[[cite:g05-lloyd-1267,f3c-lloyd-montgomery]]",
        "‘Since the coming of the Normans,’ Lloyd wrote, ‘no Welsh prince had attained to such a height of authority and "
        "landed influence.’ The legate himself rejoiced at the peace between the king and this ‘great and puissant "
        "member of the English realm’.[[cite:g07-lloyd-montgomery,mg-lloyd-1267b]]",
        "## A challenge across the valley",
        "The prince did not forget Montgomery. In 1273 he began a castle of his own at Dolforwyn, a few miles away, ‘on "
        "a rock which frowns above the Severn’, in Lloyd’s words ‘a challenge flung out to the royal walls of "
        "Montgomery’. When he was ordered to stop building, Llywelyn answered that he did not need the king’s leave to "
        "build on his own land.[[cite:b3g-lloyd-1273,g02-cadw-dolforwyn]]",
        "In the war of 1277 Roger Mortimer took Dolforwyn after a siege of two weeks.[[cite:g02-cadw-dolforwyn]] But its "
        "ruins still stand on their hill above the Severn, a prince’s answer to the royal castle across the valley.",
        "## The key of Wales",
        "Nearly four centuries later the castle above the town was fought over once more. In September 1644 Lord Herbert "
        "and his daughter Beatrice were the only members of the family there. In the small hours of 5 September he "
        "agreed terms with Sir Thomas Myddelton of Chirk, by which his person, his goods and his books were to be safe, "
        "and no one was to enter his library or his study. A servant of his told Parliament that the castle was ‘of "
        "very great consequence and the key of Wales’.[[cite:mg-lee-1644]]",
        "The king’s men came at once to take it back. On 18 September 1644 a Parliament army of about 3,000 men came to "
        "its relief and fought some four thousand Royalists below the walls, at push of pike, for about an hour. When "
        "it was over, about 500 lay dead and some 1,500 had been taken prisoner, and in the words of John Roland "
        "Phillips, ‘the power of the Royalists in North Wales was destroyed’.[[cite:bt4-phillips1,bt4-phillips2]]",
        "Lord Herbert did not forget the castle either. When he died in 1648 his will left a pension for two soldiers "
        "wounded in war to stand with halberds ‘at the gate of my castle of Montgomery’, and his Latin and Greek books "
        "to Jesus College, Oxford, ‘for the inception of a library there’.[[cite:mg-lee-1644]]",
        "## A county named from a town",
        "From the little town below the castle came the name of a whole county. Baldwin de Boulers, who held the first "
        "castle, gave his name, Maldwyn in Welsh, to the town and to the county that came into being in 1535, the only "
        "county in the United Kingdom with a Norman name.[[cite:mg-powys-hendomen]] Today the crag that guarded Rhyd "
        "Chwima looks down on a quiet Georgian town, and its towers stand open to all, free of charge.[[cite:mg-cadw-visit]] "
        "Few places so small have seen so much of the story of Wales, and none can say what Montgomery can: that here a "
        "king of England named a prince of Wales.",
    ],
    cy=[
        "## Rhyd Chwima, rhyd Trefaldwyn",
        "Islaw’r eglwys a’r castell, i lawr yn nolydd Hafren, y mae’r lle a wnaeth Drefaldwyn yn enwog i’r Cymry: Rhyd "
        "Chwima, rhyd Trefaldwyn, a alwodd J. E. Lloyd yn rhyd a welodd gynifer o gytundebau. Yma ar 25 Mehefin 1259 "
        "cytunwyd ar gadoediad â Llywelyn ap Gruffudd, ac ar 22 Awst 1260 cyfarfu ei gennad, esgob Bangor ac abad "
        "Aberconwy, â gwŷr y brenin wrth y rhyd a’i adnewyddu am ddwy flynedd.[[cite:mg-lloyd-1259]]",
        "Daeth y diwrnod mwyaf wrth y rhyd yn 1267. Ar 25 Medi cytunodd Harri III a llysgennad y Pab, Ottobon, yn "
        "Amwythig, ar delerau a gyfarfu â dymuniadau Llywelyn, ac ar y 29ain gwnaeth tywysog Cymru wrogaeth yn Rhyd "
        "Chwima. Cydnabu’r goron ei deitl yn dywysog Cymru iddo ef a’i etifeddion, ag arglwyddiaeth dros arglwyddi eraill "
        "Cymru. Ef biau’r Pedwar Cantref rhwng Conwy a Dyfrdwy, gyda Cheri, Cydewain, Buellt, Gwerthrynion a Brycheiniog, "
        "ac yr oedd i dalu 25,000 o farciau fesul rhandaliad blynyddol.[[cite:g05-lloyd-1267,f3c-lloyd-montgomery]]",
        "‘Er dyfodiad y Normaniaid,’ ysgrifennodd Lloyd, ‘nid oedd yr un tywysog Cymreig wedi cyrraedd y fath uchder o "
        "awdurdod a dylanwad tiriogaethol.’ Llawenhaodd y llysgennad ei hun at yr heddwch rhwng y brenin a’r aelod mawr "
        "a nerthol hwn o’r deyrnas.[[cite:g07-lloyd-montgomery,mg-lloyd-1267b]]",
        "## Her ar draws y dyffryn",
        "Nid anghofiodd y tywysog Drefaldwyn. Yn 1273 dechreuodd gastell ei hun yn Nolforwyn, ychydig filltiroedd i "
        "ffwrdd, ar graig sy’n gwgu uwchben Hafren, yng ngeiriau Lloyd her a daflwyd at furiau brenhinol Trefaldwyn. Pan "
        "orchmynnwyd iddo roi’r gorau i adeiladu, atebodd Llywelyn nad oedd arno angen caniatâd y brenin i adeiladu ar ei "
        "dir ei hun.[[cite:b3g-lloyd-1273,g02-cadw-dolforwyn]]",
        "Yn rhyfel 1277 cipiodd Roger Mortimer Ddolforwyn ar ôl gwarchae o bythefnos.[[cite:g02-cadw-dolforwyn]] Ond mae "
        "ei adfeilion yn dal i sefyll ar eu bryn uwchben Hafren, ateb tywysog i’r castell brenhinol ar draws y dyffryn.",
        "## Allwedd Cymru",
        "Bron bedair canrif yn ddiweddarach ymladdwyd am y castell uwchben y dref unwaith eto. Ym mis Medi 1644 yr "
        "Arglwydd Herbert a’i ferch Beatrice oedd yr unig aelodau o’r teulu yno. Yn oriau mân 5 Medi cytunodd ar delerau "
        "â Syr Thomas Myddelton o’r Waun, a’i berson, ei eiddo a’i lyfrau i fod yn ddiogel, a neb i fynd i mewn i’w "
        "lyfrgell na’i stydi. Dywedodd un o’i weision wrth y Senedd fod y castell o bwys mawr iawn ac yn allwedd "
        "Cymru.[[cite:mg-lee-1644]]",
        "Daeth gwŷr y brenin ar unwaith i’w adennill. Ar 18 Medi 1644 daeth byddin y Senedd o tua 3,000 o wŷr i’w "
        "achub, ac ymladd tua phedair mil o Frenhinwyr islaw’r muriau, wyneb yn wyneb â’r picellau, am tua awr. Pan "
        "ddaeth i ben, yr oedd tua 500 yn farw a rhyw 1,500 wedi’u cymryd yn garcharorion, ac yng ngeiriau John Roland "
        "Phillips, dinistriwyd grym y Brenhinwyr yng Ngogledd Cymru.[[cite:bt4-phillips1,bt4-phillips2]]",
        "Nid anghofiodd yr Arglwydd Herbert y castell chwaith. Pan fu farw yn 1648 gadawodd yn ei ewyllys bensiwn i ddau "
        "filwr a glwyfwyd mewn rhyfel i sefyll â halbardau wrth borth ei gastell yn Nhrefaldwyn, a’i lyfrau Lladin a "
        "Groeg i Goleg Iesu, Rhydychen, i ddechrau llyfrgell yno.[[cite:mg-lee-1644]]",
        "## Sir a enwyd ar ôl tref",
        "O’r dref fach islaw’r castell y daeth enw sir gyfan. Rhoddodd Baldwin de Boulers, a ddaliai’r castell cyntaf, ei "
        "enw, Maldwyn yn Gymraeg, i’r dref ac i’r sir a ddaeth i fod yn 1535, yr unig sir yn y Deyrnas Unedig ag enw "
        "Normanaidd.[[cite:mg-powys-hendomen]] Heddiw mae’r graig a warchodai Ryd Chwima yn edrych i lawr ar dref "
        "Sioraidd dawel, a’i thyrau ar agor i bawb, yn rhad ac am ddim.[[cite:mg-cadw-visit]] Ychydig o leoedd mor fach a "
        "welodd gymaint o hanes Cymru, ac ni all yr un ddweud yr hyn a all Trefaldwyn: mai yma yr enwodd brenin Lloegr "
        "dywysog Cymru.",
    ],
)
