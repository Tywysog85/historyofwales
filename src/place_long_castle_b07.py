"""Four castles, one ten-minute page each (Ifan, 23 November 2026: every big castle to a ten-minute page). Group B, file b07:
Caldicot Castle (new place "caldicot-castle"), Candleston Castle (new place "candleston-castle"), Oxwich Castle (new place
"oxwich-castle") and Oystermouth Castle (new place "oystermouth-castle"). Same format as src/place_long.py. None of the
four had a place, LONG, GROW or five-minute ADD of its own before this file, so nothing was taken out elsewhere.

New sources, prefix cb07-, each opened and read on 1 December 2026: William Coxe, An Historical Tour in Monmouthshire (1801),
chapter 3 and the introduction; G. T. Clark, Mediaeval Military Architecture in England (1884), vols. I and II; G. T. Clark,
The Land of Morgan (1883); G. T. Clark (ed.), Cartae et alia munimenta de Glamorgancia (2nd edn, 1910), vols. II–V;
J. E. Lloyd, A History of Wales (1911), vols. I and II; Samuel Lewis, A Topographical Dictionary of Wales (1849, British
History Online: Merthyr Mawr, Oxwich, Oystermouth); Cadw's full listed-building reports 2006 (Caldicot), 11230
(Candleston), 11518 (Oystermouth), 11530 (Oxwich) and 22544 (the Oxwich dovecote) and scheduled-monument reports MM050,
GM095, GM007 and GM472, found through the Welsh Government's open Cadw data; Cadw's visitor page for Oxwich Castle; Heneb's
historic landscape pages for Candleston, Merthyr Mawr Warren and Merthyr Mawr. Older keys (t3c-, cb05-, cb06-, g08-, f13c-,
f14b-) are reused for what their notes say.
Left out for want of a source that could be opened: the wreck at Oxwich in 1557 and the quarrel that followed; Candleston
has fewer written records than the other three, so its page is shorter (about 1,500 words).
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_LB = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id="
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="
_HEN = "https://heneb.org.uk/hcla/merthyr-mawr-kenfig-and-margam-burrows/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")
_COXE = ("William Coxe (London: T. Cadell and W. Davies, 1801); Internet Archive", "William Coxe (Llundain: T. Cadell a W. Davies, 1801); Internet Archive")
_CLARK = ("G. T. Clark (London: Wyman and Sons, 1884); Internet Archive", "G. T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive")
_LOM = ("G. T. Clark (London: Whiting and Co., 1883); Internet Archive", "G. T. Clark (Llundain: Whiting and Co., 1883); Internet Archive")
_CART = ("ed. G. T. Clark (Cardiff: William Lewis, 2nd edn, 1910); Internet Archive", "gol. G. T. Clark (Caerdydd: William Lewis, ail arg., 1910); Internet Archive")
_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_HENEB = ("Heneb: the Trust for Welsh Archaeology", "Heneb: Ymddiriedolaeth Archaeoleg Cymru")

# ---------- Caldicot ----------
_s("cb07-cadw-sam-caldicot", "Cadw", "Cadw", "Scheduled Monument MM050: Caldicot Castle (unoccupied parts)", *_CADW,
   "Founded in the 12th century by Milo Fitzwalter, Lord of Caldicot, Earl of Hereford and Constable of England, in earth and "
   "timber; Humphrey de Bohun probably began building in stone about 1221; the keep, in the north corner, is built into its "
   "motte, with two rooms below the summit, so mound and keep rose together; walls 3 m thick of rubble faced with gritstone, a "
   "battered base, cross arrow loops, holes for a timber hourd, battlements filled in to add a floor; a solid D-shaped tower on "
   "the west with a small vaulted chamber, possibly a dungeon; a dark basement for storage, a well in a recess of the first "
   "floor, a spiral stair in the wall; the curtain wall of the mid 13th century with a wall walk; the de Bohun Gate with a "
   "portcullis, door and murder holes; a round south-west tower; a great D-shaped south-east tower and hall range of the mid "
   "14th century; Thomas of Woodstock built the great gateway in 1384–9 and the Woodstock Tower in 1385–7, with drawbridge, two "
   "portcullises, two gates, three murder holes and carved heads; a panel carved ‘Thomas’ on the tower, and a stone carved "
   "‘Alianore’ found near it; parch marks of lost buildings in dry summers; the Cobbs made the gatehouse their home and made "
   "flats in three towers, 1885–1963; sold to Chepstow Rural District Council in 1963.",
   "Sefydlwyd yn y 12fed ganrif gan Milo Fitzwalter, Arglwydd Cil-y-coed, Iarll Henffordd a Chwnstabl Lloegr, o bridd a "
   "phren; mae’n debyg i Humphrey de Bohun ddechrau codi mewn carreg tua 1221; mae’r gorthwr, yn y gornel ogleddol, wedi’i "
   "godi i mewn i’w fwnt, â dwy ystafell islaw’r copa, felly cododd y twmpath a’r tŵr gyda’i gilydd; muriau 3 m o drwch o rwbel "
   "a wyneb o garreg grut, gwaelod goleddol, saethdyllau croes, tyllau i oriel bren, bylchfuriau a lenwyd i ychwanegu llawr; tŵr "
   "solet ar ffurf D ar y gorllewin â siambr fechan gromennog, daeardy efallai; islawr tywyll i storio, ffynnon mewn cilfach ar y "
   "llawr cyntaf, grisiau troellog yn y mur; y llenfur o ganol y 13eg ganrif â rhodfa; Porth de Bohun â phorthcwlis, drws a "
   "thyllau llofruddio; tŵr crwn y de-orllewin; tŵr mawr ar ffurf D y de-ddwyrain a rhes y neuadd o ganol y 14eg ganrif; "
   "cododd Thomas o Woodstock y porth mawr yn 1384–9 a Thŵr Woodstock yn 1385–7, â phont godi, dau borthcwlis, dwy giât, tri "
   "thwll llofruddio a phennau cerfiedig; panel â’r gair ‘Thomas’ ar y tŵr, a charreg â’r gair ‘Alianore’ a gafwyd gerllaw; ôl "
   "adeiladau coll yn y glaswellt mewn hafau sych; gwnaeth teulu Cobb y porthdy’n gartref a fflatiau mewn tri thŵr, 1885–1963; "
   "fe’i gwerthwyd i Gyngor Dosbarth Gwledig Cas-gwent yn 1963.",
   _SAM + "2353")
_s("cb07-cadw-lb-caldicot", "Cadw", "Cadw", "Listed Building 2006: Caldicot Castle (Grade I), full report", *_CADW,
   "A large motte-and-bailey castle completed in its medieval form about 1389; first fortified by Milo Fitzwalter, High "
   "Constable to King Stephen, early in the 12th century; the Great Hall seems to date from the 1340s; Thomas of Woodstock "
   "married the daughter of the last de Bohun, who died in 1373; the castle was twice held by the Crown in the 15th and 16th "
   "centuries, and dismantled after being held for the Royalist cause in the Civil War; the Buck engraving of the 1740s shows it "
   "much as it is now; J. R. Cobb bought it from the Beaufort estate in 1885 to restore as his own house, as he had restored "
   "Pembroke and Manorbier (Bradney says it was bought from the Crown by Charles Lewis of St Pierre on 7 March 1857 and sold to "
   "Cobb in 1891); Cobb was his own architect; the Woodstock Tower and Great Gatehouse were rebuilt ‘in a full and fanciful "
   "manner’, with red brick, mock timber framing, red tiles and an oak drawbridge; a Great Hall rebuilt on the first floor of the "
   "gatehouse; bought in 1963 by Chepstow Rural District Council at the urging of its clerk, the antiquary T. T. Birbeck, then "
   "passed to Monmouth District Council (1974) and Monmouthshire County Council (1996); the de Bohun Gateway has an arched "
   "gateway to the outside like one at Pembroke; three mid-14th-century two-light hall windows with cusped heads pierce the "
   "curtain; built of local rubble faced with squared blocks of local gritstone.",
   "Castell mwnt a beili mawr a orffennwyd yn ei ffurf ganoloesol tua 1389; fe’i caerwyd gyntaf gan Milo Fitzwalter, Prif "
   "Gwnstabl y Brenin Steffan, ar ddechrau’r 12fed ganrif; mae’n debyg bod y Neuadd Fawr o’r 1340au; priododd Thomas o "
   "Woodstock ferch yr olaf o deulu de Bohun, a fu farw yn 1373; bu’r castell ddwywaith yn nwylo’r Goron yn y 15fed a’r 16eg "
   "ganrif, ac fe’i datgymalwyd ar ôl ei ddal dros achos y Brenin yn y Rhyfel Cartref; mae engrafiad Buck o’r 1740au yn ei "
   "ddangos yn debyg iawn i heddiw; prynodd J. R. Cobb ef gan ystad Beaufort yn 1885 i’w adfer yn gartref iddo’i hun, fel yr "
   "adferodd Benfro a Maenorbŷr (dywed Bradney i Charles Lewis o St Pierre ei brynu gan y Goron ar 7 Mawrth 1857 a’i werthu i "
   "Cobb yn 1891); Cobb oedd ei bensaer ei hun; ailgodwyd Tŵr Woodstock a’r Porthdy Mawr ‘yn llawn a ffansïol’, â brics coch, "
   "ffrâm bren ffug, teils coch a phont godi dderw; ailgodwyd Neuadd Fawr ar lawr cyntaf y porthdy; fe’i prynwyd yn 1963 gan "
   "Gyngor Dosbarth Gwledig Cas-gwent ar anogaeth ei glerc, yr hynafiaethydd T. T. Birbeck, ac aeth wedyn i Gyngor Dosbarth "
   "Trefynwy (1974) a Chyngor Sir Fynwy (1996); mae gan Borth de Bohun borth bwaog i’r tu allan fel un ym Mhenfro; mae tair "
   "ffenestr ddeuolau o ganol y 14eg ganrif â phennau ewinog yn y llenfur; fe’i codwyd o rwbel lleol â wyneb o flociau sgwâr o "
   "garreg grut leol.",
   _LB + "2006")
_s("cb07-coxe-caldicot", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, chapter 3, pp. 18–22: Caldecot Castle", *_COXE,
   "The ruins of ‘Caldecot or Calecoyd’, which Mr Owen told Coxe was a corruption of ‘Cil y Coed, or the skirt of the wood’, "
   "stand at the edge of Caldecot Level, in a flat meadow north-east of the village, about a mile from the Bristol Channel; the "
   "marshy ground outside the moat seems once to have been flooded, perhaps by the tide, so the castle stood on a peninsula; the "
   "Nedern flows from Caerwent round its east and south sides into the Severn at Caldecot Pill; an irregular polygon 100 yards "
   "long and at most 75 yards wide; walls 5 to 9 feet thick, the towers faced with hewn grit stone ‘extremely neat and "
   "compact’; the keep a high round tower on a mound with its own ditch; the baronial hall traced by its ornamented windows; "
   "four fireplaces and herring-bone masonry in the north-east walls; Humphrey de Bohun, Earl of Hereford, did homage in 1221 "
   "and had livery of Caldecot; ‘the good earl of Hereford’ died in 1275 and was buried before the high altar of Llanthony; the "
   "last Humphrey died in 1373, leaving Eleanor, who married Thomas of Woodstock, and Mary, wife of Henry of Bolingbroke, later "
   "Henry IV (their son Henry V); Thomas’s son Humphrey was held in Trim Castle and died in 1399; Anne married Edmund, Earl of "
   "Stafford, killed at Shrewsbury; under Henry V the Bohun lands were divided and Caldecot fell to the Crown; Edward IV granted "
   "it to William Lord Herbert of Raglan, Earl of Pembroke, for his services; after Herbert fell at Banbury it changed hands "
   "again; Richard III gave it to Henry, Duke of Buckingham, beheaded at Salisbury after rising for the Earl of Richmond; his "
   "successor was beheaded in 1521 and Caldecot went to the Duchy of Lancaster; the Earls of Worcester held it on lease under "
   "Elizabeth, James I and Charles I; leased in 1675 to William Wolseley for sixty years, then to John Hanbury of Pontypool and "
   "his son Capel Hanbury Leigh; a jury of 1613 found ‘an old antient castle in Caldicott’, ‘ruinous and decayed’.",
   "Saif adfeilion ‘Caldecot neu Calecoyd’, a oedd, meddai Mr Owen wrth Coxe, yn llygriad o ‘Cil y Coed, neu odre’r coed’, ar "
   "ymyl Gwastadedd Cil-y-coed, mewn dôl wastad i’r gogledd-ddwyrain o’r pentref, tua milltir o Fôr Hafren; ymddengys i’r tir "
   "corsiog y tu allan i’r ffos fod dan ddŵr unwaith, efallai gan y llanw, fel bod y castell ar orynys; llifa’r Nedern o "
   "Gaer-went heibio i’w ochrau dwyreiniol a deheuol i Hafren ym Mhil Cil-y-coed; polygon afreolaidd 100 llath o hyd a 75 llath "
   "ar ei letaf; muriau 5 i 9 troedfedd o drwch, a’r tyrau â wyneb o garreg grut nadd ‘hynod o daclus a chryno’; y gorthwr yn "
   "dŵr crwn uchel ar dwmpath â’i ffos ei hun; olion y neuadd farwnol yn ei ffenestri addurnedig; pedwar lle tân a gwaith "
   "saethben yn y muriau gogledd-ddwyreiniol; talodd Humphrey de Bohun, Iarll Henffordd, wrogaeth yn 1221 a chafodd Gil-y-coed; "
   "bu farw ‘iarll da Henffordd’ yn 1275 a’i gladdu o flaen allor fawr Llanddewi Nant Hodni; bu farw’r Humphrey olaf yn 1373, "
   "gan adael Eleanor, gwraig Thomas o Woodstock, a Mary, gwraig Harri Bolingbroke, Harri IV wedyn (eu mab Harri V); daliwyd "
   "Humphrey fab Thomas yng nghastell Trim a bu farw yn 1399; priododd Anne ag Edmund, Iarll Stafford, a laddwyd yn Amwythig; "
   "dan Harri V rhannwyd tiroedd Bohun ac aeth Cil-y-coed i’r Goron; rhoddodd Edward IV ef i Wiliam Arglwydd Herbert o Raglan, "
   "Iarll Penfro, am ei wasanaeth; wedi i Herbert syrthio yn Banbury newidiodd ddwylo eto; rhoddodd Rhisiart III ef i Harri, Dug "
   "Buckingham, a dorrwyd ei ben yn Salisbury ar ôl codi dros Iarll Richmond; torrwyd pen ei olynydd yn 1521 ac aeth "
   "Cil-y-coed i Ddugiaeth Caerhirfryn; daliai Ieirll Caerwrangon ef ar les dan Elisabeth, Iago I a Siarl I; fe’i gosodwyd yn "
   "1675 i William Wolseley am drigain mlynedd, yna i John Hanbury o Bont-y-pŵl a’i fab Capel Hanbury Leigh; cafodd rheithgor "
   "yn 1613 ‘an old antient castle in Caldicott’, ‘ruinous and decayed’.",
   _AO + "historicaltourin00coxe")
_s("cb07-coxe-pill", "Coxe, Monmouthshire", "Coxe, Sir Fynwy",
   "An Historical Tour in Monmouthshire, introduction: the Julia Strata and Caldecot Pill", *_COXE,
   "Between the mouth of the Wye and Caldecot Level the only safe landing places were the New Passage and Caldecot Pill; Coxe "
   "followed his friend Mr Leman in taking Caldecot Pill as the Romans’ landing place; he found an old paved causeway between "
   "the Nedern and the east gate of Caerwent; Mr Evans traced the Julia Strata from the Pill through Caldecot village, west of "
   "the castle, towards Caerwent; Coxe thought the castle ‘might have been the site of a Roman post’.",
   "Rhwng aber Gwy a Gwastadedd Cil-y-coed yr unig fannau glanio diogel oedd y New Passage a Phil Cil-y-coed; dilynodd Coxe ei "
   "gyfaill Mr Leman wrth gymryd Pil Cil-y-coed yn fan glanio’r Rhufeiniaid; cafodd sarn hen balmantog rhwng y Nedern a phorth "
   "dwyreiniol Caer-went; olrheiniodd Mr Evans y Julia Strata o’r Pil drwy bentref Cil-y-coed, i’r gorllewin o’r castell, tua "
   "Chaer-went; credai Coxe y gallai’r castell fod ar safle gwersyll Rhufeinig.",
   _AO + "historicaltourin00coxe")
_s("cb07-clark-caldicot", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, introduction: round keeps and vaulted gateways", *_CLARK,
   "‘At Caldecot, a fine old Bohun castle, admirably described by Mr. Octavius Morgan, is a round tower, probably Early "
   "English, having a ditch of its own’; it crowns a small and evidently artificial mound and is now a mural tower on the line "
   "of the outer wall, its core possibly the keep of an earlier castle; Clark lists among cylindrical keeps Brunless, probably "
   "Caldecot, Coningsborough, Dolbadarn, Launceston, Pembroke, Penrice, Skenfrith and Tretower; ribs passing diagonally, ‘in "
   "the manner employed at Caldecot’, vault a compartment of a gate passage.",
   "‘Yng Nghil-y-coed, hen gastell gwych teulu Bohun, a ddisgrifiwyd yn wych gan Mr Octavius Morgan, mae tŵr crwn, Seisnig "
   "Cynnar mae’n debyg, â’i ffos ei hun’; mae ar ben twmpath bach a wnaed gan ddyn ac mae bellach yn dŵr ar linell y mur "
   "allanol, a’i graidd efallai’n orthwr castell cynharach; ymhlith y gorthwrau crwn rhestra Clark Brunless, Cil-y-coed mae’n "
   "debyg, Coningsborough, Dolbadarn, Launceston, Penfro, Pen-rhys, Ynysgynwraidd a Thretŵr; mae asennau croesgornel, ‘yn y "
   "dull a ddefnyddiwyd yng Nghil-y-coed’, yn cromennu adran o lwybr porth.",
   _AO + "medivalmilitarya01clar")
_s("cb07-lloyd1-caradog", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, chapter on the kingdoms of the south-east, note 281", *_LLOYD,
   "The royal court of ‘Lisarcors’ was somewhere in lower Gwent, ‘and so too the “palacium” to which King Caradog ab Ynyr "
   "moved when he resigned Caerwent to St. Tathan, for it was between that city and the Severn, perhaps at Caldicot’ (from the "
   "Life of St Tathan).",
   "Roedd llys brenhinol ‘Lisarcors’ rywle yng Ngwent Isaf, ‘ac felly hefyd y “palacium” y symudodd y Brenin Caradog ab Ynyr "
   "iddo pan roddodd Gaer-went i Sant Tathan, oherwydd yr oedd rhwng y ddinas honno a Hafren, yng Nghil-y-coed efallai’ (o "
   "Fuchedd Sant Tathan).",
   _AO + "historyofwalesfr01lloyuoft")

# ---------- Oystermouth ----------
_s("cb07-cadw-lb-oyster", "Cadw", "Cadw", "Listed Building 11518: Oystermouth Castle (Grade I), full report", *_CADW,
   "Founded about 1107 by William de Londres; the first castle, probably of timber, is said to have been destroyed in the Welsh "
   "rising of 1136 and was rebuilt by Maurice de Londres, whose keep partly survives; captured by the Welsh in 1215 and held "
   "until 1220; John de Braose, lord of Gower, probably rebuilt it soon after, enlarging the keep into a hall block, and the "
   "north-west and west blocks followed; William de Braose probably built the gatehouse and curtain walls in 1256–66; Edward I "
   "stayed two nights in 1284; attacked in the rising of Rhys ap Maredudd in 1287; the chapel block is credited to Alina, last "
   "of the de Braose line, resident 1327–31, or to her son John, Lord Mowbray, who was ordered to strengthen the defences in "
   "1335; ruinous by the 1530s according to Leland; service buildings became cottages and the gatehouse was lived in in the "
   "18th and 19th centuries; George Grant Francis restored the chapel block in the 1840s; sold by the Duke of Beaufort to "
   "Swansea borough council in 1927; a roughly triangular court; a tunnel-vaulted gate passage with one portcullis slot; a "
   "porch of the early 14th century with its own portcullis slot; beam sockets for a screens passage and minstrels’ gallery; a "
   "kitchen with a great fireplace; cisterns; a watchtower with a hooded fireplace; the upper-storey chapel with two-light "
   "windows, a three-light east window, recesses said to be confessionals and a cusped piscina; listed grade I ‘as a major "
   "medieval castle of S Wales’.",
   "Fe’i sefydlwyd tua 1107 gan William de Londres; dywedir i’r castell cyntaf, o bren mae’n debyg, gael ei ddinistrio yng "
   "ngwrthryfel Cymreig 1136 ac fe’i hailgodwyd gan Maurice de Londres, y mae rhan o’i orthwr yn aros; fe’i cipiwyd gan y "
   "Cymry yn 1215 a’i ddal tan 1220; mae’n debyg i John de Braose, arglwydd Gŵyr, ei ailgodi’n fuan wedyn, gan ehangu’r "
   "gorthwr yn floc neuadd, a dilynodd y blociau gogledd-orllewinol a gorllewinol; mae’n debyg i William de Braose godi’r "
   "porthdy a’r llenfuriau yn 1256–66; arhosodd Edward I ddwy noson yn 1284; ymosodwyd arno yng ngwrthryfel Rhys ap Maredudd yn "
   "1287; priodolir bloc y capel i Alina, yr olaf o linach de Braose, a drigai yno 1327–31, neu i’w mab John, Arglwydd "
   "Mowbray, a orchmynnwyd i gryfhau’r amddiffynfeydd yn 1335; yn adfail erbyn y 1530au yn ôl Leland; aeth yr adeiladau "
   "gwasanaeth yn fythynnod a bu pobl yn byw yn y porthdy yn y 18fed a’r 19eg ganrif; adferodd George Grant Francis floc y "
   "capel yn y 1840au; fe’i gwerthwyd gan Ddug Beaufort i gyngor bwrdeistref Abertawe yn 1927; cwrt bras-drionglog; llwybr "
   "porth â chromen faril ac un rhigol porthcwlis; cyntedd o ddechrau’r 14eg ganrif â’i rigol porthcwlis ei hun; tyllau trawst "
   "i sgrîn ac oriel y cerddorion; cegin â lle tân mawr; cronfeydd dŵr; tŵr gwylio â lle tân cwfl; y capel ar y llawr uchaf â "
   "ffenestri deuolau, ffenestr ddwyreiniol deirolau, cilfachau y dywedir eu bod yn gyffesgelloedd a phiscina ewinog; "
   "rhestredig gradd I ‘fel un o gestyll canoloesol mawr De Cymru’.",
   _LB + "11518")
_s("cb07-cadw-sam-oyster", "Cadw", "Cadw", "Scheduled Monument GM007: Oystermouth Castle", *_CADW,
   "The same history as the listed-building report: founded about 1107 by William de Londres; destroyed in 1136 and rebuilt by "
   "Maurice de Londres; captured by the Welsh in 1215 and held until 1220; rebuilt under John de Braose; gatehouse and curtain "
   "walls probably 1256–66; Edward I stayed two nights in 1284; attacked in 1287; the chapel block of Alina or John, Lord "
   "Mowbray; ruinous by the 1530s; restored in part by George Grant Francis in the 1840s.",
   "Yr un hanes ag adroddiad yr adeilad rhestredig: fe’i sefydlwyd tua 1107 gan William de Londres; fe’i dinistriwyd yn 1136 "
   "a’i ailgodi gan Maurice de Londres; fe’i cipiwyd gan y Cymry yn 1215 a’i ddal tan 1220; fe’i hailgodwyd dan John de "
   "Braose; y porthdy a’r llenfuriau tua 1256–66 mae’n debyg; arhosodd Edward I ddwy noson yn 1284; ymosodwyd arno yn 1287; "
   "bloc capel Alina neu John, Arglwydd Mowbray; yn adfail erbyn y 1530au; fe’i hadferwyd yn rhannol gan George Grant Francis "
   "yn y 1840au.",
   _SAM + "2860")
_s("cb07-lloyd2-1215", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 645 and note 168: Llywelyn the Great, 1215", *_LLOYD,
   "On 27 May 1215 Maelgwn and Rhys invaded Dyfed; ‘the younger Rhys swept the coast of the Bristol Channel from Swansea to "
   "Carmarthen’; note 168: four castles in Gower were taken by Rhys, Loughor, ‘Castell Hu’, Oystermouth (= Ystum Llwynarth) "
   "and ‘Seinhenyd’.",
   "Ar 27 Mai 1215 goresgynnodd Maelgwn a Rhys Ddyfed; ‘ysgubodd y Rhys ieuengaf arfordir Môr Hafren o Abertawe i "
   "Gaerfyrddin’; nodyn 168: cipiodd Rhys bedwar castell yng Ngŵyr, Casllwchwr, ‘Castell Hu’, Ystumllwynarth a ‘Seinhenyd’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb07-lloyd2-1219", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, p. 658: Llywelyn the Great and the house of Breos", *_LLOYD,
   "In 1219 Llywelyn gave his daughter Margaret to the young John de Breos, who was seeking to win back the family estates from "
   "his uncle Reginald; ‘Llywelyn took Gower from Rhys Gryg to bestow it upon John, and in December, 1221, encouraged him to "
   "repair the demolished castle of Swansea’.",
   "Yn 1219 rhoddodd Llywelyn ei ferch Margaret i’r John de Breos ifanc, a geisiai adennill ystadau’r teulu gan ei ewythr "
   "Reginald; ‘cymerodd Llywelyn Ŵyr gan Rys Gryg i’w roi i John, ac ym mis Rhagfyr 1221 fe’i hanogodd i atgyweirio castell "
   "Abertawe a ddymchwelwyd’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb07-lloyd2-gower", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. II, pp. 429–30 and 503: Gower under Henry I, and the sons of Gruffudd ap Rhys", *_LLOYD,
   "Gower had been vested in Hywel ap Goronwy and on his death Henry I granted it to his friend Earl Henry of Warwick, ‘who "
   "fixed the centre of the lordship at the mouth of the Tawe and thus became the founder of Swansea’; English settlers came to "
   "the peninsula, and the distinction ‘which has lasted to our own day, between Welsh and English Gower’ began; about 1151 "
   "Maredudd and Rhys, sons of Gruffudd ap Rhys, crossed the Loughor into Gower, destroyed the castle that guarded the river "
   "crossing, and laid the region waste; ‘East and west their power was felt’.",
   "Roedd Gŵyr wedi’i roi i Hywel ap Goronwy ac ar ei farw rhoddodd Harri I ef i’w gyfaill yr Iarll Harri o Warwick, ‘a "
   "osododd ganolfan yr arglwyddiaeth wrth aber Tawe a thrwy hynny sefydlu Abertawe’; daeth gwladychwyr Saesneg i’r penrhyn, a "
   "dechreuodd y gwahaniaeth ‘sydd wedi para hyd ein dydd ni, rhwng Gŵyr Gymraeg a Gŵyr Saesneg’; tua 1151 croesodd Maredudd "
   "a Rhys, meibion Gruffudd ap Rhys, afon Llwchwr i Ŵyr, dinistrio’r castell a warchodai’r rhyd, ac anrheithio’r wlad; ‘teimlwyd "
   "eu grym i’r dwyrain ac i’r gorllewin’.",
   _AO + "historyofwalesfr02lloyuoft")
_s("cb07-lloyd1-illtud", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales, vol. I, pp. 146 and 280–1, notes 102 and 235: Illtud and Ystum Llwynarth", *_LLOYD,
   "Lloyd writes that the stories of Illtud’s ‘austere seclusion at Oystermouth’ were ‘reverently heard by later generations’; within the commote of "
   "Gower lay Llangyfelach, ‘Ystum Llwynarth, now known as Oystermouth, where Illtud lived in holy seclusion’, where an altar "
   "was pointed out that hung in mid air with no visible support, and Llandeilo Ferwallt; note 235 gives the Historia "
   "Brittonum, c. 71, where the form is ‘Loyngarth’.",
   "Clywid hanesion am ‘encil llym Illtud yn Ystumllwynarth’ ‘yn barchus gan genedlaethau diweddarach’; yng nghwmwd Gŵyr yr "
   "oedd Llangyfelach, ‘Ystum Llwynarth, a elwir bellach yn Oystermouth, lle bu Illtud yn byw mewn encil sanctaidd’, lle "
   "dangosid allor a grogai yn yr awyr heb ddim i’w chynnal, a Llandeilo Ferwallt; mae nodyn 235 yn rhoi’r Historia Brittonum, "
   "pen. 71, lle ceir y ffurf ‘Loyngarth’.",
   _AO + "historyofwalesfr01lloyuoft")
_s("cb07-lom-1287", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 137–8: the Earls of Gloucester and Hertford", *_LOM,
   "After the North Wales campaign Edward I visited South Wales and at Neath gave Abbot Adam ‘a very beautiful baudekin’; in 1287 Rhys ap Maredudd rose; by 11 June he had taken divers "
   "castles in the west and was advancing on Swansea, which he attacked and burned on 27 June, ‘and then burnt Oystermouth "
   "Castle in Gower’.",
   "Ar ôl yr ymgyrch yng Ngogledd Cymru ymwelodd Edward I â De Cymru a rhoi i’r Abad Adam yng Nghastell-nedd ‘a very beautiful baudekin’; yn 1287 cododd Rhys ap Maredudd; erbyn 11 Mehefin roedd "
   "wedi cipio sawl castell yn y gorllewin ac yn symud ar Abertawe, a losgodd ar 27 Mehefin, ‘ac yna llosgi Castell "
   "Ystumllwynarth yng Ngŵyr’.",
   _AO + "landofmorganbein00clarrich")
_s("cb07-lom-1141", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, p. 51: the chief lords", *_LOM,
   "According to the Gloucester cartulary, Maurice, son of William de Londres, made his gifts in 1141: St Michael of Ewenny, "
   "St Bride’s with the chapel of Ogmore, and the churches of St Michael of Colwinston, of Oystermouth in Gower, and of Pembrey.",
   "Yn ôl cartwlari Caerloyw, gwnaeth Maurice, mab William de Londres, ei roddion yn 1141: Sant Mihangel Ewenni, Sain Ffraid "
   "gyda chapel Ogwr, ac eglwysi Sant Mihangel Tregolwyn, Ystumllwynarth yng Ngŵyr, a Phen-bre.",
   _AO + "landofmorganbein00clarrich")
_s("cb07-lewis-oyster", "Lewis (1849)", "Lewis (1849)", "A Topographical Dictionary of Wales: Oystermouth", *_LEWIS,
   "On a picturesque knoll north-west of the church are ‘the majestic remains of Oystermouth Castle, erected by the Normans, "
   "and forming one of the most interesting specimens of ancient military architecture now remaining in the principality’; "
   "the ruins had been so overgrown with ivy and choked with rubbish that their outline could hardly be seen, but in 1843 the "
   "Duke of Beaufort, its owner, had it restored: the stately hall, the immense kitchen and the guard-room were opened up, the "
   "chapel windows restored, and a piscina and frescoes found in the chapel, which stands at the north-east end and is the most "
   "elegant part of the building; the village lies under a high limestone rock that keeps the sun from it for several months in winter, but is much visited in summer; the high grounds command noble views over the bays of Swansea and Carmarthen, the peninsula of Gower and the Bristol Channel; the castle is ascribed by some to Henry de Beaumont and by others to Richard de Granville.",
   "Ar fryncyn hardd i’r gogledd-orllewin o’r eglwys mae ‘gweddillion mawreddog Castell Ystumllwynarth, a godwyd gan y "
   "Normaniaid, ac un o’r enghreifftiau mwyaf diddorol o hen bensaernïaeth filwrol sy’n aros yn y dywysogaeth’; roedd yr "
   "adfeilion mor llawn o eiddew a rwbel fel mai prin y gellid gweld eu hamlinell, ond yn 1843 trefnodd Dug Beaufort, ei "
   "berchennog, iddo gael ei adfer: agorwyd y neuadd urddasol, y gegin enfawr a’r ystafell warchod, adferwyd ffenestri’r capel, "
   "a chafwyd piscina a ffresgoau yn y capel, sydd yn y pen gogledd-ddwyreiniol ac sy’n rhan fwyaf cain yr adeilad; saif y pentref dan graig galch uchel sy’n cadw’r haul oddi arno am fisoedd yn y gaeaf, ond daw llawer o ymwelwyr yno yn yr haf; ceir golygfeydd gwych o’r tir uchel dros faeau Abertawe a Chaerfyrddin, penrhyn Gŵyr a Môr Hafren; priodolir "
   "y castell gan rai i Henry de Beaumont a chan eraill i Richard de Granville.",
   _BHO + "pp271-274")

# ---------- Oxwich ----------
_s("cb07-cadw-lb-oxwich", "Cadw", "Cadw", "Listed Building 11530: Oxwich Castle (Grade I), full report", *_CADW,
   "Fragments in the north-east range may be of the medieval castle, or the tower 150 m to the north-east may mark it; the de "
   "la Mere family held it down to the 13th century, then the Penrice family, and before 1459 the Mansels, who rebuilt it; "
   "Rice Merrick wrote in 1578 that it was ‘lately re-edified or repaired by Sr. Ed: Mansell, kt.’ and named Sir Rice Mansel "
   "as builder of the earlier part; the Royal Commission took the south-east range to be Sir Rice’s of the 1520s or 1530s and "
   "the north-east range, with great hall, long gallery and east tower, to be Sir Edward’s of the 1560s or 1570s, a reading "
   "since challenged; the Mansels left about 1630 and the north-east range fell into ruin, while the south-east range was a "
   "farmhouse; the Mansels are described as of a ‘powerful gentry class whose lifestyle resembled that of past feudal magnates’; the courtyard is square; the north-east range had three tower-like projections and ten small windows staggered to light stair landings, and a fireplace with stone cupboards each side; the gateway has a four-centred arch of Sutton stone, a panel of the Mansel arms quartered with Penrice and "
   "Scurlage with Rice Mansel’s initials, and a high arch with a machicolation slot and parapet walk; five windows of the long "
   "gallery survive; a hall window of three tiers of lights; the east tower has six storeys of Tudor windows, its sunlit side "
   "‘to be seen to good effect from Oxwich Bay’; a vaulted kitchen and undercroft vaults; now in the care of Cadw; listed "
   "grade I ‘as an Elizabethan prodigy house of national importance to Wales’.",
   "Gall darnau yn y rhes ogledd-ddwyreiniol fod o’r castell canoloesol, neu gall y tŵr 150 m i’r gogledd-ddwyrain ddangos ei "
   "safle; teulu de la Mere a’i daliai hyd y 13eg ganrif, yna teulu Penrice, a chyn 1459 y Manseliaid, a’i hailgododd; "
   "ysgrifennodd Rice Merrick yn 1578 ei fod ‘lately re-edified or repaired by Sr. Ed: Mansell, kt.’ ac enwodd Syr Rice Mansel "
   "yn adeiladydd y rhan gynharach; barnodd y Comisiwn Brenhinol mai rhes y de-ddwyrain oedd gwaith Syr Rice yn y 1520au neu’r "
   "1530au ac mai’r rhes ogledd-ddwyreiniol, â’r neuadd fawr, yr oriel hir a’r tŵr dwyreiniol, oedd gwaith Syr Edward yn y "
   "1560au neu’r 1570au, darlleniad a heriwyd ers hynny; gadawodd y Manseliaid tua 1630 ac aeth y rhes ogledd-ddwyreiniol yn "
   "adfail, tra bu rhes y de-ddwyrain yn ffermdy; disgrifir y Manseliaid fel rhan o ‘ddosbarth bonedd pwerus yr oedd ei ffordd o fyw yn debyg i un yr hen arglwyddi ffiwdal’; mae’r cwrt yn sgwâr; roedd gan y rhes ogledd-ddwyreiniol dri ymwthiad tebyg i dyrau a deg ffenestr fach ar wahanol lefelau i oleuo landinau’r grisiau, a lle tân â chypyrddau carreg bob ochr; mae gan y porth fwa pedwar-canolbwynt o garreg Sutton, panel o arfau Mansel "
   "wedi’u chwarteru â Penrice a Scurlage â llythrennau Rice Mansel, a bwa uchel â rhigol tafl-dwll a rhodfa barapet; erys pum "
   "ffenestr o’r oriel hir; ffenestr neuadd o dair rhes o olau; mae gan y tŵr dwyreiniol chwe llawr o ffenestri Tuduraidd, a’i "
   "ochr heulog ‘i’w gweld ar ei gorau o Fae Oxwich’; cegin gromennog a chromgelloedd; yng ngofal Cadw bellach; rhestredig "
   "gradd I ‘fel plasty rhyfeddol Elisabethaidd o bwys cenedlaethol i Gymru’.",
   _LB + "11530")
_s("cb07-cadw-lb-dovecote", "Cadw", "Cadw", "Listed Building 22544: Oxwich Castle Dovecote (Grade II)", *_CADW,
   "Probably 15th or 16th century, perhaps of the time of Sir Rice Mansel’s rebuilding; a round dovecote of local limestone "
   "rubble, about two-thirds of its wall standing, its domed roof lost; the wall about 0.9 m thick; about 3 m across at the "
   "base; eleven rows of nesting boxes inside.",
   "O’r 15fed neu’r 16eg ganrif mae’n debyg, efallai o gyfnod ailgodi Syr Rice Mansel; colomendy crwn o rwbel calchfaen lleol, "
   "tua dwy ran o dair o’i fur yn sefyll, a’i do cromennog wedi mynd; y mur tua 0.9 m o drwch; tua 3 m ar draws ar y gwaelod; "
   "un rhes ar ddeg o nythod y tu mewn.",
   _LB + "22544")
_s("cb07-cadw-sam-oxtower", "Cadw", "Cadw", "Scheduled Monument GM472: Tower NE of Oxwich Castle", *_CADW,
   "A stone tower, probably medieval, on a rock outcrop north-east of Oxwich Castle; rectangular, of limestone rubble, 11 m by "
   "8 m with walls about 1.5 m thick; it fits with the rectangular keeps of other lesser castles of Glamorgan and may be what "
   "survives of the forerunner of the 16th-century castle.",
   "Tŵr carreg, canoloesol mae’n debyg, ar frigiad craig i’r gogledd-ddwyrain o Gastell Oxwich; petryal, o rwbel calchfaen, 11 m "
   "wrth 8 m â muriau tua 1.5 m o drwch; mae’n debyg i orthwrau petryal cestyll llai eraill Morgannwg a gall fod yn weddill "
   "rhagflaenydd castell yr 16eg ganrif.",
   _SAM + "608")
_s("cb07-cadw-visit-oxwich", "Cadw", "Cadw", "Oxwich Castle (visitor page)", *_CADW,
   "Towering above Oxwich Bay, Oxwich ‘isn’t really a castle at all’ but a Tudor manor house built by an ambitious father and "
   "son, whose mock-military flourishes were about rising in society, not defence; the gateway bears the arms of Sir Rice "
   "Mansel; his south range, a farmhouse for about 200 years until 1954, is still whole; his son Edward’s east range, with its "
   "two-storey hall and long gallery with sea views, is a ruin; outside the courtyard is a great dovecote with 300 nests; the "
   "castle is still owned by descendants of the Mansel family; open for guided tours on chosen days; the courtyard is cobbled, a single wooden staircase leads to the bedroom and upper levels, and the lower rooms are dim with low ceilings.",
   "Yn codi uwchben Bae Oxwich, ‘nid castell mo Oxwich mewn gwirionedd’ ond maenordy Tuduraidd a godwyd gan dad a mab "
   "uchelgeisiol, a’u haddurniadau milwrol yn ymwneud â chodi yn y byd, nid ag amddiffyn; mae arfau Syr Rice Mansel ar y porth; "
   "mae ei res ddeheuol, a fu’n ffermdy am tua 200 mlynedd hyd 1954, yn gyfan o hyd; mae rhes ddwyreiniol ei fab Edward, â’i "
   "neuadd ddeulawr a’i horiel hir â golygfeydd o’r môr, yn adfail; y tu allan i’r cwrt mae colomendy mawr â 300 o nythod; "
   "mae’r castell yn eiddo i ddisgynyddion teulu Mansel o hyd; ar agor i deithiau tywys ar ddyddiau penodol; mae’r cwrt yn goblog, mae un grisiau pren yn arwain i’r ystafell wely a’r lloriau uchaf, ac mae’r ystafelloedd isaf yn dywyll â nenfydau isel.",
   "https://cadw.gov.wales/visit/places-to-visit/oxwich-castle")
_s("cb07-lewis-oxwich", "Lewis (1849)", "Lewis (1849)", "A Topographical Dictionary of Wales: Oxwich", *_LEWIS,
   "A parish on the western shore of Oxwich Bay, 14 miles from Swansea by way of Penrice and 13 across the sands; the bay has "
   "deep water at all tides and good anchorage, smooth sands on the north, high cliffs on the east and wooded hills on the "
   "west; limestone was blasted and shipped in small vessels to Devon; lobsters and crabs were caught; the church of St "
   "Illtyd stands at the foot of a hill by the bay, very picturesque as seen from the sands, with an altar-tomb bearing the effigies of a knight and his lady; on the "
   "hill above the village are the ruins of Oxwich Castle, ‘intended rather as a residence than as a place of strength’, a "
   "great tower, state apartments and a range used as a farmhouse; the tower has six storeys, lit by many windows irregularly "
   "placed.",
   "Plwyf ar lan orllewinol Bae Oxwich, 14 milltir o Abertawe drwy Ben-rhys a 13 ar draws y tywod; mae dŵr dwfn yn y bae ar "
   "bob llanw ac angorfa dda, tywod llyfn ar y gogledd, clogwyni uchel ar y dwyrain a bryniau coediog ar y gorllewin; "
   "ffrwydrid calchfaen a’i gludo mewn llongau bach i Ddyfnaint; delid cimychiaid a chrancod; saif eglwys Sant Illtud wrth "
   "droed bryn ger y bae, â beddrod allor a delwau marchog a’i arglwyddes; ar y bryn uwchben y pentref mae adfeilion Castell "
   "Oxwich, ‘a fwriadwyd yn breswylfa yn hytrach nag yn gadarnle’, tŵr mawr, ystafelloedd crand a rhes a ddefnyddid yn ffermdy; "
   "mae gan y tŵr chwe llawr, a llawer o ffenestri wedi’u gosod yn afreolaidd.",
   _BHO + "pp271-274")
_s("cb07-cartae-penres", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta de Glamorgancia, vol. III, nos. 909–912 (1323) and vol. IV (1352, 1383)", *_CART,
   "On 18 May 1323 Robert de Penres quitclaimed to William de la Lake, rector of Oxwich, his goods and chattels in the manor "
   "of Oxwich, a deed endorsed ‘A graunte of the manor of Oxwich from Robert Penrice, kt.’; on 5 March 1352, in the court of "
   "John de Mowbray at Swansea, the manor and advowson of Oxwich were settled on John, son of Robert de Penres, and Johanna "
   "his wife, before witnesses including Richard Turberville, John de la Beere, Robert de la Mare, Richard Scurlage and Richard "
   "Mansel; on 5 October 1383 John de Horton of Swansea granted to John de Penrees, lord of Oxwich, the site of a burgage in "
   "the castle bailey of Swansea.",
   "Ar 18 Mai 1323 rhyddhaodd Robert de Penres i William de la Lake, rheithor Oxwich, ei nwyddau a’i eiddo ym maenor Oxwich, "
   "gweithred a ardystiwyd ‘A graunte of the manor of Oxwich from Robert Penrice, kt.’; ar 5 Mawrth 1352, yn llys John de "
   "Mowbray yn Abertawe, sicrhawyd maenor ac eiriolaeth Oxwich i John, mab Robert de Penres, a Johanna ei wraig, gerbron "
   "tystion gan gynnwys Richard Turberville, John de la Beere, Robert de la Mare, Richard Scurlage a Richard Mansel; ar 5 "
   "Hydref 1383 rhoddodd John de Horton o Abertawe i John de Penrees, arglwydd Oxwich, safle bwrdais ym meili castell Abertawe.",
   _AO + "cartaeetaliamuni03claruoft")
_s("cb07-cartae-mansel", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta de Glamorgancia, vol. IV, p. 1441: note on the Mansels and Scurlages", *_CART,
   "The Gower Mansels descend from Walter Mansell of Missenden; his grandson Richard married Lucy Scurlage of Scurlage, and "
   "their son Hugh married Isabel Penrice, ‘and so acquired Penrice Castle, one of the three keys of Gower, and became the "
   "chief of the local landowners’; ‘They seem to have resided at Oxwich House or Castle until the Reformation’, soon after "
   "which Sir Rice Mansell bought the dissolved abbey of Margam and the family moved there, building a house from the abbey’s "
   "materials; the Scurlages were said to descend from a settler who held the manor called Scurlage Castle, in Llanddewi parish in Gower; Philip Scurlage of Gower married Margaret, daughter and heiress of Sir Richard Stackpole, and was father of Lucy, who married Richard Mansell.",
   "Mae Manseliaid Gŵyr yn disgyn o Walter Mansell o Missenden; priododd ei ŵyr Richard â Lucy Scurlage o Scurlage, a "
   "phriododd eu mab Hugh ag Isabel Penrice, ‘a thrwy hynny cael Castell Pen-rhys, un o dair allwedd Gŵyr, a dod yn bennaf "
   "dirfeddiannwr y fro’; ‘Ymddengys iddynt fyw yn Nhŷ neu Gastell Oxwich hyd y Diwygiad’, ac yn fuan wedyn prynodd Syr Rice "
   "Mansell abaty Margam wedi’i ddiddymu ac aeth y teulu yno, gan godi tŷ o ddefnyddiau’r abaty; dywedid bod teulu Scurlage yn disgyn o wladychwr a ddaliai’r faenor a elwid Castell Scurlage, ym mhlwyf Llanddewi yng Ngŵyr; priododd Philip Scurlage o Ŵyr â Margaret, merch ac aeres Syr Richard Stackpole, ac ef oedd tad Lucy, a briododd â Richard Mansell.",
   _AO + "cartaeetaliamuni04claruoft")
_s("cb07-cartae-leases", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta de Glamorgancia, vol. V, nos. 1303, 1305 and 1458: leases by the lords of Oxwich", *_CART,
   "4 October 1516: lease by Rice Mauncell, esquire, lord of Oxwich, to Philip Cradock of a tenement for 99 years at 20s a "
   "year, sealed with a small signet of a hand grasping a dagger; 19 August 1517: lease by Rice Mauncell, lord of Oxwich, of "
   "a ‘were plasse’ (weir place) on ‘Oxmoche sonde’ (Oxwich sand) for ninety-nine years at 16d a year; 1 April 1579: lease by "
   "‘Edward Maunsell of Oxenwych in the countee of Glamorgan knight’ to Thomas Curteis of Penrice and his family.",
   "4 Hydref 1516: les gan Rice Mauncell, yswain, arglwydd Oxwich, i Philip Cradock o dyddyn am 99 mlynedd am 20s y flwyddyn, "
   "dan sêl fechan o law yn gafael mewn dagr; 19 Awst 1517: les gan Rice Mauncell, arglwydd Oxwich, o ‘were plasse’ (lle cored) "
   "ar ‘Oxmoche sonde’ (tywod Oxwich) am naw deg naw mlynedd am 16c y flwyddyn; 1 Ebrill 1579: les gan ‘Edward Maunsell of "
   "Oxenwych in the countee of Glamorgan knight’ i Thomas Curteis o Ben-rhys a’i deulu.",
   _AO + "cartaeetaliamuni05claruoft")
_s("cb07-clark-penrice", "Clark, Military Architecture", "Clark, Military Architecture",
   "Mediaeval Military Architecture in England, vol. II, pp. 353–4: Penrice", *_CLARK,
   "Penrice, anciently Penrees, in West Gower, is inferior only to Caerphilly, Cardiff and Coity in the area within its walls; "
   "it ‘stands at the bottom of Oxwich Bay, a mile within the shore, and about 150 feet above the sea’, backed by the ridge of "
   "Cefn Bryn.",
   "Pen-rhys, Penrees gynt, yng Ngorllewin Gŵyr, sydd yn ail yn unig i Gaerffili, Caerdydd a Choety yn yr arwynebedd o fewn ei "
   "furiau; ‘saif ym mhen draw Bae Oxwich, filltir o’r lan, a thua 150 troedfedd uwchlaw’r môr’, â chefnen Cefn Bryn y tu ôl "
   "iddo.",
   _AO + "mediaevalmilitar02clar")

# ---------- Candleston ----------
_s("cb07-cadw-lb-candleston", "Cadw", "Cadw", "Listed Building 11230: Candleston Castle (Grade II*), full report", *_CADW,
   "The tower remains of a 14th-century fortified manor house built by the de Cantelupes; the hall block was added about 1500; "
   "in the 16th and 17th centuries it was owned by the Herbert family of Swansea and Neath, who added a wing with an outshut "
   "and a stable; Sir John Nicholl, who bought Candleston with the Merthyr Mawr estate in 1804, lived in it while his new house "
   "was built in 1806–9, and brick dressings mark his alterations; afterwards abandoned; a two-storey hall range over an "
   "undercroft, a two-stage tower at its south end with a vaulted undercroft, a mural stair, an upper chamber with a "
   "garderobe, and a doorway to the wall walk; a faceted curtain wall forming a rough D-shape, with 19th-century battlements; "
   "the first-floor hall has ‘a fine Tudor-Gothic chimneypiece’ with shafts and foliage trails; listed grade II* as ‘an "
   "important example of a medieval fortified house’.",
   "Y tŵr sy’n weddill o faenordy caerog o’r 14eg ganrif a godwyd gan deulu de Cantelupe; ychwanegwyd bloc y neuadd tua 1500; "
   "yn yr 16eg a’r 17eg ganrif roedd yn eiddo i deulu Herbert o Abertawe a Chastell-nedd, a ychwanegodd adain â thwlc a stabl; "
   "bu Syr John Nicholl, a brynodd Candleston gydag ystad Merthyr Mawr yn 1804, yn byw ynddo tra codid ei dŷ newydd yn 1806–9, "
   "ac mae addurniadau brics yn dangos ei newidiadau; fe’i gadawyd wedyn; rhes neuadd ddeulawr dros gromgell, tŵr deulawr yn "
   "ei phen deheuol â chromgell, grisiau yn y mur, siambr uchaf â geudy, a drws i rodfa’r mur; llenfur amlochrog ar ffurf D "
   "fras, â bylchfuriau o’r 19eg ganrif; yn y neuadd ar y llawr cyntaf mae ‘simnai Duduraidd-Gothig wych’ â siafftiau a "
   "dail cerfiedig; rhestredig gradd II* fel ‘enghraifft bwysig o dŷ caerog canoloesol’.",
   _LB + "11230")
_s("cb07-cadw-sam-candleston", "Cadw", "Cadw", "Scheduled Monument GM095: Candleston Castle", *_CADW,
   "A 14th-century tower house on flat ground above a small stream on the edge of the Merthyr Mawr Warren sand dunes, with a "
   "semicircular curtain wall on the edge of the valley to the west, up to 2.5 m high, with five battlements surviving at the "
   "north end; house walls about 1 m thick and 6–7 m high in places: a rectangular core with a square keep at one end and "
   "wings projecting east and west; the scheduled area, 70 m by 50 m, takes in the tower, domestic range, courtyard and "
   "stable block.",
   "Tŵr-dŷ o’r 14eg ganrif ar dir gwastad uwchben nant fechan ar ymyl twyni tywod Cwningar Merthyr Mawr, â llenfur hanner "
   "crwn ar ymyl y cwm i’r gorllewin, hyd at 2.5 m o uchder, a phum bwlch-fur yn aros yn y pen gogleddol; muriau’r tŷ tua 1 m o "
   "drwch a 6–7 m o uchder mewn mannau: craidd petryal â gorthwr sgwâr yn un pen ac adenydd i’r dwyrain a’r gorllewin; mae’r "
   "ardal gofrestredig, 70 m wrth 50 m, yn cynnwys y tŵr, y rhes ddomestig, y cwrt a’r stablau.",
   _SAM + "2243")
_s("cb07-heneb-warren", "Heneb (Glamorgan-Gwent)", "Heneb (Morgannwg-Gwent)",
   "Merthyr Mawr, Kenfig and Margam Burrows: Merthyr Mawr Warren (historic landscape character area)", *_HENEB,
   "A nationally important landscape buried under sand, partly a scheduled monument; the site of the deserted medieval village "
   "and manor of Candleston, most of which was abandoned after the sand came in, by the early post-medieval period; buried "
   "fields, cultivation ridges and settlements near Candleston and at Pwll-y-defaid; the site of Coniger or Warren House, a "
   "medieval manor house; a stretch of medieval road partly exposed; an Iron Age bloomery, a corn mill and a post-medieval "
   "rabbit warren; later acquired by the Merthyr Mawr estate.",
   "Tirwedd o bwys cenedlaethol wedi’i chladdu dan dywod, yn rhannol yn heneb gofrestredig; safle pentref a maenor ganoloesol "
   "Candleston a adawyd, y rhan fwyaf ohono wedi’i adael ar ôl i’r tywod ddod i mewn, erbyn dechrau’r cyfnod ôl-ganoloesol; "
   "caeau, cefnau âr ac aneddiadau wedi’u claddu ger Candleston ac ym Mhwll-y-defaid; safle Coniger neu Warren House, maenordy "
   "canoloesol; darn o ffordd ganoloesol yn y golwg yn rhannol; ffwrnais haearn o Oes yr Haearn, melin ŷd a chwningar "
   "ôl-ganoloesol; daeth wedyn yn rhan o ystad Merthyr Mawr.",
   _HEN + "merthyr-mawr-warren/")
_s("cb07-heneb-merthyrmawr", "Heneb (Glamorgan-Gwent)", "Heneb (Morgannwg-Gwent)",
   "Merthyr Mawr, Kenfig and Margam Burrows: Merthyr Mawr (historic landscape character area)", *_HENEB,
   "Merthyr Mawr House was built in 1806–9 on a new site by Sir John Nicholl, to designs by Henry Wood of Bristol, replacing "
   "the earlier hall of the Stradling family; Nicholl laid out the park in 1806–38; a painting of 1867 shows a view framed by "
   "trees to Ogmore Castle; on Chapel Hill stands the roofless 15th-century chapel of St Roque, holding two 11th-century carved "
   "stones, inside an Iron Age fort; the thatched estate village is a rare survival; the church of St Teilo, of 1849–51, has a "
   "collection of carved stones and crosses of the 11th and 12th centuries, and a stone with an inscription in Roman capitals "
   "of the 5th century.",
   "Codwyd Tŷ Merthyr Mawr yn 1806–9 ar safle newydd gan Syr John Nicholl, i gynllun Henry Wood o Fryste, yn lle hen neuadd "
   "teulu Stradling; gosododd Nicholl y parc yn 1806–38; mae paentiad o 1867 yn dangos golygfa rhwng y coed tua Chastell Ogwr; "
   "ar Fryn y Capel saif capel San Roque o’r 15fed ganrif, heb do, â dwy garreg gerfiedig o’r 11eg ganrif, y tu mewn i "
   "fryngaer o Oes yr Haearn; mae pentref to gwellt yr ystad yn oroesiad prin; mae gan eglwys Sant Teilo, o 1849–51, gasgliad "
   "o gerrig a chroesau cerfiedig o’r 11eg a’r 12fed ganrif, a charreg ag arysgrif mewn priflythrennau Rhufeinig o’r 5ed ganrif.",
   _HEN + "merthyr-mawr/")
_s("cb07-lewis-merthyrmawr", "Lewis (1849)", "Lewis (1849)", "A Topographical Dictionary of Wales: Merthyr-Mawr", *_LEWIS,
   "A parish of 147 people on the right bank of the Ogmore near its mouth, 1½ miles west-south-west of Bridgend; the southern "
   "part is low barren sand hills; Robert Fitz-Hamon gave the manor, with the castle and lordship of Talavan, to Sir Richard "
   "Syward; Leland wrote, ‘Martyr Maur, a fair manor place of stone, stondith on this west ripe, a mile above Ogor mouth’, "
   "then belonging to the Stradlings; near the church is the modern mansion of the late Sir John Nicholl, Dean of the Arches, "
   "now the home of his son John Nicholl, M.P.; the church is dedicated to St Teilaw.",
   "Plwyf o 147 o bobl ar lan dde Ogwr ger ei aber, milltir a hanner i’r gorllewin-de-orllewin o Ben-y-bont ar Ogwr; tywod "
   "diffaith isel yw’r rhan ddeheuol; rhoddodd Robert Fitz-Hamon y faenor, gyda chastell ac arglwyddiaeth Talyfan, i Syr Richard "
   "Syward; ysgrifennodd Leland, ‘Martyr Maur, a fair manor place of stone, stondith on this west ripe, a mile above Ogor "
   "mouth’, a oedd bryd hynny’n eiddo i’r Stradlingiaid; ger yr eglwys mae plasty modern y diweddar Syr John Nicholl, Deon y "
   "Bwâu, cartref ei fab John Nicholl, A.S., bellach; cysegrwyd yr eglwys i Sant Teilo.",
   _BHO + "pp196-213")
_s("cb07-cartae-cantilupe", "Clark, Cartae Glamorgan", "Clark, Cartae Glamorgan",
   "Cartae et alia munimenta de Glamorgancia, vol. II, note to no. 599, and vol. III, note on Robert de Cantelow", *_CART,
   "A charter attested by five of ‘the earliest and most prominent of the followers of Fitz Hamon’: St Quintin, de Londres, de "
   "Sully, Fleming and Cantilupe, St Quintin and Cantilupe being ‘cadets of great English families’; ‘Sir William Cantilupe of "
   "Cantleston or Trecantlo Castle, in Merthyr Mawr, is reputed ancestor of William, Elias, and William, three generations’ "
   "linked by marriage with Dunstanville, Umfraville, Vaughan, Butler, de Londres and de Braose; Robert de Cantelow witnessed "
   "a Gower deed in 1304 and a Margam charter in 1308, and ‘was probably Cantelope of Cantelupeston or Cantleston, at the "
   "mouth of the Ogmore’; the Welsh pedigrees derive the Lords Cantilupe of Abergavenny from this line, which Clark doubted; "
   "Cantleston, Newton and Cornellau passed with Joan, the Cantelupe heiress, to the Hortons, whose granddaughter Janet, "
   "daughter of Jenkin Horton, was mother of Sir Matthew Cradock of New Place in Swansea.",
   "Siarter a ardystiwyd gan bump o ‘ddilynwyr cynharaf a mwyaf blaenllaw Fitz Hamon’: St Quintin, de Londres, de Sully, "
   "Fleming a Cantilupe, St Quintin a Cantilupe yn ‘feibion iau teuluoedd Seisnig mawr’; ‘dywedir mai Syr William Cantilupe o "
   "Cantleston neu Gastell Trecantlo, ym Merthyr Mawr, yw cyndad William, Elias a William, tair cenhedlaeth’ a briododd â "
   "Dunstanville, Umfraville, Vaughan, Butler, de Londres a de Braose; tystiodd Robert de Cantelow i weithred yng Ngŵyr yn 1304 "
   "ac i siarter Margam yn 1308, ac ‘roedd yn ôl pob tebyg yn Cantelope o Cantelupeston neu Cantleston, wrth aber Ogwr’; mae’r "
   "achau Cymreig yn tarddu Arglwyddi Cantilupe y Fenni o’r llinach hon, peth a amheuai Clark; aeth Cantleston, Drenewydd a "
   "Chornellau gyda Joan, aeres Cantelupe, i deulu Horton, a’u hwyres Janet, merch Jenkin Horton, oedd mam Syr Mathew Cradock o "
   "New Place yn Abertawe.",
   _AO + "cartaeetaliamuni02claruoft")
_s("cb07-lom-names", "Clark, Land of Morgan", "Clark, Land of Morgan",
   "The Land of Morgan, pp. 3–4 and 30: Fitz-Hamon’s knights and their estates", *_LOM,
   "Among the knightly tenants of the Honour of Gloucester who gave their names to parishes and manors in Glamorgan were "
   "Barry, Bonville, Cantelupe, Fleming and Sully; many private estates and manors bear the names of their new owners, ‘such "
   "are Cantelupeston, Maes-Syward, Odinsfee, Sigginston, Samonston, Picketston’ and the like.",
   "Ymhlith marchogion Anrhydedd Caerloyw a roddodd eu henwau i blwyfi a maenorau ym Morgannwg yr oedd Barry, Bonville, "
   "Cantelupe, Fleming a Sully; mae llawer o ystadau a maenorau preifat yn dwyn enwau eu perchnogion newydd, ‘megis "
   "Cantelupeston, Maes-Syward, Odinsfee, Sigginston, Samonston, Picketston’ ac yn y blaen.",
   _AO + "landofmorganbein00clarrich")


# =====================================================================================================================
LONG["caldicot-castle"] = dict(
    en=[
        "Caldicot Castle stands in a green meadow on the edge of the flat levels beside the Severn, about a mile from the shore, where the little river Nedern winds round its walls on its way to the sea. Its round keep on a mound, its long curtain wall and its great gatehouse tell nearly three hundred years of building, from the first earthworks of the twelfth century to the grand towers of a king’s son. After long centuries as a ruin it became a family home again, and today anyone can walk in through its gate for free.[[cite:cb07-coxe-caldicot,cb07-cadw-lb-caldicot,t3c-visitmon-caldicot]]",
        "|| Stands | In a meadow east of Caldicot, beside the Nedern, about a mile from the Severn[[cite:cb07-coxe-caldicot]]",
        "|| First built | Early in the 12th century, by Milo Fitzwalter, in earth and timber[[cite:cb07-cadw-sam-caldicot]]",
        "|| Completed | About 1389, by Thomas of Woodstock, son of Edward III[[cite:cb07-cadw-lb-caldicot]]",
        "|| Restored | From 1885, by J. R. Cobb, as his own home[[cite:cb07-cadw-lb-caldicot]]",
        "|| Listed | Grade I, and a scheduled monument[[cite:cb07-cadw-lb-caldicot,cb07-cadw-sam-caldicot]]",
        "## The Edge of the Wood",
        "The name itself is older than the castle. When the traveller William Coxe came here about 1800, he wrote it both as Caldecot and as Calecoyd. His friend Mr Owen told him that it was a worn-down form of Cil y Coed, ‘the skirt of the wood’. So the place was named in Cymraeg for the edge of the woodland that once ran down towards these marshes.[[cite:cb07-coxe-caldicot]]",
        "Long before any castle stood here, this low country between Caerwent and the Severn was the heart of a Welsh kingdom. The Life of Saint Tathan tells how King Caradog ab Ynyr gave the old Roman town of Caerwent to the saint for his school. The king then moved to a palace between the town and the Severn. The historian J. E. Lloyd thought that palace was perhaps at Caldicot.[[cite:cb07-lloyd1-caradog]] If he was right, kings of Gwent held court on this ground centuries before the Normans came.",
        "The Romans had known the spot too. Coxe and his friends believed that the sheltered creek of Caldicot Pill, where the Nedern meets the Severn, was the place where the Romans landed on this shore. From there, they thought, a Roman road ran north through the village, just west of the castle, towards Caerwent. Coxe even found an old paved causeway beside the Nedern near the east gate of Caerwent. He wondered whether the castle stood on the site of a Roman post.[[cite:cb07-coxe-pill]]",
        "## A Castle in the Marsh",
        "Coxe gives a vivid picture of the castle in its setting. The ground outside the moat was soft and marshy, and he thought it had once been flooded, perhaps by the tide, so that the castle stood on a peninsula. The Nedern flowed down from Caerwent, wound round the eastern and southern sides of the walls, and fell into the Severn at Caldicot Pill.[[cite:cb07-coxe-caldicot]] Today the castle is described as standing on a spur of sandstone placed to command the Nedern, which was once a tidal river that boats could follow for several miles inland.[[cite:t3c-visitmon-caldicot]]",
        "Coxe measured the enclosure as well. At first sight it looked square, but it was in fact an irregular polygon, 100 yards long and at most 75 yards wide, narrowing to about 40 yards on the east, where the walls curve round. The walls were 5 to 9 feet thick, built of rough stone, but the towers were faced with hewn grit stone, ‘extremely neat and compact’.[[cite:cb07-coxe-caldicot]] Cadw describes the same work today: a core of local rubble faced with squared blocks of local gritstone.[[cite:cb07-cadw-lb-caldicot]]",
        "## Milo and the First Castle",
        "The first castle was raised early in the twelfth century by Milo Fitzwalter, lord of Caldicot, Earl of Hereford and Constable of England, who served King Stephen as his High Constable. It was a castle of earth and timber, a mound and an enclosure guarded by banks, ditches and wooden walls. Some traces of those first earthworks can still be seen on the site.[[cite:cb07-cadw-sam-caldicot,cb07-cadw-lb-caldicot]]",
        "Coxe thought the castle was of great importance for holding the south-east of Gwent. He even wondered whether the oldest part might go back to Harold, before the Normans finished it. In his day, the high office of Constable of England was said to go with the castle, though he believed it was simply the private property of the great family who held that office.[[cite:cb07-coxe-caldicot]]",
        "## The Round Keep of the de Bohuns",
        "Early in the thirteenth century the lands and titles of Caldicot passed by marriage to the de Bohun family. Humphrey de Bohun, who inherited in 1221, probably began rebuilding the castle in stone. The first stone building was the great round keep in the north corner. It is a striking piece of work, for it is built into its mound, with two of its rooms below the level of the summit. Cadw takes this to mean that the earthen mound was heaped up round the stone tower as it rose. The keep has its own ditch running all the way round it.[[cite:cb07-cadw-sam-caldicot]]",
        "The walls of the keep are about 3 metres thick, of rubble faced with fine local gritstone. A sloping base rises to a rounded string course, and above it the walls climb to the battlements. Cross-shaped arrow slits pierce the walls, and small windows light the upper floors. Holes below the battlements once held the beams of a hourd, a wooden fighting gallery that jutted out from the top of the wall. On the west side a D-shaped tower projects from the keep. It is solid for most of its height, with only a small vaulted room at its foot, perhaps a dungeon, and a lookout chamber at its top.[[cite:cb07-cadw-sam-caldicot,cb07-cadw-lb-caldicot]]",
        "Inside, the basement had no light and no fireplace, so it was probably a store. The two floors above were living rooms, each with a hooded fireplace. The first floor, at the level of the door, was lit by four arrow slits, and one of them was reached through a square recess that held a well. A spiral stair, built into the thickness of the wall, climbed to the floor above and on to the roof.[[cite:cb07-cadw-sam-caldicot]]",
        "The castle scholar G. T. Clark admired the tower. ‘At Caldecot, a fine old Bohun castle,’ he wrote, ‘is a round tower, probably Early English, having a ditch of its own.’ He set it among the great round keeps of the age, beside Pembroke, Skenfrith, Tretower, Penrice and Dolbadarn.[[cite:cb07-clark-caldicot]] Coxe found in the records that Humphrey de Bohun, Earl of Hereford, did homage in 1221 and received his castle of Caldicot. Remembered as ‘the good earl of Hereford’, he died in 1275 and was buried before the high altar of the abbey of Llanthony.[[cite:cb07-coxe-caldicot]]",
        "## Walls, Towers and the De Bohun Gate",
        "In the middle of the thirteenth century a stone curtain wall was built round the great enclosure south-east of the keep. It butts up against the keep, even blocking one of its arrow slits, and a wall walk runs along its whole length. The gate of that time, the de Bohun Gate, stood halfway along the west side, beside a D-shaped tower. It had a portcullis with a door behind, and murder holes in the vault between them through which defenders could strike at anyone caught inside. Holes round the top of the tower once held another timber gallery.[[cite:cb07-cadw-sam-caldicot]] Cadw notes that this gate opens to the outside through an arch, much like one at Pembroke Castle.[[cite:cb07-cadw-lb-caldicot]]",
        "Round towers guarded the corners. In the south-west stands a round tower of two storeys, built with the wall. In the south-east stands a great D-shaped tower that gave grand and spacious rooms. Its ground floor, without fireplace or window, was a store, but its first floor was a large room with a hooded fireplace and windows, linked to the hall beside it. The hall and this tower belong to the middle of the fourteenth century.[[cite:cb07-cadw-sam-caldicot]] The hall seems to date from the 1340s, and three of its large windows, each of two lights with carved heads, still pierce the curtain wall.[[cite:cb07-cadw-lb-caldicot]]",
        "When Coxe walked round, the hall could still be traced by its ornamented windows. Along the north-east walls he counted four fireplaces of graceful shape, the last signs of rooms that had stood against the wall, and on the back of one chimney he saw herring-bone masonry, a pattern used in early buildings.[[cite:cb07-coxe-caldicot]] Many of these lost buildings still show themselves in dry summers, when their buried foundations appear as brown marks in the grass.[[cite:cb07-cadw-sam-caldicot]]",
        "## Thomas of Woodstock",
        "The last Humphrey de Bohun died in 1373 and left two daughters. Eleanor married Thomas of Woodstock, Duke of Gloucester, the youngest son of Edward III. Mary married Henry of Bolingbroke, who became King Henry IV, and their son became King Henry V. Thomas of Woodstock took the earldom of Hereford, the office of Constable of England and, among his new lands, the castle of Caldicot.[[cite:cb07-coxe-caldicot]]",
        "Thomas spent heavily here. Between 1384 and 1389 he built a great new gateway on the south side and a fine tower on the north, and with them the castle was complete in its medieval form.[[cite:cb07-cadw-lb-caldicot,cb07-cadw-sam-caldicot]] The gatehouse was both the new way in and the home of the lord and his family. It was reached by a drawbridge and guarded by two portcullises, two gates and three murder holes. The passage between the portcullises is richly made, with a vaulted roof springing from supports carved as heads, and more carved heads look down from the machicolations of the western tower. Those towers could fight, but their main use was to carry the garderobes, the lavatories, of the lord’s rooms.[[cite:cb07-cadw-sam-caldicot]] Clark noticed the ribbed vault of a gate passage here, with ribs running from corner to corner, and named Caldicot as the model of that way of building.[[cite:cb07-clark-caldicot]]",
        "The Woodstock Tower on the north side was built between 1385 and 1387. It served as the castle’s back gate and gave rooms for members of the household, three floors with one room each, every room with a fireplace, a window and a garderobe. Its outer face is angled, and beside the arched entrance is a carved panel bearing the name ‘Thomas’. A matching stone carved ‘Alianore’, the name of his wife, was found when a building near the tower was dug in the nineteenth century.[[cite:cb07-cadw-sam-caldicot]] Husband and wife are still named side by side in the stones of their castle.",
        "Thomas did not enjoy his work for long. His lands were seized before his death in 1397. His only son, Humphrey, was made to go with Richard II to Ireland and was held in the castle of Trim. Henry IV set him free, but he died in 1399, either in a shipwreck on his way home or of the plague.[[cite:cb07-coxe-caldicot]]",
        "## Between the Crown and the Great Lords",
        "Humphrey’s sister Anne married Edmund, Earl of Stafford, who held Caldicot until he was killed at the battle of Shrewsbury. Early in the reign of Henry V the great Bohun inheritance was divided by Act of Parliament, between the king, as heir of his mother Mary de Bohun, and the Countess Anne. The record of the division, kept in the archives of the Duchy of Lancaster, shows that Caldicot fell to the Crown.[[cite:cb07-coxe-caldicot]]",
        "In the Wars of the Roses the castle changed hands with the fortunes of the kings. Edward IV granted it to William Herbert of Raglan, Earl of Pembroke, for his great services. After Herbert fell at Banbury it returned to Henry VI, and then to Edward again. Richard III gave it to Henry, Duke of Buckingham, heir of the Bohuns. But Buckingham turned against Richard and raised forces for Henry Tudor, Earl of Richmond, and was taken and beheaded at Salisbury. His successor was beheaded in 1521, and Caldicot was joined to the Duchy of Lancaster.[[cite:cb07-coxe-caldicot]]",
        "From then on the Duchy let it out. Under Elizabeth, James I and Charles I it was held by the Earls of Worcester. In 1675 it was leased to William Wolseley for sixty years, and later to John Hanbury of Pontypool and his son Capel Hanbury Leigh.[[cite:cb07-coxe-caldicot]] It was held twice by the Crown in the fifteenth and sixteenth centuries, held for the king in the Civil War, and slighted afterwards, then left to people who carried off its stone.[[cite:cb07-cadw-lb-caldicot]] Already in 1613 a jury of the manor court reported ‘an old antient castle in Caldicott’ that was ‘ruinous and decayed’, fallen before any of them could remember.[[cite:cb07-coxe-caldicot]]",
        "## Mr Cobb’s Castle",
        "The ruin did not crumble away. The Buck engraving of the 1740s shows it much as it stands now.[[cite:cb07-cadw-lb-caldicot]] In 1885 J. R. Cobb bought it from the Beaufort estate. He had already restored the castles of Pembroke and Manorbier, and here he meant to restore a castle as his own home. The local historian Bradney told it a little differently: that Charles Lewis of St Pierre bought the castle from the Crown on 7 March 1857 and sold it to Cobb in 1891.[[cite:cb07-cadw-lb-caldicot,g09-cadw-caldicot]]",
        "Cobb was his own architect, and over the next twenty years he worked on the castle in three ways. Some parts, such as the keep and the north and west walls, he made safe. Some he restored on the outside. And some, above all the Woodstock Tower and the Great Gatehouse, he rebuilt ‘in a full and fanciful manner’. His house in the gatehouse has red brick and mock timber framing, red-tiled roofs and an oak drawbridge, and a great hall rebuilt on its first floor, all in the medieval spirit.[[cite:cb07-cadw-lb-caldicot]] Cobb and his family lived there until 1963. They restored floors and fireplaces in the keep and towers, and made furnished flats for tenants in three of the towers.[[cite:cb07-cadw-sam-caldicot]]",
        "In 1963 the castle was bought by Chepstow Rural District Council, at the urging of its clerk, the local antiquary T. T. Birbeck. It passed to Monmouth District Council in 1974 and to Monmouthshire County Council in 1996.[[cite:cb07-cadw-lb-caldicot]] So a castle built by earls and a king’s son now belongs to the people of the county.",
        "## Caldicot Castle Today",
        "Today the castle stands in a country park of 55 acres of woods and meadows along the Nedern, and entry is free. From the top of its tower there is one of the best views anywhere of the wide Severn estuary. In the courtyard stands a 12-pounder cannon from the warship HMS Foudroyant.[[cite:t3c-visitmon-caldicot]]",
        "A walk round the castle follows its story. The round keep on its mound recalls the de Bohuns and the age of the great round towers. The long curtain and the de Bohun Gate show the thirteenth century, the windows of the hall the fourteenth. The gatehouse and the Woodstock Tower, with the names of Thomas and Alianore carved in their stones, close the Middle Ages. And the brick and timber of Mr Cobb’s rooms tell how a ruin became a home.[[cite:cb07-cadw-lb-caldicot,cb07-cadw-sam-caldicot]] Cadw calls the castle a monument of national importance, well preserved and still holding much that the ground has yet to tell.[[cite:cb07-cadw-sam-caldicot]]",
        "## More to Read",
        "-> town-caldicot.html | The town of Caldicot",
        "-> town-caerwent.html | Caerwent, the Roman town and the school of Tathan",
        "-> person-tathan.html | Saint Tathan, teacher of Caerwent",
        "-> person-henry-v.html | Henry V, grandson of the de Bohuns",
        "-> person-william-herbert.html | William Herbert, Earl of Pembroke",
        "-> place-chepstow.html | Chepstow Castle",
        "-> place-portskewett.html | Portskewett",
        "-> place-manorbier-castle.html | Manorbier Castle, also restored by J. R. Cobb",
    ],
    cy=[
        "Saif Castell Cil-y-coed mewn dôl werdd ar ymyl y gwastadeddau wrth Hafren, tua milltir o’r lan, lle mae afon fechan Nedern yn troelli o amgylch ei furiau ar ei ffordd i’r môr. Mae ei orthwr crwn ar dwmpath, ei lenfur hir a’i borthdy mawr yn adrodd bron dri chan mlynedd o adeiladu, o waith pridd cyntaf y ddeuddegfed ganrif hyd at dyrau crand mab i frenin. Ar ôl canrifoedd hir yn adfail aeth yn gartref teulu eto, a heddiw gall unrhyw un gerdded drwy ei borth am ddim.[[cite:cb07-coxe-caldicot,cb07-cadw-lb-caldicot,t3c-visitmon-caldicot]]",
        "|| Saif | Mewn dôl i’r dwyrain o Gil-y-coed, wrth y Nedern, tua milltir o Hafren[[cite:cb07-coxe-caldicot]]",
        "|| Codwyd gyntaf | Ar ddechrau’r 12fed ganrif, gan Milo Fitzwalter, o bridd a phren[[cite:cb07-cadw-sam-caldicot]]",
        "|| Cwblhawyd | Tua 1389, gan Thomas o Woodstock, mab Edward III[[cite:cb07-cadw-lb-caldicot]]",
        "|| Adferwyd | O 1885, gan J. R. Cobb, yn gartref iddo’i hun[[cite:cb07-cadw-lb-caldicot]]",
        "|| Rhestredig | Gradd I, ac yn heneb gofrestredig[[cite:cb07-cadw-lb-caldicot,cb07-cadw-sam-caldicot]]",
        "## Godre’r coed",
        "Mae’r enw ei hun yn hŷn na’r castell. Pan ddaeth y teithiwr William Coxe yma tua 1800, ysgrifennodd ef fel Caldecot ac fel Calecoyd. Dywedodd ei gyfaill Mr Owen wrtho mai ffurf dreuliedig oedd hi ar Cil y Coed, ‘godre’r coed’. Felly enwyd y lle yn Gymraeg am ymyl y coetir a redai unwaith i lawr at y corsydd hyn.[[cite:cb07-coxe-caldicot]]",
        "Ymhell cyn i unrhyw gastell sefyll yma, roedd y wlad isel hon rhwng Caer-went a Hafren yn galon teyrnas Gymreig. Mae Buchedd Sant Tathan yn adrodd sut y rhoddodd y Brenin Caradog ab Ynyr hen dref Rufeinig Caer-went i’r sant i’w ysgol. Symudodd y brenin wedyn i lys rhwng y dref a Hafren. Credai’r hanesydd J. E. Lloyd fod y llys hwnnw efallai yng Nghil-y-coed.[[cite:cb07-lloyd1-caradog]] Os oedd yn iawn, cadwai brenhinoedd Gwent lys ar y tir hwn ganrifoedd cyn i’r Normaniaid ddod.",
        "Roedd y Rhufeiniaid yn adnabod y fan hefyd. Credai Coxe a’i gyfeillion mai cilfach gysgodol Pil Cil-y-coed, lle mae’r Nedern yn cwrdd â Hafren, oedd y man lle glaniodd y Rhufeiniaid ar y lan hon. Oddi yno, meddent, rhedai ffordd Rufeinig tua’r gogledd drwy’r pentref, ychydig i’r gorllewin o’r castell, tua Chaer-went. Cafodd Coxe hyd yn oed hen sarn balmantog wrth y Nedern ger porth dwyreiniol Caer-went. Tybiai tybed a safai’r castell ar safle gwersyll Rhufeinig.[[cite:cb07-coxe-pill]]",
        "## Castell yn y gors",
        "Mae Coxe yn rhoi darlun byw o’r castell yn ei leoliad. Roedd y tir y tu allan i’r ffos yn feddal a chorsiog, a chredai iddo fod dan ddŵr unwaith, efallai gan y llanw, fel bod y castell yn sefyll ar orynys. Llifai’r Nedern i lawr o Gaer-went, troelli o amgylch ochrau dwyreiniol a deheuol y muriau, a disgyn i Hafren ym Mhil Cil-y-coed.[[cite:cb07-coxe-caldicot]] Heddiw disgrifir y castell fel un sy’n sefyll ar drwyn o dywodfaen i reoli’r Nedern, a fu unwaith yn afon lanw y gallai cychod ei dilyn am sawl milltir i’r tir.[[cite:t3c-visitmon-caldicot]]",
        "Mesurodd Coxe y lloc hefyd. Ar yr olwg gyntaf edrychai’n sgwâr, ond polygon afreolaidd ydoedd mewn gwirionedd, 100 llath o hyd a 75 llath ar ei letaf, gan gulhau i tua 40 llath ar y dwyrain, lle mae’r muriau’n crymu. Roedd y muriau rhwng 5 a 9 troedfedd o drwch, o gerrig garw, ond roedd gan y tyrau wyneb o garreg grut nadd, ‘hynod o daclus a chryno’.[[cite:cb07-coxe-caldicot]] Mae Cadw’n disgrifio’r un gwaith heddiw: craidd o rwbel lleol â wyneb o flociau sgwâr o garreg grut leol.[[cite:cb07-cadw-lb-caldicot]]",
        "## Milo a’r castell cyntaf",
        "Codwyd y castell cyntaf ar ddechrau’r ddeuddegfed ganrif gan Milo Fitzwalter, arglwydd Cil-y-coed, Iarll Henffordd a Chwnstabl Lloegr, a wasanaethai’r Brenin Steffan fel ei Brif Gwnstabl. Castell o bridd a phren ydoedd, twmpath a lloc wedi’u gwarchod gan gloddiau, ffosydd a muriau pren. Gellir gweld rhai olion o’r gwaith pridd cyntaf hwnnw ar y safle o hyd.[[cite:cb07-cadw-sam-caldicot,cb07-cadw-lb-caldicot]]",
        "Credai Coxe fod y castell o bwys mawr i ddal de-ddwyrain Gwent. Tybiai hyd yn oed a allai’r rhan hynaf fynd yn ôl at Harold, cyn i’r Normaniaid ei orffen. Yn ei ddydd ef, dywedid bod swydd uchel Cwnstabl Lloegr yn mynd gyda’r castell, er y credai mai eiddo preifat y teulu mawr a ddaliai’r swydd honno ydoedd.[[cite:cb07-coxe-caldicot]]",
        "## Gorthwr crwn teulu de Bohun",
        "Ar ddechrau’r drydedd ganrif ar ddeg aeth tiroedd a theitlau Cil-y-coed drwy briodas i deulu de Bohun. Mae’n debyg mai Humphrey de Bohun, a etifeddodd yn 1221, a ddechreuodd ailgodi’r castell mewn carreg. Yr adeilad carreg cyntaf oedd y gorthwr crwn mawr yn y gornel ogleddol. Mae’n waith trawiadol, oherwydd fe’i codwyd i mewn i’w dwmpath, â dwy o’i ystafelloedd islaw lefel y copa. Barn Cadw yw bod y twmpath pridd wedi’i bentyrru o amgylch y tŵr carreg wrth iddo godi. Mae gan y gorthwr ei ffos ei hun yr holl ffordd o’i amgylch.[[cite:cb07-cadw-sam-caldicot]]",
        "Mae muriau’r gorthwr tua 3 metr o drwch, o rwbel â wyneb o garreg grut leol gain. Mae gwaelod goleddol yn codi at gwrs llinyn crwn, ac uwch ei ben mae’r muriau’n dringo at y bylchfuriau. Mae saethdyllau ar ffurf croes yn y muriau, a ffenestri bach yn goleuo’r lloriau uchaf. Daliai tyllau islaw’r bylchfuriau drawstiau hourd unwaith, oriel ymladd bren a ymestynnai allan o ben y mur. Ar yr ochr orllewinol mae tŵr ar ffurf D yn ymwthio o’r gorthwr. Mae’n solet am y rhan fwyaf o’i uchder, heb ddim ond ystafell gromennog fechan wrth ei droed, daeardy efallai, a siambr wylio ar ei ben.[[cite:cb07-cadw-sam-caldicot,cb07-cadw-lb-caldicot]]",
        "Y tu mewn, nid oedd golau na lle tân yn yr islawr, felly storfa ydoedd mae’n debyg. Ystafelloedd byw oedd y ddau lawr uwch ei ben, pob un â lle tân cwfl. Goleuid y llawr cyntaf, ar lefel y drws, gan bedair saethdwll, a chyrhaeddid un ohonynt drwy gilfach sgwâr a ddaliai ffynnon. Dringai grisiau troellog, wedi’u codi yn nhrwch y mur, i’r llawr uwchben ac ymlaen i’r to.[[cite:cb07-cadw-sam-caldicot]]",
        "Roedd ysgolhaig y cestyll G. T. Clark yn edmygu’r tŵr. ‘Yng Nghil-y-coed, hen gastell gwych teulu Bohun,’ ysgrifennodd, ‘mae tŵr crwn, Seisnig Cynnar mae’n debyg, â’i ffos ei hun.’ Gosododd ef ymhlith gorthwrau crwn mawr yr oes, gyda Phenfro, Ynysgynwraidd, Tretŵr, Pen-rhys a Dolbadarn.[[cite:cb07-clark-caldicot]] Cafodd Coxe yn y cofnodion i Humphrey de Bohun, Iarll Henffordd, dalu gwrogaeth yn 1221 a derbyn ei gastell yng Nghil-y-coed. Fe’i cofid fel ‘iarll da Henffordd’; bu farw yn 1275 a’i gladdu o flaen allor fawr abaty Llanddewi Nant Hodni.[[cite:cb07-coxe-caldicot]]",
        "## Muriau, tyrau a Phorth de Bohun",
        "Yng nghanol y drydedd ganrif ar ddeg codwyd llenfur carreg o amgylch y lloc mawr i’r de-ddwyrain o’r gorthwr. Mae’n pwyso yn erbyn y gorthwr, gan gau un o’i saethdyllau hyd yn oed, ac mae rhodfa’n rhedeg ar ei hyd i gyd. Safai porth y cyfnod hwnnw, Porth de Bohun, hanner ffordd ar hyd yr ochr orllewinol, wrth ymyl tŵr ar ffurf D. Roedd ganddo borthcwlis a drws y tu ôl iddo, a thyllau llofruddio yn y gromen rhyngddynt y gallai’r amddiffynwyr daro drwyddynt ar unrhyw un a ddelid y tu mewn. Daliai tyllau o amgylch pen y tŵr oriel bren arall unwaith.[[cite:cb07-cadw-sam-caldicot]] Noda Cadw fod y porth hwn yn agor i’r tu allan drwy fwa, yn debyg iawn i un yng Nghastell Penfro.[[cite:cb07-cadw-lb-caldicot]]",
        "Gwarchodai tyrau crwn y corneli. Yn y de-orllewin saif tŵr crwn deulawr, a godwyd gyda’r mur. Yn y de-ddwyrain saif tŵr mawr ar ffurf D a roddai ystafelloedd crand ac eang. Storfa oedd ei lawr isaf, heb le tân na ffenestr, ond roedd ei lawr cyntaf yn ystafell fawr â lle tân cwfl a ffenestri, wedi’i chysylltu â’r neuadd wrth ei hymyl. Mae’r neuadd a’r tŵr hwn yn perthyn i ganol y bedwaredd ganrif ar ddeg.[[cite:cb07-cadw-sam-caldicot]] Mae’n debyg bod y neuadd o’r 1340au, ac mae tair o’i ffenestri mawr, pob un o ddau olau â phennau cerfiedig, yn y llenfur o hyd.[[cite:cb07-cadw-lb-caldicot]]",
        "Pan gerddodd Coxe o’i amgylch, gellid olrhain y neuadd o hyd wrth ei ffenestri addurnedig. Ar hyd y muriau gogledd-ddwyreiniol cyfrifodd bedwar lle tân o siâp gosgeiddig, olion olaf ystafelloedd a safai yn erbyn y mur, ac ar gefn un simnai gwelodd waith saethben, patrwm a ddefnyddid mewn adeiladau cynnar.[[cite:cb07-coxe-caldicot]] Mae llawer o’r adeiladau coll hyn yn dangos eu hunain mewn hafau sych o hyd, pan ymddengys eu sylfeini claddedig yn farciau brown yn y glaswellt.[[cite:cb07-cadw-sam-caldicot]]",
        "## Thomas o Woodstock",
        "Bu farw’r Humphrey de Bohun olaf yn 1373 gan adael dwy ferch. Priododd Eleanor â Thomas o Woodstock, Dug Caerloyw, mab ieuengaf Edward III. Priododd Mary â Harri Bolingbroke, a ddaeth yn Frenin Harri IV, ac aeth eu mab yn Frenin Harri V. Cymerodd Thomas o Woodstock iarllaeth Henffordd, swydd Cwnstabl Lloegr ac, ymhlith ei diroedd newydd, gastell Cil-y-coed.[[cite:cb07-coxe-caldicot]]",
        "Gwariodd Thomas yn helaeth yma. Rhwng 1384 a 1389 cododd borth newydd mawr ar yr ochr ddeheuol a thŵr gwych ar y gogledd, a chyda hwy roedd y castell yn gyflawn yn ei ffurf ganoloesol.[[cite:cb07-cadw-lb-caldicot,cb07-cadw-sam-caldicot]] Y porthdy oedd y ffordd newydd i mewn a chartref yr arglwydd a’i deulu hefyd. Cyrhaeddid ef dros bont godi ac fe’i gwarchodid gan ddau borthcwlis, dwy giât a thri thwll llofruddio. Mae’r llwybr rhwng y porthcwlisiau wedi’i addurno’n gyfoethog, â tho cromennog yn codi o gynheiliaid wedi’u cerfio’n bennau, ac mae rhagor o bennau cerfiedig yn edrych i lawr o dafl-dyllau’r tŵr gorllewinol. Gallai’r tyrau hynny ymladd, ond eu prif waith oedd cario geudai ystafelloedd yr arglwydd.[[cite:cb07-cadw-sam-caldicot]] Sylwodd Clark ar gromen asennog llwybr porth yma, â’r asennau’n rhedeg o gornel i gornel, ac enwodd Gil-y-coed yn batrwm o’r dull hwnnw o adeiladu.[[cite:cb07-clark-caldicot]]",
        "Codwyd Tŵr Woodstock ar yr ochr ogleddol rhwng 1385 a 1387. Hwn oedd porth cefn y castell a rhoddai ystafelloedd i aelodau’r teulu a’r gweision, tri llawr ag un ystafell yr un, pob ystafell â lle tân, ffenestr a geudy. Mae ei wyneb allanol ar ongl, ac wrth y fynedfa fwaog mae panel cerfiedig â’r enw ‘Thomas’. Cafwyd carreg gyfatebol â’r gair ‘Alianore’, enw ei wraig, pan gloddiwyd adeilad ger y tŵr yn y bedwaredd ganrif ar bymtheg.[[cite:cb07-cadw-sam-caldicot]] Mae gŵr a gwraig yn cael eu henwi ochr yn ochr yng ngherrig eu castell o hyd.",
        "Ni chafodd Thomas fwynhau ei waith yn hir. Cymerwyd ei diroedd cyn ei farw yn 1397. Gorfodwyd ei unig fab, Humphrey, i fynd gyda Rhisiart II i Iwerddon a’i ddal yng nghastell Trim. Rhyddhaodd Harri IV ef, ond bu farw yn 1399, naill ai mewn llongddrylliad ar ei ffordd adref neu o’r pla.[[cite:cb07-coxe-caldicot]]",
        "## Rhwng y Goron a’r arglwyddi mawr",
        "Priododd Anne, chwaer Humphrey, ag Edmund, Iarll Stafford, a ddaliodd Gil-y-coed nes ei ladd ym mrwydr Amwythig. Yn gynnar yn nheyrnasiad Harri V rhannwyd etifeddiaeth fawr teulu Bohun drwy Ddeddf Seneddol, rhwng y brenin, fel etifedd ei fam Mary de Bohun, a’r Iarlles Anne. Mae cofnod y rhaniad, a gedwir yn archifau Dugiaeth Caerhirfryn, yn dangos i Gil-y-coed fynd i’r Goron.[[cite:cb07-coxe-caldicot]]",
        "Yn Rhyfeloedd y Rhosynnau newidiodd y castell ddwylo gyda ffawd y brenhinoedd. Rhoddodd Edward IV ef i Wiliam Herbert o Raglan, Iarll Penfro, am ei wasanaeth mawr. Ar ôl i Herbert syrthio yn Banbury aeth yn ôl i Harri VI, ac yna i Edward eto. Rhoddodd Rhisiart III ef i Harri, Dug Buckingham, etifedd teulu Bohun. Ond trodd Buckingham yn erbyn Rhisiart a chodi byddin dros Harri Tudur, Iarll Richmond, ac fe’i daliwyd a thorri ei ben yn Salisbury. Torrwyd pen ei olynydd yn 1521, ac unwyd Cil-y-coed â Dugiaeth Caerhirfryn.[[cite:cb07-coxe-caldicot]]",
        "O hynny ymlaen gosodai’r Ddugiaeth ef ar les. Dan Elisabeth, Iago I a Siarl I fe’i daliwyd gan Ieirll Caerwrangon. Yn 1675 fe’i gosodwyd i William Wolseley am drigain mlynedd, ac yn ddiweddarach i John Hanbury o Bont-y-pŵl a’i fab Capel Hanbury Leigh.[[cite:cb07-coxe-caldicot]] Bu ddwywaith yn nwylo’r Goron yn y bymthegfed a’r unfed ganrif ar bymtheg, fe’i daliwyd dros y brenin yn y Rhyfel Cartref, a’i ddatgymalu wedyn, ac yna’i adael i bobl a gludai ei gerrig ymaith.[[cite:cb07-cadw-lb-caldicot]] Mor gynnar â 1613 adroddodd rheithgor llys y faenor fod ‘an old antient castle in Caldicott’ a oedd yn ‘ruinous and decayed’, wedi syrthio cyn cof yr un ohonynt.[[cite:cb07-coxe-caldicot]]",
        "## Castell Mr Cobb",
        "Ni ddadfeiliodd yr adfail yn llwyr. Mae engrafiad Buck o’r 1740au yn ei ddangos yn debyg iawn i’r hyn ydyw heddiw.[[cite:cb07-cadw-lb-caldicot]] Yn 1885 prynodd J. R. Cobb ef gan ystad Beaufort. Roedd eisoes wedi adfer cestyll Penfro a Maenorbŷr, ac yma bwriadai adfer castell yn gartref iddo’i hun. Adroddodd yr hanesydd lleol Bradney yr hanes ychydig yn wahanol: i Charles Lewis o St Pierre brynu’r castell gan y Goron ar 7 Mawrth 1857 a’i werthu i Cobb yn 1891.[[cite:cb07-cadw-lb-caldicot,g09-cadw-caldicot]]",
        "Cobb oedd ei bensaer ei hun, a thros yr ugain mlynedd nesaf gweithiodd ar y castell mewn tair ffordd. Gwnaeth rai rhannau’n ddiogel, fel y gorthwr a’r muriau gogleddol a gorllewinol. Adferodd eraill ar y tu allan. Ac ailgododd rai, yn anad dim Tŵr Woodstock a’r Porthdy Mawr, ‘yn llawn a ffansïol’. Mae gan ei dŷ yn y porthdy frics coch a ffrâm bren ffug, toeau teils coch a phont godi dderw, a neuadd fawr wedi’i hailgodi ar ei lawr cyntaf, y cyfan yn ysbryd yr Oesoedd Canol.[[cite:cb07-cadw-lb-caldicot]] Bu Cobb a’i deulu’n byw yno tan 1963. Adferwyd lloriau a lleoedd tân yn y gorthwr a’r tyrau, a gwnaethant fflatiau dodrefnog i denantiaid mewn tri o’r tyrau.[[cite:cb07-cadw-sam-caldicot]]",
        "Yn 1963 prynwyd y castell gan Gyngor Dosbarth Gwledig Cas-gwent, ar anogaeth ei glerc, yr hynafiaethydd lleol T. T. Birbeck. Aeth i Gyngor Dosbarth Trefynwy yn 1974 ac i Gyngor Sir Fynwy yn 1996.[[cite:cb07-cadw-lb-caldicot]] Felly mae castell a godwyd gan ieirll a mab i frenin bellach yn eiddo i bobl y sir.",
        "## Castell Cil-y-coed heddiw",
        "Heddiw saif y castell mewn parc gwledig o 55 erw o goed a dolydd ar hyd y Nedern, ac mae mynediad am ddim. O ben ei dŵr ceir un o’r golygfeydd gorau yn unman o aber lydan Hafren. Yn y cwrt saif canon 12 pwys o’r llong ryfel HMS Foudroyant.[[cite:t3c-visitmon-caldicot]]",
        "Mae taith o amgylch y castell yn dilyn ei hanes. Mae’r gorthwr crwn ar ei dwmpath yn cofio teulu de Bohun ac oes y tyrau crwn mawr. Mae’r llenfur hir a Phorth de Bohun yn dangos y drydedd ganrif ar ddeg, a ffenestri’r neuadd y bedwaredd ganrif ar ddeg. Mae’r porthdy a Thŵr Woodstock, ag enwau Thomas ac Alianore wedi’u cerfio yn eu cerrig, yn cloi’r Oesoedd Canol. Ac mae brics a phren ystafelloedd Mr Cobb yn adrodd sut yr aeth adfail yn gartref.[[cite:cb07-cadw-lb-caldicot,cb07-cadw-sam-caldicot]] Mae Cadw yn galw’r castell yn heneb o bwys cenedlaethol, mewn cyflwr da ac yn dal llawer nad yw’r ddaear wedi’i ddatgelu eto.[[cite:cb07-cadw-sam-caldicot]]",
        "## Rhagor i’w ddarllen",
        "-> town-caldicot.html | Tref Cil-y-coed",
        "-> town-caerwent.html | Caer-went, y dref Rufeinig ac ysgol Tathan",
        "-> person-tathan.html | Sant Tathan, athro Caer-went",
        "-> person-henry-v.html | Harri V, ŵyr teulu de Bohun",
        "-> person-william-herbert.html | Wiliam Herbert, Iarll Penfro",
        "-> place-chepstow.html | Castell Cas-gwent",
        "-> place-portskewett.html | Porth Sgiwed",
        "-> place-manorbier-castle.html | Castell Maenorbŷr, a adferwyd hefyd gan J. R. Cobb",
    ])


# =====================================================================================================================
LONG["oystermouth-castle"] = dict(
    en=[
        "Oystermouth Castle stands on a green knoll above the village of Mumbles, looking out over the whole sweep of Swansea Bay. Its old name is Ystum Llwynarth. Samuel Lewis called it ‘one of the most interesting specimens of ancient military architecture now remaining in the principality’, and Cadw lists it at the highest grade as ‘a major medieval castle of S Wales’.[[cite:cb07-lewis-oyster,cb07-cadw-lb-oyster]] Its walls hold the story of Gower itself: a holy place of Illtud, a Norman stronghold, a prize taken by the princes of Deheubarth, the home of the de Braose lords, and at last a ruin loved by the people of Swansea.",
        "|| Stands | On high ground above Oystermouth village and Swansea Bay[[cite:cb07-cadw-lb-oyster]]",
        "|| Founded | About 1107, by William de Londres[[cite:cb07-cadw-lb-oyster]]",
        "|| Taken by the Cymry | 1136, 1215 and 1287[[cite:cb07-cadw-lb-oyster,cb05-brut-1215,cb07-lom-1287]]",
        "|| Known as | With Loughor, one of ‘the keys of Gower’[[cite:cb06-clark-gower]]",
        "|| Listed | Grade I, and a scheduled monument[[cite:cb07-cadw-lb-oyster,cb07-cadw-sam-oyster]]",
        "## Above the Bay",
        "The castle stands on high ground a little north-west of the parish church, rising sharply over the village and the bay.[[cite:cb07-cadw-lb-oyster]] Lewis described the knoll as ringed with broken cliffs, with a fine view of the sea. From the high ground around it, he wrote, there were noble views over the bays of Swansea and Carmarthen, across the Gower peninsula that lies between them, and out over the Bristol Channel. The village itself sat under a high limestone rock that kept the winter sun from it for months at a time, yet in summer it was full of visitors.[[cite:cb07-lewis-oyster]]",
        "## Ystum Llwynarth Before the Castle",
        "The ground here was holy long before it was fortified. The old commote of Gower ran from the cliffs of the peninsula north across the wilder country between the Loughor and the Tawe. Within it, J. E. Lloyd wrote, lay Llangyfelach, Llandeilo Ferwallt, and ‘Ystum Llwynarth, now known as Oystermouth, where Illtud lived in holy seclusion’.[[cite:cb07-lloyd1-illtud]] Illtud was the great teacher of Llanilltud Fawr, the oldest centre of learning in Britain.",
        "The Historia Brittonum, written in the ninth century, counts among the wonders of Britain an altar at a place it calls Loyngarth, and Lloyd identified Loyngarth with Ystum Llwynarth. The altar was shown to later visitors as one that hung in the air with nothing to hold it up. Lloyd adds that stories of Illtud’s life of prayer at Oystermouth were ‘reverently heard by later generations’.[[cite:cb07-lloyd1-illtud]] Before any knight came to Gower, then, this corner of the bay was a place of pilgrimage.",
        "The church at Oystermouth was old enough to be given away by the first Norman lords. The records of St Peter’s Abbey at Gloucester say that in 1141 Maurice, son of William de Londres, gave it the churches of Ewenny, St Bride’s, Colwinston, Pembrey and ‘Oystermouth in Gower’.[[cite:cb07-lom-1141]]",
        "## The Normans Come to Gower",
        "Gower was taken from the Cymry early in the twelfth century. Henry I granted it to his friend Henry, Earl of Warwick, who made the mouth of the Tawe the centre of his new lordship and so founded Swansea. English settlers came into the southern peninsula, and from that time came the difference, which Lloyd says lasted into his own day, between English Gower in the south and Welsh Gower in the north.[[cite:cb07-lloyd2-gower]]",
        "Oystermouth was founded about 1107 by William de Londres, lord of Ogmore. His first castle was probably of earth and timber.[[cite:cb07-cadw-lb-oyster]] Lewis, writing in 1849, recorded two other traditions: that the castle was built by Henry de Beaumont, Earl of Warwick himself, or by Richard de Granville, one of the knights of Robert Fitz Hamon.[[cite:cb07-lewis-oyster]] Swansea became the head of the lordship of Gower, and under it stood Oystermouth and Loughor, ‘called the keys of Gower’.[[cite:cb06-clark-gower]]",
        "## The Princes Strike Back",
        "The keys did not stay long in Norman hands. In 1136, when the Cymry of the south rose against the newcomers, the first castle at Oystermouth is said to have been destroyed.[[cite:cb07-cadw-lb-oyster]] Maurice de Londres rebuilt it, this time with a stone keep, in the years about 1138 to 1141.[[cite:g08-coflein-oystermouth]] Part of his keep still stands at the heart of the castle.[[cite:cb07-cadw-lb-oyster]]",
        "The princes of Deheubarth came back again and again. About 1151 Maredudd and Rhys, the young sons of Gruffudd ap Rhys, crossed the Loughor into Gower and destroyed the castle that guarded the river crossing. ‘East and west,’ Lloyd wrote, ‘their power was felt.’[[cite:cb07-lloyd2-gower]] That younger brother grew up to be the Lord Rhys.",
        "The most famous attack came in 1215, the year of Magna Carta. Rhys Ieuanc, grandson of the Lord Rhys, gathered a great army, took Kidwelly and Carnwyllion, and turned on Gower. Brut y Tywysogion tells what followed. He took the castle of Loughor, then the castle of Hugh. The next day he marched on Ystum Llwynarth, and its garrison, in fear of him, burned the town. Rhys camped round the castle that night, took it the next day and burned it with the town. ‘And by the end of three days he reduced all the castles of Gower; and thus, happy and victorious, he returned home.’[[cite:cb05-brut-1215]]",
        "Lloyd put it in one line: ‘the younger Rhys swept the coast of the Bristol Channel from Swansea to Carmarthen.’ He counted four castles of Gower taken by Rhys, and Oystermouth was one.[[cite:cb07-lloyd2-1215]] Coflein names Maelgwn ap Rhys with Rhys Ieuanc as the princes who burned it.[[cite:g08-coflein-oystermouth]] The Cymry held the castle until 1220.[[cite:cb07-cadw-lb-oyster]]",
        "## Llywelyn’s Son-in-Law",
        "Gower came back to the de Braose family through the hand of Llywelyn ab Iorwerth, Llywelyn Fawr. In 1219 the prince gave his daughter Margaret in marriage to the young John de Braose, who was trying to win back his family’s lands. Llywelyn took Gower from Rhys Gryg and gave it to John, and in December 1221 encouraged him to repair the castle of Swansea.[[cite:cb07-lloyd2-1219]] So the de Braose lords of Gower held Oystermouth again as the son-in-law of the Prince of Wales.",
        "John de Braose probably rebuilt Oystermouth soon afterwards. He enlarged the old keep into a grander hall block, and new ranges were added on the north-west and west.[[cite:cb07-cadw-lb-oyster]]",
        "## The Castle of the de Braose Lords",
        "His son William de Braose strengthened the castle again, probably in the years 1256 to 1266, after another attack. He built the gatehouse and the curtain walls that still stand.[[cite:cb07-cadw-lb-oyster]] Two walls run at an angle from the gate to make a roughly triangular court, with the keep and its buildings across the north side on the highest ground. The gatehouse had two round towers, now cut down, and its passage is roofed with a stone tunnel vault and still has the slot for a single portcullis. A stair beside it leads up to the wall walk on both curtains.[[cite:cb07-cadw-lb-oyster]]",
        "William seems to have thought Oystermouth his finest house. When Edward I toured South Wales after his war in the north, he stayed here for two nights, on 10 and 11 December 1284, as William’s guest.[[cite:cb07-cadw-lb-oyster,g08-coflein-oystermouth,cb07-lom-1287]] On the same journey through the south the king came to the abbey of Neath and gave Abbot Adam ‘a very beautiful baudekin’, a rich cloth of silk and gold.[[cite:cb07-lom-1287]]",
        "Three years later the Cymry rose once more. In 1287 Rhys ap Maredudd, lord of Dryslwyn, took castle after castle in the west. On 27 June he reached Swansea and burned it, ‘and then burnt Oystermouth Castle in Gower’.[[cite:cb07-lom-1287,cb07-cadw-lb-oyster]]",
        "## Alina’s Chapel",
        "The finest part of the castle was added early in the fourteenth century: a tall chapel block on the east side of the keep. It is credited to Alina, the last of the de Braose line, who lived here from 1327 to 1331, though it may have been built by her son John, Lord Mowbray.[[cite:cb07-cadw-lb-oyster]] The castle had changed hands in those troubled years. In 1322 Edward II licensed Hugh le Despenser and his wife to grant the castles of Swansea, Oystermouth, Pennard, Loughor and Kilvey to the king’s niece Elizabeth de Burgh.[[cite:cb05-cartae-1322]]",
        "The chapel block has three storeys, with turrets on its corners and a stair in one of them. The chapel itself is on the top floor and was entered from the great hall. It has windows of two lights in its side walls and a window of three lights at the east end, with tracery of crossing bars. In its walls are recesses said to have been confessionals, and at the east end a piscina, a small carved basin for washing the vessels of the Mass.[[cite:cb07-cadw-lb-oyster]] Traces of wall paintings survive on its walls.[[cite:g08-coflein-oystermouth]] John, Lord Mowbray, did not live here, but in 1335 he was ordered to strengthen the defences.[[cite:cb07-cadw-lb-oyster]]",
        "## Hall, Kitchen and Cellars",
        "At the heart of the castle is the old keep of the twelfth century. It had a hall on its first floor, and early in the thirteenth century a second range was built against its north side, making a hall block two rooms deep. Early in the fourteenth century a porch was added on its west side, with a stair up to a pointed door and its own portcullis slot. Holes for beams at the west end of the great hall suggest a screened passage with a minstrels’ gallery above it. Beside the porch is a guardroom with a door that could be barred from inside.[[cite:cb07-cadw-lb-oyster]]",
        "West of the hall stand more ranges, built in stages. One has two vaulted cellars; another, raised by a storey in the fourteenth century, has two cellars one above the other, cisterns to store water, and at its east end a watchtower with a hooded fireplace, from which steps once climbed to the parapet. Against the curtain walls stood buildings of the later Middle Ages: on the east perhaps a barracks, with fireplaces for two storeys, and on the west a kitchen with a great fireplace in its gable.[[cite:cb07-cadw-lb-oyster]]",
        "The lord’s private rooms lay behind the hall. In the north range, below, a fireplace with a sloping hood stands on stone brackets, with window seats in the walls beside it. Above it was the solar, the lord’s own chamber, with two window seats looking north. In one of the western cellars a stone pillar was later set in the middle to carry the vault, and in another range a great pointed window was cut down to make a door when yet another range was built beyond it. Every wall shows how the castle grew, room by room, over two hundred years.[[cite:cb07-cadw-lb-oyster]]",
        "## A Poet of Ystum Llwynarth",
        "The castle stood above a living Welsh parish. In the fifteenth century the poet Rhys Fardd, also called Y Bardd Bach, was ‘of Ystum Llwynarth in Gower’. About ninety prophetic poems are credited to him. Many of them tell of the rise of the Tudors, and they long for the deliverer of Welsh hope, Owain.[[cite:f14b-dwb-rhysfardd]]",
        "## Ruin and Restoration",
        "By the 1530s, when John Leland travelled through Wales, the castle was already a ruin. In later centuries its service buildings were made into cottages, and people lived in the gatehouse in the eighteenth and nineteenth centuries.[[cite:cb07-cadw-lb-oyster]] The castle passed to the Earls of Worcester, later Dukes of Beaufort.[[cite:g08-coflein-oystermouth]]",
        "By the early nineteenth century the ruins were so thick with ivy and choked with rubble that their shape could hardly be seen. In 1843 the Duke of Beaufort had the castle cleared and repaired. The stately hall, the immense kitchen and the guardroom were opened up, the chapel windows were restored, and a piscina and wall paintings came to light in the chapel.[[cite:cb07-lewis-oyster]] The antiquary George Grant Francis led the work on the chapel block in the 1840s.[[cite:cb07-cadw-lb-oyster]] In 1927 the Duke of Beaufort sold the castle to the borough council of Swansea.[[cite:cb07-cadw-lb-oyster]]",
        "The village below grew famous in the same years. Lewis described its limestone quarries, whose stone took a polish like marble, the tramroad that ran to Swansea, the roadstead of Mumbles where 400 or 500 ships could shelter from westerly gales, and the oyster beds that stretched from Mumbles Head almost to Worm’s Head, worked by about 400 dredgermen in the season.[[cite:f14b-lewis-oyster]]",
        "## Oystermouth Castle Today",
        "In 2011 the castle reopened after a refurbishment costing a million pounds. A glass bridge 30 feet high now carries visitors up into Alina’s Chapel, the highest point of the castle, unveiled on 16 July 2011.[[cite:g08-medievalists-oystermouth,g08-coflein-oystermouth]]",
        "Coflein counts at least six phases of building in its walls.[[cite:g08-coflein-oystermouth]] A visitor can read them in order: the stump of Maurice de Londres’s keep, the hall of John de Braose, Llywelyn’s son-in-law, the gate and walls of William, the host of Edward I, and the chapel of Alina high above the bay.[[cite:cb07-cadw-lb-oyster]] Through it all run the names of the princes who took it, Rhys Ieuanc in 1215 and Rhys ap Maredudd in 1287, and before them all the quiet name of Illtud.[[cite:cb05-brut-1215,cb07-lom-1287,cb07-lloyd1-illtud]] Cadw calls it a monument of national importance, well preserved, with much still to learn from its ground.[[cite:cb07-cadw-sam-oyster]]",
        "## More to Read",
        "-> person-illtud.html | Illtud, teacher of Llanilltud Fawr",
        "-> event-gwenllian-and-the-great-revolt.html | Gwenllian and the great revolt of 1136",
        "-> event-the-lord-rhys.html | The Lord Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd",
        "-> place-swansea-castle.html | Swansea Castle, head of the lordship of Gower",
        "-> place-pennard-castle.html | Pennard Castle",
        "-> town-mumbles.html | Mumbles",
        "-> event-the-mumbles-railway.html | The Mumbles Railway",
    ],
    cy=[
        "Saif Castell Ystum Llwynarth ar fryncyn gwyrdd uwchben pentref y Mwmbwls, yn edrych dros holl dro Bae Abertawe. Galwodd Samuel Lewis ef yn ‘un o’r enghreifftiau mwyaf diddorol o hen bensaernïaeth filwrol sy’n aros yn y dywysogaeth’, ac mae Cadw’n ei restru ar y radd uchaf fel ‘un o gestyll canoloesol mawr De Cymru’.[[cite:cb07-lewis-oyster,cb07-cadw-lb-oyster]] Mae ei furiau’n dal hanes Gŵyr ei hun: lle sanctaidd Illtud, cadarnle Normanaidd, gwobr a gipiwyd gan dywysogion Deheubarth, cartref arglwyddi de Braose, ac yn y diwedd adfail sy’n annwyl i bobl Abertawe.",
        "|| Saif | Ar dir uchel uwchben pentref Ystumllwynarth a Bae Abertawe[[cite:cb07-cadw-lb-oyster]]",
        "|| Sefydlwyd | Tua 1107, gan William de Londres[[cite:cb07-cadw-lb-oyster]]",
        "|| Cipiwyd gan y Cymry | 1136, 1215 a 1287[[cite:cb07-cadw-lb-oyster,cb05-brut-1215,cb07-lom-1287]]",
        "|| Fe’i gelwid | Gyda Chasllwchwr, un o ‘allweddi Gŵyr’[[cite:cb06-clark-gower]]",
        "|| Rhestredig | Gradd I, ac yn heneb gofrestredig[[cite:cb07-cadw-lb-oyster,cb07-cadw-sam-oyster]]",
        "## Uwchben y bae",
        "Saif y castell ar dir uchel ychydig i’r gogledd-orllewin o eglwys y plwyf, gan godi’n serth uwchben y pentref a’r bae.[[cite:cb07-cadw-lb-oyster]] Disgrifiodd Lewis y bryncyn fel un a amgylchynid gan glogwyni toredig, â golygfa wych o’r môr. O’r tir uchel o’i amgylch, ysgrifennodd, ceid golygfeydd gwych dros faeau Abertawe a Chaerfyrddin, ar draws penrhyn Gŵyr sydd rhyngddynt, ac allan dros Fôr Hafren. Safai’r pentref ei hun dan graig galch uchel a gadwai haul y gaeaf oddi arno am fisoedd, ac eto yn yr haf roedd yn llawn ymwelwyr.[[cite:cb07-lewis-oyster]]",
        "## Ystum Llwynarth cyn y castell",
        "Roedd y tir yma’n sanctaidd ymhell cyn ei gaeru. Ymestynnai hen gwmwd Gŵyr o glogwyni’r penrhyn tua’r gogledd ar draws y wlad wylltach rhwng Llwchwr a Thawe. Ynddo, ysgrifennodd J. E. Lloyd, yr oedd Llangyfelach, Llandeilo Ferwallt, ac ‘Ystum Llwynarth, a elwir bellach yn Oystermouth, lle bu Illtud yn byw mewn encil sanctaidd’.[[cite:cb07-lloyd1-illtud]] Illtud oedd athro mawr Llanilltud Fawr, y ganolfan ddysg hynaf ym Mhrydain.",
        "Mae’r Historia Brittonum, a ysgrifennwyd yn y nawfed ganrif, yn cyfrif ymhlith rhyfeddodau Prydain allor mewn lle a eilw’n Loyngarth, a chysylltodd Lloyd Loyngarth ag Ystum Llwynarth. Dangosid yr allor i ymwelwyr diweddarach fel un a grogai yn yr awyr heb ddim i’w chynnal. Ychwanega Lloyd fod hanesion am fywyd gweddi Illtud yn Ystum Llwynarth yn cael eu ‘clywed yn barchus gan genedlaethau diweddarach’.[[cite:cb07-lloyd1-illtud]] Cyn i unrhyw farchog ddod i Ŵyr, felly, roedd y gornel hon o’r bae yn gyrchfan pererinion.",
        "Roedd eglwys Ystum Llwynarth yn ddigon hen i’r arglwyddi Normanaidd cyntaf ei rhoi ymaith. Dywed cofnodion Abaty Sant Pedr yng Nghaerloyw i Maurice, mab William de Londres, roi iddo yn 1141 eglwysi Ewenni, Sain Ffraid, Tregolwyn, Pen-bre ac ‘Ystumllwynarth yng Ngŵyr’.[[cite:cb07-lom-1141]]",
        "## Y Normaniaid yn dod i Ŵyr",
        "Cymerwyd Gŵyr oddi ar y Cymry yn gynnar yn y ddeuddegfed ganrif. Rhoddodd Harri I ef i’w gyfaill Harri, Iarll Warwick, a wnaeth aber Tawe yn ganolfan ei arglwyddiaeth newydd a thrwy hynny sefydlu Abertawe. Daeth gwladychwyr Saesneg i’r penrhyn deheuol, ac o’r adeg honno y daeth y gwahaniaeth, a barhaodd hyd ei ddydd ei hun meddai Lloyd, rhwng Gŵyr Saesneg yn y de a Gŵyr Gymraeg yn y gogledd.[[cite:cb07-lloyd2-gower]]",
        "Sefydlwyd Ystum Llwynarth tua 1107 gan William de Londres, arglwydd Ogwr. O bridd a phren yr oedd ei gastell cyntaf mae’n debyg.[[cite:cb07-cadw-lb-oyster]] Cofnododd Lewis, wrth ysgrifennu yn 1849, ddau draddodiad arall: mai Henry de Beaumont, Iarll Warwick ei hun, a’i cododd, neu Richard de Granville, un o farchogion Robert Fitz Hamon.[[cite:cb07-lewis-oyster]] Aeth Abertawe yn ben arglwyddiaeth Gŵyr, ac oddi tano safai Ystum Llwynarth a Chasllwchwr, ‘a elwid yn allweddi Gŵyr’.[[cite:cb06-clark-gower]]",
        "## Y tywysogion yn taro’n ôl",
        "Nid arhosodd yr allweddi’n hir yn nwylo’r Normaniaid. Yn 1136, pan gododd Cymry’r de yn erbyn y newydd-ddyfodiaid, dywedir i’r castell cyntaf yn Ystum Llwynarth gael ei ddinistrio.[[cite:cb07-cadw-lb-oyster]] Ailgododd Maurice de Londres ef, y tro hwn â gorthwr carreg, yn y blynyddoedd tua 1138 i 1141.[[cite:g08-coflein-oystermouth]] Mae rhan o’i orthwr yn sefyll yng nghalon y castell o hyd.[[cite:cb07-cadw-lb-oyster]]",
        "Daeth tywysogion Deheubarth yn ôl dro ar ôl tro. Tua 1151 croesodd Maredudd a Rhys, meibion ifanc Gruffudd ap Rhys, afon Llwchwr i Ŵyr a dinistrio’r castell a warchodai’r rhyd. ‘I’r dwyrain ac i’r gorllewin,’ ysgrifennodd Lloyd, ‘teimlwyd eu grym.’[[cite:cb07-lloyd2-gower]] Tyfodd y brawd ieuengaf hwnnw i fod yn Arglwydd Rhys.",
        "Daeth yr ymosodiad enwocaf yn 1215, blwyddyn y Magna Carta. Casglodd Rhys Ieuanc, ŵyr yr Arglwydd Rhys, fyddin fawr, cipio Cydweli a Charnwyllion, a throi ar Ŵyr. Mae Brut y Tywysogion yn adrodd yr hyn a ddilynodd. Cipiodd gastell Llwchwr, yna castell Hu. Drannoeth gorymdeithiodd ar Ystum Llwynarth, a llosgodd y garsiwn y dref rhag ei ofn. Gwersyllodd Rhys o amgylch y castell y noson honno, ei gipio drannoeth a’i losgi gyda’r dref. ‘Ac erbyn diwedd tridiau darostyngodd holl gestyll Gŵyr; ac felly, yn llawen a buddugoliaethus, dychwelodd adref.’[[cite:cb05-brut-1215]]",
        "Rhoddodd Lloyd y peth mewn un llinell: ‘ysgubodd y Rhys ieuengaf arfordir Môr Hafren o Abertawe i Gaerfyrddin.’ Cyfrifodd bedwar castell yng Ngŵyr a gipiwyd gan Rys, ac roedd Ystum Llwynarth yn un.[[cite:cb07-lloyd2-1215]] Mae Coflein yn enwi Maelgwn ap Rhys gyda Rhys Ieuanc fel y tywysogion a’i llosgodd.[[cite:g08-coflein-oystermouth]] Daliodd y Cymry’r castell tan 1220.[[cite:cb07-cadw-lb-oyster]]",
        "## Mab-yng-nghyfraith Llywelyn",
        "Daeth Gŵyr yn ôl i deulu de Braose drwy law Llywelyn ab Iorwerth, Llywelyn Fawr. Yn 1219 rhoddodd y tywysog ei ferch Margaret yn wraig i’r John de Braose ifanc, a geisiai adennill tiroedd ei deulu. Cymerodd Llywelyn Ŵyr gan Rys Gryg a’i roi i John, ac ym mis Rhagfyr 1221 fe’i hanogodd i atgyweirio castell Abertawe.[[cite:cb07-lloyd2-1219]] Felly daliai arglwyddi de Braose Gŵyr Ystum Llwynarth eto fel mab-yng-nghyfraith Tywysog Cymru.",
        "Mae’n debyg i John de Braose ailgodi Ystum Llwynarth yn fuan wedyn. Ehangodd yr hen orthwr yn floc neuadd mwy crand, ac ychwanegwyd rhesi newydd ar y gogledd-orllewin a’r gorllewin.[[cite:cb07-cadw-lb-oyster]]",
        "## Castell arglwyddi de Braose",
        "Cryfhaodd ei fab William de Braose y castell eto, yn y blynyddoedd 1256 i 1266 mae’n debyg, ar ôl ymosodiad arall. Ef a gododd y porthdy a’r llenfuriau sy’n sefyll o hyd.[[cite:cb07-cadw-lb-oyster]] Mae dau fur yn rhedeg ar ongl o’r porth i wneud cwrt bras-drionglog, â’r gorthwr a’i adeiladau ar draws yr ochr ogleddol ar y tir uchaf. Roedd gan y porthdy ddau dŵr crwn, wedi’u torri i lawr bellach, ac mae ei lwybr dan gromen faril o garreg ac mae rhigol un porthcwlis ynddo o hyd. Mae grisiau wrth ei ymyl yn arwain i fyny at y rhodfa ar y ddau lenfur.[[cite:cb07-cadw-lb-oyster]]",
        "Ymddengys mai Ystum Llwynarth oedd hoff gartref William. Pan deithiodd Edward I drwy Dde Cymru ar ôl ei ryfel yn y gogledd, arhosodd yma am ddwy noson, ar 10 ac 11 Rhagfyr 1284, yn westai i William.[[cite:cb07-cadw-lb-oyster,g08-coflein-oystermouth,cb07-lom-1287]] Ar yr un daith drwy’r de daeth y brenin i abaty Castell-nedd a rhoi i’r Abad Adam ‘a very beautiful baudekin’, brethyn cyfoethog o sidan ac aur.[[cite:cb07-lom-1287]]",
        "Dair blynedd yn ddiweddarach cododd y Cymry unwaith eto. Yn 1287 cipiodd Rhys ap Maredudd, arglwydd Dryslwyn, gastell ar ôl castell yn y gorllewin. Ar 27 Mehefin cyrhaeddodd Abertawe a’i llosgi, ‘ac yna llosgi Castell Ystumllwynarth yng Ngŵyr’.[[cite:cb07-lom-1287,cb07-cadw-lb-oyster]]",
        "## Capel Alina",
        "Ychwanegwyd rhan harddaf y castell yn gynnar yn y bedwaredd ganrif ar ddeg: bloc capel uchel ar ochr ddwyreiniol y gorthwr. Fe’i priodolir i Alina, yr olaf o linach de Braose, a drigai yma o 1327 hyd 1331, er y gall mai ei mab John, Arglwydd Mowbray, a’i cododd.[[cite:cb07-cadw-lb-oyster]] Roedd y castell wedi newid dwylo yn y blynyddoedd cythryblus hynny. Yn 1322 rhoddodd Edward II drwydded i Hugh le Despenser a’i wraig roi cestyll Abertawe, Ystumllwynarth, Pennard, Casllwchwr a Chilfái i nith y brenin, Elizabeth de Burgh.[[cite:cb05-cartae-1322]]",
        "Mae gan floc y capel dri llawr, â thyredau ar ei gorneli a grisiau yn un ohonynt. Mae’r capel ei hun ar y llawr uchaf a cheid mynediad iddo o’r neuadd fawr. Mae ganddo ffenestri deuolau yn ei furiau ochr a ffenestr deirolau yn y pen dwyreiniol, â rhwyllwaith o farrau croes. Yn ei furiau mae cilfachau y dywedir eu bod yn gyffesgelloedd, ac yn y pen dwyreiniol piscina, basn cerfiedig bach i olchi llestri’r Offeren.[[cite:cb07-cadw-lb-oyster]] Erys olion paentiadau ar ei furiau.[[cite:g08-coflein-oystermouth]] Nid oedd John, Arglwydd Mowbray, yn byw yma, ond yn 1335 fe’i gorchmynnwyd i gryfhau’r amddiffynfeydd.[[cite:cb07-cadw-lb-oyster]]",
        "## Neuadd, cegin a seleri",
        "Yng nghalon y castell mae hen orthwr y ddeuddegfed ganrif. Roedd neuadd ar ei lawr cyntaf, ac yn gynnar yn y drydedd ganrif ar ddeg codwyd ail res yn erbyn ei ochr ogleddol, gan wneud bloc neuadd ddwy ystafell o ddyfnder. Yn gynnar yn y bedwaredd ganrif ar ddeg ychwanegwyd cyntedd ar ei ochr orllewinol, â grisiau i fyny at ddrws pigfain a’i rigol porthcwlis ei hun. Mae tyllau trawstiau ym mhen gorllewinol y neuadd fawr yn awgrymu llwybr dan sgrîn ag oriel y cerddorion uwch ei ben. Wrth y cyntedd mae ystafell warchod â drws y gellid ei folltio o’r tu mewn.[[cite:cb07-cadw-lb-oyster]]",
        "I’r gorllewin o’r neuadd saif rhagor o resi, a godwyd fesul cam. Mae gan un ddwy seler gromennog; mae gan un arall, a godwyd yn uwch o lawr yn y bedwaredd ganrif ar ddeg, ddwy seler y naill uwchben y llall, cronfeydd i gadw dŵr, ac yn ei phen dwyreiniol dŵr gwylio â lle tân cwfl, y dringai grisiau ohono unwaith at y parapet. Yn erbyn y llenfuriau safai adeiladau’r Oesoedd Canol diweddar: ar y dwyrain barics efallai, â lleoedd tân i ddau lawr, ac ar y gorllewin gegin â lle tân mawr yn ei thalcen.[[cite:cb07-cadw-lb-oyster]]",
        "Y tu ôl i’r neuadd roedd ystafelloedd preifat yr arglwydd. Yn y rhes ogleddol, islaw, saif lle tân â chwfl goleddol ar gorbelau carreg, â seddau ffenestr yn y muriau wrth ei ymyl. Uwch ei ben roedd y solar, siambr yr arglwydd ei hun, â dwy sedd ffenestr yn edrych tua’r gogledd. Yn un o’r seleri gorllewinol gosodwyd piler carreg yn y canol yn ddiweddarach i gynnal y gromen, ac mewn rhes arall torrwyd ffenestr bigfain fawr i lawr i wneud drws pan godwyd rhes arall eto y tu hwnt iddi. Mae pob mur yn dangos sut y tyfodd y castell, ystafell wrth ystafell, dros ddau gan mlynedd.[[cite:cb07-cadw-lb-oyster]]",
        "## Bardd o Ystum Llwynarth",
        "Safai’r castell uwchben plwyf Cymraeg byw. Yn y bymthegfed ganrif roedd y bardd Rhys Fardd, a elwid hefyd Y Bardd Bach, ‘o Ystum Llwynarth yng Ngŵyr’. Priodolir tua naw deg o ddaroganau iddo. Mae llawer ohonynt yn sôn am godiad y Tuduriaid, ac maent yn hiraethu am waredwr gobaith y Cymry, Owain.[[cite:f14b-dwb-rhysfardd]]",
        "## Adfail ac adfer",
        "Erbyn y 1530au, pan deithiodd John Leland drwy Gymru, roedd y castell eisoes yn adfail. Mewn canrifoedd diweddarach troswyd ei adeiladau gwasanaeth yn fythynnod, a bu pobl yn byw yn y porthdy yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg.[[cite:cb07-cadw-lb-oyster]] Aeth y castell i Ieirll Caerwrangon, Dugiaid Beaufort yn ddiweddarach.[[cite:g08-coflein-oystermouth]]",
        "Erbyn dechrau’r bedwaredd ganrif ar bymtheg roedd yr adfeilion mor drwchus o eiddew ac mor llawn o rwbel fel mai prin y gellid gweld eu siâp. Yn 1843 trefnodd Dug Beaufort i’r castell gael ei glirio a’i drwsio. Agorwyd y neuadd urddasol, y gegin enfawr a’r ystafell warchod, adferwyd ffenestri’r capel, a daeth piscina a phaentiadau mur i’r golwg yn y capel.[[cite:cb07-lewis-oyster]] Yr hynafiaethydd George Grant Francis a arweiniodd y gwaith ar floc y capel yn y 1840au.[[cite:cb07-cadw-lb-oyster]] Yn 1927 gwerthodd Dug Beaufort y castell i gyngor bwrdeistref Abertawe.[[cite:cb07-cadw-lb-oyster]]",
        "Daeth y pentref islaw yn enwog yn yr un blynyddoedd. Disgrifiodd Lewis ei chwareli calchfaen, y cymerai eu carreg sglein fel marmor, y dramffordd a redai i Abertawe, angorfa’r Mwmbwls lle gallai 400 neu 500 o longau gysgodi rhag gwyntoedd y gorllewin, a’r gwelyau wystrys a ymestynnai o Drwyn y Mwmbwls bron i Ben Pyrod, a weithid gan tua 400 o lusgwyr yn eu tymor.[[cite:f14b-lewis-oyster]]",
        "## Castell Ystum Llwynarth heddiw",
        "Yn 2011 ailagorodd y castell ar ôl gwaith adnewyddu a gostiodd filiwn o bunnoedd. Mae pont wydr 30 troedfedd o uchder bellach yn cario ymwelwyr i fyny i Gapel Alina, man uchaf y castell; fe’i dadorchuddiwyd ar 16 Gorffennaf 2011.[[cite:g08-medievalists-oystermouth,g08-coflein-oystermouth]]",
        "Mae Coflein yn cyfrif o leiaf chwe chyfnod o adeiladu yn ei furiau.[[cite:g08-coflein-oystermouth]] Gall ymwelydd eu darllen yn eu trefn: bonyn gorthwr Maurice de Londres, neuadd John de Braose, mab-yng-nghyfraith Llywelyn, porth a muriau William, gwesteiwr Edward I, a chapel Alina yn uchel uwchben y bae.[[cite:cb07-cadw-lb-oyster]] Drwy’r cyfan rhed enwau’r tywysogion a’i cipiodd, Rhys Ieuanc yn 1215 a Rhys ap Maredudd yn 1287, a chyn pob un ohonynt enw tawel Illtud.[[cite:cb05-brut-1215,cb07-lom-1287,cb07-lloyd1-illtud]] Mae Cadw yn ei alw’n heneb o bwys cenedlaethol, mewn cyflwr da, â llawer i’w ddysgu eto o’i ddaear.[[cite:cb07-cadw-sam-oyster]]",
        "## Rhagor i’w ddarllen",
        "-> person-illtud.html | Illtud, athro Llanilltud Fawr",
        "-> event-gwenllian-and-the-great-revolt.html | Gwenllian a gwrthryfel mawr 1136",
        "-> event-the-lord-rhys.html | Yr Arglwydd Rhys",
        "-> person-maelgwn-ap-rhys.html | Maelgwn ap Rhys",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd",
        "-> place-swansea-castle.html | Castell Abertawe, pen arglwyddiaeth Gŵyr",
        "-> place-pennard-castle.html | Castell Pennard",
        "-> town-mumbles.html | Y Mwmbwls",
        "-> event-the-mumbles-railway.html | Rheilffordd y Mwmbwls",
    ])


# =====================================================================================================================
LONG["oxwich-castle"] = dict(
    en=[
        "Oxwich Castle stands on a wooded hill above Oxwich Bay, on the south coast of Gower. Cadw puts it plainly: it ‘isn’t really a castle at all’. It is a great Tudor manor house, built by an ambitious father and son, Sir Rice Mansel and Sir Edward Mansel, who gave it a gateway, battlements and towers to show the world how high their family had risen.[[cite:cb07-cadw-visit-oxwich]] Cadw lists it at the highest grade as ‘an Elizabethan prodigy house of national importance to Wales’.[[cite:cb07-cadw-lb-oxwich]] Its story is the story of a Gower family who grew from lords of a Gower manor to the chief landowners of the peninsula and beyond.",
        "|| Stands | On high ground south of Oxwich village, above Oxwich Bay[[cite:cb07-cadw-lb-oxwich]]",
        "|| Built | South range by Sir Rice Mansel, 1520s–1530s; great east range by Sir Edward Mansel, 1560s–1570s[[cite:cb07-cadw-lb-oxwich]]",
        "|| Before | A medieval castle of the de la Meres and the Penrices[[cite:cb07-cadw-lb-oxwich]]",
        "|| Listed | Grade I; the dovecote Grade II[[cite:cb07-cadw-lb-oxwich,cb07-cadw-lb-dovecote]]",
        "|| Today | In the care of Cadw; still owned by descendants of the Mansels[[cite:cb07-cadw-visit-oxwich]]",
        "## Oxwich and Its Bay",
        "Oxwich lies on the western shore of the bay that carries its name. Samuel Lewis, writing in 1849, counted it 14 miles from Swansea by way of Penrice, or 13 across the sands. The bay had deep water at every state of the tide and good anchorage. Smooth sands ran along its northern side, high cliffs sheltered it on the east, and on the west gentle hills were wooded from the water’s edge to their tops.[[cite:cb07-lewis-oxwich]]",
        "The people of the parish made their living from both land and sea. Some blasted the limestone rocks and dug stone on the shore, which small ships carried across the Channel to Devon. Lobsters and crabs were caught in the bay. The church, dedicated to Saint Illtud, stands at the foot of a hill on the western side of the bay, and inside is an old altar-tomb carved with the figures of a knight and his lady. Seen from the sands, Lewis thought, the little church tucked under its hill made a very picturesque sight, and on the hill above the village stood the ruins of the castle.[[cite:cb07-lewis-oxwich]]",
        "Oxwich lay in the southern part of Gower, the peninsula where English settlers came in the twelfth century, after Henry I gave Gower to his friend the Earl of Warwick. From that time the peninsula was known as English Gower, and the hill country to the north as Welsh Gower.[[cite:cb07-lloyd2-gower]]",
        "The cliffs west of the bay hold one of the oldest stories in Wales. In a limestone cliff between Oxwich Bay and Worm’s Head are two sea caves, reached only at low tide. There in 1823 William Buckland found the bones of elephant, rhinoceros, bear and hyena, and the left side of a human skeleton coloured with red ochre, with shells and pieces of ivory rods and rings beside it.[[cite:g13-buckland-1823]] It is known today as the Red Lady of Paviland.[[cite:g08-herald-gower]]",
        "## The Older Castle",
        "There was a castle at Oxwich before the Mansels. Some fragments built into the later north-east range have been taken as traces of it. Alternatively, the older castle may have stood about 150 metres to the north-east, where the stump of a tower survives.[[cite:cb07-cadw-lb-oxwich]] That tower stands on an outcrop of rock. It is rectangular, built of limestone rubble, 11 metres by 8, with walls about 1.5 metres thick, and only a broken doorway is left in its north wall. Cadw notes that it is like the square keeps of other small castles in Glamorgan, and that it may be all that remains of the castle that stood here before the Tudor house.[[cite:cb07-cadw-sam-oxtower]]",
        "The medieval manor was held by the de la Mere family down to the thirteenth century. It then passed to the Penrice family, and from them, before 1459, to the Mansels.[[cite:cb07-cadw-lb-oxwich]]",
        "## The Penrice Lords of Oxwich",
        "The charters of Margam Abbey, printed by G. T. Clark, let us follow the Penrices at Oxwich. On 18 May 1323 Robert de Penres signed away to William de la Lake, the rector of Oxwich, his goods and rights in the manor. On the back of the deed a later hand wrote ‘A graunte of the manor of Oxwich from Robert Penrice, kt.’[[cite:cb07-cartae-penres]] The same month, the lady of Gower, Elizabeth de Burgh, ordered William de la Lake to answer at her county court, which sat that year at Pennard. There the parties came to terms. Clark explains that the court of Gower, like that of Glamorgan, moved from place to place, and one of its sittings was at Pennard, across the bay from Oxwich.[[cite:cb05-cartae-1323]]",
        "The Penrices kept their hold. On 5 March 1352, in the court of John de Mowbray, lord of Gower, at Swansea, the manor of Oxwich and the right to choose its rector were settled on John, son of Robert de Penres, and Johanna his wife. Among the witnesses were Richard Turberville, John de la Beere, Robert de la Mare, Richard Scurlage and a Richard Mansel.[[cite:cb07-cartae-penres]] In 1383 John de Penrees, ‘lord of Oxwich’, was given the site of a house plot inside the castle bailey at Swansea.[[cite:cb07-cartae-penres]]",
        "Their name came from Penrice, the great castle at the head of Oxwich Bay. Clark wrote that it ‘stands at the bottom of Oxwich Bay, a mile within the shore, and about 150 feet above the sea’, with the long ridge of Cefn Bryn behind it. In the area inside its walls, he said, it was second only to Caerphilly, Cardiff and Coity among the castles of Glamorgan.[[cite:cb07-clark-penrice]]",
        "## The Mansels Come",
        "The Mansels of Gower came from Walter Mansel of Missenden. His grandson Richard married Lucy Scurlage, heiress of Scurlage Castle in Gower. Their son Hugh married Isabel Penrice, ‘and so acquired Penrice Castle, one of the three keys of Gower, and became the chief of the local landowners’.[[cite:cb07-cartae-mansel]] So Oxwich and Penrice came together in Mansel hands, and the family made Oxwich their home. Clark wrote that ‘they seem to have resided at Oxwich House or Castle until the Reformation’.[[cite:cb07-cartae-mansel]]",
        "The Scurlage name had its own story. Clark recorded that the family was said to descend from a settler who held the manor called Scurlage Castle, in the parish of Llanddewi in Gower. Philip Scurlage married Margaret, the heiress of Sir Richard Stackpole, and their daughter Lucy was the bride who brought the Scurlage lands to the Mansels.[[cite:cb07-cartae-mansel]] Cadw sums up what the family became: part of a ‘powerful gentry class whose lifestyle resembled that of past feudal magnates’.[[cite:cb07-cadw-lb-oxwich]] At Oxwich they would build a house to match.",
        "## Sir Rice Mansel",
        "The builder of the first great house was Rice Mansel. In 1516 he appears in a Margam charter as ‘Rice Mauncell, esquire, lord of Oxwich’, letting a holding to Philip Cradock for 99 years. His small seal showed a hand grasping a dagger. The next year he let a weir on ‘Oxmoche sonde’, the sand of Oxwich Bay, for ninety-nine years at sixteen pence a year, so the bay’s fish were part of the wealth of the house.[[cite:cb07-cartae-leases]]",
        "Rice Mansel’s fortunes grew. When the abbeys were closed, he bought the lands of the great Cistercian abbey of Margam, and by 1540 he had most of them and had begun a grand Tudor house there.[[cite:g08-blb-margamabbey]] In time the family moved to Margam, building a house from the stones of the old abbey.[[cite:cb07-cartae-mansel]] But Oxwich was where his rise began, and it was here that he first built in stone.",
        "The Glamorgan historian Rice Merrick, writing in 1578, named Sir Rice as the builder of the earlier part of the house. The Royal Commission took this to mean the south-east range, built in the 1520s or 1530s.[[cite:cb07-cadw-lb-oxwich]] It was the more modest of the two great ranges, and it is still whole today.[[cite:cb07-cadw-visit-oxwich]]",
        "## The Gateway",
        "Every visitor still comes in as Sir Rice’s guests did, through his gateway on the south-west side of the courtyard. A small four-centred arch of Sutton stone opens between two round piers, and above it a carved panel shows the Mansel arms quartered with those of Penrice and Scurlage, the heiresses who brought the family its land, with the initials of Rice Mansel. Over all this springs a high arch with a slot for dropping missiles and a walk along its top, as if to defend the gate.[[cite:cb07-cadw-lb-oxwich]] Cadw calls these ‘mock-military flourishes’, made to show the family’s standing rather than for any siege.[[cite:cb07-cadw-visit-oxwich]]",
        "To the right of the gate stands a half-round tower with two small Tudor windows, and probably a second one once stood to the left to match it. The south range has Tudor windows of four and two lights under hood moulds, and a stair in the round tower climbs to the upper floor. Inside were a kitchen, a middle room and inner rooms beyond, warmed by fireplaces in the side walls.[[cite:cb07-cadw-lb-oxwich]] Evidence in the walls shows that this range once stood a storey higher than it does now.[[cite:cb07-cadw-lb-oxwich]]",
        "## Sir Edward Mansel’s Great Range",
        "Sir Rice’s son, Sir Edward Mansel, built on a far grander scale. In 1578 Merrick wrote that the house was ‘lately re-edified or repaired by Sr. Ed: Mansell, kt.’ The Royal Commission gave Edward the whole north-east range, with its great hall, long gallery and tall east tower, in the 1560s or 1570s, though some have since read the building differently.[[cite:cb07-cadw-lb-oxwich]] A Margam deed of 1 April 1579 names him ‘Edward Maunsell of Oxenwych in the countee of Glamorgan knight’.[[cite:cb07-cartae-leases]]",
        "The north-east range was the showpiece. A stair building, now only foundations, led up to the great hall, which rose through two storeys. One of its windows survives, three tiers of lights one above another. Above the hall ran the long gallery, the full length of the range, and five of its windows still stand at the top of the wall. Beneath were vaulted cellars and a vaulted kitchen beside the stair.[[cite:cb07-cadw-lb-oxwich]] From the gallery the family and their guests looked out over the sea.[[cite:cb07-cadw-visit-oxwich]]",
        "The courtyard itself is square, and the walls round it still show the holes left by the builders’ scaffolding. On its north-east side the great range had three tower-like projections. At its north-west end ten small windows are set at different heights, because they lit the landings of a stair, and high in one wall is a fireplace with stone-framed cupboards on either side, the last trace of a fine upper room.[[cite:cb07-cadw-lb-oxwich]]",
        "At the east end rose a tower of six storeys, lit by Tudor windows of one or two lights. On its south-east face, which catches the sun, the windows are dressed with hood moulds, and Cadw notes that this face was meant to be seen to good effect from Oxwich Bay.[[cite:cb07-cadw-lb-oxwich]] Lewis, in 1849, described the same tower, six storeys high, lit on three sides by many windows set at different levels.[[cite:cb07-lewis-oxwich]]",
        "## The Dovecote",
        "Just north of the great range stands the round shell of a dovecote, built of local limestone. About two-thirds of its wall still stands, nearly a metre thick, though its domed roof has gone. Inside, eleven rows of nesting holes run round the wall.[[cite:cb07-cadw-lb-dovecote]] Cadw counts some 300 nests. The birds gave the house fresh meat all year round, and a dovecote this size was also a sign of rank.[[cite:cb07-cadw-visit-oxwich]]",
        "## Farmhouse and Ruin",
        "The Mansels left Oxwich about 1630. The great north-east range and its tower fell into ruin, and today they stand to almost their full height on the courtyard side, but on the outside only as far as the cellar vaults.[[cite:cb07-cadw-lb-oxwich]] Sir Rice’s south range lived on as a farmhouse for about two hundred years, until 1954.[[cite:cb07-cadw-visit-oxwich]] Lewis saw it in 1849: the great tower, the state rooms still sound on the outside, and the old range ‘now occupied as a farmhouse’. He judged that the house had been ‘intended rather as a residence than as a place of strength’.[[cite:cb07-lewis-oxwich]]",
        "## Oxwich Castle Today",
        "Oxwich Castle is now in the care of Cadw. The south range is roofed, with a modern stair and room for the custodian, and the rest has been made safe as a ruin.[[cite:cb07-cadw-lb-oxwich]] Remarkably, it is still owned by descendants of the Mansel family. It opens for guided tours on chosen days in summer. Visitors cross a cobbled courtyard, climb a single wooden stair into the bedroom and upper floors of Sir Rice’s range, and duck their heads in the low, dim rooms below, where the eye slowly adjusts to the half-light.[[cite:cb07-cadw-visit-oxwich]]",
        "The bay below is part of the Gower that in 1956 became the first Area of Outstanding Natural Beauty in the United Kingdom, famous for its cliffs, dunes and beaches.[[cite:g08-herald-gower]] A visit to the castle joins the two stories of Gower: the shore where fishermen set their weirs on Oxwich sand, and the house where the Mansels set their arms over the gate. From here a family of Gower climbed to Margam, and the stones they raised still look out across the water.[[cite:cb07-cartae-leases,cb07-cadw-lb-oxwich,g08-blb-margamabbey]]",
        "## More to Read",
        "-> place-margam.html | Margam Abbey, where the Mansels moved",
        "-> person-illtud.html | Illtud, saint of the church at Oxwich",
        "-> place-pennard-castle.html | Pennard Castle, across the bay",
        "-> place-swansea-castle.html | Swansea Castle",
        "-> town-port-eynon.html | Port Eynon",
        "-> town-swansea.html | Swansea",
    ],
    cy=[
        "Saif Castell Oxwich ar fryn coediog uwchben Bae Oxwich, ar arfordir deheuol Gŵyr. Mae Cadw’n ei ddweud yn blaen: ‘nid castell mo hwn mewn gwirionedd’. Maenordy Tuduraidd mawr ydyw, a godwyd gan dad a mab uchelgeisiol, Syr Rice Mansel a Syr Edward Mansel, a roddodd iddo borth, bylchfuriau a thyrau i ddangos i’r byd mor uchel yr oedd eu teulu wedi codi.[[cite:cb07-cadw-visit-oxwich]] Mae Cadw’n ei restru ar y radd uchaf fel ‘plasty rhyfeddol Elisabethaidd o bwys cenedlaethol i Gymru’.[[cite:cb07-cadw-lb-oxwich]] Hanes teulu o Ŵyr yw ei hanes, teulu a dyfodd o arglwyddi maenor yng Ngŵyr i fod yn bennaf dirfeddianwyr y penrhyn a thu hwnt.",
        "|| Saif | Ar dir uchel i’r de o bentref Oxwich, uwchben Bae Oxwich[[cite:cb07-cadw-lb-oxwich]]",
        "|| Codwyd | Y rhes ddeheuol gan Syr Rice Mansel, 1520au–1530au; y rhes ddwyreiniol fawr gan Syr Edward Mansel, 1560au–1570au[[cite:cb07-cadw-lb-oxwich]]",
        "|| Cynt | Castell canoloesol teuluoedd de la Mere a Penrice[[cite:cb07-cadw-lb-oxwich]]",
        "|| Rhestredig | Gradd I; y colomendy Gradd II[[cite:cb07-cadw-lb-oxwich,cb07-cadw-lb-dovecote]]",
        "|| Heddiw | Yng ngofal Cadw; yn eiddo i ddisgynyddion y Manseliaid o hyd[[cite:cb07-cadw-visit-oxwich]]",
        "## Oxwich a’i fae",
        "Saif Oxwich ar lan orllewinol y bae sy’n dwyn ei enw. Cyfrifodd Samuel Lewis, wrth ysgrifennu yn 1849, ei fod 14 milltir o Abertawe drwy Ben-rhys, neu 13 ar draws y tywod. Roedd dŵr dwfn yn y bae ar bob llanw ac angorfa dda. Rhedai tywod llyfn ar hyd ei ochr ogleddol, cysgodai clogwyni uchel ef ar y dwyrain, ac ar y gorllewin roedd bryniau esmwyth yn goediog o fin y dŵr hyd eu copaon.[[cite:cb07-lewis-oxwich]]",
        "Enillai pobl y plwyf eu bywoliaeth o’r tir ac o’r môr. Ffrwydrai rhai greigiau calch a chloddio cerrig ar y traeth, a gludid gan longau bach ar draws y Sianel i Ddyfnaint. Delid cimychiaid a chrancod yn y bae. Saif yr eglwys, a gysegrwyd i Sant Illtud, wrth droed bryn ar ochr orllewinol y bae, a thu mewn mae hen feddrod allor â delwau marchog a’i arglwyddes wedi’u cerfio arno. O’r tywod, meddyliai Lewis, roedd yr eglwys fach dan ei bryn yn olygfa hardd iawn, ac ar y bryn uwchben y pentref safai adfeilion y castell.[[cite:cb07-lewis-oxwich]]",
        "Roedd Oxwich yn rhan ddeheuol Gŵyr, y penrhyn lle daeth gwladychwyr Saesneg yn y ddeuddegfed ganrif, ar ôl i Harri I roi Gŵyr i’w gyfaill Iarll Warwick. O’r adeg honno gelwid y penrhyn yn Ŵyr Saesneg, a’r wlad fryniog i’r gogledd yn Ŵyr Gymraeg.[[cite:cb07-lloyd2-gower]]",
        "Mae’r clogwyni i’r gorllewin o’r bae yn dal un o hanesion hynaf Cymru. Mewn clogwyn calchfaen rhwng Bae Oxwich a Phen Pyrod mae dwy ogof fôr, na ellir eu cyrraedd ond ar drai. Yno yn 1823 cafodd William Buckland esgyrn eliffant, rhinoseros, arth a udfil, ac ochr chwith ysgerbwd dynol wedi’i liwio â phridd coch, â chregyn a darnau o wiail a modrwyau ifori wrth ei ymyl.[[cite:g13-buckland-1823]] Fe’i gelwir heddiw yn Foneddiges Goch Paviland.[[cite:g08-herald-gower]]",
        "## Yr hen gastell",
        "Roedd castell yn Oxwich cyn y Manseliaid. Barnwyd bod rhai darnau a godwyd i mewn i’r rhes ogledd-ddwyreiniol ddiweddarach yn olion ohono. Neu, efallai i’r hen gastell sefyll tua 150 metr i’r gogledd-ddwyrain, lle mae bonyn tŵr yn aros.[[cite:cb07-cadw-lb-oxwich]] Saif y tŵr hwnnw ar frigiad craig. Mae’n betryal, o rwbel calchfaen, 11 metr wrth 8, â muriau tua 1.5 metr o drwch, a dim ond drws drylliedig sydd ar ôl yn ei fur gogleddol. Noda Cadw ei fod yn debyg i orthwrau sgwâr cestyll bach eraill Morgannwg, ac y gall fod yn weddill y castell a safai yma cyn y tŷ Tuduraidd.[[cite:cb07-cadw-sam-oxtower]]",
        "Teulu de la Mere a ddaliai’r faenor ganoloesol hyd y drydedd ganrif ar ddeg. Aeth wedyn i deulu Penrice, ac oddi wrthynt hwy, cyn 1459, i’r Manseliaid.[[cite:cb07-cadw-lb-oxwich]]",
        "## Arglwyddi Penrice yn Oxwich",
        "Mae siarteri Abaty Margam, a argraffwyd gan G. T. Clark, yn gadael inni ddilyn teulu Penrice yn Oxwich. Ar 18 Mai 1323 rhoddodd Robert de Penres i William de la Lake, rheithor Oxwich, ei nwyddau a’i hawliau yn y faenor. Ar gefn y weithred ysgrifennodd llaw ddiweddarach ‘A graunte of the manor of Oxwich from Robert Penrice, kt.’[[cite:cb07-cartae-penres]] Yr un mis, gorchmynnodd arglwyddes Gŵyr, Elizabeth de Burgh, i William de la Lake ateb yn ei llys sirol, a eisteddai’r flwyddyn honno ym Mhennard. Yno daeth y partïon i gytundeb. Esbonia Clark fod llys Gŵyr, fel llys Morgannwg, yn symud o le i le, a bod un o’i eisteddiadau ym Mhennard, ar draws y bae o Oxwich.[[cite:cb05-cartae-1323]]",
        "Daliodd teulu Penrice eu gafael. Ar 5 Mawrth 1352, yn llys John de Mowbray, arglwydd Gŵyr, yn Abertawe, sicrhawyd maenor Oxwich a’r hawl i ddewis ei rheithor i John, mab Robert de Penres, a Johanna ei wraig. Ymhlith y tystion roedd Richard Turberville, John de la Beere, Robert de la Mare, Richard Scurlage a rhyw Richard Mansel.[[cite:cb07-cartae-penres]] Yn 1383 cafodd John de Penrees, ‘arglwydd Oxwich’, safle llain tŷ y tu mewn i feili’r castell yn Abertawe.[[cite:cb07-cartae-penres]]",
        "Daeth eu henw o Ben-rhys, y castell mawr ym mhen Bae Oxwich. Ysgrifennodd Clark ei fod ‘yn sefyll ym mhen draw Bae Oxwich, filltir o’r lan, a thua 150 troedfedd uwchlaw’r môr’, â chefnen hir Cefn Bryn y tu ôl iddo. O ran yr arwynebedd o fewn ei furiau, meddai, nid oedd ond Caerffili, Caerdydd a Choety yn fwy nag ef ymhlith cestyll Morgannwg.[[cite:cb07-clark-penrice]]",
        "## Dyfodiad y Manseliaid",
        "Disgynnai Manseliaid Gŵyr o Walter Mansel o Missenden. Priododd ei ŵyr Richard â Lucy Scurlage, aeres Castell Scurlage yng Ngŵyr. Priododd eu mab Hugh ag Isabel Penrice, ‘a thrwy hynny cael Castell Pen-rhys, un o dair allwedd Gŵyr, a dod yn bennaf dirfeddiannwr y fro’.[[cite:cb07-cartae-mansel]] Felly daeth Oxwich a Phen-rhys ynghyd yn nwylo’r Manseliaid, a gwnaeth y teulu Oxwich yn gartref. Ysgrifennodd Clark ‘ei bod yn ymddangos iddynt fyw yn Nhŷ neu Gastell Oxwich hyd y Diwygiad’.[[cite:cb07-cartae-mansel]]",
        "Roedd gan enw Scurlage ei hanes ei hun. Cofnododd Clark y dywedid bod y teulu’n disgyn o wladychwr a ddaliai’r faenor a elwid Castell Scurlage, ym mhlwyf Llanddewi yng Ngŵyr. Priododd Philip Scurlage â Margaret, aeres Syr Richard Stackpole, a’u merch Lucy oedd y briodferch a ddaeth â thiroedd Scurlage i’r Manseliaid.[[cite:cb07-cartae-mansel]] Mae Cadw’n crynhoi’r hyn a ddaeth o’r teulu: rhan o ‘ddosbarth bonedd pwerus yr oedd ei ffordd o fyw yn debyg i un yr hen arglwyddi ffiwdal’.[[cite:cb07-cadw-lb-oxwich]] Yn Oxwich byddent yn codi tŷ i gyfateb.",
        "## Syr Rice Mansel",
        "Adeiladydd y tŷ mawr cyntaf oedd Rice Mansel. Yn 1516 mae’n ymddangos mewn siarter Margam fel ‘Rice Mauncell, yswain, arglwydd Oxwich’, yn gosod tyddyn i Philip Cradock am 99 mlynedd. Dangosai ei sêl fechan law yn gafael mewn dagr. Y flwyddyn ganlynol gosododd gored ar ‘Oxmoche sonde’, tywod Bae Oxwich, am naw deg naw mlynedd am un geiniog ar bymtheg y flwyddyn, felly roedd pysgod y bae yn rhan o gyfoeth y tŷ.[[cite:cb07-cartae-leases]]",
        "Tyfodd ffawd Rice Mansel. Pan gaewyd yr abatai, prynodd diroedd abaty Sistersaidd mawr Margam, ac erbyn 1540 roedd ganddo’r rhan fwyaf ohonynt ac roedd wedi dechrau tŷ Tuduraidd crand yno.[[cite:g08-blb-margamabbey]] Ymhen amser symudodd y teulu i Fargam, gan godi tŷ o gerrig yr hen abaty.[[cite:cb07-cartae-mansel]] Ond yn Oxwich y dechreuodd ei godiad, ac yma y cododd mewn carreg gyntaf.",
        "Enwodd hanesydd Morgannwg, Rice Merrick, wrth ysgrifennu yn 1578, Syr Rice yn adeiladydd rhan gynharach y tŷ. Barnodd y Comisiwn Brenhinol mai rhes y de-ddwyrain oedd hon, a godwyd yn y 1520au neu’r 1530au.[[cite:cb07-cadw-lb-oxwich]] Hon oedd y fwyaf diymhongar o’r ddwy res fawr, ac mae’n gyfan o hyd heddiw.[[cite:cb07-cadw-visit-oxwich]]",
        "## Y porth",
        "Daw pob ymwelydd i mewn o hyd fel y daeth gwesteion Syr Rice, drwy ei borth ar ochr dde-orllewinol y cwrt. Mae bwa bach pedwar-canolbwynt o garreg Sutton yn agor rhwng dau biler crwn, ac uwch ei ben mae panel cerfiedig yn dangos arfau Mansel wedi’u chwarteru ag arfau Penrice a Scurlage, yr aeresau a ddaeth â’u tir i’r teulu, gyda llythrennau Rice Mansel. Dros y cyfan cyfyd bwa uchel â rhigol i ollwng taflegrau a rhodfa ar ei ben, fel petai i amddiffyn y porth.[[cite:cb07-cadw-lb-oxwich]] Mae Cadw’n galw’r rhain yn ‘addurniadau ffug-filwrol’, a wnaed i ddangos statws y teulu yn hytrach nag ar gyfer unrhyw warchae.[[cite:cb07-cadw-visit-oxwich]]",
        "I’r dde o’r porth saif tŵr hanner crwn â dwy ffenestr Duduraidd fach, ac mae’n debyg bod un arall yn sefyll unwaith ar y chwith i gyfateb iddo. Mae gan y rhes ddeheuol ffenestri Tuduraidd o bedwar a dau olau dan fowldiau cwfl, ac mae grisiau yn y tŵr crwn yn dringo i’r llawr uchaf. Y tu mewn roedd cegin, ystafell ganol ac ystafelloedd mewnol y tu hwnt, a gynhesid gan leoedd tân yn y muriau ochr.[[cite:cb07-cadw-lb-oxwich]] Mae tystiolaeth yn y muriau’n dangos bod y rhes hon unwaith yn uwch o lawr nag yw heddiw.[[cite:cb07-cadw-lb-oxwich]]",
        "## Rhes fawr Syr Edward Mansel",
        "Cododd mab Syr Rice, Syr Edward Mansel, ar raddfa lawer mwy crand. Yn 1578 ysgrifennodd Merrick fod y tŷ ‘lately re-edified or repaired by Sr. Ed: Mansell, kt.’ Rhoddodd y Comisiwn Brenhinol y rhes ogledd-ddwyreiniol gyfan i Edward, â’i neuadd fawr, ei horiel hir a’i thŵr dwyreiniol uchel, yn y 1560au neu’r 1570au, er bod rhai wedi darllen yr adeilad yn wahanol ers hynny.[[cite:cb07-cadw-lb-oxwich]] Mae gweithred Margam o 1 Ebrill 1579 yn ei enwi’n ‘Edward Maunsell of Oxenwych in the countee of Glamorgan knight’.[[cite:cb07-cartae-leases]]",
        "Y rhes ogledd-ddwyreiniol oedd y rhyfeddod. Arweiniai adeilad grisiau, dim ond ei sylfeini bellach, i fyny at y neuadd fawr, a godai drwy ddau lawr. Erys un o’i ffenestri, tair rhes o olau y naill uwchben y llall. Uwchben y neuadd rhedai’r oriel hir, ar hyd y rhes gyfan, ac mae pump o’i ffenestri’n sefyll ar ben y mur o hyd. Oddi tani roedd seleri cromennog a chegin gromennog wrth y grisiau.[[cite:cb07-cadw-lb-oxwich]] O’r oriel edrychai’r teulu a’u gwesteion allan dros y môr.[[cite:cb07-cadw-visit-oxwich]]",
        "Mae’r cwrt ei hun yn sgwâr, ac mae’r muriau o’i amgylch yn dal i ddangos y tyllau a adawyd gan sgaffaldiau’r adeiladwyr. Ar ei ochr ogledd-ddwyreiniol roedd gan y rhes fawr dri ymwthiad tebyg i dyrau. Yn ei phen gogledd-orllewinol mae deg ffenestr fach ar wahanol uchderau, gan mai goleuo landinau grisiau a wnaent, ac yn uchel mewn un mur mae lle tân â chypyrddau carreg bob ochr iddo, olion olaf ystafell gain i fyny’r grisiau.[[cite:cb07-cadw-lb-oxwich]]",
        "Yn y pen dwyreiniol codai tŵr o chwe llawr, wedi’i oleuo gan ffenestri Tuduraidd o un neu ddau olau. Ar ei wyneb de-ddwyreiniol, sy’n dal yr haul, mae mowldiau cwfl ar y ffenestri, a noda Cadw y bwriadwyd i’r wyneb hwn gael ei weld ar ei orau o Fae Oxwich.[[cite:cb07-cadw-lb-oxwich]] Disgrifiodd Lewis, yn 1849, yr un tŵr, chwe llawr o uchder, wedi’i oleuo ar dair ochr gan lawer o ffenestri ar wahanol lefelau.[[cite:cb07-lewis-oxwich]]",
        "## Y colomendy",
        "Ychydig i’r gogledd o’r rhes fawr saif cragen gron colomendy, o galchfaen lleol. Mae tua dwy ran o dair o’i fur yn sefyll o hyd, bron fetr o drwch, er bod ei do cromennog wedi mynd. Y tu mewn, mae un rhes ar ddeg o dyllau nythu’n rhedeg o amgylch y mur.[[cite:cb07-cadw-lb-dovecote]] Mae Cadw’n cyfrif tua 300 o nythod. Rhoddai’r adar gig ffres i’r tŷ drwy’r flwyddyn, ac roedd colomendy o’r maint hwn hefyd yn arwydd o statws.[[cite:cb07-cadw-visit-oxwich]]",
        "## Ffermdy ac adfail",
        "Gadawodd y Manseliaid Oxwich tua 1630. Aeth y rhes ogledd-ddwyreiniol fawr a’i thŵr yn adfail, a heddiw maent yn sefyll bron i’w huchder llawn ar ochr y cwrt, ond ar y tu allan dim ond hyd at gromennau’r seleri.[[cite:cb07-cadw-lb-oxwich]] Parhaodd rhes ddeheuol Syr Rice yn ffermdy am tua dau gan mlynedd, hyd 1954.[[cite:cb07-cadw-visit-oxwich]] Gwelodd Lewis ef yn 1849: y tŵr mawr, yr ystafelloedd crand yn gadarn ar y tu allan o hyd, a’r hen res ‘now occupied as a farmhouse’. Barnodd fod y tŷ ‘wedi’i fwriadu’n breswylfa yn hytrach nag yn gadarnle’.[[cite:cb07-lewis-oxwich]]",
        "## Castell Oxwich heddiw",
        "Mae Castell Oxwich bellach yng ngofal Cadw. Mae to ar y rhes ddeheuol, â grisiau modern ac ystafell i’r ceidwad, a gwnaed y gweddill yn ddiogel fel adfail.[[cite:cb07-cadw-lb-oxwich]] Yn rhyfeddol, mae’n eiddo i ddisgynyddion teulu Mansel o hyd. Mae’n agor i deithiau tywys ar ddyddiau penodol yn yr haf. Mae ymwelwyr yn croesi cwrt coblog, yn dringo un grisiau pren i ystafell wely a lloriau uchaf rhes Syr Rice, ac yn plygu eu pennau yn yr ystafelloedd isel, tywyll oddi tanodd, lle mae’r llygad yn araf gyfarwyddo â’r hanner golau.[[cite:cb07-cadw-visit-oxwich]]",
        "Mae’r bae islaw yn rhan o’r Gŵyr a ddaeth yn 1956 yr Ardal o Harddwch Naturiol Eithriadol gyntaf yn y Deyrnas Unedig, yn enwog am ei chlogwyni, ei thwyni a’i thraethau.[[cite:g08-herald-gower]] Mae ymweliad â’r castell yn uno dau hanes Gŵyr: y traeth lle gosodai pysgotwyr eu coredau ar dywod Oxwich, a’r tŷ lle gosododd y Manseliaid eu harfau uwchben y porth. O’r fan hon dringodd teulu o Ŵyr i Fargam, ac mae’r cerrig a godwyd ganddynt yn edrych allan dros y dŵr o hyd.[[cite:cb07-cartae-leases,cb07-cadw-lb-oxwich,g08-blb-margamabbey]]",
        "## Rhagor i’w ddarllen",
        "-> place-margam.html | Abaty Margam, lle symudodd y Manseliaid",
        "-> person-illtud.html | Illtud, sant eglwys Oxwich",
        "-> place-pennard-castle.html | Castell Pennard, ar draws y bae",
        "-> place-swansea-castle.html | Castell Abertawe",
        "-> town-port-eynon.html | Porth Einon",
        "-> town-swansea.html | Abertawe",
    ])


# =====================================================================================================================
LONG["candleston-castle"] = dict(
    en=[
        "Candleston Castle stands among the trees at the edge of Merthyr Mawr Warren, where great sand dunes roll down towards the mouth of the river Ogmore. It is not a great fortress but a fortified manor house: a tower, a hall and a curved wall with battlements, built in the fourteenth century by a family of knights called the Cantelupes and lived in until the early nineteenth.[[cite:f13c-heneb-candleston,cb07-cadw-lb-candleston]] Cadw calls it ‘an important example of a medieval fortified house’.[[cite:cb07-cadw-lb-candleston]] Around it lies the buried village that the sand swallowed.",
        "|| Stands | On flat ground above a small stream, on the edge of Merthyr Mawr Warren[[cite:cb07-cadw-sam-candleston]]",
        "|| Built | 14th century, by the de Cantelupe family[[cite:cb07-cadw-lb-candleston]]",
        "|| Hall remodelled | About 1500[[cite:f13c-heneb-candleston]]",
        "|| Old names | Cantelupeston, Cantleston, Trecantlo[[cite:cb07-cartae-cantilupe,cb07-lom-names]]",
        "|| Listed | Grade II*, and a scheduled monument[[cite:cb07-cadw-lb-candleston,cb07-cadw-sam-candleston]]",
        "## The Land by the Ogmore",
        "Merthyr Mawr lies on the right bank of the Ogmore near its mouth, about a mile and a half west-south-west of Bridgend. In 1849 Samuel Lewis described it as a small parish of 147 people (from the census of 1841), its southern part low, barren sand hills, the rest a high ridge with the village and church at its foot beside the river. Its church is dedicated to Saint Teilo.[[cite:cb07-lewis-merthyrmawr]]",
        "This was holy ground long before the Normans. The church of Saint Teilo, rebuilt in 1849–51, keeps a collection of carved stones and crosses of the eleventh and twelfth centuries, and an older stone carved with an inscription in Roman capitals of the fifth century. On Chapel Hill nearby, inside the bank of an Iron Age fort, stands the roofless chapel of Saint Roque, which shelters two more carved stones of the eleventh century.[[cite:cb07-heneb-merthyrmawr]] People were here earlier still: the fields round Candleston have given up scatters of tools and finds from before history.[[cite:f13c-heneb-candleston]]",
        "## Fitz Hamon’s Knights",
        "When Robert Fitz Hamon took Glamorgan, he shared the land among his knights. Lewis records that the manor of Merthyr Mawr, with the castle and lordship of Talyfan, was given to Sir Richard Syward.[[cite:cb07-lewis-merthyrmawr]] Many of the knights gave their own names to the land they took. G. T. Clark listed among them Barry, Bonville, Cantelupe, Fleming and Sully, and estates named after their owners, ‘such are Cantelupeston, Maes-Syward, Odinsfee, Sigginston, Samonston, Picketston’.[[cite:cb07-lom-names]]",
        "Cantelupeston is Candleston. The Cantelupes were among the very first of Fitz Hamon’s men. Clark found a William de Cantilupe witnessing a charter beside St Quintin, de Londres, de Sully and Fleming, ‘five of the earliest and most prominent of the followers of Fitz Hamon’, and called the Cantelupes and the St Quintins ‘cadets of great English families’.[[cite:cb07-cartae-cantilupe]]",
        "## The Cantelupes of Cantleston",
        "Clark traced the family at the mouth of the Ogmore. ‘Sir William Cantilupe of Cantleston or Trecantlo Castle, in Merthyr Mawr,’ he wrote, ‘is reputed ancestor of William, Elias, and William, three generations’ who married into the families of Dunstanville, Umfraville, Vaughan, Butler, de Londres and de Braose.[[cite:cb07-cartae-cantilupe]]",
        "A Robert de Cantelow witnessed a deed in Gower in 1304 and a charter of Margam Abbey in 1308. Clark thought he ‘was probably Cantelope of Cantelupeston or Cantleston, at the mouth of the Ogmore’. The old Welsh family trees went further, and made this branch the ancestors of the great Lords Cantilupe of Abergavenny, though Clark himself doubted that.[[cite:cb07-cartae-cantilupe]]",
        "## The Tower and the Hall",
        "The house the Cantelupes built in the fourteenth century had two parts. A long hall range ran across the east end of a walled enclosure, and a tower was added outside the enclosure on the south.[[cite:f13c-heneb-candleston]] The enclosure wall is many-sided, forming a rough letter D, and stands on the edge of a little valley on the west.[[cite:cb07-cadw-lb-candleston,cb07-cadw-sam-candleston]] It is up to 2.5 metres high, and at its northern end five of its battlements still stand.[[cite:cb07-cadw-sam-candleston]]",
        "The tower has two stages. Its ground floor is a vaulted cellar, entered from the hall range through a pointed doorway with chamfered edges. Beside it a stair climbs inside the thickness of the wall to the upper chamber, which had a garderobe in one corner. In its west wall a narrow doorway with a pointed head opens on to stone steps that once led up to the walk along the top of the enclosure wall.[[cite:cb07-cadw-lb-candleston]] Heneb notes a fireplace carried out on corbels on the outside of the wall, and the corbels that once held the parapet of the roof.[[cite:f13c-heneb-candleston]]",
        "The hall range has two storeys: a cellar below and the hall itself on the first floor. Its first doorway was at the north end of the west wall, and the jambs of its outer and inner arches still survive, with their mouldings and the springing of Tudor arches. Inside, a cross wall in the cellar holds a fireplace, and a Tudor-headed doorway beside it led up to the hall.[[cite:cb07-cadw-lb-candleston]] The walls of the house are about a metre thick and still stand 6 to 7 metres high in places.[[cite:cb07-cadw-sam-candleston]]",
        "## A Fireplace of Green Stone",
        "About 1500 the hall was partly remodelled, and the work left the finest thing at Candleston.[[cite:f13c-heneb-candleston]] In the south wall of the first-floor hall is a great chimneypiece in the Perpendicular style, carved from the local green sandstone.[[cite:f13c-heneb-candleston]] Cadw calls it ‘a fine Tudor-Gothic chimneypiece’. Its jambs are carried up as slender shafts, with trails of carved leaves running in the hollows, to hold a shelf that has now gone.[[cite:cb07-cadw-lb-candleston]] Five hundred years on, it still shows how comfortable and well made a gentry hall in the Vale could be.",
        "## The Heiress and the Herberts",
        "The Cantelupe line ended with an heiress. Clark wrote that Cantleston, Newton and Cornellau passed with Joan, the Cantelupe heiress, to the Horton family. Her granddaughter Janet, daughter of Jenkin Horton, was mother of the well-known Sir Matthew Cradock of New Place in Swansea.[[cite:cb07-cartae-cantilupe]]",
        "In the sixteenth and seventeenth centuries Candleston belonged to the Herbert family of Swansea and Neath. They added a wing to the hall, with a lean-to behind it, and a stable against the tower.[[cite:cb07-cadw-lb-candleston]] The house was still a home, though it now stood on the edge of a strange new landscape.",
        "## The Sands",
        "Candleston was once more than a single house. Heneb records that Merthyr Mawr Warren is the site of the deserted medieval village and manor of Candleston, most of which was abandoned by the early post-medieval period after the sand came in. Under the dunes lie buried fields and ploughed ridges, settlements near Candleston and at Pwll-y-defaid, the site of a medieval manor house called Coniger or Warren House, and even a stretch of medieval road that sometimes shows through the sand.[[cite:cb07-heneb-warren]]",
        "The Warren holds far older things too. Finds of every age have come out of the shifting sand, from the burials of prehistoric people to an Iron Age bloomery where iron was smelted. In later centuries the dunes were kept as a rabbit warren.[[cite:cb07-heneb-warren]] Much of it is now a scheduled monument and a national nature reserve.[[cite:cb07-heneb-warren]] Candleston’s hall and tower stand just where the woods meet the sand, the last part of the manor left standing above the dunes.",
        "## Sir John Nicholl",
        "The last people to live at Candleston came in the early nineteenth century. Sir John Nicholl, Dean of the Arches, bought Candleston with the Merthyr Mawr estate in 1804. He lived in the old castle while his new house at Merthyr Mawr was built, between 1806 and 1809. Brick dressings round some of the windows and doors mark his changes. When the new house was ready, Candleston was left empty.[[cite:cb07-cadw-lb-candleston,cb07-lewis-merthyrmawr]] The battlements on its wall and the stable belong to these early nineteenth-century years.[[cite:f13c-heneb-candleston]]",
        "Nicholl’s new house replaced the old hall of the Stradling family. It was designed by Henry Wood of Bristol, and between 1806 and 1838 Nicholl laid out the park round it.[[cite:cb07-heneb-merthyrmawr]] Centuries earlier John Leland had seen the Stradlings’ house: ‘Martyr Maur, a fair manor place of stone, stondith on this west ripe, a mile above Ogor mouth.’[[cite:cb07-lewis-merthyrmawr]] Beyond the estate wall the thatched cottages of Merthyr Mawr village still stand, a rare survival of the old Vale of Glamorgan.[[cite:cb07-heneb-merthyrmawr]]",
        "## Candleston Today",
        "Candleston stands in a landscape of three small valleys facing south beside the Warren, with old and irregular fields, ancient broadleaved woodland and Candleston Farm, part of the farming country of the Middle Ages and after.[[cite:f13c-heneb-candleston]] Cadw has scheduled an area 70 metres by 50 round the ruin, taking in the tower, the hall range, the courtyard and the stable block.[[cite:cb07-cadw-sam-candleston]]",
        "A short walk joins it to its neighbours. Across the river stands Ogmore Castle, the stronghold of the de Londres lords, and an old painting of 1867 from Merthyr Mawr House shows Ogmore framed between the trees.[[cite:cb07-heneb-merthyrmawr]] Candleston has fewer written records than the great castles of Glamorgan. But its tower, its green stone fireplace and the village sleeping under the sand keep the story of a family of knights who gave their name to this corner of the land by the Ogmore.[[cite:cb07-cadw-lb-candleston,cb07-heneb-warren,cb07-cartae-cantilupe]]",
        "## More to Read",
        "-> place-ogmore-castle.html | Ogmore Castle, across the river",
        "-> town-ogmore-by-sea.html | Ogmore-by-Sea",
        "-> place-ewenny-priory.html | Ewenny Priory",
        "-> person-teilo.html | Saint Teilo, saint of Merthyr Mawr church",
        "-> place-kenfig-castle.html | Kenfig Castle, along the coast",
        "-> town-bridgend.html | Bridgend",
        "-> town-st-donats.html | St Donats, home of the Stradlings",
    ],
    cy=[
        "Saif Castell Candleston ymhlith y coed ar ymyl Cwningar Merthyr Mawr, lle mae twyni tywod mawr yn rholio i lawr tua aber afon Ogwr. Nid caer fawr mohono ond maenordy caerog: tŵr, neuadd a mur crwm â bylchfuriau, a godwyd yn y bedwaredd ganrif ar ddeg gan deulu o farchogion o’r enw Cantelupe ac y bu pobl yn byw ynddo hyd ddechrau’r bedwaredd ganrif ar bymtheg.[[cite:f13c-heneb-candleston,cb07-cadw-lb-candleston]] Mae Cadw yn ei alw’n ‘enghraifft bwysig o dŷ caerog canoloesol’.[[cite:cb07-cadw-lb-candleston]] O’i amgylch gorwedd y pentref claddedig a lyncwyd gan y tywod.",
        "|| Saif | Ar dir gwastad uwchben nant fechan, ar ymyl Cwningar Merthyr Mawr[[cite:cb07-cadw-sam-candleston]]",
        "|| Codwyd | 14eg ganrif, gan deulu de Cantelupe[[cite:cb07-cadw-lb-candleston]]",
        "|| Ailwampiwyd y neuadd | Tua 1500[[cite:f13c-heneb-candleston]]",
        "|| Hen enwau | Cantelupeston, Cantleston, Trecantlo[[cite:cb07-cartae-cantilupe,cb07-lom-names]]",
        "|| Rhestredig | Gradd II*, ac yn heneb gofrestredig[[cite:cb07-cadw-lb-candleston,cb07-cadw-sam-candleston]]",
        "## Y tir wrth afon Ogwr",
        "Mae Merthyr Mawr ar lan dde Ogwr ger ei haber, tua milltir a hanner i’r gorllewin-de-orllewin o Ben-y-bont ar Ogwr. Yn 1849 disgrifiodd Samuel Lewis ef fel plwyf bach o 147 o bobl (yn ôl cyfrifiad 1841), ei ran ddeheuol yn dwyni tywod isel diffaith, a’r gweddill yn gefnen uchel â’r pentref a’r eglwys wrth ei throed ger yr afon. Cysegrwyd ei eglwys i Sant Teilo.[[cite:cb07-lewis-merthyrmawr]]",
        "Roedd hwn yn dir sanctaidd ymhell cyn y Normaniaid. Mae eglwys Sant Teilo, a ailgodwyd yn 1849–51, yn cadw casgliad o gerrig a chroesau cerfiedig o’r unfed ganrif ar ddeg a’r ddeuddegfed, a charreg hŷn ag arysgrif mewn priflythrennau Rhufeinig o’r bumed ganrif. Ar Fryn y Capel gerllaw, y tu mewn i glawdd bryngaer o Oes yr Haearn, saif capel San Roque, heb do, sy’n cysgodi dwy garreg gerfiedig arall o’r unfed ganrif ar ddeg.[[cite:cb07-heneb-merthyrmawr]] Bu pobl yma’n gynharach fyth: mae’r caeau o amgylch Candleston wedi rhoi gwasgariadau o offer a darganfyddiadau o’r cyfnod cyn hanes.[[cite:f13c-heneb-candleston]]",
        "## Marchogion Fitz Hamon",
        "Pan gymerodd Robert Fitz Hamon Forgannwg, rhannodd y tir ymhlith ei farchogion. Cofnoda Lewis i faenor Merthyr Mawr, gyda chastell ac arglwyddiaeth Talyfan, gael ei rhoi i Syr Richard Syward.[[cite:cb07-lewis-merthyrmawr]] Rhoddodd llawer o’r marchogion eu henwau eu hunain i’r tir a gymerasant. Rhestrodd G. T. Clark yn eu plith Barry, Bonville, Cantelupe, Fleming a Sully, ac ystadau a enwyd ar ôl eu perchnogion, ‘megis Cantelupeston, Maes-Syward, Odinsfee, Sigginston, Samonston, Picketston’.[[cite:cb07-lom-names]]",
        "Cantelupeston yw Candleston. Roedd teulu Cantelupe ymhlith dynion cyntaf un Fitz Hamon. Cafodd Clark William de Cantilupe yn tystio i siarter ochr yn ochr â St Quintin, de Londres, de Sully a Fleming, ‘pump o ddilynwyr cynharaf a mwyaf blaenllaw Fitz Hamon’, a galwodd deuluoedd Cantelupe a St Quintin yn ‘feibion iau teuluoedd Seisnig mawr’.[[cite:cb07-cartae-cantilupe]]",
        "## Teulu Cantelupe o Cantleston",
        "Olrheiniodd Clark y teulu wrth aber Ogwr. ‘Dywedir mai Syr William Cantilupe o Cantleston neu Gastell Trecantlo, ym Merthyr Mawr,’ ysgrifennodd, ‘yw cyndad William, Elias a William, tair cenhedlaeth’ a briododd i deuluoedd Dunstanville, Umfraville, Vaughan, Butler, de Londres a de Braose.[[cite:cb07-cartae-cantilupe]]",
        "Tystiodd rhyw Robert de Cantelow i weithred yng Ngŵyr yn 1304 ac i siarter Abaty Margam yn 1308. Credai Clark ei fod ‘yn ôl pob tebyg yn Cantelope o Cantelupeston neu Cantleston, wrth aber Ogwr’. Aeth yr hen achau Cymreig ymhellach, a gwneud y gangen hon yn gyndeidiau Arglwyddi Cantilupe mawr y Fenni, er bod Clark ei hun yn amau hynny.[[cite:cb07-cartae-cantilupe]]",
        "## Y tŵr a’r neuadd",
        "Roedd dwy ran i’r tŷ a gododd teulu Cantelupe yn y bedwaredd ganrif ar ddeg. Rhedai rhes neuadd hir ar draws pen dwyreiniol lloc caerog, ac ychwanegwyd tŵr y tu allan i’r lloc ar y de.[[cite:f13c-heneb-candleston]] Mae mur y lloc yn amlochrog, ar ffurf llythyren D fras, ac mae’n sefyll ar ymyl cwm bach ar y gorllewin.[[cite:cb07-cadw-lb-candleston,cb07-cadw-sam-candleston]] Mae hyd at 2.5 metr o uchder, ac yn ei ben gogleddol mae pump o’i fylchfuriau’n sefyll o hyd.[[cite:cb07-cadw-sam-candleston]]",
        "Mae dau gam i’r tŵr. Seler gromennog yw ei lawr isaf, y ceir mynediad iddi o res y neuadd drwy ddrws pigfain ag ymylon siamffrog. Wrth ei ymyl mae grisiau’n dringo o fewn trwch y mur i’r siambr uchaf, a oedd â geudy yn un gornel. Yn ei fur gorllewinol mae drws cul â phen pigfain yn agor ar risiau carreg a arweiniai unwaith i’r rhodfa ar ben mur y lloc.[[cite:cb07-cadw-lb-candleston]] Noda Heneb le tân ar gorbelau ar y tu allan i’r mur, a’r corbelau a ddaliai barapet y to unwaith.[[cite:f13c-heneb-candleston]]",
        "Mae gan res y neuadd ddau lawr: seler islaw a’r neuadd ei hun ar y llawr cyntaf. Roedd ei drws cyntaf ym mhen gogleddol y mur gorllewinol, ac mae ystlysbyst ei fwâu allanol a mewnol yn aros, â’u mowldiau a tharddiad bwâu Tuduraidd. Y tu mewn, mae mur croes yn y seler yn dal lle tân, ac arweiniai drws â phen Tuduraidd wrth ei ymyl i fyny at y neuadd.[[cite:cb07-cadw-lb-candleston]] Mae muriau’r tŷ tua metr o drwch ac yn sefyll 6 i 7 metr o uchder mewn mannau o hyd.[[cite:cb07-cadw-sam-candleston]]",
        "## Lle tân o garreg werdd",
        "Tua 1500 ailwampiwyd y neuadd yn rhannol, a gadawodd y gwaith y peth gorau yn Candleston.[[cite:f13c-heneb-candleston]] Ym mur deheuol y neuadd ar y llawr cyntaf mae simnai fawr yn yr arddull Berpendicwlar, wedi’i cherfio o dywodfaen gwyrdd lleol.[[cite:f13c-heneb-candleston]] Mae Cadw yn ei galw’n ‘simnai Duduraidd-Gothig wych’. Mae ei hystlysbyst yn codi’n siafftiau main, â dail cerfiedig yn rhedeg yn y pantiau, i ddal silff sydd wedi mynd bellach.[[cite:cb07-cadw-lb-candleston]] Bum can mlynedd yn ddiweddarach, mae’n dangos o hyd mor gyfforddus a chain y gallai neuadd bonedd ym Mro Morgannwg fod.",
        "## Yr aeres a’r Herbertiaid",
        "Daeth llinach Cantelupe i ben ag aeres. Ysgrifennodd Clark i Cantleston, Drenewydd a Chornellau fynd gyda Joan, aeres Cantelupe, i deulu Horton. Ei hwyres Janet, merch Jenkin Horton, oedd mam yr enwog Syr Mathew Cradock o New Place yn Abertawe.[[cite:cb07-cartae-cantilupe]]",
        "Yn yr unfed ganrif ar bymtheg a’r ail ganrif ar bymtheg roedd Candleston yn eiddo i deulu Herbert o Abertawe a Chastell-nedd. Ychwanegasant adain at y neuadd, â thwlc y tu ôl iddi, a stabl yn erbyn y tŵr.[[cite:cb07-cadw-lb-candleston]] Cartref oedd y tŷ o hyd, er ei fod bellach yn sefyll ar ymyl tirwedd newydd ryfedd.",
        "## Y tywod",
        "Roedd Candleston unwaith yn fwy nag un tŷ. Cofnoda Heneb mai Cwningar Merthyr Mawr yw safle pentref a maenor ganoloesol Candleston a adawyd, y rhan fwyaf ohono wedi’i adael erbyn dechrau’r cyfnod ôl-ganoloesol ar ôl i’r tywod ddod i mewn. Dan y twyni gorwedd caeau a chefnau âr wedi’u claddu, aneddiadau ger Candleston ac ym Mhwll-y-defaid, safle maenordy canoloesol o’r enw Coniger neu Warren House, a hyd yn oed darn o ffordd ganoloesol sydd weithiau’n dangos drwy’r tywod.[[cite:cb07-heneb-warren]]",
        "Mae’r Gwningar yn dal pethau llawer hŷn hefyd. Daeth darganfyddiadau o bob oes allan o’r tywod symudol, o gladdedigaethau pobl gynhanesyddol i ffwrnais o Oes yr Haearn lle toddid haearn. Mewn canrifoedd diweddarach cedwid y twyni’n gwningar.[[cite:cb07-heneb-warren]] Mae llawer ohoni bellach yn heneb gofrestredig ac yn warchodfa natur genedlaethol.[[cite:cb07-heneb-warren]] Saif neuadd a thŵr Candleston yn union lle mae’r coed yn cwrdd â’r tywod, y rhan olaf o’r faenor sy’n dal i sefyll uwchben y twyni.",
        "## Syr John Nicholl",
        "Daeth y bobl olaf i fyw yn Candleston ar ddechrau’r bedwaredd ganrif ar bymtheg. Prynodd Syr John Nicholl, Deon y Bwâu, Candleston gydag ystad Merthyr Mawr yn 1804. Bu’n byw yn yr hen gastell tra codid ei dŷ newydd ym Merthyr Mawr, rhwng 1806 a 1809. Mae addurniadau brics o amgylch rhai o’r ffenestri a’r drysau yn dangos ei newidiadau. Pan oedd y tŷ newydd yn barod, gadawyd Candleston yn wag.[[cite:cb07-cadw-lb-candleston,cb07-lewis-merthyrmawr]] Mae’r bylchfuriau ar ei fur a’r stabl yn perthyn i’r blynyddoedd hyn ar ddechrau’r bedwaredd ganrif ar bymtheg.[[cite:f13c-heneb-candleston]]",
        "Cymerodd tŷ newydd Nicholl le hen neuadd teulu Stradling. Fe’i cynlluniwyd gan Henry Wood o Fryste, a rhwng 1806 a 1838 gosododd Nicholl y parc o’i amgylch.[[cite:cb07-heneb-merthyrmawr]] Ganrifoedd ynghynt roedd John Leland wedi gweld tŷ’r Stradlingiaid: ‘Martyr Maur, a fair manor place of stone, stondith on this west ripe, a mile above Ogor mouth.’[[cite:cb07-lewis-merthyrmawr]] Y tu hwnt i fur yr ystad mae bythynnod to gwellt pentref Merthyr Mawr yn sefyll o hyd, goroesiad prin o hen Fro Morgannwg.[[cite:cb07-heneb-merthyrmawr]]",
        "## Candleston heddiw",
        "Saif Candleston mewn tirwedd o dri chwm bach yn wynebu’r de wrth ymyl y Gwningar, â chaeau hen ac afreolaidd, coetir llydanddail hynafol a Fferm Candleston, rhan o wlad amaeth yr Oesoedd Canol a’r cyfnod wedyn.[[cite:f13c-heneb-candleston]] Mae Cadw wedi cofrestru ardal 70 metr wrth 50 o amgylch yr adfail, gan gynnwys y tŵr, rhes y neuadd, y cwrt a’r stablau.[[cite:cb07-cadw-sam-candleston]]",
        "Mae taith gerdded fer yn ei gysylltu â’i gymdogion. Ar draws yr afon saif Castell Ogwr, cadarnle arglwyddi de Londres, ac mae hen baentiad o 1867 o Dŷ Merthyr Mawr yn dangos Ogwr rhwng y coed.[[cite:cb07-heneb-merthyrmawr]] Mae gan Candleston lai o gofnodion ysgrifenedig na chestyll mawr Morgannwg. Ond mae ei dŵr, ei le tân o garreg werdd a’r pentref sy’n cysgu dan y tywod yn cadw hanes teulu o farchogion a roddodd eu henw i’r gornel hon o’r tir wrth afon Ogwr.[[cite:cb07-cadw-lb-candleston,cb07-heneb-warren,cb07-cartae-cantilupe]]",
        "## Rhagor i’w ddarllen",
        "-> place-ogmore-castle.html | Castell Ogwr, ar draws yr afon",
        "-> town-ogmore-by-sea.html | Aberogwr",
        "-> place-ewenny-priory.html | Priordy Ewenni",
        "-> person-teilo.html | Teilo Sant, sant eglwys Merthyr Mawr",
        "-> place-kenfig-castle.html | Castell Cynffig, ymhellach ar hyd yr arfordir",
        "-> town-bridgend.html | Pen-y-bont ar Ogwr",
        "-> town-st-donats.html | Sain Dunwyd, cartref y Stradlingiaid",
    ])


PLACES = [
    ("caldicot-castle", "Caldicot Castle", "Castell Cil-y-coed", "medieval", 51.5931, -2.7423, "1100s; 1221–1389", "castle", "",
     "The de Bohun castle beside the Nedern near the Severn: a round keep on its mound, Thomas of Woodstock’s great gatehouse, and a Victorian home made in the ruins.",
     "Castell teulu de Bohun wrth y Nedern ger Hafren: gorthwr crwn ar ei dwmpath, porthdy mawr Thomas o Woodstock, a chartref Fictoraidd a wnaed yn yr adfeilion."),
    ("candleston-castle", "Candleston Castle", "Castell Candleston", "medieval", 51.4829, -3.6268, "1300s; c. 1500", "castle", "",
     "The fortified manor house of the Cantelupes at the edge of Merthyr Mawr Warren, with its tower, its curved battlemented wall and a hall fireplace of green stone.",
     "Maenordy caerog teulu Cantelupe ar ymyl Cwningar Merthyr Mawr, â’i dŵr, ei fur crwm bylchog a lle tân o garreg werdd yn y neuadd."),
    ("oxwich-castle", "Oxwich Castle", "Castell Oxwich", "medieval", 51.5555, -4.1683, "1520s–1570s", "castle", "",
     "The Tudor house of Sir Rice and Sir Edward Mansel above Oxwich Bay in Gower, a manor dressed as a castle, with a great dovecote of 300 nests.",
     "Tŷ Tuduraidd Syr Rice a Syr Edward Mansel uwchben Bae Oxwich yng Ngŵyr, maenordy ar wedd castell, â cholomendy mawr o 300 o nythod."),
    ("oystermouth-castle", "Oystermouth Castle", "Castell Ystum Llwynarth", "medieval", 51.5771, -4.0026, "c. 1107", "castle", "",
     "One of the keys of Gower, above Swansea Bay at Mumbles: taken by Rhys Ieuanc in 1215, host to Edward I in 1284, with Alina’s chapel high over the bay.",
     "Un o allweddi Gŵyr, uwchben Bae Abertawe yn y Mwmbwls: cipiwyd gan Rys Ieuanc yn 1215, croesawodd Edward I yn 1284, â chapel Alina yn uchel uwchben y bae."),
]

PHOTOS = {
    # Caldicot and Candleston: files not yet in photo_files.json; the lead fetches them.
    "caldicot-castle": ("Caldicot Castle, Wales.jpg", "Caldicot Castle, its towers and curtain wall", "Castell Cil-y-coed, ei dyrau a’i lenfur",
                        "Nick (Flickr), CC BY 2.0"),
    "candleston-castle": ("Candelston Castle 2009.JPG", "The ruined tower and hall of Candleston Castle", "Tŵr a neuadd adfeiliedig Castell Candleston",
                          "Thruxton, CC BY 3.0"),
    "oxwich-castle": ("Oxwich_castle_entrance_(1294837).jpg", "The gateway of Oxwich Castle, with the arms of Sir Rice Mansel",
                      "Porth Castell Oxwich, ag arfau Syr Rice Mansel", "Percy Benzie Abery, CC0"),
    "oystermouth-castle": ("Oystermouth_Castle_-_geograph.org.uk_-_292767.jpg", "Oystermouth Castle on its hill above Mumbles",
                           "Castell Ystum Llwynarth ar ei fryn uwchben y Mwmbwls", "Jennifer Luther Thomas, CC BY-SA 2.0"),
}
