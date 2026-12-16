"""Three-minute battle write-ups, batch k (Ifan, 18 November 2026: every page at least a 3-minute read). See src/battle_long.py.

Highnam (Lord Herbert's Welsh army, 1643) and the battles of the Royal Welch Fusiliers (23rd Foot) and the 41st (Welch)
Regiment from Namur to Lucknow. Read from the regimental records (Broughton-Mainwaring 1889; Cary and McCance 1921–23),
the Royal Welch Fusiliers Museum, the Dictionary of Welsh Biography, britishbattles.com, and for Highnam Corbet's
Relation (1645), Waller's letter to Parliament (1643) and Washbourn's Bibliotheca Gloucestrensis.
"""
from battle_long_chron1 import REFS

CITES = {}
LONG = {}

CARY1 = "https://archive.org/download/royalwelchfusiliers-v1/RoyalWelchFusiliersV1_djvu.txt"
CARY2 = "https://archive.org/download/royalwelchfusiliersvol2/RoyalWelchFusiliersVol2_djvu.txt"
BM = "https://archive.org/download/royalwelchfusiliers1889/RoyalWelchFusiliers1889_djvu.txt"
CARY1_T = "Regimental Records of the Royal Welch Fusiliers, vol. 1"
CARY2_T = "Regimental Records of the Royal Welch Fusiliers, vol. 2"
BM_T = "Historical Record of the Royal Welch Fusiliers"
CARY1_BY = ("A. D. L. Cary and Stouppe McCance, Royal United Service Institution, 1921",
            "A. D. L. Cary a Stouppe McCance, Royal United Service Institution, 1921")
CARY2_BY = ("A. D. L. Cary and Stouppe McCance, Royal United Service Institution, 1923",
            "A. D. L. Cary a Stouppe McCance, Royal United Service Institution, 1923")
BM_BY = ("Rowland Broughton-Mainwaring, Hatchards, London, 1889", "Rowland Broughton-Mainwaring, Hatchards, Llundain, 1889")
MUS_BY = ("Royal Welch Fusiliers Museum, Caernarfon Castle", "Amgueddfa’r Ffiwsilwyr Brenhinol Cymreig, Castell Caernarfon")
BB_BY = ("britishbattles.com", "britishbattles.com")


def _c(key, short, t, by, note_en, note_cy, url):
    CITES[key] = dict(short=short, t=t, by=by, note=(note_en, note_cy), url=url, lang="en")


# ---------------------------------------------------------------- Highnam, 1643
_c("b3k-highnam-corbet", ("Corbet, 1645", "Corbet, 1645"),
   "An Historicall Relation of the Military Government of Gloucester (1645), in Bibliotheca Gloucestrensis vol. 1, pp. 26–30",
   ("John Corbet, 1645; ed. John Washbourn, 1823", "John Corbet, 1645; gol. John Washbourn, 1823"),
   "The army raised in Wales by the Earl of Worcester and his son Lord Herbert came on at Coleford in the Forest of Dean, where "
   "Colonel Berrowe’s men held the town; Sir Richard Lawdy, major general of South Wales, was killed there, and Lieutenant "
   "Colonel Winter and about forty soldiers were taken; the Welsh settled at Highnam House two miles from the city and "
   "entrenched; Sir Jerome Brett summoned the town; they lay there five weeks; Waller had flat-bottomed boats brought from "
   "London on carriages sent to Framilode, six miles below Gloucester, and crossed the Severn; Massey kept the Welsh busy all "
   "day and set guards round the house at night; at sunrise their horse broke through the horse guard but were stopped by a "
   "foot guard and beaten back from the guns; Waller’s warning-piece, a redoubt stormed with two captains and above thirty men "
   "taken; terms: the house and men to be given up, the officers to have quarter according to their quality; on 25 March near "
   "fifteen hundred were led into Gloucester; most of the common soldiers were sent home within ten days.",
   "Daeth y fyddin a godwyd yng Nghymru gan Iarll Caerwrangon a’i fab yr Arglwydd Herbert i Coleford yn Fforest y Ddena, lle "
   "daliai gwŷr y Cyrnol Berrowe y dref; lladdwyd Syr Richard Lawdy, uwchfrigadydd De Cymru, yno, a daliwyd yr Is-gyrnol "
   "Winter a thua deugain o filwyr; ymsefydlodd y Cymry yn Highnam House ddwy filltir o’r ddinas a chodi gwrthgloddiau; "
   "galwodd Syr Jerome Brett ar y dref i ildio; buont yno bum wythnos; croesodd Waller afon Hafren yn Framilode, chwe milltir "
   "islaw Caerloyw, mewn cychod gwaelod gwastad a ddygwyd o Lundain ar gerti; cadwodd Massey y Cymry’n brysur drwy’r dydd a "
   "gosod gwarchodlu o gwmpas y tŷ liw nos; ar godiad haul torrodd eu marchogion drwy’r gwarchodlu meirch ond fe’u hataliwyd "
   "gan wŷr traed a’u gyrru’n ôl oddi wrth y gynnau; ergyd rybudd Waller, cymryd redowt a dau gapten a thros ddeg ar hugain o "
   "wŷr; yr amodau: rhoi’r tŷ a’r gwŷr i fyny, a nawdd i’r swyddogion yn ôl eu safle; ar 25 Mawrth arweiniwyd bron i bymtheg "
   "cant i Gaerloyw; anfonwyd y rhan fwyaf o’r milwyr cyffredin adref o fewn deng niwrnod.",
   "https://archive.org/download/10225028bsb/10225028bsb_djvu.txt")
_c("b3k-highnam-waller", ("Waller and Haslerig, 1643", "Waller a Haslerig, 1643"),
   "Letter from Sir William Waller and Sir Arthur Haslerig to both Houses of Parliament, Gloucester, 12 April 1643",
   ("printed for John Wright, London, 1643; in Washbourn, Bibliotheca Gloucestrensis, 1825",
    "argraffwyd i John Wright, Llundain, 1643; yn Washbourn, Bibliotheca Gloucestrensis, 1825"),
   "Marching day and night from Malmesbury they came to Framilode ferry, passed the army over the Severn with boats from "
   "Gloucester, went on to Huntley and so to Highnam, where they fell upon the Welsh from behind; the place was given up on "
   "quarter with the loss of no more than two; 1,444 common prisoners well armed, and about 150 commanders and gentlemen, "
   "many of the chief of Wales and Herefordshire; they then marched into Wales, where Newnham, Ross bridge, Monmouth and "
   "Chepstow were left by the Welsh garrisons; they were ‘very weary of the Welch wayes over the mountaines’.",
   "Gan orymdeithio ddydd a nos o Malmesbury daethant i fferi Framilode, croesi afon Hafren â chychod o Gaerloyw, mynd ymlaen "
   "i Huntley ac felly i Highnam, lle daethant ar y Cymry o’r tu ôl; ildiwyd y lle ar nawdd heb golli mwy na dau; 1,444 o "
   "garcharorion cyffredin wedi’u harfogi’n dda, a thua 150 o swyddogion a boneddigion, llawer o benaethiaid Cymru a Swydd "
   "Henffordd; yna gorymdeithiasant i Gymru, lle gadawyd Newnham, pont Rhosan, Trefynwy a Chas-gwent gan y garsiynau Cymreig; "
   "roeddynt ‘yn flinedig iawn ar ffyrdd y Cymry dros y mynyddoedd’.",
   "https://archive.org/download/bibliothecaglou00webbgoog/bibliothecaglou00webbgoog_djvu.txt")
_c("b3k-highnam-washbourn", ("Washbourn, 1825", "Washbourn, 1825"),
   "Bibliotheca Gloucestrensis, Historical Introduction, pp. xxxiv–xxxviii",
   ("John Washbourn, Gloucester, 1825", "John Washbourn, Caerloyw, 1825"),
   "Lord Herbert, lieutenant general of South Wales, raised above fifteen hundred foot and nearly five hundred horse, which "
   "marched towards Gloucester about the middle of February; at Coleford Major General Lawdey was shot from a window, but the "
   "Welsh forced their passage and took Lieutenant Colonel Winter prisoner; at Highnam House they threw up entrenchments "
   "commanding the Forest, Ross and Newent roads; Sir Jerome Brett succeeded Lawdey; they waited five weeks for Prince "
   "Rupert, whose attempt on Bristol on 7 March failed; Massey watched them from the Vineyard, an old palace of the bishops; "
   "Waller crossed at Framilode and reached Huntley on the evening of 23 March; the assault renewed at sunrise on the 24th; "
   "a parley was sounded and the Welsh laid down their arms in the morning; most of the horse under Lord John Somerset "
   "withdrew; about 150 officers and 1,444 men; the column in pairs reached almost from Highnam to the city; they were held "
   "in St Mary de Lode and Trinity churches; the bread given them over ten days cost the city £18 19s; most were sent home, "
   "some officers ransomed, others sent to Bristol until it fell to the king; the loss was a serious one for the king.",
   "Cododd yr Arglwydd Herbert, is-gadfridog De Cymru, dros bymtheg cant o wŷr traed a bron i bum cant o farchogion, a "
   "gorymdeithiodd tua Chaerloyw tua chanol Chwefror; yn Coleford saethwyd yr Uwchfrigadydd Lawdey o ffenestr, ond gwthiodd y "
   "Cymry eu ffordd drwodd a dal yr Is-gyrnol Winter; yn Highnam House codwyd gwrthgloddiau a reolai ffyrdd y Fforest, Rhosan "
   "a Newent; olynodd Syr Jerome Brett Lawdey; buont yn aros bum wythnos am y Tywysog Rupert, a methodd ei ymgais ar Fryste ar "
   "7 Mawrth; gwyliai Massey hwy o’r Vineyard, hen balas yr esgobion; croesodd Waller yn Framilode a chyrraedd Huntley noswaith "
   "23 Mawrth; ailddechreuodd yr ymosodiad ar godiad haul ar y 24ain; canwyd am drafod ac yn y bore gosododd y Cymry eu harfau "
   "i lawr; ciliodd y rhan fwyaf o’r marchogion dan yr Arglwydd John Somerset; tua 150 o swyddogion a 1,444 o wŷr; ymestynnai’r "
   "golofn, bob yn ddau, bron o Highnam i’r ddinas; cadwyd hwy yn eglwysi St Mary de Lode a’r Drindod; costiodd y bara a "
   "roddwyd iddynt dros ddeng niwrnod £18 19s i’r ddinas; anfonwyd y rhan fwyaf adref, rhai swyddogion wedi talu pridwerth, "
   "eraill i Fryste nes iddi syrthio i’r brenin; roedd yn golled ddifrifol i’r brenin.",
   "https://archive.org/download/bibliothecaglou00webbgoog/bibliothecaglou00webbgoog_djvu.txt")

LONG["highnam1643"] = dict(
    people=[],
    refs=REFS,
    en=[
        "In the first winter of the Civil War, early in 1643, the Earl of Worcester and his son Lord Herbert raised an army in South Wales for King Charles, to win Gloucester for him, and it marched out of Wales into the Forest of Dean.[[cite:b3k-highnam-corbet]]",
        "## The army of South Wales",
        "Lord Herbert had been made lieutenant general of South Wales. He raised a small army of above fifteen hundred foot and nearly five hundred horse, and about the middle of February it marched towards Gloucester.[[cite:b3k-highnam-washbourn]]",
        "Its way lay through Coleford, three miles from Monmouth, where Colonel Berrowe’s Parliament men had barricaded the open town with some of the country people. The major general of South Wales, Sir Richard Lawdy, was shot from a window and killed there with two other officers. The Welsh forced their way through all the same, put the defenders to flight, and took Lieutenant Colonel Winter prisoner with some forty of his soldiers.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "## Five weeks at Highnam",
        "The army came on to Highnam House, two miles from the city across the Severn, and began to entrench. Its works commanded the roads from the Forest, from Ross and from Newent, while Prince Maurice harried the country on the east and north. Sir Jerome Brett, who took command after Lawdy fell, sent a summons for the city to yield, and it was refused.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "The plan was for Prince Rupert to come at Gloucester from the other side. But Rupert was drawn off to Bristol, where a rising for the king was planned for the night of 7 March and was discovered at midnight, and so the Welsh waited at Highnam for five weeks. Lieutenant Colonel Massey, the deputy governor, watched them from the Vineyard, an old palace of the bishops of Gloucester half a mile away; he had fewer than a hundred horse until two hundred horse and dragoons came from Bristol under Captain John Fiennes.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "## Waller crosses the Severn",
        "Sir William Waller, fresh from taking Malmesbury, made as if for Cirencester and then turned west. Flat-bottomed boats, brought from London on carriages, were sent down to Framilode, six miles below Gloucester, and his horse and foot crossed the Severn there unseen and came to Huntley on the evening of 23 March, behind the Welsh and between them and home.[[cite:b3k-highnam-corbet,b3k-highnam-washbourn,b3k-highnam-waller]]",
        "That day Massey brought out all his horse, five hundred foot and his guns against the house, and at night ringed it with guards. At sunrise on 24 March the Welsh horse rode out, broke through the horse guard and drove some of the Gloucester troopers back, until they met a guard of foot. They fell next upon the guns, which were almost left bare, and were beaten back by a few men who held their ground.[[cite:b3k-highnam-corbet,b3k-highnam-washbourn]]",
        "Then Waller fired his warning gun on the far side. The Gloucester men stormed a redoubt and took two captains and more than thirty soldiers in it. A parley was sounded. The terms were that the house and its men would be given up, and the officers would have quarter as their rank deserved. Some officers wished to break out through the dark and rainy night, but in the morning the army laid down its arms. Most of the horse, under Lord John Somerset, were further off and rode away.[[cite:b3k-highnam-corbet,b3k-highnam-washbourn]]",
        "## The prisoners",
        "Waller wrote to Parliament that he took 1,444 common soldiers, well armed, and about 150 commanders and gentlemen, ‘many of the chiefe of Wales and Herefordshire’, with the loss of no more than two of his own men.[[cite:b3k-highnam-waller]]",
        "On 25 March they were led into Gloucester, two by two, in a column that reached almost from Highnam to the city. They were held in the churches of St Mary de Lode and Holy Trinity, and for ten days the bread given them cost the city £18 19s, and they went hungry. Within ten days most of the common soldiers were sent home to Wales on oath; some officers paid ransoms, and others were held at Bristol until that city fell to the king.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "Waller marched on into Wales. The garrisons of Newnham, Ross bridge, Monmouth and Chepstow fell back before him, and he wrote that his men were ‘very weary of the Welch wayes over the mountaines’. Washbourn, the city’s own historian, judged Highnam a serious loss to the king. The men of South Wales who had marched out for him at the war’s beginning were home again within days.[[cite:b3k-highnam-waller,b3k-highnam-washbourn]]",
    ],
    cy=[
        "Yng ngaeaf cyntaf y Rhyfel Cartref, yn gynnar yn 1643, cododd Iarll Caerwrangon a’i fab yr Arglwydd Herbert fyddin yn Ne Cymru dros y Brenin Siarl, i ennill Caerloyw iddo, a gorymdeithiodd o Gymru i Fforest y Ddena.[[cite:b3k-highnam-corbet]]",
        "## Byddin De Cymru",
        "Gwnaed yr Arglwydd Herbert yn is-gadfridog De Cymru. Cododd fyddin fechan o dros bymtheg cant o wŷr traed a bron i bum cant o farchogion, a thua chanol Chwefror gorymdeithiodd tua Chaerloyw.[[cite:b3k-highnam-washbourn]]",
        "Âi ei ffordd drwy Coleford, dair milltir o Drefynwy, lle roedd gwŷr y Senedd dan y Cyrnol Berrowe wedi codi rhwystrau yn y dref agored gyda rhai o bobl y wlad. Saethwyd uwchfrigadydd De Cymru, Syr Richard Lawdy, o ffenestr a’i ladd yno gyda dau swyddog arall. Gwthiodd y Cymry eu ffordd drwodd er hynny, gyrru’r amddiffynwyr ar ffo, a dal yr Is-gyrnol Winter yn garcharor gyda rhyw ddeugain o’i filwyr.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "## Pum wythnos yn Highnam",
        "Daeth y fyddin ymlaen i Highnam House, ddwy filltir o’r ddinas dros afon Hafren, a dechrau codi gwrthgloddiau. Rheolai ei hamddiffynfeydd y ffyrdd o’r Fforest, o Rosan ac o Newent, tra bo’r Tywysog Maurice yn anrheithio’r wlad i’r dwyrain a’r gogledd. Anfonodd Syr Jerome Brett, a gymerodd yr awenau wedi i Lawdy syrthio, wŷs ar y ddinas i ildio, ac fe’i gwrthodwyd.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "Y bwriad oedd i’r Tywysog Rupert ddod at Gaerloyw o’r ochr arall. Ond tynnwyd Rupert i Fryste, lle roedd gwrthryfel dros y brenin wedi’i gynllunio ar gyfer noson 7 Mawrth ac fe’i darganfuwyd am hanner nos, ac felly bu’r Cymry’n aros yn Highnam am bum wythnos. Gwyliai’r Is-gyrnol Massey, y dirprwy lywodraethwr, hwy o’r Vineyard, hen balas esgobion Caerloyw hanner milltir i ffwrdd; roedd ganddo lai na chant o farchogion nes i ddau gant o farchogion a dragwniaid ddod o Fryste dan y Capten John Fiennes.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "## Waller yn croesi Hafren",
        "Gwnaeth Syr William Waller, newydd gipio Malmesbury, fel pe bai’n anelu am Cirencester ac yna troi tua’r gorllewin. Anfonwyd cychod gwaelod gwastad, a ddygwyd o Lundain ar gerti, i lawr i Framilode, chwe milltir islaw Caerloyw, a chroesodd ei farchogion a’i wŷr traed afon Hafren yno heb eu gweld a chyrraedd Huntley noswaith 23 Mawrth, y tu ôl i’r Cymry a rhyngddynt a’u cartref.[[cite:b3k-highnam-corbet,b3k-highnam-washbourn,b3k-highnam-waller]]",
        "Y diwrnod hwnnw daeth Massey â’i holl farchogion, pum cant o wŷr traed a’i ynnau yn erbyn y tŷ, a liw nos cylchynodd ef â gwarchodluoedd. Ar godiad haul ar 24 Mawrth marchogodd gwŷr meirch Cymru allan, torri drwy’r gwarchodlu meirch a gyrru rhai o farchogion Caerloyw yn ôl, nes cyfarfod â gwarchodlu o wŷr traed. Yna troesant ar y gynnau, a oedd bron heb neb i’w gwarchod, a’u gyrru’n ôl gan ychydig o wŷr a ddaliodd eu tir.[[cite:b3k-highnam-corbet,b3k-highnam-washbourn]]",
        "Yna taniodd Waller ei wn rhybudd ar yr ochr draw. Ymosododd gwŷr Caerloyw ar redowt a chymryd dau gapten a thros ddeg ar hugain o filwyr ynddo. Canwyd am drafod. Yr amodau oedd y rhoddid y tŷ a’i wŷr i fyny, ac y câi’r swyddogion nawdd yn ôl eu safle. Mynnai rhai swyddogion dorri allan drwy’r nos dywyll a glawog, ond yn y bore gosododd y fyddin ei harfau i lawr. Roedd y rhan fwyaf o’r marchogion, dan yr Arglwydd John Somerset, ymhellach i ffwrdd a marchogasant ymaith.[[cite:b3k-highnam-corbet,b3k-highnam-washbourn]]",
        "## Y carcharorion",
        "Ysgrifennodd Waller at y Senedd iddo ddal 1,444 o filwyr cyffredin, wedi’u harfogi’n dda, a thua 150 o swyddogion a boneddigion, ‘llawer o benaethiaid Cymru a Swydd Henffordd’, heb golli mwy na dau o’i wŷr ei hun.[[cite:b3k-highnam-waller]]",
        "Ar 25 Mawrth arweiniwyd hwy i Gaerloyw, bob yn ddau, mewn colofn a ymestynnai bron o Highnam i’r ddinas. Cadwyd hwy yn eglwysi St Mary de Lode a’r Drindod Sanctaidd, ac am ddeng niwrnod costiodd y bara a roddwyd iddynt £18 19s i’r ddinas, ac roeddynt yn llwglyd. O fewn deng niwrnod anfonwyd y rhan fwyaf o’r milwyr cyffredin adref i Gymru ar lw; talodd rhai swyddogion bridwerth, a chadwyd eraill ym Mryste nes i’r ddinas honno syrthio i’r brenin.[[cite:b3k-highnam-washbourn,b3k-highnam-corbet]]",
        "Gorymdeithiodd Waller ymlaen i Gymru. Ciliodd garsiynau Newnham, pont Rhosan, Trefynwy a Chas-gwent o’i flaen, ac ysgrifennodd fod ei wŷr ‘yn flinedig iawn ar ffyrdd y Cymry dros y mynyddoedd’. Barnodd Washbourn, hanesydd y ddinas ei hun, fod Highnam yn golled ddifrifol i’r brenin. Roedd gwŷr De Cymru a orymdeithiodd allan drosto ar ddechrau’r rhyfel adref eto o fewn dyddiau.[[cite:b3k-highnam-waller,b3k-highnam-washbourn]]",
    ],
)


# ---------------------------------------------------------------- Namur, 1695
_c("rv8-nam-rwf", ("National Army Museum", "National Army Museum"), "Royal Welch Fusiliers",
   ("National Army Museum", "National Army Museum"),
   "The regiment was raised by Lord Henry Herbert at Ludlow in March 1689 and was re-titled the 23rd Regiment of Foot "
   "(Royal Welsh Fuzileers) in 1751.",
   "Codwyd y gatrawd gan yr Arglwydd Henry Herbert yn Llwydlo ym mis Mawrth 1689, a chafodd y teitl 23ain Gatrawd y "
   "Troedfilwyr (Royal Welsh Fuzileers) yn 1751.",
   "https://www.nam.ac.uk/explore/royal-welch-fusiliers")
_c("b3k-namur-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 39–47 (1695)", CARY1_BY,
   "King William set out in 1695 to recover Namur, at the meeting of the Sambre and the Meuse, its citadel on a lofty rock, "
   "fortified by Cohorn and improved by Vauban; the 23rd under Colonel Ingoldsby was in Fitzpatrick’s brigade; feints at Fort "
   "Knocque; Boufflers threw himself into the town, raising the garrison to about 16,000; the 23rd arrived before the walls on "
   "21 June; on 8 July the Bouge hill works were stormed, the 23rd supporting the Dutch on the left, Captain John Hamilton and "
   "Lieutenant Jasaut killed; on 17 July the 23rd and Saunderson’s regiment advanced up the glacis under fire, the French set "
   "the woolsacks alight and Ingoldsby’s regiment suffered very much (London Gazette); Lieutenant Abraham Booker and Ensign "
   "Justinian Paget killed and nine officers wounded; the town surrendered; the 23rd marched with Athlone by Waterloo to relieve "
   "Vaudemont at Brussels; in the assault on the citadel on 20 August Lord Cutts’s party included men of the 23rd’s grenadier "
   "company and Captain John Parry was killed; Boufflers marched out on the 26th and the honour of taking possession of the "
   "gates was given to the 23rd; Ingoldsby’s lost 92 dead and 123 wounded; a royal warrant of 12 August gave a thousand "
   "guilders to the regiment’s wounded officers; NAMUR 1695 was added to the colours on 9 February 1910.",
   "Aeth y Brenin William ati yn 1695 i adennill Namur, lle cyferfydd y Sambre a’r Meuse, a’i chadarnle ar graig uchel, wedi’i "
   "chryfhau gan Cohorn a’i gwella gan Vauban; roedd y 23ain dan y Cyrnol Ingoldsby ym mrigâd Fitzpatrick; symudiadau i dwyllo at "
   "Fort Knocque; taflodd Boufflers ei hun i’r dref, gan godi’r garsiwn i tua 16,000; cyrhaeddodd y 23ain o flaen y muriau ar "
   "21 Mehefin; ar 8 Gorffennaf cymerwyd gweithfeydd bryn Bouge, a’r 23ain yn cynnal yr Iseldirwyr ar y chwith, a lladdwyd y "
   "Capten John Hamilton a’r Is-gapten Jasaut; ar 17 Gorffennaf aeth y 23ain a chatrawd Saunderson i fyny’r glacis dan dân, "
   "rhoddodd y Ffrancod y sachau gwlân ar dân a dioddefodd catrawd Ingoldsby yn fawr (London Gazette); lladdwyd yr Is-gapten "
   "Abraham Booker a’r Ensign Justinian Paget a chlwyfwyd naw swyddog; ildiodd y dref; aeth y 23ain gydag Athlone drwy Waterloo i "
   "achub Vaudemont ym Mrwsel; yn yr ymosodiad ar y cadarnle ar 20 Awst roedd gwŷr o gwmni grenadwyr y 23ain gyda’r Arglwydd "
   "Cutts a lladdwyd y Capten John Parry; gorymdeithiodd Boufflers allan ar y 26ain a rhoddwyd yr anrhydedd o feddiannu’r pyrth i’r "
   "23ain; collodd catrawd Ingoldsby 92 yn farw a 123 wedi’u clwyfo; rhoddodd gwarant frenhinol 12 Awst fil o guilders i "
   "swyddogion clwyfedig y gatrawd; ychwanegwyd NAMUR 1695 at y lliwiau ar 9 Chwefror 1910.",
   CARY1)
_c("b3k-namur-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 21–25 (1695)", BM_BY,
   "The attack on the covered way of the hill of Bouge on 8 July, about seven in the evening, the palisades broken down and the "
   "French chased among the works; on 17 July grenadiers threw their grenades over the palisades and the regiments of Ingoldsby "
   "(23rd) and Saunderson marched out of the trenches to help them; several grenadiers leaped over the palisades and fought with "
   "much bravery; D’Auvergne wrote that Ingoldsby’s and Saunderson’s regiments ‘suffered most among ours’; the town was given up "
   "on 25 July; at the capitulation the 23rd took possession of the gates; the conquest added fresh lustre to the confederate "
   "troops; 12,000 men were lost by the allies in recovering Namur; the regiment wintered at Bruges.",
   "Yr ymosodiad ar ffordd gudd bryn Bouge ar 8 Gorffennaf, tua saith yr hwyr, chwalu’r palisadau a hela’r Ffrancod ymhlith y "
   "gweithfeydd; ar 17 Gorffennaf taflodd y grenadwyr eu grenadau dros y palisadau a gorymdeithiodd catrodau Ingoldsby (y 23ain) "
   "a Saunderson o’r ffosydd i’w cynorthwyo; neidiodd sawl grenadwr dros y palisadau ac ymladd yn ddewr iawn; ysgrifennodd "
   "D’Auvergne mai catrodau Ingoldsby a Saunderson ‘a ddioddefodd fwyaf o’n plith’; ildiwyd y dref ar 25 Gorffennaf; wrth yr "
   "ildio meddiannodd y 23ain y pyrth; ychwanegodd y goncwest fri newydd at filwyr y cynghreiriaid; collodd y cynghreiriaid "
   "12,000 o wŷr yn adennill Namur; gaeafodd y gatrawd yn Bruges.",
   BM)

