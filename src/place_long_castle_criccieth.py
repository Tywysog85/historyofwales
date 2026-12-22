"""Castell Cricieth: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "cricieth"
(places3.py), so the page is place-cricieth.html. The new sources for the whole Cricieth set (the castle, Gruffudd ap
Llywelyn Fawr, Sir Hywel y Fwyall) are all kept here, prefix cr-. The older keys (lp-, g19-, g23-, g46-, g77-, b3h-,
ca-, ha- ...) stay where they were and are reused."""
from person_long_common import src

LONG, CITES = {}, {}

_LL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_MORRIS = "https://archive.org/stream/welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt"
_BRUT1 = ("https://historyofwales.cymru/en/library/brut-tywysogion-1201-1240", "https://historyofwales.cymru/cy/llyfrgell/brut-tywysogion-1201-1240")
_BRUT2 = ("https://historyofwales.cymru/en/library/brut-tywysogion-1241-1282", "https://historyofwales.cymru/cy/llyfrgell/brut-tywysogion-1241-1282")
_BRUT_BY = ("The Red Book of Hergest text with John Williams ab Ithel’s translation (1860); History of Wales library",
            "Testun Llyfr Coch Hergest gyda chyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales")
_LL_BY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


def _brut(key, years, urls, note):
    CITES[key] = dict(short=("Brut y Tywysogion", "Brut y Tywysogion"), t=f"Brut y Tywysogion ({years})", by=_BRUT_BY,
                      note=note, url=urls[0], url_cy=urls[1], lang="en")


_brut("cr-brut-1239", "the years 1238 and 1239", _BRUT1, (
    "1238: on the morrow of the feast of St Luke all the princes of Wales swore fidelity to Dafydd son of Llywelyn at Strata "
    "Florida, and he took from his brother Gruffudd Arwystli, Ceri, Cyfeiliog, Mawddwy, Mochnant and Caereinion, leaving him "
    "only the cantref of Llŷn; 1239: ‘David, son of Llywelyn, seized his brother Gruffudd, breaking the compact with him, and "
    "imprisoned him and his son at Cricciaeth’ (in the Welsh, ‘ac y carcharawd ef aeuab Ygrugyeith’).",
    "1238: drannoeth gŵyl Luc efengylydd tyngodd holl dywysogion Cymru ffyddlondeb i Ddafydd ap Llywelyn yn Ystrad Fflur, a "
    "dug ef oddi ar ei frawd Gruffudd Arwystli, Ceri, Cyfeiliog, Mawddwy, Mochnant a Chaereinion, heb adael iddo ddim ond "
    "cantref Llŷn; 1239: ‘ac y delis Dauyd ab Llywelyn Ruffud y vrawt gan dorri aruoll ac ef, ac y carcharawd ef aeuab "
    "Ygrugyeith’."))
_brut("cr-brut-1241", "the years 1241, 1244 and 1248", _BRUT2, (
    "1241: the king gathered an army to subdue the princes of Wales, fortified the castle of Diserth, took hostages from "
    "Dafydd son of Llywelyn, and cited him to London before the council, ‘and he was to bring with him his brother Gruffudd, "
    "and all the prisoners that were with him in the prison of the king, to London’; 1244: Gruffudd son of Llywelyn tried to "
    "escape from the Tower by a rope that broke; 1248: the abbots of Strata Florida and Aberconwy brought his body from "
    "London to Aberconwy.",
    "1241: casglodd y brenin lu i ddarostwng tywysogion Cymru, cadarnhaodd gastell Diserth, cymerodd wystlon gan Ddafydd ap "
    "Llywelyn a’i wysio i Lundain gerbron y cyngor, ‘a dwyn ygyt ac ef Ruffud y urawt, ar holl garcharoryon a oed y gyt ac ef "
    "ygkarchar’; 1244: ceisiodd Gruffudd ap Llywelyn ddianc o’r Tŵr ar raff a dorrodd; 1248: dug abadau Ystrad Fflur ac "
    "Aberconwy ei gorff o Lundain i Aberconwy."))

CITES["cr-lloyd-686"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 686–687", *_LL_BY,
    ("Llywelyn had an older son, Gruffudd, born before his marriage, who under Welsh law might fairly claim to share his "
     "father’s lands with his younger brother; he was the son of a Welsh mother, Tangwystl, daughter of Llywarch the Red of "
     "Rhos, and this and ‘his fiery and enterprising spirit’ made him a popular hero; Llywelyn never wavered in his "
     "determination that Dafydd should succeed to the whole, and won recognition of Dafydd from the English government in "
     "1220, the pope in 1222 and the magnates of Wales in 1226; Llywelyn first gave Gruffudd Meirionnydd and Ardudwy, but "
     "recalled the gift in 1221; in 1223 Gruffudd commanded forces acting for Llywelyn in Ystrad Tywi; in 1228 his father "
     "held him in Degannwy, and he stayed there for the next six years; note: the first mention of Gruffudd is as a hostage "
     "of King John from 1211 to 1215.",
     "Roedd gan Lywelyn fab hŷn, Gruffudd, a aned cyn ei briodas, a allai hawlio dan gyfraith Cymru gyfran o diroedd ei dad "
     "gyda’i frawd iau; mab i fam Gymreig oedd ef, Tangwystl ferch Llywarch Goch o Ros, ac fe’i gwnaed yn arwr poblogaidd gan "
     "hynny a chan ei ‘ysbryd tanllyd a mentrus’; ni siglodd Llywelyn yn ei fwriad mai Dafydd a gâi’r cyfan, a chafodd "
     "gydnabyddiaeth i Ddafydd gan lywodraeth Lloegr yn 1220, y pab yn 1222 a mawrion Cymru yn 1226; rhoddodd Llywelyn "
     "Feirionnydd ac Ardudwy i Ruffudd i ddechrau, ond eu cymryd yn ôl yn 1221; yn 1223 arweiniai Gruffudd luoedd dros "
     "Lywelyn yn Ystrad Tywi; yn 1228 cadwodd ei dad ef yn Negannwy, ac yno y bu am chwe blynedd; nodyn: fel gwystl yn "
     "nwylo’r Brenin John o 1211 hyd 1215 y sonnir gyntaf am Ruffudd."), url=_LL)

CITES["cr-lloyd-692"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 692–694", *_LL_BY,
    ("Llywelyn was growing old, and a slight paralytic stroke added to the burden of his years; in 1234 Gruffudd was "
     "released and received half of Llŷn; his behaviour giving satisfaction, this was later greatly increased, so that by 1238 he held the whole cantref and a large share of Powys, "
     "where his father seemingly meant him to follow Gwenwynwyn; on 19 October 1238 all the princes of Wales met at Strata "
     "Florida and swore fealty to Dafydd as heir; Dafydd then took Gruffudd’s lands in Powys, leaving him only Llŷn, and the "
     "next year ‘imprisoned Gruffydd and his son Owain in Criccieth, and thus made himself undisputed master of North "
     "Wales’; Llywelyn died on 11 April 1240 at Aberconwy, where he had taken the monastic habit; the Cistercian annalist "
     "called him ‘that great Achilles the Second’, and Einion the Weak (Einion Wan) mourned him as the true lord of the land, "
     "now lord of nought but the piled-up stones of his seven-foot grave; Lloyd follows the Welsh annals and chronicle in dating the imprisonment "
     "1239, though Matthew Paris places it after Llywelyn’s death; Bishop Richard of Bangor was perhaps the only one ready "
     "to make much of Gruffudd’s claims in 1240.",
     "Roedd Llywelyn yn heneiddio, a strôc ysgafn yn ychwanegu at faich ei flynyddoedd; yn 1234 rhyddhawyd Gruffudd a "
     "chafodd hanner Llŷn; gan ei fod yn rhoi bodlonrwydd, ehangwyd hyn yn fawr wedyn, fel erbyn 1238 daliai’r cantref cyfan a chyfran fawr o Bowys, lle "
     "bwriadai ei dad, mae’n debyg, iddo ddilyn Gwenwynwyn; ar 19 Hydref 1238 cyfarfu holl dywysogion Cymru yn Ystrad Fflur "
     "a thyngu llw i Ddafydd fel etifedd; yna cymerodd Dafydd diroedd Gruffudd ym Mhowys gan adael iddo Lŷn yn unig, a’r "
     "flwyddyn wedyn carcharodd Ruffudd a’i fab Owain yng Nghricieth a’i wneud ei hun yn feistr diamheuol ar Wynedd; bu "
     "farw Llywelyn ar 11 Ebrill 1240 yn Aberconwy, lle cymerasai abid mynach; galwodd yr analydd Sistersaidd ef yn ‘yr "
     "Achilles mawr hwnnw, yr ail’, a galarodd Einion Wan amdano fel gwir arglwydd y wlad, heb fod bellach yn arglwydd ar "
     "ddim ond cerrig pentyrrog ei fedd saith troedfedd; dilyn Lloyd yr anales a’r brut wrth ddyddio’r carcharu i 1239, er bod Matthew Paris yn ei "
     "osod wedi marw Llywelyn; efallai mai’r Esgob Richard o Fangor yn unig a oedd yn barod i bwyso achos Gruffudd yn 1240."),
    url=_LL)

CITES["cr-lloyd-695"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 694–700", *_LL_BY,
    ("Dafydd had the support of Ednyfed Fychan; on 15 May 1240 at Gloucester he was knighted, did homage for Gwynedd and wore "
     "the talaith; some of the princes later took up Gruffudd’s cause; on 12 August 1241 at Shrewsbury Henry III granted the "
     "petition of Gruffudd’s wife that, if he were freed, he should have his due share of Gwynedd; the summer of 1241 was one "
     "of remarkable drought, so that marshes dried and rivers became fordable; on 29 August Dafydd made terms at Gwern Eigron "
     "on the Elwy; the hardest term was that Gruffudd, with his son Owain and the other companions of his captivity, should "
     "be delivered to the king; Gruffudd ‘only exchanged a Welsh for an English prison’; his confinement in the Tower was "
     "lightened by a liberal royal allowance and the companionship of his wife; the king held in him a popular rival who "
     "could at any time be sent into Wales.",
     "Roedd Ednyfed Fychan o blaid Dafydd; ar 15 Mai 1240 yng Nghaerloyw cafodd ei urddo’n farchog, gwnaeth wrogaeth am "
     "Wynedd a gwisgo’r dalaith; yn ddiweddarach cymerodd rhai o’r tywysogion blaid Gruffudd; ar 12 Awst 1241 yn Amwythig "
     "caniataodd Harri III gais gwraig Gruffudd y câi ef, o’i ryddhau, ei gyfran deg o Wynedd; bu haf 1241 yn haf o sychder "
     "rhyfeddol, a sychodd y corsydd a gellid rhydio’r afonydd; ar 29 Awst daeth Dafydd i delerau yng Ngwern Eigron ar lan "
     "Elwy; y teler caletaf oedd bod Gruffudd, gyda’i fab Owain a’i gyd-garcharorion eraill, i’w drosglwyddo i’r brenin; "
     "‘newid carchar Cymreig am un Seisnig’ yn unig a wnaeth Gruffudd; ysgafnhawyd ei gaethiwed yn y Tŵr gan lwfans brenhinol "
     "hael a chwmni ei wraig; roedd gan y brenin ynddo wrthwynebydd poblogaidd y gellid ei anfon i Gymru unrhyw bryd."), url=_LL)

