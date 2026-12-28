"""Llanthony Priory, Priordy Llanddewi Nant Hodni: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November
2026: "add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is
"llanthony". This text takes the place of the older LONG["llanthony"] (place_long_medieval_c.py), GROW["llanthony"]
(place_grow_medieval_c.py) and ADD["place:llanthony"] (five_b30a.py), which are folded in here; their CITES stay where
they were and are reused by key.

New sources, prefix lth- (read 28 Dec 2026): Monastic Wales, site 45 (Llanthony Prima) with its event records 205, 206,
208, 209, 213, 339, 435, 466, 690, 691, 707, 709, 710, 712, 713, 714, 721, 722 and 743; William Coxe, An Historical Tour
in Monmouthshire (1801), chapter 22, pp. 209–219; Gerald of Wales, Itinerary, book I, chapter 3 (Hoare's translation),
pp. 36–39; the Victoria County History of Gloucestershire, vol. 2, on Llanthony Secunda (British History Online).
Middle way: the canons' flight of 1135–36 is told as the Welsh rising it was, without blame; the attack on Prior
Nicholas (1370s) and the quarrels of the later priors are left out. The Dissolution follows Monastic Wales (10 March
1538, with Llanthony Secunda); the Valor figure is Monastic Wales's £112 0s 5d."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")
_MW = "https://www.monasticwales.org/"
_COXE_BY = ("William Coxe, An Historical Tour in Monmouthshire (London, 1801), Internet Archive",
            "William Coxe, An Historical Tour in Monmouthshire (Llundain, 1801), Internet Archive")

CITES["lth-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Llanthony Prima (Priory), also known as Llanthony 1, Llanhodenei",
    _MW_BY[0], _MW_BY[1],
    "Augustinian Canons; Llanthony Priory was situated in the heart of the Black Mountains and had the loftiest location "
    "of any Augustinian house in Britain; it was the first Augustinian house founded in Wales and was under the patronage "
    "of Hugh de Lacy, lord of Ewyas; contemporaries remarked on its healthy climate; medieval diocese of St David's; "
    "affiliated to Llanthony Secunda (daughter house), Weobley (cell) and Colp, Co. Meath, Ireland (cell); substantial "
    "remains of the church survive and the former west range is now a hotel; owned by Cadw, public access, hotel on site.",
    "Canoniaid Awstinaidd; safai Priordy Llanddewi Nant Hodni yng nghanol y Mynyddoedd Duon, a dyma’r safle uchaf o holl "
    "dai Awstinaidd Prydain; hwn oedd y tŷ Awstinaidd cyntaf a sefydlwyd yng Nghymru, dan nawdd Hugh de Lacy, arglwydd "
    "Ewias; sylwodd pobl yr oes ar ei hinsawdd iach; esgobaeth ganoloesol Tyddewi; yn gysylltiedig â Llanthony Secunda "
    "(merch-dŷ), Weobley (cell) a Colp, Swydd Meath, Iwerddon (cell); erys rhannau helaeth o’r eglwys a daeth yr hen res "
    "orllewinol yn westy; eiddo Cadw, mynediad i’r cyhoedd, gwesty ar y safle.",
    url=_MW + "site/45")

CITES["lth-fi-pilgrimage"] = src(
    "Father Ignatius Memorial Trust", "Ymddiriedolaeth Goffa’r Tad Ignatius", "The Pilgrimage",
    "Father Ignatius Memorial Trust", "Ymddiriedolaeth Goffa’r Tad Ignatius",
    "The yearly pilgrimage walks about 3½ miles along the eastern side of the valley from St David’s Church, Llanthony, to "
    "Capel-y-ffin, with a service there and a procession to the monastery; the Trust gives the date each year.",
    "Mae’r bererindod flynyddol yn cerdded tua 3½ milltir ar hyd ochr ddwyreiniol y cwm o Eglwys Dewi Sant, Llanddewi Nant "
    "Hodni, i Gapel-y-ffin, gyda gwasanaeth yno a gorymdaith i’r fynachlog; mae’r Ymddiriedolaeth yn rhoi’r dyddiad bob blwyddyn.",
    url="https://fatherignatius.org.uk/the-pilgrimage/")

CITES["lth-mw-found"] = src(
    "Monastic Wales: the foundation", "Monastic Wales: y sefydlu", "Event detail for site: Llanthony Prima, 1108x1118: Foundation; with event 339 (1108x35: Reputation)",
    _MW_BY[0], _MW_BY[1],
    "According to the foundation history of the house, Llanthony had its origins in the late eleventh century when William "
    "de Lacy, a knight in the service of Hugh de Lacy (died about 1115), sought to live as a hermit in the valley, where a "
    "former chapel dedicated to St David stood; in 1103 he was joined by a hermit-priest, Ernisius, who had been chaplain "
    "to Henry I's queen, Matilda; the two dwelt together ‘in one mind and one heart, strengthened in Christ’; they rebuilt "
    "the chapel and in 1108 the new church was dedicated to St John the Baptist by Bishop Urban of Llandaff and Bishop "
    "Reinhelm of Hereford; Anselm, archbishop of Canterbury (died 1109), advised them to form an Augustinian community under "
    "Ernisius as prior, with Hugh de Lacy, lord of Ewyas, as patron; since there were no other Augustinian houses in Wales, "
    "canons were brought from Aldgate (London), Colchester and Merton to teach the Augustinian way of life; the community "
    "was officially established perhaps as late as 1118; the canons had the right to elect their own prior. Event 339: "
    "Bishop Roger of Salisbury (died 1139) visited and praised the place to the king, saying the whole treasure of the king "
    "and his realm would not suffice to build such a cloister, meaning the circle of mountains.",
    "Yn ôl hanes sefydlu’r tŷ, dechreuodd Llanddewi Nant Hodni ddiwedd yr unfed ganrif ar ddeg pan geisiodd William de "
    "Lacy, marchog yng ngwasanaeth Hugh de Lacy (bu farw tua 1115), fyw fel meudwy yn y cwm, lle safai hen gapel i Ddewi "
    "Sant; yn 1103 ymunodd offeiriad-feudwy ag ef, Ernisius, a fu’n gaplan i Matilda, brenhines Harri I; buont fyw ynghyd "
    "‘ag un meddwl ac un galon, wedi’u cryfhau yng Nghrist’; ailgodasant y capel ac yn 1108 cysegrwyd yr eglwys newydd i "
    "Ioan Fedyddiwr gan yr Esgob Urban o Landaf a’r Esgob Reinhelm o Henffordd; cynghorodd Anselm, archesgob Caergaint (bu "
    "farw 1109), hwy i ffurfio cymuned Awstinaidd dan Ernisius yn brior, gyda Hugh de Lacy, arglwydd Ewias, yn noddwr; gan "
    "nad oedd tŷ Awstinaidd arall yng Nghymru, daethpwyd â chanoniaid o Aldgate (Llundain), Colchester a Merton i ddysgu "
    "ffordd Awstin; sefydlwyd y gymuned yn swyddogol efallai mor hwyr â 1118; roedd gan y canoniaid hawl i ethol eu prior "
    "eu hunain. Digwyddiad 339: ymwelodd yr Esgob Roger o Salisbury (bu farw 1139) a chanmol y lle i’r brenin.",
    url=_MW + "event/205")

CITES["lth-mw-1135"] = src(
    "Monastic Wales: the canons go to Gloucester", "Monastic Wales: y canoniaid yn mynd i Gaerloyw", "Event detail for site: Llanthony Prima, 1135: Dispersal; 1136: Founds cell; c. 1140–70: Decline",
    _MW_BY[0], _MW_BY[1],
    "In the troubles of 1135 the community, then about forty canons, sought refuge first in Hereford with the former prior, "
    "Bishop Robert, and then at Gloucester; a few stalwarts remained at the Welsh house throughout. In 1136 Miles of Gloucester, later Earl of "
    "Hereford, gave the canons a site at Hyde, just outside Gloucester, founded as a cell of Llanthony and later known as "
    "Llanthony Secunda; its church was dedicated in September 1137; the move was meant to be temporary, leaving thirteen "
    "canons at Gloucester when the rest returned, but they were reluctant to leave. Event 711: religious life at Llanthony "
    "declined as most of the community stayed at Gloucester, and books, relics and even the bell were taken from the mother "
    "house; Prior Clement (about 1150–70) insisted that every canon of Gloucester should spend time at the Welsh house.",
    "Yn helbulon 1135 aeth y gymuned, tua deugain o ganoniaid bryd hynny, i loches yn gyntaf yn Henffordd gyda’r cyn-brior, "
    "yr Esgob Robert, ac yna i Gaerloyw; arhosodd ychydig o rai ffyddlon yn y tŷ yng Nghymru drwy’r cyfan. Yn 1136 rhoddodd "
    "Miles o Gaerloyw, a ddaeth yn Iarll Henffordd yn ddiweddarach, safle i’r canoniaid yn Hyde, ychydig y tu allan i Gaerloyw, yn gell i Landdewi Nant Hodni, a "
    "elwid wedyn yn Llanthony Secunda; cysegrwyd ei heglwys ym Medi 1137; bwriedid i’r symud fod dros dro, ond roedd y "
    "canoniaid yn amharod i adael. Digwyddiad 711: dirywiodd y bywyd crefyddol yn Llanddewi Nant Hodni wrth i’r rhan fwyaf "
    "aros yng Nghaerloyw, a chymerwyd llyfrau, creiriau a hyd yn oed y gloch o’r fam-dŷ; mynnodd y Prior Clement (tua "
    "1150–70) fod pob canon o Gaerloyw yn treulio amser yn y tŷ yng Nghymru.",
    url=_MW + "event/208")

CITES["lth-mw-1205"] = src(
    "Monastic Wales: separation and recovery", "Monastic Wales: gwahanu ac adfer", "Event detail for site: Llanthony Prima, 1205: Formal separation; 1177x1210: Recovery; 1217: Building work; c. 1212 and c. 1214: Concession and charter",
    _MW_BY[0], _MW_BY[1],
    "In July 1205 a commission set up by Innocent III agreed that the two monasteries should be separate, each with its own "
    "prior, the property shared equally; for twelve years the revenues of Duleek church in Ireland were to go to Llanthony "
    "Prima to help complete its church (event 709). Thanks to Hugh de Lacy II and his son Walter the community gained "
    "valuable interests in Ireland after the Anglo-Norman conquest there, among them the church of Colp (event 712). The "
    "rebuilding of the church was completed in 1217, financed largely by lands and revenues in Ireland (event 435). About "
    "1212 the canons were granted the right to elect their own prior in a vacancy without consulting Walter de Lacy (event "
    "710); about 1214 Walter de Lacy, great-great-nephew of the founder, granted them an extensive charter (event 713).",
    "Ym mis Gorffennaf 1205 cytunodd comisiwn a sefydlwyd gan Innocent III y dylai’r ddwy fynachlog fod ar wahân, pob un â’i phrior "
    "ei hun, a’r eiddo wedi’i rannu’n deg; am ddeuddeng mlynedd roedd incwm eglwys Duleek yn Iwerddon i fynd i Landdewi Nant "
    "Hodni i helpu gorffen ei heglwys. Drwy Hugh de Lacy II a’i fab Walter cafodd y gymuned fuddiannau gwerthfawr yn "
    "Iwerddon, yn eu plith eglwys Colp. Gorffennwyd ailgodi’r eglwys yn 1217, gydag arian o diroedd Iwerddon yn bennaf. Tua "
    "1212 cafodd y canoniaid hawl i ethol eu prior heb ymgynghori â Walter de Lacy; tua 1214 rhoddodd Walter de Lacy, "
    "gor-or-nai’r sylfaenydd, siarter helaeth iddynt.",
    url=_MW + "event/709")

CITES["lth-mw-braose"] = src(
    "Monastic Wales: Reginald de Braose's charter", "Monastic Wales: siarter Reginald de Braose", "Event detail for site: Llanthony Prima, 1216x1220: Charter; with c. 1291: Wealth",
    _MW_BY[0], _MW_BY[1],
    "Reginald de Braose, lord of Abergavenny and Brecon, granted a charter soon after he was restored to his estates; it "
    "confirmed the grants of Brian fitz Count and added his own gifts: a mansion house outside Abergavenny, a cottage in the "
    "market place, fishing rights and acorns for the community's swine; confirmed by Edward I in 1293 (event 714). Event "
    "691: the Taxatio of about 1291 put Llanthony's income at about £160, and its spiritualities in Ireland, some £71, would "
    "bring the total to about £230.",
    "Rhoddodd Reginald de Braose, arglwydd y Fenni a Brycheiniog, siarter yn fuan wedi iddo gael ei ystadau’n ôl; "
    "cadarnhaodd roddion Brian fitz Count ac ychwanegu ei roddion ei hun: plasty y tu allan i’r Fenni, bwthyn yn y "
    "farchnad, hawliau pysgota a mes i foch y gymuned; cadarnhawyd gan Edward I yn 1293. Digwyddiad 691: rhoddodd y "
    "Taxatio tua 1291 incwm o tua £160, a byddai ei incwm eglwysig yn Iwerddon, tua £71, yn dod â’r cyfan i tua £230.",
    url=_MW + "event/714")

CITES["lth-mw-1242"] = src(
    "Monastic Wales: praise of 1242", "Monastic Wales: canmoliaeth 1242", "Event detail for site: Llanthony Prima, 1242: Praised",
    _MW_BY[0], _MW_BY[1],
    "Archbishop Albert of Armagh praised the priory, where he had himself taken refuge: ‘Situated in the midst of two "
    "warring nations … you extend the hands of charity to both, being liberal to guests, merciful to the poor and "
    "compassionate towards the weak and infirm.’",
    "Canmolodd yr Archesgob Albert o Armagh y priordy, lle cawsai ef ei hun loches: ‘Rydych yn sefyll rhwng dwy genedl "
    "ryfelgar … ac yn estyn dwylo cariad i’r ddwy, yn hael i westeion, yn drugarog wrth y tlodion ac yn dosturiol wrth y "
    "gwan a’r methedig.’",
    url=_MW + "event/466")

CITES["lth-mw-1402"] = src(
    "Monastic Wales: the Glyndŵr rising", "Monastic Wales: gwrthryfel Glyndŵr", "Event detail for site: Llanthony Prima, 1402x1405: Glyn Dŵr revolt",
    _MW_BY[0], _MW_BY[1],
    "The priory suffered considerable damage in the rising; royal officials suspected Prior John Welyngton of supporting "
    "Owain Glyn Dŵr and the priory's Irish holdings were seized, but Henry IV restored them in 1404, the prior having lent "
    "the king £13; in 1405 Henry IV acknowledged the damage suffered by the canons and allowed them to acquire a burgage in "
    "Hereford as a safe house for their valuables.",
    "Cafodd y priordy niwed mawr yn y gwrthryfel; amheuai swyddogion y brenin fod y Prior John Welyngton yn cefnogi Owain "
    "Glyndŵr a chymerwyd tiroedd Iwerddon, ond adferodd Harri IV hwy yn 1404, wedi i’r prior roi benthyg £13 i’r brenin; yn "
    "1405 cydnabu Harri IV y niwed a gafodd y canoniaid a’u caniatáu i gael bwrdais-dir yn Henffordd yn lle diogel i’w "
    "trysorau.",
    url=_MW + "event/721")

CITES["lth-mw-1481"] = src(
    "Monastic Wales: the union of 1481", "Monastic Wales: uno 1481", "Event detail for site: Llanthony Prima, 1481: the union of the two priories; 1504: Union finalised; 1522: Fiscal demands",
    _MW_BY[0], _MW_BY[1],
    "Llanthony Prima, originally the mother house, became a cell of its daughter, Llanthony Secunda; Henry Dene, prior of "
    "Llanthony Secunda, paid Edward IV some 300 marks to merge the two houses, there being only four canons and a prior at "
    "the Welsh house; Llanthony Secunda was to maintain a prior and four canons there; Pope Sixtus IV approved the union in "
    "1482 and it was finalised in March 1504 (event 743). In 1522 Llanthony Prima paid £20 towards the king's expenses in "
    "France, while £200 was demanded from Llanthony Secunda (event 722).",
    "Daeth Llanddewi Nant Hodni, y fam-dŷ gwreiddiol, yn gell i’w merch, Llanthony Secunda; talodd Henry Dene, prior "
    "Llanthony Secunda, tua 300 marc i Edward IV i uno’r ddau dŷ, gan nad oedd ond pedwar canon a phrior yn y tŷ yng "
    "Nghymru; roedd Llanthony Secunda i gynnal prior a phedwar canon yno; cymeradwyodd y Pab Sixtus IV yr uno yn 1482 a’i "
    "gwblhau ym Mawrth 1504. Yn 1522 talodd Llanddewi Nant Hodni £20 at gostau’r brenin yn Ffrainc, a mynnwyd £200 gan "
    "Llanthony Secunda.",
    url=_MW + "event/213")

CITES["lth-mw-dissol"] = src(
    "Monastic Wales: the Dissolution", "Monastic Wales: y Diddymu", "Event detail for site: Llanthony Prima, 1538: Dissolution; c. 1535: Wealth; 1534: Act of Supremacy",
    _MW_BY[0], _MW_BY[1],
    "On 10 March 1538 David Kempe, alias Mathewe, surrendered Llanthony Prima; Llanthony Secunda was dissolved at the same "
    "time; there were four canons at Llanthony; Nicholas Arnold, a member of the royal household, received all its holdings "
    "in England and Wales (event 206). The Valor Ecclesiasticus gave a net income of £112 0s 5d, and each Maundy Thursday "
    "the priory gave 6s 8d in alms to the poor (event 707). Prior John Ambrose acknowledged the royal supremacy in 1534 "
    "(event 690).",
    "Ar 10 Mawrth 1538 ildiodd David Kempe, alias Mathewe, Landdewi Nant Hodni; diddymwyd Llanthony Secunda yr un pryd; "
    "roedd pedwar canon yn Llanddewi Nant Hodni; cafodd Nicholas Arnold, aelod o lys y brenin, ei holl diroedd yng Nghymru "
    "a Lloegr. Rhoddodd y Valor Ecclesiasticus incwm clir o £112 0s 5c, a phob Dydd Iau Cablyd rhoddai’r priordy 6s 8c o "
    "elusen i’r tlodion. Cydnabu’r Prior John Ambrose oruchafiaeth y brenin yn 1534.",
    url=_MW + "event/206")

CITES["lth-coxe"] = src(
    "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 22, pp. 209–219: Excursion to Lanthony Abbey, situation and ruins, history",
    _COXE_BY[0], _COXE_BY[1],
    "Mr Wyndham was the first modern tourist to turn travellers to the ruins; the abbey was built like a cathedral in the "
    "shape of a Roman cross, 212 feet from the west door to the east end, 50 feet broad with the aisles, the transept 100 "
    "feet from north to south; the nave is parted from each aisle by eight pointed arches, with an upper tier of Norman "
    "arches; two sides of the central tower remain; Sir Richard Hoare took the sketches for the engravings; the ruins were "
    "wholly free from ivy; the monk of Lanthony, in the account preserved in Dugdale and translated by Atkyns, wrote that "
    "William ‘continued his hard armour on his body until it was worn out with rust and age’, that Queen Maud slipped a "
    "large purse of gold into his shirt, which he took only that she might adorn the church, and that ‘There stands in a "
    "deep valley a conventual church, situated to promote true religion, beyond almost all the churches in England; quiet "
    "for contemplation, and retired for conversation with the Almighty’; the spacious mountains had ‘fruitful pastures, and "
    "rich meadows for feeding cattle’; Robert de Betun, bishop of Hereford, kept the canons at Hereford for two years at "
    "his own charge; at Gloucester they built a church within a year; even the bells were carried to Gloucester.",
    "Mr Wyndham oedd y teithiwr modern cyntaf i dynnu sylw at yr adfeilion; codwyd yr abaty fel eglwys gadeiriol ar ffurf "
    "croes Rufeinig, 212 troedfedd o’r drws gorllewinol i’r pen dwyreiniol, 50 troedfedd o led gyda’r eiliau, a’r "
    "transept 100 troedfedd o’r gogledd i’r de; mae wyth bwa pigfain yn gwahanu corff yr eglwys oddi wrth bob eil, a rhes "
    "o fwâu Normanaidd uwch eu pennau; erys dwy ochr o’r tŵr canol; Syr Richard Hoare a wnaeth y brasluniau; roedd yr "
    "adfeilion yn rhydd o eiddew; ysgrifennodd mynach Llanddewi Nant Hodni fod William wedi gwisgo’i arfwisg galed nes iddi "
    "dreulio gan rwd a henaint, i’r Frenhines Maud lithro pwrs mawr o aur i’w grys, ac am yr eglwys mewn cwm dwfn ‘a "
    "osodwyd i hybu gwir grefydd’; cadwodd Robert de Betun, esgob Henffordd, y canoniaid yn Henffordd am ddwy flynedd ar ei "
    "gost ei hun; aed â’r clychau hyd yn oed i Gaerloyw.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["lth-gerald-roger"] = src(
    "Gerald of Wales, Itinerary", "Gerallt Gymro, Hanes y Daith", "The Itinerary through Wales, book I, chapter III, pp. 36–39 (Sir Richard Colt Hoare's translation)",
    "Gerald of Wales, translated by Sir Richard Colt Hoare (Everyman edition), Internet Archive",
    "Gerallt Gymro, cyfieithiad Saesneg Syr Richard Colt Hoare (argraffiad Everyman), Internet Archive",
    "Roger, bishop of Salisbury, then prime minister, praised the place to Henry I and ended: ‘Why should I say more? the "
    "whole treasure of the king and his kingdom would not be sufficient to build such a cloister’, meaning the cloister of "
    "mountains by which the church is on every side surrounded; William and his companion prayed that the place might "
    "never attain great possessions and would not let the wooded parts of the valley be cleared; two of those holy men lie "
    "buried before the high altar; ‘Let the active therefore reside there, the contemplative here; there the pursuit of "
    "terrestrial riches, here the love of celestial delights’; the church was ‘covered with lead, and built of wrought "
    "stone’; Hoare's note says William of Wycombe succeeded Robert de Braci, who had to leave on account of the hostile "
    "molestation the house received from the Welsh.",
    "Canmolodd Roger, esgob Salisbury, prif weinidog y dydd, y lle i Harri I gan orffen: ni fyddai holl drysor y brenin a’i "
    "deyrnas yn ddigon i godi’r fath glas, gan olygu clas y mynyddoedd sydd o amgylch yr eglwys ar bob tu; gweddïai "
    "William a’i gydymaith na fyddai’r lle byth yn cael cyfoeth mawr; mae dau o’r gwŷr sanctaidd hynny wedi’u claddu o "
    "flaen yr allor fawr; ‘Bydded i’r gweithgar fyw yno, a’r myfyrgar yma’; roedd yr eglwys ‘wedi’i thoi â phlwm, a’i "
    "chodi o gerrig nadd’.",
    url="https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")

CITES["lth-vch-secunda"] = src(
    "Victoria County History, Gloucestershire", "Victoria County History, Swydd Gaerloyw", "Houses of Augustinian canons: The priory of Lanthony by Gloucester, A History of the County of Gloucester, vol. 2 (1907), pp. 87–91",
    "British History Online", "British History Online",
    "The greater number of the canons, under the prior Robert de Braci, stayed with the bishop of Hereford for two years "
    "at his expense; in 1136 Milo, earl of Hereford, offered them a hide of land close to Gloucester; on 10 September 1137 "
    "the new church was dedicated to the Virgin by Robert, bishop of Hereford, and Simon, bishop of Worcester; the new "
    "foundation was called Lanthony Secunda to distinguish it from the Welsh house, thenceforth Lanthony Prima; in 1146 "
    "Pope Eugenius III decreed that the house at Gloucester should remain a cell of the mother church of St John the "
    "Baptist; the chronicler heard canons say they wished each stone of the mother church were a hare; the books, silken "
    "cloths, charters and even the bells were taken to Gloucester; in 1205 each house was to have its own prior and "
    "convent; in 1481 Edward IV granted Lanthony Prima to Henry Deane and the convent at Gloucester for a fine of three "
    "hundred marks, and it was served thereafter by a prior and four canons from that house.",
    "Arhosodd y rhan fwyaf o’r canoniaid, dan y prior Robert de Braci, gydag esgob Henffordd am ddwy flynedd ar ei gost; "
    "yn 1136 cynigiodd Milo, iarll Henffordd, hid o dir ger Caerloyw; ar 10 Medi 1137 cysegrwyd yr eglwys newydd i’r Forwyn "
    "gan Robert, esgob Henffordd, a Simon, esgob Caerwrangon; galwyd y tŷ newydd yn Lanthony Secunda i’w wahaniaethu oddi "
    "wrth y tŷ yng Nghymru, Lanthony Prima o hynny ymlaen; clywodd y croniclydd ganoniaid yn dymuno bod pob carreg o’r "
    "fam-eglwys yn ysgyfarnog; aed â’r llyfrau, y llieiniau sidan, y siarteri a hyd yn oed y clychau i Gaerloyw; yn 1481 "
    "rhoddodd Edward IV Lanthony Prima i Henry Deane a chymuned Caerloyw am ddirwy o dri chant o farciau.",
    url="https://www.british-history.ac.uk/vch/glos/vol2/pp87-91")


LONG["llanthony"] = dict(
    en=[
        "Priordy Llanddewi Nant Hodni, Llanthony Priory, stands in the deep, quiet Vale of Ewyas in the Black Mountains. "
        "Long before the priory, a humble chapel of St David stood here by the Hodni, and Gerald of Wales thought the place "
        "better suited to a life of prayer than all the monasteries of Britain.[[cite:g78-gerald-llanthony,g09-gerald-llanthony,g73-cadw-llanthony]] "
        "It was the first house of Augustinian canons in Wales, and no Augustinian house in Britain stood higher in the "
        "hills; its great church of about 1175 to 1220 still raises its pointed arches against the slopes of the "
        "Hatterrall ridge.[[cite:lth-mw-site,g73-cadw-llanthony]]",
        "|| Cymraeg name | Priordy Llanddewi Nant Hodni, the church of Dewi by the Hodni[[cite:g78-gerald-llanthony,f15b-gerald-nanthodeni]]",
        "|| Church consecrated | 1108[[cite:g09-cadw-llanthony,g78-gerald-llanthony]]",
        "|| Priory founded | about 1108–1118, for Augustinian canons[[cite:g73-cadw-llanthony]]",
        "|| Great church | built about 1175–1220[[cite:g73-cadw-llanthony]]",
        "|| Daughter house | Llanthony Secunda, Gloucester, 1136[[cite:lth-mw-1135,lth-vch-secunda]]",
        "|| Dissolved | 10 March 1538[[cite:lth-mw-dissol]]",
        "|| Today | In state guardianship since 1963, cared for by Cadw[[cite:g73-cadw-llanthony]]",
        "## A Valley of Saints Before the Canons",
        "The Vale of Ewyas was holy ground long before the canons came, and it belongs to the oldest Christian story of "
        "Wales. The monasteries of Dyfrig, the great bishop of the south-east, and of his "
        "disciples lay in Ewyas and Erging.[[cite:g62-lbs-dyfrig]] Beuno, who studied at Caerwent, was given land in Ewyas "
        "by Ynyr Gwent, the place now called Llanfeuno near Longtown.[[cite:f24c-lbs1-beuno]]",
        "The Welsh name, Llanddewi Nant Hodni, means the church of Dewi by the Hodni. Gerald explains it with care. The "
        "stream is the Hodni, and the place was first called Lanhodeni, but its true Cymraeg (Welsh) name, he says, is "
        "Nanthodeni, for nant means a running stream, and the people of the valley still called it Landewi Nanthodeni, the "
        "church of St David upon the Hodni. The English, he adds, corruptly called it Lanthoni.[[cite:f15b-gerald-nanthodeni,g78-gerald-llanthony]] "
        "On that spot, he wrote, the humble chapel of David had stood, ‘decorated only with moss and ivy’.[[cite:g09-gerald-llanthony]]",
        "## The Knight and the Chaplain",
        "Gerald says the place was founded by two hermits. The first was William de Lacy, a knight in the service of Hugh "
        "de Lacy, lord of Ewyas, who came to the valley at the end of the eleventh century to live as a hermit beside the "
        "ruined chapel of St David.[[cite:lth-mw-found,g78-gerald-llanthony]] The monk of Llanthony who wrote the house’s "
        "history tells how he laid aside his belt for a rope and his fine linen for haircloth, and how he ‘continued his "
        "hard armour on his body until it was worn out with rust and age’.[[cite:lth-coxe]]",
        "Sir Richard Colt Hoare’s notes on Gerald give 1103 as the year the knight settled at the chapel to pray, and in that year he was joined by a hermit-priest, Ernisius, who had been chaplain to Matilda, "
        "the queen of Henry I. The two lived together, the chronicler wrote, ‘in one mind and one heart, strengthened in "
        "Christ’.[[cite:g78-gerald-llanthony,lth-mw-found]] The queen once slipped a large purse of gold inside William’s "
        "rough shirt, and he kept it only so that she might adorn the church.[[cite:lth-coxe]]",
        "William and Ernisius rebuilt the chapel, and in 1108 a new church was consecrated and dedicated to St John the "
        "Baptist by Bishop Urban of Llandaff and Bishop Reinhelm of Hereford.[[cite:lth-mw-found,g09-cadw-llanthony]] Cadw’s "
        "record credits Hugh de Lacy with building that church, on the site of the hermitage ‘on the supposed site of a "
        "Chapel founded by St David himself’.[[cite:g09-cadw-llanthony]]",
        "## The First Augustinian House in Wales",
        "Anselm, archbishop of Canterbury, advised the hermits to form a community of Augustinian canons, with Ernisius as "
        "prior and Hugh de Lacy as patron. There was no other Augustinian house in Wales, so canons came from Aldgate in "
        "London, from Merton and from Colchester to teach the way of life, and the new priory was soon filled with forty "
        "canons.[[cite:lth-mw-found,g78-gerald-llanthony,g73-cadw-llanthony]] The new community was "
        "formally settled between 1108 and 1118, and its canons kept the right to choose their own prior.[[cite:lth-mw-found]]",
        "Its fame reached the royal court. Roger, bishop of Salisbury, the king’s chief minister, came to see it, and "
        "spent most of a day praising it to Henry I before ending with a riddle:[[cite:lth-gerald-roger,lth-mw-found]]",
        "> Why should I say more? the whole treasure of the king and his kingdom would not be sufficient to build such a cloister. | Bishop Roger of Salisbury, in Gerald of Wales, Itinerary through Wales[[cite:lth-gerald-roger]]",
        "Having held the court in suspense, he explained that he meant the cloister of mountains which surrounded the "
        "church on every side.[[cite:lth-gerald-roger,g09-gerald-llanthony]] The two hermits wanted no riches. They prayed "
        "that the house might never grow wealthy, turned away offers of manors and churches, and would not let the woods "
        "of the valley be cleared. Gerald adds that two of these holy men lie buried before the high altar.[[cite:lth-gerald-roger]]",
        "## Gerald’s Valley",
        "In the Itinerary of his journey through Wales in 1188, Gerald of Wales wrote of the narrow vale, encircled by "
        "mountains:[[cite:g78-gerald-llanthony]]",
        "> In the deep vale of Ewyas, which is about an arrow-shot broad, encircled on all sides by lofty mountains, stands the church of Saint John the Baptist. | Gerald of Wales, Itinerary through Wales[[cite:g78-gerald-llanthony]]",
        "It was, he wrote, ‘a situation truly calculated for religion, and more adapted to canonical discipline, than all "
        "the monasteries of the British isle’.[[cite:g78-gerald-llanthony]] He writes of frequent rains, strong winds and "
        "winter clouds, yet of air so healthy that canons worn out at the daughter house near Gloucester came home to their "
        "mother and soon grew well again. From the cloister they could see the mountain tops touching the sky and herds of "
        "wild deer feeding on them, and the sun did not rise above the heights until about the hour of prime.[[cite:f15b-gerald-nanthodeni]]",
        "## The Welsh Return and Llanthony Secunda",
        "When Henry I died in 1135, the Cymry (the Welsh) rose across the south and won back much of the land taken from "
        "them, and the valley was at war. The canons, about forty of them, could not stay. Most went first to Hereford, to "
        "their former prior Robert de Bethune, now bishop there, who kept them for two years at his own cost; a few stayed "
        "on in the valley throughout.[[cite:lth-mw-1135,lth-coxe,lth-vch-secunda]] In 1136 Miles of Gloucester, later Earl of Hereford, gave "
        "them land at Hyde, just outside Gloucester, and on 10 September 1137 their new church was dedicated to the Virgin "
        "Mary. It took the name of the mother house and was called Llanthony Secunda.[[cite:lth-mw-1135,lth-vch-secunda]]",
        "Yet the priory at Nant Hodni lived on, and its great church was built between about 1175 and "
        "1220.[[cite:g73-cadw-llanthony,g78-gerald-llanthony]] Gloucester was meant to be a refuge for a time only, but "
        "the canons grew fond of the town and its rich meadows, and the chronicler heard some of them say they wished "
        "every stone of the mother church were a hare. Books, silk vestments, charters and even the bells were carried "
        "away to Gloucester.[[cite:lth-vch-secunda,lth-mw-1135,lth-coxe]] Prior Clement, who loved the Welsh house as a "
        "place of study and prayer, insisted that the canons of Gloucester take their turn in the valley.[[cite:lth-mw-1135,lth-vch-secunda]]",
        "Gerald took the side of the mother house. ‘Let the active therefore reside there, the contemplative here,’ he "
        "wrote, ‘there the pursuit of terrestrial riches, here the love of celestial delights’.[[cite:lth-gerald-roger]] "
        "In July 1205 a commission of Pope Innocent III made the two houses separate, each with its own prior, and the "
        "property was shared between them.[[cite:lth-mw-1205,lth-vch-secunda]]",
        "## The Lands of the Priory",
        "The mountains around the priory became a great estate. When the priory was founded, Hugh de Lacy granted it a "
        "number of manors in the lordship of Ewyas and beyond, the largest of them Cwmyoy.[[cite:g82-ewyaslacy-llanthony]] Walter de Lacy, son of a later Hugh de Lacy, gave "
        "them ‘all the valley in which the said church is situated’, so that from an early date the priory held some "
        "20,000 acres around it, and it held lands in County Meath in Ireland as well.[[cite:t3e-ewyas-llanthony]] About "
        "1214 Walter granted the canons a full charter of their lands.[[cite:lth-mw-1205]]",
        "Its own chronicler praised the ‘very fruitful pastures… and rich meadows for feeding cattle’. The priory sent "
        "cheese to the royal household, and in the sixteenth century it still paid 20 pounds of beeswax a year to St "
        "Davids Cathedral, a link with the house of Dewi whose chapel had stood here first. Within its partly walled "
        "precinct were gardens and orchards of 12 acres, three fishponds, a dovecote and a great barn, and the main "
        "gatehouse still stands as a barn today.[[cite:t3e-ewyas-llanthony]]",
        "Gifts came from the lords of the March around. Soon after 1216 Reginald de Braose, lord of Abergavenny and "
        "Brecon, gave the canons a house outside Abergavenny, a cottage in its market place, fishing rights and acorns for "
        "their pigs.[[cite:lth-mw-braose]] About 1291 the priory’s income was put at some £160, and about £230 with its "
        "churches in Ireland.[[cite:lth-mw-braose]]",
        "## The Great Church",
        "The great church was built mostly in the late twelfth and early thirteenth centuries, its east end and transepts "
        "about 1175 to 1200 with a grant from Henry II, and the nave and west front about 1200 to 1220 in the Early English "
        "style.[[cite:g73-cadw-llanthony]] Its builders were helped by the gifts of Hugh de Lacy and his son Walter in "
        "Ireland; for twelve years after 1205 the income of the Irish church of Duleek went to finish it, and the "
        "rebuilding was completed in 1217.[[cite:lth-mw-1205]] Gerald saw a church ‘covered with lead, and built of wrought "
        "stone’.[[cite:lth-gerald-roger]]",
        "When William Coxe described the ruins in 1801, the church ran 212 feet from the west door to the east end and 50 "
        "feet across its aisles, with transepts 100 feet from north to south. Eight pointed arches on each side of the "
        "nave carried an upper tier of round Norman arches, and two sides of the central tower still stood.[[cite:lth-coxe]] "
        "It is a building of the moment when the pointed arch was taking over from the round one, and both stand side by "
        "side in its walls.[[cite:lth-coxe,g73-cadw-llanthony]]",
        "The house kept its name for charity. In 1242 Albert, archbishop of Armagh, who had found shelter there, wrote to "
        "the canons that, ‘situated in the midst of two warring nations’, they extended ‘the hands of charity to both, "
        "being liberal to guests, merciful to the poor and compassionate towards the weak and infirm’.[[cite:lth-mw-1242]]",
        "## War, Union and Surrender",
        "During the rising of 1402 to 1406 the priory was held by followers of Owain Glyndŵr.[[cite:t3e-ewyas-llanthony]] "
        "The canons’ buildings suffered heavily in those years, and in 1405 Henry IV allowed them a house in Hereford in "
        "which to keep their valuables safe.[[cite:lth-mw-1402]]",
        "In 1481 it became a cell of Llanthony Secunda. Only a prior and four canons were then living in the valley, and "
        "the prior of Gloucester paid Edward IV 300 marks for the union, which was settled in March 1504.[[cite:t3e-ewyas-llanthony,lth-mw-1481,lth-vch-secunda]] "
        "In 1534 Prior John Ambrose accepted the king as head of the Church, and the Valor Ecclesiasticus of 1535 put the "
        "house’s clear income at £112 0s 5d; every Maundy Thursday the canons still gave 6s 8d to the poor.[[cite:lth-mw-dissol]]",
        "On 10 March 1538 the prior, David Kempe, also called Mathewe, surrendered the priory, and Llanthony Secunda was "
        "dissolved with it. Four canons remained.[[cite:lth-mw-dissol]] After the Dissolution in 1538 it passed to Sir "
        "Nicholas Arnold.[[cite:t3e-ewyas-llanthony,lth-mw-dissol]]",
        "## The Church of St David",
        "After the priory closed in 1538, the building thought to have been its infirmary hall and chapel became the "
        "parish church of St David.[[cite:g73-cadw-llanthony,g78-cadw-stdavid-llanthony,g78-procter-llanthony]] It stands a "
        "short way south of the priory buildings. Tradition says William de Lacy built it and that it was consecrated in "
        "1108; its fireplaces support the view that it served the sick canons, and its bell is dated 1792. Cadw lists it at "
        "Grade I as an important church and a monastic building that survives almost whole.[[cite:g78-cadw-stdavid-llanthony]] "
        "So the name of Dewi, the first saint of the valley, is still spoken in a church at Llanthony.",
        "## Poets, Painters and a Proposal",
        "When the canons had gone, the ruins drew a new kind of pilgrim. Henry Wyndham was the first modern traveller to "
        "send visitors here, and Coxe came here several times, once with Sir Richard Colt Hoare, whose sketches became the "
        "engravings in his book; he found the ruins free of ivy, their grey stone turned yellow with age.[[cite:lth-coxe]] "
        "J. M. W. Turner pictured the ruins in 1794.[[cite:g78-tate-llanthony]] His painting, with its cloud, rain and "
        "rushing water, showed the grandeur of the place, and Llanthony later inspired the poet Walter Savage Landor and "
        "the writer Bruce Chatwin.[[cite:fin2-db-llanthony]] John Sell Cotman painted Llanthony Abbey too, in 1801, and the "
        "Tate keeps both men’s pictures.[[cite:g78-tate-llanthony]]",
        "Landor bought the estate in 1809 for £20,000 and lived here from 1809 to 1811.[[cite:g73-cadw-llanthony,g73-cadw-abbeyhotel]] "
        "He planted trees and avenues and began a mansion at Siarpal that was never finished, writing to Southey in 1812 "
        "that from over the Hatterrall rocks he could see his trees and hear his flocks.[[cite:t3e-ewyas-llanthony]]",
        "In June 1941 the poet Alun Lewis, of Cwmaman, asked Gweno Ellis to marry him at Llanthony Abbey, and they were "
        "married in Gloucester that July.[[cite:f27b-cvhs-gweno]]",
        "## The Abbey Hotel",
        "Part of the old buildings is now the Abbey Hotel, which grew from the late-medieval lodgings of the prior and the "
        "priory’s south-west tower and was remodelled in the early nineteenth century, perhaps by Landor himself.[[cite:g73-cadw-llanthony,g73-cadw-abbeyhotel]] "
        "Built into the west range of the cloister, it keeps the prior’s house in use, and travellers still sleep where the "
        "priors of Llanthony received their guests.[[cite:g73-cadw-abbeyhotel,lth-mw-site]]",
        "## The Chapel at the End",
        "A few miles up the Honddu lies Capel-y-ffin, the Chapel at the End, which has a church, two chapels, one of them a "
        "ruin, and very few houses. The little church, with a lopsided belfry and ancient yews round it, is only 25 feet by "
        "12, built for a congregation of no more than twenty, and its churchyard has a gravestone engraved by Eric Gill and "
        "two by his pupil Laurie Cribb. William and Dorothy Wordsworth walked this road, and so did the diarist Francis "
        "Kilvert.[[cite:g73-guardian-capel]]",
        "Father Ignatius, Joseph Leycester Lyne, built a monastery and chapel at Capel-y-ffin in 1870, four miles north of "
        "the priory, hoping to bring the monastic life back into the Anglican church.[[cite:g73-guardian-capel,g78-procter-llanthony]] "
        "One August morning, soon after the monks moved in, three boys saw a bright light in the form of a woman, taken to "
        "be the Virgin Mary.[[cite:g73-guardian-capel]] Pilgrims still come every year, at the end of the summer, and walk the "
        "three and a half miles up the valley from Llanthony to Capel-y-ffin; the Father Ignatius Memorial Trust gives the "
        "date.[[cite:lth-fi-pilgrimage]]",
        "In 1924 the monastery was sold to a religious community led by the artist, stonemason and writer Eric Gill, which "
        "stayed four years before moving on to Pigotts, near High Wycombe. The painter and poet David Jones, who was with "
        "them, painted The Orchard, Capel-y-ffin, in those years.[[cite:g73-guardian-capel]] So Father Ignatius and later "
        "Eric Gill made homes up the valley at Capel-y-ffin, and the call to prayer that first brought William de Lacy to "
        "Ewyas was heard in the valley again.[[cite:g78-procter-llanthony,g73-guardian-capel]]",
        "## Visiting",
        "The ruins have been in the guardianship of the state since 1963 and are maintained by Cadw, below the Hatterrall "
        "hills.[[cite:g73-cadw-llanthony,g73-cadw-abbeyhotel,g78-gerald-llanthony]] The arcades of the nave, the stump of "
        "the crossing tower and the west front stand open to the sky, the church of St David stands close by, and the "
        "hotel keeps the prior’s lodging and its tower.[[cite:g73-cadw-llanthony,g78-cadw-stdavid-llanthony,g73-cadw-abbeyhotel]]",
        "A knight in rusted armour and a queen’s chaplain made "
        "it a house of prayer; it was the first Augustinian priory in Wales, praised by a king’s minister, by Gerald of "
        "Wales and by an archbishop of Armagh; it outlived the flight of its canons to Gloucester, the wars of the March "
        "and the rising of Owain Glyndŵr. Painters and poets came after the canons, and the church that began as the "
        "humble chapel of Dewi by the Hodni has gathered the hopes of hermits, canons, painters and poets across nine "
        "centuries.[[cite:g78-gerald-llanthony,lth-mw-site,f27b-cvhs-gweno]]",
        "-> town-llanthony.html | Llanthony, the village and its name",
        "-> person-gerallt-gymro.html | Gerald of Wales, who described the vale of Ewyas",
        "-> person-dewi-sant.html | Dewi Sant, whose chapel stood here first",
        "-> person-dyfrig.html | Dyfrig, whose monasteries lay in Ewyas and Erging",
        "-> person-beuno.html | Beuno, given land in Ewyas",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, whose followers held the priory",
        "-> person-alun-lewis.html | Alun Lewis, who proposed at Llanthony in 1941",
        "-> person-david-jones-artist.html | David Jones, painter at Capel-y-ffin",
        "-> town-abergavenny.html | Abergavenny, the town at the foot of the valley",
        "-> place-abergavenny-priory.html | St Mary’s Priory, Abergavenny",
        "-> place-tintern.html | Tintern Abbey, another great house of Gwent",
        "-> place-llantarnam-abbey.html | Llantarnam Abbey, the Cistercians of Gwent",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Priordy Llanddewi Nant Hodni yn Nyffryn Ewias, dwfn a thawel, yn y Mynyddoedd Duon. Ymhell cyn y priordy, "
        "safai capel gostyngedig i Ddewi yma ger afon Hodni, a chredai Gerallt Gymro fod y lle’n fwy addas i fywyd o weddi "
        "na holl fynachlogydd Prydain.[[cite:g78-gerald-llanthony,g09-gerald-llanthony,g73-cadw-llanthony]] Hwn oedd y tŷ "
        "cyntaf o ganoniaid Awstinaidd yng Nghymru, ac ni safai unrhyw dŷ Awstinaidd ym Mhrydain yn uwch yn y bryniau; mae "
        "ei eglwys fawr o tua 1175 hyd 1220 yn dal i godi ei bwâu pigfain yn erbyn llethrau Crib y Darren.[[cite:lth-mw-site,g73-cadw-llanthony]]",
        "|| Enw Saesneg | Llanthony Priory; ystyr yr enw Cymraeg yw eglwys Dewi ger yr Hodni[[cite:g78-gerald-llanthony,f15b-gerald-nanthodeni]]",
        "|| Cysegru’r eglwys | 1108[[cite:g09-cadw-llanthony,g78-gerald-llanthony]]",
        "|| Sefydlu’r priordy | tua 1108–1118, i ganoniaid Awstinaidd[[cite:g73-cadw-llanthony]]",
        "|| Yr eglwys fawr | codwyd tua 1175–1220[[cite:g73-cadw-llanthony]]",
        "|| Merch-dŷ | Llanthony Secunda, Caerloyw, 1136[[cite:lth-mw-1135,lth-vch-secunda]]",
        "|| Diddymu | 10 Mawrth 1538[[cite:lth-mw-dissol]]",
        "|| Heddiw | Yng ngwarchodaeth y wladwriaeth ers 1963, yng ngofal Cadw[[cite:g73-cadw-llanthony]]",
        "## Cwm y Saint cyn y Canoniaid",
        "Roedd Dyffryn Ewias yn dir sanctaidd ymhell cyn i’r canoniaid ddod, ac mae’n perthyn i hanes Cristnogol hynaf "
        "Cymru. Yn Ewias ac Erging yr oedd mynachlogydd Dyfrig, esgob mawr y de-ddwyrain, a rhai ei "
        "ddisgyblion.[[cite:g62-lbs-dyfrig]] Rhoddodd Ynyr Gwent dir yn Ewias i Beuno, a fu’n astudio yng Nghaer-went, sef y "
        "lle a elwir heddiw’n Llanfeuno ger Longtown.[[cite:f24c-lbs1-beuno]]",
        "Ystyr yr enw Llanddewi Nant Hodni yw eglwys Dewi ger yr Hodni. Mae Gerallt yn egluro’r enw’n ofalus. Hodni yw’r "
        "nant, a Lanhodeni oedd enw cyntaf y lle, ond ei wir enw Cymraeg, meddai, yw Nanthodeni, gan fod nant yn golygu ffrwd "
        "redegog, a phobl y cwm yn dal i’w alw’n Landewi Nanthodeni, eglwys Dewi Sant ar yr Hodni. Mae’r Saeson, meddai, yn "
        "ei lygru’n Lanthoni.[[cite:f15b-gerald-nanthodeni,g78-gerald-llanthony]] Ar y llecyn hwnnw, ysgrifennodd, y safai "
        "capel gostyngedig Dewi, ‘heb addurn ond mwsogl ac eiddew’.[[cite:g09-gerald-llanthony]]",
        "## Y Marchog a’r Caplan",
        "Dywed Gerallt mai dau feudwy a sefydlodd y lle. Y cyntaf oedd William de Lacy, marchog yng ngwasanaeth Hugh de Lacy, "
        "arglwydd Ewias, a ddaeth i’r cwm ddiwedd yr unfed ganrif ar ddeg i fyw fel meudwy wrth gapel adfeiliedig Dewi "
        "Sant.[[cite:lth-mw-found,g78-gerald-llanthony]] Mae mynach Llanddewi Nant Hodni a ysgrifennodd hanes y tŷ yn adrodd "
        "sut y rhoddodd raff yn lle ei wregys a brethyn rhawn yn lle ei liain main, a sut y cadwodd ei arfwisg galed amdano "
        "‘nes iddi dreulio gan rwd a henaint’.[[cite:lth-coxe]]",
        "Yn ôl nodiadau Syr Richard Colt Hoare ar Gerallt, yn 1103 yr ymsefydlodd y marchog wrth y capel i weddïo, ac yn y flwyddyn honno ymunodd offeiriad-feudwy ag ef, Ernisius, a fu’n gaplan i Matilda, "
        "brenhines Harri I. Buont fyw ynghyd, meddai’r croniclydd, ‘ag un meddwl ac un galon, wedi’u cryfhau yng "
        "Nghrist’.[[cite:g78-gerald-llanthony,lth-mw-found]] Unwaith llithrodd y frenhines bwrs mawr o aur i mewn i grys garw "
        "William, ac fe’i cadwodd dim ond er mwyn iddi hi gael harddu’r eglwys.[[cite:lth-coxe]]",
        "Ailgododd William ac Ernisius y capel, ac yn 1108 cysegrwyd eglwys newydd i Sant Ioan Fedyddiwr gan yr Esgob Urban o "
        "Landaf a’r Esgob Reinhelm o Henffordd.[[cite:lth-mw-found,g09-cadw-llanthony]] Mae cofnod Cadw yn rhoi’r clod am "
        "godi’r eglwys honno i Hugh de Lacy, ar safle’r meudwyfa, lle credid i Ddewi Sant ei hun sefydlu capel.[[cite:g09-cadw-llanthony]]",
        "## Y Tŷ Awstinaidd Cyntaf yng Nghymru",
        "Cynghorodd Anselm, archesgob Caergaint, y meudwyon i ffurfio cymuned o ganoniaid Awstinaidd, gydag Ernisius yn brior "
        "a Hugh de Lacy yn noddwr. Nid oedd tŷ Awstinaidd arall yng Nghymru, felly daeth canoniaid o Aldgate yn Llundain, o "
        "Merton ac o Colchester i ddysgu’r ffordd o fyw, a chyn hir roedd deugain o ganoniaid yn y priordy "
        "newydd.[[cite:lth-mw-found,g78-gerald-llanthony,g73-cadw-llanthony]] Sefydlwyd y gymuned newydd yn "
        "ffurfiol rhwng 1108 a 1118, a chadwodd ei chanoniaid yr hawl i ddewis eu prior eu hunain.[[cite:lth-mw-found]]",
        "Cyrhaeddodd ei henw lys y brenin. Daeth Roger, esgob Salisbury, prif weinidog y brenin, i’w gweld, a threulio’r rhan "
        "fwyaf o ddiwrnod yn ei chanmol i Harri I cyn gorffen â phos:[[cite:lth-gerald-roger,lth-mw-found]]",
        "> Pam y dylwn ddweud rhagor? Ni fyddai holl drysor y brenin a’i deyrnas yn ddigon i godi’r fath glas. | Yr Esgob Roger o Salisbury, yn Hanes y Daith drwy Gymru gan Gerallt Gymro[[cite:lth-gerald-roger]]",
        "Wedi cadw’r llys mewn penbleth, eglurodd mai clas y mynyddoedd a amgylchynai’r eglwys ar bob tu a olygai.[[cite:lth-gerald-roger,g09-gerald-llanthony]] "
        "Nid oedd y ddau feudwy am gyfoeth. Gweddïent na fyddai’r tŷ byth yn mynd yn gyfoethog, gwrthodent gynigion o "
        "faenorau ac eglwysi, ac ni adawent i goedydd y cwm gael eu clirio. Ychwanega Gerallt fod dau o’r gwŷr sanctaidd hyn "
        "wedi’u claddu o flaen yr allor fawr.[[cite:lth-gerald-roger]]",
        "## Dyffryn Gerallt",
        "Yn Hanes ei daith drwy Gymru yn 1188, ysgrifennodd Gerallt Gymro am y dyffryn cul a’r mynyddoedd o’i amgylch:[[cite:g78-gerald-llanthony]]",
        "> Yn nyffryn dwfn Ewias, nad yw ond tuag ergyd saeth o led, wedi’i amgylchynu ar bob tu gan fynyddoedd uchel, saif eglwys Sant Ioan Fedyddiwr. | Gerallt Gymro, Hanes y Daith drwy Gymru[[cite:g78-gerald-llanthony]]",
        "Roedd yn lle, meddai, ‘wedi’i lunio’n wir ar gyfer crefydd, ac yn fwy addas i ddisgyblaeth y canoniaid na holl "
        "fynachlogydd ynys Prydain’.[[cite:g78-gerald-llanthony]] Mae’n sôn am law mynych, gwyntoedd cryfion a chymylau’r "
        "gaeaf, ac eto am awyr mor iach nes i ganoniaid a flinodd yn y tŷ merch ger Caerloyw ddod adref at eu mam a gwella’n "
        "fuan. O’r clas gallent weld copaon y mynyddoedd yn cyffwrdd â’r awyr a gyrroedd o geirw gwyllt yn pori arnynt, ac ni "
        "chodai’r haul uwch y llethrau tan tua awr y brif.[[cite:f15b-gerald-nanthodeni]]",
        "## Y Cymry’n Dychwelyd a Llanthony Secunda",
        "Pan fu farw Harri I yn 1135, cododd y Cymry ar draws y de ac ennill yn ôl lawer o’r tir a gymerwyd oddi arnynt, ac "
        "roedd y cwm yn faes rhyfel. Ni allai’r canoniaid, tua deugain ohonynt, aros. Aeth y rhan fwyaf yn gyntaf i "
        "Henffordd, at eu cyn-brior Robert de Bethune, esgob yno bellach, a’u cadwodd am ddwy flynedd ar ei gost ei hun; "
        "arhosodd ychydig yn y cwm drwy’r cyfan.[[cite:lth-mw-1135,lth-coxe,lth-vch-secunda]] Yn 1136 rhoddodd Miles o Gaerloyw, a ddaeth yn Iarll Henffordd yn ddiweddarach, dir iddynt yn Hyde, ychydig y tu allan i Gaerloyw, ac ar 10 Medi 1137 cysegrwyd eu heglwys newydd i’r "
        "Forwyn Fair. Cymerodd enw’r fam-dŷ, a’i galw’n Llanthony Secunda.[[cite:lth-mw-1135,lth-vch-secunda]]",
        "Eto parhaodd y priordy yn Nant Hodni, a chodwyd ei eglwys fawr rhwng tua 1175 a 1220.[[cite:g73-cadw-llanthony,g78-gerald-llanthony]] "
        "Lloches dros dro oedd Caerloyw i fod, ond daeth y canoniaid yn hoff o’r dref a’i dolydd breision, a chlywodd y "
        "croniclydd rai ohonynt yn dymuno bod pob carreg o’r fam-eglwys yn ysgyfarnog. Aed â’r llyfrau, y gwisgoedd sidan, "
        "y siarteri a hyd yn oed y clychau i Gaerloyw.[[cite:lth-vch-secunda,lth-mw-1135,lth-coxe]] Mynnodd y Prior Clement, "
        "a garai’r tŷ yng Nghymru fel lle i astudio a gweddïo, fod canoniaid Caerloyw yn cymryd eu tro yn y cwm.[[cite:lth-mw-1135,lth-vch-secunda]]",
        "Safodd Gerallt gyda’r fam-dŷ. ‘Bydded i’r gweithgar fyw yno, a’r myfyrgar yma,’ ysgrifennodd, ‘yno ymgyrraedd at "
        "gyfoeth y ddaear, yma cariad at hyfrydwch y nef’.[[cite:lth-gerald-roger]] Ym mis Gorffennaf 1205 gwahanodd comisiwn y Pab "
        "Innocent III y ddau dŷ, pob un â’i brior ei hun, a rhannwyd yr eiddo rhyngddynt.[[cite:lth-mw-1205,lth-vch-secunda]]",
        "## Tiroedd y Priordy",
        "Daeth y mynyddoedd o amgylch y priordy’n stad fawr. Pan sefydlwyd y priordy, rhoddodd Hugh de Lacy nifer o faenorau "
        "iddo yn arglwyddiaeth Ewias a thu hwnt, Cwm-iou y mwyaf ohonynt.[[cite:g82-ewyaslacy-llanthony]] Rhoddodd Walter de Lacy, mab i Hugh de Lacy arall o gyfnod diweddarach, "
        "iddynt ‘yr holl ddyffryn y saif yr eglwys honno ynddo’, fel bod y priordy o’r dechrau’n dal tua 20,000 erw o’i "
        "amgylch, ac roedd ganddo diroedd yn Swydd Meath yn Iwerddon hefyd.[[cite:t3e-ewyas-llanthony]] Tua 1214 rhoddodd "
        "Walter siarter lawn o’u tiroedd i’r canoniaid.[[cite:lth-mw-1205]]",
        "Canmolodd ei groniclydd ei hun y ‘porfeydd ffrwythlon iawn… a dolydd breision i borthi gwartheg’. Anfonai’r priordy "
        "gaws i’r llys brenhinol, ac yn yr unfed ganrif ar bymtheg roedd yn dal i dalu 20 pwys o gŵyr gwenyn bob blwyddyn i "
        "Eglwys Gadeiriol Tyddewi, cyswllt â thŷ Dewi y safodd ei gapel yma gyntaf. O fewn ei gylch, a oedd yn rhannol furiog, "
        "roedd gerddi a pherllannau o 12 erw, tri phwll pysgod, colomendy ac ysgubor fawr, ac mae’r prif borthdy yn dal i "
        "sefyll fel ysgubor heddiw.[[cite:t3e-ewyas-llanthony]]",
        "Daeth rhoddion gan arglwyddi’r Mers o gwmpas. Yn fuan wedi 1216 rhoddodd Reginald de Braose, arglwydd y Fenni a "
        "Brycheiniog, dŷ y tu allan i’r Fenni i’r canoniaid, bwthyn yn ei marchnad, hawliau pysgota a mes i’w moch.[[cite:lth-mw-braose]] "
        "Tua 1291 rhoddwyd incwm y priordy yn tua £160, a thua £230 gyda’i eglwysi yn Iwerddon.[[cite:lth-mw-braose]]",
        "## Yr Eglwys Fawr",
        "Codwyd yr eglwys fawr yn bennaf ddiwedd y ddeuddegfed ganrif a dechrau’r drydedd ganrif ar ddeg, ei phen dwyreiniol "
        "a’i thranseptau tua 1175 hyd 1200 â grant gan Harri II, a chorff yr eglwys a’r talcen gorllewinol tua 1200 hyd 1220 "
        "yn null y Seisnig Cynnar.[[cite:g73-cadw-llanthony]] Cafodd yr adeiladwyr help o roddion Hugh de Lacy a’i fab Walter "
        "yn Iwerddon; am ddeuddeng mlynedd wedi 1205 aeth incwm eglwys Duleek yn Iwerddon at ei gorffen, a chwblhawyd yr "
        "ailgodi yn 1217.[[cite:lth-mw-1205]] Gwelodd Gerallt eglwys ‘wedi’i thoi â phlwm, a’i chodi o gerrig nadd’.[[cite:lth-gerald-roger]]",
        "Pan ddisgrifiodd William Coxe yr adfeilion yn 1801, roedd yr eglwys yn 212 troedfedd o’r drws gorllewinol i’r pen "
        "dwyreiniol a 50 troedfedd ar draws ei heiliau, a’r transeptau’n 100 troedfedd o’r gogledd i’r de. Cariai wyth bwa "
        "pigfain ar bob ochr i gorff yr eglwys res uchaf o fwâu Normanaidd crwn, ac roedd dwy ochr o’r tŵr canol yn dal i "
        "sefyll.[[cite:lth-coxe]] Adeilad o’r adeg pan oedd y bwa pigfain yn cymryd lle’r bwa crwn ydyw, ac mae’r ddau’n sefyll "
        "ochr yn ochr yn ei waliau.[[cite:lth-coxe,g73-cadw-llanthony]]",
        "Cadwodd y tŷ ei enw am elusen. Yn 1242 ysgrifennodd Albert, archesgob Armagh, a gawsai loches yno, at y canoniaid "
        "eu bod, ‘yn sefyll rhwng dwy genedl ryfelgar’, yn estyn ‘dwylo cariad i’r ddwy, yn hael i westeion, yn drugarog wrth "
        "y tlodion ac yn dosturiol wrth y gwan a’r methedig’.[[cite:lth-mw-1242]]",
        "## Rhyfel, Uno ac Ildio",
        "Yn ystod gwrthryfel 1402 i 1406 daliwyd y priordy gan ddilynwyr Owain Glyndŵr.[[cite:t3e-ewyas-llanthony]] Cafodd "
        "adeiladau’r canoniaid niwed mawr yn y blynyddoedd hynny, ac yn 1405 caniataodd Harri IV dŷ iddynt yn Henffordd i "
        "gadw eu trysorau’n ddiogel.[[cite:lth-mw-1402]]",
        "Yn 1481 daeth yn gell i Lanthony Secunda. Dim ond prior a phedwar canon oedd yn byw yn y cwm bryd hynny, a thalodd "
        "prior Caerloyw 300 marc i Edward IV am yr uno, a gwblhawyd ym Mawrth 1504.[[cite:t3e-ewyas-llanthony,lth-mw-1481,lth-vch-secunda]] "
        "Yn 1534 derbyniodd y Prior John Ambrose y brenin yn ben ar yr Eglwys, a rhoddodd y Valor Ecclesiasticus yn 1535 "
        "incwm clir y tŷ yn £112 0s 5c; bob Dydd Iau Cablyd roedd y canoniaid yn dal i roi 6s 8c i’r tlodion.[[cite:lth-mw-dissol]]",
        "Ar 10 Mawrth 1538 ildiodd y prior, David Kempe, a elwid hefyd yn Mathewe, y priordy, a diddymwyd Llanthony Secunda "
        "gydag ef. Pedwar canon oedd ar ôl.[[cite:lth-mw-dissol]] Wedi’r Diddymu yn 1538 aeth i ddwylo Syr Nicholas Arnold.[[cite:t3e-ewyas-llanthony,lth-mw-dissol]]",
        "## Eglwys Dewi Sant",
        "Wedi i’r priordy gau yn 1538, daeth yr adeilad y credir mai neuadd a chapel ei glafdy ydoedd yn eglwys blwyf Dewi "
        "Sant.[[cite:g73-cadw-llanthony,g78-cadw-stdavid-llanthony,g78-procter-llanthony]] Saif ychydig i’r de o adeiladau’r "
        "priordy. Yn ôl traddodiad, William de Lacy a’i cododd a chysegrwyd hi yn 1108; mae ei lleoedd tân yn cefnogi’r farn "
        "mai yno y gofelid am y canoniaid claf, ac mae ei chloch yn dwyn y dyddiad 1792. Mae Cadw yn ei rhestru’n Radd I fel "
        "eglwys bwysig ac adeilad mynachaidd sydd wedi goroesi bron yn gyfan.[[cite:g78-cadw-stdavid-llanthony]] Felly mae "
        "enw Dewi, sant cyntaf y cwm, yn dal i’w glywed mewn eglwys yn Llanddewi Nant Hodni.",
        "## Beirdd, Arlunwyr a Chais Priodas",
        "Wedi i’r canoniaid fynd, denodd yr adfeilion bererinion o fath newydd. Henry Wyndham oedd y teithiwr modern cyntaf i "
        "anfon ymwelwyr yma, a daeth Coxe yma sawl tro, unwaith gyda Syr Richard Colt Hoare, y daeth ei frasluniau’n engrafiadau yn "
        "ei lyfr; cafodd yr adfeilion yn rhydd o eiddew, a’u carreg lwyd wedi troi’n felyn gan henaint.[[cite:lth-coxe]] "
        "Darluniodd J. M. W. Turner yr adfeilion yn 1794.[[cite:g78-tate-llanthony]] Dangosodd ei lun, gyda’i gymylau, ei law "
        "a’i ddŵr rhuthrog, fawredd y lle, ac ysbrydolodd Llanddewi Nant Hodni y bardd Walter Savage Landor a’r awdur Bruce "
        "Chatwin yn ddiweddarach.[[cite:fin2-db-llanthony]] Peintiodd John Sell Cotman Abaty Llanddewi Nant Hodni hefyd, yn "
        "1801, ac mae’r Tate yn cadw lluniau’r ddau.[[cite:g78-tate-llanthony]]",
        "Prynodd Landor yr ystad yn 1809 am £20,000 a bu’n byw yma o 1809 hyd 1811.[[cite:g73-cadw-llanthony,g73-cadw-abbeyhotel]] "
        "Plannodd goed a rhodfeydd a dechrau plasty yn Siarpal na orffennwyd mohono, gan ysgrifennu at Southey yn 1812 y "
        "gallai weld ei goed a chlywed ei braidd dros greigiau’r Hatterrall.[[cite:t3e-ewyas-llanthony]]",
        "Ym Mehefin 1941 gofynnodd y bardd Alun Lewis, o Gwmaman, i Gweno Ellis ei briodi yn Abaty Llanddewi Nant Hodni, a "
        "phriodwyd hwy yng Nghaerloyw y mis Gorffennaf hwnnw.[[cite:f27b-cvhs-gweno]]",
        "## Gwesty’r Abaty",
        "Mae rhan o’r hen adeiladau bellach yn Westy’r Abaty, a dyfodd o lety’r prior o ddiwedd yr Oesoedd Canol ac o dŵr "
        "de-orllewinol y priordy, ac fe’i hailwampiwyd yn gynnar yn y bedwaredd ganrif ar bymtheg, gan Landor ei hun efallai.[[cite:g73-cadw-llanthony,g73-cadw-abbeyhotel]] "
        "Wedi’i godi yn rhes orllewinol y clas, mae’n cadw tŷ’r prior ar waith, ac mae teithwyr yn dal i gysgu lle y croesawai "
        "priorion Llanddewi Nant Hodni eu gwesteion.[[cite:g73-cadw-abbeyhotel,lth-mw-site]]",
        "## Capel y Terfyn",
        "Ychydig filltiroedd i fyny’r Honddu mae Capel-y-ffin, capel y terfyn, sydd ag eglwys, dau gapel, un ohonynt yn "
        "adfail, ac ychydig iawn o dai. Dim ond 25 troedfedd wrth 12 yw’r eglwys fach, â chlochdy cam ac ywen hynafol o’i "
        "hamgylch, wedi’i chodi i gynulleidfa o ddim mwy nag ugain, ac yn y fynwent mae carreg fedd a gerfiwyd gan Eric Gill "
        "a dwy gan ei ddisgybl Laurie Cribb. Cerddodd William a Dorothy Wordsworth y ffordd hon, a’r dyddiadurwr Francis "
        "Kilvert hefyd.[[cite:g73-guardian-capel]]",
        "Cododd y Tad Ignatius, Joseph Leycester Lyne, fynachlog a chapel yng Nghapel-y-ffin yn 1870, bedair milltir i’r "
        "gogledd o’r priordy, gan obeithio dod â’r bywyd mynachaidd yn ôl i’r eglwys Anglicanaidd.[[cite:g73-guardian-capel,g78-procter-llanthony]] "
        "Un bore ym mis Awst, yn fuan wedi i’r mynachod symud i mewn, gwelodd tri bachgen olau llachar ar ffurf gwraig, y "
        "credid mai’r Forwyn Fair oedd hi.[[cite:g73-guardian-capel]] Daw pererinion o hyd bob blwyddyn, ddiwedd yr haf, a "
        "cherdded y tair milltir a hanner i fyny’r cwm o Landdewi Nant Hodni i Gapel-y-ffin; Ymddiriedolaeth Goffa’r Tad "
        "Ignatius sy’n rhoi’r dyddiad.[[cite:lth-fi-pilgrimage]]",
        "Yn 1924 gwerthwyd y fynachlog i gymuned grefyddol dan arweiniad yr arlunydd, y saer maen a’r awdur Eric Gill, a "
        "arhosodd bedair blynedd cyn symud ymlaen i Pigotts, ger High Wycombe. Peintiodd yr arlunydd a’r bardd David Jones, a "
        "oedd gyda hwy, The Orchard, Capel-y-ffin, yn y blynyddoedd hynny.[[cite:g73-guardian-capel]] Felly gwnaeth y Tad "
        "Ignatius ac wedyn Eric Gill eu cartrefi i fyny’r dyffryn yng Nghapel-y-ffin, a chlywyd yr alwad i weddi a ddaeth â "
        "William de Lacy i Ewias yn y cwm unwaith eto.[[cite:g78-procter-llanthony,g73-guardian-capel]]",
        "## Ymweld",
        "Mae’r adfeilion yng ngwarchodaeth y wladwriaeth ers 1963 ac yn cael eu cynnal gan Cadw, islaw bryniau Hatterrall.[[cite:g73-cadw-llanthony,g73-cadw-abbeyhotel,g78-gerald-llanthony]] "
        "Mae arcedau corff yr eglwys, bonyn y tŵr canol a’r talcen gorllewinol yn agored i’r awyr, mae eglwys Dewi Sant gerllaw, "
        "ac mae’r gwesty’n cadw llety’r prior a’i dŵr.[[cite:g73-cadw-llanthony,g78-cadw-stdavid-llanthony,g73-cadw-abbeyhotel]]",
        "Gwnaeth marchog mewn arfwisg rydlyd a chaplan i "
        "frenhines ef yn dŷ gweddi; hwn oedd y priordy Awstinaidd cyntaf yng Nghymru, a ganmolwyd gan weinidog i frenin, gan "
        "Gerallt Gymro a chan archesgob Armagh; goroesodd ffoi’r canoniaid i Gaerloyw, rhyfeloedd y Mers a gwrthryfel Owain "
        "Glyndŵr. Daeth arlunwyr a beirdd ar ôl y canoniaid, ac mae’r eglwys a ddechreuodd yn gapel syml Dewi ar lan yr Hodni "
        "wedi casglu gobeithion meudwyon, canoniaid, arlunwyr a beirdd ar draws naw canrif.[[cite:g78-gerald-llanthony,lth-mw-site,f27b-cvhs-gweno]]",
        "-> town-llanthony.html | Llanddewi Nant Hodni, y pentref a’i enw",
        "-> person-gerallt-gymro.html | Gerallt Gymro, a ddisgrifiodd ddyffryn Ewias",
        "-> person-dewi-sant.html | Dewi Sant, y safai ei gapel yma gyntaf",
        "-> person-dyfrig.html | Dyfrig, yr oedd ei fynachlogydd yn Ewias ac Erging",
        "-> person-beuno.html | Beuno, a gafodd dir yn Ewias",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, y daliodd ei ddilynwyr y priordy",
        "-> person-alun-lewis.html | Alun Lewis, a ofynnodd am law Gweno yma yn 1941",
        "-> person-david-jones-artist.html | David Jones, arlunydd yng Nghapel-y-ffin",
        "-> town-abergavenny.html | Y Fenni, y dref wrth droed y cwm",
        "-> place-abergavenny-priory.html | Priordy’r Santes Fair, y Fenni",
        "-> place-tintern.html | Abaty Tyndyrn, tŷ mawr arall yng Ngwent",
        "-> place-llantarnam-abbey.html | Abaty Llantarnam, Sistersiaid Gwent",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