LONG["namur1695"] = dict(
    people=[],
    refs=REFS,
    en=[
        "Namur was the first battle honour of the Royal Welch Fusiliers. In 1695 the regiment was known by its colonel’s name as Ingoldsby’s, and it was six years old when King William III led his army against the strongest fortress in the Low Countries that summer. It took the title of the 23rd Regiment of Foot in 1751.[[cite:b3k-namur-cary,rv8-nam-rwf]]",
        "## A fortress thought impregnable",
        "Namur stands where the Sambre meets the Meuse. The town was guarded by ditches and ravelins, and its citadel stood on a lofty rock that seemed out of reach. The Dutch engineer Cohorn had built its defences, and when the French took it in 1692 the great Vauban improved them. Louis XIV and his marshals believed it could not be taken.[[cite:b3k-namur-cary]]",
        "William hid his aim with feints. Ingoldsby’s regiment was sent with seven other battalions to threaten Fort Knocque in Flanders, and only then marched for Namur. Marshal Boufflers managed to throw himself into the town before it was ringed, so that some 16,000 picked French soldiers held it, with food and powder in plenty. On 21 June the regiment arrived before its walls.[[cite:b3k-namur-cary]]",
        "## The covered way and the counterscarp",
        "On the evening of 8 July, at about seven o’clock, the allies stormed the works on the hill of Bouge in front of the town. The British broke down the palisades and chased the French among their own batteries. Ingoldsby’s was one of three battalions sent to support the Dutch attack on the left, which carried all its works. The regiment lost Captain John Hamilton and Lieutenant Jasaut killed.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "On 17 July came the attack on the counterscarp before the gate of St Nicolas. Grenadiers marched up to the palisades and threw their grenades over them. Then Ingoldsby’s and Saunderson’s regiments came out of the trenches and advanced up the glacis under a galling fire. The French sprang small mines, and when the Fusiliers began to lodge woolsacks and gabions on the palisades the defenders set the woolsacks alight. The London Gazette reported that Colonel Ingoldsby’s regiment suffered very much, standing a long time in the full fire of the fortress. Several of the grenadiers leaped over the palisades and fought with great bravery in the thick of it, and the French were forced to give up the counterscarp.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "A historian of the campaign, D’Auvergne, wrote that Ingoldsby’s and Saunderson’s regiments ‘suffered most among ours’ that evening. Lieutenant Abraham Booker and Ensign Justinian Paget were killed; Captains Purefoy, Jones and Stedman, Lieutenants Ogilvy, Moor, Disney and Lloyd, and Ensigns Patterson and Johnson were wounded. Within days the town hoisted the white flag, and its garrison drew back into the citadel.[[cite:b3k-namur-bm,b3k-namur-cary]]",
        "## Brussels and the citadel",
        "The regiment was then sent with the Earl of Athlone’s force to help the Prince of Vaudemont, whom the French were pressing towards Brussels. On the march it passed the then obscure village of Waterloo, and it was one of ten battalions that hurried on to Vaudemont’s aid. Marshal Villeroi bombarded Brussels for thirty-six hours, but drew off and failed to break through to Namur.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "On 20 August the citadel was stormed. The regiment’s grenadier company went in with Lord Cutts’s party against the breach of the Terra Nova, across some 900 yards of open ground under fire. The breach was not carried that day, but lodgments were made along a mile of the covered way, and Captain John Parry of the grenadiers was killed.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "## The gates of Namur",
        "Boufflers saw no help was coming and asked for terms. When the garrison marched out, the honour of taking possession of the gates of Namur was given to Ingoldsby’s regiment, as a mark of what it had done. The allies had lost about 12,000 men in winning the fortress back, and the official return of casualties listed 92 dead and 123 wounded in Ingoldsby’s regiment.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "A royal warrant, given ‘before the castle of Namur’ on 12 August 1695, granted a thousand guilders to the officers of the regiment wounded before the town. The conquest, Broughton-Mainwaring wrote, added fresh lustre to the allied troops. On 9 February 1910 the Royal Welch Fusiliers were allowed to add NAMUR 1695 to the honours on their colours.[[cite:b3k-namur-cary,b3k-namur-bm]]",  # pounds-ok: Dutch guilders of 1695, a historic coin
    ],
    cy=[
        "Namur oedd anrhydedd brwydr gyntaf y Ffiwsilwyr Brenhinol Cymreig. Catrawd y Cyrnol Ingoldsby oedd ei henw pan arweiniodd y Brenin William III ei fyddin yn erbyn caer gryfaf y Gwledydd Isel yn haf 1695, chwe blynedd ar ôl sefydlu’r gatrawd. Yn 1751 y cafodd y teitl 23ain Gatrawd y Troedfilwyr.[[cite:b3k-namur-cary,rv8-nam-rwf]]",
        "## Caer na ellid ei chipio",
        "Saif Namur lle cyferfydd y Sambre â’r Meuse. Gwarchodid y dref gan ffosydd a rafelinau, a safai ei chadarnle ar graig uchel a ymddangosai y tu hwnt i bob cyrraedd. Y peiriannydd o’r Iseldiroedd, Cohorn, a gododd ei hamddiffynfeydd, a phan gipiodd y Ffrancod hi yn 1692 fe’u gwellwyd gan y Vauban mawr. Credai Louis XIV a’i farsialiaid na ellid ei chipio.[[cite:b3k-namur-cary]]",
        "Cuddiodd William ei fwriad â symudiadau i dwyllo’r gelyn. Anfonwyd catrawd Ingoldsby gyda saith bataliwn arall i fygwth Fort Knocque yn Fflandrys, a dim ond wedyn y gorymdeithiodd am Namur. Llwyddodd y Marsial Boufflers i daflu ei hun i’r dref cyn ei hamgylchynu, fel bod tua 16,000 o filwyr dethol Ffrainc yn ei dal, gyda digon o fwyd a phowdr. Ar 21 Mehefin cyrhaeddodd y gatrawd o flaen ei muriau.[[cite:b3k-namur-cary]]",
        "## Y ffordd gudd a’r gwrthsgarp",
        "Noswaith 8 Gorffennaf, tua saith o’r gloch, ymosododd y cynghreiriaid ar y gweithfeydd ar fryn Bouge o flaen y dref. Chwalodd y Prydeinwyr y palisadau a hela’r Ffrancod ymhlith eu batrïau eu hunain. Roedd catrawd Ingoldsby yn un o dri bataliwn a anfonwyd i gynnal ymosodiad yr Iseldirwyr ar y chwith, a gipiodd ei holl weithfeydd. Collodd y gatrawd y Capten John Hamilton a’r Is-gapten Jasaut yn farw.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "Ar 17 Gorffennaf daeth yr ymosodiad ar y gwrthsgarp o flaen porth St Nicolas. Gorymdeithiodd grenadwyr at y palisadau a thaflu eu grenadau drostynt. Yna daeth catrodau Ingoldsby a Saunderson allan o’r ffosydd a mynd i fyny’r glacis dan dân ffyrnig. Taniodd y Ffrancod ffrwydron bychain, a phan ddechreuodd y Ffiwsilwyr osod sachau gwlân a basgedi pridd ar y palisadau rhoddodd yr amddiffynwyr y sachau ar dân. Adroddodd y London Gazette i gatrawd y Cyrnol Ingoldsby ddioddef yn fawr, gan sefyll yn hir yn llawn dân y gaer. Neidiodd sawl un o’r grenadwyr dros y palisadau ac ymladd yn ddewr iawn yng nghanol y frwydr, a gorfodwyd y Ffrancod i ildio’r gwrthsgarp.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "Ysgrifennodd un o haneswyr yr ymgyrch, D’Auvergne, mai catrodau Ingoldsby a Saunderson ‘a ddioddefodd fwyaf o’n plith’ y noson honno. Lladdwyd yr Is-gapten Abraham Booker a’r Ensign Justinian Paget; clwyfwyd y Capteiniaid Purefoy, Jones a Stedman, yr Is-gapteiniaid Ogilvy, Moor, Disney a Lloyd, a’r Ensigniaid Patterson a Johnson. O fewn dyddiau cododd y dref y faner wen, a chiliodd ei garsiwn i’r cadarnle.[[cite:b3k-namur-bm,b3k-namur-cary]]",
        "## Brwsel a’r cadarnle",
        "Yna anfonwyd y gatrawd gyda llu Iarll Athlone i helpu Tywysog Vaudemont, a wthid gan y Ffrancod tua Brwsel. Ar y daith aeth heibio i bentref Waterloo, nad oedd neb wedi clywed amdano bryd hynny, ac roedd yn un o ddeg bataliwn a frysiodd ymlaen i gynorthwyo Vaudemont. Peledodd y Marsial Villeroi Frwsel am dri deg chwe awr, ond tynnodd yn ôl a methu â thorri drwodd i Namur.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "Ar 20 Awst ymosodwyd ar y cadarnle. Aeth cwmni grenadwyr y gatrawd i mewn gyda pharti’r Arglwydd Cutts yn erbyn bwlch y Terra Nova, ar draws tua 900 llath o dir agored dan dân. Ni chipiwyd y bwlch y diwrnod hwnnw, ond enillwyd troedle ar hyd milltir o’r ffordd gudd, a lladdwyd y Capten John Parry o’r grenadwyr.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "## Pyrth Namur",
        "Gwelodd Boufflers nad oedd cymorth yn dod a gofynnodd am amodau. Pan orymdeithiodd y garsiwn allan, rhoddwyd yr anrhydedd o feddiannu pyrth Namur i gatrawd Ingoldsby, yn arwydd o’r hyn a wnaethai. Roedd y cynghreiriaid wedi colli tua 12,000 o wŷr yn ennill y gaer yn ôl, a rhestrai’r cofnod swyddogol o’r colledion 92 yn farw a 123 wedi’u clwyfo yng nghatrawd Ingoldsby.[[cite:b3k-namur-cary,b3k-namur-bm]]",
        "Rhoddodd gwarant frenhinol, a roddwyd ‘o flaen castell Namur’ ar 12 Awst 1695, fil o guilders i swyddogion y gatrawd a glwyfwyd o flaen y dref. Ychwanegodd y goncwest, ysgrifennodd Broughton-Mainwaring, fri newydd at filwyr y cynghreiriaid. Ar 9 Chwefror 1910 cafodd y Ffiwsilwyr Brenhinol Cymreig ychwanegu NAMUR 1695 at yr anrhydeddau ar eu lliwiau.[[cite:b3k-namur-cary,b3k-namur-bm]]",
    ],
)


# ---------------------------------------------------------------- Blenheim, 1704
_c("b3k-blen-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 64–68 (1704)", CARY1_BY,
   "Marlborough invaded Bavaria on 24 June and joined Prince Eugene on the Kessel; the allied army of 52,000; Lord Cutts was "
   "given the attack on Blenheim; his first line was the 1st Guards, 10th, 21st, 23rd and 24th under Brigadier Row; at 12.45 "
   "p.m. on 2/13 August they crossed the Nebel under heavy fire; Row led on foot, ordered no shot until he struck the palings, "
   "reached the palisade and drove his sword into it; Row fell mortally wounded and fully a third of the brigade were struck "
   "down; French cavalry charged their flank and were repulsed by the Hessians; Ferguson’s brigade with what was left of Row’s "
   "attacked three times; Marlborough then broke the centre with 8,000 horse; the 12,000 men in Blenheim surrendered; the enemy "
   "lost about 40,000 killed, wounded and prisoners, 100 guns, 129 colours and 171 standards; the 23rd lost 2nd Lieutenant "
   "Reginald Rowlands killed and Major George Morgan, Captain Henry Cookman, Lieutenants Griffith Jones, Hugh Smyth (died of "
   "wounds), Jno. Paterson, Edm. Bayly, Fleetwood Dormer and Adjutant Jno. Powell wounded; afterwards the regiment marched to "
   "the Rhine and was sent to garrison Ruremonde.",
   "Goresgynnodd Marlborough Bafaria ar 24 Mehefin ac ymuno â’r Tywysog Eugene ar afon Kessel; byddin y cynghreiriaid o 52,000; "
   "rhoddwyd yr ymosodiad ar Blenheim i’r Arglwydd Cutts; ei linell gyntaf oedd y Gwarchodlu 1af, y 10fed, 21ain, 23ain a’r "
   "24ain dan y Brigadydd Row; am 12.45 y prynhawn ar 2/13 Awst croesasant y Nebel dan dân trwm; arweiniodd Row ar droed, "
   "gorchymyn dim ergyd nes iddo daro’r pyst, cyrraedd y palisâd a gwthio’i gleddyf iddo; syrthiodd Row wedi’i glwyfo’n farwol a "
   "tharwyd traean o’r frigâd i lawr; ymosododd marchoglu Ffrainc ar eu hystlys a’u gyrru’n ôl gan yr Hesiaid; ymosododd brigâd "
   "Ferguson gyda’r hyn oedd ar ôl o frigâd Row dair gwaith; yna torrodd Marlborough y canol ag 8,000 o farchogion; ildiodd y "
   "12,000 o wŷr yn Blenheim; collodd y gelyn tua 40,000 yn farw, wedi’u clwyfo a charcharorion, 100 o ynnau, 129 o luman a 171 "
   "o faneri; collodd y 23ain yr Ail Is-gapten Reginald Rowlands yn farw a chlwyfwyd yr Uwchgapten George Morgan, y Capten Henry "
   "Cookman, yr Is-gapteiniaid Griffith Jones, Hugh Smyth (a fu farw o’i glwyfau), Jno. Paterson, Edm. Bayly, Fleetwood Dormer a’r "
   "Adjiwtant Jno. Powell; wedyn gorymdeithiodd y gatrawd i’r Rhein a’i hanfon i garsiwn Ruremonde.",
   CARY1)
_c("b3k-blen-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 36–39 (1704)", BM_BY,
   "The plain between the armies two leagues long, bordered by the Danube; the allies nearly 52,000 with upwards of fifty "
   "cannon, the enemy nearly 60,000 with ninety guns; the attack began about a quarter before one on 13 August; Row’s brigade "
   "with the 23rd took two burning water-mills on the Nebel and attacked the village, Row striking his sword into the palisades "
   "before giving the word ‘fire’; in the storm of the battle the 23rd had repeated opportunities of distinguishing itself; at "
   "eight in the evening twenty-four battalions and twelve squadrons in Blenheim surrendered; Tallard said the allies had "
   "conquered the best troops in the world; allied losses 4,485 killed and 7,525 wounded.",
   "Y gwastadedd rhwng y byddinoedd ddwy gynghrair o hyd, ar lan afon Donaw; y cynghreiriaid bron 52,000 gyda thros hanner cant "
   "o ynnau, y gelyn bron 60,000 gyda naw deg o ynnau; dechreuodd yr ymosodiad tua chwarter i un ar 13 Awst; cipiodd brigâd Row "
   "gyda’r 23ain ddwy felin ddŵr ar dân ar y Nebel ac ymosod ar y pentref, Row yn taro’i gleddyf i’r palisadau cyn rhoi’r gair "
   "‘tân’; yn nhymestl y frwydr cafodd y 23ain sawl cyfle i ragori; am wyth yr hwyr ildiodd pedwar bataliwn ar hugain a deuddeg "
   "sgwadron yn Blenheim; dywedodd Tallard fod y cynghreiriaid wedi gorchfygu milwyr gorau’r byd; colledion y cynghreiriaid "
   "4,485 yn farw a 7,525 wedi’u clwyfo.",
   BM)
_c("b3k-blen-museum", ("RWF Museum", "Amgueddfa’r RWF"), "Battle of Blenheim, Germany, 1704 (On this day in Royal Welch history)", MUS_BY,
   "When the mist cleared the French saw Marlborough’s army advancing, led by Rowe’s Brigade with the 23rd Foot; no one fired "
   "until the brigadier gave the sign at thirty metres; twice they fought their way into the town before Marlborough released "
   "the cavalry against the French centre; a stunning victory and 12,000 prisoners; BLENHEIM became a regimental battle honour.",
   "Pan gododd y niwl gwelodd y Ffrancod fyddin Marlborough yn dod ymlaen, dan arweiniad brigâd Rowe gyda’r 23ain Troedfilwyr; "
   "ni thaniodd neb nes i’r brigadydd roi’r arwydd ar dri deg metr; ddwywaith ymladdasant eu ffordd i’r dref cyn i Marlborough "
   "ollwng y marchoglu ar ganol Ffrainc; buddugoliaeth syfrdanol a 12,000 o garcharorion; daeth BLENHEIM yn anrhydedd brwydr i’r "
   "gatrawd.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2020/08/battle-of-blenheim-germany-1704.html")
_c("b3k-blen-bb", ("British Battles", "British Battles"), "Battle of Blenheim", BB_BY,
   "The allies broke camp at 2 a.m. and the fog lifted at 7 a.m., showing the French the army half a mile away across the "
   "Nebel; Blenheim was held by 26 battalions and 12 squadrons; by 1 p.m. Row’s brigade of 1st Guards, 10th, 21st, 23rd Royal "
   "Welch Fusiliers and 24th were advancing under heavy fire, ordered not to fire until the brigadier struck the first "
   "fortification and then to storm with the bayonet; Row was shot down with his staff and about a third of his battalions; "
   "Ferguson’s brigade with the remnant of Row’s fought hand to hand in the outskirts; the overthrow was absolute; Queen Anne "
   "had a medal struck, and Marlborough’s house at Woodstock was named Blenheim Palace.",
   "Torrodd y cynghreiriaid wersyll am 2 y bore a chododd y niwl am 7, gan ddangos y fyddin i’r Ffrancod hanner milltir i ffwrdd "
   "dros y Nebel; daliai 26 bataliwn a 12 sgwadron Blenheim; erbyn 1 y prynhawn roedd brigâd Row o’r Gwarchodlu 1af, y 10fed, "
   "21ain, 23ain Ffiwsilwyr Brenhinol Cymreig a’r 24ain yn dod ymlaen dan dân trwm, dan orchymyn i beidio â thanio nes i’r "
   "brigadydd daro’r amddiffynfa gyntaf ac yna ymosod â’r bidog; saethwyd Row i lawr gyda’i staff a thua thraean o’i fataliynau; "
   "ymladdodd brigâd Ferguson gyda gweddill brigâd Row law yn llaw ar gyrion y pentref; roedd y dymchweliad yn llwyr; trawodd y "
   "Frenhines Anne fedal, ac enwyd tŷ Marlborough yn Woodstock yn Blenheim Palace.",
   "https://www.britishbattles.com/war-of-the-spanish-succession/battle-of-blenheim/")

LONG["blenheim1704"] = dict(
    people=[],
    refs=REFS,
    en=[
        "On 13 August 1704, by the calendar of today (2 August in the English calendar of the time), the Duke of Marlborough and Prince Eugene of Savoy beat the French and Bavarian armies beside the Danube. The 23rd Foot, the Royal Welch Fusiliers, stood in the front line of the attack on the village of Blenheim.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "## The march to the Danube",
        "In the summer of 1704 Marlborough marched his army from the Low Countries deep into Germany. On 24 June he crossed the Lech into Bavaria, and when Marshal Tallard came down the Danube to join the Elector of Bavaria, Marlborough joined forces with Eugene on the little river Kessel. The allies, about 52,000 strong, faced nearly 60,000 French and Bavarians posted behind the marshy Nebel, with the Danube on one side.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "The French did not believe they would be attacked. The allies broke camp at two in the morning, and when the fog lifted at seven the French saw the whole army deployed half a mile away across the stream. Their right rested on Blenheim, held by 26 battalions and 12 squadrons.[[cite:b3k-blen-bb]]",
        "## Row’s brigade",
        "Lord Cutts was given the attack on Blenheim. His column was formed in six lines, and the first line was the brigade of Brigadier Row: the 1st Guards and the 10th, 21st, 23rd and 24th Foot.[[cite:b3k-blen-cary,b3k-blen-bb]]",
        "At about a quarter to one the brigade crossed the Nebel under heavy fire from the French guns, taking two water-mills the French had set alight, and re-formed under a rise in the ground. Then it advanced on the village, Row leading on foot. His order was that not a shot should be fired until he had struck the palisade with his sword, and then the village was to be stormed with the bayonet.[[cite:b3k-blen-bm,b3k-blen-cary,b3k-blen-bb]]",
        "At about thirty paces a withering fire met the ranks. They closed up and pressed on. Row reached the palisade and drove his sword into it, and his men poured in their volley and tried to tear up the stakes with their hands. A deadly volley came back from behind the palisade. Row fell mortally wounded, and fully a third of the brigade went down with him.[[cite:b3k-blen-cary,b3k-blen-bb]]",
        "As the survivors fell back, French horsemen charged their flank, and the Hessians of the second line stood firm and drove them off with the help of five English squadrons. Then Ferguson’s brigade went in with what was left of Row’s. They fought hand to hand in the outskirts and hurled themselves at the palisade three times, but could get no further into the village.[[cite:b3k-blen-cary,b3k-blen-bb]] The Fusiliers’ own museum remembers that they fought their way into the town twice.[[cite:b3k-blen-museum]]",
        "## Victory",
        "Those attacks held the great French garrison in Blenheim, and Marlborough could now bring his whole cavalry across the Nebel. Some 8,000 horsemen in two lines broke the French centre, and Tallard himself was taken prisoner. Charles Churchill’s infantry closed round the back of Blenheim, and at eight in the evening twenty-four battalions and twelve squadrons there gave themselves up. Through all that storm, Broughton-Mainwaring wrote, the 23rd ‘had repeated opportunities of distinguishing itself’.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "The French and Bavarians lost about 40,000 killed, wounded and taken, with 100 guns, 129 colours and 171 standards. Tallard himself said that the allies had beaten the best troops in the world.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "## The regiment’s roll",
        "The allies lost 4,485 killed and 7,525 wounded. Of the 23rd, Second Lieutenant Reginald Rowlands was killed. Major George Morgan, Captain Henry Cookman, Lieutenants Griffith Jones, Hugh Smyth, John Paterson, Edmund Bayly and Fleetwood Dormer, and the adjutant John Powell were wounded, and Hugh Smyth died of his wounds. The losses among the soldiers of the regiment were never counted.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "Queen Anne had a medal struck for the victory, and Marlborough’s great house at Woodstock was named Blenheim Palace after it.[[cite:b3k-blen-bb]] BLENHEIM became one of the battle honours of the Royal Welch Fusiliers.[[cite:b3k-blen-museum]]",
    ],
    cy=[
        "Ar 13 Awst 1704, yn ôl calendr heddiw (2 Awst yng nghalendr Lloegr yr adeg honno), trechodd Dug Marlborough a’r Tywysog Eugene o Safwy fyddinoedd Ffrainc a Bafaria ar lan afon Donaw. Safai’r 23ain Troedfilwyr, y Ffiwsilwyr Brenhinol Cymreig, yn rheng flaen yr ymosodiad ar bentref Blenheim.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "## Yr ymdaith i afon Donaw",
        "Yn haf 1704 gorymdeithiodd Marlborough ei fyddin o’r Gwledydd Isel yn ddwfn i’r Almaen. Ar 24 Mehefin croesodd afon Lech i Fafaria, a phan ddaeth y Marsial Tallard i lawr afon Donaw i ymuno ag Etholydd Bafaria, unodd Marlborough ei luoedd ag Eugene ar afon fechan Kessel. Wynebai’r cynghreiriaid, tua 52,000 ohonynt, bron i 60,000 o Ffrancod a Bafariaid y tu ôl i’r Nebel gorsiog, ac afon Donaw ar un ochr.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "Ni chredai’r Ffrancod y byddai neb yn ymosod arnynt. Torrodd y cynghreiriaid wersyll am ddau o’r gloch y bore, a phan gododd y niwl am saith gwelodd y Ffrancod y fyddin gyfan yn ei rhengoedd hanner milltir i ffwrdd dros y nant. Pwysai eu hasgell dde ar Blenheim, a ddelid gan 26 bataliwn a 12 sgwadron.[[cite:b3k-blen-bb]]",
        "## Brigâd Row",
        "Rhoddwyd yr ymosodiad ar Blenheim i’r Arglwydd Cutts. Trefnwyd ei golofn yn chwe llinell, a’r llinell gyntaf oedd brigâd y Brigadydd Row: y Gwarchodlu 1af a’r 10fed, 21ain, 23ain a’r 24ain Troedfilwyr.[[cite:b3k-blen-cary,b3k-blen-bb]]",
        "Tua chwarter i un croesodd y frigâd y Nebel dan dân trwm gynnau Ffrainc, gan gipio dwy felin ddŵr yr oedd y Ffrancod wedi’u rhoi ar dân, ac ailffurfio dan gysgod codiad yn y tir. Yna aeth ymlaen at y pentref, a Row yn arwain ar droed. Ei orchymyn oedd na thaniai neb ergyd nes iddo daro’r palisâd â’i gleddyf, ac yna fod y pentref i’w gymryd â’r bidog.[[cite:b3k-blen-bm,b3k-blen-cary,b3k-blen-bb]]",
        "Tua deg llath ar hugain i ffwrdd daeth tân deifiol i gwrdd â’r rhengoedd. Caeasant y bylchau a gwthio ymlaen. Cyrhaeddodd Row y palisâd a gwthio’i gleddyf iddo, a thaniodd ei wŷr eu foli a cheisio rhwygo’r pyst o’r ddaear â’u dwylo. Daeth foli farwol yn ôl o’r tu ôl i’r palisâd. Syrthiodd Row wedi’i glwyfo’n farwol, a syrthiodd traean llawn o’r frigâd gydag ef.[[cite:b3k-blen-cary,b3k-blen-bb]]",
        "Wrth i’r rhai a oroesodd gilio, ymosododd marchogion Ffrainc ar eu hystlys, a safodd Hesiaid yr ail linell yn gadarn a’u gyrru ymaith gyda chymorth pum sgwadron Seisnig. Yna aeth brigâd Ferguson i mewn gyda’r hyn oedd ar ôl o frigâd Row. Ymladdasant law yn llaw ar gyrion y pentref a hyrddio’u hunain at y palisâd dair gwaith, ond ni allent fynd ymhellach i mewn.[[cite:b3k-blen-cary,b3k-blen-bb]] Mae amgueddfa’r Ffiwsilwyr eu hunain yn cofio iddynt ymladd eu ffordd i’r dref ddwywaith.[[cite:b3k-blen-museum]]",
        "## Buddugoliaeth",
        "Daliodd yr ymosodiadau hynny garsiwn mawr Ffrainc yn Blenheim, a gallai Marlborough yn awr ddod â’i holl farchoglu dros y Nebel. Torrodd tua 8,000 o farchogion mewn dwy linell ganol Ffrainc, a daliwyd Tallard ei hun. Caeodd gwŷr traed Charles Churchill o gwmpas cefn Blenheim, ac am wyth yr hwyr ildiodd pedwar bataliwn ar hugain a deuddeg sgwadron yno. Drwy’r holl dymestl honno, ysgrifennodd Broughton-Mainwaring, cafodd y 23ain ‘sawl cyfle i ragori’.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "Collodd y Ffrancod a’r Bafariaid tua 40,000 yn farw, wedi’u clwyfo a’u dal, gyda 100 o ynnau, 129 o luman a 171 o faneri. Dywedodd Tallard ei hun fod y cynghreiriaid wedi trechu milwyr gorau’r byd.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "## Rhestr y gatrawd",
        "Collodd y cynghreiriaid 4,485 yn farw a 7,525 wedi’u clwyfo. O’r 23ain, lladdwyd yr Ail Is-gapten Reginald Rowlands. Clwyfwyd yr Uwchgapten George Morgan, y Capten Henry Cookman, yr Is-gapteiniaid Griffith Jones, Hugh Smyth, John Paterson, Edmund Bayly a Fleetwood Dormer, a’r adjiwtant John Powell, a bu farw Hugh Smyth o’i glwyfau. Ni chyfrifwyd erioed golledion milwyr cyffredin y gatrawd.[[cite:b3k-blen-cary,b3k-blen-bm]]",
        "Trawodd y Frenhines Anne fedal i ddathlu’r fuddugoliaeth, ac enwyd tŷ mawr Marlborough yn Woodstock yn Blenheim Palace ar ei hôl.[[cite:b3k-blen-bb]] Daeth BLENHEIM yn un o anrhydeddau brwydr y Ffiwsilwyr Brenhinol Cymreig.[[cite:b3k-blen-museum]]",
    ],
)


# ---------------------------------------------------------------- Dettingen, 1743
_c("b3k-dett-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 105–108 (1743)", CARY1_BY,
   "King George II took command of the army at Aschaffenburg on 8 June; it had had little or no bread for days and the French "
   "held both banks of the Main; the King retired towards Hanau; Noailles sent 30,000 men under the Duc de Gramont across the "
   "Main at Seligenstadt to hold the defiles of Dettingen and boasted that he had the allies in a ‘mousetrap’; Gramont left his "
   "strong position for the plain; the King drew up two lines of infantry, the 23rd slightly to the left of the first, and on "
   "his waving his sword the first line advanced; the journal of an officer in Colonel Peers’s Welsh Fusiliers: the long "
   "bullets swept off ranks and files; the army’s shouts at 100 paces; they attacked the Regiment of Navarre, marching in close "
   "order ‘as firm as a wall’, not firing till within 60 paces; engaged two other regiments; ‘Our Colonel fell in the first "
   "attack, shot in the mouth, and out at the neck’; Brigadier Huske shot through the foot but kept his post; the regiment "
   "‘sustain’d little loss, tho’ much engaged’ and ‘our whole army gives us great honour’; it rained all night; the French lost "
   "about 6,000, the allies about 2,500; the 23rd had 15 killed and 27 wounded, Colonel Peers dying a few hours later and "
   "Lieutenant Richard Price wounded; the battle lasted four hours; the last time a British sovereign took the field in person; "
   "DETTINGEN granted for the colour on 11 September 1882; Huske became colonel and was nicknamed ‘Daddy Huske’.",
   "Cymerodd y Brenin Siôr II yr awenau yn Aschaffenburg ar 8 Mehefin; ychydig neu ddim bara a gawsai’r fyddin ers dyddiau ac "
   "roedd y Ffrancod yn dal dwy lan afon Main; enciliodd y Brenin tua Hanau; anfonodd Noailles 30,000 o wŷr dan Ddug Gramont dros "
   "afon Main yn Seligenstadt i ddal culffyrdd Dettingen a brolio bod y cynghreiriaid ganddo mewn ‘trap llygod’; gadawodd "
   "Gramont ei safle cadarn am y gwastadedd; gosododd y Brenin ddwy linell o wŷr traed, y 23ain ychydig i’r chwith yn y "
   "gyntaf, ac wedi iddo chwifio’i gleddyf aeth y llinell gyntaf ymlaen; dyddlyfr swyddog yn Ffiwsilwyr Cymreig y Cyrnol Peers: "
   "ysgubai’r ‘bwledi hir’ rengoedd cyfain; bloeddiadau’r fyddin ar 100 cam; ymosodasant ar Gatrawd Navarre, gan orymdeithio’n "
   "glòs ‘mor gadarn â mur’, heb danio nes dod o fewn 60 cam; ymladd â dwy gatrawd arall; ‘Syrthiodd ein Cyrnol yn yr ymosodiad "
   "cyntaf, wedi’i saethu yn ei geg ac allan drwy ei wddf’; saethwyd y Brigadydd Huske drwy ei droed ond daliodd ei swydd; "
   "‘ychydig a gollodd’ y gatrawd ‘er iddi ymladd yn galed’ ac ‘mae’n holl fyddin yn rhoi anrhydedd mawr i ni’; bu’n bwrw drwy’r "
   "nos; collodd y Ffrancod tua 6,000, y cynghreiriaid tua 2,500; lladdwyd 15 o’r 23ain a chlwyfwyd 27, a bu farw’r Cyrnol Peers "
   "ymhen ychydig oriau a chlwyfwyd yr Is-gapten Richard Price; parhaodd y frwydr bedair awr; y tro olaf i frenin Prydeinig fynd "
   "i’r maes ei hun; caniatawyd DETTINGEN ar y lliw ar 11 Medi 1882; daeth Huske yn gyrnol a’i alw’n ‘Daddy Huske’.",
   CARY1)