CITES["cr-lloyd-702"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 702–703", *_LL_BY,
    ("After Gruffudd’s death in 1244, Henry III tried the expedient of releasing Owain the Red, the eldest son of the dead "
     "Gruffudd, and sending him to Wales in the hope that he might win followers away from Dafydd; it proved altogether "
     "ineffective.",
     "Wedi marw Gruffudd yn 1244, rhoddodd Harri III gynnig ar ryddhau Owain Goch, mab hynaf Gruffudd, a’i anfon i Gymru yn "
     "y gobaith y denai ddilynwyr oddi wrth Ddafydd; ni thyciodd ddim."), url=_LL)

CITES["cr-lloyd-725"] = _s(
    "Lloyd, History of Wales", "Lloyd, Hanes Cymru",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 725–726", *_LL_BY,
    ("The year 1259 saw no lessening of Llywelyn’s greatness, and he marked it by a new assertion of his authority as prince "
     "of Wales: on 28 May Maredudd ap Rhys, who had fallen into his hands, was formally tried by his peers in a council held "
     "in Arwystli, convicted of treason to his lord and imprisoned; ‘He languished in Cricieth Castle until Christmas’, when "
     "Llywelyn released him on receiving as pledges his eldest son and his two castles of Dinefwr and Newcastle Emlyn.",
     "Ni welodd 1259 leihad ym mawredd Llywelyn, a nododd y flwyddyn drwy ddatgan ei awdurdod fel tywysog Cymru o’r newydd: "
     "ar 28 Mai profwyd Maredudd ap Rhys, a oedd wedi syrthio i’w ddwylo, yn ffurfiol gan ei gymheiriaid mewn cyngor yn "
     "Arwystli, ei gael yn euog o frad yn erbyn ei arglwydd a’i garcharu; bu yng Nghastell Cricieth hyd y Nadolig, pan "
     "ryddhaodd Llywelyn ef ar gael yn wystlon ei fab hynaf a’i ddau gastell, Dinefwr a’r Castell Newydd yn Emlyn."), url=_LL)

