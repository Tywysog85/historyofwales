"""Five-minute top-ups, batch b12a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online")
_LS = ("Lewis, 1849", "Lewis, 1849")

# ---------------------------------------------------------------- sources
_c("f12a-lewis-machynlleth", _LS, "Machynlleth (Machynllaeth), in A Topographical Dictionary of Wales", _LEWIS,
   ("A market town and borough of 2,482 people in 1841, 1,636 of them in the township; flannels made with more than "
    "forty carding engines and seven fulling mills, the weaving done in the workers’ homes, and about 200 pieces of "
    "some 150 yards each sent to Newtown market every other Thursday; the Dyfi navigable to Derwenlas, two miles off, "
    "with yearly exports of 500 tons of bark, 40,000 feet of oak timber, 150,000 yards of oak poles for collieries, "
    "100 tons of lead ore and 1,500 tons of slate, and imports of corn, coal, culm, limestone and hides; market on "
    "Wednesday and eight fairs a year; Charles I had a bed prepared for him in a house called ‘the Garrison’; a "
    "contributory borough for the Montgomery seat from the reign of Henry VIII, shut out in 1728 and restored in "
    "1832; a town hall of 1783 built by Sir W. W. Wynn; St Peter’s church rebuilt in 1827 except the tower, with "
    "873 sittings; chapels of four denominations; National schools founded in 1829 by John Jones, a native of the "
    "town living in London, with £1,000, and ten Sunday schools kept by the dissenters.",
    "Tref farchnad a bwrdeistref o 2,482 o bobl yn 1841, 1,636 ohonynt yn y dreflan; gwneid gwlanen gyda mwy na "
    "deugain injan gardio a saith pandy, y gwehyddu yng nghartrefi’r gweithwyr, ac anfonid tua 200 o ddarnau o ryw "
    "150 llath yr un i farchnad y Drenewydd bob yn ail ddydd Iau; Dyfi yn fordwyol hyd Dderwen-las, ddwy filltir i "
    "ffwrdd, gydag allforion blynyddol o 500 tunnell o risgl, 40,000 troedfedd o goed derw, 150,000 llath o bolion "
    "derw i’r glofeydd, 100 tunnell o fwyn plwm a 1,500 tunnell o lechi, a mewnforion o ŷd, glo, cwlm, calchfaen a "
    "chrwyn; marchnad ar ddydd Mercher ac wyth ffair y flwyddyn; paratowyd gwely i Siarl I mewn tŷ o’r enw ‘the "
    "Garrison’; bwrdeistref gyfrannol i sedd Trefaldwyn o deyrnasiad Harri VIII, a’i chau allan yn 1728 a’i "
    "hadfer yn 1832; neuadd y dref o 1783 a godwyd gan Syr W. W. Wynn; eglwys Pedr wedi’i hailgodi yn 1827 ac "
    "eithrio’r tŵr, gyda 873 o seddau; capeli pedwar enwad; ysgolion Cenedlaethol a sefydlwyd yn 1829 gan John "
    "Jones, brodor o’r dref a oedd yn byw yn Llundain, gyda £1,000, a deg ysgol Sul gan yr anghydffurfwyr."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp179-186")

_c("f12a-lewis-llangranog", _LS, "Llangranog (Llan-Garanog), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 884 people in 1841 on the shore of Cardigan Bay, named from its church of St Caranog; the village "
    "lies in a deep dingle opening to the sea, and a few summer visitors come for the bathing, with fine views from the higher ground; above it stands "
    "Pigeonsford, once the seat of the Parry family; a considerable herring fishery, and a trade in limestone and "
    "culm, the limestone burnt into lime on the shore, employing eight to ten small vessels and twenty to thirty "
    "men, sheltered in a small creek below the village; a fair on 27 May; the church a plain building without tower "
    "or spire, its nave and chancel parted by a pointed arch, with a square font on a round pillar; chapels of the "
    "Baptists and Independents; the living annexed to Llandysilio-Gogo, with a small but elegant vicarage built on the glebe; a new schoolroom helped by a grant of £52, and three Sunday schools; the rock called "
    "Eisteddfa Cranwg, which some writers take to have been a meeting place of the bards; and on a hilltop near by a "
    "great tumulus shaped like an upturned pan, called Pen Moel Badell.",
    "Plwyf o 884 o bobl yn 1841 ar lan Bae Ceredigion, wedi’i enwi ar ôl ei eglwys i Sant Caranog; mae’r pentref "
    "mewn cwm dwfn sy’n agor i’r môr, a daw ambell ymwelydd yn yr haf i ymdrochi, a cheir golygfeydd hardd o’r tir uwch; uwch ei ben saif Pigeonsford, "
    "cartref teulu Parry gynt; pysgodfa benwaig sylweddol, a masnach mewn calchfaen a chwlm, a’r calchfaen yn cael "
    "ei losgi’n galch ar y traeth, yn cyflogi wyth i ddeg o longau bach ac ugain i ddeg ar hugain o ddynion, a "
    "gysgodai mewn cilfach fach islaw’r pentref; ffair ar 27 Mai; yr eglwys yn adeilad plaen heb dŵr na meindwr, ei "
    "chorff a’i changell wedi’u gwahanu gan fwa pigfain, gyda bedyddfaen sgwâr ar biler crwn; capeli’r Bedyddwyr "
    "a’r Annibynwyr; y fywoliaeth ynghlwm wrth Landysiliogogo, gyda ficerdy bach ond cain ar y llan-dir; ystafell ysgol newydd gyda chymorth grant o £52, a thair ysgol Sul; y graig a elwir Eisteddfa "
    "Cranwg, y tybia rhai awduron mai man cyfarfod y beirdd ydoedd; ac ar ben bryn gerllaw dwmpath mawr ar lun "
    "padell wyneb i waered, a elwir Pen Moel Badell."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp47-55")

_c("f12a-lewis-bosherston", _LS, "Bosherston, in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 225 people in 1841 on the shore of the Bristol Channel, whose rocks the sea has worn into deep "
    "caverns; Bosherston Meer, running about a quarter of a mile from the sea, opens as a small cleft and widens into "
    "a great unexplored cavern, from which loud noises are heard before a storm and columns of spray are thrown up in "
    "a tempest; the Stack Rocks are thronged with sea-birds in summer; the church of St Michael, patron Earl "
    "Cawdor; the hermitage of St Gawen lies in a fissure half-way down the cliff, with a flight of steps cut in the "
    "rock to a chapel about twenty feet by twelve with an altar of a coarse stone slab, and a door to a small cell "
    "cut in the rock in the shape of a human body, said to have been his retreat; below it is his well; Gawen, who "
    "gives his name to St Gawen’s Head, is said to have been a nephew of King Arthur and one of the knights of his "
    "Round Table.",
    "Plwyf o 225 o bobl yn 1841 ar lan Môr Hafren, y mae’r môr wedi treulio ei greigiau yn ogofâu dwfn; mae "
    "Bosherston Meer, sy’n rhedeg tua chwarter milltir o’r môr, yn agor fel hollt fach ac yn lledu’n ogof fawr nas "
    "archwiliwyd, a chlywir sŵn mawr ohoni cyn storm a theflir colofnau o ewyn ohoni mewn tymestl; mae Creigiau’r "
    "Stac yn llawn adar y môr yn yr haf; eglwys Sant Mihangel, a’r Iarll Cawdor yn noddwr; mae meudwyfa Sant Gawen "
    "mewn hollt hanner ffordd i lawr y clogwyn, gyda grisiau wedi’u torri yn y graig at gapel tua ugain troedfedd "
    "wrth ddeuddeg ag allor o lechfaen garw, a drws i gell fach wedi’i thorri yn y graig ar lun corff dyn, y dywedir "
    "mai ei encilfa ef ydoedd; islaw mae ei ffynnon; dywedir bod Gawen, sy’n rhoi ei enw i Benrhyn Sant Gawen, yn nai "
    "i’r Brenin Arthur ac yn un o farchogion ei Ford Gron."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp92-125")

_c("f12a-lbs-govan2", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. III, pp. 143–145: S. Govan, Abbot, Confessor",
   ("S. Baring-Gould and John Fisher, The Lives of the British Saints, Honourable Society of Cymmrodorion, 1907–1913",
    "S. Baring-Gould a John Fisher, The Lives of the British Saints, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1913"),
   ("Govan is taken to be Gobhan, disciple of S. Ailbe (Ailfyw or Elfyw in Welsh); the name means ‘a smith’, whence "
    "Gobannium (Abergavenny); Gobhan was sent to Rome with two of Ailbe’s disciples to learn the order of the Mass, "
    "and on his return became abbot of Dairinis in Wexford; his day is 26 March in the martyrologies of O’Gorman and "
    "Donegal, and he is possibly the S. Gavan of Plouguerneau in Brittany. In his chapel is a ‘wishing place’, a "
    "fissure just large enough for one person, where whoever wishes with confidence in the saint’s merits, turning "
    "round each time, will have his desire; healing was also sought from a deposit of red clay in an angle of the "
    "cliff, and lame and blind pilgrims were carried down the steps, anointed with a poultice of the moist clay and "
    "left for several hours in the summer sun.",
    "Credir mai Gobhan yw Gofan, disgybl Sant Ailbe (Ailfyw neu Elfyw yn Gymraeg); mae’r enw’n golygu ‘gof’, ac oddi "
    "wrtho y daw Gobannium (y Fenni); anfonwyd Gobhan i Rufain gyda dau o ddisgyblion Ailbe i ddysgu trefn yr "
    "Offeren, ac wedi dychwelyd daeth yn abad Dairinis yn Wexford; ei ddydd yw 26 Mawrth ym merthyrolegau O’Gorman a "
    "Donegal, ac efallai mai ef yw Sant Gavan Plouguerneau yn Llydaw. Yn ei gapel mae ‘lle dymuno’, hollt prin yn "
    "ddigon mawr i un person, lle caiff pwy bynnag a ddymuna gan ymddiried yn rhinweddau’r sant, gan droi bob tro, ei "
    "ddymuniad; ceisid iachâd hefyd o haen o glai coch mewn congl o’r clogwyn, a chludid pererinion cloff a dall i "
    "lawr y grisiau, eu heneinio â phowltis o’r clai llaith a’u gadael am oriau yn haul yr haf."),
   "https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt")

_c("f12a-bard-1909", ("Gwyneddon Davies, 1909", "Gwyneddon Davies, 1909"),
   "The Visions of the Sleeping Bard, being Ellis Wynne’s ‘Gweledigaetheu y Bardd Cwsc’: introduction and summary",
   ("Translated by Robert Gwyneddon Davies, Welsh Publishing Company, Caernarfon, 1909 (Internet Archive)",
    "Cyfieithiad Robert Gwyneddon Davies, Welsh Publishing Company, Caernarfon, 1909 (Internet Archive)"),
   ("The book was first printed in London in 1703, a small volume of some 150 pages; a second edition came about 1742 "
    "at Shrewsbury, six more in the next thirty years and at least fifteen in the nineteenth century; the author’s "
    "name first appears in the Merthyr Tydfil edition of 1806; George Borrow’s English version appeared in 1860. In "
    "the Vision of the World the Bard falls asleep on a mountain, is carried off past Castle Delusive, and is rescued "
    "by an Angel, who shows him the City of Destruction, made of three streets named after the daughters of Belial, "
    "Pride, Lucre and Pleasure, and on higher ground the City of Emmanuel; in the Vision of Death, on a cold winter’s "
    "night, Sleep and Nightmare bring him to the court of Death, where Merlin and Taliesin meet him and the King of "
    "Terrors sits with Fate and Time on either hand; in the Vision of Hell, begun on the banks of the Severn one April "
    "morning, Lucifer calls a parliament of his princes. The summary calls the Visions a very faithful picture of "
    "Welsh life, manners and ways of thought in the seventeenth century.",
    "Argraffwyd y llyfr gyntaf yn Llundain yn 1703, cyfrol fach o ryw 150 tudalen; daeth ail argraffiad tua 1742 yn "
    "Amwythig, chwech arall yn y deng mlynedd ar hugain nesaf ac o leiaf bymtheg yn y bedwaredd ganrif ar bymtheg; "
    "mae enw’r awdur yn ymddangos gyntaf yn argraffiad Merthyr Tudful 1806; daeth fersiwn Saesneg George Borrow yn "
    "1860. Yng Ngweledigaeth Cwrs y Byd mae’r Bardd yn cysgu ar fynydd, yn cael ei gipio heibio i’r Castell Hudol, "
    "ac yn cael ei achub gan Angel, sy’n dangos iddo Ddinas Ddihenydd, o dair stryd wedi’u henwi ar ôl merched "
    "Belial, Balchder, Elw a Phleser, ac ar dir uwch Ddinas Emanuel; yng Ngweledigaeth Angau, ar noson oer o aeaf, "
    "daw Cwsg a Hunllef ag ef i lys Angau, lle mae Myrddin a Thaliesin yn ei gyfarfod a Brenin y Dychryniadau’n "
    "eistedd â Thynged ac Amser o boptu iddo; yng Ngweledigaeth Uffern, a ddechreuir ar lan Hafren un bore o Ebrill, "
    "mae Lusiffer yn galw senedd o’i dywysogion. Mae’r crynodeb yn galw’r Gweledigaethau yn ddarlun ffyddlon iawn o "
    "fywyd, moesau a ffyrdd o feddwl y Cymry yn yr ail ganrif ar bymtheg."),
   "https://archive.org/details/visionsofsleepin00wynniala")

_c("f12a-lewis-llandudno", _LS, "Llandudno (Llan-Dudno), in A Topographical Dictionary of Wales", _LEWIS,
   ("On the craggy north side of the Great Orme gulls, razorbills, guillemots, cormorants, herons and sometimes the "
    "peregrine breed, each at its own level, the gulls lowest and the herons highest, with a few puffins; razorbill "
    "eggs, a delicacy, sold at about two shillings a dozen, give a living to several families in the season; the "
    "summit called Dinas is walled with loose stones and holds the foundations of many round buildings twelve to "
    "thirty feet across, with the rocking stone Cryd Tudno and the narrow ‘Needle’s Eye’ beside it; on the northern "
    "point are the ruins of a large square building of dry walling, once the abode of monks who had a chapel there; "
    "a signal staff on the highest point is a post in the line of signals between Liverpool and Holyhead, linked to "
    "Llysfaen and Priestholme; the parish is the head of the manor granted by Edward I to the see of Bangor; the old "
    "church had 450 sittings and was built at two periods, part said to be by St Tudno; two blue-stone coffin slabs "
    "carved with crosses were found beneath its floor, probably from the monastery at Gogarth, from which a fine "
    "screen in the church was also said to have come.",
    "Ar ochr greigiog ogleddol y Gogarth mae gwylanod, llursod, gwylogod, mulfrain, crehyrod ac weithiau’r hebog "
    "tramor yn nythu, pob un ar ei lefel ei hun, y gwylanod isaf a’r crehyrod uchaf, gydag ambell bâl; mae wyau’r "
    "llurs, danteithfwyd, a werthir am tua dau swllt y dwsin, yn rhoi bywoliaeth i sawl teulu yn y tymor; mae mur o "
    "gerrig rhydd o gwmpas y copa a elwir Dinas, a sylfeini llawer o adeiladau crwn deuddeg i ddeg troedfedd ar "
    "hugain ar draws ynddo, gyda’r maen siglo Cryd Tudno a ‘Llygad y Nodwydd’ cul wrth ei ymyl; ar y trwyn gogleddol "
    "mae adfeilion adeilad mawr sgwâr o furiau sych, cartref mynaich gynt a chanddynt gapel yno; mae polyn signal ar y "
    "man uchaf yn orsaf yn y llinell signalau rhwng Lerpwl a Chaergybi, wedi’i gysylltu â Llysfaen ac Ynys Seiriol; "
    "y plwyf yw pen y faenor a roddodd Edward I i esgobaeth Bangor; roedd 450 o seddau yn yr hen eglwys, a godwyd ar "
    "ddau gyfnod, a dywedid mai Tudno a gododd ran ohoni; cafwyd dau gaead arch o garreg las wedi’u cerfio â chroesau "
    "dan ei llawr, o fynachlog y Gogarth yn ôl pob tebyg, ac o’r un lle y dywedid y daeth croglen hardd yr eglwys."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp536-559")

# ---------------------------------------------------------------- Machynlleth
ADD["town:town-machynlleth"] = dict(
    en=[
        "## The Market Town of the Dyfi",
        "When the old town hall came down, Machynlleth was still what it had been for centuries: a market town at the "
        "head of the Dyfi. In 1849 Samuel Lewis counted 2,482 people (from the census of 1841) in the parish, 1,636 of them in the town itself, "
        "and he praised its wide streets and its neat, well-built houses, set in a ring of mountains with a fine view "
        "down the Vale of Dyfi to the sea.[[cite:f12a-lewis-machynlleth]]",
        "Its living came from wool. Flannel, mostly of the coarser kind, was made here on a large scale. More than "
        "forty carding engines and seven fulling mills worked in and around the town, while the weaving itself was "
        "done by the workers in their own homes. About two hundred pieces of cloth, each some 150 yards long, went "
        "from here to the market at Newtown every other Thursday.[[cite:f12a-lewis-machynlleth]]",
        "The town kept its own market every Wednesday and eight fairs a year for cattle, horses and goods, with a "
        "hiring fair on the Wednesday before Easter. The hills gave lead ore and good slate, and the Dyfi was famous "
        "for its salmon.[[cite:f12a-lewis-machynlleth]]",
        "## Ships at Derwenlas",
        "The river carried the town’s trade. The Dyfi was navigable as far as Derwenlas, two miles away, and small "
        "ships loaded there with the produce of the woods, mines and quarries. In a usual year they took away 500 tons "
        "of bark for the tanners, 40,000 feet of oak timber, 150,000 yards of oak poles for the pit props of the "
        "collieries, 100 tons of lead ore and 1,500 tons of slate.[[cite:f12a-lewis-machynlleth]]",
        "They came back with what the valley could not grow or dig for itself: some 5,000 quarters of rye and wheat, "
        "1,000 tons of coal, 2,000 tons of limestone, 11,000 hides and about £14,000 worth of groceries and shop goods. "
        "So a small town far up a Welsh river was tied by sea to the whole of Britain.[[cite:f12a-lewis-machynlleth]]",
        "## A Borough With a Voice",
        "The town where Owain had gathered his parliament also had a share in sending a member to Westminster. From "
        "the reign of Henry VIII Machynlleth was one of the boroughs that joined with Montgomery, Llanidloes, "
        "Welshpool and Llanfyllin to return one member. In 1728 the House of Commons ruled that Montgomery alone held "
        "the right, but the Reform Act of 1832 named Machynlleth once more among the boroughs, and the county election "
        "for the knight of the shire was held here or at Montgomery in turn.[[cite:f12a-lewis-machynlleth]]",
        "An older town hall and market house, plain and roomy, had been built in 1783 by Sir Watkin Williams Wynn, the "
        "lord of the manor, who held his courts leet here twice a year. A county court for the district was set up in "
        "1847, and the magistrates met in the town every month.[[cite:f12a-lewis-machynlleth]]",
        "## Church, Chapel and School",
        "The parish church of St Peter was rebuilt in 1827, all but its ancient tower, with seats for 873 people; in "
        "the same year the tower was raised a few feet and crowned with battlements and pinnacles. Beside it the "
        "Calvinistic and Wesleyan Methodists, the Independents and the Baptists all had their places of worship, and "
        "the dissenters kept ten Sunday schools.[[cite:f12a-lewis-machynlleth]]",
        "In 1829 John Jones, a son of the town living in London, gave £1,000 to found day and Sunday schools here, and "
        "the people raised the money for buildings round three sides of a square. Lewis also says that Charles I, on "
        "his way to Chester, had a bed made ready for him in a house in the town called ‘the Garrison’, and that the "
        "bed and its furniture were kept with care at Esgair Llyferin in Meirionnydd.[[cite:f12a-lewis-machynlleth]]",
        "So the ancient capital was never only a memory of 1404. It was a working Welsh town of weavers, boatmen, "
        "chapels and fairs, and that busy life is the ground on which Owain’s parliament house still stands.",
    ],
    cy=[
        "## Tref farchnad Dyfi",
        "Pan dynnwyd yr hen neuadd i lawr, roedd Machynlleth o hyd yr hyn a fuasai ers canrifoedd: tref farchnad ym "
        "mhen uchaf Dyfi. Yn 1849 cyfrifodd Samuel Lewis 2,482 o bobl (yn ôl cyfrifiad 1841) yn y plwyf, 1,636 ohonynt yn y dref ei hun, a "
        "chanmolodd ei strydoedd llydan a’i thai taclus, cadarn, mewn cylch o fynyddoedd gyda golygfa hardd i lawr "
        "Dyffryn Dyfi at y môr.[[cite:f12a-lewis-machynlleth]]",
        "O’r gwlân y deuai ei bywoliaeth. Gwneid gwlanen, y rhan fwyaf o’r math brasaf, ar raddfa fawr yma. Gweithiai "
        "mwy na deugain injan gardio a saith pandy yn y dref ac o’i chwmpas, a gwneid y gwehyddu ei hun gan y "
        "gweithwyr yn eu cartrefi. Âi tua dau gant o ddarnau o frethyn, pob un tua 150 llath o hyd, oddi yma i "
        "farchnad y Drenewydd bob yn ail ddydd Iau.[[cite:f12a-lewis-machynlleth]]",
        "Cadwai’r dref ei marchnad ei hun bob dydd Mercher ac wyth ffair y flwyddyn i wartheg, ceffylau a nwyddau, "
        "gyda ffair gyflogi ar y dydd Mercher cyn y Pasg. Rhoddai’r bryniau fwyn plwm a llechi da, ac roedd Dyfi yn "
        "enwog am ei heogiaid.[[cite:f12a-lewis-machynlleth]]",
        "## Llongau yn Nerwen-las",
        "Yr afon a gariai fasnach y dref. Roedd Dyfi yn fordwyol hyd at Dderwen-las, ddwy filltir i ffwrdd, a llwythid "
        "llongau bach yno â chynnyrch y coed, y mwyngloddiau a’r chwareli. Mewn blwyddyn arferol aent â 500 tunnell o "
        "risgl i’r barcerdai, 40,000 troedfedd o goed derw, 150,000 llath o bolion derw i ddal to’r glofeydd, 100 "
        "tunnell o fwyn plwm a 1,500 tunnell o lechi.[[cite:f12a-lewis-machynlleth]]",
        "Deuent yn ôl â’r hyn na allai’r dyffryn ei dyfu na’i gloddio drosto’i hun: tua 5,000 chwarter o ryg a gwenith, "
        "1,000 tunnell o lo, 2,000 tunnell o galchfaen, 11,000 o grwyn a gwerth tua £14,000 o fwydydd a nwyddau siop. "
        "Felly roedd tref fach ymhell i fyny afon yng Nghymru wedi’i chlymu ar y môr wrth Brydain "
        "gyfan.[[cite:f12a-lewis-machynlleth]]",
        "## Bwrdeistref â llais",
        "Roedd gan y dref lle casglodd Owain ei senedd ran hefyd yn anfon aelod i San Steffan. O deyrnasiad Harri VIII "
        "roedd Machynlleth yn un o’r bwrdeistrefi a ymunai â Threfaldwyn, Llanidloes, y Trallwng a Llanfyllin i ethol "
        "un aelod. Yn 1728 dyfarnodd Tŷ’r Cyffredin mai Trefaldwyn yn unig oedd â’r hawl, ond enwodd Deddf Diwygio "
        "1832 Fachynlleth unwaith eto ymhlith y bwrdeistrefi, a chynhelid etholiad y sir i farchog y sir yma neu yn "
        "Nhrefaldwyn bob yn ail.[[cite:f12a-lewis-machynlleth]]",
        "Codwyd neuadd dref a thŷ marchnad hŷn, plaen ac eang, yn 1783 gan Syr Watkin Williams Wynn, arglwydd y "
        "faenor, a gynhaliai ei lysoedd lît yma ddwywaith y flwyddyn. Sefydlwyd llys sirol i’r ardal yn 1847, a "
        "chyfarfyddai’r ynadon yn y dref bob mis.[[cite:f12a-lewis-machynlleth]]",
        "## Eglwys, capel ac ysgol",
        "Ailgodwyd eglwys y plwyf, eglwys Pedr, yn 1827, ac eithrio ei hen dŵr, gyda seddau i 873 o bobl; yn yr un "
        "flwyddyn codwyd y tŵr ychydig droedfeddi a rhoi bylchfuriau a phinaclau ar ei ben. Wrth ei hochr roedd gan y "
        "Methodistiaid Calfinaidd a’r Wesleaid, yr Annibynwyr a’r Bedyddwyr eu haddoldai, a chadwai’r anghydffurfwyr "
        "ddeg ysgol Sul.[[cite:f12a-lewis-machynlleth]]",
        "Yn 1829 rhoddodd John Jones, un o feibion y dref a oedd yn byw yn Llundain, £1,000 i sefydlu ysgolion dyddiol "
        "a Sul yma, a chododd y bobl yr arian i adeiladau ar dair ochr sgwâr. Mae Lewis hefyd yn adrodd i Siarl I, ar "
        "ei ffordd i Gaer, gael gwely wedi’i baratoi iddo mewn tŷ yn y dref o’r enw ‘the Garrison’, a bod y gwely a’i "
        "ddodrefn yn cael eu cadw’n ofalus yn Esgair Llyferin ym Meirionnydd.[[cite:f12a-lewis-machynlleth]]",
        "Felly nid atgof o 1404 yn unig fu’r hen brifddinas erioed. Tref Gymreig weithgar ydoedd, tref gwehyddion, "
        "cychwyr, capeli a ffeiriau, a’r bywyd prysur hwnnw yw’r tir y saif tŷ senedd Owain arno o hyd.",
    ],
)

# ---------------------------------------------------------------- Tudno
ADD["person:tudno"] = dict(
    en=[
        "## The Gogarth in 1849",
        "The goats and the tramway belong to the modern town, but the headland had a busy life long before Llandudno "
        "grew. In 1841 the parish held 1,047 people. Samuel Lewis wrote that the Cymry called the promontory Gogarth "
        "and the English the Great and Little Orme’s Heads, and that the crescent bay between them was one of the "
        "finest on the coast, giving ships safe shelter in heavy gales.[[cite:g23-lewis-llandudno]]",
        "There was even a plan to turn the bay into a harbour of refuge, to be called St George’s Harbour, until the "
        "government chose Holyhead instead. Already a few visitors came to Llandudno for the sea-bathing, the first "
        "sign of the resort that would grow at the foot of Tudno’s headland.[[cite:g23-lewis-llandudno]]",
        "## The Birds of the Cliffs",
        "The north side of the Gogarth is broken into crags and precipices, and in the breeding season they were "
        "crowded with sea-birds: gulls, razorbills, guillemots, cormorants and herons, and sometimes the peregrine "
        "falcon. Each kept to its own level of the rock, the gulls lowest and the herons highest, with a few puffins "
        "scattered among them.[[cite:f12a-lewis-llandudno]]",
        "The cliffs gave the people a harvest of their own. Razorbill eggs were counted a delicacy, and selling them, "
        "usually at two shillings a dozen, kept several families through the season. So the same cliffs where Tudno "
        "made his cell fed the families of his parish more than a thousand years later.[[cite:f12a-lewis-llandudno]]",
        "## Dinas and Tudno’s Cradle",
        "Above the old village rose a steep summit called Dinas, ringed with a rough wall of loose stones. Inside it "
        "were the foundations of many round buildings, from twelve to thirty feet across, set around its western and "
        "southern sides. In the middle stood Cryd Tudno, Tudno’s cradle, and close beside it a narrow gap in the rock "
        "known as the Needle’s Eye.[[cite:f12a-lewis-llandudno]]",
        "On the northern point lay the ruins of a large square building with walls laid without mortar, once the home "
        "of monks who had a chapel there. Near the highest point a signal staff stood in the chain of signal posts "
        "between Liverpool and Holyhead, passing messages east to Llysfaen and west to Ynys Seiriol, so that the "
        "hermit’s headland became a link in the news of ships coming in from the sea.[[cite:f12a-lewis-llandudno]]",
        "## Copper Again, and Tudno’s Old Church",
        "The copper that the Bronze Age miners had dug came back into its own. In 1849 mines near the summit raised "
        "about 3,000 tons of very pure ore a year, and another mine at the foot of the hill on the east side also "
        "gave ore of the best kind. The two together employed about 300 people, and fine pieces of green malachite "
        "were found in them.[[cite:g23-lewis-llandudno]]",
        "The parish was the head of the great manor that Edward I gave to the bishops of Bangor. Tudno’s church on the "
        "cliff then had 450 seats, and it was thought to have been built at two different times, part of it said to "
        "be the work of the saint himself. Two coffin slabs of blue stone, carved all over with crosses and leaves, "
        "were found beneath its floor, probably brought from the monks’ house on the Gogarth, and a fine screen in "
        "the church was said to have come from the same place.[[cite:f12a-lewis-llandudno]]",
        "As the village grew below, a new church was built in the town, and for a while the old one on the cliff "
        "stood empty. Yet Tudno’s church was not lost. It came back into use, and it still stands where the hermit "
        "of Ogof Llech first brought the faith to the people of the Gogarth.[[cite:g23-lewis-llandudno]]",
    ],
    cy=[
        "## Y Gogarth yn 1849",
        "I’r dref fodern y perthyn geifr a thramffordd Tudno, ond roedd bywyd prysur ar y pentir ymhell cyn i "
        "Landudno dyfu. Yn 1841 roedd 1,047 o bobl yn y plwyf. Ysgrifennodd Samuel Lewis mai Gogarth oedd enw’r "
        "Cymry ar y penrhyn, a’r Great and Little Orme’s Heads oedd enw’r Saeson arno, a bod y bae ar ffurf cilgant "
        "rhyngddynt yn un o’r gorau ar yr arfordir, yn rhoi cysgod diogel i longau mewn stormydd.[[cite:g23-lewis-llandudno]]",
        "Bu cynllun hyd yn oed i droi’r bae yn harbwr lloches, i’w alw’n Harbwr San Siôr, nes i’r llywodraeth ddewis "
        "Caergybi yn ei le. Eisoes deuai ambell ymwelydd i Landudno i ymdrochi yn y môr, yr arwydd cyntaf o’r dref "
        "wyliau a fyddai’n tyfu wrth droed pentir Tudno.[[cite:g23-lewis-llandudno]]",
        "## Adar y clogwyni",
        "Mae ochr ogleddol y Gogarth yn greigiau a dibynnau, ac yn y tymor nythu roeddent yn llawn adar y môr: "
        "gwylanod, llursod, gwylogod, mulfrain a chrehyrod, ac weithiau’r hebog tramor. Cadwai pob un at ei lefel ei "
        "hun ar y graig, y gwylanod isaf a’r crehyrod uchaf, gydag ambell bâl yma a thraw yn eu "
        "plith.[[cite:f12a-lewis-llandudno]]",
        "Rhoddai’r clogwyni gynhaeaf eu hunain i’r bobl. Cyfrifid wyau’r llurs yn ddanteithfwyd, a chynhaliai eu "
        "gwerthu, fel arfer am ddau swllt y dwsin, sawl teulu drwy’r tymor. Felly bu’r un clogwyni lle gwnaeth Tudno "
        "ei gell yn bwydo teuluoedd ei blwyf fwy na mil o flynyddoedd wedyn.[[cite:f12a-lewis-llandudno]]",
        "## Dinas a Chryd Tudno",
        "Uwchben yr hen bentref codai copa serth o’r enw Dinas, a mur garw o gerrig rhydd o’i gwmpas. Y tu mewn roedd "
        "sylfeini llawer o adeiladau crwn, o ddeuddeg i ddeg troedfedd ar hugain ar draws, o gwmpas ei ochrau "
        "gorllewinol a deheuol. Yn y canol safai Cryd Tudno, ac yn agos ato hollt gul yn y graig a elwid Llygad y "
        "Nodwydd.[[cite:f12a-lewis-llandudno]]",
        "Ar y trwyn gogleddol roedd adfeilion adeilad mawr sgwâr â’i furiau wedi’u codi heb forter, cartref mynaich "
        "gynt a chanddynt gapel yno. Ger y man uchaf safai polyn signal yn y gadwyn o orsafoedd signal rhwng Lerpwl a "
        "Chaergybi, yn trosglwyddo negeseuon tua’r dwyrain i Lysfaen a thua’r gorllewin i Ynys Seiriol, fel y daeth "
        "pentir y meudwy yn ddolen yn y newyddion am longau’n dod i mewn o’r môr.[[cite:f12a-lewis-llandudno]]",
        "## Copr eto, a hen eglwys Tudno",
        "Daeth y copr a gloddiodd mwynwyr Oes yr Efydd i’w fri unwaith eto. Yn 1849 codai mwyngloddiau ger y copa tua "
        "3,000 tunnell y flwyddyn o fwyn pur iawn, a rhoddai mwynglawdd arall wrth droed y bryn ar yr ochr ddwyreiniol "
        "fwyn o’r math gorau hefyd. Rhwng y ddau cyflogid tua 300 o bobl, a chafwyd darnau hardd o falachit gwyrdd "
        "ynddynt.[[cite:g23-lewis-llandudno]]",
        "Y plwyf oedd pen y faenor fawr a roddodd Edward I i esgobion Bangor. Roedd 450 o seddau yn eglwys Tudno ar y "
        "clogwyn bryd hynny, a chredid iddi gael ei chodi ar ddau gyfnod gwahanol, a dywedid mai gwaith y sant ei hun "
        "oedd rhan ohoni. Cafwyd dau gaead arch o garreg las, wedi’u cerfio drostynt â chroesau a dail, dan ei llawr, "
        "a ddygwyd yn ôl pob tebyg o dŷ’r mynaich ar y Gogarth, a dywedid bod croglen hardd yn yr eglwys wedi dod o’r "
        "un lle.[[cite:f12a-lewis-llandudno]]",
        "Wrth i’r pentref dyfu islaw, codwyd eglwys newydd yn y dref, ac am gyfnod safai’r hen un ar y clogwyn yn wag. "
        "Ond ni chollwyd eglwys Tudno. Daeth yn ôl i’w defnyddio, ac mae’n sefyll o hyd lle daeth meudwy Ogof Llech â’r "
        "ffydd i’r Gogarth gyntaf.[[cite:g23-lewis-llandudno]]",
    ],
)

# ---------------------------------------------------------------- Gofan
ADD["person:gofan"] = dict(
    en=[
        "## Who Was Gofan?",
        "The chapel and the parish keep his memory, but who was the hermit of the cliff? The old writers gave more than "
        "one answer. Sabine Baring-Gould and John Fisher, in their Lives of the British Saints, had little doubt that he "
        "was Gobhan, a disciple of Saint Ailbe, whom the Cymry called Ailfyw or Elfyw. The name, they explain, means ‘a "
        "smith’, the same word that gave the Romans Gobannium, the fort at Abergavenny.[[cite:g62-lbs-govan]]",
        "This Gobhan is said to have gone to Rome with two of Ailbe’s disciples, sent to learn the right order of the "
        "Mass, and after his return he became abbot of Dairinis, in his own country of Wexford, just across the sea "
        "from Pembrokeshire. His day is 26 March in the Irish calendars, and he may be the Saint Gavan honoured at "
        "Plouguerneau in Brittany.[[cite:f12a-lbs-govan2]]",
        "The people of Pembrokeshire had another answer. Samuel Lewis wrote in 1849 that Gawen, who gave his name to "
        "the headland, was said to have been a nephew of King Arthur and one of the knights of his Round Table, and an "
        "older writer recorded the tradition that the chapel in the rock near Milford Haven was the burying-place of "
        "Sir Gawain, King Arthur’s nephew. So the hermit of the cliff was linked in the minds of the people with the "
        "court of Arthur himself.[[cite:f12a-lewis-bosherston]]",
        "## The Wishing Place and the Red Clay",
        "Whoever he was, the people who came to his chapel believed in his help. Inside it is a ‘wishing place’, a "
        "cleft in the rock just large enough to hold one person. Whoever sat in it and made a wish, trusting in the "
        "merits of Gofan, and turned round each time he repeated it, was sure, so it was said, to have his wish come "
        "true.[[cite:f12a-lbs-govan2]]",
        "The healing did not come only from the well. A deposit of red clay lay in an angle of the cliff, made as the "
        "rock slowly broke down. Lame and blind pilgrims were carried by their friends down the steps cut by the holy "
        "man, anointed with a poultice of the moist clay, and left there for several hours in the summer sun.[[cite:f12a-lbs-govan2]]",
        "Samuel Lewis, visiting a few years later, saw the same holy places: the steps cut roughly in the rock, the "
        "little chapel about twenty feet by twelve with its altar of a rough stone slab, and a door from it into a "
        "small cell cut in the rock in the shape of a human body, said to have been the saint’s own "
        "retreat.[[cite:f12a-lewis-bosherston]]",
        "## The Meer and the Stack Rocks",
        "Gofan chose a wild shore, and the coast of his parish is still one of the wonders of Wales. The rocks here "
        "have been worn by the sea into deep caverns. The most remarkable, Bosherston Meer, runs about a quarter of a "
        "mile in from the sea. At the surface it shows only a small opening, but below it widens into a great cavern "
        "that in 1849 had never been explored.[[cite:f12a-lewis-bosherston]]",
        "Before a storm the air trapped inside it was stirred into fierce noises that could be heard a great way off, "
        "and in the height of a tempest it threw up great columns of spray. Not far away the Stack Rocks were crowded "
        "every summer with sea-birds of every kind.[[cite:f12a-lewis-bosherston]]",
        "Above the cliffs the parish was small and quiet, with 225 people in 1841, most of its land farmed, and wide "
        "open downs along the sea. Its church of St Michael was in the gift of Earl Cawdor, and the children of the "
        "parish went to a day school at Stackpole that the earl paid for.[[cite:f12a-lewis-bosherston]]",
        "So the hermit who hid from his enemies in the rock left a whole coast full of his memory: the chapel and its "
        "cell, the well and the wishing place, and the headland that still bears his name above the "
        "sea.[[cite:g62-lbs-govan]]",
    ],
    cy=[
        "## Pwy oedd Gofan?",
        "Mae’r capel a’r plwyf yn cadw ei gof, ond pwy oedd meudwy’r clogwyn? Rhoddodd yr hen awduron fwy nag un ateb. "
        "Nid oedd gan Sabine Baring-Gould a John Fisher, yn eu Lives of the British Saints, fawr o amheuaeth nad "
        "Gobhan ydoedd, disgybl i Sant Ailbe, a elwid gan y Cymry yn Ailfyw neu Elfyw. Mae’r enw, meddant, yn golygu "
        "‘gof’, yr un gair a roddodd Gobannium i’r Rhufeiniaid, y gaer yn y Fenni.[[cite:g62-lbs-govan]]",
        "Dywedir i’r Gobhan hwn fynd i Rufain gyda dau o ddisgyblion Ailbe, a anfonwyd i ddysgu trefn gywir yr "
        "Offeren, ac wedi iddo ddychwelyd daeth yn abad Dairinis, yn ei wlad ei hun yn Wexford, dros y môr yn union "
        "o Sir Benfro. Ei ddydd yw 26 Mawrth yng nghalendrau Iwerddon, a gall mai ef yw Sant Gavan a anrhydeddir yn "
        "Plouguerneau yn Llydaw.[[cite:f12a-lbs-govan2]]",
        "Roedd gan bobl Sir Benfro ateb arall. Ysgrifennodd Samuel Lewis yn 1849 y dywedid bod Gawen, a roes ei enw "
        "i’r pentir, yn nai i’r Brenin Arthur ac yn un o farchogion ei Ford Gron, a chofnododd awdur hŷn y traddodiad "
        "mai’r capel yn y graig ger Aberdaugleddau oedd man claddu Syr Gawain, nai’r Brenin Arthur. Felly cysylltid "
        "meudwy’r clogwyn ym meddwl y bobl â llys Arthur ei hun.[[cite:f12a-lewis-bosherston]]",
        "## Y lle dymuno a’r clai coch",
        "Pwy bynnag ydoedd, credai’r bobl a ddeuai i’w gapel yn ei gymorth. Y tu mewn iddo mae ‘lle dymuno’, hollt "
        "yn y graig sydd prin yn ddigon mawr i ddal un person. Pwy bynnag a eisteddai ynddi a gwneud dymuniad, gan "
        "ymddiried yn rhinweddau Gofan, a throi o gwmpas bob tro yr ailadroddai ef, byddai’n sicr, meddid, o gael ei "
        "ddymuniad.[[cite:f12a-lbs-govan2]]",
        "Nid o’r ffynnon yn unig y deuai’r iachâd. Gorweddai haen o glai coch mewn congl o’r clogwyn, wedi’i ffurfio "
        "wrth i’r graig ddadfeilio’n araf. Câi pererinion cloff a dall eu cario gan eu ffrindiau i lawr y grisiau a "
        "dorrodd y gŵr sanctaidd, eu heneinio â phowltis o’r clai llaith, a’u gadael yno am oriau yn haul yr "
        "haf.[[cite:f12a-lbs-govan2]]",
        "Gwelodd Samuel Lewis, a ymwelodd ychydig flynyddoedd wedyn, yr un lleoedd sanctaidd: y grisiau wedi’u torri’n "
        "arw yn y graig, y capel bach tua ugain troedfedd wrth ddeuddeg a’i allor o lechfaen garw, a drws ohono i gell "
        "fach wedi’i thorri yn y graig ar lun corff dyn, y dywedid mai encilfa’r sant ei hun "
        "ydoedd.[[cite:f12a-lewis-bosherston]]",
        "## Y Meer a Chreigiau’r Stac",
        "Dewisodd Gofan lan wyllt, ac mae arfordir ei blwyf yn dal yn un o ryfeddodau Cymru. Mae’r môr wedi treulio’r "
        "creigiau yma yn ogofâu dwfn. Mae’r hynotaf, Bosherston Meer, yn rhedeg tua chwarter milltir i mewn o’r môr. "
        "Ar yr wyneb dim ond agoriad bach a welir, ond oddi tano mae’n lledu’n ogof fawr nad oedd neb wedi’i "
        "harchwilio yn 1849.[[cite:f12a-lewis-bosherston]]",
        "Cyn storm cynhyrfid yr aer a gaethiwyd ynddi yn synau ffyrnig y gellid eu clywed o bell, ac yng nghanol "
        "tymestl taflai golofnau mawr o ewyn i fyny. Heb fod ymhell roedd Creigiau’r Stac yn llawn bob haf o adar y "
        "môr o bob math.[[cite:f12a-lewis-bosherston]]",
        "Uwchben y clogwyni roedd y plwyf yn fach ac yn dawel, gyda 225 o bobl yn 1841, y rhan fwyaf o’i dir yn cael "
        "ei ffermio, a thwyni agored llydan ar hyd y môr. Roedd ei eglwys, eglwys Sant Mihangel, yn rhodd yr Iarll "
        "Cawdor, ac âi plant y plwyf i ysgol ddyddiol yn Ystagbwll a dalai’r iarll amdani.[[cite:f12a-lewis-bosherston]]",
        "Felly gadawodd y meudwy a guddiodd rhag ei elynion yn y graig arfordir cyfan yn llawn o’i gof: y capel a’i "
        "gell, y ffynnon a’r lle dymuno, a’r pentir sy’n dal i ddwyn ei enw uwchben y môr.[[cite:g62-lbs-govan]]",
    ],
)

# ---------------------------------------------------------------- Llangrannog
ADD["town:town-llangrannog"] = dict(
    en=[
        "## Herring, Lime and Little Ships",
        "Carannog’s village was, for most of its history, a place of fishermen and sailors. In 1849 Samuel Lewis "
        "counted 884 people (from the census of 1841) in the parish. He found the village in a deep dingle, sheltered by hills on each side and "
        "opening at one end to the sea, and he noted that a few visitors already came in summer for the "
        "bathing. From the higher ground there were fine views over the bay and the country around.[[cite:f12a-lewis-llangranog]]",
        "The herring fishery was carried on to a large extent in its season. The village also had its own sea trade in "
        "limestone and culm, the small coal of the south: the limestone was burnt into lime on the shore itself, for "
        "the farms of the district, and eight to ten small vessels, with twenty to thirty men, were kept busy in it. "
        "Below the village a small creek gave shelter to the boats and a way out to the other places on the "
        "coast.[[cite:f12a-lewis-llangranog]]",
        "Above the village stood Pigeonsford, once the seat of the Parry family, and the fair on 27 May kept the old "
        "saint’s day alive.[[cite:f12a-lewis-llangranog]]",
        "## Church, Chapel and the Chair of Carannog",
        "The church that grew from Carannog’s foundation was in 1849 a plain building with neither tower nor spire, its "
        "nave and chancel parted by a pointed arch, and its square font set on a round pillar. Near it the Baptists "
        "and the Independents had their chapels, a new schoolroom had just been built with help from a grant of £52, "
        "and three Sunday schools met in the parish. The living was joined to that of Llandysiliogogo, and a small but elegant vicarage had been built on the church’s own land.[[cite:f12a-lewis-llangranog]]",
        "Lewis knew the great rock above the harbour shaped like a chair, but he added that some writers believed its "
        "name came from its use in ancient times as a meeting place of the bards. On the top of a hill close by stood "
        "a great burial mound, shaped like an upturned pan and so called Pen Moel Badell.[[cite:f12a-lewis-llangranog]]",
        "## Cranogwen the Poet",
        "This was the village where Cranogwen grew up. Her first school was the village school kept by Hugh Davies, "
        "and from him she later learned some Latin and astronomy; she also went to schools at Cardigan, New Quay and "
        "Liverpool.[[cite:pi-cran-dwb]]",
        "Her first great success as a poet came at the National Eisteddfod at Aberystwyth in 1865, when her poem ‘Y "
        "Fodrwy Briodasol’, the wedding ring, won the prize. In that contest she beat two of the greatest poets of the "
        "age, Islwyn and Ceiriog. It was a remarkable victory for a young woman from a small seaside village, and it made her name known across Wales.[[cite:pi-cran-dwb]]",
        "She was a keen supporter of the Tonic Sol-fa way of writing music, and became a local examiner for the Tonic "
        "Sol-fa College. She became a public speaker, lecturer and preacher, travelling far beyond Ceredigion, and she "
        "edited Y Frythones from 1878 until it ceased in 1891.[[cite:pi-cran-dwb]]",
        "## Merched y De",
        "In 1901 Cranogwen founded the women’s temperance movement that is still known as Undeb Dirwestol Merched y "
        "De, the Temperance Union of the Women of the South. She died on 27 June 1916, and a Cranogwen Scholarship at "
        "the university at Aberystwyth was founded in her memory.[[cite:pi-cran-dwb]]",
        "So the story of Llangrannog runs from a saint who turned down a crown, through the fishermen and lime-burners "
        "of the creek, to the master mariner’s daughter who became a poet and leader of the women of Wales, and on to "
        "the Urdd children who fill its camp every year.",
    ],
    cy=[
        "## Penwaig, calch a llongau bach",
        "Am y rhan fwyaf o’i hanes, lle pysgotwyr a morwyr oedd pentref Carannog. Yn 1849 cyfrifodd Samuel Lewis 884 o "
        "bobl (yn ôl cyfrifiad 1841) yn y plwyf. Cafodd y pentref mewn cwm dwfn, wedi’i gysgodi gan fryniau o boptu ac yn agor ar un pen i’r "
        "môr, a nododd fod ambell ymwelydd eisoes yn dod yn yr haf i ymdrochi. O’r tir uwch ceid golygfeydd hardd dros y bae a’r wlad o gwmpas.[[cite:f12a-lewis-llangranog]]",
        "Roedd y bysgodfa benwaig yn fawr yn ei thymor. Roedd gan y pentref hefyd ei fasnach forol ei hun mewn "
        "calchfaen a chwlm, glo mân y de: llosgid y calchfaen yn galch ar y traeth ei hun, i ffermydd yr ardal, a "
        "chedwid wyth i ddeg o longau bach, ac ugain i ddeg ar hugain o ddynion, yn brysur yn y gwaith. Islaw’r "
        "pentref rhoddai cilfach fach gysgod i’r cychod a ffordd allan i’r lleoedd eraill ar yr "
        "arfordir.[[cite:f12a-lewis-llangranog]]",
        "Uwchben y pentref safai Pigeonsford, cartref teulu Parry gynt, a chadwai’r ffair ar 27 Mai hen ddydd y sant "
        "yn fyw.[[cite:f12a-lewis-llangranog]]",
        "## Eglwys, capel a chadair Carannog",
        "Yn 1849 adeilad plaen heb dŵr na meindwr oedd yr eglwys a dyfodd o sefydliad Carannog, a’i chorff a’i "
        "changell wedi’u gwahanu gan fwa pigfain, a’i bedyddfaen sgwâr ar biler crwn. Gerllaw roedd gan y Bedyddwyr "
        "a’r Annibynwyr eu capeli, newydd godi ystafell ysgol gyda chymorth grant o £52, a chyfarfyddai tair ysgol Sul "
        "yn y plwyf. Roedd y fywoliaeth ynghlwm wrth fywoliaeth Llandysiliogogo, a chodwyd ficerdy bach ond cain ar dir yr eglwys ei hun.[[cite:f12a-lewis-llangranog]]",
        "Roedd Lewis yn adnabod y graig fawr uwchben yr harbwr sydd ar lun cadair, ond ychwanegodd fod rhai awduron yn "
        "credu i’w henw ddod o’i defnydd yn yr hen amser fel man cyfarfod y beirdd. Ar ben bryn gerllaw safai twmpath "
        "claddu mawr, ar lun padell wyneb i waered, ac felly fe’i gelwid yn Pen Moel Badell.[[cite:f12a-lewis-llangranog]]",
        "## Cranogwen y bardd",
        "Dyma’r pentref lle tyfodd Cranogwen. Ei hysgol gyntaf oedd ysgol y pentref a gadwai Hugh Davies, a dysgodd "
        "beth Lladin a seryddiaeth ganddo wedyn; aeth hefyd i ysgolion yn Aberteifi, Cei Newydd a "
        "Lerpwl.[[cite:pi-cran-dwb]]",
        "Daeth ei llwyddiant mawr cyntaf fel bardd yn Eisteddfod Genedlaethol Aberystwyth yn 1865, pan enillodd ei "
        "cherdd ‘Y Fodrwy Briodasol’ y wobr. Yn y gystadleuaeth honno curodd ddau o feirdd mwyaf yr oes, Islwyn a "
        "Cheiriog. Roedd yn fuddugoliaeth ryfeddol i ferch ifanc o bentref bach ar lan y môr, a gwnaeth ei henw’n hysbys drwy Gymru.[[cite:pi-cran-dwb]]",
        "Roedd yn gefnogwr brwd i ffordd y Tonic Sol-ffa o ysgrifennu cerddoriaeth, a daeth yn arholwr lleol i Goleg y "
        "Tonic Sol-ffa. Daeth yn siaradwr cyhoeddus, yn ddarlithydd ac yn bregethwr, gan deithio ymhell y tu hwnt i "
        "Geredigion, a golygodd Y Frythones o 1878 nes iddo ddod i ben yn 1891.[[cite:pi-cran-dwb]]",
        "## Merched y De",
        "Yn 1901 sefydlodd Cranogwen fudiad dirwest y merched a adwaenir o hyd fel Undeb Dirwestol Merched y De. Bu "
        "farw ar 27 Mehefin 1916, a sefydlwyd Ysgoloriaeth Cranogwen yn y brifysgol yn Aberystwyth er cof "
        "amdani.[[cite:pi-cran-dwb]]",
        "Felly mae hanes Llangrannog yn rhedeg o sant a wrthododd goron, drwy bysgotwyr a llosgwyr calch y gilfach, at "
        "ferch y capten llong a ddaeth yn fardd ac yn arweinydd merched Cymru, ac ymlaen at blant yr Urdd sy’n llenwi "
        "ei gwersyll bob blwyddyn.",
    ],
)

# ---------------------------------------------------------------- Bardd Cwsc
ADD["book:bardd-cwsc"] = dict(
    en=[
        "## The City of Three Streets",
        "The hymns were for the church, but it is the Visions that carried Ellis Wynne’s name through the centuries, "
        "and each of the three is a world of its own. In the first, the Vision of the Course of the World, the Bard "
        "climbs a mountain of Wales one summer’s day and falls asleep. In his dream the Tylwyth Teg snatch him up and "
        "fly with him over cities and seas, until they come to a huge castle, Castle Delusive, where an Angel of light "
        "rescues him from their hands.[[cite:f12a-bard-1909]]",
        "From high in the sky the Angel shows him a vast city made of three streets, with three gates, a tower on each "
        "gate and a fair woman in each tower. It is the City of Destruction, and its streets are named after the "
        "daughters of Belial: Pride, Lucre and Pleasure. On higher ground stands another city, the City of Emmanuel, "
        "to which anyone may flee from Destruction.[[cite:f12a-bard-1909]]",
        "The Bard walks the streets of the great city with his guide. In the Street of Pride he sees the empty "
        "mansions of landlords who have left their lands; in the Street of Lucre the misers, money-lenders and "
        "merchants hold an election, in which the richest man will win; in the Street of Pleasure he sees revelry of "
        "every kind. At last he follows one man who leaves his friends behind and hurries through the narrow gate of "
        "Emmanuel’s City, past the Well of Repentance.[[cite:f12a-bard-1909]]",
        "## The Court of Death",
        "The second vision begins on a cold winter’s night, as the Bard lies in bed thinking how short life is. Sleep "
        "and his sister Nightmare come to him and carry him off to the court of their brother, Death. They pass "
        "through a murky land of countless doors, each kept by its own messenger of death: the doors of Hunger, of "
        "Cold, of Fear, Love, Envy and Ambition.[[cite:f12a-bard-1909]]",
        "In the land of shadows beyond, the old poets of Wales meet him. Merlin steps in to protect him, and Taliesin "
        "talks with him. Then he is brought before the King of Terrors himself, sitting on his throne with Fate and "
        "Time on either hand and passing judgement on the prisoners brought before him.[[cite:f12a-bard-1909]]",
        "## The Parliament of Hell",
        "The third vision begins one April morning on the banks of the Severn, where the Bard sets out to write down "
        "what he has seen as a warning to others, and falls asleep over his work. The Angel comes again and carries "
        "him to the edge of eternity and down through Chaos, to the dark river and the prisons of the lost.[[cite:f12a-bard-1909]]",
        "There Lucifer calls a parliament of his princes and urges them on in their work against mankind. Even in Hell "
        "the Bard watches the follies of the world played out: proud noblemen who still expect respect for their "
        "rank, and lawyers, stewards and tricksters gathered in a great cavern. The whole book, said its translator, is "
        "a very faithful picture of Welsh life, manners and ways of thought in its time.[[cite:f12a-bard-1909]]",
        "## Printed Without a Name",
        "The first edition, printed in London in 1703, was a small book of some 150 pages, and it did not carry its "
        "author’s name. A second edition came out at Shrewsbury about 1742, six more followed in the next thirty "
        "years, and at least fifteen more in the nineteenth century. Ellis Wynne’s name first appeared on the title in "
        "an edition printed at Merthyr Tydfil in 1806, though people had long known who wrote it.[[cite:f12a-bard-1909]]",
        "George Borrow put the book into English in 1860, and Robert Gwyneddon Davies made a new translation, printed "
        "at Caernarfon in 1909. So the dream that began on a mountain above Harlech has gone on being read, in Cymraeg "
        "and in English, for more than three hundred years.[[cite:f12a-bard-1909]]",
    ],
    cy=[
        "## Y ddinas o dair stryd",
        "I’r eglwys yr oedd yr emynau, ond y Gweledigaethau a gariodd enw Ellis Wynne drwy’r canrifoedd, ac mae pob un "
        "o’r tair yn fyd ynddo’i hun. Yn y gyntaf, Gweledigaeth Cwrs y Byd, mae’r Bardd yn dringo un o fynyddoedd "
        "Cymru ar ddiwrnod o haf ac yn syrthio i gysgu. Yn ei freuddwyd mae’r Tylwyth Teg yn ei gipio ac yn hedfan ag "
        "ef dros ddinasoedd a moroedd, nes dod at gastell anferth, y Castell Hudol, lle mae Angel o oleuni yn ei achub "
        "o’u dwylo.[[cite:f12a-bard-1909]]",
        "O’r uchelder mae’r Angel yn dangos iddo ddinas fawr o dair stryd, gyda thri phorth, tŵr ar bob porth a "
        "gwraig deg ym mhob tŵr. Dinas Ddihenydd yw hi, a’i strydoedd wedi’u henwi ar ôl merched Belial: Balchder, "
        "Elw a Phleser. Ar dir uwch saif dinas arall, Dinas Emanuel, y caiff unrhyw un ffoi iddi o "
        "Ddihenydd.[[cite:f12a-bard-1909]]",
        "Mae’r Bardd yn cerdded strydoedd y ddinas fawr gyda’i dywysydd. Yn Stryd Balchder gwêl blastai gwag "
        "landlordiaid sydd wedi gadael eu tiroedd; yn Stryd Elw mae’r cybyddion, yr usurwyr a’r masnachwyr yn cynnal "
        "etholiad, a’r cyfoethocaf fydd yn ennill; yn Stryd Pleser gwêl rialtwch o bob math. O’r diwedd mae’n dilyn un "
        "dyn sy’n gadael ei gyfeillion ac yn brysio drwy borth cul Dinas Emanuel, heibio i Ffynnon "
        "Edifeirwch.[[cite:f12a-bard-1909]]",
        "## Llys Angau",
        "Mae’r ail weledigaeth yn dechrau ar noson oer o aeaf, a’r Bardd yn ei wely yn meddwl mor fyr yw bywyd. Daw "
        "Cwsg a’i chwaer Hunllef ato a’i gludo i lys eu brawd, Angau. Ânt drwy wlad dywyll o ddrysau di-rif, pob un "
        "dan ofal ei negesydd angau ei hun: drysau Newyn, Oerfel, Ofn, Cariad, Cenfigen ac "
        "Uchelgais.[[cite:f12a-bard-1909]]",
        "Yng ngwlad y cysgodion y tu hwnt mae hen feirdd Cymru yn ei gyfarfod. Daw Myrddin i’w amddiffyn, ac mae "
        "Taliesin yn ymddiddan ag ef. Yna fe’i dygir gerbron Brenin y Dychryniadau ei hun, yn eistedd ar ei orsedd â "
        "Thynged ac Amser o boptu iddo ac yn barnu’r carcharorion a ddygir ato.[[cite:f12a-bard-1909]]",
        "## Senedd Uffern",
        "Mae’r drydedd weledigaeth yn dechrau un bore o Ebrill ar lan Hafren, lle mae’r Bardd yn mynd ati i ysgrifennu "
        "yr hyn a welodd yn rhybudd i eraill, ac yn cysgu uwchben ei waith. Daw’r Angel eto a’i gludo at ymyl "
        "tragwyddoldeb ac i lawr drwy’r Anhrefn, at yr afon dywyll a charcharau’r colledig.[[cite:f12a-bard-1909]]",
        "Yno mae Lusiffer yn galw senedd o’i dywysogion ac yn eu hannog yn eu gwaith yn erbyn dynolryw. Hyd yn oed yn "
        "Uffern mae’r Bardd yn gwylio ffolinebau’r byd: uchelwyr balch sy’n dal i ddisgwyl parch i’w safle, a "
        "chyfreithwyr, stiwardiaid a thwyllwyr wedi’u casglu mewn ogof fawr. Mae’r llyfr cyfan, meddai ei gyfieithydd, "
        "yn ddarlun ffyddlon iawn o fywyd, moesau a ffyrdd o feddwl y Cymry yn ei oes.[[cite:f12a-bard-1909]]",
        "## Argraffu heb enw",
        "Llyfr bach o ryw 150 tudalen oedd yr argraffiad cyntaf, a argraffwyd yn Llundain yn 1703, ac nid oedd enw’r "
        "awdur arno. Daeth ail argraffiad allan yn Amwythig tua 1742, chwech arall yn y deng mlynedd ar hugain nesaf, "
        "ac o leiaf bymtheg arall yn y bedwaredd ganrif ar bymtheg. Ymddangosodd enw Ellis Wynne ar y teitl gyntaf "
        "mewn argraffiad a argraffwyd ym Merthyr Tudful yn 1806, er bod pobl wedi gwybod ers tro pwy a’i "
        "hysgrifennodd.[[cite:f12a-bard-1909]]",
        "Rhoes George Borrow y llyfr yn Saesneg yn 1860, a gwnaeth Robert Gwyneddon Davies gyfieithiad newydd, a "
        "argraffwyd yng Nghaernarfon yn 1909. Felly mae’r freuddwyd a ddechreuodd ar fynydd uwchben Harlech wedi cael "
        "ei darllen, yn Gymraeg ac yn Saesneg, ers mwy na thri chan mlynedd.[[cite:f12a-bard-1909]]",
    ],
)

# ---------------------------------------------------------------- more sources
_c("f12a-lewis-manorbier", _LS, "Manorbeer (Maenor-Bŷr), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 691 people in 1841, 3,464 acres, 2,855 of them meadow and pasture and 450 arable, almost without "
    "timber; the castle probably founded by William de Barri, held by his family until the first year of Henry IV, "
    "then given to John de Windsor, and after it came back to the crown granted for a large sum by letters patent to "
    "Thomas ab Owain of Trellwyn, from whose family it passed by marriage to the Philipps family; Sir Richard Colt "
    "Hoare took the name to mean ‘the manor of the lords’, the lords of Dyfed; Giraldus wrote that Demetia is the "
    "most beautiful and most powerful district of Wales, Pembroke its finest province and Manorbier the most "
    "delightful part of Pembroke; limestone quarries at Lydstep employing many hands, the stone shipped in summer by "
    "vessels from other parts of Wales and North Devon, ships of 130 tons riding safely at Lydstep; attempts to work "
    "coal unsuccessful; fine sands at Lydstep and a favourite excursion from Tenby; the villages of Jamestown and "
    "Manorbier Newton; patrons of the church the Master and Fellows of Christ’s College, Cambridge; St James’s has "
    "a nave, two aisles and a lofty embattled tower; in 1847 a west gallery was removed and oak seats put in at the "
    "cost of Mr E. Wilson of Lydstep House, with a new three-light window; a large old building south of the church, "
    "perhaps a chantry or grange, made into a schoolroom for eighty to ninety children under the vicar Henry Hughes; "
    "the castle remains (state apartments round a court, embattled walls, a gateway between two bastions, two "
    "portcullises and a moat) are perhaps the most perfect model of a Norman baron’s residence in Wales, never "
    "ravaged by enemies; a small ancient encampment on Oldcastle Point.",
    "Plwyf o 691 o bobl yn 1841, 3,464 erw, 2,855 ohonynt yn weirglodd a phorfa a 450 yn dir âr, bron heb goed; y "
    "castell wedi’i sefydlu gan William de Barri yn ôl pob tebyg, ym meddiant ei deulu hyd flwyddyn gyntaf Harri IV, "
    "yna wedi’i roi i John de Windsor, ac wedi iddo ddychwelyd i’r goron wedi’i roi am swm mawr drwy lythyrau "
    "breinlen i Thomas ab Owain o Drellwyn, ac o’i deulu ef drwy briodas i deulu Philipps; tybiai Syr Richard Colt "
    "Hoare mai ‘maenor yr arglwyddi’, arglwyddi Dyfed, yw ystyr yr enw; ysgrifennodd Gerallt mai Dyfed yw ardal "
    "harddaf a grymusaf Cymru, Penfro ei thalaith orau a Maenorbŷr y rhan fwyaf hyfryd o Benfro; chwareli calchfaen "
    "yn Lydstep yn cyflogi llawer, a’r garreg yn cael ei chludo yn yr haf gan longau o rannau eraill o Gymru ac o "
    "Ogledd Dyfnaint, a llongau 130 tunnell yn gorwedd yn ddiogel yn Lydstep; methodd ymdrechion i gloddio glo; "
    "tywod hardd yn Lydstep a hoff wibdaith o Ddinbych-y-pysgod; pentrefi Jamestown a Manorbier Newton; noddwyr yr "
    "eglwys yw Meistr a Chymrodyr Coleg Crist, Caergrawnt; mae gan eglwys Iago gorff, dwy eil a thŵr uchel "
    "bylchog; yn 1847 tynnwyd oriel orllewinol a gosod seddau derw ar gost Mr E. Wilson o Lydstep House, gyda "
    "ffenestr newydd o dri golau; gwnaed hen adeilad mawr i’r de o’r eglwys, siantri neu ysgubor efallai, yn ystafell "
    "ysgol i bedwar ugain i naw deg o blant dan y ficer Henry Hughes; gweddillion y castell (ystafelloedd mawr o "
    "gwmpas cwrt, muriau bylchog, porth rhwng dau dŵr, dau borthcwlis a ffos) yw’r enghraifft fwyaf perffaith "
    "efallai yng Nghymru o breswylfa barwn Normanaidd, na fu gelynion erioed yn ei hanrheithio; gwersyll bach hynafol "
    "ar Oldcastle Point."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp186-196")

_c("f12a-lewis-llanberis", _LS, "Llanberis (Llan-Beris), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 1,024 people in 1841; the village only three or four houses, with the Dolbadarn Inn; since the new "
    "road from Caernarfon to Capel Curig was opened, Llanberis has become the chief resort of parties climbing "
    "Snowdon, the ascent being easier from here than from any other place and possible on ponies almost to the "
    "summit, with guides in attendance in summer; Thomas Assheton Smith, chief owner of the land, built the Royal "
    "Victoria hotel; a pole of four planks was set on the summit by order of government in 1827; rare alpine plants "
    "such as the water lobelia draw botanists, and Llyn Cwm Dwythwch has trout of very superior quality; the Dinorwig "
    "quarry of T. Assheton Smith, partly in Llanberis and partly in Llanddeiniolen, much enlarged in 1824, employs about 2,000 men and raises nearly 100,000 tons of "
    "slates a year; a tramroad of 1824 costing £25,000 carried them to Port Dinorwig, replaced in 1843 by a railway "
    "of about eight miles and four-foot gauge costing £35,000, worked by a locomotive to within 800 yards of the "
    "port, where an inclined plane with an endless chain above 1,600 yards long lets the slates down; the railway runs beside the lakes for "
    "three miles; nine colours of slate are kept apart, and four mills, one driven by steam and the others by water, saw and plane slabs; the Llyn Peris copper "
    "mine was worked for about a century, with a stamping mill, and another at Clogwyn Coch half-way up Snowdon near "
    "Llyn Du’r Arddu for a few years; fairs on 18 and 27 September; the church of St Peris, in a sheltered glen a "
    "quarter of a mile above Llyn Peris, is small, low and cross-shaped, mostly of the reign of Henry VI with older "
    "parts, with two small chapels opening into the chancel and some highly curious timber work.",
    "Plwyf o 1,024 o bobl yn 1841; y pentref yn ddim ond tri neu bedwar tŷ, gyda Gwesty Dolbadarn; er pan agorwyd y "
    "ffordd newydd o Gaernarfon i Gapel Curig, daeth Llanberis yn brif gyrchfan y rhai a ddringai’r Wyddfa, a’r "
    "esgyniad yn haws oddi yma nag o unman arall ac yn bosibl ar ferlod bron hyd y copa, gyda thywyswyr ar gael yn "
    "yr haf; cododd Thomas Assheton Smith, prif berchennog y tir, westy’r Royal Victoria; gosodwyd polyn o bedwar "
    "planc ar y copa ar orchymyn y llywodraeth yn 1827; mae planhigion alpaidd prin megis bidoglys y dŵr yn denu "
    "botanegwyr, ac mae brithyll o ansawdd rhagorol yn Llyn Cwm Dwythwch; mae chwarel Dinorwig T. Assheton Smith, yn rhannol yn Llanberis ac yn rhannol yn Llanddeiniolen, a "
    "helaethwyd yn fawr yn 1824, yn cyflogi tua 2,000 o ddynion ac yn codi bron 100,000 tunnell o lechi y flwyddyn; "
    "cludai tramffordd 1824, a gostiodd £25,000, hwy i Borth Dinorwig, a daeth rheilffordd yn ei lle yn 1843, tua "
    "wyth milltir o hyd a lled pedair troedfedd, a gostiodd £35,000, ac injan stêm yn ei gweithio hyd o fewn 800 "
    "llath i’r porthladd, lle mae inclein â chadwyn ddiddiwedd dros 1,600 llath o hyd yn gollwng y llechi i lawr; rhed y rheilffordd wrth "
    "ymyl y llynnoedd am dair milltir; cedwir naw lliw o lechi ar wahân, a llifia a llyfna pedair melin, un dan stêm a’r lleill dan ddŵr, slabiau; "
    "gweithiwyd mwynglawdd copr Llyn Peris am tua chanrif, gyda melin falu, ac un arall yng Nghlogwyn Coch hanner "
    "ffordd i fyny’r Wyddfa ger Llyn Du’r Arddu am ychydig flynyddoedd; ffeiriau ar 18 a 27 Medi; mae eglwys Peris, "
    "mewn glyn cysgodol chwarter milltir uwchben Llyn Peris, yn fach, yn isel ac ar ffurf croes, yn bennaf o "
    "deyrnasiad Harri VI gyda rhannau hŷn, gyda dau gapel bach yn agor i’r gangell a gwaith coed hynod iawn."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp493-505")

_c("f12a-lewis-hay", _LS, "Hay, in A Topographical Dictionary of Wales", _LEWIS,
   ("A market town and parish of 2,160 people in 1841, 1,455 of them in the town; Bernard de Neufmarché was present "
    "at the dedication of the church of St Mary ‘at the Hay’, given to the priory at Brecon; in the reign of James I "
    "Hay Castle came to Howel Gwyn of Trecastle by marriage, and he is supposed to have built on part of the castle "
    "site the mansion still standing, in the style of the late Elizabethan or Jacobean age; after Mrs Gwyn’s death in "
    "1702 it was let in apartments, and is now a gentleman’s residence; in the present century the streets have been "
    "paved and widened, old houses modernised and new ones built, among them the Swan hotel; a new church and two "
    "new market houses; the streets lit with gas and a small police force set up; the bridge over the Wye, partly of "
    "stone and partly of wood, replaced a stone bridge of seven arches destroyed by a flood in 1795, with tolls under "
    "an act running ninety-eight years from 1763; the Wye navigable only after great floods, for flat-bottomed barges "
    "taking timber to Chepstow; market on Thursday and fairs on 17 May, the second Monday in June, 12 August and "
    "10 October, and in the reign of James I a Monday market too; anciently a borough by prescription, with a bailiff "
    "chosen at the lord’s court leet, whose duties are now billeting soldiers and taking the tolls of market and "
    "fairs; a county debt court established in 1847.",
    "Tref farchnad a phlwyf o 2,160 o bobl yn 1841, 1,455 ohonynt yn y dref; roedd Bernard de Neufmarché yn "
    "bresennol yng nghysegru eglwys y Santes Fair ‘yn y Gelli’, a roddwyd i’r priordy yn Aberhonddu; yn nheyrnasiad "
    "Iago I daeth castell y Gelli i Howel Gwyn o Drecastell drwy briodas, a thybir iddo godi ar ran o safle’r "
    "castell y plasty sy’n sefyll o hyd, yn null diwedd oes Elisabeth neu oes Iago; wedi marw Mrs Gwyn yn 1702 "
    "gosodwyd ef yn fflatiau, ac mae’n awr yn gartref i ŵr bonheddig; yn y ganrif hon palmantwyd a lledwyd y "
    "strydoedd, moderneiddiwyd hen dai a chodwyd rhai newydd, yn eu plith westy’r Swan; eglwys newydd a dau dŷ "
    "marchnad newydd; goleuwyd y strydoedd â nwy a sefydlwyd heddlu bach; daeth y bont dros Wysg, yn rhannol o garreg "
    "ac yn rhannol o bren, yn lle pont garreg o saith bwa a ddinistriwyd gan lifogydd yn 1795, gyda thollau dan ddeddf "
    "am naw deg ac wyth o flynyddoedd o 1763; Gwy yn fordwyol dim ond wedi llifogydd mawr, i fadau gwaelod gwastad yn "
    "cludo coed i Gas-gwent; marchnad ar ddydd Iau a ffeiriau ar 17 Mai, yr ail ddydd Llun ym Mehefin, 12 Awst a 10 "
    "Hydref, ac yn nheyrnasiad Iago I farchnad ar ddydd Llun hefyd; bwrdeistref drwy arfer gynt, gyda beili a "
    "ddewisid yn llys lît yr arglwydd, a’i ddyletswyddau’n awr yn lletya milwyr a chasglu tollau’r farchnad a’r "
    "ffeiriau; llys mân-ddyledion sirol a sefydlwyd yn 1847."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp411-418")

_c("f12a-lewis-llandeilo", _LS, "Llandilo-Vawr (Llan-Deilo-Fawr), in A Topographical Dictionary of Wales", _LEWIS,
   ("A large parish of 5,471 people in 1841, 1,313 in the town and liberties; the town owed its former importance "
    "to Dinefwr, built as a royal palace by Rhodri the Great; after his death in 877 the seat of government of the "
    "south was moved from Carmarthen to Dinefwr for greater safety, and in the tenth century a copy of the laws of "
    "Hywel Dda was kept there; in 1142 Cadell ap Gruffudd took the castle from the Normans, and about 1150 his "
    "brothers Rhys and Maredudd rebuilt the palace of their ancestors stronger than ever; Rhys, at peace with Henry "
    "II, received Cantref Mawr, and later returned to Dinefwr laden with spoil and military honour; an English force "
    "that came by sea to Carmarthen and besieged Dinefwr was defeated by Maredudd ab Owain and Maredudd ap Rhys, "
    "reinforced by troops sent by Llywelyn ap Gruffudd, with the loss of more than 2,000 men; the town stands on a "
    "rise above the right bank of the Tywi; a new road has been made through the churchyard, and the narrow stone "
    "bridge built by Edwards replaced by a handsome bridge of one arch under Mr Haycock of Shrewsbury; water comes "
    "from a pure spring in the churchyard at which St Teilo baptised converts; views to the Carmarthenshire Beacons "
    "and down the Vale of Tywi; the northern end of the Llanelli railway; market on Saturday and seven fairs; the "
    "county quarter sessions held here in turn with Carmarthen, in a modern town hall with a corn market beneath; "
    "the church of St Teilo rebuilt on the same site in 1848–9 to designs by Mr Scott; seventeen dissenting places "
    "of worship and fifteen Sunday schools in the parish.",
    "Plwyf mawr o 5,471 o bobl yn 1841, 1,313 yn y dref a’i rhyddfreiniau; roedd y dref yn ddyledus am ei hen "
    "bwysigrwydd i Ddinefwr, a godwyd yn llys brenhinol gan Rodri Fawr; wedi ei farw yn 877 symudwyd sedd "
    "llywodraeth y de o Gaerfyrddin i Ddinefwr er mwyn diogelwch, ac yn y ddegfed ganrif cedwid copi o gyfreithiau "
    "Hywel Dda yno; yn 1142 cipiodd Cadell ap Gruffudd y castell oddi ar y Normaniaid, a thua 1150 ailgododd ei "
    "frodyr Rhys a Maredudd lys eu hynafiaid yn gryfach nag erioed; cafodd Rhys, mewn heddwch â Harri II, Gantref "
    "Mawr, a dychwelodd wedyn i Ddinefwr yn llwythog o ysbail ac anrhydedd milwrol; trechwyd llu Seisnig a ddaeth ar y "
    "môr i Gaerfyrddin a gwarchae ar Ddinefwr gan Faredudd ab Owain a Maredudd ap Rhys, gyda milwyr a anfonwyd gan "
    "Lywelyn ap Gruffudd, a chollwyd mwy na 2,000 o’i wŷr; saif y dref ar godiad tir uwchben glan dde Tywi; gwnaed "
    "ffordd newydd drwy’r fynwent, a daeth pont hardd o un bwa dan Mr Haycock o Amwythig yn lle’r bont garreg gul a "
    "gododd Edwards; daw dŵr o ffynnon bur yn y fynwent lle bedyddiai Teilo dröedigion; golygfeydd at Fannau Sir "
    "Gâr ac i lawr Dyffryn Tywi; pen gogleddol rheilffordd Llanelli; marchnad ar ddydd Sadwrn a saith ffair; "
    "sesiynau chwarter y sir yn cael eu cynnal yma bob yn ail â Chaerfyrddin, mewn neuadd dref fodern â marchnad ŷd "
    "oddi tani; eglwys Teilo wedi’i hailgodi ar yr un safle yn 1848–9 i gynlluniau Mr Scott; dau ar bymtheg o "
    "addoldai anghydffurfiol a phymtheg ysgol Sul yn y plwyf."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp524-536")

# ---------------------------------------------------------------- Manorbier
ADD["town:town-manorbier"] = dict(
    en=[
        "## The Finest Corner of Dyfed",
        "Gerald’s love for his birthplace went beyond a single line. In Samuel Lewis’s rendering of his words, "
        "Demetia, that is Dyfed, was the most beautiful as well as the most powerful district in Wales; Pembroke was the "
        "finest province in Dyfed; and Manorbier was the most delightful part of Pembroke.[[cite:f12a-lewis-manorbier]]",
        "Others read the name of the place in another way. Sir Richard Colt Hoare took Maenorbŷr to mean ‘the manor of "
        "the lords’, from its holding by the lords of Dyfed, who also owned Caldey Island across the "
        "bay.[[cite:f12a-lewis-manorbier]]",
        "## The Lords of the Castle",
        "The castle where Gerald was born stayed with his family, the de Barris, for more than two hundred years, until "
        "the first year of Henry IV, at the end of the fourteenth century. It was then given to John de Windsor. Later "
        "it came back to the crown, and for a large sum of money it was granted by letters patent to Thomas ab Owain of "
        "Trellwyn, from whose family it passed by marriage to the Philipps "
        "family.[[cite:f12a-lewis-manorbier]]",
        "In 1849 the remains were still remarkable. There were parts of the great rooms, whose windows looked onto a "
        "wide court; high embattled walls with their wall-walks still whole in places; a gateway between two towers; "
        "two portcullises; and a moat that could still be traced. Lewis judged it perhaps the most perfect example of "
        "a Norman baron’s home left anywhere in Wales, for it had never been ravaged by enemies nor spoilt by later "
        "building.[[cite:f12a-lewis-manorbier]]",
        "## Lydstep and the Limestone",
        "Around the castle lay a farming parish of 691 people, with 3,464 acres, most of it meadow and pasture and some "
        "450 acres under the plough. So close to the sea, it had almost no trees, but the village, beside the bay and "
        "the ruins, was so lovely that many visitors came.[[cite:f12a-lewis-manorbier]]",
        "The parish had a working coast too. There were excellent limestone quarries in Lydstep Bay, where a large "
        "number of men were employed, and in summer the stone was shipped away in great quantities by vessels from "
        "other parts of Wales and from North Devon. Ships of 130 tons could lie safely at Lydstep. Men had looked for "
        "coal as well, but their attempts to work it failed.[[cite:f12a-lewis-manorbier]]",
        "The fine sands of Lydstep Haven were good for sea-bathing, and the place was a favourite outing from Tenby. "
        "Two small villages, Jamestown and Manorbier Newton, also lay within the parish.[[cite:f12a-lewis-manorbier]]",
        "## St James’s in 1849",
        "The church that Gerald knew was still served from far away: its patrons were the Master and Fellows of "
        "Christ’s College, Cambridge. Lewis saw a nave with two aisles and a lofty embattled tower. A gallery that had "
        "filled the west end of the nave was taken out in 1847, and open oak seats were put in at the cost of Mr E. "
        "Wilson of Lydstep House, who also paid for a three-light window in place of a square sash window at the west "
        "end.[[cite:f12a-lewis-manorbier]]",
        "On the south side of the church stood a large old building whose history no one knew; it may have been a "
        "chantry, a grange or even a small religious house. The patrons gave it for a schoolroom, and by 1849 it held "
        "eighty or ninety children, a day and Sunday school that was growing fast through the work of the vicar, Henry "
        "Hughes.[[cite:f12a-lewis-manorbier]]",
        "So the children of Manorbier came to learn their letters beside the church where the boy bishop had once "
        "preached to the sands, under the castle that he called the sweetest spot in Wales.",
    ],
    cy=[
        "## Cornel orau Dyfed",
        "Aeth cariad Gerallt at ei fro enedigol y tu hwnt i un llinell. Yn nhrosiad Samuel Lewis o’i eiriau, Dyfed "
        "oedd yr ardal harddaf yn ogystal â’r grymusaf yng Nghymru; Penfro oedd talaith orau Dyfed; a Maenorbŷr oedd y "
        "rhan fwyaf hyfryd o Benfro.[[cite:f12a-lewis-manorbier]]",
        "Darllenai eraill enw’r lle mewn ffordd arall. Tybiai Syr Richard Colt Hoare mai ‘maenor yr arglwyddi’ yw "
        "ystyr Maenorbŷr, am fod arglwyddi Dyfed yn ei dal, a hwythau hefyd yn berchen ar Ynys Bŷr ar draws y "
        "bae.[[cite:f12a-lewis-manorbier]]",
        "## Arglwyddi’r castell",
        "Arhosodd y castell lle ganed Gerallt gyda’i deulu, teulu de Barri, am fwy na dau gan mlynedd, hyd flwyddyn "
        "gyntaf Harri IV, ar ddiwedd y bedwaredd ganrif ar ddeg. Yna fe’i rhoddwyd i John de Windsor. Wedyn daeth yn ôl "
        "i’r goron, ac am swm mawr o arian fe’i rhoddwyd drwy lythyrau breinlen i Thomas ab Owain o Drellwyn, "
        "ac o’i deulu ef aeth drwy briodas i deulu Philipps.[[cite:f12a-lewis-manorbier]]",
        "Yn 1849 roedd y gweddillion yn dal yn hynod. Roedd rhannau o’r ystafelloedd mawr, a’u ffenestri’n edrych ar "
        "gwrt eang; muriau uchel bylchog a’u rhodfeydd yn gyfan o hyd mewn mannau; porth rhwng dau dŵr; dau borthcwlis; "
        "a ffos y gellid ei holrhain o hyd. Barnai Lewis mai hon efallai oedd yr enghraifft fwyaf perffaith a oedd ar ôl "
        "yn unman yng Nghymru o gartref barwn Normanaidd, gan na fu gelynion erioed yn ei anrheithio na chodi "
        "diweddarach yn ei ddifetha.[[cite:f12a-lewis-manorbier]]",
        "## Lydstep a’r calchfaen",
        "O gwmpas y castell roedd plwyf amaethyddol o 691 o bobl, gyda 3,464 erw, y rhan fwyaf ohono’n weirglodd a "
        "phorfa a rhyw 450 erw dan yr aradr. Gan ei fod mor agos at y môr, prin oedd y coed, ond roedd y pentref, wrth "
        "y bae a’r adfeilion, mor hyfryd nes bod llawer o ymwelwyr yn dod.[[cite:f12a-lewis-manorbier]]",
        "Roedd gan y plwyf arfordir gweithgar hefyd. Roedd chwareli calchfaen rhagorol ym Mae Lydstep, lle cyflogid "
        "nifer fawr o ddynion, ac yn yr haf cludid y garreg ymaith yn llwythi mawr gan longau o rannau eraill o Gymru "
        "ac o Ogledd Dyfnaint. Gallai llongau 130 tunnell orwedd yn ddiogel yn Lydstep. Bu dynion yn chwilio am lo "
        "hefyd, ond methodd eu hymdrechion i’w gloddio.[[cite:f12a-lewis-manorbier]]",
        "Roedd tywod hardd Hafan Lydstep yn dda i ymdrochi yn y môr, ac roedd y lle yn hoff wibdaith o "
        "Ddinbych-y-pysgod. Roedd dau bentref bach, Jamestown a Manorbier Newton, hefyd yn y plwyf.[[cite:f12a-lewis-manorbier]]",
        "## Eglwys Iago yn 1849",
        "Gwasanaethid yr eglwys a adwaenai Gerallt o bell o hyd: ei noddwyr oedd Meistr a Chymrodyr Coleg Crist, "
        "Caergrawnt. Gwelodd Lewis gorff a dwy eil a thŵr uchel bylchog. Tynnwyd oriel a lanwai ben gorllewinol y corff "
        "yn 1847, a gosodwyd seddau derw agored ar gost Mr E. Wilson o Lydstep House, a dalodd hefyd am ffenestr o dri "
        "golau yn lle ffenestr godi sgwâr yn y pen gorllewinol.[[cite:f12a-lewis-manorbier]]",
        "Ar ochr ddeheuol yr eglwys safai hen adeilad mawr nad oedd neb yn gwybod ei hanes; gall mai siantri, ysgubor "
        "neu hyd yn oed dŷ crefydd bach ydoedd. Rhoddodd y noddwyr ef yn ystafell ysgol, ac erbyn 1849 roedd pedwar "
        "ugain neu naw deg o blant ynddo, ysgol ddyddiol ac ysgol Sul a dyfai’n gyflym drwy waith y ficer, Henry "
        "Hughes.[[cite:f12a-lewis-manorbier]]",
        "Felly daeth plant Maenorbŷr i ddysgu eu llythrennau wrth yr eglwys lle bu’r esgob bach unwaith yn pregethu i’r "
        "tywod, dan y castell a alwodd ef y fan hyfrytaf yng Nghymru.",
    ],
)

# ---------------------------------------------------------------- Llanberis
ADD["town:town-llanberis"] = dict(
    en=[
        "## The Road to Yr Wyddfa",
        "Long before the railway climbed to the summit, Llanberis had become the gateway to Yr Wyddfa. In 1849 the "
        "parish had 1,024 people (from the census of 1841), but the village itself was only three or four houses, with a large and comfortable "
        "inn, the Dolbadarn Inn, for the summer visitors.[[cite:f12a-lewis-llanberis]]",
        "What changed it was the new road from Caernarfon through the Llanberis Pass to Capel Curig. Once it was open, "
        "Llanberis became the main starting place for parties climbing the mountain, for the ascent was easier from "
        "here than from anywhere else and could be made on ponies almost to the top. Guides waited in the village "
        "through the summer, with ponies used to the steep paths.[[cite:f12a-lewis-llanberis]]",
        "Thomas Assheton Smith, the chief owner of the land, built a grander house for the growing crowds, the Royal "
        "Victoria. On the summit, by order of the government, a pole of four thick planks had been set up in "
        "1827.[[cite:f12a-lewis-llanberis]]",
        "Not every visitor came for the summit. The high pools of the parish held rare mountain plants, such as the "
        "water lobelia, that made the district a favourite with botanists, and Llyn Cwm Dwythwch was known for trout "
        "of very fine quality.[[cite:f12a-lewis-llanberis]]",
        "## Dinorwig in 1849",
        "The quarry that later gave work to more than three thousand was already great by Lewis’s day. Dinorwig, the "
        "quarry of Thomas Assheton Smith, lay partly in Llanberis and partly in Llanddeiniolen, with the parish boundary "
        "running nearly through its middle. It had been much enlarged in 1824, it employed about 2,000 men, and it "
        "raised nearly 100,000 tons of slates a year.[[cite:f12a-lewis-llanberis]]",
        "In 1824 a tramroad was built, at a cost of £25,000, to carry the slates to Port Dinorwig on the Menai. In 1843 "
        "it was replaced by a railway about eight miles long, with a gauge of four feet, which cost £35,000. A "
        "locomotive drew the slates to within about 800 yards of the port, and from there they were let down an "
        "inclined plane on an endless chain more than 1,600 yards long. For three miles the line ran beside the lakes "
        "of Llanberis.[[cite:f12a-lewis-llanberis]]",
        "The quarry raised nine different colours of slate, kept apart and sold to suit each customer, and four mills, "
        "one of them driven by steam and the others by water, sawed and planed the great slabs.[[cite:f12a-lewis-llanberis]]",
        "## Copper Under the Mountain",
        "Slate was not the only wealth of the valley. Copper had been mined in the parish too. The chief mine lay on the "
        "southern shore of the upper lake, near its head, and was worked for about a century, with a stamping mill "
        "beside it to crush the rock before the ore was washed out. A second mine, at Clogwyn Coch, the red rock, about "
        "half-way up Yr Wyddfa near Llyn Du’r Arddu, was worked only for a few years.[[cite:f12a-lewis-llanberis]]",
        "## The Church of Peris",
        "The saint who gave the village its name was remembered in a little church set in a sheltered glen about a "
        "quarter of a mile above Llyn Peris. It was small, low and cross-shaped, mostly of the reign of Henry VI, with "
        "parts of a much earlier building in it. Two small chapels opened into the chancel, each with a good east "
        "window, and some of its timber work was highly curious.[[cite:f12a-lewis-llanberis]]",
        "Two fairs were held in the parish each September, on the 18th and the 27th. So the Llanberis of Lewis’s day "
        "already held the whole story of the valley: the saint’s church, the prince’s tower, the quarrymen’s slate and "
        "the climbers bound for the summit.[[cite:f12a-lewis-llanberis]]",
    ],
    cy=[
        "## Y ffordd i’r Wyddfa",
        "Ymhell cyn i’r rheilffordd ddringo i’r copa, roedd Llanberis wedi dod yn borth i’r Wyddfa. Yn 1849 roedd 1,024 "
        "o bobl (yn ôl cyfrifiad 1841) yn y plwyf, ond dim ond tri neu bedwar tŷ oedd yn y pentref ei hun, gyda gwesty mawr a chysurus, "
        "Gwesty Dolbadarn, i ymwelwyr yr haf.[[cite:f12a-lewis-llanberis]]",
        "Y ffordd newydd o Gaernarfon drwy Fwlch Llanberis i Gapel Curig a’i newidiodd. Unwaith yr agorwyd hi, daeth "
        "Llanberis yn brif fan cychwyn y rhai a ddringai’r mynydd, gan fod yr esgyniad yn haws oddi yma nag o unman "
        "arall ac y gellid ei wneud ar ferlod bron hyd y copa. Arhosai tywyswyr yn y pentref drwy’r haf, gyda merlod "
        "wedi arfer â’r llwybrau serth.[[cite:f12a-lewis-llanberis]]",
        "Cododd Thomas Assheton Smith, prif berchennog y tir, dŷ crandiach i’r tyrfaoedd a dyfai, y Royal Victoria. Ar "
        "y copa, ar orchymyn y llywodraeth, codwyd polyn o bedwar planc trwchus yn 1827.[[cite:f12a-lewis-llanberis]]",
        "Nid i’r copa y deuai pob ymwelydd. Roedd planhigion mynydd prin, megis bidoglys y dŵr, yn llynnoedd uchel y "
        "plwyf, a wnâi’r ardal yn ffefryn gan fotanegwyr, ac roedd Llyn Cwm Dwythwch yn enwog am frithyll o ansawdd "
        "rhagorol.[[cite:f12a-lewis-llanberis]]",
        "## Dinorwig yn 1849",
        "Roedd y chwarel a roddai waith yn ddiweddarach i fwy na thair mil eisoes yn fawr yn nyddiau Lewis. Roedd "
        "Dinorwig, chwarel Thomas Assheton Smith, yn rhannol yn Llanberis ac yn rhannol yn Llanddeiniolen, a ffin y "
        "plwyf yn rhedeg bron drwy ei chanol. Fe’i helaethwyd yn fawr yn 1824, cyflogai tua 2,000 o ddynion, a chodai "
        "bron 100,000 tunnell o lechi y flwyddyn.[[cite:f12a-lewis-llanberis]]",
        "Yn 1824 codwyd tramffordd, ar gost o £25,000, i gludo’r llechi i Borth Dinorwig ar y Fenai. Yn 1843 daeth "
        "rheilffordd tua wyth milltir o hyd yn ei lle, â lled o bedair troedfedd, a gostiodd £35,000. Tynnai injan stêm "
        "y llechi hyd o fewn tua 800 llath i’r porthladd, ac oddi yno gollyngid hwy i lawr inclein ar gadwyn ddiddiwedd "
        "dros 1,600 llath o hyd. Am dair milltir rhedai’r lein wrth ymyl llynnoedd Llanberis.[[cite:f12a-lewis-llanberis]]",
        "Codai’r chwarel naw lliw gwahanol o lechi, a gedwid ar wahân a’u gwerthu i siwtio pob cwsmer, a llifiai a "
        "llyfnai pedair melin, un ohonynt yn cael ei gyrru gan stêm a’r lleill gan ddŵr, y slabiau "
        "mawr.[[cite:f12a-lewis-llanberis]]",
        "## Copr dan y mynydd",
        "Nid llechi oedd unig gyfoeth y dyffryn. Bu cloddio am gopr yn y plwyf hefyd. Roedd y prif fwynglawdd ar lan "
        "ddeheuol y llyn uchaf, ger ei ben, a gweithiwyd ef am tua chanrif, gyda melin falu wrth ei ymyl i chwalu’r "
        "graig cyn golchi’r mwyn ohoni. Gweithiwyd ail fwynglawdd, yng Nghlogwyn Coch, tua hanner ffordd i fyny’r Wyddfa "
        "ger Llyn Du’r Arddu, am ychydig flynyddoedd yn unig.[[cite:f12a-lewis-llanberis]]",
        "## Eglwys Peris",
        "Cofid y sant a roes ei enw i’r pentref mewn eglwys fach mewn glyn cysgodol tua chwarter milltir uwchben Llyn "
        "Peris. Roedd yn fach, yn isel ac ar ffurf croes, yn bennaf o deyrnasiad Harri VI, gyda rhannau o adeilad llawer "
        "cynharach ynddi. Agorai dau gapel bach i’r gangell, gyda ffenestr ddwyreiniol dda ym mhob un, ac roedd peth o’i "
        "gwaith coed yn hynod iawn.[[cite:f12a-lewis-llanberis]]",
        "Cynhelid dwy ffair yn y plwyf bob mis Medi, ar y 18fed a’r 27ain. Felly roedd Llanberis dyddiau Lewis eisoes yn "
        "dal holl hanes y dyffryn: eglwys y sant, tŵr y tywysog, llechi’r chwarelwyr a’r dringwyr ar eu ffordd i’r "
        "copa.[[cite:f12a-lewis-llanberis]]",
    ],
)

# ---------------------------------------------------------------- Hay
ADD["town:town-hay-on-wye"] = dict(
    en=[
        "## Gerald and the Archbishop",
        "The flannel and the tramroad belong to Hay’s busy nineteenth century, but its people had seen great visitors "
        "long before. In 1188 Archbishop Baldwin and Gerald of Wales, travelling through Wales to preach the Crusade, "
        "crossed the Wye and preached at Hay, before going on to Aberhonddu and preaching at "
        "Llanddew.[[cite:g02-gerald-hay-brecon]]",
        "Hay’s first church had been given its place in the new order of the Normans. When William Revel gave the "
        "church of St Mary ‘at the Hay’ to the Benedictine priory at Brecon, Bernard de Neufmarché, the lord of all "
        "this land, was there at its dedication.[[cite:f12a-lewis-hay]]",
        "## The Mansion on the Castle",
        "The castle that Llywelyn ab Iorwerth and Llywelyn ap Gruffudd had both taken did not simply fall into ruin. In "
        "the reign of James I it came by marriage to Howel Gwyn of Trecastle, and he is thought to have built on part "
        "of the castle site the mansion that still stands, in the style of the last years of Elizabeth or the reign of "
        "James.[[cite:f12a-lewis-hay]]",
        "After the death of Mrs Gwyn in 1702 the house was let in rooms to different families, but by 1849 it was again "
        "a gentleman’s home. So the stronghold of the Marches became a Welsh family’s house, and its old walls and the "
        "newer mansion stand together above the town to this day.[[cite:f12a-lewis-hay]]",
        "## A Town Made New",
        "In 1841 the parish had 2,160 people, 1,455 of them in the town. Lewis wrote that within the century Hay had "
        "improved greatly and steadily. Its streets had been paved and in many places widened, ugly obstructions taken "
        "away, old houses made modern and handsome new ones built, among them a fine hotel and posting house, the "
        "Swan.[[cite:f12a-lewis-hay]]",
        "A large new church and two new market houses had gone up. The streets were lit with gas, and through the "
        "efforts of a few of the townspeople a small police force had been set up.[[cite:f12a-lewis-hay]]",
        "At the end of one street a bridge crossed the Wye, partly of stone and partly of timber. It replaced a handsome "
        "stone bridge of seven arches that a flood had swept away in 1795, and some of the old bridge was built into "
        "the new one. Tolls were taken on it under an act of parliament for ninety-eight years from August "
        "1763.[[cite:f12a-lewis-hay]]",
        "The river itself was little use for trade. The Wye could be navigated near Hay only after great floods, and "
        "then only by flat-bottomed barges, which sometimes took timber down to Chepstow.[[cite:f12a-lewis-hay]]",
        "## Market Day and the Fairs",
        "Hay stood in the middle of a large and fertile farming country, where three counties meet. Its market, held "
        "every Thursday, was well stocked with grain and food of every kind, and in the reign of James I there had been "
        "a second market on Mondays. Well-attended fairs for cattle, pigs and hardware were held on 17 May, the second "
        "Monday in June, 12 August and 10 October.[[cite:f12a-lewis-hay]]",
        "In old times Hay had been a borough by long custom. Its bailiff was still chosen each year at the court leet "
        "of the lord of the manor, though by Lewis’s day his duties were only to find lodgings for soldiers and to take "
        "the tolls of the market and fairs. A county court for small debts was set up in the town in "
        "1847.[[cite:f12a-lewis-hay]]",
        "So the town where farmers once came on Thursdays for grain and cattle became, in the twentieth century, the "
        "town where readers come from all over the world for books, and it still keeps its place at the very edge of "
        "Wales.",
    ],
    cy=[
        "## Gerallt a’r archesgob",
        "I ganrif brysur y Gelli yn y bedwaredd ganrif ar bymtheg y perthyn y wlanen a’r dramffordd, ond roedd ei "
        "phobl wedi gweld ymwelwyr mawr ymhell cyn hynny. Yn 1188 croesodd yr Archesgob Baldwin a Gerallt Gymro, wrth "
        "deithio drwy Gymru i bregethu’r Groesgad, afon Gwy a phregethu yn y Gelli, cyn mynd ymlaen i Aberhonddu a "
        "phregethu yn Llanddew.[[cite:g02-gerald-hay-brecon]]",
        "Roedd eglwys gyntaf y Gelli wedi cael ei lle yn nhrefn newydd y Normaniaid. Pan roddodd William Revel eglwys "
        "y Santes Fair ‘yn y Gelli’ i briordy’r Benedictiaid yn Aberhonddu, roedd Bernard de Neufmarché, arglwydd yr "
        "holl dir hwn, yn bresennol yn ei chysegru.[[cite:f12a-lewis-hay]]",
        "## Y plasty ar y castell",
        "Ni syrthiodd y castell a gipiwyd gan Lywelyn ab Iorwerth a Llywelyn ap Gruffudd ill dau yn adfail yn unig. "
        "Yn nheyrnasiad Iago I daeth drwy briodas i Howel Gwyn o Drecastell, a chredir iddo godi ar ran o safle’r "
        "castell y plasty sy’n sefyll o hyd, yn null blynyddoedd olaf Elisabeth neu deyrnasiad Iago.[[cite:f12a-lewis-hay]]",
        "Wedi marw Mrs Gwyn yn 1702 gosodwyd y tŷ fesul ystafell i wahanol deuluoedd, ond erbyn 1849 roedd yn gartref i "
        "ŵr bonheddig unwaith eto. Felly daeth cadarnle’r Mers yn dŷ i deulu Cymreig, ac mae ei hen furiau a’r plasty "
        "mwy newydd yn sefyll gyda’i gilydd uwchben y dref hyd heddiw.[[cite:f12a-lewis-hay]]",
        "## Tref ar ei newydd wedd",
        "Yn 1841 roedd 2,160 o bobl yn y plwyf, 1,455 ohonynt yn y dref. Ysgrifennodd Lewis fod y Gelli wedi gwella’n "
        "fawr ac yn gyson o fewn y ganrif. Palmantwyd ei strydoedd a’u lledu mewn llawer man, symudwyd rhwystrau hyll, "
        "moderneiddiwyd hen dai a chodwyd rhai newydd hardd, yn eu plith westy a thŷ post gwych, y "
        "Swan.[[cite:f12a-lewis-hay]]",
        "Codwyd eglwys newydd fawr a dau dŷ marchnad newydd. Goleuwyd y strydoedd â nwy, a thrwy ymdrech ychydig o "
        "drigolion y dref sefydlwyd heddlu bach.[[cite:f12a-lewis-hay]]",
        "Ym mhen un stryd croesai pont afon Gwy, yn rhannol o garreg ac yn rhannol o bren. Daeth yn lle pont garreg "
        "hardd o saith bwa a sgubwyd ymaith gan lifogydd yn 1795, a chodwyd peth o’r hen bont i mewn i’r un newydd. "
        "Cymerid tollau arni dan ddeddf seneddol am naw deg ac wyth o flynyddoedd o Awst 1763.[[cite:f12a-lewis-hay]]",
        "Ychydig o werth i fasnach oedd yr afon ei hun. Dim ond wedi llifogydd mawr y gellid mordwyo Gwy ger y Gelli, a "
        "hynny dim ond gyda badau gwaelod gwastad, a gludai goed weithiau i lawr i Gas-gwent.[[cite:f12a-lewis-hay]]",
        "## Diwrnod marchnad a’r ffeiriau",
        "Safai’r Gelli yng nghanol gwlad amaethyddol fawr a ffrwythlon, lle mae tair sir yn cwrdd. Roedd digon o rawn "
        "a bwyd o bob math yn ei marchnad bob dydd Iau, ac yn nheyrnasiad Iago I bu ail farchnad ar ddydd Llun. "
        "Cynhelid ffeiriau poblogaidd i wartheg, moch a nwyddau haearn ar 17 Mai, yr ail ddydd Llun ym Mehefin, 12 Awst "
        "a 10 Hydref.[[cite:f12a-lewis-hay]]",
        "Gynt bu’r Gelli yn fwrdeistref drwy hen arfer. Dewisid ei beili bob blwyddyn yn llys lît arglwydd y faenor o "
        "hyd, er mai’r cyfan oedd ei ddyletswyddau erbyn dyddiau Lewis oedd dod o hyd i lety i filwyr a chasglu tollau’r "
        "farchnad a’r ffeiriau. Sefydlwyd llys sirol i fân ddyledion yn y dref yn 1847.[[cite:f12a-lewis-hay]]",
        "Felly daeth y dref lle deuai ffermwyr gynt ar ddydd Iau i brynu grawn a gwartheg, yn yr ugeinfed ganrif, yn "
        "dref lle daw darllenwyr o bob rhan o’r byd i chwilio am lyfrau, ac mae’n dal ei lle ar ffin eithaf Cymru.",
    ],
)

# ---------------------------------------------------------------- Llandeilo
ADD["town:town-llandeilo"] = dict(
    en=[
        "## The Court of the South",
        "Teilo’s three resting places are a story of the saint, but the town by his church grew great through its "
        "neighbour on the hill. Samuel Lewis wrote that Llandeilo owed all its old importance to Dinefwr, which he "
        "believed had first been raised as a royal palace by Rhodri the Great, king of all Wales. After Rhodri’s death "
        "in 877 the seat of the kings of the south was moved from Carmarthen to Dinefwr for greater safety, and in the "
        "tenth century a copy of the laws of Hywel Dda was kept there.[[cite:f12a-lewis-llandeilo]]",
        "In 1142, Lewis tells, Cadell ap Gruffudd, of the old royal line of the south, took the castle from the Normans "
        "and held it. About 1150 his brothers Rhys and Maredudd rebuilt the palace of their forefathers and made it "
        "stronger than it had ever been. Rhys, the Lord Rhys, made peace with Henry II, won back the lands of his "
        "family, and came home to Dinefwr laden with spoil and honour in war.[[cite:f12a-lewis-llandeilo]]",
        "## A Victory at Dinefwr",
        "The castle saw some of the great battles for the freedom of the south. Once an English army came by sea to "
        "Carmarthen and marched on Dinefwr to lay siege to it. Maredudd ab Owain and Maredudd ap Rhys, strengthened by "
        "troops sent by Llywelyn ap Gruffudd, met it in battle, and after one of the fiercest fights ever seen in that "
        "part of Wales they defeated it, with the loss of more than 2,000 of its men.[[cite:f12a-lewis-llandeilo]]",
        "## The Battle of Llandeilo Fawr, 1282",
        "In the last war of Llywelyn ap Gruffudd the men of the Tywi struck again. In June 1282 an English army set out "
        "from Dinefwr towards Carreg Cennen, which the Cymry had taken that spring. It held some 1,600 foot soldiers "
        "from the marcher lands of Cemais, Kidwelly and Llansteffan, about fifty horsemen, and the followers of William "
        "de Valence and of the Earl of Gloucester himself.[[cite:b3g-morris-llandeilo]]",
        "After a week of raiding the army came back towards Dinefwr carelessly, without scouts and loaded with loot. "
        "Near Llandeilo Fawr the Cymry fell on it all of a sudden from the hills and handled it very severely. The young "
        "William de Valence, son of the Earl of Pembroke, was killed with other knights. The Annales Cambriae give the "
        "day as 17 June, and the pay rolls of the army agree.[[cite:b3g-morris-llandeilo]]",
        "## The Town on the Hill",
        "By 1849 Llandeilo was one of the chief towns of the south. The parish held 5,471 people, 1,313 of them in the "
        "town, which stood on a rise above the right bank of the Tywi. A new road had been made through the churchyard "
        "in place of the old one, so steep that carriages could hardly pass, and the narrow old bridge built by "
        "Edwards, the famous Welsh bridge-builder, had been taken down for a handsome bridge of one "
        "arch.[[cite:f12a-lewis-llandeilo]]",
        "The town still drew its water from a pure spring in the churchyard, where Teilo was said to have baptised the "
        "first Christians of the valley. Its church of St Teilo was rebuilt on the same site in 1848–9, and in the wide "
        "parish there were seventeen chapels and fifteen Sunday schools.[[cite:f12a-lewis-llandeilo]]",
        "The market was held every Saturday, with seven fairs a year. The county’s quarter sessions met here and at "
        "Carmarthen in turn, in a modern town hall with the corn market beneath it, and the new railway from Llanelli "
        "ended here. So the town of Teilo’s monastery and the court of Deheubarth had become a busy county town of the "
        "Vale of Tywi.[[cite:f12a-lewis-llandeilo]]",
    ],
    cy=[
        "## Llys y De",
        "Hanes am y sant yw tri man gorffwys Teilo, ond drwy ei chymydog ar y bryn y tyfodd y dref wrth ei eglwys yn "
        "fawr. Ysgrifennodd Samuel Lewis fod Llandeilo yn ddyledus am ei holl hen bwysigrwydd i Ddinefwr, a godwyd "
        "gyntaf, yn ei farn ef, yn llys brenhinol gan Rodri Fawr, brenin Cymru gyfan. Wedi marw Rhodri yn 877 symudwyd "
        "sedd brenhinoedd y de o Gaerfyrddin i Ddinefwr er mwyn diogelwch, ac yn y ddegfed ganrif cedwid copi o "
        "gyfreithiau Hywel Dda yno.[[cite:f12a-lewis-llandeilo]]",
        "Yn 1142, medd Lewis, cipiodd Cadell ap Gruffudd, o hen linach frenhinol y de, y castell oddi ar y Normaniaid "
        "a’i ddal. Tua 1150 ailgododd ei frodyr Rhys a Maredudd lys eu cyndadau a’i wneud yn gryfach nag y bu erioed. "
        "Gwnaeth Rhys, yr Arglwydd Rhys, heddwch â Harri II, adennill tiroedd ei deulu, a dod adref i Ddinefwr yn "
        "llwythog o ysbail ac anrhydedd rhyfel.[[cite:f12a-lewis-llandeilo]]",
        "## Buddugoliaeth yn Ninefwr",
        "Gwelodd y castell rai o frwydrau mawr rhyddid y de. Unwaith daeth byddin Seisnig ar y môr i Gaerfyrddin a "
        "gorymdeithio ar Ddinefwr i warchae arno. Cyfarfu Maredudd ab Owain a Maredudd ap Rhys, wedi’u cryfhau gan "
        "filwyr a anfonwyd gan Lywelyn ap Gruffudd, â hi mewn brwydr, ac wedi un o’r ymladdfeydd ffyrnicaf a welwyd "
        "erioed yn y rhan honno o Gymru fe’i trechwyd, a chollwyd mwy na 2,000 o’i gwŷr.[[cite:f12a-lewis-llandeilo]]",
        "## Brwydr Llandeilo Fawr, 1282",
        "Yn rhyfel olaf Llywelyn ap Gruffudd trawodd gwŷr Tywi eto. Ym Mehefin 1282 cychwynnodd byddin Seisnig o "
        "Ddinefwr tua Charreg Cennen, a gipiwyd gan y Cymry y gwanwyn hwnnw. Roedd ynddi tua 1,600 o wŷr traed o "
        "diroedd y Mers yng Nghemais, Cydweli a Llansteffan, tua hanner cant o farchogion, a dilynwyr William de "
        "Valence ac Iarll Caerloyw ei hun.[[cite:b3g-morris-llandeilo]]",
        "Wedi wythnos o anrheithio daeth y fyddin yn ôl tua Dinefwr yn ddiofal, heb sgowtiaid ac yn llwythog o ysbail. "
        "Ger Llandeilo Fawr disgynnodd y Cymry arni’n sydyn o’r bryniau a’i thrin yn arw iawn. Lladdwyd y William de "
        "Valence ifanc, mab Iarll Penfro, gyda marchogion eraill. Mae Annales Cambriae yn rhoi’r dydd fel 17 Mehefin, "
        "ac mae rholiau tâl y fyddin yn cytuno.[[cite:b3g-morris-llandeilo]]",
        "## Y dref ar y bryn",
        "Erbyn 1849 roedd Llandeilo yn un o brif drefi’r de. Roedd 5,471 o bobl yn y plwyf, 1,313 ohonynt yn y dref, a "
        "safai ar godiad tir uwchben glan dde Tywi. Gwnaed ffordd newydd drwy’r fynwent yn lle’r hen un, a oedd mor "
        "serth fel mai prin y gallai cerbydau fynd heibio, a thynnwyd i lawr yr hen bont gul a gododd Edwards, yr "
        "adeiladwr pontydd Cymreig enwog, er mwyn codi pont hardd o un bwa.[[cite:f12a-lewis-llandeilo]]",
        "Cymerai’r dref ei dŵr o hyd o ffynnon bur yn y fynwent, lle dywedid i Teilo fedyddio Cristnogion cyntaf y "
        "dyffryn. Ailgodwyd ei heglwys, eglwys Teilo, ar yr un safle yn 1848–9, ac yn y plwyf eang roedd dau ar bymtheg "
        "o gapeli a phymtheg ysgol Sul.[[cite:f12a-lewis-llandeilo]]",
        "Cynhelid y farchnad bob dydd Sadwrn, gyda saith ffair y flwyddyn. Cyfarfyddai sesiynau chwarter y sir yma ac "
        "yng Nghaerfyrddin bob yn ail, mewn neuadd dref fodern â’r farchnad ŷd oddi tani, ac yma y daeth y rheilffordd "
        "newydd o Lanelli i ben. Felly roedd tref mynachlog Teilo a llys Deheubarth wedi dod yn dref sirol brysur yn "
        "Nyffryn Tywi.[[cite:f12a-lewis-llandeilo]]",
    ],
)

# ---------------------------------------------------------------- sources, last six pages
_c("f12a-lewis-llanallgo", _LS, "Llanallgo (Llan-Allgof), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish of 384 people in 1841 on the coast of Twrcelyn, its church founded by St Allgo, son of Caw, about the "
    "beginning of the seventh century; the great band of limestone from Flintshire by the Great Orme and under the "
    "bay of Beaumaris ends at Moelfre, where there are extensive quarries of clouded or variegated marble, prized "
    "for its colours and high polish and sent to all parts of Britain for mantelpieces and ornamental statuary; "
    "quarries of black and grey marble gave stone for the pier and lighthouse at Holyhead; the church a small but "
    "handsome cross-shaped building with fragments of old stained glass in its east window, thoroughly repaired in "
    "1831; near it St Allgo’s well, whose waters were once honoured for cures, and Capel Ffynnon, the chapel of the "
    "well, against the west front of the church; Capel Lligwy once belonged to this church; places of worship for "
    "Independents and Calvinistic Methodists; a Church school, a British school of 1845 in Llaneugrad, and two Sunday "
    "schools.",
    "Plwyf o 384 o bobl yn 1841 ar arfordir Twrcelyn, a’i eglwys wedi’i sefydlu gan Allgo, mab Caw, tua dechrau’r "
    "seithfed ganrif; mae’r llain fawr o galchfaen o Sir y Fflint heibio i’r Gogarth a than fae Biwmares yn dod i ben "
    "ym Moelfre, lle mae chwareli helaeth o farmor cymylog neu amryliw, a brisir am ei liwiau a’i sglein uchel ac a "
    "anfonir i bob rhan o Brydain i wneud silffoedd ben tân a cherfluniau addurnol; rhoddodd chwareli marmor du a "
    "llwyd garreg i bier a goleudy Caergybi; mae’r eglwys yn adeilad bach ond hardd ar ffurf croes gyda darnau o hen "
    "wydr lliw yn ei ffenestr ddwyreiniol, a atgyweiriwyd yn drwyadl yn 1831; gerllaw mae ffynnon Allgo, y parchwyd "
    "ei dyfroedd gynt am iacháu, a Chapel Ffynnon, capel y ffynnon, wrth dalcen gorllewinol yr eglwys; perthynai "
    "Capel Lligwy i’r eglwys hon gynt; addoldai’r Annibynwyr a’r Methodistiaid Calfinaidd; ysgol Eglwys, ysgol "
    "Frutanaidd o 1845 yn Llaneugrad, a dwy ysgol Sul."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp473-478")

_c("f12a-dickens-shipwreck", ("Dickens, The Uncommercial Traveller", "Dickens, The Uncommercial Traveller"),
   "The Uncommercial Traveller, chapter II: The Shipwreck",
   ("Charles Dickens, The Uncommercial Traveller (first collected 1861; edition of 1890, Internet Archive)",
    "Charles Dickens, The Uncommercial Traveller (casglwyd gyntaf 1861; argraffiad 1890, Internet Archive)"),
   ("Dickens visited the shore and church at Llanallgo near Moelfre about two months after the wreck of the Royal "
    "Charter, at Christmas; divers were still lifting the gold, of which about £300,000 of £350,000 had been "
    "recovered; quarrymen and fishermen had run to the shore with their clergyman; he had come to see the clergyman "
    "who had buried many scores of the shipwrecked people and opened his house and heart to their friends; forty-four "
    "of the drowned lay in the little church at one time, and he examined clothing and marks for hours to identify "
    "them, helped by his wife and two sisters-in-law; 145 bodies lay in the churchyard, the unknown buried four to a "
    "grave, each numbered in a register, the known buried singly, and some taken up and buried again in private "
    "graves, with the service read a second time; neighbours handy with tools made coffins all day and on Sundays; "
    "the people were none the richer, for it was the herring season; his brother, clergyman of two neighbouring "
    "parishes, also helped; Dickens wrote that he read more of the New Testament in his face in five minutes than in "
    "all the sermons of his life; the clergyman is named as the Rev. Stephen Roose Hughes of Llanallgo, near Moelfre.",
    "Ymwelodd Dickens â’r traeth a’r eglwys yn Llanallgo ger Moelfre tua deufis wedi llongddrylliad y Royal Charter, "
    "adeg y Nadolig; roedd deifwyr yn dal i godi’r aur, ac roedd tua £300,000 o £350,000 wedi’i adfer; roedd "
    "chwarelwyr a physgotwyr wedi rhedeg i’r traeth gyda’u clerigwr; daeth i weld y clerigwr a oedd wedi claddu "
    "ugeiniau lawer o’r bobl a foddwyd ac agor ei dŷ a’i galon i’w perthnasau; gorweddai pedwar deg a phedwar o’r "
    "boddedigion yn yr eglwys fach ar un adeg, a bu’n archwilio dillad ac olion am oriau i’w hadnabod, gyda chymorth "
    "ei wraig a’i ddwy chwaer-yng-nghyfraith; gorweddai 145 o gyrff yn y fynwent, y rhai anhysbys wedi’u claddu "
    "bedwar ym mhob bedd, pob un wedi’i rifo mewn cofrestr, y rhai a adwaenid wedi’u claddu ar eu pennau eu hunain, a "
    "rhai wedi’u codi a’u hailgladdu mewn beddau preifat, a’r gwasanaeth yn cael ei ddarllen eilwaith; gwnaeth "
    "cymdogion a oedd yn hwylus ag offer eirch drwy’r dydd ac ar y Sul; nid oedd y bobl ddim cyfoethocach, gan mai "
    "tymor y penwaig ydoedd; helpodd ei frawd, clerigwr dau blwyf cyfagos, hefyd; ysgrifennodd Dickens iddo ddarllen "
    "mwy o’r Testament Newydd yn ei wyneb mewn pum munud nag yn holl bregethau ei oes; enwir y clerigwr fel y Parch. "
    "Stephen Roose Hughes o Lanallgo, ger Moelfre."),
   "https://archive.org/details/uncommercialtrav00dick_0")

_c("f12a-lewis-merthyr", _LS, "Merthyr-Tydfil, in A Topographical Dictionary of Wales", _LEWIS,
   ("In 1830 the four great Merthyr works had twenty-seven furnaces in blast and made 66,500 tons of iron, using 500,000 tons of coal, 280,000 of ironstone and more than 100,000 of limestone, and besides the iron exported at least 10,000 tons were used at the works for tram plates, wheels, castings and bar iron for tools; the Dowlais Iron Company, which employs from 5,000 to 6,000 men, has built a large market place at Dowlais; a "
    "mechanics’ institute was founded at Dowlais in 1829, with weekly lectures chiefly on mineralogy and metallurgy, "
    "and a tradesmen’s and workmen’s library begun in 1845; in 1830 the Dowlais works of Sir Josiah John Guest and "
    "Company had nine furnaces in blast and employed 3,500 people, the most of any Merthyr works; in the year to 31 "
    "January 1840, 45,218 tons of iron came down the Glamorganshire canal from Dowlais, the most of the four great "
    "works; in 1846 and 1847 the town was more prosperous than ever before, and Dowlais had nineteen blast furnaces.",
    "Yn 1830 roedd gan bedwar gwaith mawr Merthyr saith ffwrnais ar hugain ar waith a gwnaethant 66,500 tunnell o haearn, gan ddefnyddio 500,000 tunnell o lo, 280,000 o fwyn haearn a mwy na 100,000 o galchfaen, a heblaw’r haearn a allforid defnyddid o leiaf 10,000 tunnell yn y gweithfeydd i blatiau tram, olwynion, castinau a barrau haearn i offer; mae Cwmni Haearn Dowlais, sy’n cyflogi rhwng 5,000 a 6,000 o ddynion, wedi codi lle marchnad mawr yn Nowlais; "
    "sefydlwyd sefydliad y gweithwyr yn Nowlais yn 1829, gyda darlithoedd wythnosol yn bennaf ar fwynoleg a "
    "meteleg, a dechreuwyd llyfrgell i grefftwyr a gweithwyr yn 1845; yn 1830 roedd gan waith Dowlais Syr Josiah "
    "John Guest a’i Gwmni naw ffwrnais ar waith ac roedd yn cyflogi 3,500 o bobl, y nifer mwyaf o holl weithfeydd "
    "Merthyr; yn y flwyddyn hyd 31 Ionawr 1840 daeth 45,218 tunnell o haearn i lawr camlas Morgannwg o Ddowlais, y "
    "mwyaf o’r pedwar gwaith mawr; yn 1846 ac 1847 roedd y dref yn fwy llewyrchus nag erioed, ac roedd gan Ddowlais "
    "bedair ar bymtheg o ffwrneisi chwyth."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp196-213")

_c("f12a-lewis-holyhead", _LS, "Holyhead (Caer-Gybi), in A Topographical Dictionary of Wales", _LEWIS,
   ("On the summit of a mountain about three miles from the town are the remains of an ancient military post, a round "
    "tower and walls in places eight feet high, called Caer Twr, thought by some antiquaries Roman, and the mountain "
    "is called Pen Caer Gybi; in 1825 several gold coins of the Emperor Constantine were found in fine condition on "
    "a hill near Holyhead, one kept by the Marquess of Anglesey; a nearly perfect cromlech on Trefignath farm; the "
    "churchyard walls mark a Roman station, an oblong 220 by 130 feet with walls six feet thick and seventeen high; "
    "South Stack lighthouse was raised by Trinity House under Captain Evans in 1808 on an isolated rock parted from "
    "the land by a chasm ninety feet wide; at first he crossed in a box or cradle running on ropes, used for five "
    "years, then a rope bridge was used for fifteen years without a single accident, and in 1827 a suspension chain "
    "bridge of 110 feet span was hung over the sound on two pillars of stone from the Moelfre quarries, its timber "
    "platform five feet wide and seventy feet above high water; in the forty years before 1808 seventy-three vessels "
    "were lost on this coast, and very few since; the Head is worn into great caverns, one called the ‘Parliament "
    "House’, reached only by boat at half ebb, with receding arches on lofty pillars of rock; gulls, razorbills, "
    "guillemots, ravens, cormorants and herons shelter in the caves and the peregrine haunts the highest crags.",
    "Ar ben mynydd tua thair milltir o’r dref mae gweddillion hen safle milwrol, tŵr crwn a muriau hyd at wyth "
    "troedfedd o uchder mewn mannau, a elwir Caer Twr, y tybia rhai hynafiaethwyr ei fod yn Rhufeinig, a gelwir y "
    "mynydd yn Ben Caer Gybi; yn 1825 cafwyd sawl darn aur o eiddo’r Ymerawdwr Cystennin mewn cyflwr da ar fryn ger "
    "Caergybi, ac un yn eiddo i Ardalydd Môn; cromlech bron yn berffaith ar fferm Trefignath; mae muriau’r fynwent "
    "yn nodi gorsaf Rufeinig, petryal 220 wrth 130 troedfedd â muriau chwe throedfedd o drwch a dwy ar bymtheg o "
    "uchder; codwyd goleudy Ynys Lawd gan Trinity House dan y Capten Evans yn 1808 ar graig unig wedi’i gwahanu oddi "
    "wrth y tir gan agendor naw deg troedfedd o led; ar y dechrau croesai mewn bocs neu grud yn rhedeg ar raffau, a "
    "ddefnyddiwyd am bum mlynedd, yna defnyddiwyd pont raffau am bymtheng mlynedd heb un ddamwain, ac yn 1827 "
    "crogwyd pont gadwyn o 110 troedfedd dros y swnt ar ddwy golofn o garreg o chwareli Moelfre, a’i llawr pren bum "
    "troedfedd o led a deg troedfedd a thrigain uwchben y penllanw; yn y deugain mlynedd cyn 1808 collwyd "
    "saith deg a thri o longau ar yr arfordir hwn, ac ychydig iawn wedyn; mae’r Pen wedi’i dreulio’n ogofâu mawr, "
    "un a elwir y ‘Parliament House’, na ellir ei chyrraedd ond mewn cwch ar hanner trai, gyda bwâu’n cilio ar "
    "golofnau uchel o graig; mae gwylanod, llursod, gwylogod, cigfrain, mulfrain a chrehyrod yn cysgodi yn yr "
    "ogofâu ac mae’r hebog tramor yn mynychu’r creigiau uchaf."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp418-430")

_c("f12a-bbc-manics", ("BBC Wales Music", "BBC Wales Music"), "Manic Street Preachers biography (last updated 17 November 2008)",
   ("BBC Wales Music", "BBC Wales Music"),
   ("From Blackwood by way of Swansea University; inspired by the Clash and moved by the defeat of the miners; after "
    "the self-financed single Suicide Alley the band moved to London, where Bob Stanley, then writing for Melody "
    "Maker, released their demos as the New Art Riot EP in June 1990, and Philip Hall became their publicist and "
    "co-manager; Heavenly released Motown Junk early in 1991, followed by You Love Us; in May 1991 they signed to "
    "Sony; the debut album Generation Terrorists came out in February 1992 and sold 250,000 copies worldwide, Richey "
    "saying the band wanted to sign to the biggest record label in the world and make a debut album that would sell "
    "twenty million; their first American tour followed, with singles such as Slash ’N’ Burn and Motorcycle "
    "Emptiness; Gold Against the Soul came out in June 1993 with La Tristesse Durera (Scream to a Sigh) and From "
    "Despair to Where; after The Holy Bible they toured Europe with Therapy? and Suede and played a series of shows "
    "at the London Astoria in December 1994, their last live appearance as a four-piece, Nicky Wire saying ‘We’ll "
    "never be that good again’; the Manics paved the way for a resurgence of guitar bands in Wales, taking the "
    "clichés of the press so that the bands of Cool Cymru would be taken more seriously; Everything Must Go (1996) "
    "went double platinum with four top ten singles; two Brit Awards followed; The Masses Against the Classes, recorded in 1999, reached number one, helped by a new year event at Cardiff’s Millennium Stadium; the greatest hits Forever Delayed appeared in October 2002; Send Away the Tigers (2007) was their best album for over a decade; the NME gave them its 2008 God Like Geniuses award; the band have proved again and again to be natural born survivors.",
    "O’r Coed-duon drwy Brifysgol Abertawe; wedi’u hysbrydoli gan y Clash ac wedi’u cynhyrfu gan drechu’r glowyr; "
    "wedi’r sengl Suicide Alley a dalwyd ganddynt eu hunain symudodd y band i Lundain, lle rhyddhaodd Bob Stanley, a "
    "ysgrifennai i Melody Maker bryd hynny, eu demos fel yr EP New Art Riot ym Mehefin 1990, a daeth Philip Hall yn "
    "gyhoeddusrwydd ac yn gyd-reolwr iddynt; rhyddhaodd Heavenly Motown Junk yn gynnar yn 1991, ac yna You Love Us; ym "
    "Mai 1991 arwyddasant â Sony; daeth yr albwm cyntaf Generation Terrorists allan yn Chwefror 1992 a gwerthu "
    "250,000 o gopïau drwy’r byd, a Richey yn dweud bod y band am arwyddo â’r label recordiau mwyaf yn y byd a "
    "gwneud albwm cyntaf a werthai ugain miliwn; dilynodd eu taith gyntaf yn America, gyda senglau fel Slash ’N’ "
    "Burn a Motorcycle Emptiness; daeth Gold Against the Soul allan ym Mehefin 1993 gyda La Tristesse Durera (Scream "
    "to a Sigh) a From Despair to Where; wedi The Holy Bible aethant ar daith yn Ewrop gyda Therapy? a Suede a "
    "chwarae cyfres o gyngherddau yn yr Astoria yn Llundain yn Rhagfyr 1994, eu hymddangosiad byw olaf fel pedwar, a "
    "Nicky Wire yn dweud ‘We’ll never be that good again’; agorodd y Manics y ffordd i adfywiad bandiau gitâr yng "
    "Nghymru, gan gymryd ystrydebau’r wasg fel y byddai bandiau Cŵl Cymru yn cael eu cymryd o ddifrif; aeth "
    "Everything Must Go (1996) yn blatinwm dwbl gyda phedair sengl yn y deg uchaf; dilynodd dwy Wobr Brit; aeth The Masses Against the Classes, a recordiwyd yn 1999, i rif un, gyda help digwyddiad y flwyddyn newydd yn Stadiwm y Mileniwm yng Nghaerdydd; ymddangosodd y casgliad Forever Delayed yn Hydref 2002; Send Away the Tigers (2007) oedd eu halbwm gorau ers dros ddegawd; rhoddodd yr NME eu gwobr God Like Geniuses 2008 iddynt; mae’r band wedi profi dro ar ôl tro eu bod yn oroeswyr wrth reddf."),
   "https://www.bbc.co.uk/wales/music/sites/manic-street-preachers/pages/biography.shtml")

_c("f12a-pompidou-lovegrove", ("Centre Pompidou", "Centre Pompidou"), "Ross Lovegrove, designer",
   ("Centre Pompidou, Paris, collection biography", "Centre Pompidou, Paris, bywgraffiad y casgliad"),
   ("Born in Cardiff in 1958; made his name designing Walkmans for Sony at Frog Design in Germany and working on "
    "Apple computers; in-house designer at Knoll International in Paris from 1984 to 1987; back in London in 1986, "
    "he opened Studio X in Notting Hill in 1990; in 1990 his Eye Camera already had a biomorphic form fitted to the "
    "body; after the Go Chair (1998), the Supernatural chair (2005) made known his approach, which he calls ‘organic "
    "essentialism’, placing him in the line of Eero Saarinen and Charles Eames; a pioneer of digital tools in design, "
    "his Ty Nant bottle of 1999, shaped by the rippling movement of water, was one of the first industrial products "
    "designed digitally; from 2006 he urged solar power for cars (the Swarovski Crystal Aerospace Car); the "
    "carbon-fibre Ginkgo Table (2007) follows the leaf of the ginkgo; the stacking aluminium Diatom chair (2014, "
    "Moroso) draws on car technology and on diatoms; since 2012 he has worked for Renault on the Twin’Z concept car; he was one of the first designers to use simulation software and digital tools from architecture, close to Zaha Hadid, whom he calls an ‘organic architect’; the LiquidKristal Pavilion (2012, with Alisa Andrasek) is a parametric architecture of glass that becomes an immersive environment; his lights for Artemide become environments of light.",
    "Ganed yng Nghaerdydd yn 1958; gwnaeth ei enw yn dylunio Walkmans i Sony yn Frog Design yn yr Almaen ac yn "
    "gweithio ar gyfrifiaduron Apple; dylunydd mewnol yn Knoll International ym Mharis o 1984 i 1987; yn ôl yn "
    "Llundain yn 1986, agorodd Studio X yn Notting Hill yn 1990; yn 1990 roedd gan ei Eye Camera eisoes ffurf "
    "fiomorffig yn ffitio’r corff; wedi’r Go Chair (1998), gwnaeth y gadair Supernatural (2005) ei ddull yn hysbys, "
    "a eilw ef yn ‘hanfodaeth organig’, gan ei osod yn llinach Eero Saarinen a Charles Eames; yn arloeswr offer "
    "digidol mewn dylunio, roedd ei botel Tŷ Nant o 1999, ar lun symudiad crychlyd dŵr, yn un o’r cynhyrchion "
    "diwydiannol cyntaf a ddyluniwyd yn ddigidol; o 2006 anogodd ynni’r haul i geir (Swarovski Crystal Aerospace "
    "Car); mae’r Ginkgo Table (2007) o ffibr carbon yn dilyn deilen y ginkgo; mae cadair Diatom (2014, Moroso) o "
    "alwminiwm yn tynnu ar dechnoleg ceir ac ar ddiatomau; ers 2012 bu’n gweithio i Renault ar y car cysyniad Twin’Z; roedd ymhlith y dylunwyr cyntaf i ddefnyddio meddalwedd efelychu ac offer digidol o bensaernïaeth, yn agos at Zaha Hadid, a eilw ef yn ‘bensaer organig’; mae’r LiquidKristal Pavilion (2012, gydag Alisa Andrasek) yn bensaernïaeth baramedrig o wydr sy’n troi’n amgylchedd trochol; mae ei oleuadau i Artemide yn troi’n amgylcheddau o oleuni."),
   "https://www.centrepompidou.fr/en/ressources/personne/coXkRRK")

_c("f12a-tynant-bottle", ("Tŷ Nant", "Tŷ Nant"), "The Bottle; Tŷ Nant by Ross Lovegrove",
   ("Tŷ Nant, Welsh natural mineral water, company website", "Tŷ Nant, dŵr mwynol naturiol o Gymru, gwefan y cwmni"),
   ("Tŷ Nant was launched in 1989 in a cobalt blue bottle; the award-winning bottle designed by the Welsh-born "
    "designer Ross Lovegrove, asymmetrical, with an undulating ripple design evoking the hypnotic motion of flowing "
    "water, was launched at Harrods in December 2001 and ‘rewrote the rules of bottle design’; it won Best Overall "
    "Concept at the 2002 Bottled Water World Design Awards and a 2002 Créer packaging award in Paris, and in 2003 "
    "Arena magazine voted it the eighth coolest object in the world.",
    "Lansiwyd Tŷ Nant yn 1989 mewn potel las cobalt; lansiwyd y botel a enillodd wobrau, a ddyluniwyd gan y dylunydd "
    "o Gymro Ross Lovegrove, yn anghymesur, â chynllun crychlyd tonnog sy’n dwyn i gof symudiad hudol dŵr yn llifo, "
    "yn Harrods yn Rhagfyr 2001, ac ‘ailysgrifennodd reolau dylunio poteli’; enillodd y Cysyniad Gorau yng Ngwobrau "
    "Dylunio Byd Dŵr Potel 2002 a gwobr becynnu Créer 2002 ym Mharis, ac yn 2003 pleidleisiodd cylchgrawn Arena mai "
    "hi oedd yr wythfed peth mwyaf cŵl yn y byd."),
   "https://tynant.com/?p=54")

_c("f12a-lovegrove-story", ("Ross Lovegrove studio", "Stiwdio Ross Lovegrove"), "Story: About Ross Lovegrove",
   ("Ross Lovegrove, official website (biography and awards)", "Ross Lovegrove, gwefan swyddogol (bywgraffiad a gwobrau)"),
   ("In 1993 he curated the Design Museum London’s first permanent design collection; he was the first designer to "
    "present at TED Global; among his awards are the George Nelson Award and the Médaille de la Ville de Paris "
    "(1998), Royal Designer for Industry of the Royal Society of Arts (2004), the World Technology Prize (2005), the "
    "Vogue Traveller Ecology Prize for his Solar Tree at the MAK in Vienna (2007), the Designboom Lifetime "
    "Achievement Award (2018) and the Mark Wilkinson Award for Lifetime Achievement (2021).",
    "Yn 1993 curadodd gasgliad dylunio parhaol cyntaf yr Amgueddfa Ddylunio yn Llundain; ef oedd y dylunydd cyntaf i "
    "gyflwyno yn TED Global; ymhlith ei wobrau mae Gwobr George Nelson a Médaille de la Ville de Paris (1998), "
    "Dylunydd Brenhinol i Ddiwydiant y Gymdeithas Gelfyddydau Frenhinol (2004), Gwobr Technoleg y Byd (2005), Gwobr "
    "Ecoleg Vogue Traveller am ei Goeden Haul yn y MAK yn Fienna (2007), Gwobr Oes Designboom (2018) a Gwobr Mark "
    "Wilkinson am Gyfraniad Oes (2021)."),
   "https://rosslovegrove.com/story")

_c("f12a-nation-stiwt", ("Nation.Cymru", "Nation.Cymru"), "Miners’ legacy lives on as historic theatre turns 100 (5 September 2026)",
   ("Nation.Cymru", "Nation.Cymru"),
   ("The Stiwt Theatre in Rhosllannerchrugog opened in September 1926; its name comes from Miners’ Institute, Plas "
    "Mwynwyr; it was paid for by the Miners’ Welfare Organisation, which levied a penny on every ton of coal raised, "
    "and local miners gave two pence a week towards it from 1924 to 1926; it was a social, educational and cultural "
    "centre as well as a stage; it closed in 1977 and fell into disrepair, and under threat of demolition local "
    "people campaigned to save it and raised money for its restoration; it reopened in September 1996 and is listed "
    "Grade II; its centenary was marked in September 2026 by the bilingual production In A Hundred Years / Ymhen Can "
    "Mlynedd, with Rhos Male Voice Choir, Cantorion Rhos, Theatr Ifanc and Lleisiau Lannerch; the producer Bethan "
    "Jones, whose mother Nancy was in the Save the Stiwt campaign, quoted the saying ‘Rhos is a people not a place’.",
    "Agorodd Theatr y Stiwt yn Rhosllannerchrugog ym Medi 1926; daw ei henw o Miners’ Institute, Plas Mwynwyr; talwyd "
    "amdani gan Gymdeithas Les y Glowyr, a godai geiniog ar bob tunnell o lo a gloddid, a rhoddai glowyr lleol ddwy "
    "geiniog yr wythnos tuag ati o 1924 i 1926; roedd yn ganolfan gymdeithasol, addysgol a diwylliannol yn ogystal â "
    "llwyfan; caeodd yn 1977 a dirywio, a than fygythiad ei dymchwel ymgyrchodd pobl leol i’w hachub a chodi arian i’w "
    "hadfer; ailagorodd ym Medi 1996 ac mae’n adeilad rhestredig Gradd II; nodwyd ei chanmlwyddiant ym Medi 2026 gan "
    "y cynhyrchiad dwyieithog In A Hundred Years / Ymhen Can Mlynedd, gyda Chôr Meibion Rhos, Cantorion Rhos, Theatr "
    "Ifanc a Lleisiau Lannerch; dyfynnodd y cynhyrchydd Bethan Jones, yr oedd ei mam Nancy yn ymgyrch Achub y Stiwt, y "
    "dywediad ‘Pobl yw Rhos, nid lle’."),
   "https://nation.cymru/culture/miners-legacy-lives-on-as-historic-theatre-turns-100/")

_c("f12a-lewis-ruabon", _LS, "Ruabon (Rhiw-Abon), in A Topographical Dictionary of Wales", _LEWIS,
   ("The parish had 11,292 people in 1841, its population having greatly increased in the last twenty years; it "
    "takes in an important part of the Denbighshire coal tract, whose chief seam is here nine feet thick, and its "
    "coal and iron ore have brought many works; throughout the parish are numerous collieries selling coal to the "
    "country round, employing a large population; at Rhos-Llanerchrugog, four miles north-west of Ruabon village, "
    "is a separate incumbency formed under the act of 6 and 7 Victoria, in the gift of the Crown and the Bishop of "
    "St Asaph in turn; in the parish are places of worship for General and Particular Baptists, Calvinistic "
    "Methodists, Independents, and Primitive and Wesleyan Methodists.",
    "Roedd 11,292 o bobl yn y plwyf yn 1841, a’r boblogaeth wedi cynyddu’n fawr yn yr ugain mlynedd diwethaf; mae’n "
    "cynnwys rhan bwysig o faes glo Sir Ddinbych, y mae ei brif wythïen yma yn naw troedfedd o drwch, ac mae ei lo a’i "
    "fwyn haearn wedi dod â llawer o weithfeydd; drwy’r plwyf mae llu o lofeydd yn gwerthu glo i’r wlad o gwmpas, yn "
    "cyflogi poblogaeth fawr; yn Rhosllannerchrugog, bedair milltir i’r gogledd-orllewin o bentref Rhiwabon, mae "
    "bywoliaeth ar wahân a ffurfiwyd dan ddeddf 6 a 7 Victoria, yn rhodd y Goron ac Esgob Llanelwy bob yn ail; yn y "
    "plwyf mae addoldai’r Bedyddwyr Cyffredinol a Neilltuol, y Methodistiaid Calfinaidd, yr Annibynwyr, a’r "
    "Methodistiaid Cyntefig a Wesleaidd."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp356-368")

# ---------------------------------------------------------------- Moelfre
ADD["town:town-moelfre"] = dict(
    en=[
        "## The Rector of Llanallgo",
        "The Morris brothers made the neighbourhood famous for learning, but in 1859 it became famous for kindness. "
        "When the Royal Charter broke up on the rocks, the quarrymen and fishermen of the district ran down to the "
        "shore through the storm, and their clergyman with them. He was Stephen Roose Hughes, rector of "
        "Llanallgo.[[cite:f12a-dickens-shipwreck]]",
        "Charles Dickens came to see him at Christmas, about two months after the wreck. He had heard, he wrote, of "
        "a clergyman who had buried many scores of the shipwrecked people, who had opened his house and his heart to "
        "their grieving friends, and who had given himself for weeks to the dead and to those who mourned them. Out on "
        "the shore the divers were still at work, and of some £350,000 of gold on board, about £300,000 had already "
        "been brought up.[[cite:f12a-dickens-shipwreck]]",
        "## The Little Church and Its Register",
        "Forty-four of the drowned lay in the little church of Llanallgo at one time. The rector worked among them for "
        "hours, alone, looking at their clothes, cutting off buttons and locks of hair, studying faces and comparing "
        "them with the letters that families sent him, so that the lost could be known and named. His wife and her two "
        "sisters came often to help, and when a mother or sister arrived from far away they would lead her gently to "
        "the place.[[cite:f12a-dickens-shipwreck]]",
        "In the churchyard lay 145 of the dead. Those who could not be named he buried four to a grave, giving each a "
        "number in a register and putting the same number on the coffin and over the grave. Those who were known he "
        "buried singly. When relatives came later and found their own in his register, he raised them and buried them "
        "again in a grave of their own, and read the service a second time.[[cite:f12a-dickens-shipwreck]]",
        "The whole parish helped. Neighbours who were handy with tools made coffins all day long, Sundays too, and the "
        "rector’s brother, clergyman of two parishes near by, shared the work. The people were none the richer for the "
        "wreck: it came in the herring season, and no one could cast nets for fish while the sea was giving up the "
        "dead. Dickens wrote that he read more of the New Testament in the rector’s face in five minutes than in all "
        "the sermons of his life.[[cite:f12a-dickens-shipwreck]]",
        "## The Marble of Moelfre",
        "The rocks that broke the Royal Charter had long given Moelfre its living. In 1849 Samuel Lewis described how the "
        "great band of limestone that runs from Flintshire past the Great Orme and under the bay of Beaumaris comes to "
        "an end at Moelfre. Here were large quarries of clouded or many-coloured marble, prized for its colours and the "
        "high polish it would take.[[cite:f12a-lewis-llanallgo]]",
        "It was sent to many parts of Britain for mantelpieces and carved ornaments, and other quarries in the parish, "
        "of black and grey marble, had given stone for the pier and lighthouse at Holyhead.[[cite:f12a-lewis-llanallgo]]",
        "## Allgo’s Church and Well",
        "The small parish of Llanallgo then had 384 people. Its church was small but handsome and shaped like a cross, "
        "with fragments of old stained glass in the east window, and it had been thoroughly repaired in 1831. Near it "
        "was Ffynnon Allgo, the saint’s well, whose waters had once been honoured for their cures, and against the west "
        "end of the church stood Capel Ffynnon, the chapel of the well, where the pilgrims of old had "
        "prayed.[[cite:f12a-lewis-llanallgo]]",
        "The Independents and the Calvinistic Methodists had their chapels in the parish, and there were a church school "
        "and two Sunday schools. So the church that the son of Caw founded became, twelve centuries later, the place "
        "where a Welsh rector and his people cared for strangers from the sea, and Moelfre’s lifeboat crews have kept "
        "that same spirit ever since.[[cite:f12a-lewis-llanallgo]]",
    ],
    cy=[
        "## Rheithor Llanallgo",
        "Gwnaeth y Morysiaid yr ardal yn enwog am ddysg, ond yn 1859 daeth yn enwog am garedigrwydd. Pan dorrodd y "
        "Royal Charter yn ddarnau ar y creigiau, rhedodd chwarelwyr a physgotwyr yr ardal i lawr i’r traeth drwy’r "
        "storm, a’u clerigwr gyda hwy. Stephen Roose Hughes oedd hwnnw, rheithor Llanallgo.[[cite:f12a-dickens-shipwreck]]",
        "Daeth Charles Dickens i’w weld adeg y Nadolig, tua deufis wedi’r llongddrylliad. Roedd wedi clywed, meddai, am "
        "glerigwr a oedd wedi claddu ugeiniau lawer o’r bobl a foddwyd, a oedd wedi agor ei dŷ a’i galon i’w "
        "perthnasau galarus, ac a oedd wedi rhoi ei hun am wythnosau i’r meirw ac i’r rhai a alarai amdanynt. Allan ar y "
        "traeth roedd y deifwyr wrth eu gwaith o hyd, ac o ryw £350,000 o aur ar fwrdd y llong, roedd tua £300,000 "
        "eisoes wedi’i godi.[[cite:f12a-dickens-shipwreck]]",
        "## Yr eglwys fach a’i chofrestr",
        "Gorweddai pedwar deg a phedwar o’r boddedigion yn eglwys fach Llanallgo ar un adeg. Gweithiai’r rheithor yn eu "
        "plith am oriau, ar ei ben ei hun, yn edrych ar eu dillad, yn torri botymau a chudynnau gwallt, yn astudio "
        "wynebau ac yn eu cymharu â’r llythyrau a anfonai teuluoedd ato, fel y gellid adnabod ac enwi’r colledig. Deuai "
        "ei wraig a’i dwy chwaer yn aml i helpu, a phan gyrhaeddai mam neu chwaer o bell fe’i harweinient yn dyner at y "
        "fan.[[cite:f12a-dickens-shipwreck]]",
        "Yn y fynwent gorweddai 145 o’r meirw. Y rhai na ellid eu henwi a gladdodd bedwar ym mhob bedd, gan roi rhif i "
        "bob un mewn cofrestr a gosod yr un rhif ar yr arch a thros y bedd. Y rhai a adwaenid a gladdodd ar eu pennau eu "
        "hunain. Pan ddeuai perthnasau wedyn a chael hyd i’w hanwyliaid yn ei gofrestr, codai hwy a’u claddu eto mewn "
        "bedd iddynt eu hunain, a darllen y gwasanaeth eilwaith.[[cite:f12a-dickens-shipwreck]]",
        "Helpodd y plwyf cyfan. Gwnaeth cymdogion a oedd yn hwylus ag offer eirch drwy’r dydd, ar y Sul hefyd, a "
        "rhannodd brawd y rheithor, clerigwr dau blwyf cyfagos, y gwaith. Nid oedd y bobl ddim cyfoethocach o’r "
        "llongddrylliad: daeth yn nhymor y penwaig, ac ni allai neb fwrw rhwydi am bysgod tra oedd y môr yn rhoi’r "
        "meirw i fyny. Ysgrifennodd Dickens iddo ddarllen mwy o’r Testament Newydd yn wyneb y rheithor mewn pum munud "
        "nag yn holl bregethau ei oes.[[cite:f12a-dickens-shipwreck]]",
        "## Marmor Moelfre",
        "Roedd y creigiau a dorrodd y Royal Charter wedi rhoi bywoliaeth i Foelfre ers tro. Yn 1849 disgrifiodd Samuel "
        "Lewis sut y daw’r llain fawr o galchfaen sy’n rhedeg o Sir y Fflint heibio i’r Gogarth a than fae Biwmares i "
        "ben ym Moelfre. Yma roedd chwareli mawr o farmor cymylog neu amryliw, a brisid am ei liwiau a’r sglein uchel a "
        "gymerai.[[cite:f12a-lewis-llanallgo]]",
        "Fe’i hanfonid i lawer rhan o Brydain i wneud silffoedd ben tân ac addurniadau cerfiedig, ac roedd chwareli "
        "eraill yn y plwyf, o farmor du a llwyd, wedi rhoi carreg i bier a goleudy Caergybi.[[cite:f12a-lewis-llanallgo]]",
        "## Eglwys a ffynnon Allgo",
        "Roedd 384 o bobl ym mhlwyf bach Llanallgo bryd hynny. Roedd ei eglwys yn fach ond yn hardd ac ar ffurf croes, "
        "gyda darnau o hen wydr lliw yn y ffenestr ddwyreiniol, ac fe’i hatgyweiriwyd yn drwyadl yn 1831. Gerllaw roedd "
        "Ffynnon Allgo, ffynnon y sant, y parchwyd ei dyfroedd gynt am iacháu, ac wrth dalcen gorllewinol yr eglwys "
        "safai Capel Ffynnon, capel y ffynnon, lle gweddïai pererinion gynt.[[cite:f12a-lewis-llanallgo]]",
        "Roedd gan yr Annibynwyr a’r Methodistiaid Calfinaidd eu capeli yn y plwyf, ac roedd ysgol eglwys a dwy ysgol "
        "Sul. Felly daeth yr eglwys a sefydlodd mab Caw, ddeuddeg canrif yn ddiweddarach, yn fan lle gofalodd rheithor "
        "o Gymro a’i bobl am ddieithriaid o’r môr, ac mae criwiau bad achub Moelfre wedi cadw’r un ysbryd byth "
        "ers hynny.[[cite:f12a-lewis-llanallgo]]",
    ],
)

# ---------------------------------------------------------------- Dowlais
ADD["town:town-dowlais"] = dict(
    en=[
        "## The Works at Its Height",
        "The great Blast Engine House still stands as a witness to the works, and Samuel Lewis caught that works at the very height of its power. In "
        "1830, when Merthyr’s four great ironworks had twenty-seven furnaces in blast between them, Dowlais, the works "
        "of Josiah John Guest and Company, had nine furnaces at work and employed 3,500 people, more than any of the "
        "others.[[cite:f12a-lewis-merthyr]]",
        "That year the Merthyr works together made 66,500 tons of iron, and to make it they burned 500,000 tons of coal "
        "and used 280,000 tons of ironstone and more than 100,000 tons of limestone. Besides all the iron sent away, at "
        "least 10,000 tons more were used at the works themselves, for tram plates, wheels, castings for machines and bar "
        "iron for tools.[[cite:f12a-lewis-merthyr]]",
        "In the twelve months to the end of January 1840, 45,218 tons of iron came down the Glamorganshire Canal from "
        "Dowlais, more than from any other works in the town. In 1846 and 1847 Merthyr was more prosperous than it had "
        "ever been, and Dowlais by then had nineteen blast furnaces. By Lewis’s count the Dowlais Iron Company employed "
        "between 5,000 and 6,000 men.[[cite:f12a-lewis-merthyr]]",
        "## Learning on the Hill",
        "The works built more than furnaces. The company raised a large market place for the town, and in 1829 a "
        "mechanics’ institute was founded at Dowlais, where weekly lectures were given, mostly on minerals and the "
        "working of metals, the sciences of the works itself. In 1845 a library for tradesmen and workmen was begun in "
        "the same part of the town.[[cite:f12a-lewis-merthyr]]",
        "The handsome stables of the works, built for Josiah John Guest in 1820, with a great cast-iron clock face in "
        "the middle of the pediment and an eight-sided timber lantern on top, had a second life. Their large upper rooms "
        "were a school for boys until the Dowlais Schools were built in 1854–5.[[cite:k8-dowlais-stables]]",
        "## The Guest Memorial Library",
        "When Sir John Guest died, the workmen of Dowlais decided in March 1854 to raise a memorial to him, and among "
        "themselves they gathered £2,200. With it they built a library and reading room, probably designed by Sir "
        "Charles Barry, the architect the Guest family most favoured, with a raised porch of four columns of Bath "
        "stone.[[cite:k8-dowlais-library]]",
        "It was built between 1855 and 1863 and opened in 1863, at a total cost of £7,000, the Dowlais Iron Company "
        "finishing the work. The workmen’s subscriptions paid for scholarships every year for children of the Dowlais "
        "schools, so the memorial to the ironmaster became a gift of learning to the children of the town.[[cite:k8-dowlais-library]]",
        "## Steel and the Sea",
        "After Sir John’s death the works was run by his trustees, G. T. Clark and Henry Austin Bruce, later Lord "
        "Aberdare. A pair of new rolling-mill engines of 1857 gave about 1,000 horsepower, and in 1859 the company bought "
        "the mineral ground of the old Penydarren works next door.[[cite:k8-dowlais-graces]]",
        "In 1869 the steel works made a single casting of 70 tons, a block for a steam hammer, and the metal stayed "
        "molten for more than twelve hours. From 1882 Edward Pritchard Martin was general manager for twenty years, "
        "bringing in machinery to lighten the work, and Thomas F. Harvey of the works designed new hot-blast "
        "stoves.[[cite:k8-dowlais-graces]]",
        "In 1888 work began on a new Dowlais works on the moors at Cardiff, beside the sea, and its steel works and "
        "plate mills started in 1895. So the skill of the men of Dowlais, learned on the hill above Merthyr, went down "
        "the valley to the coast, and the name of Dowlais was carried with it.[[cite:k8-dowlais-graces]]",
    ],
    cy=[
        "## Y gwaith yn ei anterth",
        "Mae Tŷ’r Injan Chwyth mawr yn sefyll o hyd yn dyst i’r gwaith, a daliodd Samuel Lewis y gwaith hwnnw ar anterth ei nerth. "
        "Yn 1830, pan oedd gan bedwar gwaith haearn mawr Merthyr saith ffwrnais ar hugain ar waith rhyngddynt, roedd gan "
        "Ddowlais, gwaith Josiah John Guest a’i Gwmni, naw ffwrnais ar waith ac roedd yn cyflogi 3,500 o bobl, mwy nag "
        "unrhyw un o’r lleill.[[cite:f12a-lewis-merthyr]]",
        "Y flwyddyn honno gwnaeth gweithfeydd Merthyr gyda’i gilydd 66,500 tunnell o haearn, ac i’w wneud llosgwyd "
        "500,000 tunnell o lo a defnyddiwyd 280,000 tunnell o fwyn haearn a mwy na 100,000 tunnell o galchfaen. Heblaw’r "
        "holl haearn a anfonid ymaith, defnyddid o leiaf 10,000 tunnell arall yn y gweithfeydd eu hunain, i blatiau tram, "
        "olwynion, castinau i beiriannau a barrau haearn i offer.[[cite:f12a-lewis-merthyr]]",
        "Yn y deuddeg mis hyd ddiwedd Ionawr 1840, daeth 45,218 tunnell o haearn i lawr Camlas Morgannwg o Ddowlais, "
        "mwy nag o unrhyw waith arall yn y dref. Yn 1846 ac 1847 roedd Merthyr yn fwy llewyrchus nag y bu erioed, ac "
        "erbyn hynny roedd gan Ddowlais bedair ar bymtheg o ffwrneisi chwyth. Yn ôl cyfrif Lewis cyflogai Cwmni Haearn "
        "Dowlais rhwng 5,000 a 6,000 o ddynion.[[cite:f12a-lewis-merthyr]]",
        "## Dysg ar y bryn",
        "Cododd y gwaith fwy na ffwrneisi. Cododd y cwmni le marchnad mawr i’r dref, ac yn 1829 sefydlwyd sefydliad y "
        "gweithwyr yn Nowlais, lle rhoddid darlithoedd wythnosol, yn bennaf ar fwynau a thrin metelau, gwyddorau’r "
        "gwaith ei hun. Yn 1845 dechreuwyd llyfrgell i grefftwyr a gweithwyr yn yr un rhan o’r dref.[[cite:f12a-lewis-merthyr]]",
        "Cafodd stablau hardd y gwaith, a godwyd i Josiah John Guest yn 1820, gydag wyneb cloc mawr o haearn bwrw yng "
        "nghanol y talcen a llusern bren wythochrog ar ei ben, ail fywyd. Bu eu hystafelloedd mawr uchaf yn ysgol i "
        "fechgyn nes codi Ysgolion Dowlais yn 1854–5.[[cite:k8-dowlais-stables]]",
        "## Llyfrgell Goffa Guest",
        "Pan fu farw Syr John Guest, penderfynodd gweithwyr Dowlais ym Mawrth 1854 godi cofeb iddo, a chasglwyd £2,200 "
        "ganddynt eu hunain. Gyda’r arian codwyd llyfrgell ac ystafell ddarllen, wedi’i chynllunio yn ôl pob tebyg gan "
        "Syr Charles Barry, hoff bensaer teulu Guest, gyda chyntedd uchel o bedair colofn o garreg Caerfaddon.[[cite:k8-dowlais-library]]",
        "Fe’i codwyd rhwng 1855 ac 1863 a’i hagor yn 1863, ar gost o £7,000 i gyd, a Chwmni Haearn Dowlais yn gorffen y "
        "gwaith. Talai tanysgrifiadau’r gweithwyr am ysgoloriaethau bob blwyddyn i blant ysgolion Dowlais, fel y daeth y "
        "gofeb i’r meistr haearn yn rhodd o ddysg i blant y dref.[[cite:k8-dowlais-library]]",
        "## Dur a’r môr",
        "Wedi marw Syr John rhedwyd y gwaith gan ei ymddiriedolwyr, G. T. Clark a Henry Austin Bruce, Arglwydd Aberdâr "
        "wedyn. Rhoddai pâr o injans melin rolio newydd o 1857 tua 1,000 marchnerth, ac yn 1859 prynodd y cwmni dir mwynau "
        "hen waith Penydarren drws nesaf.[[cite:k8-dowlais-graces]]",
        "Yn 1869 gwnaeth y gwaith dur un castin o 70 tunnell, bloc i forthwyl stêm, ac arhosodd y metel yn dawdd am fwy "
        "na deuddeg awr. O 1882 bu Edward Pritchard Martin yn rheolwr cyffredinol am ugain mlynedd, gan ddod â "
        "pheiriannau i ysgafnhau’r gwaith, a chynlluniodd Thomas F. Harvey o’r gwaith stofiau chwyth poeth "
        "newydd.[[cite:k8-dowlais-graces]]",
        "Yn 1888 dechreuwyd ar waith Dowlais newydd ar y rhostiroedd yng Nghaerdydd, wrth y môr, a dechreuodd ei "
        "waith dur a’i felinau plât yn 1895. Felly aeth medr gwŷr Dowlais, a ddysgwyd ar y bryn uwchben Merthyr, i lawr "
        "y cwm at yr arfordir, ac aeth enw Dowlais gydag ef.[[cite:k8-dowlais-graces]]",
    ],
)

# ---------------------------------------------------------------- Tŷ Mawr
ADD["place:tymawr"] = dict(
    en=[
        "## The Fort on the Summit",
        "Stanley’s memorial is in the town, but the farmers of Tŷ Mawr looked up every day to the mountain above them. "
        "On its summit stands Caer y Tŵr, a large hillfort with massive walls, enclosing about 6.8 hectares. Its wall "
        "runs round the northern half, while to the south the fort rests on crags and steep slopes that needed no wall "
        "at all.[[cite:lp-caerytwr-coflein]]",
        "Where it is best kept, the wall is 4.3 metres wide at the foot and up to 3.3 metres high, sloping on both faces, "
        "with a step or walkway along the inside for its defenders. The only way in is up a rocky gully, which carries "
        "on inside as an avenue between lines of rock and opens onto a broad level space below the "
        "summit.[[cite:lp-caerytwr-coflein]]",
        "On the very top, digging found the footings of the tower that gives the fort its name, with Roman finds of the "
        "second to fourth centuries, and traces of a second building close by. The wall was cleared of fallen stone in "
        "1913, when the fort came into the care of the state.[[cite:lp-caerytwr-coflein]]",
        "In 1849 Samuel Lewis saw the same ruins, a round tower and walls in places eight feet high running in a straight "
        "line for a long way, and he gave the mountain its old name, Pen Caer Gybi, the summit of the fortress of "
        "Cybi.[[cite:f12a-lewis-holyhead]]",
        "## Gold of Constantine",
        "The Roman coins found among the houses of Tŷ Mawr were not the only ones on Holy Island. In 1825 several gold "
        "coins of the Emperor Constantine, in very fine condition, were found on one of the hills near Holyhead. One of "
        "them came to the Marquess of Anglesey, with a fine head of the emperor on one side and a wreath on the "
        "other.[[cite:f12a-lewis-holyhead]]",
        "In the town below, the walls of St Cybi’s churchyard still mark the small Roman fort, an oblong 220 feet long and "
        "130 feet wide, open to the harbour on one side and closed on the other three by walls six feet thick and "
        "seventeen feet high. On Trefignath farm, about a mile south-east of the town, stood a burial chamber that was "
        "still nearly whole.[[cite:f12a-lewis-holyhead]]",
        "## The Bridge to South Stack",
        "The lighthouse below the village had to be reached across the sea itself. The rock of South Stack is parted from "
        "the mainland by a chasm ninety feet wide, and when the light was built in 1808 under Captain Evans, he first "
        "crossed in a box or cradle running on two strong ropes. It served for five years. Then came a bridge of ropes, "
        "used for fifteen years without a single accident.[[cite:f12a-lewis-holyhead]]",
        "In 1827 Trinity House had a suspension bridge of chains hung across the sound, with a span of 110 feet. Its "
        "chains were carried over two great pillars of stone from the Moelfre quarries, and its timber deck, five feet "
        "wide, hung seventy feet above the sea at high water.[[cite:f12a-lewis-holyhead]]",
        "The light saved many lives. In the forty years before 1808, seventy-three ships were recorded as lost on this "
        "coast, but in the forty years after it was lit only a very few were wrecked.[[cite:f12a-lewis-holyhead]]",
        "## The Caves of the Head",
        "Below the mountain the sea has worn the cliffs into great caverns. The grandest, called the Parliament House, "
        "could be reached only by boat at half ebb, and opened into a stately line of arches on tall pillars of rock. "
        "Gulls, razorbills, guillemots, ravens, cormorants and herons sheltered in the caves, and the peregrine falcon "
        "kept to the highest crags.[[cite:f12a-lewis-holyhead]]",
        "So the people of Tŷ Mawr lived between the fort on the summit and the caves of the sea, and the same mountain "
        "that sheltered their round houses still watches over Holy Island today.",
    ],
    cy=[
        "## Y gaer ar y copa",
        "Yn y dref y mae cofeb Stanley, ond edrychai ffermwyr Tŷ Mawr i fyny bob dydd at y mynydd uwch eu pennau. Ar ei "
        "gopa saif Caer y Tŵr, bryngaer fawr â muriau anferth, yn amgáu tua 6.8 hectar. Rhed ei mur o gwmpas yr hanner "
        "gogleddol, tra bo’r gaer yn y de yn pwyso ar greigiau a llethrau serth nad oedd angen mur arnynt o "
        "gwbl.[[cite:lp-caerytwr-coflein]]",
        "Lle mae ar ei orau, mae’r mur yn 4.3 metr o led wrth ei droed a hyd at 3.3 metr o uchder, yn goleddu ar y ddau "
        "wyneb, gyda gris neu rodfa ar hyd y tu mewn i’w amddiffynwyr. Yr unig ffordd i mewn yw i fyny cwter greigiog, "
        "sy’n parhau y tu mewn fel rhodfa rhwng rhesi o graig ac yn agor ar fan gwastad eang islaw’r "
        "copa.[[cite:lp-caerytwr-coflein]]",
        "Ar y pen uchaf, cafodd cloddio hyd i sylfeini’r tŵr sy’n rhoi ei henw i’r gaer, gyda darganfyddiadau Rhufeinig o’r "
        "ail i’r bedwaredd ganrif, ac olion ail adeilad gerllaw. Cliriwyd y cerrig a syrthiodd oddi ar y mur yn 1913, pan "
        "ddaeth y gaer i ofal y wladwriaeth.[[cite:lp-caerytwr-coflein]]",
        "Yn 1849 gwelodd Samuel Lewis yr un adfeilion, tŵr crwn a muriau hyd at wyth troedfedd o uchder mewn mannau yn "
        "rhedeg mewn llinell syth am bellter mawr, a rhoddodd i’r mynydd ei hen enw, Pen Caer Gybi, copa caer "
        "Cybi.[[cite:f12a-lewis-holyhead]]",
        "## Aur Cystennin",
        "Nid y darnau arian Rhufeinig a gafwyd ymhlith tai Tŷ Mawr oedd yr unig rai ar Ynys Gybi. Yn 1825 cafwyd sawl darn "
        "aur o eiddo’r Ymerawdwr Cystennin, mewn cyflwr da iawn, ar un o’r bryniau ger Caergybi. Daeth un ohonynt i "
        "Ardalydd Môn, gyda phen hardd yr ymerawdwr ar un ochr a thorch ar y llall.[[cite:f12a-lewis-holyhead]]",
        "Yn y dref islaw, mae muriau mynwent Cybi yn dal i nodi’r gaer Rufeinig fach, petryal 220 troedfedd o hyd a 130 "
        "troedfedd o led, yn agored i’r harbwr ar un ochr ac wedi’i chau ar y tair arall gan furiau chwe throedfedd o "
        "drwch a dwy ar bymtheg o uchder. Ar fferm Trefignath, tua milltir i’r de-ddwyrain o’r dref, safai siambr gladdu a "
        "oedd bron yn gyfan o hyd.[[cite:f12a-lewis-holyhead]]",
        "## Y bont i Ynys Lawd",
        "Roedd yn rhaid cyrraedd y goleudy islaw’r pentref ar draws y môr ei hun. Mae craig Ynys Lawd wedi’i gwahanu oddi "
        "wrth y tir mawr gan agendor naw deg troedfedd o led, a phan godwyd y golau yn 1808 dan y Capten Evans, croesai ef "
        "gyntaf mewn bocs neu grud yn rhedeg ar ddwy raff gref. Bu hwnnw’n gwasanaethu am bum mlynedd. Yna daeth pont "
        "raffau, a ddefnyddiwyd am bymtheng mlynedd heb un ddamwain.[[cite:f12a-lewis-holyhead]]",
        "Yn 1827 crogodd Trinity House bont gadwyn ar draws y swnt, â rhychwant o 110 troedfedd. Cariwyd ei chadwyni dros "
        "ddwy golofn fawr o garreg o chwareli Moelfre, a hongiai ei llawr pren, bum troedfedd o led, ddeg troedfedd a "
        "thrigain uwchben y môr ar benllanw.[[cite:f12a-lewis-holyhead]]",
        "Achubodd y golau lawer o fywydau. Yn y deugain mlynedd cyn 1808, cofnodwyd colli saith deg a thri o longau ar yr "
        "arfordir hwn, ond yn y deugain mlynedd wedi ei gynnau dim ond ychydig iawn a ddrylliwyd.[[cite:f12a-lewis-holyhead]]",
        "## Ogofâu’r Pen",
        "Islaw’r mynydd mae’r môr wedi treulio’r clogwyni’n ogofâu mawr. Dim ond mewn cwch ar hanner trai y gellid "
        "cyrraedd yr harddaf, a elwid y Parliament House, ac agorai’n rhes urddasol o fwâu ar golofnau uchel o graig. "
        "Cysgodai gwylanod, llursod, gwylogod, cigfrain, mulfrain a chrehyrod yn yr ogofâu, a chadwai’r hebog tramor at y "
        "creigiau uchaf.[[cite:f12a-lewis-holyhead]]",
        "Felly bu pobl Tŷ Mawr yn byw rhwng y gaer ar y copa ac ogofâu’r môr, ac mae’r un mynydd a gysgododd eu tai crwn "
        "yn dal i warchod Ynys Gybi heddiw.",
    ],
)

# ---------------------------------------------------------------- Richey Edwards
ADD["person:richey-edwards"] = dict(
    en=[
        "## From the Valley to London",
        "From Blackwood and the classrooms of Oakdale, by way of Swansea University, the four friends set out to make their name. They were inspired "
        "by the passion of the Clash and stirred by the defeat of the miners, and their first single, Suicide Alley, "
        "was paid for out of their own pockets. Then they moved to London to try their fortune.[[cite:f12a-bbc-manics]]",
        "There they found a friend in Bob Stanley, then writing for Melody Maker, who released a collection of their "
        "demos as the New Art Riot EP in June 1990. It caught the ear of Philip Hall, who became their publicist and "
        "co-manager. Early in 1991 the Heavenly label put out Motown Junk, a fierce three-minute blast, and later that "
        "year came You Love Us.[[cite:f12a-bbc-manics]]",
        "## Generation Terrorists",
        "In May 1991 the band signed to Sony. Richey said of their plans that they wanted to sign to the biggest record "
        "label in the world and put out a debut album that would sell twenty million. That album, Generation "
        "Terrorists, came out in February 1992 and sold 250,000 copies around the world.[[cite:f12a-bbc-manics]]",
        "It divided the critics, between those who saw the band as the saviours of rock and roll and those who did not "
        "believe them, but the Manics went on their way. They set off on their first tour of America, and singles such "
        "as Slash ’N’ Burn and Motorcycle Emptiness climbed the charts.[[cite:f12a-bbc-manics]]",
        "## Gold Against the Soul and the Astoria",
        "The second album, Gold Against the Soul, came out in June 1993, with two songs that became favourites, La "
        "Tristesse Durera (Scream to a Sigh) and From Despair to Where.[[cite:f12a-bbc-manics]]",
        "After The Holy Bible the band toured Europe with Therapy? and Suede, and in December 1994 they played a run of "
        "frantic shows at the London Astoria. ‘We’ll never be that good again,’ Nicky Wire said "
        "afterwards. Those nights were the last time the four friends from Blackwood played live together.[[cite:f12a-bbc-manics]]",
        "## Opening the Way for Cool Cymru",
        "The Manic Street Preachers did more than make their own name. They opened the way for a new wave of guitar bands "
        "from Wales. In the press they had to live with lazy jokes about sheep, boyos and leeks, but by taking all those "
        "old clichés on themselves they made it easier for the bands of Cool Cymru that followed to be taken "
        "seriously.[[cite:f12a-bbc-manics]]",
        "Their next album, Everything Must Go, released in May 1996, went double platinum and gave them four top ten "
        "singles. Nicky Wire said of the band from the start that it was never only about the music, but about the "
        "books, the lyrical references and the way they looked, and that this was why their fans had stayed with "
        "them.[[cite:f12a-bbc-manics]]",
        "## The Band Carried His Words On",
        "Two Brit Awards followed. In 1999 the band recorded The Masses Against the Classes, which went to number one, and "
        "they marked the new millennium with a great concert at the Millennium Stadium in Cardiff. Their greatest hits, "
        "Forever Delayed, came out in October 2002, and in 2007 Send Away the Tigers was hailed as their best album for "
        "more than ten years. In 2008 the NME gave the band its Godlike Genius award, and the BBC called the Manic "
        "Street Preachers natural born survivors.[[cite:f12a-bbc-manics]]",
        "That love of books and words was Richey’s great gift to the band. The reading lists he made for himself in "
        "Blackwood became the lines of their songs, and the songs carried the words of a young man from the Sirhowy "
        "Valley to listeners all over the world, in Wales and far beyond.",
    ],
    cy=[
        "## O’r cwm i Lundain",
        "O’r Coed-duon ac ystafelloedd dosbarth Oakdale, drwy Brifysgol Abertawe, aeth y pedwar ffrind ati i wneud eu henw. Fe’u hysbrydolwyd gan angerdd "
        "y Clash a’u cynhyrfu gan drechu’r glowyr, a thalwyd am eu sengl gyntaf, Suicide Alley, o’u pocedi eu hunain. Yna "
        "symudasant i Lundain i geisio’u ffortiwn.[[cite:f12a-bbc-manics]]",
        "Yno cawsant ffrind yn Bob Stanley, a ysgrifennai i Melody Maker bryd hynny, a ryddhaodd gasgliad o’u demos fel "
        "yr EP New Art Riot ym Mehefin 1990. Daliodd glust Philip Hall, a ddaeth yn gyhoeddusrwydd ac yn gyd-reolwr "
        "iddynt. Yn gynnar yn 1991 rhyddhaodd label Heavenly Motown Junk, ffrwydrad ffyrnig tri munud, ac yn ddiweddarach "
        "y flwyddyn honno daeth You Love Us.[[cite:f12a-bbc-manics]]",
        "## Generation Terrorists",
        "Ym Mai 1991 arwyddodd y band â Sony. Dywedodd Richey am eu cynlluniau eu bod am arwyddo â’r label recordiau "
        "mwyaf yn y byd a rhyddhau albwm cyntaf a fyddai’n gwerthu ugain miliwn. Daeth yr albwm hwnnw, Generation "
        "Terrorists, allan yn Chwefror 1992 a gwerthu 250,000 o gopïau ledled y byd.[[cite:f12a-bbc-manics]]",
        "Rhannodd y beirniaid, rhwng y rhai a welai’r band fel achubwyr roc a rôl a’r rhai nad oeddent yn eu credu, ond "
        "aeth y Manics yn eu blaen. Cychwynasant ar eu taith gyntaf yn America, a dringodd senglau fel Slash ’N’ Burn a "
        "Motorcycle Emptiness y siartiau.[[cite:f12a-bbc-manics]]",
        "## Gold Against the Soul a’r Astoria",
        "Daeth yr ail albwm, Gold Against the Soul, allan ym Mehefin 1993, gyda dwy gân a ddaeth yn ffefrynnau, La "
        "Tristesse Durera (Scream to a Sigh) a From Despair to Where.[[cite:f12a-bbc-manics]]",
        "Wedi The Holy Bible aeth y band ar daith yn Ewrop gyda Therapy? a Suede, ac yn Rhagfyr 1994 chwaraeasant gyfres "
        "o gyngherddau gwyllt yn yr Astoria yn Llundain. ‘We’ll never be that good again,’ meddai Nicky "
        "Wire wedyn. Y nosweithiau hynny oedd y tro olaf i’r pedwar ffrind o’r Coed-duon chwarae’n fyw "
        "gyda’i gilydd.[[cite:f12a-bbc-manics]]",
        "## Agor y ffordd i Cŵl Cymru",
        "Gwnaeth y Manic Street Preachers fwy na gwneud eu henw eu hunain. Agorasant y ffordd i don newydd o fandiau gitâr "
        "o Gymru. Yn y wasg bu’n rhaid iddynt fyw gyda jôcs diog am ddefaid, bois a chennin, ond drwy gymryd yr hen "
        "ystrydebau hynny i gyd arnynt eu hunain gwnaethant hi’n haws i fandiau Cŵl Cymru a’u dilynodd gael eu cymryd o "
        "ddifrif.[[cite:f12a-bbc-manics]]",
        "Aeth eu halbwm nesaf, Everything Must Go, a ryddhawyd ym Mai 1996, yn blatinwm dwbl a rhoi iddynt bedair sengl "
        "yn y deg uchaf. Dywedodd Nicky Wire am y band o’r dechrau nad oedd erioed yn ymwneud â’r gerddoriaeth yn unig, "
        "ond â’r llyfrau, y cyfeiriadau yn y geiriau a’r ffordd yr edrychent, ac mai dyna pam yr arhosodd eu ffans "
        "gyda hwy.[[cite:f12a-bbc-manics]]",
        "## Y band yn cario ei eiriau ymlaen",
        "Dilynodd dwy Wobr Brit. Yn 1999 recordiodd y band The Masses Against the Classes, a aeth i rif un, a dathlwyd y "
        "mileniwm newydd ganddynt mewn cyngerdd mawr yn Stadiwm y Mileniwm yng Nghaerdydd. Daeth eu caneuon gorau, "
        "Forever Delayed, allan yn Hydref 2002, ac yn 2007 croesawyd Send Away the Tigers fel eu halbwm gorau ers mwy na "
        "deng mlynedd. Yn 2008 rhoddodd yr NME ei wobr Godlike Genius i’r band, a galwodd y BBC y Manic Street Preachers "
        "yn oroeswyr o’r crud.[[cite:f12a-bbc-manics]]",
        "Y cariad hwnnw at lyfrau a geiriau oedd rhodd fawr Richey i’r band. Daeth y rhestrau darllen a wnaeth iddo’i hun "
        "yn y Coed-duon yn llinellau eu caneuon, a chariodd y caneuon eiriau dyn ifanc o Gwm Sirhywi at wrandawyr ledled "
        "y byd, yng Nghymru a thu hwnt.",
    ],
)

_c("f12a-deeside-stiwt", ("Deeside.com", "Deeside.com"), "History book celebrates the ‘vital role’ of the Stiwt in Rhos (8 October 2016)",
   ("Deeside.com", "Deeside.com"),
   ("Kathryn Ellis and Peter Bolton, senior lecturers in history at Wrexham Glyndŵr University, wrote ‘The Stiwt: A "
    "Mansion for Miners’, charting the rise, near demolition and rebirth of the Miners’ Institute, built in 1926 "
    "largely through the contributions of local miners; it has welcomed royalty and political leaders as well as "
    "giving culture and entertainment to the working people of the community; Peter Bolton said such studies existed "
    "for the institutes of south Wales, thanks to the South Wales Miners’ Library, but not for the north, and the "
    "authors wanted a lasting memorial to the miners and the people who saved the institute; the book was launched "
    "at the Stiwt’s ninetieth anniversary at the end of September 2016, with the famous choirs of Rhos and the "
    "pianist Llŷr Williams.",
    "Ysgrifennodd Kathryn Ellis a Peter Bolton, uwch-ddarlithwyr hanes ym Mhrifysgol Glyndŵr Wrecsam, ‘The Stiwt: A "
    "Mansion for Miners’, yn olrhain twf, bron dymchwel ac aileni Sefydliad y Glowyr, a godwyd yn 1926 yn bennaf drwy "
    "gyfraniadau glowyr lleol; croesawodd frenhinoedd ac arweinwyr gwleidyddol yn ogystal â rhoi diwylliant ac adloniant "
    "i weithwyr y gymuned; dywedodd Peter Bolton fod astudiaethau o’r fath i sefydliadau’r de, diolch i Lyfrgell Glowyr De "
    "Cymru, ond nid i’r gogledd, a bod yr awduron am gofeb barhaol i’r glowyr ac i’r bobl a achubodd y sefydliad; "
    "lansiwyd y llyfr ar ddathliad naw deg mlwyddiant y Stiwt ddiwedd Medi 2016, gyda chorau enwog Rhos a’r pianydd "
    "Llŷr Williams."),
   "https://deeside.com/history-book-celebrates-the-vital-role-of-the-stiwt-in-rhos")

_c("f12a-amgueddfa-tynant", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Ty Nant water bottle (item 2008.33/1)",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("A Tŷ Nant still spring water bottle collected by the national museum in 2008; the place associated with the "
    "company is Bethania, in Dyfed.",
    "Potel ddŵr ffynnon Tŷ Nant a gasglwyd gan yr amgueddfa genedlaethol yn 2008; y lle sy’n gysylltiedig â’r cwmni yw "
    "Bethania, yn Nyfed."),
   "https://museum.wales/collections/online/object/771294ef-c5c4-3520-b6ea-e034cb4d31a3/Ty-Nant-water-bottle")

# ---------------------------------------------------------------- Ross Lovegrove
ADD["person:ross-lovegrove"] = dict(
    en=[
        "## Water From Wales",
        "The boy who loved the pebbles of Penarth came home to Wales in one of his most famous designs. Tŷ Nant, a Welsh "
        "natural mineral water from Bethania in west Wales, had been launched in 1989 in a cobalt blue bottle.[[cite:f12a-amgueddfa-tynant]] The "
        "company then asked Ross Lovegrove to design a new bottle, one that would call to mind the hypnotic movement of "
        "flowing water.[[cite:f12a-tynant-bottle]]",
        "His answer, first shaped in 1999, was a clear, uneven bottle whose sides ripple like the surface of a stream. "
        "The Centre Pompidou counts it among the very first industrial products to be designed digitally. It was launched "
        "at Harrods in December 2001, and the company says it rewrote the rules of bottle design.[[cite:f12a-pompidou-lovegrove,f12a-tynant-bottle]]",
        "It won Best Overall Concept at the Bottled Water World Design Awards in 2002 and a packaging award in Paris the "
        "same year, and in 2003 Arena magazine voted it the eighth coolest object in the world.[[cite:f12a-tynant-bottle]]",
        "## Organic Essentialism",
        "That bottle grew from a way of seeing that runs through all his work. As early as 1990 his Eye Camera had a "
        "living, body-like form that fits the hand. After the Go Chair of 1998, his Supernatural chair of 2005 made his "
        "approach known to the world, an approach he calls ‘organic essentialism’, cutting each object down to the "
        "simplest language of its form. The Pompidou places him in the line of the great organic designers Eero "
        "Saarinen and Charles Eames.[[cite:f12a-pompidou-lovegrove]]",
        "He was a pioneer of the digital tools of design, and of new ways of making things. His Ginkgo Table of 2007, in "
        "carbon fibre, follows the shape of a ginkgo leaf. His stacking Diatom chair of 2014, made of aluminium for "
        "Moroso, borrows the methods of the car industry and takes its form from diatoms, among the oldest "
        "single-celled living things.[[cite:f12a-pompidou-lovegrove]]",
        "He was among the first designers to use simulation software and the digital tools of architecture, close in "
        "spirit to Zaha Hadid, whom he called an organic architect. In 2012, with Alisa Andrasek, he made the "
        "LiquidKristal Pavilion, a building of glass shaped by computer that becomes an immersive world of light, and "
        "his lamps for Artemide turn light itself into a surrounding space.[[cite:f12a-pompidou-lovegrove]]",
        "## Designing With the Sun",
        "He has long looked to nature for energy as well as form. From 2006 he argued for cars powered by the sun, with "
        "his Crystal Aerospace Car for Swarovski, and since 2012 he has worked for Renault on the Twin’Z, a concept car "
        "for the new Twingo.[[cite:f12a-pompidou-lovegrove]]",
        "His Solar Tree, shown at the MAK in Vienna, won the Vogue Traveller Ecology Prize in 2007.[[cite:f12a-lovegrove-story]]",
        "## Honours and Talks",
        "His standing in the world of design is shown by the honours given to him. In 1993 he curated the first "
        "permanent design collection of the Design Museum in London. In 1998 he received the George Nelson Award and the "
        "Médaille de la Ville de Paris, in 2004 he was made a Royal Designer for Industry by the Royal Society of Arts, "
        "and in 2005 he won the World Technology Prize.[[cite:f12a-lovegrove-story]]",
        "He was also the first designer to speak at TED Global, sharing his ideas with a world audience, and in 2018 and "
        "2021 he received lifetime achievement awards from Designboom and in the name of Mark Wilkinson.[[cite:f12a-lovegrove-story]]",
        "So the designer who first learned the shapes of nature from the stones of a Welsh beach has carried that lesson "
        "into chairs, cameras, lamps, cars and a bottle of pure Welsh water, and into the great museums and galleries of the world.",
    ],
    cy=[
        "## Dŵr o Gymru",
        "Daeth y bachgen a garai gerrig mân Penarth adref i Gymru yn un o’i gynlluniau enwocaf. Roedd Tŷ Nant, dŵr mwynol "
        "naturiol o Gymru o Fethania yn y gorllewin, wedi’i lansio yn 1989 mewn potel las cobalt.[[cite:f12a-amgueddfa-tynant]] Yna gofynnodd y "
        "cwmni i Ross Lovegrove ddylunio potel newydd, un a fyddai’n dwyn i gof symudiad hudol dŵr yn "
        "llifo.[[cite:f12a-tynant-bottle]]",
        "Ei ateb, a luniwyd gyntaf yn 1999, oedd potel glir, anwastad, a’i hochrau’n crychu fel wyneb nant. Mae Canolfan "
        "Pompidou yn ei chyfrif ymhlith y cynhyrchion diwydiannol cyntaf un i’w dylunio’n ddigidol. Fe’i lansiwyd yn "
        "Harrods yn Rhagfyr 2001, a dywed y cwmni iddi ailysgrifennu rheolau dylunio poteli.[[cite:f12a-pompidou-lovegrove,f12a-tynant-bottle]]",
        "Enillodd y Cysyniad Gorau yng Ngwobrau Dylunio Byd Dŵr Potel yn 2002 a gwobr becynnu ym Mharis yr un flwyddyn, "
        "ac yn 2003 pleidleisiodd cylchgrawn Arena mai hi oedd yr wythfed peth mwyaf cŵl yn y byd.[[cite:f12a-tynant-bottle]]",
        "## Hanfodaeth organig",
        "Tyfodd y botel honno o ffordd o weld sy’n rhedeg drwy ei holl waith. Mor gynnar ag 1990 roedd gan ei Eye Camera "
        "ffurf fyw, debyg i gorff, sy’n ffitio’r llaw. Wedi’r Go Chair yn 1998, gwnaeth ei gadair Supernatural yn 2005 "
        "ei ddull yn hysbys i’r byd, dull a eilw ef yn ‘hanfodaeth organig’, gan dorri pob gwrthrych i lawr i iaith "
        "symlaf ei ffurf. Mae’r Pompidou yn ei osod yn llinach y dylunwyr organig mawr Eero Saarinen a Charles "
        "Eames.[[cite:f12a-pompidou-lovegrove]]",
        "Roedd yn arloeswr offer digidol dylunio, ac o ffyrdd newydd o wneud pethau. Mae ei Ginkgo Table o 2007, o ffibr "
        "carbon, yn dilyn siâp deilen y ginkgo. Mae ei gadair Diatom o 2014, sy’n pentyrru, o alwminiwm i Moroso, yn "
        "benthyg dulliau’r diwydiant ceir ac yn cymryd ei ffurf o ddiatomau, ymhlith y pethau byw "
        "un-gell hynaf.[[cite:f12a-pompidou-lovegrove]]",
        "Roedd ymhlith y dylunwyr cyntaf i ddefnyddio meddalwedd efelychu ac offer digidol pensaernïaeth, yn agos o ran "
        "ysbryd at Zaha Hadid, a alwai ef yn bensaer organig. Yn 2012, gydag Alisa Andrasek, gwnaeth y LiquidKristal "
        "Pavilion, adeilad o wydr wedi’i lunio gan gyfrifiadur sy’n troi’n fyd o oleuni o’ch cwmpas, ac mae ei lampau i "
        "Artemide yn troi’r golau ei hun yn ofod amgylchynol.[[cite:f12a-pompidou-lovegrove]]",
        "## Dylunio gyda’r haul",
        "Ers tro bu’n edrych at natur am ynni yn ogystal â ffurf. O 2006 dadleuodd dros geir yn rhedeg ar ynni’r haul, "
        "gyda’i Crystal Aerospace Car i Swarovski, ac ers 2012 bu’n gweithio i Renault ar y Twin’Z, car cysyniad i’r "
        "Twingo newydd.[[cite:f12a-pompidou-lovegrove]]",
        "Enillodd ei Goeden Haul, a ddangoswyd yn y MAK yn Fienna, Wobr Ecoleg Vogue Traveller yn 2007.[[cite:f12a-lovegrove-story]]",
        "## Anrhydeddau a darlithoedd",
        "Dangosir ei safle ym myd dylunio gan yr anrhydeddau a roddwyd iddo. Yn 1993 curadodd gasgliad dylunio parhaol "
        "cyntaf yr Amgueddfa Ddylunio yn Llundain. Yn 1998 derbyniodd Wobr George Nelson a Médaille de la Ville de Paris, "
        "yn 2004 fe’i gwnaed yn Ddylunydd Brenhinol i Ddiwydiant gan y Gymdeithas Gelfyddydau Frenhinol, ac yn 2005 "
        "enillodd Wobr Technoleg y Byd.[[cite:f12a-lovegrove-story]]",
        "Ef hefyd oedd y dylunydd cyntaf i siarad yn TED Global, gan rannu ei syniadau â chynulleidfa fyd-eang, ac yn 2018 "
        "a 2021 derbyniodd wobrau am gyfraniad oes gan Designboom ac yn enw Mark Wilkinson.[[cite:f12a-lovegrove-story]]",
        "Felly mae’r dylunydd a ddysgodd siapiau natur gyntaf o gerrig traeth yng Nghymru wedi cario’r wers honno i "
        "gadeiriau, camerâu, lampau, ceir a photel o ddŵr pur Cymru, ac i amgueddfeydd ac orielau mawr y byd.",
    ],
)

# ---------------------------------------------------------------- Rhosllannerchrugog
ADD["town:town-rhosllannerchrugog"] = dict(
    en=[
        "## A Penny on Every Ton",
        "The Stiwt stage still draws the nation, and the story of how the hall was built shows what kind of place Rhos "
        "is. It was paid for by the Miners’ Welfare Organisation, which raised a penny on every ton of coal dug, and the "
        "miners of Rhos, though their own wages were small, gave two pence a week of their own towards it from 1924 to "
        "1926.[[cite:f12a-nation-stiwt]]",
        "It opened in September 1926, and its name comes from the Miners’ Institute, Plas Mwynwyr. Its architects were "
        "John Owen of Wrexham and F. A. Roberts of Mold.[[cite:g24-coflein-stiwt]] The Stiwt became the social, "
        "educational and cultural heart of the village as well as its stage.[[cite:f12a-nation-stiwt]]",
        "## Saving the Stiwt",
        "After the Stiwt closed in 1977 it fell into disrepair, and it was in danger of being pulled down. The people of "
        "Rhos would not let it go. They began a campaign to save it and raised money for its repair, and in September "
        "1996 the hall opened its doors again. Today it is a listed building, with theatre, comedy, music and community "
        "life on its stage.[[cite:f12a-nation-stiwt]]",
        "In September 2026 the Stiwt marked its hundredth birthday with a new production in Cymraeg and English, In A "
        "Hundred Years, Ymhen Can Mlynedd, in which well-known actors stood beside Rhos Male Voice Choir, Cantorion Rhos, "
        "Theatr Ifanc and Lleisiau Lannerch. Its producer, Bethan Jones, whose mother Nancy had been part of the campaign "
        "to save the Stiwt, quoted a saying well known in the village: ‘Rhos is a people, not a place.’[[cite:f12a-nation-stiwt]]",
        "Its story has been told in a book, The Stiwt: A Mansion for Miners, by the Wrexham historians Kathryn Ellis and "
        "Peter Bolton, launched at the hall’s ninetieth birthday in 2016 with the famous choirs of Rhos and the pianist "
        "Llŷr Williams. They wrote it as a lasting memorial to the miners and to the working people who saved the "
        "institute, and they tell how the hall has welcomed royalty and leaders of the nation as well as giving culture "
        "to the people of the village.[[cite:f12a-deeside-stiwt]]",
        "## The Colliers’ Parish",
        "The people who built the Stiwt came from generations of colliers. In 1841 the great parish of Ruabon, in which "
        "Rhos stands, held 11,292 people, and its population had grown greatly in the twenty years before. It lay in an "
        "important part of the Denbighshire coalfield, whose main seam here was nine feet thick, and all through the "
        "parish there were collieries selling coal to the country round, giving work to a large "
        "population.[[cite:f12a-lewis-ruabon]]",
        "Rhos was by then big enough to need a church of its own. A separate parish was formed here under an act of 1843, "
        "in the gift of the Crown and the Bishop of St Asaph in turn. Beside it the chapels of the people flourished: "
        "General and Particular Baptists, Calvinistic Methodists, Independents, and Primitive and Wesleyan Methodists "
        "all had their places of worship in the parish.[[cite:f12a-lewis-ruabon]]",
        "## Owain Cyfeiliog’s Victory",
        "The country round Rhos had a proud history long before the pits. The old annals of Wales tell that near Ruabon "
        "Owain Cyfeiliog, prince of Powys, won a decisive victory over the English in a fierce battle. Owain was a poet "
        "as well as a warrior, and in memory of the day he wrote his poem Hirlas Owain, the drinking-horn of "
        "Owain.[[cite:g24-lewis-ruabon]]",
        "So the people of Rhos stand in a long line, from a prince who sang of his warriors to the miners who gave their "
        "pennies for a hall of song, and the voices of the village still fill the Stiwt today.",
    ],
    cy=[
        "## Ceiniog ar bob tunnell",
        "Mae llwyfan y Stiwt yn dal i ddenu’r genedl, ac mae hanes codi’r neuadd yn dangos pa fath o le yw Rhos. Talwyd "
        "amdani gan Gymdeithas Les y Glowyr, a godai geiniog ar bob tunnell o lo a gloddid, a rhoddai glowyr Rhos, er mor "
        "fach oedd eu cyflogau eu hunain, ddwy geiniog yr wythnos o’u poced eu hunain tuag ati o 1924 i "
        "1926.[[cite:f12a-nation-stiwt]]",
        "Agorodd ym Medi 1926, a daw ei henw o’r Miners’ Institute, Plas Mwynwyr. Ei phenseiri oedd John Owen o Wrecsam ac "
        "F. A. Roberts o’r Wyddgrug.[[cite:g24-coflein-stiwt]] Daeth y Stiwt yn galon gymdeithasol, addysgol a "
        "diwylliannol y pentref yn ogystal â’i lwyfan.[[cite:f12a-nation-stiwt]]",
        "## Achub y Stiwt",
        "Wedi i’r Stiwt gau yn 1977 dirywiodd, ac roedd perygl iddi gael ei thynnu i lawr. Ni fynnai pobl Rhos ei "
        "cholli. Dechreuasant ymgyrch i’w hachub a chodi arian i’w hatgyweirio, ac ym Medi 1996 agorodd y neuadd ei "
        "drysau eto. Heddiw mae’n adeilad rhestredig, gyda theatr, comedi, cerddoriaeth a bywyd y gymuned ar ei "
        "llwyfan.[[cite:f12a-nation-stiwt]]",
        "Ym Medi 2026 dathlodd y Stiwt ei phen-blwydd yn gant gyda chynhyrchiad newydd yn Gymraeg ac yn Saesneg, In A "
        "Hundred Years, Ymhen Can Mlynedd, lle safai actorion adnabyddus ochr yn ochr â Chôr Meibion Rhos, Cantorion "
        "Rhos, Theatr Ifanc a Lleisiau Lannerch. Dyfynnodd ei gynhyrchydd, Bethan Jones, yr oedd ei mam Nancy yn rhan o’r "
        "ymgyrch i achub y Stiwt, ddywediad sy’n adnabyddus yn y pentref: ‘Pobl yw Rhos, nid lle.’[[cite:f12a-nation-stiwt]]",
        "Adroddwyd ei hanes mewn llyfr, The Stiwt: A Mansion for Miners, gan haneswyr Wrecsam Kathryn Ellis a Peter "
        "Bolton, a lansiwyd ar ben-blwydd y neuadd yn naw deg yn 2016 gyda chorau enwog Rhos a’r pianydd Llŷr Williams. "
        "Fe’i hysgrifennwyd yn gofeb barhaol i’r glowyr ac i’r gweithwyr a achubodd y sefydliad, ac maent yn adrodd sut y "
        "croesawodd y neuadd frenhinoedd ac arweinwyr y genedl yn ogystal â rhoi diwylliant i bobl y "
        "pentref.[[cite:f12a-deeside-stiwt]]",
        "## Plwyf y glowyr",
        "Deuai’r bobl a gododd y Stiwt o genedlaethau o lowyr. Yn 1841 roedd 11,292 o bobl ym mhlwyf mawr Rhiwabon, lle "
        "saif Rhos, ac roedd ei boblogaeth wedi tyfu’n fawr yn yr ugain mlynedd cynt. Gorweddai mewn rhan bwysig o faes "
        "glo Sir Ddinbych, a’i brif wythïen yma yn naw troedfedd o drwch, a thrwy’r plwyf i gyd roedd glofeydd yn "
        "gwerthu glo i’r wlad o gwmpas, yn rhoi gwaith i boblogaeth fawr.[[cite:f12a-lewis-ruabon]]",
        "Erbyn hynny roedd Rhos yn ddigon mawr i fod angen eglwys ei hun. Ffurfiwyd plwyf ar wahân yma dan ddeddf 1843, "
        "yn rhodd y Goron ac Esgob Llanelwy bob yn ail. Wrth ei ochr ffynnai capeli’r bobl: roedd gan y Bedyddwyr "
        "Cyffredinol a Neilltuol, y Methodistiaid Calfinaidd, yr Annibynwyr, a’r Methodistiaid Cyntefig a Wesleaidd i "
        "gyd eu haddoldai yn y plwyf.[[cite:f12a-lewis-ruabon]]",
        "## Buddugoliaeth Owain Cyfeiliog",
        "Roedd gan y wlad o gwmpas Rhos hanes balch ymhell cyn y pyllau. Mae hen gronicl Cymru yn adrodd i Owain "
        "Cyfeiliog, tywysog Powys, ennill buddugoliaeth bendant ar y Saeson mewn brwydr ffyrnig ger Rhiwabon. Roedd "
        "Owain yn fardd yn ogystal â rhyfelwr, ac er cof am y dydd canodd ei gerdd Hirlas Owain, corn yfed "
        "Owain.[[cite:g24-lewis-ruabon]]",
        "Felly saif pobl Rhos mewn llinach hir, o dywysog a ganodd am ei ryfelwyr hyd at y glowyr a roddodd eu ceiniogau "
        "am neuadd gân, ac mae lleisiau’r pentref yn dal i lenwi’r Stiwt heddiw.",
    ],
)