_c("b3k-dett-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 62–64 (1743)", BM_BY,
   "Marshal Noailles crossed the Rhine in June with 60,000 men and hemmed the allies in at Aschaffenburg; the retreat began on "
   "26 June; 30,000 French crossed at Seligenstadt and drew up at Dettingen, the allies’ road lying between a mountain and the "
   "Main; Gramont advanced through the defile and gave up his advantage; on 27 June the British, under the eye of their King, "
   "met the French attack with steadiness and the French recrossed the Main with the loss of 5,000; the Royal Welsh Fusiliers "
   "had fifteen men killed, Colonel Peers wounded in the throat and afterwards died, Lieutenant Price and twenty-seven men "
   "wounded; the Duke of Cumberland, wounded, told the surgeons to begin with a wounded French officer, the Count de Fenelon; "
   "the last action in which a British monarch commanded the army.",
   "Croesodd y Marsial Noailles y Rhein ym Mehefin gyda 60,000 o wŷr a chau’r cynghreiriaid i mewn yn Aschaffenburg; dechreuodd "
   "yr encil ar 26 Mehefin; croesodd 30,000 o Ffrancod yn Seligenstadt a sefyll yn Dettingen, a ffordd y cynghreiriaid rhwng "
   "mynydd ac afon Main; daeth Gramont ymlaen drwy’r gulffordd a cholli ei fantais; ar 27 Mehefin wynebodd y Prydeinwyr, dan "
   "lygad eu Brenin, ymosodiad Ffrainc yn ddiysgog ac ailgroesodd y Ffrancod afon Main gan golli 5,000; lladdwyd pymtheg o’r "
   "Ffiwsilwyr Brenhinol Cymreig, clwyfwyd y Cyrnol Peers yn ei wddf a bu farw wedyn, a chlwyfwyd yr Is-gapten Price a "
   "saith ar hugain o wŷr; dywedodd Dug Cumberland, ac yntau wedi’i glwyfo, wrth y llawfeddygon am ddechrau gyda swyddog "
   "Ffrengig clwyfedig, y Cownt de Fenelon; y frwydr olaf i frenin Prydeinig arwain y fyddin.",
   BM)
_c("b3k-dett-museum", ("RWF Museum", "Amgueddfa’r RWF"), "16th May 1743: On this day in RWF history (Battle of Dettingen)", MUS_BY,
   "Dettingen was the last battle in which a king personally led his army; a glorious victory for the allies; the 23rd "
   "‘sustain’d little loss, tho’ much engaged’ and only one officer lost his life, Colonel Newsham Peers, the Colonel of the "
   "Regiment, the last colonel to lead the regiment personally in battle.",
   "Dettingen oedd y frwydr olaf i frenin arwain ei fyddin yn bersonol; buddugoliaeth ogoneddus i’r cynghreiriaid; ‘ychydig a "
   "gollodd’ y 23ain ‘er iddi ymladd yn galed’ a dim ond un swyddog a gollodd ei fywyd, y Cyrnol Newsham Peers, Cyrnol y "
   "Gatrawd, y cyrnol olaf i arwain y gatrawd yn bersonol mewn brwydr.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2015/05/16th-may-1743-on-this-day-in-rwf-history.html")

LONG["dettingen1743"] = dict(
    people=[],
    refs=REFS,
    en=[
        "At Dettingen on the river Main, on 27 June 1743, King George II led his army in battle himself, the last British sovereign ever to do so. The Royal Welch Fusiliers marched in his first line, and their colonel, Newsham Peers, was mortally wounded at their head.[[cite:b3k-dett-cary,b3k-dett-museum]]",
        "## The mousetrap",
        "It was the War of the Austrian Succession. The allied army had come up the Main to Aschaffenburg, and there the French under Marshal Noailles, some 60,000 strong, hemmed it in. When the King took command on 8 June the soldiers had had little or no bread for days, and the French held both banks of the river, so no supplies could reach them.[[cite:b3k-dett-cary,b3k-dett-bm]]",
        "The King saw that the army must fall back down the Main to Hanau, where food and reinforcements were waiting. The retreat began on 26 June. Noailles at once sent 30,000 men under his nephew the Duc de Gramont across the river at Seligenstadt, ahead of the allies, to hold the narrow way at Dettingen. The allies’ road lay between the river and wooded hills, and Noailles boasted that he had them in a ‘mousetrap’.[[cite:b3k-dett-cary,b3k-dett-bm]]",
        "But Gramont would not wait. He left his strong position in the defile and came out on the open plain to attack.[[cite:b3k-dett-cary,b3k-dett-bm]]",
        "## ‘As firm as a wall’",
        "The King drew up his army in two lines of infantry, its left on the river and its right covered by nine regiments of British cavalry. The 23rd stood a little to the left of the first line. The King waved his sword and called out to his men, and the whole first line went forward.[[cite:b3k-dett-cary]]",
        "An officer of ‘Col. Piers’s Foot, of Welsh Fusiliers’ wrote down what followed. The French cannon balls, the ‘long bullets’ as the men called them, swept off whole ranks and files, but the men were eager for the fight, and when they came within musket shot they kept their order as on any other day. The army gave such shouts at a hundred paces that, deserters said afterwards, it struck fear into the French lines.[[cite:b3k-dett-cary]]",
        "The Welsh Fusiliers attacked the Regiment of Navarre, one of the finest in the French army. ‘Our people imitated their predecessors in the last War gloriously,’ the officer wrote, ‘marching in close order, as firm as a wall, and did not fire till we came within 60 paces, and still kept advancing.’ The second volley turned Navarre about. The Fusiliers then met two more regiments in turn, and each stood for only one volley.[[cite:b3k-dett-cary]]",
        "## The colonel falls",
        "‘Our Colonel fell in the first attack,’ the officer went on, ‘shot in the mouth, and out at the neck: but there are hopes of his recovery.’ Brigadier Huske, ‘who behaved gloriously, and quite cool’, was shot through the foot at the same moment and kept his post. What saved the regiment, the officer thought, was its close order and holding its fire until it was near.[[cite:b3k-dett-cary]]",
        "After four hours of hard fighting the French were driven back across the Main, losing some 5,000 or 6,000 killed, wounded and drowned. The allies lost about 2,000 to 2,500.[[cite:b3k-dett-cary,b3k-dett-bm]] In the regiment, fifteen men were killed and twenty-seven wounded, with Lieutenant Richard Price. Colonel Peers died of his wound a few hours after the battle; he was the last colonel to lead the regiment himself in battle.[[cite:b3k-dett-cary,b3k-dett-bm,b3k-dett-museum]]",
        "The regiment, the officer wrote proudly, ‘sustain’d little loss, tho’ much engaged: and indeed our whole army gives us great honour.’ The night after the battle it rained without stopping, and the army slept under arms on the field before marching on to Hanau.[[cite:b3k-dett-cary]]",
        "## Remembering Dettingen",
        "The King’s son, the Duke of Cumberland, was wounded that day, and he told the surgeons to see first to a wounded French prisoner, the Count de Fenelon, who was in greater need.[[cite:b3k-dett-bm]] Brigadier John Huske, healed of his wound, became colonel of the 23rd in Peers’s place, and he cared so well for his men that they called him ‘Daddy Huske’.[[cite:b3k-dett-cary]]",
        "The London Gazette wrote that all the troops engaged ‘behaved with the utmost resolution, bravery, and intrepidity’. On 11 September 1882 the regiment was allowed to carry DETTINGEN on its colour.[[cite:b3k-dett-cary]]",
    ],
    cy=[
        "Yn Dettingen ar afon Main, ar 27 Mehefin 1743, arweiniodd y Brenin Siôr II ei fyddin i’r frwydr ei hun, y brenin Prydeinig olaf erioed i wneud hynny. Gorymdeithiai’r Ffiwsilwyr Brenhinol Cymreig yn ei linell gyntaf, a chlwyfwyd eu cyrnol, Newsham Peers, yn angheuol wrth eu harwain.[[cite:b3k-dett-cary,b3k-dett-museum]]",
        "## Y trap llygod",
        "Rhyfel Olyniaeth Awstria oedd hi. Roedd byddin y cynghreiriaid wedi dod i fyny afon Main i Aschaffenburg, ac yno caeodd y Ffrancod dan y Marsial Noailles, tua 60,000 ohonynt, amdani. Pan gymerodd y Brenin yr awenau ar 8 Mehefin ychydig neu ddim bara a gawsai’r milwyr ers dyddiau, ac roedd y Ffrancod yn dal dwy lan yr afon, fel na allai dim cyflenwad eu cyrraedd.[[cite:b3k-dett-cary,b3k-dett-bm]]",
        "Gwelodd y Brenin fod rhaid i’r fyddin gilio i lawr afon Main i Hanau, lle roedd bwyd a milwyr newydd yn aros. Dechreuodd yr encil ar 26 Mehefin. Anfonodd Noailles ar unwaith 30,000 o wŷr dan ei nai, Dug Gramont, dros yr afon yn Seligenstadt, o flaen y cynghreiriaid, i ddal y ffordd gul yn Dettingen. Rhedai ffordd y cynghreiriaid rhwng yr afon a bryniau coediog, a brolio a wnâi Noailles fod ganddo hwy mewn ‘trap llygod’.[[cite:b3k-dett-cary,b3k-dett-bm]]",
        "Ond ni fynnai Gramont aros. Gadawodd ei safle cadarn yn y gulffordd a dod allan i’r gwastadedd agored i ymosod.[[cite:b3k-dett-cary,b3k-dett-bm]]",
        "## ‘Mor gadarn â mur’",
        "Gosododd y Brenin ei fyddin mewn dwy linell o wŷr traed, ei hasgell chwith ar yr afon a’i hasgell dde dan gysgod naw catrawd o farchoglu Prydain. Safai’r 23ain ychydig i’r chwith yn y llinell gyntaf. Chwifiodd y Brenin ei gleddyf a galw ar ei wŷr, ac aeth y llinell gyntaf gyfan ymlaen.[[cite:b3k-dett-cary]]",
        "Ysgrifennodd swyddog yn ‘Col. Piers’s Foot, of Welsh Fusiliers’ yr hyn a ddilynodd. Ysgubai peli canon Ffrainc, y ‘bwledi hir’ fel y galwai’r dynion hwy, rengoedd cyfain i ffwrdd, ond roedd y dynion yn awyddus am y frwydr, a phan ddaethant o fewn ergyd mwsged cadwasant eu trefn fel ar unrhyw ddiwrnod arall. Bloeddiodd y fyddin y fath floeddiadau ar gan cam nes, meddai ffoaduriaid wedyn, i ofn daro rhengoedd Ffrainc.[[cite:b3k-dett-cary]]",
        "Ymosododd y Ffiwsilwyr Cymreig ar Gatrawd Navarre, un o’r goreuon ym myddin Ffrainc. ‘Dilynodd ein gwŷr esiampl eu rhagflaenwyr yn y Rhyfel diwethaf yn ogoneddus,’ ysgrifennodd y swyddog, ‘gan orymdeithio’n glòs, mor gadarn â mur, heb danio nes dod o fewn 60 cam, a dal i fynd ymlaen.’ Trodd yr ail foli Navarre yn ei hôl. Yna wynebodd y Ffiwsilwyr ddwy gatrawd arall yn eu tro, ac ni safodd y naill na’r llall ond am un foli.[[cite:b3k-dett-cary]]",
        "## Y cyrnol yn syrthio",
        "‘Syrthiodd ein Cyrnol yn yr ymosodiad cyntaf,’ aeth y swyddog ymlaen, ‘wedi’i saethu yn ei geg ac allan drwy ei wddf: ond mae gobaith y gwella.’ Saethwyd y Brigadydd Huske, ‘a ymddygodd yn ogoneddus, ac yn gwbl dawel’, drwy ei droed yr un funud a daliodd ei swydd. Yr hyn a achubodd y gatrawd, tybiai’r swyddog, oedd ei threfn glòs a’i bod yn dal ei thân nes dod yn agos.[[cite:b3k-dett-cary]]",
        "Wedi pedair awr o ymladd caled gyrrwyd y Ffrancod yn ôl dros afon Main, gan golli tua 5,000 neu 6,000 yn farw, wedi’u clwyfo a’u boddi. Collodd y cynghreiriaid tua 2,000 i 2,500.[[cite:b3k-dett-cary,b3k-dett-bm]] Yn y gatrawd lladdwyd pymtheg o wŷr a chlwyfwyd saith ar hugain, gyda’r Is-gapten Richard Price. Bu farw’r Cyrnol Peers o’i glwyf ychydig oriau wedi’r frwydr; ef oedd y cyrnol olaf i arwain y gatrawd ei hun mewn brwydr.[[cite:b3k-dett-cary,b3k-dett-bm,b3k-dett-museum]]",
        "Ychydig a gollodd y gatrawd, ysgrifennodd y swyddog yn falch, ‘er iddi ymladd yn galed: ac yn wir mae’n holl fyddin yn rhoi anrhydedd mawr i ni.’ Y noson wedi’r frwydr bu’n bwrw glaw yn ddi-baid, a chysgodd y fyddin dan arfau ar y maes cyn gorymdeithio ymlaen i Hanau.[[cite:b3k-dett-cary]]",
        "## Cofio Dettingen",
        "Clwyfwyd mab y Brenin, Dug Cumberland, y diwrnod hwnnw, a dywedodd wrth y llawfeddygon am weld yn gyntaf at garcharor Ffrengig clwyfedig, y Cownt de Fenelon, a oedd mewn mwy o angen.[[cite:b3k-dett-bm]] Daeth y Brigadydd John Huske, wedi gwella o’i glwyf, yn gyrnol y 23ain yn lle Peers, a gofalai mor dda am ei wŷr nes iddynt ei alw’n ‘Daddy Huske’.[[cite:b3k-dett-cary]]",
        "Ysgrifennodd y London Gazette fod yr holl filwyr a fu yn y frwydr wedi ‘ymddwyn gyda’r penderfyniad, y dewrder a’r gwroldeb mwyaf’. Ar 11 Medi 1882 cafodd y gatrawd ganiatâd i ddwyn DETTINGEN ar ei lliw.[[cite:b3k-dett-cary]]",
    ],
)


# ---------------------------------------------------------------- Minden, 1759
_c("b3k-mind-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 130–134 (1759)", CARY1_BY,
   "De Broglie seized Minden and its bridge over the Weser on 9 July; Contades had about 60,000 against Ferdinand’s 45,000, "
   "in a strong position south of Minden; Ferdinand set Wangenheim’s corps, with a British grenadier battalion, as a bait; "
   "early on 1 August the French moved out; Spörcken’s column was the 12th, 20th, 23rd, 25th, 37th and 51st; Tory’s Journal "
   "gives the 23rd 505 strong (24 officers, 23 sergeants, 458 rank and file); first line 12th, 37th and 23rd under Brigadier "
   "Waldegrave, second line 20th, 51st and 25th under Kingsley; the French had 63 squadrons in the centre and 18 in reserve; "
   "Count Taube’s message to advance with drums beating was misunderstood; the line halted under a small wood, then the drums "
   "rolled and the first brigade marched, outpacing its guns, under the cross-fire of some sixty guns, ‘with the cool precision "
   "of a review’; eleven squadrons charged and were met by a volley held until the horsemen were almost on them; a second charge "
   "of fourteen squadrons and four brigades of foot; a third charge by the Carabiniers and Gendarmerie; Lord George Sackville’s "
   "cavalry did not advance; Saxon battalions struck the right; by nine Contades ordered the retreat; 43 guns, 10 colours and 7 "
   "standards taken; French loss 7,086, allied 2,797; the 23rd lost four sergeants and 31 rank and file killed, Lt-Col Edward "
   "Sacheverel Pole and nine officers, 6 sergeants, 3 drummers and 153 rank and file wounded, 10 missing; Ferdinand’s general "
   "order: next to God he gave the glory of the day to the British infantry and two Hanoverian Guards battalions; MINDEN "
   "authorised on the colour in 1801.",
   "Cipiodd de Broglie Minden a’i phont dros afon Weser ar 9 Gorffennaf; roedd gan Contades tua 60,000 yn erbyn 45,000 Ferdinand, "
   "mewn safle cadarn i’r de o Minden; gosododd Ferdinand gorfflu Wangenheim, gyda bataliwn o grenadwyr Prydeinig, yn abwyd; yn "
   "gynnar ar 1 Awst symudodd y Ffrancod allan; colofn Spörcken oedd y 12fed, 20fed, 23ain, 25ain, 37ain a’r 51ain; yn ôl "
   "Dyddlyfr Tory roedd y 23ain yn 505 (24 swyddog, 23 rhingyll, 458 o filwyr); y llinell gyntaf y 12fed, 37ain a’r 23ain dan y "
   "Brigadydd Waldegrave, yr ail y 20fed, 51ain a’r 25ain dan Kingsley; roedd gan Ffrainc 63 sgwadron yn y canol a 18 wrth gefn; "
   "camddeallwyd neges y Cownt Taube i fynd ymlaen â’r drymiau’n curo; arhosodd y llinell dan goedlan fechan, yna rholiodd y "
   "drymiau ac aeth y frigâd gyntaf ymlaen, gan adael ei gynnau ar ôl, dan groesdân tua thrigain o ynnau, ‘gyda manylder tawel "
   "adolygiad’; ymosododd un sgwadron ar ddeg a’u cyfarfod â foli a ddaliwyd nes bod y marchogion bron arnynt; ail ymosodiad o "
   "bedwar sgwadron ar ddeg a phedair brigâd o wŷr traed; trydydd ymosodiad gan y Carabiniers a’r Gendarmerie; nid aeth marchoglu’r "
   "Arglwydd George Sackville ymlaen; trawodd bataliynau Sacsonaidd yr asgell dde; erbyn naw gorchmynnodd Contades encilio; "
   "cipiwyd 43 o ynnau, 10 lliw a 7 baner; collodd Ffrainc 7,086, y cynghreiriaid 2,797; collodd y 23ain bedwar rhingyll a 31 o "
   "filwyr yn farw, clwyfwyd yr Is-gyrnol Edward Sacheverel Pole a naw swyddog, 6 rhingyll, 3 drymiwr a 153 o filwyr, a 10 ar "
   "goll; gorchymyn cyffredinol Ferdinand: nesaf at Dduw rhoddai ogoniant y dydd i wŷr traed Prydain a dau fataliwn Gwarchodlu "
   "Hanofer; caniatawyd MINDEN ar y lliw yn 1801.",
   CARY1)
_c("b3k-mind-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 73–76 (1759)", BM_BY,
   "The 23rd, commanded by Lt-Col Edward Sacheverel Pole, with the 12th and 37th led the attack on the French left, where "
   "Contades had posted the elite of his cavalry, the carabineers and gendarmes; the artillery rent chasms in the ranks; a "
   "rolling volley from the three British regiments turned the first charge; another line of French horsemen, ‘gay in splendid "
   "uniforms and formidable in numbers’, was broken by a tempest of bullets; the whole French cavalry was routed; the action "
   "began between six and seven in the morning and by ten the French army had left the field; quotes from the Campaigns of "
   "Prince Ferdinand (‘such was the unshaken firmness of those troops … that nothing could stop them’), the Annual Register and "
   "Smollett; the six regiments were the 12th, 20th, 23rd, 25th, 37th and 51st; the King’s authority to bear MINDEN on the "
   "colours and appointments; the regiment shared the pursuit and wintered in the bishopric of Osnabrück.",
   "Arweiniodd y 23ain, dan yr Is-gyrnol Edward Sacheverel Pole, gyda’r 12fed a’r 37ain, yr ymosodiad ar asgell chwith Ffrainc, "
   "lle gosodasai Contades oreuon ei farchoglu, y carabiniers a’r gendarmes; rhwygodd y gynnau fylchau yn y rhengoedd; trodd "
   "foli dreigl y tair catrawd yr ymosodiad cyntaf; torrwyd llinell arall o farchogion Ffrainc, ‘yn llachar mewn lifrai gwych ac "
   "yn arswydus o niferus’, gan dymestl o fwledi; chwalwyd holl farchoglu Ffrainc; dechreuodd y frwydr rhwng chwech a saith y "
   "bore ac erbyn deg roedd byddin Ffrainc wedi gadael y maes; dyfyniadau o Campaigns of Prince Ferdinand, yr Annual Register a "
   "Smollett; y chwe chatrawd oedd y 12fed, 20fed, 23ain, 25ain, 37ain a’r 51ain; awdurdod y Brenin i ddwyn MINDEN ar y lliwiau; "
   "rhannodd y gatrawd yn yr ymlid a gaeafu yn esgobaeth Osnabrück.",
   BM)
_c("b3k-mind-bb", ("British Battles", "British Battles"), "Battle of Minden", BB_BY,
   "Waldegrave’s leading brigade was the 23rd Royal Welch Fusiliers, the 37th and the 12th; on the day before, marching up from "
   "the camp near Hille, the regiments picked wild roses from the hedges and decorated their hats and uniforms; the order to "
   "advance ‘on the beat of drum’ is said to have been taken as ‘to the beat of drum’; the 23rd lost 10 officers and 196 men "
   "killed and wounded; the six regiments and their successors keep Minden Day with parades and dinners, wearing roses in their "
   "hats; every 1 August six red roses are delivered to the British Consulate in Chicago.",
   "Brigâd flaen Waldegrave oedd y 23ain Ffiwsilwyr Brenhinol Cymreig, y 37ain a’r 12fed; y diwrnod cynt, wrth orymdeithio o’r "
   "gwersyll ger Hille, casglodd y catrodau rosod gwyllt o’r cloddiau ac addurno’u hetiau a’u lifrai; dywedir i’r gorchymyn i "
   "symud ‘ar guriad y drwm’ gael ei ddeall fel ‘i guriad y drwm’; collodd y 23ain 10 swyddog a 196 o wŷr yn farw ac wedi’u "
   "clwyfo; mae’r chwe chatrawd a’u holynwyr yn cadw Diwrnod Minden â gorymdeithiau a chiniawau, gan wisgo rhosod yn eu hetiau; "
   "bob 1 Awst danfonir chwe rhosyn coch i Gonswliaeth Prydain yn Chicago.",
   "https://www.britishbattles.com/frederick-the-great-wars/seven-years-war/battle-of-minden/")

LONG["minden1759"] = dict(
    people=[],
    refs=REFS,
    en=[
        "On 1 August 1759, on the plain outside Minden in Westphalia, six British regiments of foot marched straight at the massed cavalry of France and broke it, charge after charge. The 23rd, the Royal Welch Fusiliers, was in the leading brigade.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "## Roses from the hedges",
        "It was the Seven Years’ War. The French under Marshal de Contades, about 60,000 strong, had seized Minden and its bridge over the Weser and taken up a strong position south of the town. Prince Ferdinand of Brunswick had only some 45,000. To draw the French out, he left a corps under Wangenheim where it seemed open to attack, and in the early hours of 1 August the whole French army moved out against it.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "The day before, as the regiments marched up from their camp near Hille, the soldiers picked wild roses from the hedges and put them in their hats and coats.[[cite:b3k-mind-bb]]",
        "Ferdinand’s army advanced in eight columns. General Spörcken’s column held the six British regiments: the 12th, 20th, 23rd, 25th, 37th and 51st. The 23rd went into action 505 strong, 24 officers, 23 sergeants and 458 rank and file, under Lieutenant Colonel Edward Sacheverel Pole. With the 12th and 37th it formed the first line, under Brigadier Waldegrave, and Kingsley’s brigade followed behind, with Hanoverian foot guards on the flanks.[[cite:b3k-mind-cary,b3k-mind-bm,b3k-mind-bb]]",
        "## To the beat of the drum",
        "Facing them, in the centre of the French line, stood sixty-three squadrons of cavalry with eighteen more in reserve, the finest horsemen of France. Ferdinand sent word that when the time came the infantry should advance with drums beating. The message was taken to mean that they should advance at once. The line waited for a short time under cover of a small wood; then the drums rolled, and the first brigade marched out so fast that it left its own guns behind.[[cite:b3k-mind-cary,b3k-mind-bb]]",
        "They walked into the cross-fire of some sixty guns, which tore gaps in the ranks, and they kept on ‘with the cool precision of a review in peace time’. Eleven squadrons of French cavalry charged them. The line halted, held its fire until the horsemen were almost upon it, and fired one volley. The ground was strewn with men and horses, and the few riders who reached the front rank were met with the bayonet.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "A second charge came, fourteen squadrons from the French second line, and four brigades of French infantry tried to fire into their flank. For a moment the line wavered, then closed its ranks, broke the horsemen with another volley and turned on the infantry and drove them back. A third charge, by the Carabiniers and the Gendarmerie, the pride of the French army, went the same way.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "## ‘Nothing could stop them’",
        "The British cavalry on the right never came forward to finish the work, and Saxon battalions struck the right of the British foot, but German horsemen scattered them. By nine in the morning Contades saw that the day was lost, and by ten the French army had left the field, leaving forty-three guns, ten colours and seven standards.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "A history of Ferdinand’s campaigns wrote that ‘such was the unshaken firmness of those troops … that nothing could stop them, and the whole body of French cavalry was totally routed.’ The next day Ferdinand gave his greatest thanks to the British infantry and the two battalions of Hanoverian Guards, and declared that, next to God, he owed the glory of the day to their courage.[[cite:b3k-mind-bm,b3k-mind-cary]]",
        "## The cost, and Minden Day",
        "The 23rd lost four sergeants and thirty-one men killed. Lieutenant Colonel Pole, nine other officers, six sergeants, three drummers and 153 men were wounded, and ten were missing.[[cite:b3k-mind-cary,b3k-mind-bm]] The regiment was given the right to bear MINDEN on its colour in 1801.[[cite:b3k-mind-cary]]",
        "Every year the six regiments and those who came after them keep Minden Day, with parades and dinners and roses in their hats, in memory of the roses picked on the march. And every 1 August six red roses are left at the British Consulate in Chicago, with a card naming the six regiments of Minden.[[cite:b3k-mind-bb]]",
    ],
    cy=[
        "Ar 1 Awst 1759, ar y gwastadedd y tu allan i Minden yn Westffalia, gorymdeithiodd chwe chatrawd o wŷr traed Prydain yn syth at farchoglu niferus Ffrainc a’i chwalu, ymosodiad ar ôl ymosodiad. Roedd y 23ain, y Ffiwsilwyr Brenhinol Cymreig, yn y frigâd flaen.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "## Rhosod o’r cloddiau",
        "Rhyfel y Saith Mlynedd oedd hi. Roedd y Ffrancod dan y Marsial de Contades, tua 60,000 ohonynt, wedi cipio Minden a’i phont dros afon Weser a chymryd safle cadarn i’r de o’r dref. Dim ond tua 45,000 oedd gan y Tywysog Ferdinand o Brunswick. I dynnu’r Ffrancod allan, gadawodd gorfflu dan Wangenheim lle yr ymddangosai’n agored i ymosodiad, ac yn oriau mân 1 Awst symudodd holl fyddin Ffrainc allan yn ei erbyn.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "Y diwrnod cynt, wrth i’r catrodau orymdeithio o’u gwersyll ger Hille, casglodd y milwyr rosod gwyllt o’r cloddiau a’u gwisgo yn eu hetiau a’u cotiau.[[cite:b3k-mind-bb]]",
        "Aeth byddin Ferdinand ymlaen mewn wyth colofn. Yng ngholofn y Cadfridog Spörcken roedd y chwe chatrawd Brydeinig: y 12fed, 20fed, 23ain, 25ain, 37ain a’r 51ain. Aeth y 23ain i’r frwydr yn 505 o wŷr, 24 swyddog, 23 rhingyll a 458 o filwyr, dan yr Is-gyrnol Edward Sacheverel Pole. Gyda’r 12fed a’r 37ain ffurfiai’r llinell gyntaf, dan y Brigadydd Waldegrave, a dilynai brigâd Kingsley y tu ôl, gyda gwarchodlu traed Hanofer ar yr ystlysau.[[cite:b3k-mind-cary,b3k-mind-bm,b3k-mind-bb]]",
        "## I guriad y drwm",
        "Yn eu hwynebu, yng nghanol llinell Ffrainc, safai trigain a thri sgwadron o farchoglu a deunaw arall wrth gefn, marchogion gorau Ffrainc. Anfonodd Ferdinand air y dylai’r gwŷr traed, pan ddeuai’r amser, fynd ymlaen â’r drymiau’n curo. Deallwyd y neges i olygu y dylent fynd ymlaen ar unwaith. Arhosodd y llinell am ychydig dan gysgod coedlan fechan; yna rholiodd y drymiau, a gorymdeithiodd y frigâd gyntaf allan mor gyflym nes gadael ei gynnau ei hun ar ôl.[[cite:b3k-mind-cary,b3k-mind-bb]]",
        "Cerddasant i groesdân tua thrigain o ynnau, a rwygai fylchau yn y rhengoedd, a daliasant ati ‘gyda manylder tawel adolygiad adeg heddwch’. Ymosododd un sgwadron ar ddeg o farchoglu Ffrainc arnynt. Arhosodd y llinell, dal ei thân nes bod y marchogion bron arni, a thanio un foli. Roedd y tir yn frith o wŷr a cheffylau, a chyfarfu’r ychydig farchogion a gyrhaeddodd y rheng flaen â’r bidog.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "Daeth ail ymosodiad, pedwar sgwadron ar ddeg o ail linell Ffrainc, a cheisiodd pedair brigâd o wŷr traed Ffrainc danio i’w hystlys. Am eiliad siglodd y llinell, yna cau ei rhengoedd, chwalu’r marchogion â foli arall a throi ar y gwŷr traed a’u gyrru’n ôl. Aeth trydydd ymosodiad, gan y Carabiniers a’r Gendarmerie, balchder byddin Ffrainc, yr un ffordd.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "## ‘Ni allai dim eu hatal’",
        "Ni ddaeth marchoglu Prydain ar y dde ymlaen i orffen y gwaith, a thrawodd bataliynau Sacsonaidd asgell dde gwŷr traed Prydain, ond chwalwyd hwy gan farchogion yr Almaen. Erbyn naw y bore gwelodd Contades fod y dydd ar ben, ac erbyn deg roedd byddin Ffrainc wedi gadael y maes, gan adael tri deg a thri o ynnau, deg lliw a saith baner.[[cite:b3k-mind-cary,b3k-mind-bm]]",
        "Ysgrifennodd hanes ymgyrchoedd Ferdinand ‘mor ddiysgog oedd y milwyr hynny … fel na allai dim eu hatal, a chwalwyd holl gorff marchoglu Ffrainc yn llwyr.’ Drannoeth rhoddodd Ferdinand ei ddiolch mwyaf i wŷr traed Prydain a dau fataliwn Gwarchodlu Hanofer, a datgan mai iddynt hwy, nesaf at Dduw, y dyledai ogoniant y dydd.[[cite:b3k-mind-bm,b3k-mind-cary]]",
        "## Y gost, a Diwrnod Minden",
        "Collodd y 23ain bedwar rhingyll ac un ar ddeg ar hugain o filwyr yn farw. Clwyfwyd yr Is-gyrnol Pole, naw swyddog arall, chwe rhingyll, tri drymiwr a 153 o filwyr, ac roedd deg ar goll.[[cite:b3k-mind-cary,b3k-mind-bm]] Cafodd y gatrawd yr hawl i ddwyn MINDEN ar ei lliw yn 1801.[[cite:b3k-mind-cary]]",
        "Bob blwyddyn mae’r chwe chatrawd a’r rhai a ddaeth ar eu holau yn cadw Diwrnod Minden, â gorymdeithiau a chiniawau a rhosod yn eu hetiau, er cof am y rhosod a gasglwyd ar yr ymdaith. A phob 1 Awst gadewir chwe rhosyn coch yng Nghonswliaeth Prydain yn Chicago, gyda cherdyn yn enwi chwe chatrawd Minden.[[cite:b3k-mind-bb]]",
    ],
)