CITES["cr-bradley-62"] = _s(
    "Bradley, Owen Glyndwr", "Bradley, Owen Glyndwr",
    "Owen Glyndwr and the Last Struggle for Welsh Independence (1901), pp. 62–63",
    "A. G. Bradley, G. P. Putnam’s Sons, 1901", "A. G. Bradley, G. P. Putnam’s Sons, 1901",
    ("Gruffudd, the elder son of Llywelyn, was the popular candidate; Dafydd stripped him of his lands and held him in "
     "Criccieth Castle; all Wales protested, and the bishop of Bangor went so far as to excommunicate Dafydd; Henry came to "
     "the March with a strong army; Gruffudd was released from Criccieth, ‘but only to be transferred to the Tower of "
     "London’.",
     "Gruffudd, mab hynaf Llywelyn, oedd dewis y bobl; dug Dafydd ei diroedd oddi arno a’i gadw yng Nghastell Cricieth; "
     "protestiodd Cymru gyfan, ac aeth esgob Bangor mor bell ag ysgymuno Dafydd; daeth Harri i’r Mers â byddin gref; "
     "rhyddhawyd Gruffudd o Gricieth, ‘ond dim ond i’w symud i Dŵr Llundain’."),
    url="https://archive.org/stream/owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

CITES["cr-morris-1283"] = _s(
    "Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I",
    "The Welsh Wars of Edward I (1901), pp. 196–200 and 219",
    "J. E. Morris, Clarendon Press, 1901", "J. E. Morris, Clarendon Press, 1901",
    ("In the war budget, 809 men were paid for ‘Carnarvon and Criccieth, 1283’; in the Pipe Roll accounts Criccieth cost "
     "£332 against £8,167 for Harlech; Criccieth, Harlech, Dolwyddelan and Bere ‘were old Welsh "
     "fortresses’, and the ring of posts round Snowdon became all-important; in November 1283, on the north coast of "
     "Cardigan Bay, Edward made Criccieth, Harlech and Bere free boroughs, and entrusted Criccieth to William de Leyburn, "
     "with £100 and thirty men; by 1293 Walter Haket held Criccieth.",
     "Yng nghyllideb y rhyfel talwyd 809 o wŷr am ‘Gaernarfon a Chricieth, 1283’; yng nghyfrifon y Rholiau Pib costiodd "
     "Cricieth £332, yn erbyn £8,167 am Harlech; roedd Cricieth, Harlech, Dolwyddelan a’r Bere ‘yn hen gaerau Cymreig’, ac "
     "aeth y cylch o gaerau o gwmpas Eryri’n hollbwysig; ym mis Tachwedd 1283, ar arfordir gogleddol Bae Ceredigion, "
     "gwnaeth Edward Gricieth, Harlech a’r Bere yn fwrdeistrefi rhydd, a rhoi Cricieth yng ngofal William de Leyburn, gyda "
     "£100 a deg ar hugain o wŷr; erbyn 1293 Walter Haket a ddaliai Gricieth."), url=_MORRIS)

CITES["cr-morris-1295"] = _s(
    "Morris, Welsh Wars of Edward I", "Morris, Welsh Wars of Edward I",
    "The Welsh Wars of Edward I (1901), chapter VII, pp. 253, 259–260, 263, 265 and 268",
    "J. E. Morris, Clarendon Press, 1901", "J. E. Morris, Clarendon Press, 1901",
    ("p. 253: the castles held out as long as provisions could be brought by ship, ‘the enormous importance of sea power’; "
     "pp. 259–260: between January and April 1295 expeditions were sent to relieve Criccieth and Harlech; Robert de "
     "Staundon, the justiciar, was cut off from England except by sea, with only the garrisons, the English settlers of the "
     "small towns of Criccieth and Harlech, and six Irish and nine Welsh horse; Robert Hacket was sub-constable of "
     "Criccieth; Richard de Havering’s ship and three barges from Ireland, with provisions and crossbow bolts, discharged "
     "at Criccieth on 3 and 11 April; at Criccieth there were also thirty carcasses of beef and 109 of mutton in store; "
     "p. 263: the Welsh who had pressed upon Criccieth and Harlech melted away before the English advance; p. 265: in July "
     "1295 John de Havering found that Robert Hacket had thirty-six men at Criccieth, five of them citizens of the English "
     "town and only two Welsh, and Englishwomen were registered ‘on the strength’ of the garrison; p. 268: in 1296 the "
     "constable of Criccieth had ten crossbowmen and twenty foot.",
     "t. 253: daliodd y cestyll allan cyhyd ag y gellid dwyn bwyd atynt mewn llong, ‘pwysigrwydd enfawr grym y môr’; "
     "tt. 259–260: rhwng Ionawr ac Ebrill 1295 anfonwyd teithiau i achub Cricieth a Harlech; roedd Robert de Staundon, yr "
     "ustus, wedi’i dorri i ffwrdd o Loegr ond ar y môr, gyda’r garsiynau’n unig, ymsefydlwyr Seisnig trefi bach Cricieth a "
     "Harlech, a chwech o farchogion Gwyddelig a naw Cymreig; Robert Hacket oedd is-gwnstabl Cricieth; dadlwythodd llong a "
     "thri bad Richard de Havering o Iwerddon, gyda bwyd a bolltau bwa croes, yng Nghricieth ar 3 ac 11 Ebrill; roedd yng "
     "Nghricieth hefyd ddeg ar hugain o garcasau eidion a 109 o rai cig dafad wrth gefn; t. 263: toddodd y Cymry a fu’n "
     "pwyso ar Gricieth a Harlech ymaith o flaen byddin Lloegr; t. 265: ym mis Gorffennaf 1295 cafodd John de Havering fod "
     "gan Robert Hacket dri deg chwech o wŷr yng Nghricieth, pump ohonynt yn ddinasyddion y dref Seisnig a dau’n unig yn "
     "Gymry, a chofrestrwyd gwragedd o Saeson ar restr y garsiwn; t. 268: yn 1296 roedd gan gwnstabl Cricieth ddeg o wŷr bwa "
     "croes ac ugain o wŷr traed."), url=_MORRIS)

CITES["cr-pennant"] = _s(
    "Pennant, Tours in Wales", "Pennant, Tours in Wales",
    "Tours in Wales, vol. II, pp. 363–366 (‘Crickaeth’ and ‘Pwllheli’)",
    "Thomas Pennant, edited by John Rhys, H. Humphreys, Caernarvon, 1883", "Thomas Pennant, golygwyd gan John Rhŷs, H. Humphreys, Caernarfon, 1883",
    ("Crickaeth, a poor borough town; its castle is seated on a round hill jutting far into the sea, the isthmus crossed for "
     "defence by two deep ditches; on each side of the entrance a great round tower; an irregular court with the remains of "
     "a square tower, and beyond it another court with two more square towers on the verge of the rock; the insides of the "
     "two round towers are square, so that all the towers were probably square at first; they look so like Dolwyddelan that "
     "Pennant had ‘no doubt but that this fortress was founded by a Welsh prince’, and that Edward I did no more than case "
     "the towers; Edward made William de Leybourn constable at £100 a year to keep thirty men, ten of them crossbowmen, a "
     "chaplain, a surgeon, a carpenter and a mason; ‘our boasted countryman’ Sir Hywel y Fwyall, of the line of Collwyn ap "
     "Tangno, was constable; he attended the Black Prince at Poitiers and ‘as we say, was the person who took the French "
     "king prisoner’; the prince made him constable, knighted him and ordered a mess of meat served daily before his "
     "pole-axe, which he bore in his arms, and then given to the poor; eight yeomen guarded the mess at eightpence a day, "
     "continued as yeomen of the crown until the reign of Elizabeth; p. 366: the Black Prince made Pwllheli a free borough by a "
     "charter given at Caernarvon, in compliment to Nigel de Loryng, on whom he had bestowed Pwllheli and Nefyn for his great "
     "service in Gascony, and particularly at the battle of Poitiers.",
     "Crickaeth, bwrdeistref dlawd; saif ei chastell ar fryn crwn sy’n ymestyn ymhell i’r môr, a’r gwddf tir wedi’i dorri gan "
     "ddwy ffos ddofn i’w amddiffyn; o boptu’r fynedfa mae tŵr crwn mawr; cwrt afreolaidd ag olion tŵr sgwâr, a thu hwnt "
     "iddo gwrt arall â dau dŵr sgwâr arall ar ymyl y graig; mae tu mewn y ddau dŵr crwn yn sgwâr, felly mae’n debyg mai "
     "sgwâr oedd y tyrau i gyd ar y dechrau; maent mor debyg i Ddolwyddelan fel nad oedd gan Pennant ‘amheuaeth na sefydlwyd "
     "y gaer hon gan dywysog Cymreig’, ac na wnaeth Edward I fwy na gorchuddio’r tyrau; gwnaeth Edward William de Leybourn "
     "yn gwnstabl ar £100 y flwyddyn i gadw deg ar hugain o wŷr, deg ohonynt yn wŷr bwa croes, caplan, meddyg, saer coed a "
     "saer maen; bu ‘ein cydwladwr ymffrostgar’ Syr Hywel y Fwyall, o linach Collwyn ap Tangno, yn gwnstabl; aeth gyda’r "
     "Tywysog Du i Poitiers ac, ‘fel y dywedwn ni’, ef a gymerodd frenin Ffrainc yn garcharor; gwnaeth y tywysog ef yn "
     "gwnstabl, ei urddo’n farchog a gorchymyn gweini saig o gig bob dydd o flaen ei fwyell, a ddygai yn ei arfbais, a’i "
     "rhoi wedyn i’r tlodion; gwarchodai wyth iwmon y saig ar wyth geiniog y dydd, a pharhaodd y rhain yn iwmyn y goron hyd "
     "deyrnasiad Elisabeth; t. 366: gwnaeth y Tywysog Du Bwllheli yn fwrdeistref rydd drwy siarter a roddwyd yng "
     "Nghaernarfon, er mwyn Nigel de Loryng, y rhoesai Bwllheli a Nefyn iddo am ei wasanaeth mawr yng Ngasgwyn, ac yn "
     "enwedig ym mrwydr Poitiers."),
    url="https://archive.org/stream/toursinwales02penn/toursinwales02penn_djvu.txt")

CITES["cr-wynn"] = _s(
    "Wynn, History of the Gwydir Family", "Wynn, History of the Gwydir Family",
    "The History of the Gwydir Family, pp. 29–30 and 79–80",
    "Sir John Wynn of Gwydir (1553–1627); Woodall and Venables, Oswestry, 1878", "Syr John Wynn o Wydir (1553–1627); Woodall a Venables, Croesoswallt, 1878",
    ("Howell, brother of Ieuan ap Einion, ‘was knighted at the field of Poyctiers, and by our countrymen is reported to have "
     "taken the French King’; the prince gave him a mess of meat to be served daily before his battle-axe, given afterwards "
     "to the poor, ‘whereof he was called Sir Howell y fwyall’; he had the constableship of Criccieth Castle, the rent of the "
     "Dee mills at Chester and other offices and places of profit; eight yeomen attendants found at the king’s charge, "
     "later called yeomen of the crown, had eightpence a day and lasted till the beginning of Elizabeth’s reign; Serjeant "
     "Roberts of Hafod-y-bwch near Wrexham, at his beginning a yeoman of the crown, told Robert Turbridge of Caerfallen near "
     "Ruthin, who told Wynn, that by tradition in the king’s house their order began on that occasion; ‘the "
     "countrey people, grounding upon the songes, which say, that he bridled the French King, will have it, that he took the "
     "French King prisoner’, and Wynn adds that ‘the foot captaine is a brasen wall of the army, and may be said truly to "
     "winne the field’; the editor’s note quotes a manuscript in the British Museum that Hywel dismounted the French king, "
     "cutting off his horse’s head at one blow, and bore the arms of France with a battle-axe in bend sinister, and gives his "
     "pedigree as Hywel ap Gruffudd ap Hywel ap Maredudd ap Einion ap Gwgan ap Maredudd Goch ap Collwyn ap Tangno; another note "
     "says Hywel was also rhaglaw of Aberglaslyn and died between Michaelmas 1378 and Michaelmas 1382, from the ministers’ "
     "accounts; another says Hywel’s brother Einion ap Gruffudd was appointed sheriff of Caernarvonshire for three years "
     "from 1 October 1351, and Wynn says very many gentlemen of principal account in the county descended from Einion’s son "
     "Ieuan.",
     "Urddwyd Hywel, brawd Ieuan ab Einion, ‘yn farchog ar faes Poitiers’, ac yn ôl ein cydwladwyr ef a gymerodd frenin "
     "Ffrainc; rhoddodd y tywysog saig o gig iddo i’w gweini bob dydd o flaen ei fwyell ryfel, a’i rhoi wedyn i’r tlodion, ac "
     "felly y’i galwyd yn Syr Hywel y Fwyall; cafodd gwnstabliaeth Castell Cricieth, rhent melinau Dyfrdwy yng Nghaer a "
     "swyddi elw eraill; roedd wyth iwmon ar draul y brenin, a elwid wedyn yn iwmyn y goron, ar wyth geiniog y dydd hyd "
     "ddechrau teyrnasiad Elisabeth; dywedodd y Rhingyll Roberts o Hafod-y-bwch ger Wrecsam, a fu ar y dechrau’n iwmon y "
     "goron, wrth Robert Turbridge o Gaerfallen ger Rhuthun, a ddywedodd wrth Wynn, mai traddodiad tŷ’r brenin oedd mai ar yr "
     "achlysur hwnnw y dechreuodd eu hurdd; mynnai’r werin, ar sail y caneuon sy’n dweud iddo ffrwyno brenin Ffrainc, mai ef a’i "
     "daliodd, ac ychwanega Wynn fod capten y gwŷr traed yn ‘fur pres’ i’r fyddin ac y gellir dweud yn gywir mai ef sy’n "
     "ennill y maes; dyfynna nodyn y golygydd lawysgrif yn yr Amgueddfa Brydeinig fod Hywel wedi bwrw brenin Ffrainc o’i "
     "geffyl, gan dorri pen y ceffyl ag un ergyd, a’i fod yn dwyn arfau Ffrainc â bwyell ar draws, ac yn rhoi ei ach fel Hywel ap Gruffudd ap Hywel ap Maredudd ab "
     "Einion ap Gwgan ap Maredudd Goch ap Collwyn ap Tangno; dywed nodyn arall fod "
     "Hywel hefyd yn rhaglaw Aberglaslyn ac iddo farw rhwng Gŵyl Fihangel 1378 a Gŵyl Fihangel 1382, yn ôl cyfrifon y "
     "gweinidogion; dywed un arall i frawd Hywel, Einion ap Gruffudd, gael ei benodi’n siryf sir Gaernarfon am dair "
     "blynedd o 1 Hydref 1351, a dywed Wynn fod llawer iawn o fonheddwyr o bwys yn y sir yn disgyn o Ieuan fab Einion."),
    url="https://archive.org/stream/historyofgwydirf00wynn/historyofgwydirf00wynn_djvu.txt")

CITES["cr-wylie-1403"] = _s(
    "Wylie, Henry the Fourth", "Wylie, Henry the Fourth",
    "History of England under Henry the Fourth, vol. I (1884), pp. 342 and 432–433",
    "J. H. Wylie, Longmans, Green, 1884", "J. H. Wylie, Longmans, Green, 1884",
    ("p. 342: in 1403 the Prince of Wales had to keep garrisons in Conwy, Caernarfon, Criccieth and Harlech; Criccieth held "
     "six men-at-arms and fifty longbowmen at £416 14s. 2d. a year; the four garrisons, 51 men-at-arms and 220 longbowmen, cost "
     "£2,421 a year against 2,000 marks set aside; pp. 432–433: the besieged men of Harlech sent word ‘by a man of "
     "Criccieth’ to Conwy; by the opening of 1404 Cardigan, Aberystwyth, Lampeter, Harlech, Criccieth and Caernarfon "
     "‘remained closely blocked’, kept supplied by two Bristol captains, John Stevens and Thomas Saunders; ‘the Welsh and "
     "the French had complete control of the country, north and south’.",
     "t. 342: yn 1403 bu’n rhaid i Dywysog Cymru gadw garsiynau yng Nghonwy, Caernarfon, Cricieth a Harlech; yng Nghricieth "
     "roedd chwech o wŷr arfog a hanner cant o saethwyr bwa hir ar £416 14s. 2c. y flwyddyn; costiai’r pedwar garsiwn, 51 o wŷr arfog "
     "a 220 o saethwyr bwa hir, £2,421 y flwyddyn, yn erbyn 2,000 o farciau a neilltuwyd; tt. 432–433: anfonodd gwŷr Harlech dan "
     "warchae air ‘gyda gŵr o Gricieth’ i Gonwy; erbyn dechrau 1404 roedd Aberteifi, Aberystwyth, Llanbedr, Harlech, "
     "Cricieth a Chaernarfon dan warchae clòs, a dau gapten o Fryste, John Stevens a Thomas Saunders, yn eu cadw mewn bwyd; "
     "roedd gan y Cymry a’r Ffrancod reolaeth lwyr ar y wlad, yn y gogledd a’r de."),
    url="https://archive.org/stream/historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt")

CITES["cr-cadw-lp"] = _s(
    "Cadw", "Cadw",
    "The Castles of the Lords and Princes of Wales: Criccieth Castle",
    "Cadw, Welsh Government (leaflet, PDF)", "Cadw, Llywodraeth Cymru (taflen, PDF)",
    ("Begun by Llywelyn ap Iorwerth in the 1230s, the castle, with its sophisticated twin-towered gatehouse using up-to-date "
     "military technology, was a powerful statement of the prince’s power and authority as the premier native ruler in "
     "Wales; the earliest reference to it is in Brut y Tywysogyon, which records that Dafydd ap Llywelyn held his "
     "half-brother Gruffudd there in 1239; Llywelyn ap Gruffudd added the outer ward with its two substantial towers; after "
     "Edward I took it in 1283 there was a major campaign of repair and rebuilding, including the remodelling of the north "
     "tower so that a stone-throwing engine could be mounted on its roof; around 1359 Syr Hywel y Fwyall was appointed its "
     "first Welsh constable; it was besieged by the forces of Owain Glyndŵr in 1403 and later destroyed.",
     "Dechreuwyd y castell gan Lywelyn ab Iorwerth yn y 1230au, ac roedd ef, gyda’i borthdy dau dŵr soffistigedig a’i "
     "dechnoleg filwrol ddiweddaraf, yn ddatganiad grymus o rym ac awdurdod y tywysog fel prif reolwr brodorol Cymru; mae’r "
     "cyfeiriad cynharaf ato ym Mrut y Tywysogyon, sy’n cofnodi i Ddafydd ap Llywelyn gadw ei hanner brawd Gruffudd yno yn "
     "1239; ychwanegodd Llywelyn ap Gruffudd y ward allanol a’i dau dŵr sylweddol; wedi i Edward I ei gipio yn 1283 bu "
     "ymgyrch fawr o drwsio ac ailadeiladu, gan gynnwys ailwampio’r tŵr gogleddol er mwyn gosod peiriant taflu cerrig ar ei "
     "do; tua 1359 penodwyd Syr Hywel y Fwyall yn gwnstabl Cymreig cyntaf y castell; bu dan warchae lluoedd Owain Glyndŵr "
     "yn 1403 ac fe’i dinistriwyd wedyn."),
    url="https://cadw.gov.wales/sites/default/files/2019-04/97194_CastlesLordsPrincesWales.pdf")

CITES["cr-cadw-more"] = _s(
    "Cadw", "Cadw",
    "Castell Cricieth: Cricieth in medieval poetry",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    ("The best-known poem about the castle was written in the 14th century by Iolo Goch, celebrating ‘the bright fort high on "
     "a rock’ and the court of Syr Hywel y Fwyall; Hywel was one of the first Welshmen to be made constable of a castle in "
     "north Wales, and Iolo seems delighted that the castle is back in Welsh hands at last; he shows Sir Hywel and his "
     "golden-girdled wife giving hospitality while maidens weave bright silk in the great hall; Hywel was constable for more "
     "than twenty years until his death in 1381, long remembered as the heyday of the castle; after the attack by Owain "
     "Glyndŵr the poet Owain Waed Da wrote that the ‘creigiog fain caregog fur’ had fallen and the castle was useless.",
     "Ysgrifennwyd y gerdd enwocaf am y castell yn y 14eg ganrif gan Iolo Goch, yn dathlu’r ‘gaer olau uchel ar graig’ a "
     "llys Syr Hywel y Fwyall; roedd Hywel ymhlith y Cymry cyntaf i gael eu gwneud yn gwnstabl castell yn y gogledd, ac mae "
     "Iolo i’w weld wrth ei fodd fod y castell yn nwylo’r Cymry o’r diwedd; mae’n dangos Syr Hywel a’i wraig â’r gwregys aur "
     "yn rhoi croeso tra bo morynion yn gwehyddu sidan llachar yn y neuadd fawr; bu Hywel yn gwnstabl am dros ugain mlynedd "
     "hyd ei farw yn 1381, oes aur y castell yn y cof; wedi ymosodiad Owain Glyndŵr ysgrifennodd y bardd Owain Waed Da fod y "
     "‘creigiog fain caregog fur’ wedi syrthio a’r castell yn ddiwerth."),
    url="https://cadw.gov.wales/more-about-criccieth-castle")

CITES["cr-cadw-visit"] = _s(
    "Cadw", "Cadw",
    "Castell Cricieth: spectacular coastal castle built, and destroyed, by powerful Welsh princes",
    "Cadw, Welsh Government: places to visit", "Cadw, Llywodraeth Cymru: lleoedd i ymweld â nhw",
    ("Crowning its own rocky headland between two beaches, it commands views over the town and across the wide sweep of "
     "Cardigan Bay; Llywelyn ap Iorwerth created the immense gatehouse flanked by D-shaped towers, and Llywelyn ap Gruffudd "
     "added the outer ward, curtain walls and two new towers; Edward I equipped the north tower with a stone-throwing machine; "
     "it was still in English hands in 1404 when its towers were burnt red by Owain Glyndŵr, and without a garrison the town "
     "became entirely Welsh once more; postcode LL52 0DP; an exhibition within the monument, a video presentation and a gift "
     "shop; dogs on short leads on the ground floor; walking difficulty level 3, moderate; no designated parking, with spaces "
     "on the main street and a larger car park on the esplanade about 400 m away.",
     "Gan goroni ei bentir creigiog ei hun rhwng dau draeth, mae’n edrych dros y dref ac ar draws Bae Ceredigion; Llywelyn "
     "ab Iorwerth a gododd y porthdy anferth rhwng tyrau siâp D, ac ychwanegodd Llywelyn ap Gruffudd y ward allanol, y "
     "llenfuriau a dau dŵr newydd; gosododd Edward I beiriant taflu cerrig ar y tŵr gogleddol; roedd yn nwylo’r Saeson o hyd "
     "yn 1404 pan losgodd Owain Glyndŵr ei dyrau’n goch, a heb garsiwn daeth y dref yn gwbl Gymreig unwaith eto; cod post "
     "LL52 0DP; arddangosfa yn yr heneb, cyflwyniad fideo a siop; cŵn ar dennyn byr ar y llawr gwaelod; anhawster cerdded "
     "lefel 3, cymedrol; dim maes parcio penodol, ond lleoedd ar y stryd fawr a maes parcio mwy ar y promenâd tua 400 m i "
     "ffwrdd."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-cricieth")

CITES["cr-gsr-marwnad"] = _s(
    "Gwaith Rhisierdyn", "Gwaith Rhisierdyn",
    "Gwaith Sefnyn, Rhisierdyn, Gruffudd Fychan ap Gruffudd ab Ednyfed a Llywarch Bentwrch, poem 6, Marwnad Hywel ap Gruffudd o Eifionydd (pp. 65–68) and notes (pp. 99–101)",
    "Nerys Ann Jones and Erwain Haf Rheinallt (eds), Cyfres Beirdd yr Uchelwyr, University of Wales Centre for Advanced Welsh and Celtic Studies, 1995",
    "Nerys Ann Jones ac Erwain Haf Rheinallt (gol.), Cyfres Beirdd yr Uchelwyr, Canolfan Uwchefrydiau Cymreig a Cheltaidd Prifysgol Cymru, 1995",
    ("The elegy opens ‘Rhy-gudd llew arfrudd … / Yng nghongl gwyngor Beuno’, the lion is hidden in the corner of Beuno’s "
     "white choir, and the grave at Clynnog Fawr in Arfon is its refrain; it calls him ‘Eiddionydd lorf’, the pillar of "
     "Eifionydd, ‘Colofn Gwynedd’, ‘Cadr fab Gruffydd, gwawr Eiddionydd’ and ‘llorf Chwilog’; the poet compares Hywel’s "
     "eloquence to Aneirin’s and his own grief to the sorrow of Myrddin, and likens his patrons to Nudd, Clydno Eiddin and "
     "Cynon of the Old North and to the old heroes of the Welsh; the poem has four sections, a chain of thirteen "
     "englynion, toddeidiau, rhupunt and a closing englyn, its last word returning to its first; the notes say that "
     "Hywel, of a landed family that traced its descent to Collwyn ap Tangno, was knighted in 1355, made constable of "
     "Cricieth in 1359, died in 1381 and was buried in the church of Clynnog; the poem says little of his deeds in France "
     "and only hints at Cricieth; Henry Lewis suggested he may have left Cricieth for Chwilog, the old family home, shortly "
     "before his death; Gruffudd ap Maredudd’s elegy also says he lies ‘yn llawr eglwys Veuno’.",
     "Mae’r farwnad yn agor ‘Rhy-gudd llew arfrudd … / Yng nghongl gwyngor Beuno’, ac mae’r bedd yng Nghlynnog Fawr yn Arfon "
     "yn fyrdwn iddi; geilw ef yn ‘Eiddionydd lorf’, ‘Colofn Gwynedd’, ‘Cadr fab Gruffydd, gwawr Eiddionydd’ a ‘llorf Chwilog’; "
     "mae’r bardd yn cymharu huodledd Hywel â huodledd Aneirin a’i alar ei hun â thristwch Myrddin, ac yn cymharu ei "
     "noddwyr â Nudd, Clydno Eiddin a Chynon o’r Hen Ogledd ac â hen arwyr y Cymry; mae pedair adran i’r "
     "gerdd, cadwyn o dri englyn ar ddeg, toddeidiau, rhupunt ac englyn clo, a’i gair olaf yn cyrchu’r cyntaf; dywed y "
     "nodiadau fod Hywel, o deulu tiriog a olrheiniai ei ach i Gollwyn ap Tangno, wedi’i urddo’n farchog yn 1355, ei wneud yn "
     "gwnstabl Cricieth yn 1359, iddo farw yn 1381 a’i gladdu yn eglwys Clynnog; ychydig a ddywed y gerdd am ei gampau yn "
     "Ffrainc, a dim ond awgrym sydd am Gricieth; awgrymodd Henry Lewis iddo efallai adael Cricieth am Chwilog, hen gartref "
     "y teulu, ychydig cyn marw; dywed marwnad Gruffudd ap Maredudd hefyd ei fod yn gorwedd ‘yn llawr eglwys Veuno’."),
    url="https://repository.uwtsd.ac.uk/id/eprint/2527/")


LONG["cricieth"] = dict(
    en=[
        "Castell Cricieth stands on its own rocky headland between two beaches, looking out over the town and across the wide sweep of Cardigan Bay. It is a castle of the princes of Gwynedd. Llywelyn Fawr raised its great twin-towered gatehouse, his grandson Llywelyn ap Gruffudd made it larger, and in 1404 the men of Owain Glyndŵr burnt its towers red. This is its story, from the day the chronicle of the princes first names it to the day Turner painted it.[[cite:cr-cadw-visit,g23-cadw-cricieth,g23-tate-turner-criccieth]]",
        "|| Built by | Llywelyn Fawr, about 1230; enlarged by Llywelyn ap Gruffudd, about 1260–70[[cite:g23-cadw-cricieth]]",
        "|| First named | 1239, in Brut y Tywysogion[[cite:cr-cadw-lp,cr-brut-1239]]",
        "|| Commote | Eifionydd[[cite:lp-cricieth-coflein]]",
        "|| Taken | By Edward I, 1283; by Owain Glyndŵr, 1404[[cite:g23-cadw-cricieth,gl-ogs-1404]]",
        "|| Welsh constable | Sir Hywel y Fwyall, 1359–1381[[cite:cr-gsr-marwnad,cr-cadw-more]]",
        "|| Care | Cadw; in the care of the State since 1933[[cite:g23-cadw-cricieth]]",
        "## A rock between two beaches",
        "The castle stands on the summit of an isolated crag washed by the sea. It was built as the centre of the commote of Eifionydd and as a royal residence of the princes of Gwynedd.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]] Samuel Lewis, writing in 1849, saw that it guarded the passage over the sands of Traeth Mawr into Eryri.[[cite:g23-lewis-criccieth]] On the landward side, Thomas Pennant found the neck of the headland cut by two deep ditches for its defence.[[cite:cr-pennant]]",
        "The name is old, and it has been written in many ways. The chronicle of the princes writes it Crugyeith, the poet Einion ap Madog ap Rhahawd Crukyeith, and Pennant Crickaeth.[[cite:cr-brut-1239,gg-myv,cr-pennant]] Some read it as crug and aith, a pointed hill or mound, after the rock on which the castle stands; others as crug caeth, the narrow hill.[[cite:g73-lewis-criccieth,g23-morgan-placenames]]",
        "Eifionydd was the homeland of great families. Lewis wrote that at an early time Cricieth belonged to Ednyfed Fychan, lord of Cricieth and chief counsellor to Llywelyn Fawr, the ancestor of Henry VII.[[cite:t3a-lewis-criccieth]] A century later the castle’s most famous constable, Sir Hywel y Fwyall, would come from a branch of the same line.[[cite:g23-dwb-hywel-fwyall]]",
        "## Llywelyn Fawr’s castle",
        "The castle was begun by Llywelyn ab Iorwerth, Llywelyn Fawr, in the 1230s. Cadw calls its gatehouse sophisticated, built with the most up-to-date military skill of its day, and the whole castle a powerful statement of the prince’s power and authority as the first among the native rulers of Wales.[[cite:cr-cadw-lp]]",
        "Llywelyn’s castle was a walled court of many sides, about 35 metres by 30, on the crown of the rock. At its north end stood the great gatehouse, three storeys high, with a D-shaped tower on each side of the gate passage.[[cite:lp-cricieth-coflein,cr-cadw-visit]] A tower stood to the south-east, and a wall ran round the inner court.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]]",
        "This is how Cadw reads the stones today: the inner ward and its twin-towered gatehouse are Llywelyn Fawr’s, the outer ward is his grandson’s, and Edward I’s men later repaired and remodelled what the princes had built. Its form, in the words of its listing, is substantially Welsh.[[cite:g23-cadw-cricieth,cr-cadw-lp]]",
        "Thomas Pennant had come to the same mind long before. He saw that the insides of the two round towers were square, and that the towers looked so like those of Dolwyddelan that he had no doubt the fortress was founded by a Welsh prince, and that Edward did no more than case the towers.[[cite:cr-pennant]]",
        "## A son held at Cricieth",
        "The first time the castle appears in writing, it is as a prison for a prince. Llywelyn Fawr had two sons. Gruffudd, the elder, was born to Tangwystl, daughter of Llywarch Goch of Rhos, before his father’s marriage; Dafydd was the son of Llywelyn’s wife Joan, daughter of King John.[[cite:cr-lloyd-686,pm-gllew-dwb]]",
        "Under Welsh law Gruffudd might fairly claim a share of his father’s lands, and his fiery and enterprising spirit made him a popular hero. But Llywelyn had chosen Dafydd as the heir to the whole of Gwynedd, to keep together the principality he had built, and won recognition for him from the English crown, the pope and the lords of Wales.[[cite:cr-lloyd-686]]",
        "On 19 October 1238 all the princes of Wales met at Strata Florida and swore fealty to Dafydd as the next prince. Dafydd then took from Gruffudd his lands in Powys, leaving him only the cantref of Llŷn.[[cite:cr-brut-1239,cr-lloyd-692]] The next year Dafydd turned on his elder brother, and the chronicle tells it in a single line.[[cite:cr-brut-1239]]",
        "> And David, son of Llywelyn, seized his brother Gruffudd … and imprisoned him and his son at Cricciaeth. | Brut y Tywysogion, the year 1239[[cite:cr-brut-1239]]",
        "The son was Owain Goch, Gruffudd’s eldest. J. E. Lloyd judged that by this act Dafydd made himself undisputed master of North Wales. A few months later, on 11 April 1240, Llywelyn Fawr died at Aberconwy, where he had taken the habit of a monk.[[cite:cr-lloyd-692]]",
        "Gruffudd stayed in Cricieth for two years. In August 1241 Henry III marched to Rhuddlan in a summer so dry that the marshes and rivers gave his army no check, and Dafydd had to make terms at Gwern Eigron. The hardest term was that Gruffudd, with his son Owain and the others held with him, should be handed over to the king.[[cite:cr-lloyd-695,cr-brut-1241]] He left Cricieth only to be held in the Tower of London, and he died there on Saint David’s Day 1244, trying to escape on a rope that broke.[[cite:cr-bradley-62,g50-lloyd2-gllew]]",
        "Gruffudd was not forgotten in Wales. The poet Einion ap Madog ap Rhahawd sang an awdl in his praise, and in it he calls him ‘Pendefic crukyeith’, the lord of Cricieth, and the eagle of the men of Gwynedd.[[cite:g77-dwb-einion,gg-myv]] His sons were to be princes: Llywelyn ap Gruffudd, the second of them, would one day hold Cricieth himself.[[cite:pm-gllew-dwb,g05-dwb-llew2]]",
        "## Llywelyn ap Gruffudd’s outer ward",
        "Llywelyn ap Gruffudd took Gwynedd in hand after the battle of Bryn Derwin in 1255, and by 1258 the princes of Wales had done homage to him as Prince of Wales.[[cite:g05-dwb-llew2]] At Cricieth he made his grandfather’s castle much larger, about 1260–70.[[cite:g23-cadw-cricieth]]",
        "He added walled courts to the north and the south-west, each with a large rectangular tower, and a gatehouse on the seaward side.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]] Cadw counts his work as the outer ward, the curtain walls and two new towers.[[cite:cr-cadw-visit]] Pennant, walking through, found a second court beyond the first, with square towers on the very edge of the rock.[[cite:cr-pennant]]",
        "The castle was still a prison of state, and now a prison of the Prince of Wales. In 1259 Llywelyn marked his greatness by a new assertion of his authority. Maredudd ap Rhys Gryg of Deheubarth had gone his own way, and on 28 May he was tried by his peers at a council of the princes in Arwystli.[[cite:cr-lloyd-725,g05-dwb-llew2]]",
        "Maredudd was held in Cricieth Castle until Christmas. Then Llywelyn set him free, taking as pledges his eldest son and his two castles of Dinefwr and Newcastle Emlyn. So Cricieth stood at the heart of the prince’s rule: here the Prince of Wales could hold a great lord of the south until terms were made.[[cite:cr-lloyd-725]]",
        "## 1283",
        "Llywelyn ap Gruffudd was betrayed and killed near Builth in December 1282, and in the spring of 1283 Edward I’s armies closed in on Eryri. Cricieth was taken by Edward’s forces that year.[[cite:g05-dwb-llew2,lp-cricieth-coflein]] In the war accounts, 809 men were in pay for ‘Carnarvon and Criccieth, 1283’.[[cite:cr-morris-1283]]",
        "J. E. Morris, who worked through the king’s accounts, noted that Cricieth, Harlech, Dolwyddelan and Bere were old Welsh fortresses, and that this ring of posts round Eryri now became all-important.[[cite:cr-morris-1283,cw-morris-1283]] In November 1283, on the north coast of Cardigan Bay, Edward made Cricieth a free borough, as he did Harlech and Bere.[[cite:cr-morris-1283,ha-morris-james]]",
        "Edward gave Cricieth to William de Leyburn as constable, with £100 a year. For that he was to keep thirty men, ten of them crossbowmen, with a chaplain, a surgeon, a carpenter and a mason.[[cite:cr-morris-1283,cr-pennant]]",
        "The new owners kept what the princes had built. The Pipe Roll accounts give £332 spent at Cricieth, against £8,167 at Harlech, where Edward built anew.[[cite:cr-morris-1283]] There was still a major campaign of repair and rebuilding, and the north tower was remodelled so that a stone-throwing engine could be mounted on its roof.[[cite:cr-cadw-lp,cr-cadw-visit]]",
        "## The siege of 1294–95",
        "In the autumn of 1294 the Welsh rose again under Madog ap Llywelyn, and the war was dated from 30 September. The rising broke out at Caernarfon, Denbigh, Cardigan, Builth and Bere at the same moment, and J. E. Morris judged from the documents that it had been planned.[[cite:g19-morris-1294]]",
        "Cricieth and Harlech were cut off from England except by sea. The justiciar, Robert de Staundon, had nothing to rely on but the castle garrisons, the English settlers of the two small towns and a handful of six Irish and nine Welsh horsemen.[[cite:cr-morris-1295,ha-morris-1295]] Robert Hacket was sub-constable of Cricieth.[[cite:cr-morris-1295]]",
        "The castles lived by the sea. In January 1295 Edward sent Richard de Havering with a ship and three barges loaded in Ireland with food and crossbow bolts. They unloaded at Cricieth on 3 April and again on 11 April, and Havering reported thirty carcasses of beef and 109 of mutton still in store.[[cite:cr-morris-1295]] Morris saw the whole war as a lesson in the enormous importance of sea power: the castles held out as long as ships could bring them food.[[cite:cr-morris-1295]]",
        "When Edward’s army advanced in the summer, the Welsh who had pressed upon Cricieth and Harlech melted away.[[cite:cr-morris-1295]] In July John de Havering counted the garrison: thirty-six men, five of them townsmen and only two Welsh, with Englishwomen also on the roll. The next year the constable had ten crossbowmen and twenty foot to hold the castle.[[cite:cr-morris-1295]]",
        "## Sir Hywel of the Axe",
        "Some seventy years after the conquest, Cricieth had a Welsh constable. Edward, the Black Prince, also made Cricieth a free borough, with the constable of the castle as its mayor.[[cite:g19-lewis-criccieth]] About 1359 the constable he chose was Sir Hywel ap Gruffudd of Eifionydd, Syr Hywel y Fwyall, Hywel of the Axe, who had fought for him at Poitiers. Cadw calls him the castle’s first Welsh constable.[[cite:g23-dwb-hywel-fwyall,cr-cadw-lp]]",
        "Hywel had been knighted in 1355, and his great battle-axe made a deep impression at Poitiers the next year. Welsh tradition holds that it was he who took the king of France prisoner, and that the prince ordered a dish of food to be set before the axe every day and then given to the poor.[[cite:cr-gsr-marwnad,g23-dwb-hywel-fwyall,cr-wynn]]",
        "He kept Cricieth for more than twenty years, until his death in 1381, and those years were long remembered as the castle’s heyday.[[cite:cr-cadw-more]] The poet Iolo Goch came to his court and made a cywydd in his praise. In it he dreams of a castle by the sea, and is told that this is Cricieth, the fine work, and Sir Hywel its keeper.[[cite:cr-cadw-more,cw-fwyall-ws]]",
        "> Caer fawrdeg acw ar fordir, / A chastell gwych gorchestawl, / A gwyr ar fyrddau a gwawl | Iolo Goch, Moliant Syr Hywel y Fwyall: a great fair fortress over there by the sea, a splendid, masterly castle, and men at the tables, and light[[cite:cw-fwyall-ws]]",
        "Iolo seems delighted that the castle was in Welsh hands at last. He shows Sir Hywel and his golden-girdled wife giving hospitality, while maidens weave bright silk in the great hall.[[cite:cr-cadw-more]] He sees men at the tables playing tawlbwrdd and chess, the blue sea at the walls, and the sun shining through fine glass windows.[[cite:cw-fwyall-ws]]",
        "## Glyndŵr’s men at the gate",
        "In 1400 Owain Glyndŵr rose, and by the end of 1401 all North Wales outside the castles and walled towns was friendly to him. Cricieth was one of the castles still in the king’s keeping, with Harlech, Caernarfon, Conwy, Dolbadarn, Rhuddlan and Beaumaris.[[cite:b3h-brad-carnarvon]]",
        "In 1402 Owain came north and laid siege to the three castles of Caernarfon, Harlech and Cricieth, with Rhys and Gwilym ap Tudur at his side.[[cite:ca-bradley]] The war divided families of Eifionydd. Robert ap Maredudd of Cefn-y-fan and Gesail Gyfarch, near Cricieth, stood with Owain, while his brother Ieuan ap Maredudd held Caernarfon Castle for the king.[[cite:ca-bradley]]",
        "Holding Cricieth cost the crown dearly. In 1403 its garrison was six men-at-arms and fifty longbowmen, at £416 a year, and the four garrisons of Conwy, Caernarfon, Cricieth and Harlech cost far more than the money set aside for them.[[cite:cr-wylie-1403]]",
        "That winter French and Breton ships stayed on the coasts of Wales with Owain’s men, and late in 1403 they tried to storm Caernarfon.[[cite:ca-wylie-1403]] By the opening of 1404 Cardigan, Aberystwyth, Lampeter, Harlech, Cricieth and Caernarfon were all closely blockaded, kept alive only by food brought by two Bristol captains, John Stevens and Thomas Saunders.[[cite:cr-wylie-1403]] The men shut in Harlech sent word of their plight across the bay by a man of Cricieth. The historian J. H. Wylie wrote that the Welsh and the French had complete control of the country, north and south.[[cite:cr-wylie-1403]]",
        "In the spring of 1404 Glyndŵr took the castles of Cricieth, Aberystwyth and Harlech.[[cite:gl-ogs-1404,k5-ogs-1404]] His men burnt Cricieth’s towers red. Without a garrison to hold it, the town became entirely Welsh once more.[[cite:cr-cadw-visit,g23-cadw-cricieth-visit]]",
        "The castle was destroyed and never rebuilt.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]] The fire left its mark in the ground: a fragment of an altar cross, a figure of Christ in copper alloy and Limoges enamel, was found in the burnt layer of that destruction, and Amgueddfa Cymru bought it in 2017.[[cite:g77-museum-crucifix]] A poet, Owain Waed Da, sang that its rocky stone wall had fallen, and the castle was of no more use.[[cite:cr-cadw-more]]",
        "## After the fire",
        "The castle never held a garrison again, but the office of its constable lived on. Lewis wrote that the Owen family long held the hereditary office of constable, and that their ancestor Ieuan ap Maredudd is said to have been mayor in the reign of Henry IV. The town’s corporation held the castle hill, open as pasture to all who lived within its liberties.[[cite:t3a-lewis-criccieth]]",
        "Thomas Pennant found Cricieth a poor borough town, but he looked closely at the ruins, and argued in print that the castle was the work of a Welsh prince.[[cite:cr-pennant]] By 1849 the town had grown, with some handsome houses, and a few vessels came in bringing limestone and coal.[[cite:g23-lewis-criccieth]]",
        "J. M. W. Turner painted the castle on its headland in a watercolour of about 1836, and it was engraved in 1837 for his Picturesque Views in England and Wales.[[cite:g23-tate-turner-criccieth]] Cadw says that by then it was already a picturesque ruin, destroyed by one of the most powerful princes of medieval Wales.[[cite:g23-cadw-cricieth-visit]]",
        "In 1933 the castle was taken into the care of the State.[[cite:g23-cadw-cricieth]] Below it the town became, in time, David Lloyd George’s town: he began to practise as a solicitor here in 1885, and his family’s home was Bryn Awelon, built in 1908.[[cite:pm-dlg-dwb,g73-dwb-lgfamily]]",
        "-> town-criccieth.html | The town of Cricieth",
        "-> place-tombs-of-eifionydd.html | The burial chambers of Eifionydd, by Criccieth",
        "## Visiting today",
        "Cadw cares for the castle today, and now uses its Welsh name, Castell Cricieth, in English too.[[cite:pl-cadw-cricieth,g77-gov-cadwnames]] It stands above the town at postcode LL52 0DP. There is no car park of its own: there are spaces on the main street, and a larger car park on the esplanade about 400 metres away.[[cite:cr-cadw-visit]]",
        "The climb to the gate is moderate. Inside the monument there is an exhibition and a video presentation, and there is a gift shop; dogs on short leads are welcome on the ground floor.[[cite:cr-cadw-visit]] From the top you can look across the bay that the supply ships crossed in 1295, and walk through the gate that Llywelyn Fawr built.[[cite:cr-morris-1295,cr-cadw-lp]]",
        "## More on Cricieth",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn, held at Cricieth",
        "-> person-hywel-y-fwyall.html | Sir Hywel y Fwyall, constable of Cricieth",
        "-> text-hywel-fwyall.html | Iolo Goch’s poem to Sir Hywel and his castle",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, who began the castle",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, who enlarged it",
        "-> event-glyndwrs-rising.html | Glyndŵr’s rising, 1400",
    ],
    cy=[
        "Saif Castell Cricieth ar ei bentir creigiog ei hun rhwng dau draeth, yn edrych dros y dref ac ar draws Bae Ceredigion. Castell tywysogion Gwynedd ydyw. Llywelyn Fawr a gododd ei borthdy mawr dau dŵr, ei ŵyr Llywelyn ap Gruffudd a’i helaethodd, ac yn 1404 llosgodd gwŷr Owain Glyndŵr ei dyrau’n goch. Dyma’i hanes, o’r dydd yr enwir ef gyntaf yng nghronicl y tywysogion hyd y dydd y peintiodd Turner ef.[[cite:cr-cadw-visit,g23-cadw-cricieth,g23-tate-turner-criccieth]]",
        "|| Codwyd gan | Llywelyn Fawr, tua 1230; fe’i helaethwyd gan Llywelyn ap Gruffudd, tua 1260–70[[cite:g23-cadw-cricieth]]",
        "|| Enwir gyntaf | 1239, ym Mrut y Tywysogion[[cite:cr-cadw-lp,cr-brut-1239]]",
        "|| Cwmwd | Eifionydd[[cite:lp-cricieth-coflein]]",
        "|| Cipiwyd | Gan Edward I, 1283; gan Owain Glyndŵr, 1404[[cite:g23-cadw-cricieth,gl-ogs-1404]]",
        "|| Cwnstabl Cymreig | Syr Hywel y Fwyall, 1359–1381[[cite:cr-gsr-marwnad,cr-cadw-more]]",
        "|| Gofal | Cadw; yng ngofal y wladwriaeth ers 1933[[cite:g23-cadw-cricieth]]",
        "## Craig rhwng dau draeth",
        "Saif y castell ar gopa clogwyn unig a’r môr yn golchi’i droed. Fe’i codwyd yn ganolfan i gwmwd Eifionydd ac yn breswylfa frenhinol i dywysogion Gwynedd.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]] Gwelodd Samuel Lewis, yn 1849, ei fod yn gwarchod y ffordd dros dywod y Traeth Mawr i Eryri.[[cite:g23-lewis-criccieth]] Ar ochr y tir, gwelodd Thomas Pennant fod gwddf y pentir wedi’i dorri gan ddwy ffos ddofn i’w amddiffyn.[[cite:cr-pennant]]",
        "Hen yw’r enw, ac fe’i hysgrifennwyd mewn sawl ffordd. Mae cronicl y tywysogion yn ei sillafu’n Crugyeith, y bardd Einion ap Madog ap Rhahawd yn Crukyeith, a Pennant yn Crickaeth.[[cite:cr-brut-1239,gg-myv,cr-pennant]] Mae rhai’n ei ddarllen yn crug ac aith, bryn neu dwmpath pigfain, ar ôl y graig y saif y castell arni; eraill yn crug caeth, y bryn cul.[[cite:g73-lewis-criccieth,g23-morgan-placenames]]",
        "Bro teuluoedd mawr oedd Eifionydd. Ysgrifennodd Lewis fod Cricieth yn gynnar yn eiddo i Ednyfed Fychan, arglwydd Cricieth a phen cynghorwr Llywelyn Fawr, cyndad Harri VII.[[cite:t3a-lewis-criccieth]] Ganrif yn ddiweddarach deuai cwnstabl enwocaf y castell, Syr Hywel y Fwyall, o gangen o’r un llinach.[[cite:g23-dwb-hywel-fwyall]]",
        "## Castell Llywelyn Fawr",
        "Dechreuwyd y castell gan Lywelyn ab Iorwerth, Llywelyn Fawr, yn y 1230au. Mae Cadw yn galw ei borthdy’n soffistigedig, wedi’i godi â’r grefft filwrol ddiweddaraf yn ei ddydd, a’r castell cyfan yn ddatganiad grymus o rym ac awdurdod y tywysog fel y cyntaf ymhlith rheolwyr brodorol Cymru.[[cite:cr-cadw-lp]]",
        "Cwrt muriog amlochrog oedd castell Llywelyn, tua 35 metr wrth 30, ar ben y graig. Yn ei ben gogleddol safai’r porthdy mawr, yn dri llawr o uchder, gyda thŵr siâp D o boptu’r fynedfa.[[cite:lp-cricieth-coflein,cr-cadw-visit]] Safai tŵr i’r de-ddwyrain, a rhedai mur o gwmpas y cwrt mewnol.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]]",
        "Fel hyn y mae Cadw yn darllen y cerrig heddiw: Llywelyn Fawr piau’r ward fewnol a’i phorthdy dau dŵr, ei ŵyr piau’r ward allanol, a gwŷr Edward I a drwsiodd ac a ailwampiodd yn ddiweddarach yr hyn a gododd y tywysogion. Mae ei ffurf, yng ngeiriau ei restriad, yn Gymreig i raddau helaeth.[[cite:g23-cadw-cricieth,cr-cadw-lp]]",
        "Roedd Thomas Pennant wedi dod i’r un farn ymhell cyn hynny. Gwelodd fod tu mewn y ddau dŵr crwn yn sgwâr, a bod y tyrau mor debyg i rai Dolwyddelan fel nad oedd ganddo amheuaeth mai tywysog Cymreig a sefydlodd y gaer, ac na wnaeth Edward ddim mwy na gorchuddio’r tyrau.[[cite:cr-pennant]]",
        "## Mab yng ngharchar yng Nghricieth",
        "Y tro cyntaf yr ymddengys y castell mewn ysgrifen, carchar i dywysog ydyw. Roedd gan Lywelyn Fawr ddau fab. Ganed Gruffudd, yr hynaf, i Dangwystl ferch Llywarch Goch o Ros, cyn priodas ei dad; mab gwraig Llywelyn, Siwan ferch y Brenin John, oedd Dafydd.[[cite:cr-lloyd-686,pm-gllew-dwb]]",
        "Dan gyfraith Cymru gallai Gruffudd hawlio’n deg gyfran o diroedd ei dad, ac fe’i gwnaed yn arwr y bobl gan ei ysbryd tanllyd a mentrus. Ond roedd Llywelyn wedi dewis Dafydd yn etifedd Gwynedd gyfan, er mwyn cadw ynghyd y dywysogaeth a gododd, a chafodd gydnabyddiaeth iddo gan goron Lloegr, y pab ac arglwyddi Cymru.[[cite:cr-lloyd-686]]",
        "Ar 19 Hydref 1238 cyfarfu holl dywysogion Cymru yn Ystrad Fflur a thyngu llw i Ddafydd fel y tywysog nesaf. Yna dug Dafydd oddi ar Ruffudd ei diroedd ym Mhowys, gan adael iddo gantref Llŷn yn unig.[[cite:cr-brut-1239,cr-lloyd-692]] Y flwyddyn wedyn, medd y cronicl, daliodd Dafydd ei frawd Gruffudd a’i garcharu ef a’i fab yng Nghricieth.[[cite:cr-brut-1239]]",
        "> Ac y delis Dauyd ab Llywelyn Ruffud y vrawt … ac y carcharawd ef aeuab Ygrugyeith. | Brut y Tywysogion, y flwyddyn 1239[[cite:cr-brut-1239]]",
        "Owain Goch, mab hynaf Gruffudd, oedd y mab. Barnai J. E. Lloyd i Ddafydd, drwy hyn, ei wneud ei hun yn feistr diamheuol ar Wynedd. Ychydig fisoedd wedyn, ar 11 Ebrill 1240, bu farw Llywelyn Fawr yn Aberconwy, lle cymerasai abid mynach.[[cite:cr-lloyd-692]]",
        "Bu Gruffudd yng Nghricieth am ddwy flynedd. Ym mis Awst 1241 gorymdeithiodd Harri III i Ruddlan mewn haf mor sych nes nad oedd na chors nac afon i atal ei fyddin, a bu’n rhaid i Ddafydd ddod i delerau yng Ngwern Eigron. Y teler caletaf oedd bod Gruffudd, gyda’i fab Owain a’r lleill a gadwyd gydag ef, i’w roi yn nwylo’r brenin.[[cite:cr-lloyd-695,cr-brut-1241]] Gadawodd Gricieth dim ond i’w gadw yn Nhŵr Llundain, a bu farw yno ar Ddydd Gŵyl Dewi 1244, wrth geisio dianc ar raff a dorrodd.[[cite:cr-bradley-62,g50-lloyd2-gllew]]",
        "Nid anghofiwyd Gruffudd yng Nghymru. Canodd y bardd Einion ap Madog ap Rhahawd awdl iddo, ac ynddi mae’n ei alw’n ‘Pendefic crukyeith’, arglwydd Cricieth, ac yn eryr gwŷr Gwynedd.[[cite:g77-dwb-einion,gg-myv]] Roedd ei feibion i fod yn dywysogion: byddai Llywelyn ap Gruffudd, yr ail ohonynt, yn dal Cricieth ei hun ryw ddydd.[[cite:pm-gllew-dwb,g05-dwb-llew2]]",
        "## Ward allanol Llywelyn ap Gruffudd",
        "Cymerodd Llywelyn ap Gruffudd Wynedd i’w law wedi brwydr Bryn Derwin yn 1255, ac erbyn 1258 roedd tywysogion Cymru wedi gwneud gwrogaeth iddo fel Tywysog Cymru.[[cite:g05-dwb-llew2]] Yng Nghricieth gwnaeth gastell ei daid yn llawer mwy, tua 1260–70.[[cite:g23-cadw-cricieth]]",
        "Ychwanegodd gyrtiau muriog i’r gogledd a’r de-orllewin, pob un â thŵr petryal mawr, a phorthdy ar ochr y môr.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]] Mae Cadw yn cyfrif ei waith fel y ward allanol, y llenfuriau a dau dŵr newydd.[[cite:cr-cadw-visit]] Wrth gerdded drwyddo, cafodd Pennant ail gwrt y tu hwnt i’r cyntaf, a thyrau sgwâr ar ymyl eithaf y graig.[[cite:cr-pennant]]",
        "Roedd y castell yn garchar gwladol o hyd, ac yn awr yn garchar i Dywysog Cymru. Yn 1259 nododd Llywelyn ei fawredd drwy ddatgan ei awdurdod o’r newydd. Roedd Maredudd ap Rhys Gryg o Ddeheubarth wedi mynd ei ffordd ei hun, ac ar 28 Mai fe’i profwyd gan ei gymheiriaid mewn cyngor o’r tywysogion yn Arwystli.[[cite:cr-lloyd-725,g05-dwb-llew2]]",
        "Cadwyd Maredudd yng Nghastell Cricieth hyd y Nadolig. Yna rhyddhaodd Llywelyn ef, gan gymryd yn wystlon ei fab hynaf a’i ddau gastell, Dinefwr a’r Castell Newydd yn Emlyn. Felly safai Cricieth wrth galon llywodraeth y tywysog: yma gallai Tywysog Cymru gadw un o arglwyddi mawr y de nes cytuno ar delerau.[[cite:cr-lloyd-725]]",
        "## 1283",
        "Bradychwyd a lladdwyd Llywelyn ap Gruffudd ger Llanfair-ym-Muallt ym mis Rhagfyr 1282, ac yng ngwanwyn 1283 caeodd byddinoedd Edward I am Eryri. Cipiwyd Cricieth gan luoedd Edward y flwyddyn honno.[[cite:g05-dwb-llew2,lp-cricieth-coflein]] Yng nghyfrifon y rhyfel, roedd 809 o wŷr ar dâl am ‘Gaernarfon a Chricieth, 1283’.[[cite:cr-morris-1283]]",
        "Sylwodd J. E. Morris, a aeth drwy gyfrifon y brenin, mai hen gaerau Cymreig oedd Cricieth, Harlech, Dolwyddelan a’r Bere, ac mai’r cylch hwn o gaerau o gwmpas Eryri a âi’n hollbwysig yn awr.[[cite:cr-morris-1283,cw-morris-1283]] Ym mis Tachwedd 1283, ar arfordir gogleddol Bae Ceredigion, gwnaeth Edward Gricieth yn fwrdeistref rydd, fel Harlech a’r Bere.[[cite:cr-morris-1283,ha-morris-james]]",
        "Rhoddodd Edward Gricieth i William de Leyburn yn gwnstabl, gyda £100 y flwyddyn. Am hynny roedd i gadw deg ar hugain o wŷr, deg ohonynt yn wŷr bwa croes, gyda chaplan, meddyg, saer coed a saer maen.[[cite:cr-morris-1283,cr-pennant]]",
        "Cadwodd y perchnogion newydd yr hyn a gododd y tywysogion. Mae cyfrifon y Rholiau Pib yn dangos £332 wedi’i wario yng Nghricieth, yn erbyn £8,167 yn Harlech, lle cododd Edward o’r newydd.[[cite:cr-morris-1283]] Eto bu ymgyrch fawr o drwsio ac ailadeiladu, ac ailwampiwyd y tŵr gogleddol er mwyn gosod peiriant taflu cerrig ar ei do.[[cite:cr-cadw-lp,cr-cadw-visit]]",
        "## Gwarchae 1294–95",
        "Yn hydref 1294 cododd y Cymry eto dan Fadog ap Llywelyn, a dyddiwyd y rhyfel o 30 Medi. Torrodd y gwrthryfel allan yng Nghaernarfon, Dinbych, Aberteifi, Llanfair-ym-Muallt a’r Bere yr un pryd, a barnai J. E. Morris o’r dogfennau iddo gael ei gynllunio ymlaen llaw.[[cite:g19-morris-1294]]",
        "Torrwyd Cricieth a Harlech i ffwrdd o Loegr ond ar y môr. Nid oedd gan yr ustus, Robert de Staundon, ddim i bwyso arno ond garsiynau’r cestyll, ymsefydlwyr Seisnig y ddwy dref fach a llond llaw o farchogion, chwech o Iwerddon a naw o Gymru.[[cite:cr-morris-1295,ha-morris-1295]] Robert Hacket oedd is-gwnstabl Cricieth.[[cite:cr-morris-1295]]",
        "Ar y môr y bu’r cestyll fyw. Ym mis Ionawr 1295 anfonodd Edward Richard de Havering gyda llong a thri bad wedi’u llwytho yn Iwerddon â bwyd a bolltau bwa croes. Dadlwythwyd hwy yng Nghricieth ar 3 Ebrill ac eto ar 11 Ebrill, a dywedodd Havering fod deg ar hugain o garcasau eidion a 109 o rai cig dafad wrth gefn yno o hyd.[[cite:cr-morris-1295]] Gwelai Morris yr holl ryfel yn wers ym mhwysigrwydd enfawr grym y môr: daliodd y cestyll allan cyhyd ag y gallai llongau ddwyn bwyd iddynt.[[cite:cr-morris-1295]]",
        "Pan symudodd byddin Edward ymlaen yn yr haf, toddodd y Cymry a fu’n pwyso ar Gricieth a Harlech ymaith.[[cite:cr-morris-1295]] Ym mis Gorffennaf cyfrifodd John de Havering y garsiwn: tri deg chwech o wŷr, pump ohonynt yn drefwyr a dau’n unig yn Gymry, a gwragedd o Saeson ar y rhestr hefyd. Y flwyddyn wedyn roedd gan y cwnstabl ddeg o wŷr bwa croes ac ugain o wŷr traed i ddal y castell.[[cite:cr-morris-1295]]",
        "## Syr Hywel y Fwyall",
        "Rhyw ddeng mlynedd a thrigain wedi’r goresgyniad, roedd gan Gricieth gwnstabl Cymreig. Gwnaeth Edward, y Tywysog Du, hefyd Gricieth yn fwrdeistref rydd, a chwnstabl y castell yn faer arni.[[cite:g19-lewis-criccieth]] Tua 1359 y cwnstabl a ddewisodd oedd Syr Hywel ap Gruffudd o Eifionydd, Syr Hywel y Fwyall, a ymladdodd drosto ym Mhoitiers. Mae Cadw yn ei alw’n gwnstabl Cymreig cyntaf y castell.[[cite:g23-dwb-hywel-fwyall,cr-cadw-lp]]",
        "Fe’i hurddwyd yn farchog yn 1355, a gwnaeth ei fwyell ryfel fawr argraff ddofn ym Mhoitiers y flwyddyn wedyn. Mae traddodiad Cymru’n dal mai ef a gymerodd frenin Ffrainc yn garcharor, ac i’r tywysog orchymyn gosod saig o fwyd o flaen y fwyell bob dydd a’i rhoi wedyn i’r tlodion.[[cite:cr-gsr-marwnad,g23-dwb-hywel-fwyall,cr-wynn]]",
        "Cadwodd Gricieth am dros ugain mlynedd, hyd ei farw yn 1381, a chofiwyd y blynyddoedd hynny’n hir fel oes aur y castell.[[cite:cr-cadw-more]] Daeth y bardd Iolo Goch i’w lys a chanu cywydd mawl iddo. Ynddo mae’n breuddwydio am gastell ar lan y môr, a dywedir wrtho mai Cricieth yw hwn, y gwaith gwiw, a Syr Hywel yn geidwad arno.[[cite:cr-cadw-more,cw-fwyall-ws]]",
        "> Caer fawrdeg acw ar fordir, / A chastell gwych gorchestawl, / A gwyr ar fyrddau a gwawl | Iolo Goch, Moliant Syr Hywel y Fwyall[[cite:cw-fwyall-ws]]",
        "Mae Iolo i’w weld wrth ei fodd fod y castell yn nwylo’r Cymry o’r diwedd. Mae’n dangos Syr Hywel a’i wraig â’r gwregys aur yn rhoi croeso, tra bo morynion yn gwehyddu sidan llachar yn y neuadd fawr.[[cite:cr-cadw-more]] Gwêl wŷr wrth y byrddau’n chwarae tawlbwrdd a gwyddbwyll, y môr glas wrth y muriau, a’r haul yn tywynnu drwy ffenestri gwydr cain.[[cite:cw-fwyall-ws]]",
        "## Gwŷr Glyndŵr wrth y porth",
        "Yn 1400 cododd Owain Glyndŵr, ac erbyn diwedd 1401 roedd y gogledd i gyd, y tu allan i’r cestyll a’r trefi caerog, yn gyfeillgar iddo. Roedd Cricieth yn un o’r cestyll a oedd yng ngofal y brenin o hyd, gyda Harlech, Caernarfon, Conwy, Dolbadarn, Rhuddlan a Biwmares.[[cite:b3h-brad-carnarvon]]",
        "Yn 1402 daeth Owain i’r gogledd a gosod gwarchae ar dri chastell Caernarfon, Harlech a Chricieth, gyda Rhys a Gwilym ap Tudur wrth ei ochr.[[cite:ca-bradley]] Rhannodd y rhyfel deuluoedd Eifionydd. Safai Robert ap Maredudd o Gefn-y-fan a Gesail Gyfarch, ger Cricieth, gydag Owain, tra daliai ei frawd Ieuan ap Maredudd Gastell Caernarfon dros y brenin.[[cite:ca-bradley]]",
        "Roedd dal Cricieth yn costio’n ddrud i’r goron. Yn 1403 roedd ei garsiwn yn chwech o wŷr arfog a hanner cant o saethwyr bwa hir, ar £416 y flwyddyn, ac roedd pedwar garsiwn Conwy, Caernarfon, Cricieth a Harlech yn costio llawer mwy na’r arian a neilltuwyd ar eu cyfer.[[cite:cr-wylie-1403]]",
        "Y gaeaf hwnnw arhosodd llongau o Ffrainc a Llydaw ar arfordir Cymru gyda gwŷr Owain, ac yn hwyr yn 1403 ceisiasant ruthro Caernarfon.[[cite:ca-wylie-1403]] Erbyn dechrau 1404 roedd Aberteifi, Aberystwyth, Llanbedr, Harlech, Cricieth a Chaernarfon i gyd dan warchae clòs, a dim ond bwyd a ddygai dau gapten o Fryste, John Stevens a Thomas Saunders, yn eu cadw’n fyw.[[cite:cr-wylie-1403]] Anfonodd y gwŷr a gaewyd yn Harlech air am eu cyflwr ar draws y bae gyda gŵr o Gricieth. Ysgrifennodd yr hanesydd J. H. Wylie fod gan y Cymry a’r Ffrancod reolaeth lwyr ar y wlad, yn y gogledd a’r de.[[cite:cr-wylie-1403]]",
        "Yng ngwanwyn 1404 cipiodd Glyndŵr gestyll Cricieth, Aberystwyth a Harlech.[[cite:gl-ogs-1404,k5-ogs-1404]] Llosgodd ei wŷr dyrau Cricieth yn goch. Heb garsiwn i’w dal, daeth y dref yn gwbl Gymreig unwaith eto.[[cite:cr-cadw-visit,g23-cadw-cricieth-visit]]",
        "Dinistriwyd y castell ac ni chafodd ei ailgodi.[[cite:lp-cricieth-coflein,g23-cadw-cricieth]] Gadawodd y tân ei ôl yn y pridd: cafwyd darn o groes allor, delw o Grist mewn aloi copr ac enamel Limoges, yn haen losg y dinistr hwnnw, a phrynodd Amgueddfa Cymru ef yn 2017.[[cite:g77-museum-crucifix]] Canodd bardd, Owain Waed Da, fod ei fur caregog creigiog wedi syrthio, a’r castell yn dda i ddim mwyach.[[cite:cr-cadw-more]]",
        "## Wedi’r tân",
        "Ni ddaliodd y castell garsiwn byth wedyn, ond parhaodd swydd ei gwnstabl. Ysgrifennodd Lewis fod teulu Owen wedi dal swydd etifeddol y cwnstabl am amser maith, a dywedir mai eu cyndad Ieuan ap Maredudd oedd y maer yn nheyrnasiad Harri IV. Daliai corfforaeth y dref fryn y castell, yn borfa agored i bawb a oedd yn byw o fewn ei rhyddid.[[cite:t3a-lewis-criccieth]]",
        "Bwrdeistref dlawd oedd Cricieth i Thomas Pennant, ond edrychodd yn fanwl ar yr adfeilion, a dadleuodd mewn print mai gwaith tywysog Cymreig oedd y castell.[[cite:cr-pennant]] Erbyn 1849 roedd y dref wedi tyfu, gyda rhai tai golygus, a deuai ambell long i mewn â chalch a glo.[[cite:g23-lewis-criccieth]]",
        "Peintiodd J. M. W. Turner y castell ar ei bentir mewn dyfrlliw o tua 1836, ac fe’i hysgythrwyd yn 1837 ar gyfer ei Picturesque Views in England and Wales.[[cite:g23-tate-turner-criccieth]] Dywed Cadw ei fod erbyn hynny eisoes yn adfail darluniadwy, wedi’i ddinistrio gan un o dywysogion grymusaf Cymru’r Oesoedd Canol.[[cite:g23-cadw-cricieth-visit]]",
        "Yn 1933 cymerwyd y castell i ofal y wladwriaeth.[[cite:g23-cadw-cricieth]] Oddi tano daeth y dref, ymhen amser, yn dref David Lloyd George: dechreuodd weithio’n gyfreithiwr yma yn 1885, a Bryn Awelon, a godwyd yn 1908, oedd cartref ei deulu.[[cite:pm-dlg-dwb,g73-dwb-lgfamily]]",
        "-> town-criccieth.html | Tref Cricieth",
        "-> place-tombs-of-eifionydd.html | Siambrau claddu Eifionydd, ger Cricieth",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am y castell heddiw, ac mae bellach yn defnyddio’r enw Cymraeg, Castell Cricieth, yn Saesneg hefyd.[[cite:pl-cadw-cricieth,g77-gov-cadwnames]] Saif uwchben y dref, cod post LL52 0DP. Nid oes ganddo faes parcio ei hun: mae lleoedd ar y stryd fawr, a maes parcio mwy ar y promenâd tua 400 metr i ffwrdd.[[cite:cr-cadw-visit]]",
        "Mae’r ddringfa at y porth yn gymedrol. Y tu mewn i’r heneb mae arddangosfa a chyflwyniad fideo, ac mae siop; croesewir cŵn ar dennyn byr ar y llawr gwaelod.[[cite:cr-cadw-visit]] O’r copa gallwch edrych ar draws y bae a groesodd y llongau bwyd yn 1295, a cherdded drwy’r porth a gododd Llywelyn Fawr.[[cite:cr-morris-1295,cr-cadw-lp]]",
        "## Rhagor am Gricieth",
        "-> person-gruffudd-ap-llywelyn-fawr.html | Gruffudd ap Llywelyn, a gadwyd yng Nghricieth",
        "-> person-hywel-y-fwyall.html | Syr Hywel y Fwyall, cwnstabl Cricieth",
        "-> text-hywel-fwyall.html | Cywydd Iolo Goch i Syr Hywel a’i gastell",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, a ddechreuodd y castell",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, a’i helaethodd",
        "-> event-glyndwrs-rising.html | Gwrthryfel Glyndŵr, 1400",
    ])