# ---------------------------------------------------------------- Bunker Hill, 1775
_c("b3k-bunk-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 155–158 (1775)", CARY1_BY,
   "Boston was blockaded after Lexington; Gage planned to occupy the heights of the Charlestown peninsula across the River "
   "Charles; late on 16 June an American party crossed Charlestown Neck to Breed’s Hill, next to Bunker’s Hill, and by daylight "
   "had built a redoubt and a line of trenches to the Mystic; HMS Lively and the Copp’s Hill battery fired on them; about noon "
   "ten grenadier and ten light companies of the senior regiments, the 23rd among them, under General Howe, and two battalions "
   "under Pigot landed; the Provincials held their fire to about forty yards; Clinton crossed from Boston and rallied the "
   "troops, who drove the Americans, short of ammunition, from the works with the bayonet; of about 2,500 men nearly half were "
   "killed or wounded; the 23rd’s flank companies lost 2 sergeants, 1 drummer and 11 privates killed or died of wounds, Captain "
   "William Blakeney, Lieutenants Onslow Beckwith, Thomas Cochrane and John Lenthall, 2 sergeants, 1 drummer and 35 privates "
   "wounded; the American loss 450; Donkin’s Military Recollections (1777): the regiment passes in review preceded by a goat "
   "with gilded horns; every 1 March, the feast of their patron saint David, the officers entertain all their Welsh brethren, "
   "drink to the Prince of Wales, the band plays ‘The noble race of Shenkin’, and a drum-boy rides the goat thrice round the "
   "table; at Boston in 1775 the goat threw its rider and ran off to the barracks.",
   "Gwarchaewyd Boston wedi Lexington; bwriadai Gage feddiannu uchelfannau gorynys Charlestown dros afon Charles; yn hwyr ar 16 "
   "Mehefin croesodd mintai Americanaidd Charlestown Neck i Breed’s Hill, gerllaw Bunker’s Hill, ac erbyn y wawr roedd wedi codi "
   "redowt a llinell o ffosydd at afon Mystic; taniodd HMS Lively a batri Copp’s Hill arnynt; tua hanner dydd glaniodd deg cwmni "
   "o grenadwyr a deg o wŷr traed ysgafn o’r catrodau hynaf, y 23ain yn eu plith, dan y Cadfridog Howe, a dau fataliwn dan "
   "Pigot; daliodd y Taleithwyr eu tân hyd tua deugain llath; croesodd Clinton o Boston ac ailgynnull y milwyr, a yrrodd yr "
   "Americaniaid, a oedd yn brin o arfau tân, o’r gweithfeydd â’r bidog; o tua 2,500 o wŷr lladdwyd neu clwyfwyd bron eu hanner; "
   "collodd cwmnïau ystlys y 23ain 2 ringyll, 1 drymiwr ac 11 o filwyr yn farw, a chlwyfwyd y Capten William Blakeney, yr "
   "Is-gapteiniaid Onslow Beckwith, Thomas Cochrane a John Lenthall, 2 ringyll, 1 drymiwr a 35 o filwyr; colled America 450; "
   "Military Recollections Donkin (1777): mae’r gatrawd yn mynd heibio mewn adolygiad dan arweiniad gafr â chyrn euraid; bob 1 "
   "Mawrth, gŵyl eu nawddsant Dewi, mae’r swyddogion yn gwledda gyda’u holl frodyr o Gymry, yfed i Dywysog Cymru, a’r band yn "
   "canu ‘The noble race of Shenkin’, a bachgen drwm yn marchogaeth yr afr deirgwaith o gwmpas y bwrdd; yn Boston yn 1775 taflodd "
   "yr afr ei marchog a rhedeg i’r barics.",
   CARY1)
_c("b3k-bunk-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 83–87 (1775)", BM_BY,
   "Bunker’s Hill commands the whole of Boston; the Americans crossed Charlestown Neck after dark on 16 June and built their "
   "line ‘with such order and silence’ that by morning it was in many places cannon-proof; about noon on 17 June about 2,000 "
   "landed; the Americans ‘with the steadiness of veterans’ held their fire and the British ranks were mowed down and recoiled; "
   "rallied by their officers they forced their way over the entrenchments; casualties were about half those engaged, 226 killed "
   "and 828 wounded; the Royal Welsh Fusiliers fought under the eye of their colonel, Sir William Howe; the grenadier company "
   "went in with three officers and forty-six rank and file and came back with five effective (Journal of Captain Julian); "
   "the Americans gave their own loss as 146 killed and 304 wounded; Fenimore Cooper’s novel Lionel Lincoln says the Welsh "
   "Fusiliers ‘had hardly men enough left to saddle their goat’ and were distinguished alike for their courage and their losses; "
   "Abigail Adams wrote to John Adams on 25 June 1775: ‘But one officer of all the Welsh Fusiliers remains to tell his story’; "
   "Boston was evacuated in March 1776.",
   "Mae Bunker’s Hill yn rheoli Boston gyfan; croesodd yr Americaniaid Charlestown Neck wedi iddi nosi ar 16 Mehefin a chodi eu "
   "llinell ‘mor drefnus a distaw’ nes ei bod erbyn y bore mewn llawer man yn ddiogel rhag canon; tua hanner dydd ar 17 Mehefin "
   "glaniodd tua 2,000; daliodd yr Americaniaid ‘mor ddiysgog â hen filwyr’ eu tân a thorrwyd rhengoedd Prydain i lawr a’u gyrru’n "
   "ôl; wedi’u hailgynnull gan eu swyddogion gwthiasant dros y ffosydd; roedd y colledion tua hanner y rhai a ymladdodd, 226 yn "
   "farw ac 828 wedi’u clwyfo; ymladdodd y Ffiwsilwyr Brenhinol Cymreig dan lygad eu cyrnol, Syr William Howe; aeth y cwmni "
   "grenadwyr i mewn â thri swyddog a phedwar deg chwech o filwyr a dod yn ôl â phump abl (Dyddlyfr y Capten Julian); rhoddodd yr "
   "Americaniaid eu colled eu hunain fel 146 yn farw a 304 wedi’u clwyfo; dywed nofel Fenimore Cooper Lionel Lincoln mai prin "
   "‘ddigon o ddynion i gyfrwyo’u gafr’ oedd gan y Ffiwsilwyr Cymreig; ysgrifennodd Abigail Adams at John Adams ar 25 Mehefin "
   "1775: ‘Dim ond un swyddog o’r holl Ffiwsilwyr Cymreig sydd ar ôl i adrodd ei stori’; gadawyd Boston ym Mawrth 1776.",
   BM)
_c("b3k-bunk-museum", ("RWF Museum", "Amgueddfa’r RWF"), "17th June 1775: On this day in Royal Welch history (Battle of Bunker Hill)", MUS_BY,
   "The British were blockaded in Boston by militia who greatly outnumbered the garrison and held the peninsula from which "
   "guns on Bunker Hill commanded the harbour; a successful attack was made on the hill by troops including the flank companies "
   "of the 23rd; the Grenadier Company had only five unwounded out of 49 men.",
   "Roedd y Prydeinwyr dan warchae yn Boston gan filisia a oedd yn llawer mwy niferus na’r garsiwn ac yn dal yr orynys lle gallai "
   "gynnau ar Bunker Hill reoli’r harbwr; gwnaed ymosodiad llwyddiannus ar y bryn gan filwyr gan gynnwys cwmnïau ystlys y 23ain; "
   "dim ond pump heb eu clwyfo o 49 o wŷr oedd gan y Cwmni Grenadwyr.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2021/06/17th-june-1775-0n-this-day-in-royal.html")

LONG["bunkerhill1775"] = dict(
    people=[],
    refs=REFS,
    en=[
        "On 17 June 1775, at the very start of the American War of Independence, the grenadier and light companies of the Royal Welch Fusiliers fought in the Battle of Bunker Hill, climbing the slopes of Breed’s Hill, near Boston, to attack the colonial positions. Of the forty-nine men of the grenadier company, only five came back unhurt.[[cite:b3k-bunk-museum,b3k-bunk-bm]]",
        "## The hill above Boston",
        "After the first shots at Lexington, the British garrison of Boston was blockaded by the American militia, who far outnumbered it.[[cite:b3k-bunk-museum,b3k-bunk-cary]] Across the River Charles lay the peninsula of Charlestown, and from its heights guns could command the whole town and harbour. General Gage meant to occupy them, but the Americans heard of his plan and moved first.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "Late on the evening of 16 June a strong party crossed Charlestown Neck in silence and reached the top of Breed’s Hill, next to Bunker’s Hill and nearer Boston. They dug all night, and by daylight they had built a strong redoubt and a line of trenches running down to the Mystic river, in many places proof against cannon.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "## The attack",
        "The warship Lively opened fire, and the battery on Copp’s Hill in Boston joined it. About noon the grenadier and light companies of the ten senior regiments, the 23rd among them, landed on the peninsula under General William Howe, who was also the Fusiliers’ own colonel, with two battalions under General Pigot. More troops were sent for, and the force of some two thousand five hundred moved on, the light infantry against the trench line and the grenadiers against the redoubt.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "The Americans, wrote the regiment’s historian, held their ground ‘with the steadiness of veterans’. They kept their fire until the British were about forty yards away, and then poured it in. Whole ranks were cut down, and the line fell back in several places.[[cite:b3k-bunk-bm,b3k-bunk-cary]]",
        "The officers rallied the men, and General Clinton came across the water from Boston to help. They went up the hill again, and with the Americans now short of powder they forced their way over the trenches with the bayonet and took the hill. The victors were too few and too spent to follow.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "## The cost",
        "Nearly half of the British force was killed or wounded, 226 dead and 828 wounded, among them eighty-nine officers. The Americans gave their own losses as 146 killed and 304 wounded.[[cite:b3k-bunk-bm,b3k-bunk-cary]]",
        "The Fusiliers, fighting under the eye of their colonel, bore their full share. The grenadier company went in with three officers and forty-six men and came out with five fit for duty; all the rest were killed or wounded. In the two flank companies two sergeants, a drummer and eleven privates were killed or died of wounds, and Captain William Blakeney, Lieutenants Onslow Beckwith, Thomas Cochrane and John Lenthall, two sergeants, a drummer and thirty-five privates were wounded.[[cite:b3k-bunk-bm,b3k-bunk-cary]]",
        "Eight days later Abigail Adams wrote to her husband John, who would become the second President of the United States, that ‘but one officer of all the Welsh Fusiliers remains to tell his story’. The American novelist Fenimore Cooper later wrote that the regiment had ‘hardly men enough left to saddle their goat’, and that it was known alike for its courage and its losses.[[cite:b3k-bunk-bm]]",
        "## St David’s Day in Boston",
        "That goat was already part of the regiment. An officer’s book of 1777 tells how the Royal Welch Fusiliers passed in review behind a goat with gilded horns and garlands of flowers. Every 1 March, the feast of their patron saint David, the officers gave a splendid dinner to all their Welsh brethren. They drank first to the Prince of Wales, the band played ‘The noble race of Shenkin’, and a drum-boy in fine dress rode the goat three times round the table.[[cite:b3k-bunk-cary]]",
        "In Boston in 1775 the goat leapt so high that it threw its rider onto the table, bounded over the officers’ heads and ran back to the barracks in all its trappings, to the great joy of the garrison and the town.[[cite:b3k-bunk-cary]] The regiment held Boston through the long blockade until the garrison sailed away in March 1776.[[cite:b3k-bunk-bm]]",
    ],
    cy=[
        "Ar 17 Mehefin 1775, yn nyddiau cynnar Rhyfel Annibyniaeth America, cymerodd cwmnïau grenadwyr a gwŷr traed ysgafn y Ffiwsilwyr Brenhinol Cymreig ran ym Mrwydr Bunker Hill. Ymosodasant ar safleoedd milwyr y trefedigaethau ar Breed’s Hill, ger Boston. O naw a deugain o wŷr y cwmni grenadwyr, dim ond pump a ddaeth yn ôl heb eu niweidio.[[cite:b3k-bunk-museum,b3k-bunk-bm]]",
        "## Y bryn uwchben Boston",
        "Wedi’r ergydion cyntaf yn Lexington, gwarchaewyd garsiwn Prydain yn Boston gan filisia America, a oedd yn llawer mwy niferus.[[cite:b3k-bunk-museum,b3k-bunk-cary]] Dros afon Charles gorweddai gorynys Charlestown, ac o’i huchelfannau gallai gynnau reoli’r dref a’r harbwr i gyd. Bwriadai’r Cadfridog Gage eu meddiannu, ond clywodd yr Americaniaid am ei gynllun a symud gyntaf.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "Yn hwyr noswaith 16 Mehefin croesodd mintai gref Charlestown Neck yn ddistaw a chyrraedd copa Breed’s Hill, gerllaw Bunker’s Hill ac yn nes at Boston. Buont yn cloddio drwy’r nos, ac erbyn y wawr roeddynt wedi codi redowt cadarn a llinell o ffosydd yn rhedeg i lawr at afon Mystic, mewn llawer man yn ddiogel rhag canon.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "## Yr ymosodiad",
        "Agorodd y llong ryfel Lively dân, ac ymunodd y batri ar Copp’s Hill yn Boston. Tua hanner dydd glaniodd cwmnïau grenadwyr a gwŷr traed ysgafn y deg catrawd hynaf, y 23ain yn eu plith, ar yr orynys dan y Cadfridog William Howe, a oedd hefyd yn gyrnol y Ffiwsilwyr eu hunain, gyda dau fataliwn dan y Cadfridog Pigot. Galwyd am ragor o filwyr, ac aeth y llu o ryw ddwy fil a hanner ymlaen, y gwŷr traed ysgafn yn erbyn y llinell ffosydd a’r grenadwyr yn erbyn y redowt.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "Daliodd yr Americaniaid eu tir, ysgrifennodd hanesydd y gatrawd, ‘mor ddiysgog â hen filwyr’. Cadwasant eu tân nes bod y Prydeinwyr tua deugain llath i ffwrdd, ac yna ei dywallt arnynt. Torrwyd rhengoedd cyfain i lawr, a chiliodd y llinell mewn sawl man.[[cite:b3k-bunk-bm,b3k-bunk-cary]]",
        "Ailgynullodd y swyddogion y dynion, a daeth y Cadfridog Clinton dros y dŵr o Boston i helpu. Aethant i fyny’r bryn eto, a chan fod yr Americaniaid bellach yn brin o bowdr gwthiasant dros y ffosydd â’r bidog a chipio’r bryn. Roedd y buddugwyr yn rhy ychydig ac yn rhy flinedig i’w dilyn.[[cite:b3k-bunk-cary,b3k-bunk-bm]]",
        "## Y gost",
        "Lladdwyd neu clwyfwyd bron hanner y llu Prydeinig, 226 yn farw ac 828 wedi’u clwyfo, a naw deg namyn un o swyddogion yn eu plith. Rhoddodd yr Americaniaid eu colledion eu hunain fel 146 yn farw a 304 wedi’u clwyfo.[[cite:b3k-bunk-bm,b3k-bunk-cary]]",
        "Dygodd y Ffiwsilwyr, a ymladdai dan lygad eu cyrnol, eu cyfran lawn. Aeth y cwmni grenadwyr i mewn â thri swyddog a phedwar deg chwech o wŷr a dod allan â phump yn abl i wasanaethu; lladdwyd neu clwyfwyd y lleill i gyd. Yn y ddau gwmni ystlys lladdwyd neu bu farw o’u clwyfau ddau ringyll, drymiwr ac un ar ddeg o filwyr, a chlwyfwyd y Capten William Blakeney, yr Is-gapteiniaid Onslow Beckwith, Thomas Cochrane a John Lenthall, dau ringyll, drymiwr a thri deg pump o filwyr.[[cite:b3k-bunk-bm,b3k-bunk-cary]]",
        "Wyth niwrnod yn ddiweddarach ysgrifennodd Abigail Adams at ei gŵr John, a ddeuai’n ail Arlywydd yr Unol Daleithiau, mai ‘dim ond un swyddog o’r holl Ffiwsilwyr Cymreig sydd ar ôl i adrodd ei stori’. Ysgrifennodd y nofelydd Americanaidd Fenimore Cooper wedyn mai prin ‘ddigon o ddynion i gyfrwyo’u gafr’ oedd gan y gatrawd ar ôl, a’i bod yn adnabyddus am ei dewrder ac am ei cholledion fel ei gilydd.[[cite:b3k-bunk-bm]]",
        "## Gŵyl Dewi yn Boston",
        "Roedd yr afr honno eisoes yn rhan o’r gatrawd. Mae llyfr swyddog o 1777 yn adrodd sut yr âi’r Ffiwsilwyr Brenhinol Cymreig heibio mewn adolygiad y tu ôl i afr â chyrn euraid a thorchau o flodau. Bob 1 Mawrth, gŵyl eu nawddsant Dewi, rhoddai’r swyddogion wledd ysblennydd i’w holl frodyr o Gymry. Yfent yn gyntaf i Dywysog Cymru, canai’r band ‘The noble race of Shenkin’, a marchogai bachgen drwm mewn gwisg gain yr afr deirgwaith o gwmpas y bwrdd.[[cite:b3k-bunk-cary]]",
        "Yn Boston yn 1775 neidiodd yr afr mor uchel nes taflu ei marchog ar y bwrdd, llamu dros bennau’r swyddogion a rhedeg yn ôl i’r barics yn ei holl addurniadau, er mawr lawenydd i’r garsiwn a’r dref.[[cite:b3k-bunk-cary]] Daliodd y gatrawd Boston drwy’r gwarchae hir nes i’r garsiwn hwylio ymaith ym Mawrth 1776.[[cite:b3k-bunk-bm]]",
    ],
)


# ---------------------------------------------------------------- Corunna, 1809
_c("b3k-cor-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 219–231 (1808–9, 2nd battalion)", CARY1_BY,
   "The 2nd battalion of the 23rd embarked at Cork under Lt-Col W. E. Wyatt in September 1808 with 3 field officers, 10 "
   "captains, 20 subalterns, 4 staff, 40 sergeants, 19 drummers and 575 privates, with soldiers’ wives and children aboard; "
   "under Sir David Baird it was in Craufurd’s brigade with the 2/14th, 2/43rd and 2/95th; it reached Corunna on 13 October "
   "and marched for Astorga, Craufurd’s brigade always leading; Moore’s raid towards Sahagun; the 2/23rd went into Beresford’s "
   "brigade of Mackenzie Fraser’s 3rd Division; Napier: ‘a more robust set of men never took the field’; Napoleon advanced with "
   "80,000 against barely 26,000; the retreat began on 24 December through mountains covered in snow; Napoleon reached Astorga "
   "on 1 January and left the pursuit to Soult and Ney; a lost order cost Fraser’s division two days’ rest at Lugo; the night "
   "march of 8–9 January in a terrific storm, the men lying on a bleak heath, many perishing; Corunna reached on the 11th; "
   "about 15,000 faced Soult’s 16,000 on 16 January; Fraser’s division held the heights of Santa Margarita guarding the road; "
   "Moore struck by a round shot and died in the night, buried on a bastion of the citadel; the brigades of Hill and Beresford "
   "covered the embarkation and the 2/23rd was the last battalion to leave; letter of Miss Fletcher of Nerquis Hall, Flintshire "
   "(1889): Captain Thomas Lloyd Fletcher commanded the rear-guard, he and his corporal were the last to leave and locked the "
   "gates, thrusting in a bayonet to turn the key; the keys, inscribed ‘Postigo de Puerta de Abajo’, weigh 12¾ lb; CORUNNA "
   "granted in February 1835; at Horsham in May 1809, of 788 NCOs and men, 12 sergeants, 17 corporals, 11 drummers and 398 men "
   "were Welsh, and the Earl of Dalhousie found it ‘a very good steady battalion’; 150 of its men were prisoners of war in Spain; "
   "Lieutenant Samuel Thorp’s letter from Astorga, 27 November 1808.",
   "Hwyliodd 2il fataliwn y 23ain o Cork dan yr Is-gyrnol W. E. Wyatt ym Medi 1808 gyda 3 uwch-swyddog, 10 capten, 20 is-swyddog, "
   "4 staff, 40 rhingyll, 19 drymiwr a 575 o filwyr, a gwragedd a phlant y milwyr ar fwrdd y llongau; dan Syr David Baird roedd "
   "ym mrigâd Craufurd gyda’r 2/14eg, 2/43ain a’r 2/95ain; cyrhaeddodd Corunna ar 13 Hydref a gorymdeithio am Astorga, a brigâd "
   "Craufurd ar y blaen bob amser; cyrch Moore tua Sahagún; aeth y 2/23ain i frigâd Beresford yn 3edd Adran Mackenzie Fraser; "
   "Napier: ‘ni aeth criw cryfach o ddynion erioed i’r maes’; daeth Napoleon ymlaen â 80,000 yn erbyn prin 26,000; dechreuodd yr "
   "encil ar 24 Rhagfyr drwy fynyddoedd dan eira; cyrhaeddodd Napoleon Astorga ar 1 Ionawr a gadael yr ymlid i Soult a Ney; "
   "costiodd gorchymyn coll ddeuddydd o orffwys i adran Fraser yn Lugo; ymdaith nos 8–9 Ionawr mewn storm enbyd, y dynion yn "
   "gorwedd ar rostir llwm, llawer yn trengi; cyrraedd Corunna ar yr 11eg; tua 15,000 yn wynebu 16,000 Soult ar 16 Ionawr; "
   "daliai adran Fraser uchelfannau Santa Margarita yn gwarchod y ffordd; trawyd Moore gan belen a bu farw yn y nos, a’i gladdu "
   "ar fastiwn y gaer; cuddiodd brigadau Hill a Beresford yr ymfyrddio a’r 2/23ain oedd y bataliwn olaf i adael; llythyr Miss "
   "Fletcher o Neuadd Nercwys, Sir y Fflint (1889): y Capten Thomas Lloyd Fletcher oedd yn arwain y gwarchodlu cefn, ef a’i "
   "gorporal oedd yr olaf i adael a chloi’r pyrth, gan wthio bidog i droi’r allwedd; mae’r allweddi, a’r arysgrif ‘Postigo de "
   "Puerta de Abajo’ arnynt, yn pwyso 12¾ pwys; caniatawyd CORUNNA yn Chwefror 1835; yn Horsham ym Mai 1809, o 788 o ringylliaid "
   "a gwŷr, roedd 12 rhingyll, 17 corporal, 11 drymiwr a 398 o wŷr yn Gymry, a chafodd Iarll Dalhousie hi’n ‘fataliwn da a "
   "chyson’; roedd 150 o’i gwŷr yn garcharorion rhyfel yn Sbaen; llythyr yr Is-gapten Samuel Thorp o Astorga, 27 Tachwedd 1808.",
   CARY1)
_c("b3k-cor-keys", ("RWF Museum, Keys of Corunna", "Amgueddfa’r RWF, Allweddi Corunna"),
   "Keys of Corunna (from the Regimental Journal, July 1924)", MUS_BY,
   "Stanley Davies saw the keys at the home of the late Miss Lloyd Fletcher, Gwernhaylod, Overton, Flintshire, in a glass case "
   "in the hall; the bow of one key was badly twisted where the corporal had put his bayonet through to lever it over; Captain "
   "Thomas Lloyd Fletcher of the Royal Welch used them; the march from Salamanca to Corunna was over 200 miles through the "
   "mountains and snows; the 95th were the last to march into Corunna but the Royal Welch were the last regiment to leave the "
   "town; the last survivor of Corunna, Thomas Palmer of the Royal Welch Fusiliers, died aged 100 and was buried at "
   "Weston-super-Mare in April 1889; the keys came to the Regimental Museum and are one of its most important objects.",
   "Gwelodd Stanley Davies yr allweddi yng nghartref y ddiweddar Miss Lloyd Fletcher, Gwernhaylod, Owrtyn, Sir y Fflint, mewn cas "
   "gwydr yn y neuadd; roedd dolen un allwedd wedi’i throi’n ddrwg lle gwthiodd y corporal ei fidog drwyddi i’w throi; y Capten "
   "Thomas Lloyd Fletcher o’r Ffiwsilwyr Cymreig a’u defnyddiodd; roedd yr ymdaith o Salamanca i Corunna dros 200 milltir drwy’r "
   "mynyddoedd a’r eira; y 95ain oedd yr olaf i orymdeithio i Corunna ond y Ffiwsilwyr Cymreig oedd y gatrawd olaf i adael y "
   "dref; bu farw’r olaf a oroesodd Corunna, Thomas Palmer o’r Ffiwsilwyr Brenhinol Cymreig, yn 100 oed a’i gladdu yn "
   "Weston-super-Mare yn Ebrill 1889; daeth yr allweddi i Amgueddfa’r Gatrawd ac maent ymhlith ei thrysorau pwysicaf.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2016/07/keys-of-corunna.html")
_c("b3k-cor-museum", ("RWF Museum", "Amgueddfa’r RWF"), "29th November 1808: 2nd Battalion begins retreat to Coruña, Spain", MUS_BY,
   "The 2nd battalion was part of Sir John Moore’s army; in December 1808 Moore learnt that Napoleon with the Grande Armée had "
   "arrived in Spain and retreated to Corunna over snow-covered mountains; a desperate business which greatly taxed the army’s "
   "discipline; it is a tribute to 2 RWF that they lost only 78 men in the retreat and the battle.",
   "Roedd yr 2il fataliwn yn rhan o fyddin Syr John Moore; yn Rhagfyr 1808 clywodd Moore fod Napoleon a’r Grande Armée wedi "
   "cyrraedd Sbaen ac enciliodd i Corunna dros fynyddoedd dan eira; gwaith enbyd a drethodd ddisgyblaeth y fyddin i’r eithaf; mae’n "
   "glod i 2 RWF na chollasant ond 78 o wŷr yn yr encil a’r frwydr.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2021/11/29th-november-1808-on-this-day-in-royal.html")

LONG["corunna1809"] = dict(
    people=[],
    refs=REFS,
    en=[
        "In the winter of 1808–9 the 2nd battalion of the Royal Welch Fusiliers marched with Sir John Moore’s army across the snow-covered mountains of northern Spain to the port of Corunna, fought there on 16 January 1809, and was the last battalion to leave. Its captain locked the town gates behind him and carried the keys home to Flintshire.[[cite:b3k-cor-cary,b3k-cor-keys]]",
        "## Into Spain",
        "The battalion sailed from Cork in September 1808 under Lieutenant Colonel Wyatt, some 670 strong, with soldiers’ wives and children aboard the transports. It landed at Corunna with Sir David Baird’s force and marched inland for Astorga in General Craufurd’s brigade, which always led the way.[[cite:b3k-cor-cary]]",
        "One of its young officers, Lieutenant Samuel Thorp of the light company, wrote home from Astorga on 27 November. He was billeted with a hard-working tailor and his large family, who were ‘remarkably attentive’; he could now ask for anything he needed in Spanish; and he had bought a pony for his baggage, though most of the officers’ ponies had died of fatigue.[[cite:b3k-cor-cary]]",
        "Moore joined Baird and struck towards Sahagún against Marshal Soult, and the 2nd battalion was placed in Colonel Beresford’s brigade of General Mackenzie Fraser’s division. ‘A more robust set of men never took the field,’ the historian Napier wrote of Moore’s army at that time.[[cite:b3k-cor-cary]]",
        "## The retreat",
        "Then Moore learned that Napoleon himself was coming against him with some 80,000 men, against barely 26,000. On 24 December the army turned and began its retreat through mountains deep in snow.[[cite:b3k-cor-cary,b3k-cor-museum]] Napoleon reached Astorga on 1 January, barely a day behind, then left the pursuit to Soult and Ney.[[cite:b3k-cor-cary]]",
        "Through a lost order, Fraser’s division marched a day beyond Lugo and had to march back, losing two days’ badly needed rest. On the night of 8 January the retreat went on in a terrible storm; by morning the men lay scattered over a bleak heath with nothing to shelter them, and many died. Corunna was reached on the night of the 11th.[[cite:b3k-cor-cary]] It was a desperate march, the regiment’s museum says, and it is a tribute to the 2nd battalion that it lost only seventy-eight men in the retreat and the battle together.[[cite:b3k-cor-museum]]",
        "## The battle",
        "About 15,000 of Moore’s men took up a ridge two miles from the town, and Soult came on with over 16,000. Fraser’s division, with the Fusiliers, held the heights of Santa Margarita to guard the main road into Corunna. At two in the afternoon on 16 January the French attacked; they were driven back on every side, and by six their guns had fallen silent.[[cite:b3k-cor-cary]]",
        "But Moore was struck by a round shot and died that night, to the grief of the whole army. He was buried at eight the next morning on a bastion of the citadel.[[cite:b3k-cor-cary]]",
        "## The keys of Corunna",
        "The embarkation went on through the night. The brigades of Hill and Beresford covered it, under fire from a French battery above the harbour, and the 2nd battalion of the 23rd was the last battalion to leave Spanish soil.[[cite:b3k-cor-cary,b3k-cor-keys]]",
        "The rear-guard was commanded by Captain Thomas Lloyd Fletcher. He and his corporal were the last to leave the town, and as they passed through the gate the captain turned and locked it. The key would not turn, so they thrust a bayonet through its bow and forced it round between them. Fletcher brought the keys home. They hang on a ring with a steel plate marked ‘Postigo de Puerta de Abajo’, the postern of the lower gate, and one key still shows the wrench of the bayonet.[[cite:b3k-cor-cary,b3k-cor-keys]]",
        "The keys were kept by his family at Nerquis Hall in Flintshire and later at Gwernhaylod near Overton, and they are now among the most treasured things in the regiment’s museum.[[cite:b3k-cor-cary,b3k-cor-keys]] When the battalion was reviewed at Horsham that May, 438 of its 788 soldiers were Welsh: twelve sergeants, seventeen corporals, eleven drummers and 398 men. CORUNNA was added to its colour in 1835.[[cite:b3k-cor-cary]] The last survivor of the battle, Thomas Palmer of the Royal Welch Fusiliers, died aged a hundred in 1889.[[cite:b3k-cor-keys]]",
    ],
    cy=[
        "Yng ngaeaf 1808–9 gorymdeithiodd 2il fataliwn y Ffiwsilwyr Brenhinol Cymreig gyda byddin Syr John Moore dros fynyddoedd eiraog gogledd Sbaen i borthladd Corunna, ymladd yno ar 16 Ionawr 1809, a hwn oedd y bataliwn olaf i adael. Caeodd ei gapten byrth y dref dan glo ar ei ôl ac aeth â’r allweddi adref i Sir y Fflint.[[cite:b3k-cor-cary,b3k-cor-keys]]",
        "## I mewn i Sbaen",
        "Hwyliodd y bataliwn o Cork ym Medi 1808 dan yr Is-gyrnol Wyatt, tua 670 o wŷr, a gwragedd a phlant y milwyr ar fwrdd y llongau. Glaniodd yn Corunna gyda llu Syr David Baird a gorymdeithio i’r tir am Astorga ym mrigâd y Cadfridog Craufurd, a arweiniai’r ffordd bob amser.[[cite:b3k-cor-cary]]",
        "Ysgrifennodd un o’i swyddogion ifanc, yr Is-gapten Samuel Thorp o’r cwmni ysgafn, adref o Astorga ar 27 Tachwedd. Roedd yn lletya gyda theiliwr diwyd a’i deulu mawr, a oedd ‘yn hynod o ofalus’ ohono; gallai bellach ofyn am unrhyw beth yr oedd ei angen yn Sbaeneg; ac roedd wedi prynu merlen i gario’i baciau, er bod y rhan fwyaf o ferlod y swyddogion wedi marw o flinder.[[cite:b3k-cor-cary]]",
        "Ymunodd Moore â Baird a tharo tua Sahagún yn erbyn y Marsial Soult, a rhoddwyd yr 2il fataliwn ym mrigâd y Cyrnol Beresford yn adran y Cadfridog Mackenzie Fraser. ‘Ni aeth criw cryfach o ddynion erioed i’r maes,’ ysgrifennodd yr hanesydd Napier am fyddin Moore bryd hynny.[[cite:b3k-cor-cary]]",
        "## Yr encil",
        "Yna clywodd Moore fod Napoleon ei hun yn dod yn ei erbyn gyda thua 80,000 o wŷr, yn erbyn prin 26,000. Ar 24 Rhagfyr trodd y fyddin a dechrau ei henciliad drwy fynyddoedd dan eira trwchus.[[cite:b3k-cor-cary,b3k-cor-museum]] Cyrhaeddodd Napoleon Astorga ar 1 Ionawr, prin ddiwrnod ar eu hôl, ac yna gadael yr ymlid i Soult a Ney.[[cite:b3k-cor-cary]]",
        "Oherwydd gorchymyn a gollwyd, gorymdeithiodd adran Fraser ddiwrnod y tu hwnt i Lugo a gorfod troi’n ôl, gan golli deuddydd o orffwys yr oedd mawr ei angen. Noson 8 Ionawr aeth yr encil ymlaen mewn storm enbyd; erbyn y bore gorweddai’r dynion ar wasgar ar rostir llwm heb ddim i’w cysgodi, a bu farw llawer. Cyrhaeddwyd Corunna noson yr 11eg.[[cite:b3k-cor-cary]] Roedd yn ymdaith enbyd, medd amgueddfa’r gatrawd, ac mae’n glod i’r 2il fataliwn na chollodd ond saith deg ac wyth o wŷr yn yr encil a’r frwydr gyda’i gilydd.[[cite:b3k-cor-museum]]",
        "## Y frwydr",
        "Safodd tua 15,000 o wŷr Moore ar grib ddwy filltir o’r dref, a daeth Soult ymlaen gyda dros 16,000. Daliai adran Fraser, gyda’r Ffiwsilwyr, uchelfannau Santa Margarita i warchod y brif ffordd i Corunna. Am ddau o’r gloch y prynhawn ar 16 Ionawr ymosododd y Ffrancod; gyrrwyd hwy’n ôl ar bob ochr, ac erbyn chwech roedd eu gynnau’n dawel.[[cite:b3k-cor-cary]]",
        "Ond trawyd Moore gan belen ganon a bu farw’r noson honno, er galar i’r fyddin gyfan. Claddwyd ef am wyth fore trannoeth ar fastiwn y gaer.[[cite:b3k-cor-cary]]",
        "## Allweddi Corunna",
        "Aeth yr ymfyrddio ymlaen drwy’r nos. Brigadau Hill a Beresford a’i cysgododd, dan dân batri Ffrengig uwchben yr harbwr, a 2il fataliwn y 23ain oedd y bataliwn olaf i adael tir Sbaen.[[cite:b3k-cor-cary,b3k-cor-keys]]",
        "Y Capten Thomas Lloyd Fletcher oedd yn arwain y gwarchodlu cefn. Ef a’i gorporal oedd yr olaf i adael y dref, ac wrth fynd drwy’r porth trodd y capten a’i gloi. Ni throai’r allwedd, felly gwthiasant fidog drwy ei dolen a’i gorfodi rownd rhyngddynt. Daeth Fletcher â’r allweddi adref. Maent yn hongian ar fodrwy gyda phlât dur a’r geiriau ‘Postigo de Puerta de Abajo’ arno, sef dirgel-ddrws y porth isaf, ac mae un allwedd yn dal i ddangos tro’r bidog.[[cite:b3k-cor-cary,b3k-cor-keys]]",
        "Cadwyd yr allweddi gan ei deulu yn Neuadd Nercwys yn Sir y Fflint ac wedyn yng Ngwernhaylod ger Owrtyn, ac maent bellach ymhlith trysorau pennaf amgueddfa’r gatrawd.[[cite:b3k-cor-cary,b3k-cor-keys]] Pan adolygwyd y bataliwn yn Horsham y mis Mai hwnnw, roedd 438 o’i 788 o filwyr yn Gymry: deuddeg rhingyll, dau ar bymtheg o gorporaliaid, un ar ddeg o ddrymwyr a 398 o wŷr. Ychwanegwyd CORUNNA at ei lliw yn 1835.[[cite:b3k-cor-cary]] Bu farw’r olaf a oroesodd y frwydr, Thomas Palmer o’r Ffiwsilwyr Brenhinol Cymreig, yn gant oed yn 1889.[[cite:b3k-cor-keys]]",
    ],
)


# ---------------------------------------------------------------- Albuera, 1811
_c("b3k-alb-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 239–243 (1811)", CARY1_BY,
   "Beresford gave up the siege of Badajoz when Soult came to relieve it; the 4th Division covered the removal of the stores "
   "so well that not one article was lost; the army took post on the heights north of the Albuera river on 15 May; the 4th "
   "Division arrived about 7.30 a.m. on the 16th; Soult’s main attack drove the Spaniards from the high ground on the right; "
   "Stewart’s brigades were struck by Polish lancers in a thick mist and six guns were taken; Hoghton’s brigade was swept by "
   "grape; the day was redeemed by the 4th Division, the Fusilier brigade of the 1st and 2nd battalions of the 7th and the "
   "1st battalion of the 23rd under Sir W. Myers, led by Major-General Lowry Cole; Napier’s account quoted in full: Myers "
   "killed, Cole and the three colonels Ellis, Blakeney and Hawkshawe wounded, ‘the Fusilier battalions, struck by the iron "
   "tempest, reeled and staggered like sinking ships’, then ‘Nothing could stop that astonishing infantry’, and ‘fifteen "
   "hundred unwounded men, the remnant of six thousand unconquerable British soldiers, stood triumphant on the fatal hill’; five "
   "of the six captured guns recovered by the Fusilier brigade; the 23rd lost Captain Montagu, Lieutenant Hall, 1 sergeant and "
   "73 rank and file killed, Lt-Col Ellis and 12 officers, 12 sergeants, 1 drummer and 232 rank and file wounded, 6 missing; "
   "Captain Macdonald and Lieutenant Castle died of wounds; Captain Stainforth’s company ended the day commanded by Corporal "
   "Thomas Robinson; ALBUHERA granted 30 October 1816; Sergeant David Scott of the 1/23rd made an ensign for the brigade’s "
   "conduct; Beresford wrote that the brigade ‘in the noblest sense of the word … rivalled the best’.",
   "Rhoddodd Beresford y gorau i warchae Badajoz pan ddaeth Soult i’w achub; cysgododd y 4edd Adran symud y storfeydd mor dda na "
   "chollwyd yr un peth; safodd y fyddin ar yr uchelfannau i’r gogledd o afon Albuera ar 15 Mai; cyrhaeddodd y 4edd Adran tua "
   "7.30 y bore ar yr 16eg; gyrrodd prif ymosodiad Soult y Sbaenwyr o’r tir uchel ar y dde; trawyd brigadau Stewart gan "
   "waywffonwyr Pwylaidd mewn niwl trwchus a chipiwyd chwe gwn; ysgubwyd brigâd Hoghton gan rawnshot; achubwyd y dydd gan y 4edd "
   "Adran, brigâd y Ffiwsilwyr o fataliynau 1af ac 2il y 7fed ac 1af y 23ain dan Syr W. Myers, dan arweiniad yr Uwchfrigadydd "
   "Lowry Cole; dyfynnir hanes Napier yn llawn: lladdwyd Myers, clwyfwyd Cole a’r tri chyrnol Ellis, Blakeney a Hawkshawe, "
   "‘siglodd a gwegiodd bataliynau’r Ffiwsilwyr fel llongau’n suddo’, yna ‘Ni allai dim atal y milwyr traed rhyfeddol hynny’, a "
   "‘safodd pymtheg cant o wŷr heb eu clwyfo, gweddill chwe mil o filwyr Prydeinig na ellid eu trechu, yn fuddugol ar y bryn "
   "angheuol’; adenillodd brigâd y Ffiwsilwyr bump o’r chwe gwn; collodd y 23ain y Capten Montagu, yr Is-gapten Hall, 1 rhingyll "
   "a 73 o filwyr yn farw, clwyfwyd yr Is-gyrnol Ellis a 12 swyddog, 12 rhingyll, 1 drymiwr a 232 o filwyr, a 6 ar goll; bu "
   "farw’r Capten Macdonald a’r Is-gapten Castle o’u clwyfau; gorffennodd cwmni’r Capten Stainforth y dydd dan orchymyn y "
   "Corporal Thomas Robinson; caniatawyd ALBUHERA ar 30 Hydref 1816; gwnaed y Rhingyll David Scott o’r 1/23ain yn ensign am "
   "ymddygiad y frigâd; ysgrifennodd Beresford i’r frigâd ‘yn ystyr urddasaf y gair … gydradd â’r goreuon’.",
   CARY1)
_c("b3k-alb-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 124–126 (1811)", BM_BY,
   "The 4th Division joined only about half an hour before the action and formed the second line with a Portuguese brigade; "
   "Soult crossed the river above the position, drove the Spaniards from the heights on the right and formed his line to rake "
   "the allies; a heavy storm of rain and the smoke of the guns hid the field and the Polish lancers broke two regiments; "
   "Hoghton’s brigade fought on with the greatest gallantry, a deep gully in front keeping them from the bayonet; then Cole in "
   "person led the Fusilier brigade up the heights.",
   "Ymunodd y 4edd Adran ddim ond tua hanner awr cyn y frwydr a ffurfio’r ail linell gyda brigâd o Bortiwgeaid; croesodd Soult "
   "yr afon uwchlaw’r safle, gyrru’r Sbaenwyr o’r uchelfannau ar y dde a gosod ei linell i ysgubo’r cynghreiriaid; cuddiodd "
   "storm drom o law a mwg y gynnau’r maes a thorrodd y gwaywffonwyr Pwylaidd ddwy gatrawd; ymladdodd brigâd Hoghton ymlaen yn "
   "ddewr dros ben, a cheunant dwfn o’u blaen yn eu rhwystro rhag defnyddio’r bidog; yna arweiniodd Cole ei hun frigâd y "
   "Ffiwsilwyr i fyny’r llethrau.",
   BM)
_c("b3k-alb-bb", ("British Battles", "British Battles"), "Battle of Albuera", BB_BY,
   "Myers’s Fusilier brigade, the 1st and 2nd battalions of the 7th Royal Fusiliers and the 1/23rd Royal Welch Fusiliers, was "
   "on the left of Cole’s line; with the Lusitanian Legion, 2,600 men, it advanced on Werlé’s brigade of 5,600 in three "
   "columns; each of Myers’s battalions bore down on one of Werlé’s columns and opened fire at forty paces; the fire lasted half "
   "an hour before Werlé’s division broke and fled; the British suffered 4,200 casualties out of 6,000; the 23rd lost 13 officers "
   "and 319 soldiers killed or wounded and 6 missing.",
   "Roedd brigâd Ffiwsilwyr Myers, bataliynau 1af ac 2il y 7fed Ffiwsilwyr Brenhinol a’r 1/23ain Ffiwsilwyr Brenhinol Cymreig, "
   "ar chwith llinell Cole; gyda’r Lleng Lwsitanaidd, 2,600 o wŷr, aeth ymlaen yn erbyn brigâd Werlé o 5,600 mewn tair colofn; "
   "anelodd pob un o fataliynau Myers at un o golofnau Werlé ac agor tân ar ddeugain cam; parhaodd y tân hanner awr cyn i adran "
   "Werlé dorri a ffoi; dioddefodd y Prydeinwyr 4,200 o golledion allan o 6,000; collodd y 23ain 13 swyddog a 319 o filwyr yn "
   "farw neu wedi’u clwyfo a 6 ar goll.",
   "https://www.britishbattles.com/peninsular-war/battle-of-albuera")
_c("b3k-alb-museum", ("RWF Museum", "Amgueddfa’r RWF"), "16th May 1811: On this day in RWF history (Battle of Albuera)", MUS_BY,
   "One of the hardest ever infantry battles; the three battalions of the Fusilier Brigade attacked nine French ones; the "
   "attack decided the battle; the 23rd suffered 340 casualties and ALBUHERA became a battle honour; the battle is also called "
   "‘Bloody Albuera’; 23rd buttons have been found on the battlefield.",
   "Un o’r brwydrau caletaf erioed i filwyr traed; ymosododd tri bataliwn Brigâd y Ffiwsilwyr ar naw o rai Ffrainc; penderfynodd "
   "yr ymosodiad y frwydr; dioddefodd y 23ain 340 o golledion a daeth ALBUHERA yn anrhydedd brwydr; gelwir y frwydr hefyd yn "
   "‘Albuera Waedlyd’; cafwyd botymau’r 23ain ar faes y gad.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2015/05/16th-may-1811-on-this-day-in-rwf-history.html")

LONG["albuera1811"] = dict(
    people=[],
    refs=REFS,
    en=[
        "Albuera, fought in Spain on 16 May 1811, was one of the hardest infantry battles ever fought, and it is remembered as ‘Bloody Albuera’. At its turning point the three battalions of the Fusilier brigade, one of them the 1st battalion of the Royal Welch Fusiliers, attacked nine French battalions and decided the day.[[cite:b3k-alb-museum]]",
        "## The hill on the right",
        "Marshal Beresford had been besieging Badajoz when Marshal Soult marched up from Seville to relieve it. Beresford gave up the siege, and the 4th Division, with the Fusiliers, stayed behind to cover the removal of the stores to Elvas; it did the work so well that not a single article fell into French hands.[[cite:b3k-alb-cary,b3k-alb-bm]]",
        "On 15 May the army took up a position on the heights above the river Albuera. The 4th Division marched in at about half past seven on the morning of the battle, only half an hour before it began.[[cite:b3k-alb-cary,b3k-alb-bm]]",
        "Soult’s main blow fell on the right. He crossed the river above the allied line, drove the Spanish troops from the high ground there, and formed his line to rake the rest of the army. In a heavy storm of rain and the smoke of the guns, Polish lancers caught the first British brigade sent to retake the hill as it was deploying, broke two regiments and took six guns. Hoghton’s brigade came up next and fought on with the greatest gallantry under grape-shot at half range, until four-fifths of it had fallen.[[cite:b3k-alb-cary,b3k-alb-bm,b3k-alb-bb]]",
        "## The Fusilier brigade",
        "Then the 4th Division was ordered forward. General Lowry Cole led the Fusilier brigade up the heights in person: the two battalions of the 7th Royal Fusiliers and the 1st battalion of the 23rd, under Sir William Myers. With the Lusitanian Legion they were some 2,600 men, and they advanced in line against Werlé’s fresh brigade of 5,600, formed in three columns.[[cite:b3k-alb-cary,b3k-alb-bm,b3k-alb-bb]]",
        "The historian Napier described what followed. The French met them with ‘a storm of fire’ and a discharge of grape from all their guns. Myers was killed; Cole and the three colonels, Ellis of the 23rd, Blakeney and Hawkshawe, fell wounded; and ‘the Fusilier battalions, struck by the iron tempest, reeled and staggered like sinking ships. Suddenly and sternly recovering, they closed on their terrible enemies’.[[cite:b3k-alb-cary,b3k-alb-museum]]",
        "Each of the three battalions bore down on one of the French columns and opened fire at forty paces. The firing went on for half an hour. ‘Nothing could stop that astonishing infantry,’ Napier wrote; ‘their measured tread shook the ground; their dreadful volleys swept away the head of every formation’. At last Werlé’s columns broke, and the whole French attack went back down the hill.[[cite:b3k-alb-bb,b3k-alb-cary]] ‘Fifteen hundred unwounded men,’ Napier ended, ‘the remnant of six thousand unconquerable British soldiers, stood triumphant on the fatal hill!’ The Fusiliers took back five of the six lost guns.[[cite:b3k-alb-cary]]",
        "## Commanded by a corporal",
        "The Royal Welch Fusiliers lost Captain Montagu, Lieutenant Hall, a sergeant and seventy-three men killed. Lieutenant Colonel Ellis, twelve other officers, twelve sergeants, a drummer and 232 men were wounded, and six were missing; Captain Macdonald and Lieutenant Castle later died of their wounds.[[cite:b3k-alb-cary,b3k-alb-bb]] So many officers and sergeants had fallen that by evening Captain Stainforth’s company was commanded by a corporal, Thomas Robinson.[[cite:b3k-alb-cary]]",
        "General Cole asked that a sergeant from each battalion of the brigade be made an officer for their conduct that day, as had been done for Hoghton’s brigade, and Sergeant David Scott of the 23rd was made an ensign. Beresford answered that the Fusilier brigade had, ‘in the noblest sense of the word’, rivalled the best.[[cite:b3k-alb-cary]]",
        "In 1816 the regiment was given ALBUHERA as a battle honour.[[cite:b3k-alb-cary,b3k-alb-museum]] Buttons of the 23rd are still found on the battlefield, a touching reminder of the Welsh Fusiliers who fell there.[[cite:b3k-alb-museum]]",
    ],
    cy=[
        "Roedd Albuera, a ymladdwyd yn Sbaen ar 16 Mai 1811, yn un o’r brwydrau caletaf erioed i filwyr traed, ac fe’i cofir fel ‘Albuera Waedlyd’. Ar ei throbwynt ymosododd tri bataliwn brigâd y Ffiwsilwyr, ac un ohonynt yn fataliwn 1af y Ffiwsilwyr Brenhinol Cymreig, ar naw bataliwn Ffrengig a phenderfynu’r dydd.[[cite:b3k-alb-museum]]",
        "## Y bryn ar y dde",
        "Roedd y Marsial Beresford yn gwarchae ar Badajoz pan orymdeithiodd y Marsial Soult i fyny o Sevilla i’w hachub. Rhoddodd Beresford y gorau i’r gwarchae, ac arhosodd y 4edd Adran, gyda’r Ffiwsilwyr, ar ôl i gysgodi symud y storfeydd i Elvas; gwnaeth y gwaith mor dda na syrthiodd yr un peth i ddwylo Ffrainc.[[cite:b3k-alb-cary,b3k-alb-bm]]",
        "Ar 15 Mai cymerodd y fyddin ei safle ar yr uchelfannau uwchben afon Albuera. Gorymdeithiodd y 4edd Adran i mewn tua hanner awr wedi saith fore’r frwydr, ddim ond hanner awr cyn iddi ddechrau.[[cite:b3k-alb-cary,b3k-alb-bm]]",
        "Disgynnodd prif ergyd Soult ar y dde. Croesodd yr afon uwchlaw llinell y cynghreiriaid, gyrru milwyr Sbaen o’r tir uchel yno, a gosod ei linell i ysgubo gweddill y fyddin. Mewn storm drom o law a mwg y gynnau, daliodd gwaywffonwyr Pwylaidd y frigâd Brydeinig gyntaf a anfonwyd i adennill y bryn wrth iddi ffurfio, torri dwy gatrawd a chipio chwe gwn. Daeth brigâd Hoghton i fyny nesaf ac ymladd ymlaen yn ddewr dros ben dan rawnshot o hanner pellter, nes i bedair rhan o bump ohoni syrthio.[[cite:b3k-alb-cary,b3k-alb-bm,b3k-alb-bb]]",
        "## Brigâd y Ffiwsilwyr",
        "Yna gorchmynnwyd y 4edd Adran ymlaen. Arweiniodd y Cadfridog Lowry Cole ei hun frigâd y Ffiwsilwyr i fyny’r llethrau: dau fataliwn y 7fed Ffiwsilwyr Brenhinol a bataliwn 1af y 23ain, dan Syr William Myers. Gyda’r Lleng Lwsitanaidd roeddynt tua 2,600 o wŷr, ac aethant ymlaen mewn llinell yn erbyn brigâd ffres Werlé o 5,600, mewn tair colofn.[[cite:b3k-alb-cary,b3k-alb-bm,b3k-alb-bb]]",
        "Disgrifiodd yr hanesydd Napier yr hyn a ddilynodd. Cyfarfu’r Ffrancod â hwy â ‘storm o dân’ a chawod o rawnshot o’u holl ynnau. Lladdwyd Myers; syrthiodd Cole a’r tri chyrnol, Ellis o’r 23ain, Blakeney a Hawkshawe, wedi’u clwyfo; a ‘siglodd a gwegiodd bataliynau’r Ffiwsilwyr, wedi’u taro gan y dymestl haearn, fel llongau’n suddo. Yn sydyn ac yn ddiysgog daethant atynt eu hunain, a chau am eu gelynion ofnadwy’.[[cite:b3k-alb-cary,b3k-alb-museum]]",
        "Anelodd pob un o’r tri bataliwn at un o golofnau Ffrainc ac agor tân ar ddeugain cam. Parhaodd y tanio am hanner awr. ‘Ni allai dim atal y milwyr traed rhyfeddol hynny,’ ysgrifennodd Napier; ‘ysgydwai eu camau cyson y ddaear; ysgubai eu folïau ofnadwy flaen pob colofn ymaith’. O’r diwedd torrodd colofnau Werlé, ac aeth holl ymosodiad Ffrainc yn ôl i lawr y bryn.[[cite:b3k-alb-bb,b3k-alb-cary]] ‘Safodd pymtheg cant o wŷr heb eu clwyfo,’ gorffennodd Napier, ‘gweddill chwe mil o filwyr Prydeinig na ellid eu trechu, yn fuddugol ar y bryn angheuol!’ Adenillodd y Ffiwsilwyr bump o’r chwe gwn a gollwyd.[[cite:b3k-alb-cary]]",
        "## Dan orchymyn corporal",
        "Collodd y Ffiwsilwyr Brenhinol Cymreig y Capten Montagu, yr Is-gapten Hall, rhingyll a saith deg tri o wŷr yn farw. Clwyfwyd yr Is-gyrnol Ellis, deuddeg swyddog arall, deuddeg rhingyll, drymiwr a 232 o wŷr, ac roedd chwech ar goll; bu farw’r Capten Macdonald a’r Is-gapten Castle o’u clwyfau wedyn.[[cite:b3k-alb-cary,b3k-alb-bb]] Roedd cymaint o swyddogion a rhingylliaid wedi syrthio nes bod cwmni’r Capten Stainforth erbyn yr hwyr dan orchymyn corporal, Thomas Robinson.[[cite:b3k-alb-cary]]",
        "Gofynnodd y Cadfridog Cole am wneud rhingyll o bob bataliwn yn y frigâd yn swyddog am eu hymddygiad y diwrnod hwnnw, fel y gwnaed i frigâd Hoghton, a gwnaed y Rhingyll David Scott o’r 23ain yn ensign. Atebodd Beresford fod brigâd y Ffiwsilwyr, ‘yn ystyr urddasaf y gair’, yn gydradd â’r goreuon.[[cite:b3k-alb-cary]]",
        "Yn 1816 rhoddwyd ALBUHERA i’r gatrawd yn anrhydedd brwydr.[[cite:b3k-alb-cary,b3k-alb-museum]] Mae botymau’r 23ain yn dal i gael eu canfod ar faes y gad, yn atgof teimladwy o’r Ffiwsilwyr Cymreig a syrthiodd yno.[[cite:b3k-alb-museum]]",
    ],
)


# ---------------------------------------------------------------- Waterloo, 1815
_c("b3k-wat-cary", ("Cary & McCance, 1921", "Cary a McCance, 1921"), CARY1_T + ", pp. 276–286 (1815)", CARY1_BY,
   "The 23rd, in Colonel Mitchell’s brigade with the 3/14th and 51st, embarked at Gosport under Sir H. W. Ellis and landed at "
   "Ostend on 30 March 1815, 42 officers, 31 sergeants, 24 drummers, 36 corporals and 611 privates; reviewed by Wellington at "
   "Oudenarde; the brigade outstripped an order that would have left it at Hal, joined Clinton’s 2nd Division and bivouacked at "
   "Braine-l’Alleud in torrents of rain on 17 June; Wellington had some 67,000, Napoleon about 61,000; the light company was "
   "posted in the avenue from Hougoumont to the Nivelles road; the rest stood behind the 2nd Guards brigade and took its place "
   "when the Guards went to Hougoumont; the regiment stayed in square all day against the cavalry; Major R. P. Holmes’s letter "
   "(1835): French guns killed a captain; ‘in consequence of the numerous attacks of Cavalry we remained in square the whole "
   "day’; one infantry attack; a cavalry charge on two squares near Hougoumont nearly destroyed; after the Guard’s attack the "
   "23rd advanced in square and then in line, under Major Dalmer once Ellis was wounded, and bivouacked near La Belle "
   "Alliance; strength that morning 3 field officers, 10 captains, 25 subalterns, 6 staff, 35 sergeants, 23 drummers and 639 "
   "rank and file; killed Brevet Major Joseph Hawtyn, Captains Charles Jolliffe and Thomas Farmer, Lieutenant G. Fensham, 2 "
   "sergeants and 9 rank and file; wounded Sir H. W. Ellis (died 20 June), Lt-Col Hill, Captain Johnson, Lieutenants "
   "Fielding, W. A. Griffiths, John Clyde (died 3 July) and Sidley, 7 sergeants and 71 rank and file; Ellis struck in the right "
   "breast in the centre of the square, rode to the rear, was rescued from a burning outhouse by Assistant Surgeon Munro and "
   "died; buried on the mound of the windmill at Braine-l’Alleud; ‘I am happy — I am content — I have done my duty’; monument "
   "in Worcester Cathedral costing £1,200; Wellington’s dispatch of 29 June; WATERLOO granted 23 November 1815, a medal to "
   "every man and two years’ service towards pay and pension: the ‘Waterloo men’.",
   "Hwyliodd y 23ain, ym mrigâd y Cyrnol Mitchell gyda’r 3/14eg a’r 51ain, o Gosport dan Syr H. W. Ellis a glanio yn Ostend ar "
   "30 Mawrth 1815, 42 swyddog, 31 rhingyll, 24 drymiwr, 36 corporal a 611 o filwyr; adolygwyd hwy gan Wellington yn Oudenarde; "
   "achubodd y frigâd y blaen ar orchymyn a fyddai wedi’i gadael yn Hal, ymuno ag 2il Adran Clinton a gwersylla yn Braine-l’Alleud "
   "dan genlli o law ar 17 Mehefin; roedd gan Wellington tua 67,000, Napoleon tua 61,000; gosodwyd y cwmni ysgafn yn y rhodfa o "
   "Hougoumont i ffordd Nivelles; safai’r gweddill y tu ôl i 2il frigâd y Gwarchodlu a chymryd eu lle pan aeth y Gwarchodlu i "
   "Hougoumont; arhosodd y gatrawd mewn sgwâr drwy’r dydd rhag y marchoglu; llythyr yr Uwchgapten R. P. Holmes (1835): lladdodd "
   "gynnau Ffrainc gapten; ‘oherwydd ymosodiadau niferus y marchoglu arhosom mewn sgwâr drwy’r dydd’; un ymosodiad gan wŷr traed; "
   "ymosodiad marchoglu ar ddau sgwâr ger Hougoumont bron wedi’i ddifa; wedi ymosodiad y Gwarchodlu aeth y 23ain ymlaen mewn "
   "sgwâr ac yna mewn llinell, dan yr Uwchgapten Dalmer wedi clwyfo Ellis, a gwersylla ger La Belle Alliance; cryfder y bore "
   "hwnnw 3 uwch-swyddog, 10 capten, 25 is-swyddog, 6 staff, 35 rhingyll, 23 drymiwr a 639 o filwyr; lladdwyd yr Uwchgapten "
   "Joseph Hawtyn, y Capteiniaid Charles Jolliffe a Thomas Farmer, yr Is-gapten G. Fensham, 2 ringyll a 9 o filwyr; clwyfwyd "
   "Syr H. W. Ellis (bu farw 20 Mehefin), yr Is-gyrnol Hill, y Capten Johnson, yr Is-gapteiniaid Fielding, W. A. Griffiths, John "
   "Clyde (bu farw 3 Gorffennaf) a Sidley, 7 rhingyll a 71 o filwyr; trawyd Ellis yn ei fron dde yng nghanol y sgwâr, marchogodd "
   "i’r cefn, fe’i hachubwyd o gwt ar dân gan y Cynorthwy-lawfeddyg Munro a bu farw; claddwyd ef ar dwmpath y felin wynt yn "
   "Braine-l’Alleud; ‘Rwy’n hapus — rwy’n fodlon — gwneuthum fy nyletswydd’; cofeb yn Eglwys Gadeiriol Caerwrangon a gostiodd "
   "£1,200; neges Wellington 29 Mehefin; caniatawyd WATERLOO 23 Tachwedd 1815, medal i bob gŵr a dwy flynedd o wasanaeth tuag at "
   "dâl a phensiwn: ‘gwŷr Waterloo’.",
   CARY1)
_c("b3k-wat-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 138–142 (1815)", BM_BY,
   "Sir Henry Ellis saw an opening where his regiment might be used and moved it up into the line, where in square it bore "
   "several charges of the French cuirassiers; most of the men were facing an enemy for the first time, ‘but these emulated "
   "the steadiness of their veteran comrades, and all nobly maintained the character of the regiment’; the glories of Waterloo "
   "were dearly bought with the life of their beloved commander; the inscription on Ellis’s monument in Worcester Cathedral, "
   "raised by the officers, NCOs and privates of the Royal Welsh Fusiliers; WATERLOO on the colour and a medal for every man.",
   "Gwelodd Syr Henry Ellis fwlch lle gellid defnyddio’i gatrawd a’i symud i fyny i’r llinell, lle mewn sgwâr y dioddefodd sawl "
   "ymosodiad gan cuirassiers Ffrainc; roedd y rhan fwyaf o’r dynion yn wynebu gelyn am y tro cyntaf, ‘ond efelychodd y rhain "
   "ddiysgogrwydd eu cymrodyr profiadol, a chynhaliodd pawb gymeriad y gatrawd yn urddasol’; prynwyd gogoniant Waterloo yn ddrud "
   "â bywyd eu harweinydd annwyl; yr arysgrif ar gofeb Ellis yn Eglwys Gadeiriol Caerwrangon, a godwyd gan swyddogion, "
   "rhingylliaid a milwyr y Ffiwsilwyr Brenhinol Cymreig; WATERLOO ar y lliw a medal i bob gŵr.",
   BM)
_c("b3k-wat-dwb", ("DWB: Picton", "Y Bywgraffiadur: Picton"), "PICTON, Sir THOMAS (1758–1815), soldier",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   "Thomas Picton was born on 24 August 1758 in Haverfordwest; he died at Waterloo on 18 June 1815 at the helm of his division "
   "despite severe wounds taken two days earlier, the most senior officer killed in the battle; in the only surviving war diary "
   "by a common Welsh soldier, Private Thomas Jeremiah of the 23rd described him as ‘our commander, right hand man and the "
   "talisman of the army among his men’; he was the subject of the Chair at the Carmarthen eisteddfod of 1819, won by Gwallter "
   "Mechain; a monument was raised at Carmarthen by public subscription in 1828; in 1859 his remains were moved to St Paul’s "
   "Cathedral, the only Welshman to be buried there.",
   "Ganwyd Thomas Picton ar 24 Awst 1758 yn Hwlffordd; bu farw yn Waterloo ar 18 Mehefin 1815 wrth lyw ei adran er gwaethaf "
   "clwyfau difrifol a gafodd ddeuddydd ynghynt, y swyddog uchaf ei radd a laddwyd yn y frwydr; yn yr unig ddyddiadur rhyfel "
   "sydd ar glawr gan filwr cyffredin o Gymro, disgrifiodd y Preifat Thomas Jeremiah o’r 23ain ef fel ‘ein cadlywydd, ein "
   "llaw dde a thalismon y fyddin ymhlith ei wŷr’; ef oedd testun y Gadair yn eisteddfod Caerfyrddin 1819, a enillwyd gan "
   "Wallter Mechain; codwyd cofeb iddo yng Nghaerfyrddin drwy danysgrifiad cyhoeddus yn 1828; yn 1859 symudwyd ei weddillion i "
   "Eglwys Gadeiriol Sant Paul, yr unig Gymro i’w gladdu yno.",
   "https://biography.wales/article/s14-PICT-THO-1758", )
_c("b3k-wat-museum", ("RWF Museum", "Amgueddfa’r RWF"), "Battle of Waterloo 1815", MUS_BY,
   "Wellington inspected the 1st battalion of the 23rd just before the battle: ‘I saw the 23rd the other day and I never saw a "
   "regiment in such order. They are not strong in numbers, but it was the most complete and handsome military body I ever "
   "looked at’; of its 660 soldiers 190 were Welsh, 81 from north Wales (40 from Denbighshire, 6 from Caernarfonshire, 2 from "
   "Anglesey) and 109 from mid and south Wales (Montgomery 28, Cardigan 23, Pembrokeshire 18); it fought on the right of the "
   "allied army, spent most of the day in square under cavalry attack and faced one infantry attack; it lost its commanding "
   "officer Sir Henry Ellis with three other officers and 11 men killed, and 8 officers and 78 men wounded.",
   "Arolygodd Wellington fataliwn 1af y 23ain ychydig cyn y frwydr: ‘Gwelais y 23ain y dydd o’r blaen ac ni welais erioed "
   "gatrawd mewn cystal trefn. Nid ydynt yn niferus, ond hwy oedd y corff milwrol mwyaf cyflawn a golygus a welais erioed’; o’i "
   "660 o filwyr roedd 190 yn Gymry, 81 o ogledd Cymru (40 o Sir Ddinbych, 6 o Sir Gaernarfon, 2 o Fôn) a 109 o ganolbarth a de "
   "Cymru (Maldwyn 28, Ceredigion 23, Sir Benfro 18); ymladdodd ar dde byddin y cynghreiriaid, treulio’r rhan fwyaf o’r dydd mewn "
   "sgwâr dan ymosodiad marchoglu a wynebu un ymosodiad gan wŷr traed; collodd ei gadlywydd Syr Henry Ellis gyda thri swyddog "
   "arall ac 11 o wŷr yn farw, a chlwyfwyd 8 swyddog a 78 o wŷr.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2015/07/battle-of-waterloo-1815.html")

LONG["waterloo1815"] = dict(
    people=[],
    refs=REFS,
    en=[
        "At Waterloo on 18 June 1815 the 1st battalion of the Royal Welch Fusiliers stood in square on the right of Wellington’s line through the long afternoon of French cavalry charges. Of its 660 soldiers, 190 were Welshmen, and a Pembrokeshire general, Sir Thomas Picton, fell leading his division that day.[[cite:b3k-wat-museum,b3k-wat-dwb]]",
        "## The Welshmen of the 23rd",
        "When Napoleon came back from Elba, the 23rd sailed from Gosport under Colonel Sir Henry Ellis and landed at Ostend on 30 March 1815, in Colonel Mitchell’s brigade with the 3rd battalion of the 14th and the 51st.[[cite:b3k-wat-cary]] The museum’s count of its Welsh soldiers shows 81 from the north, among them forty from Denbighshire, six from Caernarfonshire and two from Anglesey, and 109 from mid and south Wales, among them twenty-eight from Montgomeryshire, twenty-three from Cardiganshire and eighteen from Pembrokeshire.[[cite:b3k-wat-museum]]",
        "Wellington reviewed them before the battle. ‘I saw the 23rd the other day,’ he wrote, ‘and I never saw a regiment in such order. They are not strong in numbers, but it was the most complete and handsome military body I ever looked at.’[[cite:b3k-wat-museum]]",
        "When the French advanced, the brigade marched through the 16th and 17th of June. It only just outran an order that would have left it at Hal, seven miles away, hearing the guns and seeing nothing, and it spent the night before the battle in a field at Braine-l’Alleud, soaked to the skin by torrents of rain.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "## In square",
        "On the morning of the 18th the light company was posted in the avenue of trees that ran from the château of Hougoumont to the Nivelles road. The rest of the battalion lay behind the crest of the ridge, behind a brigade of Guards; French guns found them there and killed one of their captains. When the Guards were sent down to hold Hougoumont, Ellis saw where his regiment could be used and moved it up into the front line.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "From then on, as Lieutenant Holmes remembered, ‘in consequence of the numerous attacks of Cavalry we remained in square the whole day’. The French cuirassiers charged them again and again. Most of the men were facing an enemy for the first time, but they ‘emulated the steadiness of their veteran comrades, and all nobly maintained the character of the regiment’.[[cite:b3k-wat-cary,b3k-wat-bm]] One charge against the 23rd’s square and its neighbour near Hougoumont was almost destroyed, and the riders who tried to escape down the Nivelles road ran into the skirmishers lining it, among them a company of the 23rd.[[cite:b3k-wat-cary]]",
        "In the evening, when the Imperial Guard had been thrown back, the Fusiliers advanced in square and then in line, and they spent the night near La Belle Alliance.[[cite:b3k-wat-cary]]",
        "## Sir Henry Ellis",
        "During the cavalry charges Colonel Ellis, on horseback in the centre of the square, was hit in the right breast by a musket ball. He calmly asked for an opening to be made and rode to the rear, where he was thrown as his horse leapt a ditch. On the night of the 19th the outhouse where he lay caught fire, and the regiment’s assistant surgeon, Munro, pulled him from the flames; but he died on 20 June, aged thirty-two. ‘I am happy — I am content — I have done my duty,’ he said near the end.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "Major Joseph Hawtyn, Captains Charles Jolliffe and Thomas Farmer, Lieutenant Fensham, two sergeants and nine men were killed. Six officers besides Ellis, seven sergeants and seventy-one men were wounded, and Lieutenant John Clyde died of his wounds in July.[[cite:b3k-wat-cary,b3k-wat-bm]] Wellington named Ellis in his dispatch: ‘it is impossible not to lament such men, both on account of the public and as friends.’ His men raised a monument to him in Worcester Cathedral.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "## Picton and the Waterloo men",
        "Sir Thomas Picton, born at Haverfordwest in 1758, led his division at Waterloo despite severe wounds taken two days before, and was the most senior officer killed in the battle. Private Thomas Jeremiah of the 23rd, whose war diary is the only one known by a common Welsh soldier, called him ‘the talisman of the army among his men’. Wales honoured him with the Chair subject at the Carmarthen eisteddfod of 1819 and a monument at Carmarthen, and in 1859 he was laid in St Paul’s Cathedral.[[cite:b3k-wat-dwb]]",
        "The regiment added WATERLOO to its colour that November. Every officer and man received a medal and two years’ extra service towards pay and pension, and they were known from then on as ‘Waterloo men’.[[cite:b3k-wat-cary]]",
    ],
    cy=[
        "Yn Waterloo ar 18 Mehefin 1815 safodd bataliwn 1af y Ffiwsilwyr Brenhinol Cymreig mewn sgwâr ar dde llinell Wellington drwy brynhawn hir ymosodiadau marchoglu Ffrainc. O’i 660 o filwyr roedd 190 yn Gymry, a syrthiodd cadfridog o Sir Benfro, Syr Thomas Picton, yn arwain ei adran y diwrnod hwnnw.[[cite:b3k-wat-museum,b3k-wat-dwb]]",
        "## Cymry’r 23ain",
        "Pan ddaeth Napoleon yn ôl o Elba, hwyliodd y 23ain o Gosport dan y Cyrnol Syr Henry Ellis a glanio yn Ostend ar 30 Mawrth 1815, ym mrigâd y Cyrnol Mitchell gyda 3ydd bataliwn y 14eg a’r 51ain.[[cite:b3k-wat-cary]] Mae cyfrif yr amgueddfa o’i milwyr Cymreig yn dangos 81 o’r gogledd, yn eu plith deugain o Sir Ddinbych, chwech o Sir Gaernarfon a dau o Fôn, a 109 o ganolbarth a de Cymru, yn eu plith wyth ar hugain o Sir Drefaldwyn, tri ar hugain o Sir Aberteifi a deunaw o Sir Benfro.[[cite:b3k-wat-museum]]",
        "Adolygodd Wellington hwy cyn y frwydr. ‘Gwelais y 23ain y dydd o’r blaen,’ ysgrifennodd, ‘ac ni welais erioed gatrawd mewn cystal trefn. Nid ydynt yn niferus, ond hwy oedd y corff milwrol mwyaf cyflawn a golygus a welais erioed.’[[cite:b3k-wat-museum]]",
        "Pan ddaeth y Ffrancod ymlaen, gorymdeithiodd y frigâd drwy 16 a 17 Mehefin. Prin y llwyddodd i achub y blaen ar orchymyn a fyddai wedi’i gadael yn Hal, saith milltir i ffwrdd, yn clywed y gynnau heb weld dim, a threuliodd y noson cyn y frwydr mewn cae yn Braine-l’Alleud, yn wlyb at y croen gan genlli o law.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "## Mewn sgwâr",
        "Fore’r 18fed gosodwyd y cwmni ysgafn yn y rhodfa o goed a redai o château Hougoumont i ffordd Nivelles. Gorweddai gweddill y bataliwn y tu ôl i grib y llethr, y tu ôl i frigâd o’r Gwarchodlu; cafodd gynnau Ffrainc hyd iddynt yno a lladd un o’u capteiniaid. Pan anfonwyd y Gwarchodlu i lawr i ddal Hougoumont, gwelodd Ellis le y gellid defnyddio’i gatrawd a’i symud i fyny i’r rheng flaen.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "O hynny ymlaen, fel y cofiai’r Is-gapten Holmes, ‘oherwydd ymosodiadau niferus y marchoglu arhosom mewn sgwâr drwy’r dydd’. Ymosododd cuirassiers Ffrainc arnynt dro ar ôl tro. Roedd y rhan fwyaf o’r dynion yn wynebu gelyn am y tro cyntaf, ond ‘efelychasant ddiysgogrwydd eu cymrodyr profiadol, a chynhaliodd pawb gymeriad y gatrawd yn urddasol’.[[cite:b3k-wat-cary,b3k-wat-bm]] Bu bron i un ymosodiad ar sgwâr y 23ain a’i gymydog ger Hougoumont gael ei ddifa, a rhedodd y marchogion a geisiodd ddianc ar hyd ffordd Nivelles i mewn i’r sgarmeswyr a’i leiniai, a chwmni o’r 23ain yn eu plith.[[cite:b3k-wat-cary]]",
        "Gyda’r hwyr, wedi gyrru’r Gwarchodlu Ymerodrol yn ôl, aeth y Ffiwsilwyr ymlaen mewn sgwâr ac yna mewn llinell, a threulio’r nos ger La Belle Alliance.[[cite:b3k-wat-cary]]",
        "## Syr Henry Ellis",
        "Yn ystod ymosodiadau’r marchoglu trawyd y Cyrnol Ellis, ar gefn ei geffyl yng nghanol y sgwâr, yn ei fron dde gan fwled mwsged. Gofynnodd yn dawel am agor bwlch a marchogodd i’r cefn, lle taflwyd ef wrth i’w geffyl neidio ffos. Noson y 19eg aeth y cwt lle gorweddai ar dân, a thynnodd cynorthwy-lawfeddyg y gatrawd, Munro, ef o’r fflamau; ond bu farw ar 20 Mehefin, yn dri deg dau oed. ‘Rwy’n hapus — rwy’n fodlon — gwneuthum fy nyletswydd,’ meddai tua’r diwedd.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "Lladdwyd yr Uwchgapten Joseph Hawtyn, y Capteiniaid Charles Jolliffe a Thomas Farmer, yr Is-gapten Fensham, dau ringyll a naw o wŷr. Clwyfwyd chwe swyddog heblaw Ellis, saith rhingyll a saith deg ac un o wŷr, a bu farw’r Is-gapten John Clyde o’i glwyfau yng Ngorffennaf.[[cite:b3k-wat-cary,b3k-wat-bm]] Enwodd Wellington Ellis yn ei neges: ‘amhosibl yw peidio â galaru am y fath ddynion, er mwyn y cyhoedd ac fel cyfeillion.’ Cododd ei wŷr gofeb iddo yn Eglwys Gadeiriol Caerwrangon.[[cite:b3k-wat-cary,b3k-wat-bm]]",
        "## Picton a gwŷr Waterloo",
        "Arweiniodd Syr Thomas Picton, a anwyd yn Hwlffordd yn 1758, ei adran yn Waterloo er gwaethaf clwyfau difrifol a gafodd ddeuddydd ynghynt, a hwn oedd y swyddog uchaf ei radd a laddwyd yn y frwydr. Galwodd y Preifat Thomas Jeremiah o’r 23ain, y mae ei ddyddiadur rhyfel yr unig un sy’n hysbys gan filwr cyffredin o Gymro, ef yn ‘dalismon y fyddin ymhlith ei wŷr’. Anrhydeddodd Cymru ef â thestun y Gadair yn eisteddfod Caerfyrddin 1819 a chofeb yng Nghaerfyrddin, ac yn 1859 rhoddwyd ef i orwedd yn Eglwys Gadeiriol Sant Paul.[[cite:b3k-wat-dwb]]",
        "Ychwanegodd y gatrawd WATERLOO at ei lliw y mis Tachwedd hwnnw. Cafodd pob swyddog a milwr fedal a dwy flynedd ychwanegol o wasanaeth tuag at dâl a phensiwn, ac o hynny ymlaen fe’u gelwid yn ‘wŷr Waterloo’.[[cite:b3k-wat-cary]]",
    ],
)


# ---------------------------------------------------------------- The Alma, 1854
_c("b3k-alma-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 171–183 (1854)", BM_BY,
   "The 23rd left Southampton on the Trent on 4 April 1854 under Lt-Col Chester, 808 privates with officers and NCOs; at "
   "Scutari it joined Airey’s (later Codrington’s) brigade of the Light Division with the 7th Fusiliers, 33rd and 2nd Rifle "
   "Brigade, always in the front of the division; cholera at Devna and Monastir, the first man taken ill a Royal Welch Fusilier, "
   "and medicine so short that surgeons boiled oak bark; No. 1 company under Major Lysons were the first British troops to land "
   "in the Crimea on 14 September; on 20 September the Light Division crossed vineyards and the river under heavy fire and "
   "re-formed under the far bank; a Russian column came within fifteen yards; Captain Connolly shot dead cheering on his men; "
   "the 23rd, 7th, 19th and 33rd drove the Russians up the slope beyond the Great Redoubt; Captain Bell took a sixteen-pounder "
   "gun with its two black horses at pistol point, the only effective field gun captured, and won the Victoria Cross; a false "
   "cry of ‘Cease firing! you are firing on the French!’ let Russian columns retake the redoubt; the 1st Division retook it and "
   "the Light Division advanced again; Lt-Col Chester and Captain Evans killed near the redoubt; Captain Campbell wounded and "
   "Captain Bell brought the regiment out of action; General Codrington gave the 7th’s fallen colour to Bell, ‘It cannot be in "
   "safer keeping than that of the Royal Welch’; Lieutenant Anstruther killed carrying the Queen’s colour, which Private Evans "
   "picked up and gave to Corporal Luby, and Sergeant Luke O’Connor, badly wounded, carried it for the rest of the battle, "
   "refused to give it up, was made an ensign and received the Victoria Cross from the Queen; Sergeant Henry Smith carried the "
   "regimental colour out of action; officers killed Chester, Captains A. W. W. Wynn, Connolly and Evans, Lieutenants Delmé "
   "Radcliffe, Anstruther, Sir W. Young and Butler, with Applewhaite mortally wounded; 211 of all ranks killed and wounded; "
   "Sergeant-Major Jones killed; a monument raised in the Crimea; £1,892 5s 8d raised by noblemen and gentlemen connected with "
   "the Principality of Wales for the Alma Fund, for widows and orphans of the regiment’s soldiers; Sir George Browne: "
   "‘Twenty-third, I’m all right: be sure I’ll remember this day!’; Kinglake’s account of the vineyards and the river.",
   "Gadawodd y 23ain Southampton ar y Trent ar 4 Ebrill 1854 dan yr Is-gyrnol Chester, 808 o filwyr gyda swyddogion a "
   "rhingylliaid; yn Scutari ymunodd â brigâd Airey (Codrington wedyn) yn yr Adran Ysgafn gyda’r 7fed Ffiwsilwyr, y 33ain a’r "
   "2il Frigâd Reifflau, bob amser ar flaen yr adran; colera yn Devna a Monastir, a’r cyntaf i’w daro yn Ffiwsilwr Cymreig, a "
   "moddion mor brin nes i lawfeddygon ferwi rhisgl derw; gwŷr cwmni Rhif 1 dan yr Uwchgapten Lysons oedd y milwyr Prydeinig "
   "cyntaf i lanio yn y Crimea ar 14 Medi; ar 20 Medi croesodd yr Adran Ysgafn winllannoedd a’r afon dan dân trwm ac ailffurfio "
   "dan y lan bellaf; daeth colofn Rwsiaidd o fewn pymtheg llath; saethwyd y Capten Connolly’n farw wrth galonogi ei wŷr; gyrrodd "
   "y 23ain, y 7fed, y 19eg a’r 33ain y Rwsiaid i fyny’r llethr heibio i’r Great Redoubt; cipiodd y Capten Bell wn un pwys ar "
   "bymtheg a’i ddau geffyl du dan fygythiad pistol, yr unig wn maes effeithiol a gipiwyd, ac enillodd Groes Victoria; gadawodd "
   "gwaedd gau ‘Peidiwch â thanio! rydych yn tanio ar y Ffrancod!’ i golofnau Rwsia adennill y redowt; adenillodd yr Adran 1af ef "
   "ac aeth yr Adran Ysgafn ymlaen eto; lladdwyd yr Is-gyrnol Chester a’r Capten Evans ger y redowt; clwyfwyd y Capten Campbell "
   "a daeth y Capten Bell â’r gatrawd allan o’r frwydr; rhoddodd y Cadfridog Codrington liw syrthiedig y 7fed i Bell, ‘Ni all fod "
   "mewn dwylo diogelach na rhai’r Royal Welch’; lladdwyd yr Is-gapten Anstruther yn cario lliw’r Frenhines, a gododd y Preifat "
   "Evans a’i roi i’r Corporal Luby, a chariodd y Rhingyll Luke O’Connor, wedi’i glwyfo’n ddrwg, ef weddill y frwydr, gwrthod ei "
   "roi i fyny, ei wneud yn ensign a derbyn Croes Victoria o law’r Frenhines; cariodd y Rhingyll Henry Smith liw’r gatrawd allan "
   "o’r frwydr; lladdwyd Chester, y Capteiniaid A. W. W. Wynn, Connolly ac Evans, yr Is-gapteiniaid Delmé Radcliffe, Anstruther, "
   "Syr W. Young a Butler, ac Applewhaite wedi’i glwyfo’n farwol; 211 o bob gradd yn farw neu wedi’u clwyfo; lladdwyd y "
   "Rhingyll-Uwchgapten Jones; codwyd cofeb yn y Crimea; codwyd £1,892 5s 8c gan foneddigion yn gysylltiedig â Thywysogaeth "
   "Cymru ar gyfer Cronfa Alma, i weddwon ac amddifaid milwyr y gatrawd; Syr George Browne: ‘Twenty-third, I’m all right: be "
   "sure I’ll remember this day!’; hanes Kinglake am y gwinllannoedd a’r afon.",
   BM)
_c("b3k-alma-museum", ("RWF Museum", "Amgueddfa’r RWF"), "20th September 1854: On this day in RWF history (Battle of the Alma)", MUS_BY,
   "The allied advance on Sevastopol was halted by the Russians on the hills across the Alma; in the attack on the Great "
   "Redoubt the ensign carrying the Regimental Colour was killed, then Lt-Col Chester, who had seized it; the redoubt was "
   "taken, lost to a counter-attack and taken again at great cost, the regiment suffering over 200 casualties; Sergeant Luke "
   "O’Connor, badly wounded, took up the colour and planted it on the redoubt, won the VC and was commissioned in the field; "
   "Captain E. W. D. Bell captured a gun single-handed, later led the 23rd out of the battle, and received the VC.",
   "Ataliwyd ymdaith y cynghreiriaid ar Sevastopol gan y Rwsiaid ar y bryniau dros afon Alma; yn yr ymosodiad ar y Great Redoubt "
   "lladdwyd yr ensign a gariai Liw’r Gatrawd, ac yna’r Is-gyrnol Chester, a oedd wedi’i gipio; cymerwyd y redowt, ei golli i "
   "wrthymosodiad a’i gymryd eto am bris mawr, a’r gatrawd yn dioddef dros 200 o golledion; cododd y Rhingyll Luke O’Connor, "
   "wedi’i glwyfo’n ddrwg, y lliw a’i blannu ar y redowt, ennill Croes Victoria a’i wneud yn swyddog ar y maes; cipiodd y Capten "
   "E. W. D. Bell wn ar ei ben ei hun, arwain y 23ain allan o’r frwydr wedyn, a derbyn Croes Victoria.",
   "https://royalwelchfusiliersmuseum.blogspot.com/2014/09/20th-september-1854-on-this-day-in-rwf.html")

LONG["alma1854"] = dict(
    people=[],
    refs=REFS,
    en=[
        "On 20 September 1854 the Royal Welch Fusiliers waded the river Alma in the Crimea under heavy fire and stormed the Great Redoubt on the slopes beyond. They lost more than two hundred men that afternoon, and two of them, Sergeant Luke O’Connor and Captain Edward Bell, won the Victoria Cross.[[cite:b3k-alma-museum,b3k-alma-bm]]",
        "## The first ashore",
        "The 23rd sailed from Southampton in April 1854, more than eight hundred strong, under Lieutenant Colonel Chester. In the Light Division it served in a brigade with the 7th Fusiliers and the 33rd, and the regiment’s historian notes that it was always at the front of that division.[[cite:b3k-alma-bm]]",
        "The summer camps around Varna were hard. The food was poor, and when cholera came to the division in July a Royal Welch Fusilier was the first man to fall ill; medicine ran so short that surgeons boiled oak bark to make a remedy.[[cite:b3k-alma-bm]] On 14 September the army landed in the Crimea, and No. 1 company of the 23rd, under Major Lysons, were the first British troops ashore.[[cite:b3k-alma-bm]]",
        "## Across the river",
        "Six days later the army found the Russians drawn up on the hills across the Alma, with the Great Redoubt and its heavy guns at the key of their line.[[cite:b3k-alma-museum,b3k-alma-bm]] The Light Division went forward under General Codrington, through walled vineyards and gardens, under a fire that fell all around them. Where a stone bank dropped into a lower vineyard the men paused under a gust of shot, until the call came, ‘Forward, first company! Second company, show them the way!’ The first to leap down stood unhurt, and the rest followed.[[cite:b3k-alma-bm]]",
        "They waded the swift river, some falling in the current, and tried to re-form under the far bank. A Russian column came within fifteen yards before they could form their line. Captain Connolly sprang out in front to cheer on his men and was shot dead. Then the Fusiliers, the 7th, the 19th and the 33rd, all mixed together, rushed the slope and drove the Russians back beyond the redoubt.[[cite:b3k-alma-bm]]",
        "## The colours",
        "Captain Bell saw a heavy gun being hauled away by two black horses. He ran to the driver, held a pistol to his head and ordered him down, and brought the gun back; it was the only field gun taken that day, and it won him the Victoria Cross.[[cite:b3k-alma-bm,b3k-alma-museum]]",
        "Then a false cry ran down the line, ‘Cease firing! you are firing on the French!’, and in the confusion Russian columns took the redoubt back. The 1st Division came up and retook it with the bayonet, and the Light Division rallied and went forward again, until the Russians fell back on every side.[[cite:b3k-alma-bm,b3k-alma-museum]]",
        "The officers fell one after another. Lieutenant Anstruther was killed carrying the Queen’s colour; Private Evans picked it up and gave it to Corporal Luby, and Sergeant Luke O’Connor, badly wounded, carried it through the rest of the battle and would not give it up. He was made an officer and received the Victoria Cross from the Queen herself.[[cite:b3k-alma-bm,b3k-alma-museum]] Lieutenant Butler fell under the regimental colour, and Sergeant Henry Smith carried it out of action. When the fallen colour of the 7th was found, General Codrington gave it to Captain Bell: ‘It cannot be in safer keeping than that of the Royal Welch.’[[cite:b3k-alma-bm]]",
        "## Those who fell",
        "Colonel Chester and Captain Evans were killed near the redoubt, and Captain Campbell was wounded, so it fell to Captain Bell to bring the regiment out of action. Eight officers were killed: Chester, Captains Arthur Watkin Williams Wynn, Connolly and Evans, and Lieutenants Delmé Radcliffe, Anstruther, Sir William Young and Butler, and the adjutant Applewhaite died of his wounds two days later. Sergeant-Major Jones and forty-seven other soldiers were killed; in all 211 of the regiment were killed or wounded.[[cite:b3k-alma-bm]]",
        "A monument was raised over the officers’ grave in the Crimea. At home, noblemen and gentlemen of Wales raised £1,892 to honour the regiment’s conduct at the Alma, and the money was set aside as the Alma Fund, for the widows and orphans of its soldiers.[[cite:b3k-alma-bm]]",
    ],
    cy=[
        "Ar 20 Medi 1854 croesodd y Ffiwsilwyr Brenhinol Cymreig afon Alma yn y Crimea dan dân trwm ac ymosod ar y Great Redoubt ar y llethrau tu hwnt. Collasant dros ddau gant o wŷr y prynhawn hwnnw, ac enillodd dau ohonynt, y Rhingyll Luke O’Connor a’r Capten Edward Bell, Groes Victoria.[[cite:b3k-alma-museum,b3k-alma-bm]]",
        "## Y cyntaf i lanio",
        "Hwyliodd y 23ain o Southampton yn Ebrill 1854, dros wyth gant o wŷr, dan yr Is-gyrnol Chester. Yn yr Adran Ysgafn gwasanaethai mewn brigâd gyda’r 7fed Ffiwsilwyr a’r 33ain, ac mae hanesydd y gatrawd yn nodi ei bod bob amser ar flaen yr adran honno.[[cite:b3k-alma-bm]]",
        "Roedd gwersylloedd yr haf o gwmpas Varna yn galed. Roedd y bwyd yn wael, a phan ddaeth colera i’r adran yng Ngorffennaf Ffiwsilwr Cymreig oedd y cyntaf i’w daro; aeth moddion mor brin nes i lawfeddygon ferwi rhisgl derw i wneud meddyginiaeth.[[cite:b3k-alma-bm]] Ar 14 Medi glaniodd y fyddin yn y Crimea, a gwŷr cwmni Rhif 1 y 23ain, dan yr Uwchgapten Lysons, oedd y milwyr Prydeinig cyntaf ar y lan.[[cite:b3k-alma-bm]]",
        "## Dros yr afon",
        "Chwe diwrnod yn ddiweddarach cafodd y fyddin y Rwsiaid yn eu rhengoedd ar y bryniau dros afon Alma, a’r Great Redoubt a’i ynnau trwm wrth allwedd eu llinell.[[cite:b3k-alma-museum,b3k-alma-bm]] Aeth yr Adran Ysgafn ymlaen dan y Cadfridog Codrington, drwy winllannoedd a gerddi caeedig, dan dân a syrthiai o’u cwmpas. Lle disgynnai clawdd cerrig i winllan is arhosodd y dynion dan gawod o ergydion, nes daeth yr alwad, ‘Ymlaen, y cwmni cyntaf! Ail gwmni, dangoswch y ffordd iddynt!’ Safodd y cyntaf i neidio i lawr heb ei niweidio, a dilynodd y lleill.[[cite:b3k-alma-bm]]",
        "Rhydiasant yr afon chwim, rhai’n syrthio yn y llif, a cheisio ailffurfio dan y lan bellaf. Daeth colofn Rwsiaidd o fewn pymtheg llath cyn iddynt allu ffurfio’u llinell. Neidiodd y Capten Connolly allan o’u blaen i galonogi ei wŷr a’i saethu’n farw. Yna rhuthrodd y Ffiwsilwyr, y 7fed, y 19eg a’r 33ain, i gyd wedi’u cymysgu, i fyny’r llethr a gyrru’r Rwsiaid yn ôl heibio i’r redowt.[[cite:b3k-alma-bm]]",
        "## Y lliwiau",
        "Gwelodd y Capten Bell wn trwm yn cael ei lusgo ymaith gan ddau geffyl du. Rhedodd at y gyrrwr, dal pistol at ei ben a’i orchymyn i ddisgyn, a dod â’r gwn yn ôl; hwn oedd yr unig wn maes a gipiwyd y diwrnod hwnnw, ac enillodd Groes Victoria iddo.[[cite:b3k-alma-bm,b3k-alma-museum]]",
        "Yna rhedodd gwaedd gau ar hyd y llinell, ‘Peidiwch â thanio! rydych yn tanio ar y Ffrancod!’, ac yn y dryswch adenillodd colofnau Rwsia y redowt. Daeth yr Adran 1af i fyny a’i chipio’n ôl â’r bidog, ac ymgynullodd yr Adran Ysgafn a mynd ymlaen eto, nes i’r Rwsiaid gilio ar bob ochr.[[cite:b3k-alma-bm,b3k-alma-museum]]",
        "Syrthiodd y swyddogion un ar ôl y llall. Lladdwyd yr Is-gapten Anstruther yn cario lliw’r Frenhines; cododd y Preifat Evans ef a’i roi i’r Corporal Luby, a chariodd y Rhingyll Luke O’Connor, wedi’i glwyfo’n ddrwg, ef drwy weddill y frwydr a gwrthod ei roi i fyny. Gwnaed ef yn swyddog a derbyniodd Groes Victoria o law’r Frenhines ei hun.[[cite:b3k-alma-bm,b3k-alma-museum]] Syrthiodd yr Is-gapten Butler dan liw’r gatrawd, a chariodd y Rhingyll Henry Smith ef allan o’r frwydr. Pan gafwyd lliw syrthiedig y 7fed, rhoddodd y Cadfridog Codrington ef i’r Capten Bell: ‘Ni all fod mewn dwylo diogelach na rhai’r Royal Welch.’[[cite:b3k-alma-bm]]",
        "## Y rhai a syrthiodd",
        "Lladdwyd y Cyrnol Chester a’r Capten Evans ger y redowt, a chlwyfwyd y Capten Campbell, felly i’r Capten Bell y syrthiodd y gwaith o ddod â’r gatrawd allan o’r frwydr. Lladdwyd wyth swyddog: Chester, y Capteiniaid Arthur Watkin Williams Wynn, Connolly ac Evans, a’r Is-gapteiniaid Delmé Radcliffe, Anstruther, Syr William Young a Butler, a bu farw’r adjiwtant Applewhaite o’i glwyfau ddeuddydd yn ddiweddarach. Lladdwyd y Rhingyll-Uwchgapten Jones a saith a deugain o filwyr eraill; at ei gilydd lladdwyd neu clwyfwyd 211 o’r gatrawd.[[cite:b3k-alma-bm]]",
        "Codwyd cofeb dros fedd y swyddogion yn y Crimea. Gartref, cododd boneddigion Cymru £1,892 i anrhydeddu ymddygiad y gatrawd yn Alma, a neilltuwyd yr arian yn Gronfa Alma, i weddwon ac amddifaid ei milwyr.[[cite:b3k-alma-bm]]",
    ],
)


# ---------------------------------------------------------------- Inkerman, 1854
_c("b3k-ink-dwb", ("DWB: Hugh Rowlands", "Y Bywgraffiadur: Hugh Rowlands"),
   "ROWLANDS, Sir HUGH (1828–1909), general, and the first Welshman to be awarded the Victoria Cross",
   ("William Alister Williams, Dictionary of Welsh Biography, National Library of Wales, 2001",
    "William Alister Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 2001"),
   "Born in 1828 at Plastirion, Llanrug, Caernarfonshire, son of John and Elizabeth Rowlands, of a family that claimed descent "
   "from Bleddyn ap Cynfyn and from Dafydd, brother of Llywelyn ap Gruffudd; educated at Beaumaris Grammar School; at 21 "
   "bought a commission in the 41st Foot, the Welch Regiment; captain of the Grenadier Company in the Crimea; first saw action "
   "at the Alma; at Inkerman on 5 November he was severely wounded in the arm and was later awarded the Victoria Cross, the "
   "first Welshman to be so decorated; served through the siege and both attacks on the Redan, being nominated again for the "
   "VC; Knight of the Legion of Honour and of the Medjidie; an officer asked to name the one person who did more than any other "
   "in the war named Hugh Rowlands of the 41st; Caernarfon gave him a civic reception and a Sword of Honour in the castle; in "
   "1865 he commanded the Welch Regiment; he died on 1 August 1909 and was buried at Llanrug.",
   "Ganwyd yn 1828 ym Mhlastirion, Llanrug, Sir Gaernarfon, mab John ac Elizabeth Rowlands, o deulu a hawliai ddisgyn o Fleddyn "
   "ap Cynfyn ac o Ddafydd, brawd Llywelyn ap Gruffudd; addysgwyd yn Ysgol Ramadeg Biwmares; yn 21 oed prynodd gomisiwn yn y "
   "41ain Troedfilwyr, y Gatrawd Gymreig; capten y Cwmni Grenadwyr yn y Crimea; gwelodd frwydr gyntaf yn Alma; yn Inkerman ar 5 "
   "Tachwedd fe’i clwyfwyd yn ddrwg yn ei fraich a dyfarnwyd Croes Victoria iddo wedyn, y Cymro cyntaf i’w derbyn; gwasanaethodd "
   "drwy’r gwarchae a’r ddau ymosodiad ar y Redan, a’i enwebu eto am y Groes; Marchog y Lleng Anrhydedd a’r Medjidie; pan ofynnwyd i "
   "swyddog enwi’r un a wnaeth fwy na neb yn y rhyfel, enwodd Hugh Rowlands o’r 41ain; rhoddodd Caernarfon dderbyniad dinesig a "
   "Chleddyf Anrhydedd iddo yn y castell; yn 1865 bu’n bennaeth y Gatrawd Gymreig; bu farw ar 1 Awst 1909 a’i gladdu yn Llanrug.",
   "https://biography.wales/article/s3-ROWL-HUG-1828")
_c("b3k-ink-bb", ("British Battles", "British Battles"), "Battle of Inkerman", BB_BY,
   "‘The Soldier’s Battle’, fought in the Crimean fog on 5 November 1854; Soimonoff and Pauloff with 42,000 men and 134 guns "
   "struck the British Second Division of 2,700 men and 12 guns (the 41st, 47th, 49th, 30th, 55th and 95th) on Home Ridge; the "
   "church bells of Sevastopol rang at dawn; British pickets met the columns in the fog; Pennefather sent every unit forward; "
   "the Minié rifle outranged the Russian muskets and worked in the wet; the 30th held the Barrier on the post road; five "
   "Russian battalions were assailed by the British 41st under Brigadier Adams, advancing in extended order, and their fire "
   "drove the column back to the Tchernaya; Adams held the Sandbag Battery with 700 men against 7,000, the ground changing hands "
   "several times; French reinforcements helped turn the day; Hamley: the Russians ‘seemed to melt from the lost field’; British "
   "casualties 2,357, French 929, Russian 12,000; the 41st lost 11 officers and 156 men, the 23rd 2 officers and 38 men; twelve "
   "Victoria Crosses; a storm on 14 November wrecked the camps and ships; the 41st Regiment later became the Welch Regiment and "
   "now the Royal Welsh.",
   "‘Brwydr y Milwyr’, a ymladdwyd yn niwl y Crimea ar 5 Tachwedd 1854; trawodd Soimonoff a Pauloff â 42,000 o wŷr a 134 o ynnau "
   "Ail Adran Prydain o 2,700 o wŷr a 12 gwn (y 41ain, 47ain, 49ain, 30ain, 55ain a’r 95ain) ar Home Ridge; canodd clychau "
   "Sevastopol ar doriad gwawr; cyfarfu gwylwyr Prydain â’r colofnau yn y niwl; anfonodd Pennefather bob uned ymlaen; cyrhaeddai "
   "reiffl Minié ymhellach na mwsgedi Rwsia a gweithiai yn y gwlyb; daliodd y 30ain y Barrier ar y ffordd bost; ymosododd y 41ain "
   "dan y Brigadydd Adams, gan symud ymlaen yn wasgaredig, ar bum bataliwn Rwsiaidd, a gyrrodd eu tân y golofn yn ôl i afon "
   "Tchernaya; daliodd Adams y Sandbag Battery â 700 o wŷr yn erbyn 7,000, a’r tir yn newid dwylo sawl gwaith; helpodd milwyr "
   "Ffrainc i droi’r dydd; Hamley: ‘ymddangosai’r Rwsiaid fel petaent yn toddi o’r maes coll’; colledion Prydain 2,357, Ffrainc "
   "929, Rwsia 12,000; collodd y 41ain 11 swyddog a 156 o wŷr, y 23ain 2 swyddog a 38 o wŷr; deuddeg Croes Victoria; drylliodd "
   "storm ar 14 Tachwedd y gwersylloedd a’r llongau; daeth y 41ain yn Gatrawd Gymreig ac yn awr yn Gymry Brenhinol.",
   "https://britishbattles.com/crimean-war/battle-of-inkerman/")

LONG["inkerman1854"] = dict(
    people=[],
    refs=REFS,
    en=[
        "Inkerman, fought in thick fog on the heights above Sevastopol on 5 November 1854, is called ‘the soldiers’ battle’, because in the mist the fight was carried by battalions, companies and small parties of men, each left to its own courage. The 41st Regiment, later the Welch Regiment, was in the thick of it, and one of its captains, Hugh Rowlands of Llanrug, became the first Welshman to win the Victoria Cross.[[cite:b3k-ink-bb,b3k-ink-dwb]]",
        "## A captain from Caernarfonshire",
        "Hugh Rowlands was born in 1828 at Plastirion, Llanrug, near Caernarfon. His family claimed descent from Bleddyn ap Cynfyn, king of Powys, and from Dafydd, brother of Llywelyn ap Gruffudd, and had lived around Caernarfon for nearly two hundred years. He went to school at Beaumaris, and at twenty-one he took a commission in the 41st Foot, the Welch Regiment.[[cite:b3k-ink-dwb]]",
        "He served with the regiment in Ireland, the Ionian Islands and Malta, and in 1854 sailed with it to the war against Russia. He commanded its grenadier company in the landing in the Crimea, and first came under fire at the Alma.[[cite:b3k-ink-dwb]]",
        "## Morning in the fog",
        "By November the British and French were laying siege to Sevastopol, with too few men both to hold the siege lines and to face the Russian field army. Before dawn on Sunday 5 November the Russians came out in great strength, some 42,000 men and 134 guns under Generals Soimonoff and Pauloff, while all the church bells of Sevastopol rang. The blow fell on the British Second Division on Home Ridge, only 2,700 men and twelve guns, and the 41st was one of its six regiments.[[cite:b3k-ink-bb]]",
        "The morning was thick with fog, hanging in the gullies and ravines. The British pickets met the Russian columns in the mist, and Brigadier Pennefather, commanding the division, sent every unit forward to fight. The British had the Minié rifle, which fired further and truer than the Russian muskets and kept working in the wet.[[cite:b3k-ink-bb]]",
        "## The 41st and the Sandbag Battery",
        "When General Pauloff’s 15,000 men came down the post road, the fighting gathered round two places: a wall across the road called the Barrier, and an empty gun position on the slope above the river called the Sandbag Battery. Five Russian battalions came on beside the road. The 41st, under Brigadier Adams, went at them in extended order, and their fire drove the whole column back to the banks of the Tchernaya river.[[cite:b3k-ink-bb]]",
        "Adams then held the Sandbag Battery with 700 men, with the Guards beside him, against an attack by 7,000. The ground changed hands again and again as the fighting surged up and down the hillside, until at last fresh British and French troops arrived and the Russian attacks were all driven back. ‘The Russians, when hopeless of success,’ wrote the soldier-historian Hamley, ‘seemed to melt from the lost field.’[[cite:b3k-ink-bb]]",
        "Around the Barrier and the Sandbag Battery the ground was heaped with the fallen. The British lost 2,357 men killed, wounded or taken that day, and the Russians some 12,000. The 41st lost eleven officers and 156 men, among the heaviest losses of any regiment of the line; the Royal Welch Fusiliers, who also fought there, lost two officers and thirty-eight men.[[cite:b3k-ink-bb]]",
        "## The first Welsh Victoria Cross",
        "Twelve Victoria Crosses were won at Inkerman.[[cite:b3k-ink-bb]] One went to Captain Hugh Rowlands, who was severely wounded in the arm in the battle. He was the first Welshman to receive the Cross.[[cite:b3k-ink-dwb]]",
        "He fought on through the long siege and in both attacks on the Redan, and was put forward for the Victoria Cross a second time, though the rules then allowed only one. When one officer was asked to name the man who had done more than any other in the whole war, he named Hugh Rowlands of the 41st. Coming home, Rowlands was given a civic welcome by the people of Caernarfon and a Sword of Honour in the castle. In 1865 he commanded the Welch Regiment itself, and he rose to be a general. He died in 1909 and lies in the churchyard at Llanrug.[[cite:b3k-ink-dwb]]",
    ],
    cy=[
        "Gelwir Inkerman, a ymladdwyd mewn niwl trwchus ar yr uchelfannau uwchben Sevastopol ar 5 Tachwedd 1854, yn ‘frwydr y milwyr’, oherwydd yn y niwl cariwyd y frwydr gan fataliynau, cwmnïau a mintai fechain o wŷr, pob un wedi’i adael i’w ddewrder ei hun. Roedd y 41ain Gatrawd, y Gatrawd Gymreig yn ddiweddarach, yng nghanol y frwydr, a daeth un o’i chapteiniaid, Hugh Rowlands o Lanrug, y Cymro cyntaf i ennill Croes Victoria.[[cite:b3k-ink-bb,b3k-ink-dwb]]",
        "## Capten o Sir Gaernarfon",
        "Ganwyd Hugh Rowlands yn 1828 ym Mhlastirion, Llanrug, ger Caernarfon. Hawliai ei deulu ddisgyn o Fleddyn ap Cynfyn, brenin Powys, ac o Ddafydd, brawd Llywelyn ap Gruffudd, a buont yn byw o gwmpas Caernarfon ers bron i ddau gan mlynedd. Aeth i’r ysgol ym Miwmares, ac yn un ar hugain oed cymerodd gomisiwn yn y 41ain Troedfilwyr, y Gatrawd Gymreig.[[cite:b3k-ink-dwb]]",
        "Gwasanaethodd gyda’r gatrawd yn Iwerddon, Ynysoedd Ionia a Malta, ac yn 1854 hwyliodd gyda hi i’r rhyfel yn erbyn Rwsia. Arweiniai ei chwmni grenadwyr yn y glaniad yn y Crimea, a daeth dan dân gyntaf yn Alma.[[cite:b3k-ink-dwb]]",
        "## Bore yn y niwl",
        "Erbyn Tachwedd roedd Prydain a Ffrainc yn gwarchae ar Sevastopol, heb ddigon o wŷr i ddal llinellau’r gwarchae ac i wynebu byddin faes Rwsia hefyd. Cyn y wawr ddydd Sul 5 Tachwedd daeth y Rwsiaid allan yn eu nerth, tua 42,000 o wŷr a 134 o ynnau dan y Cadfridogion Soimonoff a Pauloff, tra canai holl glychau eglwysi Sevastopol. Disgynnodd yr ergyd ar Ail Adran Prydain ar Home Ridge, dim ond 2,700 o wŷr a deuddeg gwn, ac roedd y 41ain yn un o’i chwe chatrawd.[[cite:b3k-ink-bb]]",
        "Roedd y bore’n drwch o niwl, yn hongian yn y ceunentydd a’r hafnau. Cyfarfu gwylwyr Prydain â cholofnau Rwsia yn y niwl, ac anfonodd y Brigadydd Pennefather, a arweiniai’r adran, bob uned ymlaen i ymladd. Roedd gan y Prydeinwyr reiffl Minié, a saethai ymhellach ac yn gywirach na mwsgedi Rwsia ac a ddaliai i weithio yn y gwlyb.[[cite:b3k-ink-bb]]",
        "## Y 41ain a’r Sandbag Battery",
        "Pan ddaeth 15,000 o wŷr y Cadfridog Pauloff i lawr y ffordd bost, crynhodd yr ymladd o gwmpas dau le: mur ar draws y ffordd a elwid y Barrier, a safle gynnau gwag ar y llethr uwchben yr afon a elwid y Sandbag Battery. Daeth pum bataliwn Rwsiaidd ymlaen wrth ochr y ffordd. Aeth y 41ain, dan y Brigadydd Adams, amdanynt yn wasgaredig, a gyrrodd eu tân y golofn gyfan yn ôl i lannau afon Tchernaya.[[cite:b3k-ink-bb]]",
        "Yna daliodd Adams y Sandbag Battery â 700 o wŷr, gyda’r Gwarchodlu wrth ei ochr, yn erbyn ymosodiad gan 7,000. Newidiodd y tir ddwylo dro ar ôl tro wrth i’r ymladd ymchwyddo i fyny ac i lawr y llethr, nes o’r diwedd i filwyr ffres o Brydain a Ffrainc gyrraedd a gyrru holl ymosodiadau Rwsia’n ôl. ‘Ymddangosai’r Rwsiaid, wedi colli pob gobaith,’ ysgrifennodd y milwr a’r hanesydd Hamley, ‘fel petaent yn toddi o’r maes coll.’[[cite:b3k-ink-bb]]",
        "O gwmpas y Barrier a’r Sandbag Battery roedd y tir yn bentyrrau o’r rhai a syrthiodd. Collodd Prydain 2,357 o wŷr yn farw, wedi’u clwyfo neu wedi’u dal y diwrnod hwnnw, a Rwsia tua 12,000. Collodd y 41ain un ar ddeg o swyddogion a 156 o wŷr, ymhlith colledion trymaf unrhyw gatrawd linell; collodd y Ffiwsilwyr Brenhinol Cymreig, a ymladdodd yno hefyd, ddau swyddog a thri deg wyth o wŷr.[[cite:b3k-ink-bb]]",
        "## Croes Victoria gyntaf Cymru",
        "Enillwyd deuddeg Croes Victoria yn Inkerman.[[cite:b3k-ink-bb]] Aeth un i’r Capten Hugh Rowlands, a glwyfwyd yn ddrwg yn ei fraich yn y frwydr. Ef oedd y Cymro cyntaf i dderbyn y Groes.[[cite:b3k-ink-dwb]]",
        "Ymladdodd ymlaen drwy’r gwarchae hir ac yn y ddau ymosodiad ar y Redan, a’i enwebu am Groes Victoria eilwaith, er mai dim ond un a ganiatâi’r rheolau bryd hynny. Pan ofynnwyd i un swyddog enwi’r gŵr a wnaeth fwy na neb arall yn yr holl ryfel, enwodd Hugh Rowlands o’r 41ain. Wrth ddod adref cafodd Rowlands groeso dinesig gan bobl Caernarfon a Chleddyf Anrhydedd yn y castell. Yn 1865 bu’n bennaeth ar y Gatrawd Gymreig ei hun, a chododd i fod yn gadfridog. Bu farw yn 1909 ac mae’n gorwedd ym mynwent Llanrug.[[cite:b3k-ink-dwb]]",
    ],
)


# ---------------------------------------------------------------- The Great Redan, 1855
_c("b3k-redan-cary", ("Cary & McCance, 1923", "Cary a McCance, 1923"), CARY2_T + ", pp. 92–97 (1855)", CARY2_BY,
   "On 7 June 1855 the Quarries 400 yards before the Redan were taken; Major Herbert with a party of the 23rd lay in a dip of "
   "the ground and fired into the flank of a Russian column moving against the Quarries, and was mentioned in Lord Raglan’s "
   "dispatch; on 18 June the 23rd’s supports under Lt-Col Lysons were held back, Lysons being wounded; Lieutenant W. Owen was "
   "mortally wounded by a shell in the advanced trench on 29 June; Privates Wm. Brown and Thomas Symonds brought in a wounded "
   "corporal of the 97th under fire and were given £3 each; the regimental order for 8 September: parade at a quarter before "
   "nine in coatees, black trousers and forage caps, every man’s water-bottle full; the French took the Malakoff at noon; the "
   "storming parties crossed 285 yards to the Redan, carried the salient angle and were stopped; Codrington ordered Lysons to "
   "take a wing of the regiment against the Redan’s right flank; five companies jumped the parapet and advanced in line, the "
   "young officers waving their swords in front; grape and canister from the flank and musketry from the parapet stopped them "
   "at the re-entering angle; Lysons wounded in the thigh near the ditch; fourteen officers out of eighteen hit and over "
   "ninety-seven men; some men crossed the ditch and died fighting on the parapet; Assistant-Surgeon Sylvester went out to dress "
   "the wounds of the adjutant, Lieutenant Dyneley, in a cave under the Russian works, and Captain Drewe, Corporal Shields and "
   "Privates Aherne, Taylor, Green and Kennedy carried him in at dusk, Private Thomas Harris having stayed with him; Sylvester "
   "and Shields won the Victoria Cross; killed Lieutenant R. H. Somerville, 4 sergeants, 2 corporals and 35 privates; wounded "
   "Lysons, 3 captains, 10 subalterns (among them L. O’Connor; Poole, Dyneley, Beck and Holden died), 13 sergeants, 2 drummers, "
   "5 corporals and 123 privates; 23 missing; that night the Russians left the south side and Sevastopol fell; SEVASTOPOL added "
   "to the colours on 3 October; ‘Redan Lysons’; Shields later received the Legion of Honour and the names of the four "
   "privates were entered in the regimental records to be remembered each 8 September.",
   "Ar 7 Mehefin 1855 cipiwyd y Quarries 400 llath o flaen y Redan; gorweddodd yr Uwchgapten Herbert gyda mintai o’r 23ain mewn "
   "pant a thanio i ystlys colofn Rwsiaidd a âi yn erbyn y Quarries, a’i enwi yn neges yr Arglwydd Raglan; ar 18 Mehefin ataliwyd "
   "cefnogwyr y 23ain dan yr Is-gyrnol Lysons, a chlwyfwyd Lysons; clwyfwyd yr Is-gapten W. Owen yn farwol gan siel yn y ffos "
   "flaen ar 29 Mehefin; daeth y Preifatiaid Wm. Brown a Thomas Symonds â chorporal clwyfedig o’r 97ain i mewn dan dân a chael £3 "
   "yr un; gorchymyn y gatrawd ar gyfer 8 Medi: parêd am chwarter i naw mewn coatees, trowsus du a chapiau, a photel ddŵr pob gŵr "
   "yn llawn; cipiodd y Ffrancod y Malakoff am hanner dydd; croesodd y partïon ymosod 285 llath at y Redan, cipio’r ongl allan a’u "
   "hatal; gorchmynnodd Codrington i Lysons arwain asgell o’r gatrawd yn erbyn ystlys dde’r Redan; neidiodd pum cwmni dros y "
   "parapet a mynd ymlaen mewn llinell, a’r swyddogion ifanc yn chwifio’u cleddyfau o’u blaen; ataliwyd hwy wrth yr ongl fewn gan "
   "rawnshot a thun o’r ystlys a mwsgedau o’r parapet; clwyfwyd Lysons yn ei glun ger y ffos; trawyd pedwar ar ddeg o ddeunaw "
   "swyddog a thros naw deg saith o wŷr; croesodd rhai’r ffos a marw’n ymladd ar y parapet; aeth y Cynorthwy-lawfeddyg Sylvester "
   "allan i drin clwyfau’r adjiwtant, yr Is-gapten Dyneley, mewn ogof dan amddiffynfeydd Rwsia, a chariodd y Capten Drewe, y "
   "Corporal Shields a’r Preifatiaid Aherne, Taylor, Green a Kennedy ef i mewn gyda’r hwyr, wedi i’r Preifat Thomas Harris aros "
   "gydag ef; enillodd Sylvester a Shields Groes Victoria; lladdwyd yr Is-gapten R. H. Somerville, 4 rhingyll, 2 gorporal a 35 o "
   "filwyr; clwyfwyd Lysons, 3 chapten, 10 is-swyddog (yn eu plith L. O’Connor; bu farw Poole, Dyneley, Beck a Holden), 13 "
   "rhingyll, 2 ddrymiwr, 5 corporal a 123 o filwyr; 23 ar goll; y noson honno gadawodd y Rwsiaid yr ochr ddeheuol a syrthiodd "
   "Sevastopol; ychwanegwyd SEVASTOPOL at y lliwiau ar 3 Hydref; ‘Redan Lysons’; derbyniodd Shields y Lleng Anrhydedd wedyn a "
   "chofnodwyd enwau’r pedwar preifat yng nghofnodion y gatrawd i’w cofio bob 8 Medi.",
   CARY2)
_c("b3k-redan-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 202–207 (1855)", BM_BY,
   "The orders for the assault of 8 September: the Light and 2nd Divisions to share the duty because they had held the "
   "approaches to the Redan for months; a covering party, a ladder party of picked men (100 of the 97th under Major Wellsford), "
   "a storming party and a working party, with the rest of the brigade in support; the account of the 23rd’s advance from the "
   "fifth parallel, the fire from the flank and the parapet, and fourteen officers out of eighteen hit.",
   "Y gorchmynion ar gyfer ymosodiad 8 Medi: yr Adran Ysgafn a’r 2il Adran i rannu’r gwaith am eu bod wedi dal y ffyrdd at y Redan "
   "am fisoedd; parti gorchudd, parti ysgolion o wŷr dethol (100 o’r 97ain dan yr Uwchgapten Wellsford), parti ymosod a pharti "
   "gwaith, a gweddill y frigâd wrth gefn; hanes y 23ain yn mynd ymlaen o’r bumed gyfochrog, y tân o’r ystlys a’r parapet, a "
   "phedwar ar ddeg o ddeunaw swyddog wedi’u taro.",
   BM)

LONG["redan1855"] = dict(
    people=[],
    refs=REFS,
    en=[
        "On 8 September 1855 the Royal Welch Fusiliers went over the parapet of the trenches before Sevastopol and advanced in line against the Great Redan, one of the strongest works of the Russian defences. Fourteen of their eighteen officers were hit. That night the Russians left the city, and the long siege was over.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "## The summer in the trenches",
        "All through the summer of 1855 the 23rd held the trenches facing the Redan. On 7 June, when the allies stormed the Quarries four hundred yards in front of it, Major Herbert of the 23rd, holding an advanced trench, saw a Russian column forming to win them back. He laid his men down in a dip in the ground and, as the column passed, they poured their fire into its flank. Lord Raglan named him in his dispatch.[[cite:b3k-redan-cary]]",
        "Lieutenant Colonel Lysons was wounded in the attack of 18 June, and on 29 June a young officer, Lieutenant W. Owen, was mortally hit by a shell in the advanced trench. Week by week the trenches took their toll. Just before the last assault the general praised two privates of the 23rd, William Brown and Thomas Symonds, who went out under fire to bring in a badly wounded corporal of another regiment; each was given three pounds.[[cite:b3k-redan-cary]]",
        "## The order of the day",
        "The storming of the Redan was given to the Light and 2nd Divisions, because they had held the batteries and approaches against it for so many months and knew the ground. The regimental order was plain: the men were to parade at a quarter to nine ‘in coatees, black trousers, and forage caps, every man’s water-bottle to be quite full’.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "At noon the French rushed and took the Malakoff. Then the British went forward. The storming parties crossed 285 yards of open ground under heavy fire, reached the ditch, lowered their ladders and carried the point of the Redan, but there they were stopped.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "## Over the parapet",
        "General Codrington ordered Colonel Lysons to take out a wing of the Fusiliers against the right flank of the Redan. Five companies jumped over the parapet and advanced in line ‘in splendid style, all the young officers waving their swords in front and cheering on their men’. As they neared the angle of the work the fire became terrible: guns on the flank threw grape and canister into their faces, and Russian infantry fired down on them from the parapet. They could go no further.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "Lysons fell wounded close to the ditch. Fourteen officers out of eighteen were hit and more than ninety-seven men fell. Some of the Fusiliers got across the ditch and died fighting on the parapet; the few who were left fell back to the trenches.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "## Bringing in the adjutant",
        "The adjutant, Lieutenant Dyneley, was hit in the head and crawled into a hollow under the Russian works. Assistant Surgeon Sylvester went out under fire to dress his wounds, and Private Thomas Harris stayed with him the whole time. When the regiment was ordered back to camp, Captain Drewe, Corporal Robert Shields and Privates Michael Aherne, James Taylor, John Green and Thomas Kennedy asked to stay behind. At dusk they crossed the open ground under heavy fire and carried him back. Sylvester and Shields won the Victoria Cross.[[cite:b3k-redan-cary]]",
        "Dyneley died the next day. Lieutenant Somerville, four sergeants, two corporals and thirty-five privates were killed; Lysons, three captains, ten lieutenants and more than 140 men were wounded, and twenty-three were missing. Captain Poole and Lieutenants Beck and Holden also died of their wounds.[[cite:b3k-redan-cary]]",
        "That night great explosions and fires were seen in the town. The Russians had left the south side, and Sevastopol had fallen.[[cite:b3k-redan-cary]] The regiment added SEVASTOPOL to its colours, Lysons was known ever after as ‘Redan Lysons’, and the names of Taylor, Kennedy, Green and Aherne were written into the regiment’s records, so that ‘as each 8th of September comes round their gallant and devoted conduct will be remembered with pride’.[[cite:b3k-redan-cary]]",
    ],
    cy=[
        "Ar 8 Medi 1855 aeth y Ffiwsilwyr Brenhinol Cymreig dros barapet y ffosydd o flaen Sevastopol a symud ymlaen mewn llinell yn erbyn y Redan Mawr, un o gaerau cryfaf amddiffynfeydd Rwsia. Trawyd pedwar ar ddeg o’u deunaw swyddog. Y noson honno gadawodd y Rwsiaid y ddinas, a daeth y gwarchae hir i ben.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "## Yr haf yn y ffosydd",
        "Drwy gydol haf 1855 daliai’r 23ain y ffosydd gyferbyn â’r Redan. Ar 7 Mehefin, pan ymosododd y cynghreiriaid ar y Quarries bedwar can llath o’i flaen, gwelodd yr Uwchgapten Herbert o’r 23ain, a ddaliai ffos flaen, golofn Rwsiaidd yn ffurfio i’w hadennill. Gosododd ei wŷr i orwedd mewn pant yn y tir ac, wrth i’r golofn fynd heibio, taniasant i’w hystlys. Enwodd yr Arglwydd Raglan ef yn ei neges.[[cite:b3k-redan-cary]]",
        "Clwyfwyd yr Is-gyrnol Lysons yn ymosodiad 18 Mehefin, ac ar 29 Mehefin trawyd swyddog ifanc, yr Is-gapten W. Owen, yn farwol gan siel yn y ffos flaen. Wythnos ar ôl wythnos codai’r ffosydd eu toll. Ychydig cyn yr ymosodiad olaf canmolodd y cadfridog ddau breifat o’r 23ain, William Brown a Thomas Symonds, a aeth allan dan dân i ddod â chorporal o gatrawd arall, wedi’i glwyfo’n ddrwg, i mewn; cafodd pob un dair punt.[[cite:b3k-redan-cary]]",
        "## Gorchymyn y dydd",
        "Rhoddwyd yr ymosodiad ar y Redan i’r Adran Ysgafn a’r 2il Adran, am eu bod wedi dal y batrïau a’r ffyrdd ato am gynifer o fisoedd ac yn adnabod y tir. Roedd gorchymyn y gatrawd yn syml: roedd y dynion i ymgynnull am chwarter i naw ‘mewn coatees, trowsus du a chapiau, a photel ddŵr pob gŵr yn hollol lawn’.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "Am hanner dydd rhuthrodd y Ffrancod a chipio’r Malakoff. Yna aeth y Prydeinwyr ymlaen. Croesodd y partïon ymosod 285 llath o dir agored dan dân trwm, cyrraedd y ffos, gostwng eu hysgolion a chipio pig y Redan, ond yno fe’u hataliwyd.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "## Dros y parapet",
        "Gorchmynnodd y Cadfridog Codrington i’r Cyrnol Lysons arwain asgell o’r Ffiwsilwyr yn erbyn ystlys dde’r Redan. Neidiodd pum cwmni dros y parapet a mynd ymlaen mewn llinell ‘yn wych, a’r holl swyddogion ifanc yn chwifio’u cleddyfau o’u blaen ac yn calonogi eu gwŷr’. Wrth nesáu at ongl y gaer aeth y tân yn ofnadwy: taflai gynnau ar yr ystlys rawnshot a thun i’w hwynebau, a thaniai gwŷr traed Rwsia i lawr arnynt o’r parapet. Ni allent fynd ymhellach.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "Syrthiodd Lysons wedi’i glwyfo’n agos at y ffos. Trawyd pedwar ar ddeg o ddeunaw swyddog a syrthiodd dros naw deg saith o wŷr. Croesodd rhai o’r Ffiwsilwyr y ffos a marw’n ymladd ar y parapet; ciliodd yr ychydig a oedd ar ôl i’r ffosydd.[[cite:b3k-redan-cary,b3k-redan-bm]]",
        "## Dod â’r adjiwtant i mewn",
        "Trawyd yr adjiwtant, yr Is-gapten Dyneley, yn ei ben a chropian i bant dan amddiffynfeydd Rwsia. Aeth y Cynorthwy-lawfeddyg Sylvester allan dan dân i drin ei glwyfau, ac arhosodd y Preifat Thomas Harris gydag ef yr holl amser. Pan orchmynnwyd y gatrawd yn ôl i’r gwersyll, gofynnodd y Capten Drewe, y Corporal Robert Shields a’r Preifatiaid Michael Aherne, James Taylor, John Green a Thomas Kennedy gael aros ar ôl. Gyda’r hwyr croesasant y tir agored dan dân trwm a’i gario’n ôl. Enillodd Sylvester a Shields Groes Victoria.[[cite:b3k-redan-cary]]",
        "Bu farw Dyneley drannoeth. Lladdwyd yr Is-gapten Somerville, pedwar rhingyll, dau gorporal a thri deg pump o filwyr; clwyfwyd Lysons, tri chapten, deg is-gapten a thros 140 o wŷr, ac roedd tri ar hugain ar goll. Bu farw’r Capten Poole a’r Is-gapteiniaid Beck a Holden hefyd o’u clwyfau.[[cite:b3k-redan-cary]]",
        "Y noson honno gwelwyd ffrwydradau mawr a thanau yn y dref. Roedd y Rwsiaid wedi gadael yr ochr ddeheuol, a Sevastopol wedi syrthio.[[cite:b3k-redan-cary]] Ychwanegodd y gatrawd SEVASTOPOL at ei lliwiau, adwaenid Lysons byth wedyn fel ‘Redan Lysons’, ac ysgrifennwyd enwau Taylor, Kennedy, Green ac Aherne yng nghofnodion y gatrawd, fel y ‘cofir eu hymddygiad dewr ac ymroddedig gyda balchder bob tro y daw’r 8fed o Fedi’.[[cite:b3k-redan-cary]]",
    ],
)


# ---------------------------------------------------------------- Lucknow, 1857
_c("b3k-luck-cary", ("Cary & McCance, 1923", "Cary a McCance, 1923"), CARY2_T + ", pp. 107–111 (1857)", CARY2_BY,
   "The companies went from Calcutta by bullock train to Allahabad in October 1857, one company left at Benares; Captain "
   "Norton’s company went with Captain Peel’s Naval Brigade and held the camp at Fatehpur; Lt-Col S. Wells and Lt-Col R. Pratt "
   "brought the companies up to join Sir Colin Campbell’s relief force, joining its rear-guard on 14 November; with two and a "
   "half companies of the 82nd they formed the 5th Brigade under Brigadier D. Russell; on 16 November the Secundra Bagh, a "
   "loopholed enclosure about 120 yards square, was stormed while the 5th Brigade waited under fire nearby; on the 17th the "
   "Fusiliers held two thatched barrack buildings and a mud-walled village, and a trench by the barracks; Russell severely "
   "wounded, Biddulph killed, Hale led the attack on the hospital; Lt-Col Crawford’s letter of 25 November: on 18 November "
   "Lieutenant Hackett of the 23rd called for volunteers and, with Lieutenant Harrington, Gunners John Ford and John Williams, "
   "crossed the road under heavy fire and brought in a badly wounded corporal of the 23rd, Band Boy George Monger staying with "
   "the wounded man the whole time and bringing in his rifle; Hackett and Monger won the Victoria Cross (London Gazette, 12 "
   "April 1859), Hackett also for cutting down the thatch of a bungalow under fire; at midnight on 22 November the garrison of "
   "the Residency withdrew through the lines; Lieutenants Monsell and Williamson of the 23rd were sent to the Commander-in-Chief "
   "to report when the garrison had passed; No. 4 company, which had held its trench five days and nights, withdrew file by "
   "file; ‘the utter silence and quiet observed by officers and men were beyond all praise’; one shot was fired; the brigade "
   "reached La Martinière soon after 1 a.m.; losses 3 killed and Lieutenant Henderson and 18 men wounded; the women, children, "
   "sick and wounded were carried safely across the Ganges by 30 November.",
   "Aeth y cwmnïau o Calcutta mewn trên ychen i Allahabad yn Hydref 1857, ac un cwmni’n aros yn Benares; aeth cwmni’r Capten "
   "Norton gyda Brigâd Lyngesol y Capten Peel a dal y gwersyll yn Fatehpur; daeth yr Is-gyrnol S. Wells a’r Is-gyrnol R. Pratt â’r "
   "cwmnïau i fyny i ymuno â llu achub Syr Colin Campbell, gan ymuno â’i warchodlu cefn ar 14 Tachwedd; gyda dau gwmni a hanner "
   "o’r 82ain ffurfiasant y 5ed Frigâd dan y Brigadydd D. Russell; ar 16 Tachwedd cymerwyd y Secundra Bagh, lloc â thyllau saethu "
   "tua 120 llath ysgwâr, tra arhosai’r 5ed Frigâd dan dân gerllaw; ar yr 17eg daliodd y Ffiwsilwyr ddau adeilad barics â "
   "thoeau gwellt a phentref â muriau pridd, a ffos ger y barics; clwyfwyd Russell yn ddrwg, lladdwyd Biddulph, arweiniodd Hale yr "
   "ymosodiad ar yr ysbyty; llythyr yr Is-gyrnol Crawford, 25 Tachwedd: ar 18 Tachwedd galwodd yr Is-gapten Hackett o’r 23ain am "
   "wirfoddolwyr ac, gyda’r Is-gapten Harrington a’r Gynwyr John Ford a John Williams, croesodd y ffordd dan dân trwm a dod â "
   "chorporal o’r 23ain, wedi’i glwyfo’n ddrwg, i mewn, a’r Bachgen Band George Monger yn aros gyda’r clwyfedig yr holl amser ac yn "
   "dod â’i reiffl i mewn; enillodd Hackett a Monger Groes Victoria (London Gazette, 12 Ebrill 1859), Hackett hefyd am dorri "
   "to gwellt byngalo dan dân; am hanner nos 22 Tachwedd tynnodd garsiwn y Residency yn ôl drwy’r llinellau; anfonwyd yr "
   "Is-gapteiniaid Monsell a Williamson o’r 23ain at y Prif Gadlywydd i adrodd pan fyddai’r garsiwn wedi mynd heibio; tynnodd "
   "cwmni Rhif 4, a ddaliasai ei ffos bum diwrnod a phum noson, yn ôl fesul gŵr; ‘roedd y distawrwydd llwyr a gadwodd y "
   "swyddogion a’r dynion y tu hwnt i bob canmoliaeth’; taniwyd un ergyd; cyrhaeddodd y frigâd La Martinière yn fuan wedi 1 y "
   "bore; colledion 3 yn farw a’r Is-gapten Henderson a 18 o wŷr wedi’u clwyfo; cludwyd y gwragedd, y plant, y cleifion a’r "
   "clwyfedigion yn ddiogel dros afon Ganges erbyn 30 Tachwedd.",
   CARY2)
_c("b3k-luck-bm", ("Broughton-Mainwaring, 1889", "Broughton-Mainwaring, 1889"), BM_T + ", pp. 215–218 (1857)", BM_BY,
   "The people of Chester placed a stained-glass window in St Mary’s Church, Chester, in memory of the officers and men of the "
   "Royal Welch Fusiliers who fell in the Crimea; the Queen sent the regiment a goat to replace the one that had died in the "
   "Crimea; in 1857 the regiment left England in three divisions for China, Lieutenant Luke O’Connor being kept back to "
   "receive the Victoria Cross from the Queen in person; at the Cape on 7 August Lt-Col Wells learned of the outbreak in India "
   "and the Governor, Sir George Grey, sent the Cleopatra on to Calcutta; Colonel Pratt’s division heard the news only at "
   "Singapore; the Cleopatra anchored off Calcutta on 18 September.",
   "Gosododd pobl Caer ffenestr liw yn Eglwys y Santes Fair, Caer, er cof am swyddogion a gwŷr y Ffiwsilwyr Brenhinol Cymreig a "
   "syrthiodd yn y Crimea; anfonodd y Frenhines afr i’r gatrawd yn lle’r un a fu farw yn y Crimea; yn 1857 gadawodd y gatrawd Loegr "
   "mewn tair adran am Tsieina, a’r Is-gapten Luke O’Connor yn aros ar ôl i dderbyn Croes Victoria gan y Frenhines ei hun; yn y "
   "Penrhyn ar 7 Awst clywodd yr Is-gyrnol Wells am yr helynt yn India ac anfonodd y Llywodraethwr, Syr George Grey, y Cleopatra "
   "ymlaen i Calcutta; dim ond yn Singapore y clywodd adran y Cyrnol Pratt y newydd; angorodd y Cleopatra ger Calcutta ar 18 Medi.",
   BM)

LONG["lucknow1857"] = dict(
    people=[],
    refs=REFS,
    en=[
        "In November 1857 the Royal Welch Fusiliers marched with Sir Colin Campbell’s force to Lucknow, in northern India, to bring out the garrison of the Residency and the women, children, sick and wounded who had been shut up there. Two of the regiment, Lieutenant Thomas Hackett and the band boy George Monger, won the Victoria Cross for saving a wounded comrade under fire.[[cite:b3k-luck-cary]]",
        "## Bound for China",
        "The regiment had come home from the Crimea with honour. The people of Chester placed a stained-glass window in St Mary’s Church in memory of the Fusiliers who fell there, and the Queen herself sent the regiment a new goat to replace the one that had died in the war.[[cite:b3k-luck-bm]]",
        "In the summer of 1857 the 23rd sailed for China in three ships. Lieutenant Luke O’Connor, the sergeant who had carried the colour at the Alma, stayed behind to receive the Victoria Cross from the Queen in person.[[cite:b3k-luck-bm]] At the Cape of Good Hope on 7 August the headquarters ship, the Cleopatra, met the news that a great rising had broken out in India, and the Governor sent her straight on to Calcutta. The first ship heard the news only at Singapore.[[cite:b3k-luck-bm]]",
        "## Up country",
        "From Calcutta the companies went up country by bullock train to Allahabad in October. One company went on with Captain Peel’s Naval Brigade and held the camp at Fatehpur; the rest, under Lieutenant Colonels Wells and Pratt, hurried on to join the Commander-in-Chief, Sir Colin Campbell, catching up with the rear-guard of his relief force on 14 November. With part of the 82nd Regiment they formed the 5th Brigade.[[cite:b3k-luck-cary]]",
        "On 16 November the Secundra Bagh, a high-walled, loopholed enclosure some 120 yards square, was stormed. The 5th Brigade waited close by for orders, under fire, and lost men as it waited. Next day it was sent up the road on the left of the line, and the Fusiliers held two long thatched barrack buildings, a mud-walled village and a trench, under fire that never stopped.[[cite:b3k-luck-cary]]",
        "## Hackett and Monger",
        "On the evening of 18 November a corporal of the 23rd lay badly wounded in the open ground outside the bungalow of Brigadier Russell, the brigade commander. Lieutenant Hackett called for volunteers. Lieutenant Harrington of the artillery and two gunners, John Ford and John Williams, came forward at once. They crossed the road under heavy musket fire and brought the corporal in. With them went the band boy George Monger, who stayed beside the wounded man the whole time and carried in his rifle.[[cite:b3k-luck-cary]]",
        "‘It was a gallant act,’ wrote the artillery colonel who saw it, ‘and in my opinion, deserving of good reward.’ Hackett and Monger were both awarded the Victoria Cross. Hackett’s citation also praised him for climbing onto the roof of a bungalow under heavy fire to cut away its thatch before it could be set alight.[[cite:b3k-luck-cary]]",
        "## The silent withdrawal",
        "The plan was to bring the whole garrison out of the Residency at midnight on 22 November, through the lines of the relief force. Two officers of the 23rd, Lieutenants Monsell and Williamson, were sent to the Commander-in-Chief to tell him when the garrison had passed. The Fusiliers were among the last to hold the front. No. 4 company, which had held its trench for five days and nights, drew back file by file, covered by No. 7 and No. 2.[[cite:b3k-luck-cary]]",
        "The night was dark and very still. ‘The utter silence and quiet observed by officers and men were beyond all praise,’ the regimental record says. A single shot passed over No. 7 company in the dark, and nothing more. The brigade was safe at La Martinière soon after one in the morning, and the garrison was out.[[cite:b3k-luck-cary]]",
        "The regiment lost three men killed, and Lieutenant Henderson and eighteen men were wounded. By 30 November the women, children, sick and wounded of Lucknow had been carried safely across the Ganges.[[cite:b3k-luck-cary]]",
    ],
    cy=[
        "Yn Nhachwedd 1857 gorymdeithiodd y Ffiwsilwyr Brenhinol Cymreig gyda llu Syr Colin Campbell i Lucknow, yng ngogledd India, i ddod â garsiwn y Residency allan, a’r gwragedd, y plant, y cleifion a’r clwyfedigion a fu’n gaeth yno. Enillodd dau o’r gatrawd, yr Is-gapten Thomas Hackett a’r bachgen band George Monger, Groes Victoria am achub cymrawd clwyfedig dan dân.[[cite:b3k-luck-cary]]",
        "## Am Tsieina",
        "Roedd y gatrawd wedi dod adref o’r Crimea gydag anrhydedd. Gosododd pobl Caer ffenestr liw yn Eglwys y Santes Fair er cof am y Ffiwsilwyr a syrthiodd yno, ac anfonodd y Frenhines ei hun afr newydd i’r gatrawd yn lle’r un a fu farw yn y rhyfel.[[cite:b3k-luck-bm]]",
        "Yn haf 1857 hwyliodd y 23ain am Tsieina mewn tair llong. Arhosodd yr Is-gapten Luke O’Connor, y rhingyll a gariodd y lliw yn Alma, ar ôl i dderbyn Croes Victoria gan y Frenhines ei hun.[[cite:b3k-luck-bm]] Ym Mhenrhyn Gobaith Da ar 7 Awst clywodd llong y pencadlys, y Cleopatra, fod gwrthryfel mawr wedi torri allan yn India, ac anfonodd y Llywodraethwr hi’n syth ymlaen i Calcutta. Dim ond yn Singapore y clywodd y llong gyntaf y newydd.[[cite:b3k-luck-bm]]",
        "## I fyny’r wlad",
        "O Calcutta aeth y cwmnïau i fyny’r wlad mewn trên ychen i Allahabad yn Hydref. Aeth un cwmni ymlaen gyda Brigâd Lyngesol y Capten Peel a dal y gwersyll yn Fatehpur; brysiodd y gweddill, dan yr Is-gyrnoliaid Wells a Pratt, ymlaen i ymuno â’r Prif Gadlywydd, Syr Colin Campbell, gan ddal i fyny â gwarchodlu cefn ei lu achub ar 14 Tachwedd. Gyda rhan o’r 82ain Gatrawd ffurfiasant y 5ed Frigâd.[[cite:b3k-luck-cary]]",
        "Ar 16 Tachwedd cymerwyd y Secundra Bagh, lloc â muriau uchel a thyllau saethu tua 120 llath ysgwâr. Arhosai’r 5ed Frigâd gerllaw am orchmynion, dan dân, a cholli gwŷr wrth aros. Drannoeth anfonwyd hi i fyny’r ffordd ar chwith y llinell, a daliodd y Ffiwsilwyr ddau adeilad barics hir â thoeau gwellt, pentref â muriau pridd a ffos, dan dân di-baid.[[cite:b3k-luck-cary]]",
        "## Hackett a Monger",
        "Noswaith 18 Tachwedd gorweddai corporal o’r 23ain wedi’i glwyfo’n ddrwg ar y tir agored y tu allan i fyngalo’r Brigadydd Russell, pennaeth y frigâd. Galwodd yr Is-gapten Hackett am wirfoddolwyr. Daeth yr Is-gapten Harrington o’r magnelwyr a dau gynnwr, John Ford a John Williams, ymlaen ar unwaith. Croesasant y ffordd dan dân mwsgedau trwm a dod â’r corporal i mewn. Gyda hwy aeth y bachgen band George Monger, a arhosodd wrth ochr y clwyfedig yr holl amser a chario’i reiffl i mewn.[[cite:b3k-luck-cary]]",
        "‘Roedd yn weithred ddewr,’ ysgrifennodd cyrnol y magnelwyr a’i gwelodd, ‘ac yn fy marn i’n haeddu gwobr dda.’ Dyfarnwyd Croes Victoria i Hackett a Monger ill dau. Canmolodd dyfyniad Hackett ef hefyd am ddringo ar do byngalo dan dân trwm i dorri ei wellt ymaith cyn y gellid ei roi ar dân.[[cite:b3k-luck-cary]]",
        "## Yr encil distaw",
        "Y cynllun oedd dod â’r holl garsiwn allan o’r Residency am hanner nos ar 22 Tachwedd, drwy linellau’r llu achub. Anfonwyd dau swyddog o’r 23ain, yr Is-gapteiniaid Monsell a Williamson, at y Prif Gadlywydd i ddweud wrtho pan fyddai’r garsiwn wedi mynd heibio. Roedd y Ffiwsilwyr ymhlith yr olaf i ddal y ffrynt. Tynnodd cwmni Rhif 4, a ddaliasai ei ffos am bum diwrnod a phum noson, yn ôl fesul gŵr, dan gysgod Rhif 7 a Rhif 2.[[cite:b3k-luck-cary]]",
        "Roedd y nos yn dywyll ac yn llonydd iawn. ‘Roedd y distawrwydd llwyr a gadwodd y swyddogion a’r dynion y tu hwnt i bob canmoliaeth,’ medd cofnod y gatrawd. Aeth un ergyd dros gwmni Rhif 7 yn y tywyllwch, a dim mwy. Roedd y frigâd yn ddiogel yn La Martinière yn fuan wedi un y bore, a’r garsiwn allan.[[cite:b3k-luck-cary]]",
        "Collodd y gatrawd dri gŵr yn farw, a chlwyfwyd yr Is-gapten Henderson a deunaw o wŷr. Erbyn 30 Tachwedd roedd gwragedd, plant, cleifion a chlwyfedigion Lucknow wedi’u cludo’n ddiogel dros afon Ganges.[[cite:b3k-luck-cary]]",
    ],
)
