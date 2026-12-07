"""Five-minute top-ups, batch b19a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LBS = ("Baring-Gould and Fisher", "Baring-Gould a Fisher")
_LBS_BY = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, 4 vols (London, 1907–13)",
           "S. Baring-Gould a J. Fisher, The Lives of the British Saints, 4 cyfrol (Llundain, 1907–13)")
_LLOYD = ("Lloyd", "Lloyd")
_LLOYD_BY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (London, 1911)",
             "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Llundain, 1911)")
_CADW = ("Cadw", "Cadw")
_CADW_BY = ("Cadw, Full Report for Listed Buildings", "Cadw, adroddiad llawn ar adeiladau rhestredig")

_c("f19a-geoffrey-dyfnwal", ("Geoffrey of Monmouth", "Sieffre o Fynwy"),
   "Histories of the Kings of Britain, book II, chapters 16–17, and book III, chapters 1 and 5",
   ("Geoffrey of Monmouth, translated by Sebastian Evans (Everyman edition)",
    "Sieffre o Fynwy, cyfieithiad Sebastian Evans (argraffiad Everyman)"),
   ("Before Dunwallo Molmutius the people were long afflicted by civil war and the kingdom was governed by five kings who "
    "harried one another; Dunwallo, son of Cloten, king of Cornwall, defeated and slew Ymner, king of Loegria, met Rudauc, "
    "king of Kambria, and Stater, king of Albany, with thirty thousand men, and having subdued the island ‘restored the "
    "realm unto the former estate thereof’; after his death his sons Belinus and Brennius fought until their friends made "
    "peace, Belinus to hold the crown with Loegria, Kambria and Cornwall, Brennius Northumbria from the Humber to Caithness; "
    "Belinus confirmed his father’s laws and gave the cities and highways the same peace Dunwallo had set; because none knew "
    "the bounds of the highways he called together all the workmen of the island and had a road of stone and mortar built "
    "from the Cornish sea to Caithness, a second from Menevia on the sea of Demetia to Hamo’s port, and two more slantwise; "
    "whoever would know all his ordinances should read the Molmutine laws.",
    "Cyn Dyfnwal Moelmud bu’r bobl dan ryfel cartref hir a phum brenin yn llywodraethu’r deyrnas ac yn anrheithio’i gilydd; "
    "trechodd a lladdodd Dyfnwal, mab Cloten brenin Cernyw, Ymner brenin Lloegr, cyfarfu â Rhuddog brenin Cambria a "
    "Stater brenin yr Alban â deng mil ar hugain o wŷr, ac wedi darostwng yr ynys adferodd y deyrnas i’w hen gyflwr; wedi "
    "ei farw ymladdodd ei feibion Beli a Brân nes i’w cyfeillion wneud heddwch, Beli i ddal y goron gyda Lloegr, Cambria a "
    "Chernyw, Brân Northumbria o’r Humber hyd Gaithness; cadarnhaodd Beli gyfreithiau ei dad a rhoi i’r dinasoedd a’r "
    "priffyrdd yr un heddwch; am na wyddai neb derfynau’r priffyrdd galwodd holl weithwyr yr ynys ac adeiladu ffordd o "
    "garreg a morter o fôr Cernyw hyd Gaithness, ail o Fynyw ar fôr Dyfed hyd borthladd Hamo, a dwy arall ar osgo; pwy "
    "bynnag a fynnai wybod ei holl ordinhadau, darllened y cyfreithiau Molmutaidd."),
   "https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt")

_c("f19a-owen-dyfnwal", ("Ancient Laws of Wales", "Ancient Laws of Wales"),
   "Ancient Laws and Institutes of Wales, the Venedotian Code, book II, chapter XVII: the measure of lands",
   ("Aneurin Owen (ed.), Ancient Laws and Institutes of Wales (London, 1841)",
    "Aneurin Owen (gol.), Ancient Laws and Institutes of Wales (Llundain, 1841)"),
   ("Before the crown of London was seized by the Saxons, Dyvnwal Moel Mud, son of Clydno, was king over this island, son "
    "of the earl of Cernyw by a daughter of the king of Lloegr; when the male line failed he obtained the kingdom by the "
    "distaff, as the king’s grandson; ‘a very honourable and wise man’, who first made good laws; Howel the Good kept his "
    "measurements of the lands; he measured the island to know its tribute, the number of its miles and its journeys in "
    "days, by the barleycorn: three barleycorns the inch, three inches the palm, three palms the foot, three feet the pace, "
    "three paces the leap, three leaps a land (in modern Welsh a ridge), a thousand lands a mile, a measure still used; "
    "from the barleycorn came the legal erw; four erws in the tyddyn, four tyddyns in the randir, four randirs in the "
    "gavael, four gavaels in the trev, four trevs in the maenol, and twelve maenols and two trevs in the cymwd, the two "
    "trevs for the king, one his maerdref land and the other his waste and summer pasture.",
    "Cyn i goron Llundain gael ei chipio gan y Saeson, Dyfnwal Moelmud fab Clydno oedd brenin yr ynys hon, mab iarll "
    "Cernyw o ferch i frenin Lloegr; pan ddarfu’r llinach wrywaidd cafodd y deyrnas o’r cogail, yn ŵyr i’r brenin; gŵr "
    "anrhydeddus a doeth iawn, a wnaeth gyfreithiau da gyntaf; cadwodd Hywel Dda ei fesurau ar y tir; mesurodd yr ynys i "
    "wybod ei theyrnged, nifer ei milltiroedd a’i thaith mewn dyddiau, wrth y gronyn haidd: tri gronyn haidd y fodfedd, "
    "tair modfedd y llet palf, tri llet palf y droedfedd, tair troedfedd y cam, tri cham y naid, tair naid y tir (cefn mewn "
    "Cymraeg newydd), mil o diroedd y filltir, mesur a arferid o hyd; o’r gronyn haidd daeth yr erw gyfreithiol; pedair "
    "erw yn y tyddyn, pedwar tyddyn yn y rhandir, pedwar rhandir yn y gafael, pedwar gafael yn y dref, pedair tref yn y "
    "faenol, a deuddeg maenol a dwy dref yn y cwmwd, y ddwy dref i’r brenin, un yn dir maerdref iddo a’r llall yn ddiffaith "
    "a hafod iddo."),
   "https://archive.org/details/bub_gb_4_qi_6p1ZucC")

_c("f19a-lbs-non", _LBS, "The Lives of the British Saints, vol. IV, pp. 22–25: S. Non, Widow", _LBS_BY,
   ("Non, sometimes styled Bendigaid, daughter of Cynyr of Caer Gawch, who was also father of Gwen, Banhadlen and "
    "Gwestlan, bishop of Old Menevia; the Breton mystery Buhez Santez Nonn was acted for many years on her festival at "
    "Dirinon, and a manuscript of about 1400 found there was published at Paris in 1837; it has three parts, her life, the "
    "miracles at her tomb and the life and death of David, taken from Rhygyfarch with additions from Geoffrey; a tradition "
    "at Llannon, Cardiganshire, that David was born there and walked daily to school at Hen Fynyw, about five miles; her "
    "sister Gwen was wife of Selyf of Cornwall, ‘between the Tamar and the Lynher’, which apparently drew Non to Cornwall; "
    "at Altarnon her holy well supplied a tank into which the insane were plunged, now drained and filled in; Bradstone in "
    "Devon, a chapel and well at Grampound and a well at Portscatho; at Dirinon the rock where she knelt kept the print of "
    "her knees, and in Brittany she was held in greater veneration than her son; Breton places Lennon, Lannon and Crec’h "
    "Nonn; Fenton was dipped in her well near St Davids as a child, offerings ‘even of a farthing or a pin’ were made and "
    "‘the bottom of the well shone with votive brass’, its water ‘of wondrous efficacy in complaints of the eye’; Browne "
    "Willis (1717): old people still offered pins and pebbles there; the Sayings of the Wise give her words ‘Nid ynfyd ond "
    "ymryson’; Dafydd ap Gwilym and other medieval poets praise her beauty, and Lewys Glyn Cothi notes her miracles.",
    "Non, a elwir weithiau’n Fendigaid, merch Cynyr o Gaer Gawch, a oedd hefyd yn dad i Wen, Banhadlen a Gwestlan, esgob "
    "Hen Fynyw; chwaraeid y ddrama firagl Lydaweg Buhez Santez Nonn am flynyddoedd ar ei gŵyl yn Dirinon, a chyhoeddwyd "
    "llawysgrif ohoni o tua 1400 ym Mharis yn 1837; mae iddi dair rhan, ei bywyd, y gwyrthiau wrth ei bedd a bywyd a marw "
    "Dewi, o Rygyfarch gydag ychwanegiadau o Sieffre; traddodiad yn Llan-non, Ceredigion, i Ddewi gael ei eni yno a cherdded "
    "bob dydd i’r ysgol i Henfynyw, tua phum milltir; ei chwaer Gwen oedd gwraig Selyf o Gernyw, ac felly, mae’n debyg, y "
    "daeth Non i Gernyw; yn Altarnun llenwai ei ffynnon danc y trochid y gwallgof ynddo, a ddraeniwyd ers tro; Bradstone yn "
    "Nyfnaint, capel a ffynnon yn Grampound a ffynnon yn Portscatho; yn Dirinon dangosir y graig lle penliniai, a gadwodd ôl "
    "ei gliniau, ac yn Llydaw fe’i parchwyd yn fwy na’i mab; lleoedd Llydewig Lennon, Lannon a Crec’h Nonn; trochwyd Fenton "
    "yn ei ffynnon ger Tyddewi yn blentyn, a rhoid offrwm, hyd yn oed ffyrling neu bin, nes bod gwaelod y ffynnon yn "
    "disgleirio gan bres; Browne Willis (1717): hen bobl yn dal i offrymu pinnau a cherrig mân yno; mae Dywediadau’r Doethion "
    "yn rhoi ei geiriau ‘Nid ynfyd ond ymryson’; canodd Dafydd ap Gwilym a beirdd eraill yr Oesoedd Canol am ei harddwch, a "
    "sonia Lewys Glyn Cothi am ei gwyrthiau."),
   "https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

_c("f19a-lbs-ufelwy", _LBS, "The Lives of the British Saints, vol. IV, pp. 306–311: S. Ufelwy, Bishop, Confessor", _LBS_BY,
   ("The Life of Oudoceus records that the Saxons broke into Ewyas and occupied it, and it is reasonable to suppose they tried "
    "at the same time to gain Erging but failed for the moment, a little after 580; Bolgros is Belley-Moor in Madley; Lann "
    "Guorboe ‘in campo Malochu’ is Mawfield, the same as Inis Ebrdil, the tract between the Dore valley and the Wye from "
    "Moccas to about Hereford and the Worm; the parish church of S. Eval stands in what appears to have been a prehistoric "
    "circle of upright stones, all but one thrown down and used as foundation for the chancel, the churchyard still "
    "circular; a chapel called Laneff (Lan-effal) at the farm of Raws was probably the original oratory; Bishop Bronescombe "
    "(1260) and Bishop Quivil (1280) name the church after him; at Withiel he was displaced by S. Clement, whose day, 23 "
    "November, was probably chosen to change the patronal feast as little as possible; his little abbatial see was "
    "confined to Ewyas and Erging; the leaders of the British Church were abbots who were only occasionally bishops; he "
    "was probably commemorated at Llandaff, Bolgros, Lan Guorboe, Llancillo and other foundations, until the inclusion of "
    "his district in the diocese of Hereford tended to displace him; he is not in the Welsh calendars; feast at S. Eval 20 "
    "November.",
    "Mae Buchedd Euddogwy yn adrodd i’r Saeson dorri i mewn i Ewias a’i meddiannu, ac mae’n rhesymol tybio iddynt geisio "
    "ennill Erging yr un pryd ond methu am y tro, ychydig wedi 580; Bolgros yw Belley-Moor ym Madley; Lann Guorboe ‘in campo "
    "Malochu’ yw Mawfield, yr un ag Inis Ebrdil, y llain rhwng dyffryn Dore a Gwy o Moccas hyd tua Henffordd a’r Worm; saif "
    "eglwys St Eval yng nghanol yr hyn a ymddengys yn gylch cynhanesyddol o feini hirion, pob un ond un wedi’u bwrw i lawr "
    "a’u defnyddio’n sylfaen i’r gangell, a’r fynwent yn grwn o hyd; capel o’r enw Laneff (Lan-effal) ar fferm Raws oedd ei "
    "gell gyntaf, mae’n debyg; enwir yr eglwys ar ei ôl gan yr Esgob Bronescombe (1260) a’r Esgob Quivil (1280); yn Withiel "
    "rhoes ei le i Clement Sant, a dewiswyd ei ddydd ef, 23 Tachwedd, i newid gŵyl y plwyf cyn lleied ag oedd modd; "
    "cyfyngid ei esgobaeth abadol fechan i Ewias ac Erging; abadau, a oedd yn esgobion weithiau’n unig, oedd arweinwyr "
    "Eglwys y Brythoniaid; fe’i coffeid, mae’n debyg, yn Llandaf, Bolgros, Lann Guorboe, Llancillo a’i sefydliadau eraill, "
    "nes i ddwyn ei ardal i esgobaeth Henffordd ei ddisodli; nid yw yn y calendrau Cymreig; ei ŵyl yn St Eval yw 20 "
    "Tachwedd."),
   "https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt")

_c("f19a-gov-sphi", ("Welsh Government", "Llywodraeth Cymru"), "St David Awards: Siân Phillips CBE, Culture award 2015 winner",
   ("GOV.WALES, the St David Awards", "LLYW.CYMRU, Gwobrau Dewi Sant"),
   ("Siân Phillips of Gwaun-Cae-Gurwen graduated from Cardiff in 1955, having worked as a BBC newsreader and announcer "
    "while studying; RADA and the Bancroft Gold Medal; Becket (1964), Murphy’s War (1971), Mrs Ogmore-Pritchard in Under "
    "Milk Wood (1971), Emmeline Pankhurst in Shoulder to Shoulder, Mother Mohiam in Dune (1984) and ‘Mam’ in House of "
    "America (1997); the BAFTA for Livia in I, Claudius; a household name on Call My Bluff; nominated for Olivier and Tony "
    "Awards; CBE 2000; at 81 still working, with a recent collaboration with Rufus Wainwright and, in March 2015, Playing "
    "for Time at Sheffield’s Crucible Theatre; winner of the Culture award, 2015.",
    "Graddiodd Siân Phillips o Waun-cae-Gurwen o Gaerdydd yn 1955, wedi gweithio’n ddarllenydd newyddion a chyhoeddwr i’r "
    "BBC tra oedd yn astudio; RADA a Medal Aur Bancroft; Becket (1964), Murphy’s War (1971), Mrs Ogmore-Pritchard yn Under "
    "Milk Wood (1971), Emmeline Pankhurst yn Shoulder to Shoulder, y Fam Mohiam yn Dune (1984) a ‘Mam’ yn House of America "
    "(1997); y BAFTA am Livia yn I, Claudius; enw cyfarwydd ar Call My Bluff; enwebwyd am wobrau Olivier a Tony; CBE 2000; "
    "yn 81 yn dal i weithio, gyda Rufus Wainwright yn ddiweddar ac, ym Mawrth 2015, Playing for Time yn theatr y Crucible, "
    "Sheffield; enillydd gwobr Diwylliant, 2015."),
   "https://www.gov.wales/st-david-awards/si%C3%A2n-phillips")

_c("f19a-swansea-sphi", ("Swansea University", "Prifysgol Abertawe"), "Dame Siân Phillips DBE CBE (Honorary Fellows)",
   ("Swansea University, Honorary Awards", "Prifysgol Abertawe, Dyfarniadau Er Anrhydedd"),
   ("Hon DLitt of the University of Wales and Hon Fellow of three colleges; born in Gwaun-Cae-Gurwen; graduated from the "
    "University of Wales in English and Philosophy; RADA and the Bancroft Gold Medal; hundreds of plays, television "
    "programmes and films, notably for the National Theatre, the RSC, National Theatre of Wales and Frantic Assembly; awards "
    "and nominations include BAFTA, Olivier, National Television Award, Tony and Drama Desk, Lifetime Achievement awards for "
    "radio drama, and she is the only person to have a BAFTA Wales award in her name; recently The Chalk Garden with Edward "
    "Fox at the Theatre Royal Windsor, Beckett’s Rockaby and Footfalls at the Jermyn Street Theatre, and the Royal National "
    "Theatre’s Under Milk Wood with Michael Sheen; the documentary Dame Sian at 90 by Rondo Films, in Welsh and English; "
    "Gustave and George at the Jermyn Street Theatre, a tour with Alex Jennings in It’s All Greek!, and Separate Tables at the "
    "Theatre Royal Bath; her two volumes of autobiography reissued in one in 2022; patron of RAFT, Ambassador of Hospice UK, "
    "Vice-president of the London Welsh Centre and a Member of the Gorsedd of Bards.",
    "DLitt er anrhydedd Prifysgol Cymru a Chymrawd er anrhydedd tri choleg; ganed yng Ngwaun-cae-Gurwen; graddiodd o "
    "Brifysgol Cymru mewn Saesneg ac Athroniaeth; RADA a Medal Aur Bancroft; cannoedd o ddramâu, rhaglenni teledu a "
    "ffilmiau, yn arbennig i’r National Theatre, yr RSC, National Theatre Wales a Frantic Assembly; ymhlith ei gwobrau a’i "
    "henwebiadau mae BAFTA, Olivier, National Television Award, Tony a Drama Desk, gwobrau cyflawniad oes am ddrama radio, a "
    "hi yw’r unig un y mae gwobr BAFTA Cymru yn dwyn ei henw; yn ddiweddar The Chalk Garden gydag Edward Fox yn Theatr "
    "Frenhinol Windsor, Rockaby a Footfalls Beckett yn Theatr Jermyn Street, ac Under Milk Wood y Theatr Genedlaethol "
    "Frenhinol gyda Michael Sheen; y ffilm ddogfen Dame Sian at 90 gan Rondo Films, yn Gymraeg ac yn Saesneg; Gustave and "
    "George yn Theatr Jermyn Street, taith gydag Alex Jennings yn It’s All Greek!, a Separate Tables yn Theatr Frenhinol "
    "Caerfaddon; ailgyhoeddwyd ei dwy gyfrol o hunangofiant yn un yn 2022; noddwr RAFT, Llysgennad Hospice UK, Is-lywydd "
    "Canolfan Cymry Llundain ac aelod o Orsedd y Beirdd."),
   "https://www.swansea.ac.uk/alumni/honorary-awards/honorary-fellows/dame-sian-phillips-dbe-cbe-/")

_c("f19a-orderic-1069", ("Orderic Vitalis", "Orderic Vitalis"),
   "The Ecclesiastical History of England and Normandy, vol. II, book IV, chapters 5–7",
   ("Ordericus Vitalis, translated by Thomas Forester (Bohn’s Antiquarian Library, London, 1854)",
    "Ordericus Vitalis, cyfieithiad Thomas Forester (Bohn’s Antiquarian Library, Llundain, 1854)"),
   ("The Welsh, with the men of Cheshire, laid siege to the king’s castle at Shrewsbury, aided by the townsmen under Edric "
    "Guilda, ‘a powerful and warlike man’, and other fierce English (the editor notes that the Normans called Edric the "
    "Wild ‘le Sauvage’); the people of Devon and Cornwall did the same at Exeter; the king sent the earls William and Brian "
    "to relieve both places, ‘but before they reached Shrewsbury, the enemy had burnt the town and retired’; the king then "
    "marched ‘against the people of Chester and the Welsh, who, in addition to their other delinquencies, had lately "
    "besieged Shrewsbury’; his troops dreaded the ruggedness of the country, the winter, the dearth of provisions ‘and the "
    "terrible fierceness of the enemy’, and the soldiers of Anjou, Brittany and Maine asked for their discharge; he went "
    "through roads never before travelled by horses, across mountains, valleys, rivers and quagmires, in rain mingled with "
    "hail, to Chester, where he built a castle, and another at Shrewsbury on his return, with strong garrisons; Roger de "
    "Montgomery was given the earldom of Shrewsbury and gave the command of the town to Warin the Bald, ‘a man of small "
    "stature but great courage’.",
    "Gwarchaeodd y Cymry, gyda gwŷr swydd Gaer, gastell y brenin yn Amwythig, gyda chymorth trefwyr dan Edric Guilda, gŵr "
    "grymus a rhyfelgar, a Saeson ffyrnig eraill (noda’r golygydd mai ‘le Sauvage’ oedd enw’r Normaniaid ar Edric "
    "Wyllt); gwnaeth gwŷr Dyfnaint a Chernyw yr un peth yng Nghaerwysg; anfonodd y brenin yr ieirll William a Brian i "
    "achub y ddau le, ond cyn iddynt gyrraedd Amwythig roedd y gelyn wedi llosgi’r dref a chilio; yna gorymdeithiodd y "
    "brenin yn erbyn gwŷr Caer a’r Cymry, a oedd yn ddiweddar wedi gwarchae ar Amwythig; ofnai ei filwyr erwinder y wlad, "
    "y gaeaf, prinder bwyd a ffyrnigrwydd ofnadwy’r gelyn, a gofynnodd milwyr Anjou, Llydaw a Maine am eu rhyddhau; aeth ar "
    "hyd ffyrdd na theithiodd ceffyl arnynt erioed, dros fynyddoedd, afonydd a chorsydd, mewn glaw a chenllysg, i Gaer, lle "
    "codi castell, ac un arall yn Amwythig ar ei ffordd yn ôl, â garsiynau cryf; rhoddwyd iarllaeth Amwythig i Roger de "
    "Montgomery, a rhoddodd yntau ofal y dref i Warin Foel, gŵr bychan o gorff ond dewr iawn."),
   "https://archive.org/details/ecclesiasticalhi02orde")

_c("f19a-lloyd2-1069", _LLOYD, "A History of Wales, vol. II, chapter XI, ‘The Norman Conquest: first stage’, pp. 373–377",
   _LLOYD_BY,
   ("In his account of 1066–71 Orderic follows the contemporary narrative of William of Poitiers; Earl William’s "
    "reinforcements saved the castle at Shrewsbury in 1069; after 1070 Wales was thrown, in its opposition to Norman rule, "
    "‘henceforth entirely upon its own resources’; fitz Osbern took the whole region of Gwent, pushing from Monmouth and "
    "Chepstow as far as the Usk; he was slain near Cassel in Flanders on 20 February 1071, and his son Roger lost all after "
    "plotting against the king in 1075; the men of the early struggle along the march gave place to a new generation; in "
    "1073 and 1074 Ceredigion was ravaged by the men of the Earl of Shrewsbury, who descended from the mountains of "
    "Arwystli; Bleddyn was slain in 1075 by Rhys ab Owain and the uchelwyr of Ystrad Tywi; he had ruled for twelve years, "
    "defended his crown at Mechain, and resisted the growth of Norman power in the west.",
    "Yn ei hanes am 1066–71 mae Orderic yn dilyn hanes cyfoes William o Poitiers; achubodd atgyfnerthion yr Iarll William "
    "y castell yn Amwythig yn 1069; wedi 1070 taflwyd Cymru, yn ei gwrthwynebiad i’r Normaniaid, yn llwyr ar ei hadnoddau "
    "ei hun; cipiodd fitz Osbern Went gyfan, gan wthio o Drefynwy a Chas-gwent hyd at Wysg; lladdwyd ef ger Cassel yn "
    "Fflandrys ar 20 Chwefror 1071, a chollodd ei fab Roger y cyfan wedi cynllwyn yn erbyn y brenin yn 1075; rhoes gwŷr y "
    "frwydr gynnar ar y Mers eu lle i genhedlaeth newydd; yn 1073 ac 1074 anrheithiwyd Ceredigion gan wŷr Iarll Amwythig, "
    "a ddaeth i lawr o fynyddoedd Arwystli; lladdwyd Bleddyn yn 1075 gan Rys ab Owain ac uchelwyr Ystrad Tywi; bu’n "
    "teyrnasu am ddeuddeng mlynedd, amddiffynnodd ei goron ym Mechain, a gwrthsafodd dwf grym y Normaniaid yn y gorllewin."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_c("f19a-lloyd2-powys", _LLOYD, "A History of Wales, vol. II, chapter XIII, ‘The National Revival’, pp. 462–466 and notes",
   _LLOYD_BY,
   ("On Henry’s death everywhere the foreign yoke was cast off and a new spirit of daring and independence seemed to seize "
    "the whole Welsh race; in 1114 Henry led an expedition against Gruffudd ap Cynan, Earl Richard complaining that he "
    "received fugitive vassals from Rhos; Maredudd ap Bleddyn made his peace, Owain ap Cadwgan withdrew to the mountains of "
    "the west; the army came in three detachments, the Normans of Deheubarth with men of Devon and Cornwall joining the king "
    "at Mur y Castell near Trawsfynydd, the king by the old Roman road across the Berwyn, and Alexander I of Scotland with "
    "Earl Richard from Chester by the coast; there was no fighting; Gruffudd paid a heavy fine but lost no territory, and "
    "the expedition made such an impression that seven years later he could not be persuaded to take up arms again against "
    "so mighty a king; Maredudd outlived all the younger members of his house and died in 1132 lord of the whole land of "
    "Powys, ‘dux Powisorum’ in the Annales; the raids of 1121 on Cheshire: Simeon of Durham’s ‘sons of the king of the "
    "Welsh’, probably Gruffudd and Hywel ap Maredudd, and two castles burnt near Maelor; Ranulf of Bayeux, ‘le Meschin’, "
    "raised to the earldom of Chester in 1121; the Bruts take the standpoint of Powys throughout Henry’s reign and make "
    "merry over his alarm; in 1116 Einion ap Cadwgan and Gruffudd ap Maredudd destroyed Uchtryd’s new castle at Cymer, "
    "where the Wnion meets the Mawddach, and Einion governed Meirionydd for Powys for seven years until his death in 1123.",
    "Wedi marw Harri bwriwyd yr iau estron ymaith ym mhobman a daeth ysbryd newydd o fentro ac annibyniaeth dros y Cymry "
    "oll; yn 1114 arweiniodd Harri gyrch yn erbyn Gruffudd ap Cynan, wedi i’r Iarll Richard gwyno iddo groesawu deiliaid "
    "ffoëdig o Ros; gwnaeth Maredudd ap Bleddyn heddwch, ac aeth Owain ap Cadwgan i fynyddoedd y gorllewin; daeth y fyddin "
    "mewn tair rhan, Normaniaid Deheubarth gyda gwŷr Dyfnaint a Chernyw yn cwrdd â’r brenin ym Mur y Castell ger "
    "Trawsfynydd, y brenin ar hyd yr hen ffordd Rufeinig dros y Berwyn, ac Alexander I o’r Alban gyda’r Iarll Richard o "
    "Gaer ar hyd yr arfordir; ni fu ymladd; talodd Gruffudd ddirwy drom ond ni chollodd dir, a gadawodd y cyrch y fath "
    "argraff fel na ellid ei berswadio saith mlynedd yn ddiweddarach i godi arfau eto yn erbyn brenin mor nerthol; goroesodd "
    "Maredudd holl aelodau iau ei dŷ a bu farw yn 1132 yn arglwydd holl wlad Powys, ‘dux Powisorum’ yn yr Annales; cyrchoedd "
    "1121 ar swydd Gaer: ‘meibion brenin y Cymry’ Simeon o Durham, Gruffudd a Hywel ap Maredudd mae’n debyg, a dau gastell "
    "wedi’u llosgi ger Maelor; Ranulf o Bayeux, ‘le Meschin’, yn iarll Caer yn 1121; mae’r Brutiau’n sefyll o blaid Powys "
    "drwy deyrnasiad Harri ac yn gwneud hwyl am ei ddychryn; yn 1116 dinistriodd Einion ap Cadwgan a Gruffudd ap Maredudd "
    "gastell newydd Uchtryd yng Nghymer, lle cyferfydd Wnion a Mawddach, a llywodraethodd Einion Feirionnydd dros Bowys am "
    "saith mlynedd hyd ei farw yn 1123."),
   "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

_c("f19a-cadw-llanengan", _CADW, "Church of St Engan, Llanengan (listed building 4304, Grade I)", _CADW_BY,
   ("Medieval church mainly of 1520–1534, when the original church, recorded from the thirteenth century, was remodelled as "
    "the nave, with a parallel south aisle of equal size; west tower added in 1534; the screens probably also of 1534, F. H. "
    "Crossley seeing likenesses with the screen at Llanegryn, and said to have come from Cymer Abbey; restored in 1847–8 by "
    "Henry Kennedy, and again in 1911 by Harold Hughes; Leland in the 1530s said it had lately been an important pilgrimage "
    "church; the eroded tower inscription is said to read that the tower was built in honour of St Einion (‘Aenani’), king "
    "of Wales, apostle of the Scots, in 1534; two superb screens of about 1530, the south one with its rood loft, carved "
    "with water-leaf, fleur-de-lys, rose and vine; six stalls with carved lions on the bench ends; listed Grade I as a "
    "complete medieval church of outstanding interest for its fine late medieval screens.",
    "Eglwys ganoloesol yn bennaf o 1520–1534, pan ailwampiwyd yr hen eglwys, a gofnodir o’r drydedd ganrif ar ddeg, yn gorff "
    "i’r eglwys bresennol, ag eil ddeheuol gyfochrog o’r un maint; ychwanegwyd y tŵr gorllewinol yn 1534; y sgriniau hefyd "
    "o 1534 mae’n debyg, a gwelai F. H. Crossley debygrwydd rhyngddynt a sgrin Llanegryn, a dywedir iddynt ddod o Abaty "
    "Cymer; adferwyd yn 1847–8 gan Henry Kennedy, ac eto yn 1911 gan Harold Hughes; dywedodd Leland yn y 1530au y bu’n "
    "eglwys bererindod bwysig yn ddiweddar; dywedir bod yr arysgrif dreuliedig ar y tŵr yn dweud i’r tŵr gael ei godi er "
    "anrhydedd i Sant Einion (‘Aenani’), brenin Cymru, apostol yr Albanwyr, yn 1534; dwy sgrin wych o tua 1530, a’r un "
    "ddeheuol â’i llofft grog, wedi’u cerfio â dail dŵr, fleur-de-lys, rhosyn a gwinwydden; chwe sedd gôr â llewod wedi’u "
    "cerfio ar bennau’r meinciau; rhestredig Gradd I yn eglwys ganoloesol gyflawn o ddiddordeb eithriadol am ei sgriniau."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=4304")

_c("f19a-cadw-llanwnog", _CADW, "Church of St Gwynog, Llanwnog (listed building 7580, Grade II*)", _CADW_BY,
   ("A first-generation daughter of the early Christian mission at Llandinam; the present building of the fifteenth century, "
    "restored in 1863 by R. K. Penson; a single long cell of nave and chancel with a weatherboarded timber bell turret over "
    "the west end; an outstanding late fifteenth-century rood screen with loft, reached by fourteen heavy timber treads set "
    "in the north wall, with undercut meander leaf and dragonesque carving, the best to survive in the county, recorded by "
    "the Rev. J. Parker in 1828–32; the north window has reassembled fourteenth- or fifteenth-century glass, dismembered by a "
    "bomb, including a yellow-stain figure of a bishop inscribed ‘Sce ?Gynog’; John ‘Ceiriog’ Hughes (1832–1887), the lyric "
    "poet, manager of the Van Railway at Caersws, is buried in the churchyard; listed Grade II* for its rood screen of "
    "exceptional quality.",
    "Merch eglwys o’r genhedlaeth gyntaf i genhadaeth Gristnogol gynnar Llandinam; yr adeilad presennol o’r bymthegfed "
    "ganrif, a adferwyd yn 1863 gan R. K. Penson; un gell hir o gorff a changell â thyred clychau pren dros y pen "
    "gorllewinol; croglen a llofft ragorol o ddiwedd y bymthegfed ganrif, a gyrhaeddir gan bedwar gris ar ddeg o bren trwm "
    "yn y mur gogleddol, â cherfio dail troellog a chreaduriaid tebyg i ddreigiau, y gorau sydd wedi goroesi yn y sir, a "
    "gofnodwyd gan y Parch. J. Parker yn 1828–32; yn y ffenestr ogleddol mae gwydr o’r bedwaredd neu’r bymthegfed ganrif, "
    "wedi’i ail-osod wedi i fom ei chwalu, gan gynnwys esgob mewn staen melyn ac arno ‘Sce ?Gynog’; claddwyd John Ceiriog "
    "Hughes (1832–1887), y bardd telynegol, rheolwr Rheilffordd y Fan yng Nghaersŵs, yn y fynwent; rhestredig Gradd II* am "
    "ei groglen eithriadol."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=7580")

_c("f19a-cpat-llanwnog", ("CPAT", "CPAT"), "Montgomeryshire Churches Survey: Church of St Gwynnog, Llanwnnog (PRN 16403)",
   ("Clwyd-Powys Archaeological Trust, Historic Churches Project", "Ymddiriedolaeth Archaeolegol Clwyd-Powys, Prosiect Eglwysi Hanesyddol"),
   ("A single-chambered church variously dated to the thirteenth or fifteenth century and restored in 1862–3; the best "
    "rood screen and loft in Montgomeryshire; set in a raised enclosure once curvilinear; claimed to have been founded in the "
    "sixth century as a daughter church of Llandinam, the dedication and the old curvilinear churchyard suggesting an early "
    "medieval origin; recorded in the Norwich Taxation of 1254 as ‘capella de Lanwennic’; some red sandstone dressings are "
    "believed to have been brought from the Roman settlement at Caersws.",
    "Eglwys un siambr a ddyddir i’r drydedd neu’r bymthegfed ganrif ac a adferwyd yn 1862–3; y groglen a’r llofft orau ym "
    "Maldwyn; mewn clos uchel a fu unwaith yn grwn; honnir iddi gael ei sefydlu yn y chweched ganrif yn ferch eglwys i "
    "Landinam, a’r cysegriad a’r hen fynwent gron yn awgrymu tarddiad yn yr Oesoedd Canol cynnar; fe’i cofnodir yn Nhrethiad "
    "Norwich 1254 fel ‘capella de Lanwennic’; credir i rai o’r cerrig tywodfaen coch ddod o’r safle Rhufeinig yng "
    "Nghaersŵs."),
   "https://cpat.org.uk/Archive/churches/montgom/16403.htm")

_c("f19a-obs-cooper", ("Caerphilly Observer", "Caerphilly Observer"),
   "Tommy Cooper: 100 years since the birth of Caerphilly-born comedy great",
   ("Caerphilly Observer, 19 March 2021", "Caerphilly Observer, 19 Mawrth 2021"),
   ("Birthday bunting on his statue on what would have been his hundredth birthday; born on Llwyn On Street, near Energlyn "
    "and Churchill Park station, on 19 March 1921; Tudor Jones, chairman of the Tommy Cooper Society, called him ‘timeless’: "
    "his material was ‘about the human condition’, ‘with Tommy the joke was always on him’, and he was a family "
    "entertainer; the society was founded in 2003 after councillor Angus Donaldson of Bedwas, Trethomas and Machen raised "
    "the idea of a statue in 2002 and put up fliers calling a meeting; the sculptor James Done made the statue; the "
    "Tommy’s Ticker campaign began in 2014, defibrillators costing about £1,500 each, thirteen funded so far, at Caerphilly "
    "Castle, Bedwas Workmen’s Hall, Blackwood Miners’ Institute and Aber Valley YMCA among other places; a yearly birthday "
    "lunch at Ystrad Mynach College; celebrations put off to Tommy’s ‘Centenary plus one’ year.",
    "Baneri pen-blwydd ar ei gerflun ar yr hyn a fyddai’n ganfed pen-blwydd iddo; ganed ar Stryd Llwyn On, ger gorsaf "
    "Energlyn a Churchill Park, ar 19 Mawrth 1921; galwodd Tudor Jones, cadeirydd Cymdeithas Tommy Cooper, ef yn oesol: "
    "roedd ei ddeunydd am y cyflwr dynol, y jôc bob amser ar Tommy ei hun, ac roedd yn ddiddanwr i’r teulu; sefydlwyd y "
    "gymdeithas yn 2003 wedi i’r cynghorydd Angus Donaldson o Fedwas, Tretomos a Machen godi syniad cerflun yn 2002 a "
    "gosod taflenni yn galw cyfarfod; y cerflunydd James Done a wnaeth y cerflun; dechreuodd ymgyrch Tommy’s Ticker yn 2014, "
    "pob diffibriliwr yn costio tua £1,500, a thalwyd am dri ar ddeg hyd yma, yng Nghastell Caerffili, Neuadd y Gweithwyr "
    "Bedwas, Sefydliad y Glowyr y Coed-duon ac YMCA Cwm Aber ymhlith lleoedd eraill; cinio pen-blwydd blynyddol yng Ngholeg "
    "Ystrad Mynach; gohiriwyd y dathlu i flwyddyn ‘Canmlwyddiant a mwy’ Tommy."),
   "https://caerphilly.observer/news/999961/tommy-cooper-100-years-since-the-birth-of-caerphilly-born-comedy-great")

_c("f19a-ctc-cooper", ("Caerphilly Town Council", "Cyngor Tref Caerffili"), "Famous Comedian",
   ("Caerphilly Town Council", "Cyngor Tref Caerffili"),
   ("Tommy Cooper was born on 19 March 1921 in Caerphilly; he took up show business in 1947 and became one of the nation’s "
    "favourite comedians in a career of thirty years; he wore a red fez and his hallmark was the conjuror whose tricks never "
    "succeed; he stood 6 ft 5 in; his statue stands at The Twyn in the centre of Caerphilly.",
    "Ganed Tommy Cooper ar 19 Mawrth 1921 yng Nghaerffili; aeth i fyd adloniant yn 1947 a daeth yn un o hoff ddigrifwyr y "
    "genedl mewn gyrfa o ddeng mlynedd ar hugain; gwisgai ffez coch, a’i nod oedd y consuriwr nad oedd ei driciau byth yn "
    "llwyddo; roedd yn chwe throedfedd a phum modfedd o daldra; saif ei gerflun ar y Twyn yng nghanol Caerffili."),
   "https://www.caerphillytowncouncil.co.uk/your-community/famous-comedian/")

_c("f19a-cadw-patrishow", _CADW, "Church of St Issui, Partrishow (listed building 6687, Grade I): full report", _CADW_BY,
   ("A church was consecrated here about 1060, of which the partly rebuilt west chapel, Eglwys y Bedd, may have been part; "
    "the rest of the fabric fourteenth and fifteenth century, with a rood screen of about 1500; well restored by W. D. Caröe "
    "in 1908–9; the chapel is lower, offset to the south, with its own fourteenth-century doorway, a pre-Reformation stone "
    "altar and a niche with cinquefoil head reached by two steps, made for an image; outside the porch a continuous stone "
    "bench faces a preaching cross; pre-Reformation stone altars with consecration crosses either side of the chancel arch, "
    "over which the rood screen of Welsh Marches style was built, partly restored in 1908–9: its bressumer has three tiers "
    "of foliage trails, the upper a vine trail with wyverns at the ends biting the leaves, and the loft a balustrade of "
    "panels pierced with delicate Perpendicular tracery; on the nave west wall a pre-Reformation memento mori, a skeleton "
    "holding aloft an hourglass, spade and knife, in red ochre; a seventeenth-century royal arms and Creed on the north "
    "wall and the Ten Commandments on the south; the font of about 1055, a round bowl with a roll moulding ending in leaves, "
    "inscribed MENHIR ME FECIT I[N] TE[M]PORE GENILLIN, ‘made in the time of Cynhillin’, lord of Ystrad Yw in the mid "
    "eleventh century; altar rails of the 1630s as prescribed by Archbishop Laud; eighteenth-century tablets, many by the "
    "Brute family; listed Grade I for pre-Reformation and seventeenth-century features of national importance.",
    "Cysegrwyd eglwys yma tua 1060, ac efallai fod y capel gorllewinol, Eglwys y Bedd, a ailgodwyd yn rhannol, yn rhan "
    "ohoni; gweddill yr adeilad o’r bedwaredd a’r bymthegfed ganrif, â chroglen o tua 1500; adferwyd yn ofalus gan W. D. "
    "Caröe yn 1908–9; mae’r capel yn is, wedi’i osod tua’r de, â’i ddrws ei hun o’r bedwaredd ganrif ar ddeg, allor garreg "
    "o gyfnod cyn y Diwygiad a chilfach â phen pumdalen, a gyrhaeddir gan ddau ris, ar gyfer delw; y tu allan i’r porth "
    "mae mainc garreg yn wynebu croes bregethu; allorau carreg o gyfnod cyn y Diwygiad â chroesau cysegru o boptu bwa’r "
    "gangell, a chodwyd y groglen o arddull y Gororau drostynt, a’i hadfer yn rhannol yn 1908–9: mae tair rhes o ddail "
    "wedi’u cerfio ar ei thrawst, a’r uchaf yn winwydden â gwiber ar bob pen yn cnoi’r dail, ac mae canllaw’r llofft o "
    "baneli tyllog â thrysorwaith Perpendicwlar cain; ar fur gorllewinol y corff mae memento mori o gyfnod cyn y Diwygiad, "
    "sgerbwd yn dal awrwydr, rhaw a chyllell, mewn ocr coch; arfbais frenhinol a Chredo o’r ail ganrif ar bymtheg ar y mur "
    "gogleddol a’r Deg Gorchymyn ar y deheuol; y fedyddfaen o tua 1055, cawg crwn ag ymyl gron yn gorffen mewn dail, ac "
    "arni MENHIR ME FECIT I[N] TE[M]PORE GENILLIN, ‘a wnaed yn amser Cynhyllin’, arglwydd Ystrad Yw yng nghanol yr "
    "unfed ganrif ar ddeg; canllawiau allor o’r 1630au fel y mynnai’r Archesgob Laud; tabledi o’r ddeunawfed ganrif, llawer "
    "gan deulu Brute; rhestredig Gradd I am nodweddion o bwys cenedlaethol."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=6687")

_c("f19a-cadw-cyfarthfa", _CADW, "Cyfarthfa Castle (listed building 11396, Grade I): exterior and interior", _CADW_BY,
   ("A large country house in the Picturesque castle style on a terraced site, the almost symmetrical entrance and garden "
    "fronts meeting at a circular corner tower; crenellated parapets with false machicolation, a stair and outlook turret "
    "behind the corner drum tower, dummy arrow loops; to the left the castellated screen wall and towered entrances of the "
    "former stable courtyard and offices, now rebuilt as school accommodation, with Tudor-style school buildings to the "
    "rear; inside, the main suite of state rooms, entrance hall, library, drawing room and dining room, now the museum and "
    "art gallery: a baronial entrance hall with ribbed ceiling and heraldic cornice, a castellated chimney-piece in the "
    "library, the other rooms neo-classical, with a fine caryatid chimney-piece and scallop-shell niches in the long "
    "drawing room and Ionic pilasters in the dining room.",
    "Plasty mawr yn arddull y castell Pictiwrésg ar safle terasog, a’r ffryntiau mynediad a gardd, bron yn gymesur, yn "
    "cwrdd wrth dŵr crwn ar y gornel; parapetau bylchog â machicoliad addurnol, tyred grisiau a gwylfa y tu ôl i’r tŵr crwn, "
    "a saethdyllau addurnol; ar y chwith mae mur sgrin bylchog a mynedfeydd â thyrau i hen iard y stablau a’r swyddfeydd, a "
    "ailgodwyd yn ystafelloedd ysgol, ag adeiladau ysgol o arddull y Tuduriaid y tu cefn; y tu mewn, y brif gyfres o "
    "ystafelloedd crand, cyntedd, llyfrgell, ystafell groeso ac ystafell fwyta, sydd bellach yn amgueddfa ac oriel: cyntedd "
    "baronaidd â nenfwd asennog a chornis herodrol, simnai fylchog yn y llyfrgell, a’r ystafelloedd eraill yn "
    "neo-glasurol, â simnai gain ar ffigurau caryatid a chilfachau ar lun cragen yn yr ystafell groeso hir a philastrau "
    "Ïonig yn yr ystafell fwyta."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11396")


# ---------------------------------------------------------------- Gwaith Dydd Sul
ADD["battle:diwsul"] = dict(
    en=[
        "## The Great Army in Britain",
        "Rhodri’s war with the Danes did not stand alone. In the years before the Sunday battle a great heathen army was loose in Britain. The Anglo-Saxon Chronicle tells how it came into East Anglia in AD 866, went over the Humber to York the next year, where both kings of the Northumbrians were slain, and wintered at Nottingham in AD 868.[[cite:b3b-asc-860s]]",
        "In AD 870 it overran East Anglia and slew King Edmund, and in AD 874 it went to Repton and drove Burhred, king of Mercia, over the sea, so that he went to Rome. In AD 875 its leader Healfden wintered by the Tyne, and the army, the Chronicle says, ‘oft invaded the Picts and the Strathclydwallians’, the Britons of the north.[[cite:b3b-asc-860s]]",
        "So when the battle of Sunday was fought in Môn in AD 876, the kingdoms of the English had been falling one by one, and the Britons of Strathclyde had felt the strength of the same army.[[cite:b3b-asc-860s,b3b-ac-rhodri]]",
        "## A Poem for a King",
        "Rhodri’s name travelled far beyond Wales. The Welsh Classical Dictionary notes that he is perhaps the Roricus to whom the Irish scholar Sedulius Scottus addressed a poem of praise, in which the king is said to have set up a Christian altar to hold the relics of the saints.[[cite:b3b-wcd-rhodri]]",
        "Another poem of Sedulius, perhaps also written for Rhodri, celebrates a victory over the Northmen. Nora K. Chadwick thought it might be the victory of AD 856, when Rhodri killed Horm, the leader of the Danes who had laid Môn waste.[[cite:b3b-wcd-rhodri]]",
        "## Mourned in Ireland",
        "The Irish, who had seen Rhodri come to them for safety after the Sunday battle, mourned him when he fell. The Annals of Ulster record under AD 878: ‘Rhodri son of Merfyn, king of the Britons, was killed by the Saxons.’ A lament in verse follows, which calls him ‘Rhodri of Manu, splendid here’.[[cite:au-878]]",
        "Lloyd wrote that the manner of his death is unknown, but that the loss was fiercely resented, as may be gathered from the way a rout of the English some years later was hailed as ‘God’s vengeance for the slaughter of Rhodri’.[[cite:b3b-lloyd-rhodri]]",
        "## The Sons Who Held Môn",
        "Rhodri left six sons, as Asser, the Welsh scholar at the court of King Alfred, tells. Only Anarawd, Cadell and Merfyn are named in the records of their own time.[[cite:b3b-wcd-rhodri-sons,b3b-lloyd-rhodri]]",
        "Anarawd, the eldest, took Môn and the lands of Gwynedd near it, the island his father had fought for on that Sunday.[[cite:b3b-lloyd-sea]] An editor of the Historia Brittonum, writing in AD 912, called him ‘king of Môn, who now rules the kingdom of Gwynedd’.[[cite:b3b-lloyd-rhodri]]",
        "Later Welsh tradition, set down in a poem by Dafydd Nanmor in the fifteenth century, shared out Rhodri’s realm among his sons: Deheubarth to Cadell, with his seat at Dinefwr; North Wales to Anarawd, at Aberffraw; and Powys to Merfyn, at Mathrafal.[[cite:b3b-wcd-rhodri-sons]]",
        "From Anarawd came the house of Aberffraw, and from Cadell, the father of Hywel Dda, the house of Dinefwr. The king who held Môn against the Danes on that Sunday was the father of the two royal lines that led Wales down to the loss of its independence.[[cite:pk-rhodri-dwb]]",
    ],
    cy=[
        "## Y fyddin fawr ym Mhrydain",
        "Nid oedd rhyfel Rhodri â’r Daniaid ar ei ben ei hun. Yn y blynyddoedd cyn gwaith dydd Sul roedd byddin baganaidd fawr yn rhydd ym Mhrydain. Mae Cronicl yr Eingl-Sacsoniaid yn adrodd iddi ddod i East Anglia yn 866 OC, croesi’r Humber i Efrog y flwyddyn wedyn, lle lladdwyd dau frenin y Northumbriaid, a gaeafu yn Nottingham yn 868 OC.[[cite:b3b-asc-860s]]",
        "Yn 870 OC goresgynnodd East Anglia a lladd y Brenin Edmwnd, ac yn 874 OC aeth i Repton a gyrru Burhred, brenin Mersia, dros y môr, fel yr aeth i Rufain. Yn 875 OC gaeafodd ei harweinydd Healfden ar lan afon Tyne, a mynych, medd y Cronicl, yr ymosododd y fyddin ar y Pictiaid ac ar Frythoniaid Ystrad Clud yn y Gogledd.[[cite:b3b-asc-860s]]",
        "Felly pan ymladdwyd gwaith dydd Sul ym Môn yn 876 OC, roedd teyrnasoedd y Saeson wedi bod yn syrthio fesul un, a Brythoniaid Ystrad Clud wedi teimlo nerth yr un fyddin.[[cite:b3b-asc-860s,b3b-ac-rhodri]]",
        "## Cerdd i frenin",
        "Teithiodd enw Rhodri ymhell y tu hwnt i Gymru. Noda A Welsh Classical Dictionary mai ef, efallai, yw’r Roricus y cyfeiriodd yr ysgolhaig Gwyddelig Sedulius Scottus gerdd fawl ato, lle dywedir i’r brenin godi allor Gristnogol i ddal creiriau’r saint.[[cite:b3b-wcd-rhodri]]",
        "Mae cerdd arall gan Sedulius, efallai i Rodri hefyd, yn dathlu buddugoliaeth ar y Llychlynwyr. Tybiai Nora K. Chadwick mai buddugoliaeth 856 OC ydoedd, pan laddodd Rhodri Horm, arweinydd y Daniaid a anrheithiodd Fôn.[[cite:b3b-wcd-rhodri]]",
        "## Galar yn Iwerddon",
        "Galarodd y Gwyddelod, a welsai Rodri’n dod atynt am loches wedi gwaith dydd Sul, pan syrthiodd. Dan y flwyddyn 878 OC mae Annalau Ulster yn cofnodi i Rodri fab Merfyn, brenin y Brythoniaid, gael ei ladd gan y Saeson. Dilynir y cofnod gan alarnad ar gân sy’n ei ganmol fel Rhodri o Fanaw, ysblennydd yno (yng ngeiriau’r cyfieithydd Saesneg, ‘Rhodri of Manu, splendid here’).[[cite:au-878]]",
        "Ysgrifennodd Lloyd na wyddys sut y bu farw, ond i’r golled gael ei theimlo’n chwerw, fel y gellir casglu o’r modd y cyfarchwyd ffoi’r Saeson rai blynyddoedd wedyn fel dial Duw am ladd Rhodri.[[cite:b3b-lloyd-rhodri]]",
        "## Y meibion a ddaliodd Fôn",
        "Gadawodd Rhodri chwe mab, fel y dywed Asser, yr ysgolhaig o Gymro yn llys y Brenin Alffred. Dim ond Anarawd, Cadell a Merfyn a enwir yng nghofnodion eu hoes eu hunain.[[cite:b3b-wcd-rhodri-sons,b3b-lloyd-rhodri]]",
        "Cymerodd Anarawd, yr hynaf, Fôn a thiroedd Gwynedd gerllaw iddi, yr ynys yr ymladdodd ei dad drosti y Sul hwnnw.[[cite:b3b-lloyd-sea]] Galwodd golygydd yr Historia Brittonum, a ysgrifennai yn 912 OC, ef yn frenin Môn sydd yn awr yn rheoli teyrnas Gwynedd.[[cite:b3b-lloyd-rhodri]]",
        "Rhannodd traddodiad Cymreig diweddarach, a gofnodwyd mewn cerdd gan Ddafydd Nanmor yn y bymthegfed ganrif, deyrnas Rhodri rhwng ei feibion: Deheubarth i Gadell, â’i lys yn Ninefwr; Gogledd Cymru i Anarawd, yn Aberffraw; a Phowys i Ferfyn, ym Mathrafal.[[cite:b3b-wcd-rhodri-sons]]",
        "O Anarawd y daeth llinach Aberffraw, ac o Gadell, tad Hywel Dda, linach Dinefwr. Y brenin a ddaliodd Fôn yn erbyn y Daniaid y Sul hwnnw oedd tad y ddwy linach frenhinol a fu’n arwain Cymru hyd at golli ei hannibyniaeth.[[cite:pk-rhodri-dwb]]",
    ],
)

# ---------------------------------------------------------------- Dyfnwal Moelmud
ADD["person:dyfnwal-moelmud"] = dict(
    en=[
        "## Before Dyfnwal Came",
        "Geoffrey of Monmouth writes that before Dyfnwal rose, the line of Brutus had broken in strife between brothers, and the people ‘was sore afflicted by civil war for a long space’. The kingdom was governed by five kings, who harried one another with forays in which much blood was spilt.[[cite:f19a-geoffrey-dyfnwal]]",
        "Into that broken realm came the young son of the king of Cornwall. He first defeated and slew Ymner, king of Loegria, and then met the allied armies of Rudauc, king of Kambria, and Stater, king of Albany, with thirty thousand men. When the whole island was his, Geoffrey says, he ‘restored the realm unto the former estate thereof’.[[cite:f19a-geoffrey-dyfnwal]]",
        "## By the Distaff",
        "The Welsh lawbooks tell the same king’s story in their own way. The law of Gwynedd, in Aneurin Owen’s edition of the Ancient Laws and Institutes of Wales, says that Dyfnwal Moelmud, son of Clydno, was king over this island before the crown of London was seized by the Saxons, and that he was the son of the earl of Cernyw by a daughter of the king of Lloegr.[[cite:f19a-owen-dyfnwal]]",
        "When the male line of the kings had come to an end, the lawbook goes on, he won the kingdom ‘by the distaff’, through his mother, because he was the grandson of the king. And he was, it says, ‘a very honourable and wise man’.[[cite:f19a-owen-dyfnwal]]",
        "## The Barleycorn and the Mile",
        "The lawbook also explains why Dyfnwal measured the island: so that he might know its tribute, the number of its miles, and its journeys in days. He measured it by the barleycorn.[[cite:f19a-owen-dyfnwal]]",
        "Three lengths of a barleycorn made the inch, three inches the palm, three palms the foot, three feet the pace, three paces the leap, and three leaps a ‘tir’, a land, which in later Cymraeg was called a ridge; and a thousand lands made a mile. The lawyer adds that the same measure was still in use in his own day.[[cite:f19a-owen-dyfnwal]]",
        "From the same barleycorn the lawyers built the measure of the land itself: the legal erw, four of which made a tyddyn, four tyddynnod a rhandir, four rhandiroedd a gafael, four gafaelion a tref, and four trefi a maenol. Twelve maenolau and two trefi made a commote, and the two trefi belonged to the king, one for his maerdref and the other for his waste and summer pasture.[[cite:f19a-owen-dyfnwal]]",
        "So the whole order of the Welsh countryside, from the farmer’s ridge to the prince’s own township, was counted out in the measure that the lawyers gave to Dyfnwal.[[cite:f19a-owen-dyfnwal]]",
        "## The Sons and the Roads",
        "Geoffrey carries the story on through Dyfnwal’s sons. After his death Belinus and Brennius, Beli and Brân, fought over the crown until their friends made peace between them: Belinus, the elder, was to hold the crown with Loegria, Kambria and Cornwall, and Brennius was to hold Northumbria from the Humber to Caithness.[[cite:f19a-geoffrey-dyfnwal]]",
        "When Belinus was master of the island he confirmed the laws his father had made, and proclaimed that the cities and the highways leading to them should have the same peace that Dyfnwal had set there.[[cite:f19a-geoffrey-dyfnwal]]",
        "But no one knew where the bounds of the highways ran. So Belinus called together all the workmen of the island and had a road built of stone and mortar from the Cornish sea to the coast of Caithness, a second across the island from Mynyw on the sea of Dyfed to Hamo’s port, and two more slantwise between the cities. Anyone who wished to know all his ordinances, Geoffrey says, should read the Molmutine laws.[[cite:f19a-geoffrey-dyfnwal]]",
        "So the law of Dyfnwal, the peace of the roads and the measure of the fields, stood at the head of the story the Cymry told of their own law, long before Hywel Dda called his men to Tŷ Gwyn ar Daf.[[cite:f19a-owen-dyfnwal,bk3-lloyd-laws]]",
    ],
    cy=[
        "## Cyn dyfod Dyfnwal",
        "Adrodda Sieffre o Fynwy, cyn i Ddyfnwal godi, fod llinach Brutus wedi chwalu mewn cynnen rhwng brodyr, a’r bobl dan ryfel cartref am amser hir. Llywodraethid y deyrnas gan bum brenin, a anrheithiai ei gilydd mewn cyrchoedd lle collwyd llawer o waed.[[cite:f19a-geoffrey-dyfnwal]]",
        "I’r deyrnas ddrylliedig honno daeth mab ifanc brenin Cernyw. Yn gyntaf trechodd a lladdodd Ymner, brenin Lloegr, ac yna cyfarfu â byddinoedd unedig Rhuddog, brenin Cambria, a Stater, brenin yr Alban, â deng mil ar hugain o wŷr. Pan oedd yr ynys gyfan yn eiddo iddo, medd Sieffre, adferodd y deyrnas i’w hen gyflwr.[[cite:f19a-geoffrey-dyfnwal]]",
        "## O’r cogail",
        "Mae llyfrau cyfraith Cymru yn adrodd hanes yr un brenin yn eu ffordd eu hunain. Dywed cyfraith Gwynedd, yn argraffiad Aneurin Owen o’r Ancient Laws and Institutes of Wales, mai Dyfnwal Moelmud fab Clydno oedd brenin yr ynys hon cyn i goron Llundain gael ei chipio gan y Saeson, a’i fod yn fab i iarll Cernyw o ferch i frenin Lloegr.[[cite:f19a-owen-dyfnwal]]",
        "Pan ddaeth llinach wrywaidd y brenhinoedd i ben, medd y llyfr cyfraith, enillodd y deyrnas o’r cogail, drwy ei fam, am ei fod yn ŵyr i’r brenin. Ac roedd, meddai, yn ŵr anrhydeddus a doeth iawn.[[cite:f19a-owen-dyfnwal]]",
        "## Y gronyn haidd a’r filltir",
        "Mae’r llyfr cyfraith hefyd yn egluro pam y mesurodd Dyfnwal yr ynys: er mwyn gwybod ei theyrnged, nifer ei milltiroedd a’i thaith mewn dyddiau. Fe’i mesurodd wrth y gronyn haidd.[[cite:f19a-owen-dyfnwal]]",
        "Tri hyd gronyn haidd oedd y fodfedd, tair modfedd y llet palf, tri llet palf y droedfedd, tair troedfedd y cam, tri cham y naid, a thair naid y tir, a elwid yn ddiweddarach yn gefn; a mil o diroedd oedd y filltir. Ychwanega’r cyfreithiwr fod yr un mesur yn dal ar arfer yn ei ddydd ef.[[cite:f19a-owen-dyfnwal]]",
        "O’r un gronyn haidd y lluniodd y cyfreithwyr fesur y tir ei hun: yr erw gyfreithiol, a phedair ohonynt yn gwneud tyddyn, pedwar tyddyn yn rhandir, pedwar rhandir yn afael, pedwar gafael yn dref, a phedair tref yn faenol. Gwnâi deuddeg maenol a dwy dref gwmwd, a’r ddwy dref yn eiddo i’r brenin, un yn faerdref iddo a’r llall yn ddiffaith a hafod iddo.[[cite:f19a-owen-dyfnwal]]",
        "Felly cyfrifwyd holl drefn cefn gwlad Cymru, o gefn y ffermwr i dref y tywysog ei hun, yn y mesur a roddodd y cyfreithwyr i Ddyfnwal.[[cite:f19a-owen-dyfnwal]]",
        "## Y meibion a’r ffyrdd",
        "Mae Sieffre yn parhau’r hanes drwy feibion Dyfnwal. Wedi ei farw ymladdodd Beli a Brân am y goron nes i’w cyfeillion wneud heddwch rhyngddynt: Beli, yr hynaf, i ddal y goron gyda Lloegr, Cambria a Chernyw, a Brân i ddal Northumbria o’r Humber hyd Gaithness.[[cite:f19a-geoffrey-dyfnwal]]",
        "Pan oedd Beli yn feistr ar yr ynys cadarnhaodd y cyfreithiau a wnaeth ei dad, a chyhoeddodd fod y dinasoedd a’r priffyrdd a arweiniai atynt i gael yr un heddwch ag a osododd Dyfnwal yno.[[cite:f19a-geoffrey-dyfnwal]]",
        "Ond ni wyddai neb ble roedd terfynau’r priffyrdd. Felly galwodd Beli holl weithwyr yr ynys ynghyd a pheri adeiladu ffordd o garreg a morter o fôr Cernyw hyd arfordir Caithness, ail ar draws yr ynys o Fynyw ar fôr Dyfed hyd borthladd Hamo, a dwy arall ar osgo rhwng y dinasoedd. Pwy bynnag a fynnai wybod ei holl ordinhadau, medd Sieffre, darllened y cyfreithiau Molmutaidd.[[cite:f19a-geoffrey-dyfnwal]]",
        "Felly safai cyfraith Dyfnwal, heddwch y ffyrdd a mesur y meysydd, ar ddechrau’r hanes a adroddai’r Cymry am eu cyfraith eu hunain, ymhell cyn i Hywel Dda alw ei wŷr i’r Tŷ Gwyn ar Daf.[[cite:f19a-owen-dyfnwal,bk3-lloyd-laws]]",
    ],
)

# ---------------------------------------------------------------- The mills of the west
ADD["event:The mills of the west"] = dict(
    en=[
        "## Fifty-Two Mills at Work",
        "The museum keeps the memory of a valley at its height. In 1900 the Dre-fach Felindre area alone had fifty-two mills in full production.[[cite:f18b-mw-fire]] Around them grew the life of the village: the Silver Band, led by Albert Evans, and the choirs, for whom the village eisteddfod of 1897 set a competition for choirs of no fewer than a hundred voices.[[cite:f18b-mw-drefach]]",
        "In 1911 the Bargoed Teifi Mixed Choral Society took first prize at the National Eisteddfod in Carmarthen and came home to a hero’s welcome. The Lewis family of Cambrian Mills were deacons at Bethel Chapel, and the gas engine of their mill gave the chapel its electricity. In Nesta Morgan’s time about eighty people worked at Cambrian Mills, and the staff had yearly bus trips to Builth Wells, Llandrindod Wells and Neath.[[cite:f18b-mw-drefach]]",
        "## War and Fire",
        "When war came in 1914 the mills of the west answered the call. The Welsh woollen industry made blankets and uniforms, and Welsh grey homespun, Brethyn Llwyd, was ordered by the War Office for the uniforms of the new Welsh Army Corps.[[cite:f18b-mw-fire]]",
        "Peace brought hard times, and then disaster. On 11 July 1919 fire broke out at Cambrian Mills, and the three-storey south mill was destroyed. The manager, John Davies, was on holiday at Llanwrtyd Wells. The telegram that brought the news was in English, and he could not read it until a passing gentleman read it for him.[[cite:f18b-mw-fire]]",
        "David Lewis rebuilt the mill only two storeys high but much longer, and glass cracked by the heat of the fire can still be seen in the north mill at the museum.[[cite:f18b-mw-fire]]",
        "## The Lean Years",
        "The end of the war hit the trade hard. The government sold off twelve million yards of surplus flannel at low prices, and the price of flannel shirts fell from 52s 6d a dozen in 1916 to 38 shillings by 1923.[[cite:f18b-mw-fire]]",
        "Fashion changed too. Knitted underwear from the hosiery makers of the East Midlands, Scotland and the north of England took the place of flannel, and another twenty-one factories in the area closed after the war.[[cite:f18b-mw-fire]]",
        "Yet the village kept faith with its mills and its people. The Red Dragon Hall was built in 1922, and in 1964 Johnny Lewis of Cambrian Mills gave £8,000 towards a new hall and gave Parc Puw to the village.[[cite:f18b-mw-drefach]]",
        "## Keeping the Craft Alive",
        "The story of the mills was saved by a son of the Cardiganshire coast. J. Geraint Jenkins, born at Llangrannog in 1929 into a seafaring family, joined the Welsh Folk Museum at St Fagans in 1960, and his love of the woollen mills of west Wales gave the world The Welsh Woollen Industry in 1969.[[cite:wl-indep-jenkins]] His work led in 1976 to the founding of the National Wool Museum at Dre-fach Felindre, and his book is still the main source on the trade.[[cite:wl-indep-jenkins,wl-mw-research]]",
        "At St Fagans the old craft goes on. The Esgair Moel mill, built near Llanwrtyd in 1760, was moved there in 1949 and opened in 1952, and the museum’s weaver still washes, dyes, combs, spins and weaves its wool. Isaac Williams was its weaver from 1880 to 1932, making carthenni, shawls and flannel.[[cite:wl-mw-esgair]]",
        "Even the word the miners wore is Welsh: flannel most likely comes from gwlanen. The cloth of the west Wales mills carried the language of the valleys where it was made into the pits of the south.[[cite:wl-mw-esgair]]",
    ],
    cy=[
        "## Hanner cant a dwy o felinau wrth eu gwaith",
        "Mae’r amgueddfa yn cadw cof am ddyffryn ar ei anterth. Yn 1900 roedd hanner cant a dwy o felinau yn ardal Dre-fach Felindre yn unig yn gweithio’n llawn.[[cite:f18b-mw-fire]] O’u cwmpas tyfodd bywyd y pentref: y Band Arian, dan arweiniad Albert Evans, a’r corau, y gosododd eisteddfod y pentref yn 1897 gystadleuaeth iddynt i gorau o ddim llai na chant o leisiau.[[cite:f18b-mw-drefach]]",
        "Yn 1911 enillodd Cymdeithas Gorawl Gymysg Bargoed Teifi y wobr gyntaf yn yr Eisteddfod Genedlaethol yng Nghaerfyrddin a chael croeso arwyr gartref. Roedd teulu Lewis, Melin Cambrian, yn ddiaconiaid yng Nghapel Bethel, a rhoddodd injan nwy eu melin drydan i’r capel. Yn amser Nesta Morgan roedd tua phedwar ugain o bobl yn gweithio ym Melin Cambrian, ac âi’r staff ar dripiau bws blynyddol i Lanfair-ym-Muallt, Llandrindod a Chastell-nedd.[[cite:f18b-mw-drefach]]",
        "## Rhyfel a thân",
        "Pan ddaeth rhyfel yn 1914 atebodd melinau’r gorllewin yr alwad. Gwnaeth diwydiant gwlân Cymru flancedi a lifrai, a gofynnodd y Swyddfa Ryfel am frethyn llwyd Cymreig ar gyfer lifrai Corfflu Byddin newydd Cymru.[[cite:f18b-mw-fire]]",
        "Daeth heddwch ag amser caled, ac yna drychineb. Ar 11 Gorffennaf 1919 torrodd tân allan ym Melin Cambrian, a dinistriwyd y felin ddeheuol dri llawr. Roedd y rheolwr, John Davies, ar wyliau yn Llanwrtyd. Saesneg oedd iaith y teligram a ddaeth â’r newydd, ac ni allai ei ddarllen nes i ŵr bonheddig a âi heibio ei ddarllen iddo.[[cite:f18b-mw-fire]]",
        "Ailgododd David Lewis y felin ddau lawr yn unig o uchder ond yn llawer hwy, a gellir gweld o hyd yn y felin ogleddol yn yr amgueddfa wydr a holltwyd gan wres y tân.[[cite:f18b-mw-fire]]",
        "## Y blynyddoedd llwm",
        "Trawodd diwedd y rhyfel y fasnach yn galed. Gwerthodd y llywodraeth ddeuddeng miliwn llath o wlanen dros ben am brisiau isel, a syrthiodd pris crysau gwlanen o 52s 6c y dwsin yn 1916 i 38 swllt erbyn 1923.[[cite:f18b-mw-fire]]",
        "Newidiodd y ffasiwn hefyd. Daeth dillad isaf wedi’u gwau gan wneuthurwyr hosanau Canolbarth Lloegr, yr Alban a gogledd Lloegr yn lle gwlanen, a chaeodd un ffatri ar hugain arall yn yr ardal wedi’r rhyfel.[[cite:f18b-mw-fire]]",
        "Eto cadwodd y pentref ffydd â’i felinau a’i bobl. Codwyd Neuadd y Ddraig Goch yn 1922, ac yn 1964 rhoddodd Johnny Lewis, Melin Cambrian, £8,000 tuag at neuadd newydd a rhoi Parc Puw i’r pentref.[[cite:f18b-mw-drefach]]",
        "## Cadw’r grefft yn fyw",
        "Achubwyd hanes y melinau gan fab o arfordir Ceredigion. Ymunodd J. Geraint Jenkins, a aned yn Llangrannog yn 1929 i deulu o forwyr, ag Amgueddfa Werin Cymru yn Sain Ffagan yn 1960, a rhoddodd ei gariad at felinau gwlân gorllewin Cymru The Welsh Woollen Industry i’r byd yn 1969.[[cite:wl-indep-jenkins]] Arweiniodd ei waith yn 1976 at sefydlu Amgueddfa Wlân Cymru yn Nre-fach Felindre, a’i lyfr ef yw prif ffynhonnell hanes y fasnach o hyd.[[cite:wl-indep-jenkins,wl-mw-research]]",
        "Yn Sain Ffagan mae’r hen grefft yn parhau. Symudwyd melin Esgair Moel, a godwyd ger Llanwrtyd yn 1760, yno yn 1949 a’i hagor yn 1952, ac mae gwehydd yr amgueddfa yn dal i olchi, lliwio, cribo, nyddu a gwehyddu ei gwlân. Isaac Williams oedd ei gwehydd o 1880 hyd 1932, yn gwneud carthenni, siolau a gwlanen.[[cite:wl-mw-esgair]]",
        "Mae hyd yn oed y gair a wisgai’r glowyr yn Gymraeg: o ‘gwlanen’ y daw flannel yn fwyaf tebyg. Cariodd brethyn melinau gorllewin Cymru iaith y cymoedd lle’i gwnaed i byllau glo’r de.[[cite:wl-mw-esgair]]",
    ],
)

# ---------------------------------------------------------------- Non
ADD["person:non"] = dict(
    en=[
        "## Her Sisters and Her Kin",
        "Non came of a family of saints. Her father Cynyr was also the father of Gwen, Banhadlen and Gwestlan, a bishop of Old Mynyw, and the old Welsh books sometimes call her Non Fendigaid, Non the Blessed.[[cite:f19a-lbs-non]]",
        "Her sister Gwen was the wife of Selyf, duke of Cornwall, who lived ‘between the Tamar and the Lynher’, and Baring-Gould and Fisher thought that this bond drew Non to settle in Cornwall. At Llan-non in Ceredigion a strong tradition held that David was born there, and told that as a child he walked every day to school at Henfynyw, about five miles away.[[cite:f19a-lbs-non]]",
        "## The Wells of Non",
        "Wherever Non went, holy wells were remembered. At Altarnun her well fed a tank into which the sick in mind were plunged in the hope of a cure; it has long since been drained and filled in. Other wells bearing her name were at Grampound, with a chapel of hers, and at Portscatho, and the church of Bradstone in Devon, beside the Tamar, is dedicated to her too.[[cite:f19a-lbs-non]]",
        "Her well above St Non’s Bay was the most famous of all. Richard Fenton, the historian of Pembrokeshire, remembered being dipped in it often as a child, as was the custom then, and wrote that offerings were made after each bathing, ‘even of a farthing or a pin’, so that ‘the bottom of the well shone with votive brass’. He called its water ‘of wondrous efficacy in complaints of the eye’.[[cite:f19a-lbs-non]]",
        "A century before him, Browne Willis wrote in 1717 that some simple old people still went to the well to offer pins and pebbles.[[cite:f19a-lbs-non]]",
        "## The Life of Saint Non in Breton",
        "In Brittany Non was held in even greater honour than her son. A mystery play in Breton, Buhez Santez Nonn, the Life of Saint Non, was acted for many years on her festival at Dirinon, and a manuscript of it of about 1400 was found there and printed in Paris in 1837.[[cite:f19a-lbs-non]]",
        "The play has three parts: the life of Non, the miracles done at her tomb, and the life and death of David. It was drawn from Rhygyfarch’s Life, with some additions from Geoffrey of Monmouth. At Dirinon too is shown the rock where she used to kneel to pray, until the stone kept the print of her knees.[[cite:f19a-lbs-non]]",
        "Her name lives on in Breton places as well: in Lennon, a parish of Finistère, and in Lannon and Crec’h Nonn.[[cite:f19a-lbs-non]]",
        "## The Saying of Non",
        "In Wales she was remembered as a wise woman as well as a saint. Among the old Sayings of the Wise is a verse that gives her words, ‘Nid ynfyd ond ymryson’: there is no madness like strife.[[cite:f19a-lbs-non]]",
        "The poets loved her. Dafydd ap Gwilym in the fourteenth century and other poets of the Middle Ages often praised her beauty, and Lewys Glyn Cothi told of the miracles done after her death.[[cite:f19a-lbs-non]]",
        "So the mother of the patron saint of Wales was herself a saint whose name was known from Ceredigion and Dyfed to Cornwall and Brittany, and her churches still stand close to her son’s.[[cite:ps-non]]",
    ],
    cy=[
        "## Ei chwiorydd a’i thylwyth",
        "Roedd Non o deulu o saint. Roedd ei thad Cynyr hefyd yn dad i Wen, Banhadlen a Gwestlan, esgob yn Hen Fynyw, ac mae’r hen lyfrau Cymraeg weithiau’n ei galw’n Non Fendigaid.[[cite:f19a-lbs-non]]",
        "Roedd ei chwaer Gwen yn wraig i Selyf, dug Cernyw, a drigai rhwng afonydd Tamar a Lynher, a thybiai Baring-Gould a Fisher mai’r cwlwm hwnnw a ddenodd Non i ymsefydlu yng Nghernyw. Yn Llan-non yng Ngheredigion roedd traddodiad cryf mai yno y ganed Dewi, ac y cerddai bob dydd yn blentyn i’r ysgol yn Henfynyw, tua phum milltir i ffwrdd.[[cite:f19a-lbs-non]]",
        "## Ffynhonnau Non",
        "Lle bynnag yr aeth Non, cofid am ffynhonnau sanctaidd. Yn Altarnun llenwai ei ffynnon danc y trochid y claf eu meddwl ynddo yn y gobaith o wellhad; fe’i draeniwyd a’i llenwi ers tro. Roedd ffynhonnau eraill yn dwyn ei henw yn Grampound, gyda chapel iddi, ac yn Portscatho, ac mae eglwys Bradstone yn Nyfnaint, ar lan y Tamar, wedi’i chysegru iddi hithau.[[cite:f19a-lbs-non]]",
        "Ei ffynnon uwchben Bae Santes Non oedd yr enwocaf oll. Cofiai Richard Fenton, hanesydd Sir Benfro, gael ei drochi ynddi’n aml yn blentyn, fel oedd yr arfer bryd hynny, ac ysgrifennodd y rhoid offrwm wedi pob trochiad, hyd yn oed ffyrling neu bin, nes bod gwaelod y ffynnon yn disgleirio gan bres yr offrymau. Dywedodd fod ei dŵr yn rhyfeddol o effeithiol at anhwylderau’r llygaid.[[cite:f19a-lbs-non]]",
        "Ganrif cyn hynny, ysgrifennodd Browne Willis yn 1717 fod rhai hen bobl syml yn dal i fynd at y ffynnon i offrymu pinnau a cherrig mân.[[cite:f19a-lbs-non]]",
        "## Buchedd Santes Non yn Llydaweg",
        "Yn Llydaw parchid Non hyd yn oed yn fwy na’i mab. Chwaraeid drama firagl yn Llydaweg, Buhez Santez Nonn, Buchedd Santes Non, am flynyddoedd lawer ar ei gŵyl yn Dirinon, a chafwyd llawysgrif ohoni o tua 1400 yno a’i hargraffu ym Mharis yn 1837.[[cite:f19a-lbs-non]]",
        "Mae tair rhan i’r ddrama: bywyd Non, y gwyrthiau a wnaed wrth ei bedd, a bywyd a marwolaeth Dewi. Fe’i tynnwyd o Fuchedd Rhygyfarch, gydag ychwanegiadau o Sieffre o Fynwy. Yn Dirinon hefyd dangosir y graig lle byddai’n penlinio i weddïo, nes i’r garreg gadw ôl ei gliniau.[[cite:f19a-lbs-non]]",
        "Mae ei henw’n fyw mewn lleoedd yn Llydaw hefyd: yn Lennon, plwyf yn Finistère, ac yn Lannon a Crec’h Nonn.[[cite:f19a-lbs-non]]",
        "## Dywediad Non",
        "Yng Nghymru cofid amdani fel gwraig ddoeth yn ogystal â santes. Ymhlith hen Dywediadau’r Doethion mae pennill sy’n rhoi ei geiriau, ‘Nid ynfyd ond ymryson’.[[cite:f19a-lbs-non]]",
        "Roedd y beirdd yn ei charu. Canodd Dafydd ap Gwilym yn y bedwaredd ganrif ar ddeg a beirdd eraill yr Oesoedd Canol yn fynych am ei harddwch, a soniodd Lewys Glyn Cothi am y gwyrthiau a wnaed wedi ei marw.[[cite:f19a-lbs-non]]",
        "Felly roedd mam nawddsant Cymru yn santes ei hun, a’i henw’n hysbys o Geredigion a Dyfed i Gernyw a Llydaw, ac mae ei heglwysi o hyd yn sefyll yn agos at eglwysi ei mab.[[cite:ps-non]]",
    ],
)

# ---------------------------------------------------------------- Siân Phillips
ADD["person:sian-phillips"] = dict(
    en=[
        "## A Musical Home",
        "The farm girl of Tŷ Mawr grew up among music as well as words. In the second volume of her autobiography she remembered her father, who worked in the steelworks and later became a policeman, playing Bach and running a choir; her mother was a teacher who had to give up teaching when she married.[[cite:g56-guardian-sphi-2001]]",
        "The young woman from Gwaun-Cae-Gurwen who read the news for the BBC while she studied went on to win the Bancroft Gold Medal at RADA.[[cite:f19a-gov-sphi]] Swansea University, which made her an Honorary Fellow, records that she also holds an honorary doctorate of the University of Wales and is an Honorary Fellow of three colleges.[[cite:f19a-swansea-sphi]]",
        "## Mrs Ogmore-Pritchard",
        "The Wales of Dylan Thomas was never far away. In the film of Under Milk Wood in 1971 she played Mrs Ogmore-Pritchard, and the same year she was in Murphy’s War. She became a household name too on the television panel game Call My Bluff, and in 1997 she played Mam in House of America.[[cite:f19a-gov-sphi]]",
        "Many years later she came back to Under Milk Wood in the Royal National Theatre’s production with Michael Sheen.[[cite:f19a-swansea-sphi]]",
        "## A Stage Career Without End",
        "Her stage life has run through the National Theatre, the Royal Shakespeare Company, National Theatre Wales and Frantic Assembly, and she has been nominated for Olivier and Tony awards.[[cite:f19a-swansea-sphi,f19a-gov-sphi]]",
        "At eighty-one she was working with the musician Rufus Wainwright, and in March 2015 she starred in Playing for Time at Sheffield’s Crucible Theatre.[[cite:f19a-gov-sphi]] In more recent years she has played in The Chalk Garden with Edward Fox at the Theatre Royal Windsor, in Beckett’s Rockaby and Footfalls and in Gustave and George at the Jermyn Street Theatre, and in Terence Rattigan’s Separate Tables at the Theatre Royal Bath, and she has toured with Alex Jennings in It’s All Greek!.[[cite:f19a-swansea-sphi]]",
        "On television, in Doctor Who, she played Enid Meadows in 73 Yards, the story by Russell T Davies set on the Welsh coast.[[cite:g56-bbc-doctorwho-73yards]]",
        "## Honoured in Wales",
        "Wales has honoured her in its own way. She is a member of the Gorsedd of Bards, and in 2015 she won the Culture award of the St David Awards.[[cite:f19a-swansea-sphi,f19a-gov-sphi]]",
        "Swansea University notes that she is the only person to have a BAFTA Wales award in her name.[[cite:f19a-swansea-sphi]] The Siân Phillips Award, given by Cyfrwng for a special contribution to the media in Wales, went first in 2004 to Emyr Humphreys, with whom she had worked on Siwan in 1960.[[cite:g56-bbccy-sphi-gwobr]]",
        "In 2018 the BBC Audio Drama Awards gave her a lifetime achievement award, honouring a radio career that had begun in 1944, when she was eleven.[[cite:g56-bbc-sphi-2018]]",
        "She is a patron of RAFT, an Ambassador of Hospice UK and a Vice-president of the London Welsh Centre. In 2022 her two volumes of autobiography were reissued in one, and the documentary film Dame Sian at 90, made by Rondo Films, came out in both Cymraeg and English, the two languages of her life since Tŷ Mawr.[[cite:f19a-swansea-sphi]]",
    ],
    cy=[
        "## Cartref cerddorol",
        "Tyfodd merch fferm Tŷ Mawr ymysg cerddoriaeth yn ogystal â geiriau. Yn ail gyfrol ei hunangofiant cofiai ei thad, a weithiai yn y gwaith dur ac a ddaeth yn blismon wedyn, yn canu Bach ac yn arwain côr; athrawes oedd ei mam, a fu’n rhaid iddi roi’r gorau i ddysgu pan briododd.[[cite:g56-guardian-sphi-2001]]",
        "Aeth y ferch ifanc o Waun-cae-Gurwen a ddarllenai’r newyddion i’r BBC tra oedd yn astudio ymlaen i ennill Medal Aur Bancroft yn RADA.[[cite:f19a-gov-sphi]] Mae Prifysgol Abertawe, a’i gwnaeth yn Gymrawd er Anrhydedd, yn cofnodi bod ganddi hefyd ddoethuriaeth er anrhydedd Prifysgol Cymru a’i bod yn Gymrawd er Anrhydedd tri choleg.[[cite:f19a-swansea-sphi]]",
        "## Mrs Ogmore-Pritchard",
        "Nid oedd Cymru Dylan Thomas byth ymhell. Yn ffilm Under Milk Wood yn 1971 chwaraeodd Mrs Ogmore-Pritchard, a’r un flwyddyn roedd yn Murphy’s War. Daeth yn enw cyfarwydd hefyd ar y gêm banel deledu Call My Bluff, ac yn 1997 chwaraeodd Mam yn House of America.[[cite:f19a-gov-sphi]]",
        "Flynyddoedd lawer wedyn dychwelodd at Under Milk Wood yng nghynhyrchiad y Theatr Genedlaethol Frenhinol gyda Michael Sheen.[[cite:f19a-swansea-sphi]]",
        "## Gyrfa lwyfan ddiderfyn",
        "Mae ei bywyd ar y llwyfan wedi rhedeg drwy’r National Theatre, Cwmni Brenhinol Shakespeare, National Theatre Wales a Frantic Assembly, ac fe’i henwebwyd am wobrau Olivier a Tony.[[cite:f19a-swansea-sphi,f19a-gov-sphi]]",
        "Yn wyth deg un oed roedd yn gweithio gyda’r cerddor Rufus Wainwright, ac ym Mawrth 2015 serennodd yn Playing for Time yn theatr y Crucible yn Sheffield.[[cite:f19a-gov-sphi]] Yn fwy diweddar bu’n chwarae yn The Chalk Garden gydag Edward Fox yn Theatr Frenhinol Windsor, yn Rockaby a Footfalls Beckett ac yn Gustave and George yn Theatr Jermyn Street, ac yn Separate Tables Terence Rattigan yn Theatr Frenhinol Caerfaddon, ac aeth ar daith gydag Alex Jennings yn It’s All Greek!.[[cite:f19a-swansea-sphi]]",
        "Ar y teledu, yn Doctor Who, chwaraeodd Enid Meadows yn 73 Yards, stori gan Russell T Davies a osodwyd ar arfordir Cymru.[[cite:g56-bbc-doctorwho-73yards]]",
        "## Anrhydeddau yng Nghymru",
        "Mae Cymru wedi ei hanrhydeddu yn ei ffordd ei hun. Mae’n aelod o Orsedd y Beirdd, ac yn 2015 enillodd wobr Diwylliant Gwobrau Dewi Sant.[[cite:f19a-swansea-sphi,f19a-gov-sphi]]",
        "Noda Prifysgol Abertawe mai hi yw’r unig un y mae gwobr BAFTA Cymru yn dwyn ei henw.[[cite:f19a-swansea-sphi]] Aeth Gwobr Siân Phillips, a roddir gan Cyfrwng am gyfraniad arbennig i’r cyfryngau yng Nghymru, gyntaf yn 2004 i Emyr Humphreys, y bu’n cydweithio ag ef ar Siwan yn 1960.[[cite:g56-bbccy-sphi-gwobr]]",
        "Yn 2018 rhoddodd Gwobrau Drama Sain y BBC wobr cyflawniad oes iddi, i anrhydeddu gyrfa radio a ddechreuodd yn 1944, pan oedd yn un ar ddeg oed.[[cite:g56-bbc-sphi-2018]]",
        "Mae’n noddwr RAFT, yn Llysgennad Hospice UK ac yn Is-lywydd Canolfan Cymry Llundain. Yn 2022 ailgyhoeddwyd ei dwy gyfrol o hunangofiant yn un, a daeth y ffilm ddogfen Dame Sian at 90, gan Rondo Films, allan yn Gymraeg ac yn Saesneg, dwy iaith ei bywyd ers dyddiau Tŷ Mawr.[[cite:f19a-swansea-sphi]]",
    ],
)

# ---------------------------------------------------------------- Shrewsbury 1069
ADD["battle:shrewsbury1069"] = dict(
    en=[
        "## The Siege in Orderic’s Words",
        "The fullest account of the attack comes from Orderic Vitalis, whose story of these years, Lloyd notes, follows the narrative of William of Poitiers, who wrote at the time.[[cite:f19a-lloyd2-1069]]",
        "Orderic writes that the Welsh, with the men of Cheshire, laid siege to the king’s castle at Shrewsbury, aided by the townsmen under Edric, ‘a powerful and warlike man’, and other fierce English. His editor notes that the Normans called Eadric ‘le Sauvage’.[[cite:f19a-orderic-1069]]",
        "At the same time the men of Devon and Cornwall rose against Exeter. The king sent two earls, William and Brian, to relieve both places. But ‘before they reached Shrewsbury’, Orderic says, ‘the enemy had burnt the town and retired’.[[cite:f19a-orderic-1069]]",
        "So the men of Bleddyn and their allies struck their blow and were gone before the relief arrived, though the reinforcements brought by Earl William saved the castle itself.[[cite:f19a-orderic-1069,f19a-lloyd2-1069]]",
        "## The Winter March to Chester",
        "King William did not forget the Cymry. After his winter in the north he set out on another expedition, Orderic writes, ‘against the people of Chester and the Welsh, who, in addition to their other delinquencies, had lately besieged Shrewsbury’.[[cite:f19a-orderic-1069]]",
        "His own soldiers dreaded it. They feared, Orderic says, the ruggedness of the country, the severity of the winter, the lack of food ‘and the terrible fierceness of the enemy’. The soldiers of Anjou, Brittany and Maine asked to be released from his service.[[cite:f19a-orderic-1069]]",
        "The king went on all the same, by roads never before travelled by horses, across mountains, rivers and bogs, in rain mixed with hail, until he brought his army to Chester. He built a castle there, and another at Shrewsbury on his way back, and left strong garrisons in both.[[cite:f19a-orderic-1069]]",
        "## A New Earl at Shrewsbury",
        "Shrewsbury was now to be a Norman stronghold facing Wales. King William gave the earldom of Shrewsbury to Roger de Montgomery, and Roger gave the command of the town to Warin the Bald, ‘a man of small stature but great courage’.[[cite:f19a-orderic-1069]]",
        "The new earldom soon turned its strength on the Cymry. In 1073 and 1074, Lloyd writes, Ceredigion was ravaged by the men of the earl of Shrewsbury, who came down upon it from the mountains of Arwystli.[[cite:f19a-lloyd2-1069]]",
        "In the south the same years saw Gwent fall to William fitz Osbern, who pushed on from Monmouth and Chepstow as far as the Usk. But he was slain in battle in Flanders on 20 February 1071, and his son Roger lost everything after a plot against the king in 1075.[[cite:f19a-lloyd2-1069]]",
        "## A New Generation",
        "So, Lloyd wrote, the men of the first struggle along the March gave place to a new generation. Bleddyn ap Cynfyn, whose men had fought at Shrewsbury, was the last of them to leave the stage: he was slain in 1075 by Rhys ab Owain and the uchelwyr of Ystrad Tywi.[[cite:f19a-lloyd2-1069]]",
        "He had ruled for twelve years, defended his crown in the battle of Mechain, and stood against the growth of Norman power in the west. After the rising that ended at Shrewsbury, Wales met the Normans, in Lloyd’s words, ‘henceforth entirely upon its own resources’.[[cite:f19a-lloyd2-1069]]",
    ],
    cy=[
        "## Y gwarchae yng ngeiriau Orderic",
        "Daw’r hanes llawnaf am yr ymosodiad gan Orderic Vitalis, y mae ei hanes am y blynyddoedd hyn, medd Lloyd, yn dilyn hanes William o Poitiers, a ysgrifennai ar y pryd.[[cite:f19a-lloyd2-1069]]",
        "Adrodda Orderic i’r Cymry, gyda gwŷr swydd Gaer, warchae ar gastell y brenin yn Amwythig, gyda chymorth trefwyr dan Edric, gŵr grymus a rhyfelgar, a Saeson ffyrnig eraill. Noda ei olygydd mai ‘le Sauvage’ oedd enw’r Normaniaid ar Edric.[[cite:f19a-orderic-1069]]",
        "Yr un pryd cododd gwŷr Dyfnaint a Chernyw yn erbyn Caerwysg. Anfonodd y brenin ddau iarll, William a Brian, i achub y ddau le. Ond cyn iddynt gyrraedd Amwythig, medd Orderic, roedd y gelyn wedi llosgi’r dref a chilio.[[cite:f19a-orderic-1069]]",
        "Felly trawodd gwŷr Bleddyn a’u cynghreiriaid eu hergyd a mynd cyn i’r cymorth gyrraedd, er i’r atgyfnerthion a ddaeth gyda’r Iarll William achub y castell ei hun.[[cite:f19a-orderic-1069,f19a-lloyd2-1069]]",
        "## Ymdaith y gaeaf i Gaer",
        "Nid anghofiodd y Brenin William y Cymry. Wedi ei aeaf yn y gogledd cychwynnodd ar gyrch arall, medd Orderic, yn erbyn gwŷr Caer a’r Cymry, a oedd, ar ben eu troseddau eraill, wedi gwarchae ar Amwythig yn ddiweddar.[[cite:f19a-orderic-1069]]",
        "Roedd ei filwyr ei hun yn ei ofni. Ofnent, medd Orderic, erwinder y wlad, gerwinder y gaeaf, prinder bwyd a ffyrnigrwydd ofnadwy’r gelyn. Gofynnodd milwyr Anjou, Llydaw a Maine am gael eu rhyddhau o’i wasanaeth.[[cite:f19a-orderic-1069]]",
        "Aeth y brenin ymlaen er hynny, ar hyd ffyrdd na theithiodd ceffyl arnynt erioed, dros fynyddoedd, afonydd a chorsydd, mewn glaw a chenllysg, nes dod â’i fyddin i Gaer. Cododd gastell yno, ac un arall yn Amwythig ar ei ffordd yn ôl, a gadael garsiynau cryf yn y ddau.[[cite:f19a-orderic-1069]]",
        "## Iarll newydd yn Amwythig",
        "Bellach roedd Amwythig i fod yn gadarnle Normanaidd yn wynebu Cymru. Rhoddodd y Brenin William iarllaeth Amwythig i Roger de Montgomery, a rhoddodd Roger ofal y dref i Warin Foel, gŵr bychan o gorff ond dewr iawn.[[cite:f19a-orderic-1069]]",
        "Buan y trodd yr iarllaeth newydd ei nerth yn erbyn y Cymry. Yn 1073 ac 1074, medd Lloyd, anrheithiwyd Ceredigion gan wŷr iarll Amwythig, a ddaeth i lawr arni o fynyddoedd Arwystli.[[cite:f19a-lloyd2-1069]]",
        "Yn y de gwelodd yr un blynyddoedd Went yn syrthio i William fitz Osbern, a wthiodd ymlaen o Drefynwy a Chas-gwent hyd at Wysg. Ond fe’i lladdwyd mewn brwydr yn Fflandrys ar 20 Chwefror 1071, a chollodd ei fab Roger y cyfan wedi cynllwyn yn erbyn y brenin yn 1075.[[cite:f19a-lloyd2-1069]]",
        "## Cenhedlaeth newydd",
        "Felly, ysgrifennodd Lloyd, rhoes gwŷr y frwydr gyntaf ar y Mers eu lle i genhedlaeth newydd. Bleddyn ap Cynfyn, yr ymladdodd ei wŷr yn Amwythig, oedd yr olaf ohonynt i adael y llwyfan: fe’i lladdwyd yn 1075 gan Rys ab Owain ac uchelwyr Ystrad Tywi.[[cite:f19a-lloyd2-1069]]",
        "Bu’n teyrnasu am ddeuddeng mlynedd, amddiffynnodd ei goron ym mrwydr Mechain, a safodd yn erbyn twf grym y Normaniaid yn y gorllewin. Wedi’r gwrthryfel a ddaeth i ben yn Amwythig, wynebodd Cymru’r Normaniaid, yn ôl Lloyd, yn llwyr ar ei hadnoddau ei hun o hynny allan.[[cite:f19a-lloyd2-1069]]",
    ],
)

# ---------------------------------------------------------------- Einion Frenin
ADD["person:einion-frenin"] = dict(
    en=[
        "## His Brother Seiriol",
        "Of Einion’s brothers, the best remembered is Seiriol, the saint Einion set over Penmon. In Môn he was called Seiriol Wyn, Seiriol the Fair, and his well under a rock at Penmon was still visited when Baring-Gould and Fisher wrote.[[cite:g62-lbs-seiriol]]",
        "Seiriol used to withdraw to Ynys Seiriol, Puffin Island, where the ruins of his church stand, and where Maelgwn Gwynedd was buried in AD 547. He and Cybi of Caergybi were close friends, and met at their wells at Clorach, midway between Penmon and Holyhead.[[cite:g62-lbs-seiriol]]",
        "The côr that Einion founded became one of the great schools of Gwynedd. A manuscript in the Iolo collection says that Côr Seiriol and Côr Beuno were the most famous for learning in Gwynedd, and that even the men of Llychlyn, the Norse settlers, came to Côr Seiriol to gain knowledge.[[cite:f18b-lbs4-seiriol]] Llywelyn the Great refounded the priory at Penmon in 1221.[[cite:g62-lbs-seiriol]]",
        "## Enlli, the Island of the Saints",
        "Einion’s other great gift was Enlli. Cadfan, whom he called from Tywyn, had come into Wales from Armorica at the head of a large company of saints, among them Padarn, Tydecho, Tanwg, Tegai, Trillo, Baglan and many more.[[cite:g62-lbs-cadfan]]",
        "Under Cadfan as its first abbot, Enlli became the isle of the saints, where twenty thousand saints are said to lie, and three pilgrimages there were held equal to one to Rome.[[cite:g62-lbs-cadfan]]",
        "## The Tower of 1534",
        "The church Einion founded at Llanengan stands today much as it was rebuilt in the sixteenth century. Cadw records that the old church, known from the thirteenth century, was remodelled between 1520 and 1534 as the nave of the present building, with a south aisle of the same size beside it, and that the west tower was added in 1534.[[cite:f19a-cadw-llanengan]]",
        "The worn Latin inscription across the tower is said to read that the tower was built in honour of Saint Einion, king of Wales and apostle of the Scots, in the year of the Lord 1534.[[cite:f19a-cadw-llanengan]]",
        "Inside are two superb screens of about 1530, one still with its rood loft, carved with water-leaf, fleur-de-lys, rose and vine, and six stalls with carved lions on their bench ends. F. H. Crossley saw likenesses between them and the screen at Llanegryn, and they are said to have come from Cymer Abbey.[[cite:f19a-cadw-llanengan]]",
        "Leland, who came in the 1530s, found that it had lately been a great pilgrimage church, and Cadw lists it in the first grade as a complete medieval church of outstanding interest.[[cite:f19a-cadw-llanengan]]",
        "## The Islands of Tudwal",
        "Einion’s parish runs down to the sea. St Tudwal’s Islands, East and West, lie off the south coast of Llŷn in the parish of Llanengan, and on the eastern island stood a small chapel of Tudwal, named in the taxation of 1291 as the church of the prior of Ynys Tudwal. Ffynnon Dudwal, on Penrhyn in Llanengan, was a spring of crystal water.[[cite:g63-lbs-tudwal]]",
        "So from Penmon in the east of Môn to Enlli off the tip of Llŷn, the holy places of north-west Wales keep the memory of the king who gave them their beginning.[[cite:sp-einion-lbs]]",
    ],
    cy=[
        "## Ei frawd Seiriol",
        "O frodyr Einion, yr un a gofir orau yw Seiriol, y sant a osododd Einion dros Benmon. Ym Môn fe’i gelwid yn Seiriol Wyn, ac roedd pobl yn dal i gyrchu at ei ffynnon dan graig ym Mhenmon pan ysgrifennai Baring-Gould a Fisher.[[cite:g62-lbs-seiriol]]",
        "Byddai Seiriol yn encilio i Ynys Seiriol, lle saif adfeilion ei eglwys, ac yno y claddwyd Maelgwn Gwynedd yn 547 OC. Roedd ef a Chybi o Gaergybi yn gyfeillion mynwesol, a byddent yn cwrdd wrth eu ffynhonnau yng Nghlorach, hanner ffordd rhwng Penmon a Chaergybi.[[cite:g62-lbs-seiriol]]",
        "Daeth y côr a sefydlodd Einion yn un o ysgolion mawr Gwynedd. Dywed llawysgrif yng nghasgliad Iolo mai Côr Seiriol a Chôr Beuno oedd yr enwocaf am ddysg yng Ngwynedd, ac y deuai hyd yn oed gwŷr Llychlyn, y gwladychwyr o’r Gogledd, i Gôr Seiriol i ennill gwybodaeth.[[cite:f18b-lbs4-seiriol]] Ailsefydlodd Llywelyn Fawr y priordy ym Mhenmon yn 1221.[[cite:g62-lbs-seiriol]]",
        "## Enlli, ynys y saint",
        "Rhodd fawr arall Einion oedd Enlli. Daethai Cadfan, a alwodd ef o Dywyn, i Gymru o Lydaw ar ben cwmni mawr o saint, yn eu plith Padarn, Tydecho, Tanwg, Tegai, Trillo, Baglan a llawer mwy.[[cite:g62-lbs-cadfan]]",
        "Dan Gadfan yn abad cyntaf, daeth Enlli yn ynys y saint, lle dywedir bod ugain mil o saint yn gorwedd, a chyfrifid tair pererindod yno yn gyfwerth ag un i Rufain.[[cite:g62-lbs-cadfan]]",
        "## Tŵr 1534",
        "Saif yr eglwys a sefydlodd Einion yn Llanengan heddiw yn debyg iawn i’r modd yr ailgodwyd hi yn yr unfed ganrif ar bymtheg. Mae Cadw yn cofnodi i’r hen eglwys, a adwaenir o’r drydedd ganrif ar ddeg, gael ei hailwampio rhwng 1520 a 1534 yn gorff i’r eglwys bresennol, ag eil ddeheuol o’r un maint wrth ei hochr, ac i’r tŵr gorllewinol gael ei ychwanegu yn 1534.[[cite:f19a-cadw-llanengan]]",
        "Dywedir bod yr arysgrif Ladin dreuliedig ar draws y tŵr yn dweud i’r tŵr gael ei godi er anrhydedd i Sant Einion, brenin Cymru ac apostol yr Albanwyr, ym mlwyddyn yr Arglwydd 1534.[[cite:f19a-cadw-llanengan]]",
        "Y tu mewn mae dwy sgrin wych o tua 1530, ac un ohonynt â’i llofft grog o hyd, wedi’u cerfio â dail dŵr, fleur-de-lys, rhosyn a gwinwydden, a chwe sedd gôr â llewod wedi’u cerfio ar bennau’r meinciau. Gwelai F. H. Crossley debygrwydd rhyngddynt a sgrin Llanegryn, a dywedir iddynt ddod o Abaty Cymer.[[cite:f19a-cadw-llanengan]]",
        "Gwelodd Leland, a ddaeth yno yn y 1530au, iddi fod yn eglwys bererindod fawr yn ddiweddar, ac mae Cadw yn ei rhestru yn y radd gyntaf fel eglwys ganoloesol gyflawn o ddiddordeb eithriadol.[[cite:f19a-cadw-llanengan]]",
        "## Ynysoedd Tudwal",
        "Mae plwyf Einion yn ymestyn at y môr. Gorwedd Ynysoedd Tudwal, y Ddwyreiniol a’r Orllewinol, oddi ar arfordir deheuol Llŷn ym mhlwyf Llanengan, ac ar yr ynys ddwyreiniol safai capel bach i Dudwal, a enwir yn nhrethiad 1291 yn eglwys prior Ynys Tudwal. Ffynnon o ddŵr gloyw oedd Ffynnon Dudwal, ar y Penrhyn yn Llanengan.[[cite:g63-lbs-tudwal]]",
        "Felly o Benmon yn nwyrain Môn i Enlli oddi ar flaen Llŷn, mae mannau sanctaidd gogledd-orllewin Cymru yn cadw cof am y brenin a roddodd iddynt eu dechrau.[[cite:sp-einion-lbs]]",
    ],
)

# ---------------------------------------------------------------- Gwynog
ADD["person:gwynog"] = dict(
    en=[
        "## The Son of Gildas",
        "Gwynog’s father was one of the most famous Britons of his age. Gildas, son of Caw, knew Finnian of Clonard, Gwynog’s own teacher, who wrote to him about a code of penance. In AD 565, his Life says, King Ainmire called him to Ireland to restore religion there, and he went through all its lands restoring the churches and building monasteries.[[cite:g28-bg-gildas]]",
        "At his own last request his body was laid in a boat and given to the waves. On 11 May a body came ashore at Crouesty, by Arzon in Brittany, and the monks of Rhuys buried it in their church. His day is 29 January.[[cite:g28-bg-gildas]]",
        "## Finnian and the Great Mortality",
        "Finnian, with whom Gwynog sailed to Ireland, had spent many years studying in Britain and made a friend of Cadog, who built a chapel in his honour near Llancarfan.[[cite:lr2-lbs-cadoc]]",
        "The Annals of Ulster record that Finnian of Clonard died in the great mortality of AD 549, together with Colum of Terryglass.[[cite:dv-au]] By then his British pupil had his own foundation at Kilglin in Meath, where the Irish kept his day as Genoc and Mogenoc.[[cite:sp-gwynog-lbs]]",
        "## The Church Under Allt Wnog",
        "Gwynog’s church at Llanwnog is old. It is named in the Norwich Taxation of 1254 as ‘capella de Lanwennic’, and its once round churchyard points to an early medieval beginning; it is said to have been founded in the sixth century as a daughter church of Llandinam.[[cite:f19a-cpat-llanwnog]]",
        "The building of today is mainly of the fifteenth century. It is one long cell of nave and chancel, restored in 1863 by R. K. Penson, with a timber bell turret over its west end, and some of its red sandstone is said to have been brought from the Roman site at Caersws.[[cite:f19a-cadw-llanwnog,f19a-cpat-llanwnog]]",
        "Its great treasure is a rood screen and loft of the late fifteenth century, the best to survive in Montgomeryshire, carved with flowing leaves and dragon-like creatures, and reached by fourteen heavy timber steps set into the north wall.[[cite:f19a-cadw-llanwnog]]",
        "In its north window, put together again after a bomb broke it, is the old glass of the bishop with Gwynog’s name. In the churchyard lies John Ceiriog Hughes, the lyric poet, who managed the Van Railway at Caersws.[[cite:f19a-cadw-llanwnog]]",
        "## Caersws and the Roman Roads",
        "The ground Gwynog chose had mattered long before him. Lloyd counts Caersws among the Roman forts that guarded the Ordovices of mid-Wales, the land that became the Powys of a later age.[[cite:g43-lloyd-ordovices]] Roman roads ran from Caersws east to the Gaer near Montgomery and north towards Chester.[[cite:f15c-lewis-newtown,f1b-lewis-llanfihangel]]",
        "So the son of Gildas set his church on the sunny hillside above a crossroads of the old world, looking down on the place where three rivers meet to form the Severn.[[cite:sp-gwynog-lbs]]",
    ],
    cy=[
        "## Mab Gildas",
        "Roedd tad Gwynog yn un o Frythoniaid enwocaf ei oes. Adwaenai Gildas fab Caw Ffinian o Clonard, athro Gwynog ei hun, a ysgrifennodd ato am god penyd. Yn 565 OC, medd ei Fuchedd, galwodd y Brenin Ainmire ef i Iwerddon i adfer crefydd yno, ac aeth drwy ei holl diroedd yn adfer yr eglwysi ac yn codi mynachlogydd.[[cite:g28-bg-gildas]]",
        "Ar ei gais olaf ei hun gosodwyd ei gorff mewn cwch a’i roi i’r tonnau. Ar 11 Mai daeth corff i’r lan yn Crouesty, ger Arzon yn Llydaw, a chladdodd mynaich Rhuys ef yn eu heglwys. Ei ddydd yw 29 Ionawr.[[cite:g28-bg-gildas]]",
        "## Ffinian a’r Farwolaeth Fawr",
        "Roedd Ffinian, yr hwyliodd Gwynog gydag ef i Iwerddon, wedi treulio blynyddoedd lawer yn astudio ym Mhrydain ac wedi gwneud cyfaill o Gadog, a gododd gapel er anrhydedd iddo ger Llancarfan.[[cite:lr2-lbs-cadoc]]",
        "Mae Annalau Ulster yn cofnodi i Ffinian o Clonard farw yn y farwolaeth fawr yn 549 OC, ynghyd â Colum o Terryglass.[[cite:dv-au]] Erbyn hynny roedd gan ei ddisgybl o Frython ei sefydliad ei hun yn Kilglin ym Meath, lle cadwai’r Gwyddelod ei ddydd fel Genoc a Mogenoc.[[cite:sp-gwynog-lbs]]",
        "## Yr eglwys dan Allt Wnog",
        "Mae eglwys Gwynog yn Llanwnog yn hen. Fe’i henwir yn Nhrethiad Norwich 1254 fel ‘capella de Lanwennic’, ac mae ei mynwent a fu unwaith yn grwn yn awgrymu dechreuad yn yr Oesoedd Canol cynnar; dywedir iddi gael ei sefydlu yn y chweched ganrif yn ferch eglwys i Landinam.[[cite:f19a-cpat-llanwnog]]",
        "O’r bymthegfed ganrif yn bennaf y mae’r adeilad heddiw. Un gell hir ydyw, o gorff a changell, a adferwyd yn 1863 gan R. K. Penson, â thyred clychau pren dros ei phen gorllewinol, a dywedir i rai o’i cherrig tywodfaen coch ddod o’r safle Rhufeinig yng Nghaersŵs.[[cite:f19a-cadw-llanwnog,f19a-cpat-llanwnog]]",
        "Ei thrysor mawr yw croglen a llofft o ddiwedd y bymthegfed ganrif, y gorau sydd wedi goroesi ym Maldwyn, wedi’u cerfio â dail troellog a chreaduriaid tebyg i ddreigiau, a gyrhaeddir gan bedwar gris ar ddeg o bren trwm wedi’u gosod yn y mur gogleddol.[[cite:f19a-cadw-llanwnog]]",
        "Yn ei ffenestr ogleddol, wedi’i hail-osod wedi i fom ei chwalu, mae hen wydr yr esgob ag enw Gwynog arno. Yn y fynwent gorwedd John Ceiriog Hughes, y bardd telynegol, a fu’n rheoli Rheilffordd y Fan yng Nghaersŵs.[[cite:f19a-cadw-llanwnog]]",
        "## Caersŵs a’r ffyrdd Rhufeinig",
        "Bu’r tir a ddewisodd Gwynog yn bwysig ymhell cyn ei amser. Mae Lloyd yn cyfrif Caersŵs ymhlith y caerau Rhufeinig a warchodai Ordoficiaid canolbarth Cymru, y wlad a ddaeth yn Bowys oes ddiweddarach.[[cite:g43-lloyd-ordovices]] Rhedai ffyrdd Rhufeinig o Gaersŵs tua’r dwyrain i’r Gaer ger Trefaldwyn a thua’r gogledd am Gaer.[[cite:f15c-lewis-newtown,f1b-lewis-llanfihangel]]",
        "Felly gosododd mab Gildas ei eglwys ar y llethr heulog uwchben croesffordd yr hen fyd, yn edrych i lawr ar y fan lle cyferfydd tair afon i ffurfio Hafren.[[cite:sp-gwynog-lbs]]",
    ],
)

# ---------------------------------------------------------------- The arrow at Henry I
ADD["battle:henry1121"] = dict(
    en=[
        "## The Raids on Cheshire",
        "The raids that drew Henry into Powys were remembered in England too. Simeon of Durham wrote of ‘sons of the king of the Welsh’ and of two castles burnt. Lloyd thought these were Gruffudd and Hywel, sons of Maredudd, and that the castles stood not far from Maelor.[[cite:f19a-lloyd2-powys]]",
        "In Chester the drowned earl was followed by his cousin, Ranulf of Bayeux, known as ‘le Meschin’, the younger, who was raised to the earldom in 1121.[[cite:f19a-lloyd2-powys]]",
        "## The King Had Come Before",
        "Henry already knew the road into Wales. In 1114 he had led a great expedition against Gruffudd ap Cynan of Gwynedd, after Earl Richard of Chester complained that Gruffudd took in fugitive vassals of his from Rhos.[[cite:f19a-lloyd2-powys]]",
        "That army came in three columns: the Normans of Deheubarth, with men of Devon and Cornwall, from the south, to meet the king at Mur y Castell near Trawsfynydd; the king himself by the old Roman road across the Berwyn; and King Alexander I of Scotland with Earl Richard from Chester along the coast.[[cite:f19a-lloyd2-powys]]",
        "Then too there was no fighting. Maredudd ap Bleddyn made his peace with the king, Owain ap Cadwgan took to the mountains of the west, and Gruffudd paid a heavy fine but lost no land.[[cite:f19a-lloyd2-powys]] Lloyd believed that campaign left so deep a mark on Gruffudd that seven years later he could not be persuaded to take up arms again against so mighty a king.[[cite:f19a-lloyd2-powys]]",
        "## The Voice of Powys",
        "The story of the arrow comes to us from Brut y Tywysogion, and Lloyd notes that all through the reign of Henry I the Brut takes the standpoint of Powys. Its chronicler told how one of Maredudd’s young men struck the king near the heart, his mail alone saving him, and made merry over the king’s alarm.[[cite:f19a-lloyd2-powys]]",
        "William of Malmesbury, writing in England, put a different face on it: Henry, he said, was sure the shaft had come from a traitor in his own army.[[cite:f19a-lloyd2-powys]] The two accounts agree on the one thing that mattered to Powys: an arrow struck the king, and the king went home.[[cite:f19a-lloyd2-powys]]",
        "## The Defender of Powys",
        "Maredudd’s house held firm in the years after the arrow. His nephew Einion ap Cadwgan, who stood with him in 1121, had won Meirionydd for Powys in 1116, when he and Gruffudd ap Maredudd destroyed the new castle Uchtryd ab Edwin was building at Cymer, where the Wnion meets the Mawddach. Einion governed Meirionydd for seven years, until his death in 1123.[[cite:f19a-lloyd2-powys]]",
        "Maredudd himself outlived all the younger men of his house and died in 1132 lord of the whole land of Powys. The Welsh annals called him ‘dux Powisorum’, the leader of the men of Powys.[[cite:f19a-lloyd2-powys]]",
        "When King Henry died, three years later, Lloyd wrote that everywhere the foreign yoke was cast off, and that a new spirit of daring and independence seemed to seize the Cymry from one end of Wales to the other.[[cite:f19a-lloyd2-powys]]",
    ],
    cy=[
        "## Y cyrchoedd ar swydd Gaer",
        "Cofid am y cyrchoedd a dynnodd Harri i Bowys yn Lloegr hefyd. Ysgrifennodd Simeon o Durham am feibion brenin y Cymry ac am ddau gastell a losgwyd. Tybiai Lloyd mai Gruffudd a Hywel, meibion Maredudd, oedd y rhain, ac nad oedd y cestyll ymhell o Faelor.[[cite:f19a-lloyd2-powys]]",
        "Yng Nghaer dilynwyd yr iarll a foddwyd gan ei gefnder, Ranulf o Bayeux, a elwid yn ‘le Meschin’, yr ieuengaf, a wnaed yn iarll yn 1121.[[cite:f19a-lloyd2-powys]]",
        "## Bu’r brenin yma o’r blaen",
        "Roedd Harri eisoes yn adnabod y ffordd i Gymru. Yn 1114 arweiniodd gyrch mawr yn erbyn Gruffudd ap Cynan o Wynedd, wedi i’r Iarll Richard o Gaer gwyno fod Gruffudd yn croesawu deiliaid iddo a ffoesai o Ros.[[cite:f19a-lloyd2-powys]]",
        "Daeth y fyddin honno mewn tair colofn: Normaniaid Deheubarth, gyda gwŷr Dyfnaint a Chernyw, o’r de, i gwrdd â’r brenin ym Mur y Castell ger Trawsfynydd; y brenin ei hun ar hyd yr hen ffordd Rufeinig dros y Berwyn; a’r Brenin Alexander I o’r Alban gyda’r Iarll Richard o Gaer ar hyd yr arfordir.[[cite:f19a-lloyd2-powys]]",
        "Bryd hynny hefyd ni fu ymladd. Gwnaeth Maredudd ap Bleddyn heddwch â’r brenin, aeth Owain ap Cadwgan i fynyddoedd y gorllewin, a thalodd Gruffudd ddirwy drom ond ni chollodd dir.[[cite:f19a-lloyd2-powys]] Credai Lloyd i’r ymgyrch honno adael y fath ôl ar Ruffudd fel na ellid ei berswadio saith mlynedd yn ddiweddarach i godi arfau eto yn erbyn brenin mor nerthol.[[cite:f19a-lloyd2-powys]]",
        "## Llais Powys",
        "O Frut y Tywysogion y daw hanes y saeth, a noda Lloyd fod y Brut drwy gydol teyrnasiad Harri I yn sefyll o safbwynt Powys. Adroddodd ei groniclydd sut y trawodd un o lanciau Maredudd y brenin ger ei galon, a’i lurig yn unig yn ei arbed, a gwnaeth hwyl am ddychryn y brenin.[[cite:f19a-lloyd2-powys]]",
        "Rhoddodd William o Malmesbury, a ysgrifennai yn Lloegr, wedd wahanol ar y peth: roedd Harri, meddai, yn sicr i’r saeth ddod gan fradwr yn ei fyddin ei hun.[[cite:f19a-lloyd2-powys]] Mae’r ddau hanes yn cytuno ar yr un peth a oedd o bwys i Bowys: trawodd saeth y brenin, ac aeth y brenin adref.[[cite:f19a-lloyd2-powys]]",
        "## Amddiffynnydd Powys",
        "Safodd tŷ Maredudd yn gadarn yn y blynyddoedd wedi’r saeth. Roedd ei nai Einion ap Cadwgan, a safodd gydag ef yn 1121, wedi ennill Meirionnydd i Bowys yn 1116, pan ddinistriodd ef a Gruffudd ap Maredudd y castell newydd a godai Uchtryd ab Edwin yng Nghymer, lle cyferfydd Wnion a Mawddach. Llywodraethodd Einion Feirionnydd am saith mlynedd, hyd ei farw yn 1123.[[cite:f19a-lloyd2-powys]]",
        "Goroesodd Maredudd ei hun holl wŷr iau ei dŷ a bu farw yn 1132 yn arglwydd holl wlad Powys. Galwodd yr annalau Cymreig ef yn ‘dux Powisorum’, arweinydd gwŷr Powys.[[cite:f19a-lloyd2-powys]]",
        "Pan fu farw’r Brenin Harri, dair blynedd yn ddiweddarach, ysgrifennodd Lloyd i’r iau estron gael ei bwrw ymaith ym mhobman, ac i ysbryd newydd o fentro ac annibyniaeth fel petai’n cydio yn y Cymry o un pen i Gymru i’r llall.[[cite:f19a-lloyd2-powys]]",
    ],
)

# ---------------------------------------------------------------- Tommy Cooper
ADD["person:tommy-cooper"] = dict(
    en=[
        "## The Man Himself",
        "On stage Tommy Cooper filled the room. He stood six feet five inches tall, and his career as one of the nation’s favourite comedians lasted thirty years.[[cite:f19a-ctc-cooper]]",
        "Behind the happy chaos lay hard work. His papers, now in the Victoria and Albert Museum, include the file in which he sorted his jokes alphabetically into dozens of categories.[[cite:g56-bbc-cooper-va]] A programme made for his hundredth birthday, in which Lenny Henry went through the BBC archives, showed again that the tricks that went wrong were all an act, for he was a master magician.[[cite:g56-bbc-cooper-atbbc]]",
        "Tudor Jones, chairman of the Tommy Cooper Society, called him ‘timeless’: his material was never about current affairs ‘but about the human condition’, and with Tommy ‘the joke was always on him’. He was, Jones said, a family entertainer whom the whole family could watch together.[[cite:f19a-obs-cooper]]",
        "## The Tommy Cooper Society",
        "Caerphilly never forgot its son. In 2002 Angus Donaldson, a councillor for Bedwas, Trethomas and Machen, first raised the idea of a statue of Tommy in the town, and put up fliers around the town centre calling a meeting about it. From that meeting the Tommy Cooper Society was founded in 2003.[[cite:f19a-obs-cooper]]",
        "The society raised the money and asked the sculptor James Done to make the statue.[[cite:f19a-obs-cooper]] His nine-foot bronze, on a four-foot plinth opposite the castle, shows Tommy in his fez, and it was unveiled in 2008 by Sir Anthony Hopkins, with Tommy’s first cousin Bet beside him.[[cite:t3c-bbc-cooper]] It stands on The Twyn, in the heart of the town.[[cite:f19a-ctc-cooper]]",
        "## Tommy’s Ticker",
        "The society did not stop at the statue. In 2014, thirty years after his death, it began its Tommy’s Ticker campaign to buy heart defibrillators for the people of the borough, at about £1,500 each.[[cite:f19a-obs-cooper]]",
        "By 2021 it had paid for thirteen, set up across Caerphilly County Borough at places such as Caerphilly Castle, Bedwas Workmen’s Hall, Blackwood Miners’ Institute and Aber Valley YMCA. Every year it holds a birthday lunch in his memory at Ystrad Mynach College.[[cite:f19a-obs-cooper]]",
        "## A Hundred Years On",
        "On 19 March 2021, a hundred years after his birth in Llwyn Onn Street, near Energlyn, birthday bunting was hung on his statue in Caerphilly. The pandemic put off the society’s celebrations to the next year, which its chairman called Tommy’s ‘Centenary plus one’.[[cite:f19a-obs-cooper]]",
        "His Welsh roots showed even in his London home. At his house in Chiswick, where he lived from 1955 until 1984, dragons in his rockery recalled the land of his birth.[[cite:g56-eh-cooper]] A plaque marks the house in Caerphilly where he was born,[[cite:g56-bbc-cooper-2004]] and the tall man in the fez stands in bronze in the town he always counted his own.[[cite:g56-bbc-cooper-statue]]",
    ],
    cy=[
        "## Y dyn ei hun",
        "Ar y llwyfan llenwai Tommy Cooper yr ystafell. Roedd yn chwe throedfedd a phum modfedd o daldra, a pharhaodd ei yrfa fel un o hoff ddigrifwyr y genedl am ddeng mlynedd ar hugain.[[cite:f19a-ctc-cooper]]",
        "Y tu ôl i’r anhrefn hapus roedd gwaith caled. Mae ei bapurau, sydd bellach yn Amgueddfa Victoria ac Albert, yn cynnwys y ffeil lle trefnodd ei jôcs yn ôl yr wyddor mewn dwsinau o gategorïau.[[cite:g56-bbc-cooper-va]] Dangosodd rhaglen a wnaed ar gyfer ei ganfed pen-blwydd, lle bu Lenny Henry yn chwilio archifau’r BBC, unwaith eto mai act oedd y triciau a âi o chwith, oherwydd roedd yn gonsuriwr medrus dros ben.[[cite:g56-bbc-cooper-atbbc]]",
        "Galwodd Tudor Jones, cadeirydd Cymdeithas Tommy Cooper, ef yn oesol: nid materion y dydd oedd ei ddeunydd ond y cyflwr dynol, a gyda Tommy roedd y jôc bob amser arno ef ei hun. Roedd, meddai Jones, yn ddiddanwr y gallai’r teulu cyfan ei wylio gyda’i gilydd.[[cite:f19a-obs-cooper]]",
        "## Cymdeithas Tommy Cooper",
        "Nid anghofiodd Caerffili ei mab erioed. Yn 2002 cododd Angus Donaldson, cynghorydd dros Fedwas, Tretomos a Machen, y syniad o gerflun o Tommy yn y dref, a gosod taflenni o amgylch canol y dref yn galw cyfarfod amdano. O’r cyfarfod hwnnw sefydlwyd Cymdeithas Tommy Cooper yn 2003.[[cite:f19a-obs-cooper]]",
        "Codwyd yr arian gan y gymdeithas a gofynnwyd i’r cerflunydd James Done wneud y cerflun.[[cite:f19a-obs-cooper]] Mae ei efydd naw troedfedd, ar blinth pedair troedfedd gyferbyn â’r castell, yn dangos Tommy yn ei ffez, ac fe’i dadorchuddiwyd yn 2008 gan Syr Anthony Hopkins, gyda Bet, cyfnither gyntaf Tommy, wrth ei ochr.[[cite:t3c-bbc-cooper]] Saif ar y Twyn, yng nghalon y dref.[[cite:f19a-ctc-cooper]]",
        "## Tommy’s Ticker",
        "Ni safodd y gymdeithas wrth y cerflun. Yn 2014, ddeng mlynedd ar hugain wedi ei farw, dechreuodd ei hymgyrch Tommy’s Ticker i brynu diffibrilwyr calon i bobl y fwrdeistref, am tua £1,500 yr un.[[cite:f19a-obs-cooper]]",
        "Erbyn 2021 roedd wedi talu am dri ar ddeg, a osodwyd ar draws Bwrdeistref Sirol Caerffili mewn lleoedd fel Castell Caerffili, Neuadd y Gweithwyr Bedwas, Sefydliad y Glowyr y Coed-duon ac YMCA Cwm Aber. Bob blwyddyn mae’n cynnal cinio pen-blwydd er cof amdano yng Ngholeg Ystrad Mynach.[[cite:f19a-obs-cooper]]",
        "## Can mlynedd yn ddiweddarach",
        "Ar 19 Mawrth 2021, gan mlynedd wedi ei eni yn Stryd Llwyn Onn, ger Energlyn, crogwyd baneri pen-blwydd ar ei gerflun yng Nghaerffili. Gohiriodd y pandemig ddathliadau’r gymdeithas tan y flwyddyn wedyn, a alwodd ei chadeirydd yn flwyddyn ‘Canmlwyddiant a mwy’ Tommy.[[cite:f19a-obs-cooper]]",
        "Dangosai ei wreiddiau Cymreig hyd yn oed yn ei gartref yn Llundain. Yn ei dŷ yn Chiswick, lle bu’n byw o 1955 hyd 1984, roedd dreigiau yn ei ardd greigiau yn cofio gwlad ei eni.[[cite:g56-eh-cooper]] Mae plac yn nodi’r tŷ yng Nghaerffili lle’i ganed,[[cite:g56-bbc-cooper-2004]] ac mae’r dyn tal yn y ffez yn sefyll mewn efydd yn y dref a gyfrifai bob amser yn dref iddo’i hun.[[cite:g56-bbc-cooper-statue]]",
    ],
)

# ---------------------------------------------------------------- Llys Rhosyr
ADD["place:llysrhosyr"] = dict(
    en=[
        "## The People of the Maerdref",
        "A llys did not stand alone. Around it lay the maerdref, the prince’s own township, and Thomas Pennant, in his Tours in Wales, described how the manor of Rhosyr was shared out.[[cite:bm-pennant-newborough]]",
        "Part was held by the officers of the prince’s household; part by the maerdrefwyr, who looked after the prince’s demesne; and part by the garddwyr, who held small plots called gerddi. Beside them were eight gafaelion held by free men, whose descendants still held them in Pennant’s day.[[cite:bm-pennant-newborough]]",
        "Rhosyr was the seat of justice for the whole commote of Menai, Pennant wrote, and it stayed so long after it came under English rule.[[cite:bm-pennant-newborough]]",
        "## A Sister Court at Aber",
        "Rhosyr was one court among several. Across the Menai at Abergwyngregyn, a dig in 1993 found the hall of another chief residence of the princes of Gwynedd at the foot of the castle mound, with a cross-wing at either end, 11.2 metres by 8 metres inside.[[cite:ct-coflein-aber-llys]]",
        "Like Rhosyr, Aber was kept up after the conquest: repairs to it are recorded in 1289 and 1303, and its remains could still be seen early in the sixteenth century.[[cite:ct-coflein-aber-llys]]",
        "## The Last Years of the Court",
        "At Rhosyr too the prince’s buildings outlived the princes. Pennant found that the palace and the royal chapel were still standing in the reign of Edward III, for an inquisition of 1329 required the tenants of Menai to repair them.[[cite:bm-pennant-newborough]]",
        "The new borough grew beside them. Edward I made it a corporation with a guild merchant, and later in the reign of Edward III it had ninety-three houses, thirteen gardens, an orchard, twelve crofts and sixty small closes.[[cite:bm-pennant-newborough]] Then, about 1330, the sand came and buried the court.[[cite:g25-bbc-llysrhosyr]]",
        "## The County Town",
        "Niwbwrch kept its rank for two more centuries. Samuel Lewis wrote in 1849 that at the conquest it was the chief town of the island and the seat of justice for Menai; under Henry VII the assizes moved there from Beaumaris and it was the county town for forty-five years, and from 1536 it sent a member to parliament until the reign of Edward VI.[[cite:t3d-lewis-newborough]]",
        "Lewis tells too how Richard Kyffin, the last rector of Llanddwyn and later Dean of Bangor, worked with Sir Rhys ap Thomas and other Welsh leaders to set Henry Tudor on the throne, sending letters to him in Brittany by the fishing boats of this shore.[[cite:t3d-lewis-newborough]]",
        "The old corporation, of a mayor, a recorder and two bailiffs, lasted until 1814.[[cite:t3d-lewis-newborough]] By then the court of the princes lay hidden under the sand, remembered only in the name of a field, Cae Llys, the field of the court.[[cite:g25-cadw-sam-llysrhosyr]]",
    ],
    cy=[
        "## Pobl y faerdref",
        "Nid oedd llys yn sefyll ar ei ben ei hun. O’i gwmpas roedd y faerdref, tref y tywysog ei hun, a disgrifiodd Thomas Pennant, yn ei Tours in Wales, sut y rhannwyd maenor Rhosyr.[[cite:bm-pennant-newborough]]",
        "Roedd rhan yn nwylo swyddogion llys y tywysog; rhan gan y maerdrefwyr, a ofalai am dir demên y tywysog; a rhan gan y garddwyr, a ddaliai leiniau bach a elwid yn erddi. Wrth eu hochr roedd wyth gafael a ddelid gan wŷr rhydd, a’u disgynyddion yn dal i’w dal yn nydd Pennant.[[cite:bm-pennant-newborough]]",
        "Rhosyr oedd sedd cyfiawnder holl gwmwd Menai, ysgrifennodd Pennant, ac felly y bu ymhell wedi iddo ddod dan reolaeth Lloegr.[[cite:bm-pennant-newborough]]",
        "## Chwaer lys yn Aber",
        "Un llys ymhlith sawl un oedd Rhosyr. Dros y Fenai yn Abergwyngregyn, cafodd cloddio yn 1993 hyd i neuadd prif breswylfa arall tywysogion Gwynedd wrth droed tomen y castell, ag adain groes ar bob pen, 11.2 metr wrth 8 metr y tu mewn.[[cite:ct-coflein-aber-llys]]",
        "Fel Rhosyr, cadwyd Aber mewn cyflwr wedi’r goncwest: cofnodir atgyweiriadau iddo yn 1289 a 1303, ac roedd ei olion i’w gweld o hyd yn gynnar yn yr unfed ganrif ar bymtheg.[[cite:ct-coflein-aber-llys]]",
        "## Blynyddoedd olaf y llys",
        "Yn Rhosyr hefyd goroesodd adeiladau’r tywysog y tywysogion eu hunain. Gwelodd Pennant fod y plas a’r capel brenhinol yn dal i sefyll yn nheyrnasiad Edward III, oherwydd roedd chwilys yn 1329 yn gorchymyn i denantiaid Menai eu hatgyweirio.[[cite:bm-pennant-newborough]]",
        "Tyfodd y fwrdeistref newydd wrth eu hochr. Gwnaeth Edward I hi’n gorfforaeth â gild masnach, ac yn ddiweddarach yn nheyrnasiad Edward III roedd ynddi dri thŷ a phedwar ugain a deg, tair gardd ar ddeg, perllan, deuddeg crofft a thrigain o gaeau bach.[[cite:bm-pennant-newborough]] Yna, tua 1330, daeth y tywod a chladdu’r llys.[[cite:g25-bbc-llysrhosyr]]",
        "## Tref y sir",
        "Cadwodd Niwbwrch ei statws am ddwy ganrif arall. Ysgrifennodd Samuel Lewis yn 1849 mai hi adeg y goncwest oedd prif dref yr ynys a sedd cyfiawnder Menai; dan Harri VII symudodd y brawdlys yno o Fiwmares a bu’n dref y sir am bum mlynedd a deugain, ac o 1536 anfonodd aelod i’r senedd hyd deyrnasiad Edward VI.[[cite:t3d-lewis-newborough]]",
        "Adrodda Lewis hefyd sut y bu Richard Cyffin, rheithor olaf Llanddwyn ac wedyn Deon Bangor, yn cydweithio â Syr Rhys ap Thomas ac arweinwyr Cymreig eraill i osod Harri Tudur ar yr orsedd, gan anfon llythyrau ato yn Llydaw gyda chychod pysgota’r glannau hyn.[[cite:t3d-lewis-newborough]]",
        "Parhaodd yr hen gorfforaeth, o faer, cofiadur a dau feili, hyd 1814.[[cite:t3d-lewis-newborough]] Erbyn hynny gorweddai llys y tywysogion ynghudd dan y tywod, a’r unig gof amdano oedd enw cae, Cae Llys.[[cite:g25-cadw-sam-llysrhosyr]]",
    ],
)

# ---------------------------------------------------------------- Ufelwy
ADD["person:ufelwy"] = dict(
    en=[
        "## Erging, a Welsh Land",
        "The country where Ufelwy worked was one of the old Welsh lands of the border. Erging, which the English called Archenfield, was bounded by the Wye, the Worm and the Monnow, and Lloyd wrote that, though it lay close to the gates of Hereford, it was a stronghold of Welsh customs and ideas as late as the end of the twelfth century.[[cite:f8a-lloyd-erging]]",
        "The saints of Wales were honoured all through it. David had a great church at Much Dewchurch, and a group of churches along the Wye looked to Dyfrig, Ufelwy’s teacher.[[cite:f8a-lloyd-erging]]",
        "Dyfrig himself was born at Matle, probably Madley, five and a half miles west of Hereford.[[cite:ps-dyfrig]] So Bolgros, which the editors of the Book of Llandaf place in the parish of Madley, lay in the very parish where the pupil’s master was born.[[cite:f19a-lbs-ufelwy]]",
        "## The Saxons in Ewias",
        "The gift of Bolgros came out of war. Baring-Gould and Fisher noted that the Life of Euddogwy tells of the Saxons breaking into Ewias and holding it, and they thought it likely that the Saxons tried at the same time to win Erging, but failed for the moment, a little after AD 580.[[cite:f19a-lbs-ufelwy]]",
        "It was that victory that King Gwrfoddw marked with his gift to Ufelwy. His other gift, Lann Guorboe ‘in campo Malochu’, at Mawfield, lay in the land called Inis Ebrdil, the tract between the Dore valley and the Wye from Moccas down to about Hereford and the Worm.[[cite:f19a-lbs-ufelwy]]",
        "Inis Ebrdil, Ynys Efrddyl, took its name from Efrddyl, the mother of Dyfrig: in the Life of Dyfrig, Peibio, king of Erging, made his grandson heir to Madle and to the whole of the land called Ynys Efrddyl after her.[[cite:r3a-wcd-erb-peibio]]",
        "## St Eval and Its Circle",
        "In Cornwall, Ufelwy’s church of St Eval stands in the middle of what seems to have been a prehistoric circle of upright stones. All but one were thrown down and used for the foundation of the chancel, but the churchyard is still round.[[cite:f19a-lbs-ufelwy]]",
        "In the parish is a farm called Raws, where there was once a chapel called Laneff, short for Lan-effal, which Baring-Gould and Fisher thought was probably the first oratory of the saint. Bishop Bronescombe in 1260 and Bishop Quivil in 1280 both named the church after him.[[cite:f19a-lbs-ufelwy]]",
        "At Withiel, his other Cornish church, he gave way to Saint Clement, whose day, 23 November, they believed was chosen so as to change the old feast of the parish as little as possible.[[cite:f19a-lbs-ufelwy]]",
        "## A Bishop of the Border",
        "Baring-Gould and Fisher saw Ufelwy as an abbot-bishop whose own see lay in Ewias and Erging. In the Church of the Britons, they wrote, the leaders were the abbots of the great schools, who were only sometimes bishops as well.[[cite:f19a-lbs-ufelwy]]",
        "They believed he was once remembered at Llandaf, Bolgros, Lann Guorboe, Llancillo and his other foundations, until the bringing of his district into the diocese of Hereford set other patrons in his place. He does not appear in the Welsh calendars, but his feast at St Eval is 20 November.[[cite:f19a-lbs-ufelwy]]",
    ],
    cy=[
        "## Erging, gwlad Gymreig",
        "Roedd y wlad lle gweithiai Ufelwy yn un o hen diroedd Cymreig y ffin. Ffiniwyd Erging, a alwai’r Saeson yn Archenfield, gan Wy, Worm a Mynwy, ac ysgrifennodd Lloyd, er ei bod yn agos at byrth Henffordd, ei bod yn gadarnle i arferion a syniadau Cymreig mor ddiweddar â diwedd y ddeuddegfed ganrif.[[cite:f8a-lloyd-erging]]",
        "Anrhydeddid saint Cymru drwyddi draw. Roedd gan Ddewi eglwys fawr yn Much Dewchurch, ac edrychai grŵp o eglwysi ar hyd Gwy at Ddyfrig, athro Ufelwy.[[cite:f8a-lloyd-erging]]",
        "Ganed Dyfrig ei hun ym Matle, Madley mae’n debyg, bum milltir a hanner i’r gorllewin o Henffordd.[[cite:ps-dyfrig]] Felly roedd Bolgros, a osodir gan olygyddion Llyfr Llandaf ym mhlwyf Madley, yn yr union blwyf lle ganed meistr y disgybl.[[cite:f19a-lbs-ufelwy]]",
        "## Y Saeson yn Ewias",
        "O ryfel y daeth rhodd Bolgros. Nododd Baring-Gould a Fisher fod Buchedd Euddogwy yn sôn am y Saeson yn torri i mewn i Ewias a’i dal, a thybient yn debygol i’r Saeson geisio ennill Erging yr un pryd, ond methu am y tro, ychydig wedi 580 OC.[[cite:f19a-lbs-ufelwy]]",
        "Y fuddugoliaeth honno a nododd y Brenin Gwrfoddw â’i rodd i Ufelwy. Roedd ei rodd arall, Lann Guorboe ‘in campo Malochu’, yn Mawfield, yn y wlad a elwid Inis Ebrdil, y llain rhwng dyffryn Dore a Gwy o Moccas i lawr hyd tua Henffordd a’r Worm.[[cite:f19a-lbs-ufelwy]]",
        "Cafodd Inis Ebrdil, Ynys Efrddyl, ei henw o Efrddyl, mam Dyfrig: ym Muchedd Dyfrig gwnaeth Peibio, brenin Erging, ei ŵyr yn etifedd Madle a holl dir Ynys Efrddyl a enwyd ar ei hôl hi.[[cite:r3a-wcd-erb-peibio]]",
        "## St Eval a’i gylch",
        "Yng Nghernyw, saif eglwys Ufelwy yn St Eval yng nghanol yr hyn a ymddengys yn gylch cynhanesyddol o feini hirion. Bwriwyd pob un ond un i lawr a’u defnyddio’n sylfaen i’r gangell, ond mae’r fynwent yn grwn o hyd.[[cite:f19a-lbs-ufelwy]]",
        "Yn y plwyf mae fferm o’r enw Raws, lle bu unwaith gapel o’r enw Laneff, byrfodd am Lan-effal, a dybiai Baring-Gould a Fisher oedd gell gyntaf y sant, mae’n debyg. Enwodd yr Esgob Bronescombe yn 1260 a’r Esgob Quivil yn 1280 yr eglwys ar ei ôl.[[cite:f19a-lbs-ufelwy]]",
        "Yn Withiel, ei eglwys arall yng Nghernyw, rhoes ei le i Clement Sant, a dewiswyd ei ddydd ef, 23 Tachwedd, meddent, er mwyn newid hen ŵyl y plwyf cyn lleied ag oedd modd.[[cite:f19a-lbs-ufelwy]]",
        "## Esgob y ffin",
        "Gwelai Baring-Gould a Fisher Ufelwy fel abad-esgob a’i esgobaeth ei hun yn Ewias ac Erging. Yn Eglwys y Brythoniaid, meddent, abadau’r ysgolion mawr oedd yr arweinwyr, ac nid oeddent yn esgobion hefyd ond weithiau.[[cite:f19a-lbs-ufelwy]]",
        "Credent y coffeid ef unwaith yn Llandaf, Bolgros, Lann Guorboe, Llancillo a’i sefydliadau eraill, nes i ddwyn ei ardal i esgobaeth Henffordd osod nawddsaint eraill yn ei le. Nid yw yn y calendrau Cymreig, ond ei ŵyl yn St Eval yw 20 Tachwedd.[[cite:f19a-lbs-ufelwy]]",
    ],
)

# ---------------------------------------------------------------- The Red Book of Talgarth
ADD["book:talgarth"] = dict(
    en=[
        "## Moses Williams, Who Kept It",
        "The scholar who received the book at Talgarth in 1719 was one of the great collectors of Welsh books. Moses Williams was born on 2 March 1685 at Glaslwyn, Cellan, in Cardiganshire, and went to the grammar school at Carmarthen and to University College, Oxford.[[cite:bk-moses-dwb]]",
        "He worked as assistant to Edward Lhuyd at the Ashmolean Museum and then at the Bodleian, and from 1716 he was vicar of Defynnog. In 1719, the year the Red Book of Talgarth came to him, he was made a Fellow of the Royal Society.[[cite:bk-moses-dwb]]",
        "In 1717 he made a register of all the books printed in Cymraeg, and he edited the Welsh Bible and Prayer Book of 1718 and the laws of Hywel Dda in 1730. He travelled Wales copying manuscripts in the houses of the gentry, and with his father Samuel he gathered the manuscripts now called the Llanstephan manuscripts.[[cite:bk-moses-dwb]]",
        "## Sir John Williams, Who Gave It",
        "The man who brought the book home to Wales was born on 6 November 1840 at Bailey, Gwynfe, in Carmarthenshire, the son of David Williams, a Congregational minister and farmer.[[cite:pi-sjw-dwb]]",
        "He trained as a doctor at Swansea, Glasgow and University College Hospital in London, and from 1886 he served the royal family. While still practising at Swansea he began to build his remarkable library of Welsh books, manuscripts and prints, which became the foundation collection of the National Library of Wales.[[cite:pi-sjw-dwb]]",
        "## A Sister in Llanddewi Brefi",
        "Much of what the Red Book of Talgarth holds is shared with the Book of the Anchorite of Llanddewi Brefi, written in 1346. That book was made for Gruffudd ap Llywelyn ap Phylip ap Trahaearn of Cantref Mawr by ‘the man who was Anchorite at that time at Llandewivrevi’.[[cite:t3e-anchorite-1346,g83-ancr-contents]]",
        "Its texts include the Hystoria Lucidar, the Welsh Elucidarium, and the lives of Dewi and Beuno, the same works that were written out again for the Red Book of Talgarth.[[cite:g83-ancr-contents,bk3-talgarth-tei]]",
        "John Rhŷs, who brought out the Anchorite’s texts with John Morris-Jones in 1894, wrote that they give fair samples of the religious teaching of the Welsh in the fourteenth century, and that the Welsh translator of the Elucidarium may have worked from a French copy rather than a Latin one.[[cite:f8b-ancr-intro]]",
        "## The Welsh Life of David",
        "Among the treasures of the Red Book of Talgarth is Buchedd Dewi, the Welsh Life of Saint David.[[cite:bk3-talgarth-tei]]",
        "The Welsh Life tells, among much else, how David came to ‘a master who was called Paulinus, and had been a disciple to a bishop at Rome’, who taught him until he was a master himself, and how at Brefi the old bishop Paulinus spoke of ‘a comely and virtuous young man, who is always accompanied by an angel’.[[cite:sp-peulin-dewi]]",
        "So the book that Hywel Fychan wrote out about 1400 carried the story of the patron saint of Wales, in Cymraeg, from his desk to Talgarth, to Shirburn Castle and home at last to Aberystwyth, where every page of it can now be read.[[cite:bk3-talgarth-tei,nlw-llst27]]",
    ],
    cy=[
        "## Moses Williams, a’i cadwodd",
        "Roedd yr ysgolhaig a gafodd y llyfr yn Nhalgarth yn 1719 yn un o gasglwyr mawr llyfrau Cymraeg. Ganed Moses Williams ar 2 Mawrth 1685 yng Nglaslwyn, Cellan, yng Ngheredigion, ac aeth i ysgol ramadeg Caerfyrddin ac i Goleg y Brifysgol, Rhydychen.[[cite:bk-moses-dwb]]",
        "Bu’n gynorthwywr i Edward Lhuyd yn Amgueddfa Ashmole ac yna yn y Bodleian, ac o 1716 roedd yn ficer Defynnog. Yn 1719, y flwyddyn y daeth Llyfr Coch Talgarth i’w law, fe’i gwnaed yn Gymrawd o’r Gymdeithas Frenhinol.[[cite:bk-moses-dwb]]",
        "Yn 1717 lluniodd gofrestr o’r holl lyfrau printiedig Cymraeg, a golygodd Feibl a Llyfr Gweddi Gyffredin 1718 a chyfreithiau Hywel Dda yn 1730. Teithiodd Gymru yn copïo llawysgrifau yn nhai’r boneddigion, a chyda’i dad Samuel casglodd y llawysgrifau a elwir heddiw yn llawysgrifau Llanstephan.[[cite:bk-moses-dwb]]",
        "## Syr John Williams, a’i rhoddodd",
        "Ganed y gŵr a ddaeth â’r llyfr adref i Gymru ar 6 Tachwedd 1840 yn Bailey, Gwynfe, yn Sir Gaerfyrddin, yn fab i David Williams, gweinidog gyda’r Annibynwyr a ffermwr.[[cite:pi-sjw-dwb]]",
        "Hyfforddodd yn feddyg yn Abertawe, Glasgow ac Ysbyty Coleg y Brifysgol yn Llundain, ac o 1886 bu’n gwasanaethu’r teulu brenhinol. Tra oedd yn dal i feddyga yn Abertawe dechreuodd adeiladu ei lyfrgell ryfeddol o lyfrau, llawysgrifau a phrintiau Cymreig, a ddaeth yn gasgliad sylfaen Llyfrgell Genedlaethol Cymru.[[cite:pi-sjw-dwb]]",
        "## Chwaer yn Llanddewi Brefi",
        "Mae llawer o gynnwys Llyfr Coch Talgarth yn gyffredin â Llyfr Ancr Llanddewi Brefi, a ysgrifennwyd yn 1346. Gwnaed y llyfr hwnnw i Ruffudd ap Llywelyn ap Phylip ap Trahaearn o’r Cantref Mawr gan y gŵr a oedd yn ancr yn Llanddewi Brefi ar y pryd.[[cite:t3e-anchorite-1346,g83-ancr-contents]]",
        "Mae ei destunau’n cynnwys Hystoria Lucidar, yr Elucidarium Cymraeg, a bucheddau Dewi a Beuno, yr un gweithiau a ysgrifennwyd eto i Lyfr Coch Talgarth.[[cite:g83-ancr-contents,bk3-talgarth-tei]]",
        "Ysgrifennodd John Rhŷs, a gyhoeddodd destunau’r Ancr gyda John Morris-Jones yn 1894, eu bod yn rhoi samplau teg o ddysgeidiaeth grefyddol y Cymry yn y bedwaredd ganrif ar ddeg, ac efallai i gyfieithydd Cymraeg yr Elucidarium weithio o gopi Ffrangeg yn hytrach nag un Lladin.[[cite:f8b-ancr-intro]]",
        "## Buchedd Dewi",
        "Ymhlith trysorau Llyfr Coch Talgarth mae Buchedd Dewi, Buchedd Gymraeg Dewi Sant.[[cite:bk3-talgarth-tei]]",
        "Mae’r Fuchedd Gymraeg yn adrodd, ymhlith llawer peth arall, sut y daeth Dewi at athro o’r enw Peulin, a fuasai’n ddisgybl i esgob yn Rhufain, a’i dysgodd nes ei fod yn athro ei hun, a sut y soniodd yr hen esgob Peulin ym Mrefi am ŵr ifanc hardd a rhinweddol a oedd bob amser yng nghwmni angel.[[cite:sp-peulin-dewi]]",
        "Felly cariodd y llyfr a ysgrifennodd Hywel Fychan tua 1400 hanes nawddsant Cymru, yn Gymraeg, o’i ddesg ef i Dalgarth, i Gastell Shirburn ac adref o’r diwedd i Aberystwyth, lle gellir darllen pob tudalen ohono heddiw.[[cite:bk3-talgarth-tei,nlw-llst27]]",
    ],
)

# ---------------------------------------------------------------- Isho
ADD["person:isho"] = dict(
    en=[
        "## Eglwys y Bedd",
        "The church above Nant Mair has two parts. At its west end, lower than the nave and set a little to the south, is a chapel with a door of its own, called Eglwys y Bedd, the church of the grave.[[cite:f19a-cadw-patrishow]]",
        "Coflein records that fragments of an eleventh-century church may survive in this chapel, which holds Isho’s shrine and six consecration crosses.[[cite:oc-part-coflein]] At its east end is an old stone altar, and beside it a niche with a five-lobed head, reached by two steps and made to hold an image.[[cite:f19a-cadw-patrishow]]",
        "Cadw believes that the church consecrated here about 1060 may have been part of this chapel, rebuilt in part since; the rest of the church is of the fourteenth and fifteenth centuries.[[cite:f19a-cadw-patrishow]]",
        "## The Font of Cynhyllin",
        "The oldest thing in the church may be its font. Its round bowl, of about 1055, has a rolled rim ending in leaves, and around its top runs the inscription MENHIR ME FECIT I[N] TE[M]PORE GENILLIN: Menhir made me in the time of Cynhyllin.[[cite:f19a-cadw-patrishow]]",
        "Cynhyllin was lord of Ystrad Yw in the middle of the eleventh century, the very land in which Bishop Herewald consecrated the church of Merthyr Issui.[[cite:f19a-cadw-patrishow,sp-isho-llandaf]] Hermit, church and font all belong to the same small valley in the Black Mountains.[[cite:f19a-cadw-patrishow]]",
        "## The Screen and the Altars",
        "Inside, the church is ruled by its rood screen of about 1500, in the style of the Welsh Marches, partly restored in 1908–9. Its beam carries three bands of carved foliage, the highest a vine trail with a wyvern at each end biting the leaves, and its loft has a parapet of panels pierced with delicate tracery.[[cite:f19a-cadw-patrishow]]",
        "The screen was built over two stone altars older than itself, which stand to left and right in front of the chancel arch, still marked with their consecration crosses.[[cite:f19a-cadw-patrishow]] With the altar in Eglwys y Bedd they make the three stone altars for which the church has long been known.[[cite:sp-isho-lbs]]",
        "## Death on the West Wall",
        "The walls carry paintings and texts from before and after the Reformation. On the west wall of the nave is a figure of Death, a skeleton in red ochre holding aloft an hourglass, a spade and a knife, a memento mori, a reminder to all who see it that life is short.[[cite:f19a-cadw-patrishow,oc-part-coflein]]",
        "On the north wall are a royal arms and the Creed of the seventeenth century, and on the south wall the Ten Commandments. The altar rails were set up in the 1630s, as Archbishop Laud required, and many of the memorial tablets of the eighteenth century are the work of the Brute family.[[cite:f19a-cadw-patrishow]]",
        "Outside the porch a stone bench faces a preaching cross. W. D. Caröe restored the whole church with great care in 1908–9, and Cadw lists it in the first grade for its features of national importance.[[cite:f19a-cadw-patrishow]] So the oratory of the hermit of Nant Mair grew into one of the treasures of Wales, and it still bears his name.[[cite:sp-isho-lbs]]",
    ],
    cy=[
        "## Eglwys y Bedd",
        "Mae dwy ran i’r eglwys uwchben Nant Mair. Yn ei phen gorllewinol, yn is na’r corff ac ychydig tua’r de, mae capel â’i ddrws ei hun, a elwir yn Eglwys y Bedd.[[cite:f19a-cadw-patrishow]]",
        "Mae Coflein yn cofnodi y gallai darnau o eglwys o’r unfed ganrif ar ddeg oroesi yn y capel hwn, sy’n dal creirfa Isho a chwe chroes gysegru.[[cite:oc-part-coflein]] Yn ei ben dwyreiniol mae hen allor garreg, a’r tu wrthi gilfach â phen pumdalen, a gyrhaeddir gan ddau ris ac a wnaed i ddal delw.[[cite:f19a-cadw-patrishow]]",
        "Cred Cadw y gallai’r eglwys a gysegrwyd yma tua 1060 fod yn rhan o’r capel hwn, a ailgodwyd yn rhannol ers hynny; o’r bedwaredd a’r bymthegfed ganrif y mae gweddill yr eglwys.[[cite:f19a-cadw-patrishow]]",
        "## Bedyddfaen Cynhyllin",
        "Efallai mai’r bedyddfaen yw’r peth hynaf yn yr eglwys. Mae gan ei gawg crwn, o tua 1055, ymyl gron yn gorffen mewn dail, ac o amgylch ei ben rhed yr arysgrif MENHIR ME FECIT I[N] TE[M]PORE GENILLIN: Menhir a’m gwnaeth yn amser Cynhyllin.[[cite:f19a-cadw-patrishow]]",
        "Roedd Cynhyllin yn arglwydd Ystrad Yw yng nghanol yr unfed ganrif ar ddeg, yr union wlad lle cysegrodd yr Esgob Herewald eglwys Merthyr Issui.[[cite:f19a-cadw-patrishow,sp-isho-llandaf]] Mae’r meudwy, yr eglwys a’r bedyddfaen i gyd yn perthyn i’r un cwm bach yn y Mynydd Du.[[cite:f19a-cadw-patrishow]]",
        "## Y groglen a’r allorau",
        "Y tu mewn, y groglen o tua 1500 sy’n teyrnasu, yn arddull y Gororau, a adferwyd yn rhannol yn 1908–9. Mae tair rhes o ddail wedi’u cerfio ar ei thrawst, a’r uchaf yn winwydden â gwiber ar bob pen yn cnoi’r dail, ac mae gan ei llofft ganllaw o baneli tyllog â thrysorwaith cain.[[cite:f19a-cadw-patrishow]]",
        "Codwyd y groglen dros ddwy allor garreg sy’n hŷn na hi, sy’n sefyll i’r chwith ac i’r dde o flaen bwa’r gangell, a’u croesau cysegru arnynt o hyd.[[cite:f19a-cadw-patrishow]] Gyda’r allor yn Eglwys y Bedd dyma’r tair allor garreg y mae’r eglwys wedi bod yn enwog amdanynt ers tro.[[cite:sp-isho-lbs]]",
        "## Angau ar y mur gorllewinol",
        "Ar y muriau mae lluniau a thestunau o’r cyfnod cyn y Diwygiad ac ar ei ôl. Ar fur gorllewinol y corff mae llun o Angau, sgerbwd mewn ocr coch yn codi awrwydr, rhaw a chyllell, memento mori i atgoffa pawb sy’n ei weld mai byr yw bywyd.[[cite:f19a-cadw-patrishow,oc-part-coflein]]",
        "Ar y mur gogleddol mae arfbais frenhinol a’r Credo o’r ail ganrif ar bymtheg, ac ar y mur deheuol y Deg Gorchymyn. Gosodwyd canllawiau’r allor yn y 1630au, fel y mynnai’r Archesgob Laud, a gwaith teulu Brute yw llawer o dabledi coffa’r ddeunawfed ganrif.[[cite:f19a-cadw-patrishow]]",
        "Y tu allan i’r porth mae mainc garreg yn wynebu croes bregethu. Adferodd W. D. Caröe yr eglwys gyfan yn ofalus iawn yn 1908–9, ac mae Cadw yn ei rhestru yn y radd gyntaf am ei nodweddion o bwys cenedlaethol.[[cite:f19a-cadw-patrishow]] Felly tyfodd gweddïfa meudwy Nant Mair yn un o drysorau Cymru, ac mae’n dal i ddwyn ei enw.[[cite:sp-isho-lbs]]",
    ],
)

# ---------------------------------------------------------------- Cyfarthfa Castle
ADD["place:cyfarthfa-castle"] = dict(
    en=[
        "## Inside the Castle",
        "Robert Lugar gave the Crawshays a great country house in the picturesque castle style. Cadw describes its entrance and garden fronts meeting at a round corner tower, with battlements, false machicolations and dummy arrow loops, and a stair and outlook turret behind the drum tower.[[cite:f19a-cadw-cyfarthfa]]",
        "Inside, the main suite of state rooms still stands: a baronial entrance hall with a ribbed ceiling and a heraldic cornice, a library with a castellated chimney-piece, and drawing and dining rooms in the neo-classical style. The long drawing room has a fine chimney-piece carried by caryatids, and niches shaped like scallop shells.[[cite:f19a-cadw-cyfarthfa]]",
        "These are the rooms that now hold the museum and art gallery. To the left of the house a castellated screen wall with towered gateways once closed off the stable courtyard and the offices.[[cite:f19a-cadw-cyfarthfa]]",
        "## A School in the Castle",
        "When the town bought the castle in 1909 it gave it a second life as a school, and added large extensions in 1912.[[cite:g70-cadw-cyfarthfa]] The old stables and offices were rebuilt as school rooms, and school buildings in the Tudor style rose behind the house.[[cite:f19a-cadw-cyfarthfa]]",
        "## The Greatest Ironworks in the World",
        "Below the castle the works had grown to a size the world had not seen before. Founded by Anthony Bacon and William Brownrigg in 1765, Cyfarthfa was the first works in the district to change to bar iron, taking up Cort’s puddling soon after its patent of 1784 under the foundry manager Watkin George, and by 1806 it had become the largest ironworks in the world.[[cite:tc10-heneb-cyfarthfa]]",
        "William Pamplin’s view of about 1800 shows four furnaces and a waterwheel forty-eight feet across.[[cite:tc10-heneb-cyfarthfa]] Steel was made there from 1884 under Crawshay Brothers, the firm of the sons of Robert Thompson Crawshay, until Guest, Keen and Nettlefolds took it over in 1902.[[cite:tc10-heneb-cyfarthfa,g12-dwb-crawshay]]",
        "The remains of seven blast furnaces still stand on the west side of the Taf, with the charging area, engine house, calcining kilns and melt house. In the modernising of the 1880s one furnace was replaced by a great stone arch to carry a ramp for the Bessemer furnaces, and the whole was scheduled in 1981 as a monument of national importance.[[cite:g49-cadw-cyfarthfa-sam]]",
        "## Pont-y-Cafnau",
        "One more relic of the works stands close by. Pont-y-Cafnau, the bridge of the troughs, carried a tramroad and an aqueduct together, bringing limestone and water into the works. It replaced a wooden one that J. M. W. Turner sketched in 1797, and the painter Penry Williams painted it about 1819–20.[[cite:tc10-heneb-cyfarthfa]]",
        "So from the park of the Iron King’s castle a visitor can still look across the Taf valley to the place where the furnaces stood, and inside, in the rooms built for the ironmaster, the town keeps the story of the people who worked them.[[cite:g70-cadw-cyfarthfa]]",
    ],
    cy=[
        "## Y tu mewn i’r castell",
        "Rhoddodd Robert Lugar blasty mawr yn arddull y castell pictiwrésg i’r Crawshays. Mae Cadw yn disgrifio’i ffryntiau mynediad a gardd yn cwrdd wrth dŵr crwn ar y gornel, â bylchfuriau, machicoliadau a saethdyllau addurnol, a thyred grisiau a gwylfa y tu ôl i’r tŵr crwn.[[cite:f19a-cadw-cyfarthfa]]",
        "Y tu mewn, mae’r brif gyfres o ystafelloedd crand yn sefyll o hyd: cyntedd baronaidd â nenfwd asennog a chornis herodrol, llyfrgell â simnai fylchog, ac ystafelloedd croeso a bwyta yn yr arddull neo-glasurol. Yn yr ystafell groeso hir mae simnai gain wedi’i chynnal gan ffigurau caryatid, a chilfachau ar lun cregyn.[[cite:f19a-cadw-cyfarthfa]]",
        "Dyma’r ystafelloedd sydd bellach yn dal yr amgueddfa a’r oriel gelf. I’r chwith o’r tŷ roedd mur sgrin bylchog â phyrth tyrog unwaith yn cau iard y stablau a’r swyddfeydd.[[cite:f19a-cadw-cyfarthfa]]",
        "## Ysgol yn y castell",
        "Pan brynodd y dref y castell yn 1909 rhoddodd ail fywyd iddo fel ysgol, ac ychwanegu estyniadau mawr yn 1912.[[cite:g70-cadw-cyfarthfa]] Ailgodwyd yr hen stablau a’r swyddfeydd yn ystafelloedd ysgol, a chodwyd adeiladau ysgol yn arddull y Tuduriaid y tu ôl i’r tŷ.[[cite:f19a-cadw-cyfarthfa]]",
        "## Gwaith haearn mwyaf y byd",
        "Islaw’r castell roedd y gwaith wedi tyfu i faint na welsai’r byd ei debyg. Wedi’i sefydlu gan Anthony Bacon a William Brownrigg yn 1765, Cyfarthfa oedd y gwaith cyntaf yn yr ardal i droi at haearn bar, gan ddefnyddio dull pwdlo Cort yn fuan wedi ei batent yn 1784 dan reolwr y ffowndri Watkin George, ac erbyn 1806 roedd yn waith haearn mwyaf y byd.[[cite:tc10-heneb-cyfarthfa]]",
        "Mae llun William Pamplin o tua 1800 yn dangos pedair ffwrnais ac olwyn ddŵr wyth troedfedd a deugain ar ei thraws.[[cite:tc10-heneb-cyfarthfa]] Gwnaed dur yno o 1884 dan Crawshay Brothers, cwmni meibion Robert Thompson Crawshay, nes i Guest, Keen and Nettlefolds ei gymryd drosodd yn 1902.[[cite:tc10-heneb-cyfarthfa,g12-dwb-crawshay]]",
        "Mae olion saith ffwrnais chwyth yn sefyll o hyd ar ochr orllewinol afon Taf, gyda’r man llwytho, tŷ’r injan, odynau calchynnu a’r tŷ toddi. Wrth foderneiddio yn yr 1880au rhoddwyd bwa carreg mawr yn lle un ffwrnais i gario ramp i’r ffwrneisi Bessemer, a chofrestrwyd y cyfan yn 1981 yn heneb o bwys cenedlaethol.[[cite:g49-cadw-cyfarthfa-sam]]",
        "## Pont-y-Cafnau",
        "Saif un crair arall o’r gwaith gerllaw. Cariai Pont-y-Cafnau dramffordd a dyfrbont gyda’i gilydd, gan ddod â chalchfaen a dŵr i’r gwaith. Daeth yn lle un bren a frasluniodd J. M. W. Turner yn 1797, a pheintiodd yr arlunydd Penry Williams hi tua 1819–20.[[cite:tc10-heneb-cyfarthfa]]",
        "Felly o barc castell Brenin yr Haearn gall ymwelydd edrych o hyd ar draws dyffryn Taf i’r fan lle safai’r ffwrneisi, a’r tu mewn, yn yr ystafelloedd a godwyd i’r meistr haearn, mae’r dref yn cadw hanes y bobl a weithiai ynddynt.[[cite:g70-cadw-cyfarthfa]]",
    ],
)


# ---- Further top-ups (second pass) ----
_c("f19a-lewis-llanwnog", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Llanwnnog (Llan-Wynnog) (Llanwnnen – Llanycil, pp. 157–165)",
   ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online"),
   ("The parish on the bank of the Severn, its upper part hilly and the lower flat, with three lakes among its hills, Llyn "
    "Mawr, Llyn Tarw and Llyn Dû, and the hill of Alltwnnog in the north-west; the church, eighty-one feet by twenty-four, "
    "with its screen and rood loft exquisitely carved and in excellent preservation, and stained glass showing the patron "
    "saint in a bishop’s vestments with mitre and crosier above the words ‘Sanctus Gwynocus, cujus animæ propitietur Deus. "
    "Amen’; venerable yew trees in the churchyard.",
    "Y plwyf ar lan Hafren, ei ran uchaf yn fryniog a’r isaf yn wastad, gyda thri llyn ymhlith ei fryniau, Llyn Mawr, Llyn "
    "Tarw a Llyn Du, a bryn Allt Wnog yn y gogledd-orllewin; yr eglwys, wyth troedfedd a phedwar ugain namyn un wrth bedair "
    "ar hugain, a’i chroglen a’i chroglofft wedi’u cerfio’n gain ac mewn cyflwr rhagorol, a gwydr lliw yn dangos y nawddsant "
    "yng ngwisg esgob gyda meitr a bagl uwchben y geiriau ‘Sanctus Gwynocus, cujus animæ propitietur Deus. Amen’; hen goed "
    "yw yn y fynwent."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp157-165")

_c("f19a-brut-1121b", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, 1100–1135 (the year 1121 in the chronicle’s reckoning)",
   ("The Red Book of Hergest text with John Williams ab Ithel’s translation (1860); History of Wales library",
    "Testun Llyfr Coch Hergest gyda chyfieithiad John Williams ab Ithel (1860); llyfrgell History of Wales"),
   ("Einion son of Cadwgan died, who held part of Powys and Meirionydd, the land he had taken from Uchtryd ab Edwin, which "
    "at his death he bequeathed to his brother Maredudd; Gruffudd ap Cynan then sent his sons Cadwaladr and Owain with a "
    "very large army into Meirionydd, and they took the men of the country and all their property with them into Llŷn.",
    "Bu farw Einion ap Cadwgan, a ddaliai ran o Bowys a Meirionnydd, y wlad a gymerasai oddi ar Uchtryd ab Edwin, ac a "
    "adawodd hi wrth farw i’w frawd Maredudd; yna anfonodd Gruffudd ap Cynan ei feibion Cadwaladr ac Owain â llu mawr iawn i "
    "Feirionnydd, a dygasant wŷr y wlad a’u holl eiddo gyda hwy i Lŷn."),
   "https://historyofwales.cymru/en/library/brut-tywysogion-1100-1135")

_c("f19a-chortle-cooper", ("Chortle, 2008", "Chortle, 2008"), "Statue, plinth; plinth, statue",
   ("Chortle, 23 February 2008", "Chortle, 23 Chwefror 2008"),
   ("At the unveiling of the 9ft bronze in Caerphilly, Sir Anthony Hopkins, patron of the Tommy Cooper Society, said he was "
    "delighted to commemorate ‘not just one of my heroes, but one of the greatest comics of all time’ and called him ‘the "
    "comedian’s comedian’; fans had raised the £45,000 cost over five years; Tudor Jones, the society’s secretary, said "
    "Tommy ‘was always larger than life so it is fitting that his statue will stand proud in the centre of the town where "
    "he was born’; the sculptor James Done said Cooper would have been ‘the highest paid jester in any kingdom’.",
    "Wrth ddadorchuddio’r efydd naw troedfedd yng Nghaerffili, dywedodd Syr Anthony Hopkins, noddwr Cymdeithas Tommy "
    "Cooper, ei fod yn falch o goffáu un o’i arwyr ac un o’r digrifwyr mwyaf erioed, a’i alw’n ddigrifwr y digrifwyr; "
    "codwyd y £45,000 gan ei edmygwyr dros bum mlynedd; dywedodd Tudor Jones, ysgrifennydd y gymdeithas, ei bod yn addas i "
    "gerflun un a fu bob amser yn fwy na bywyd sefyll yn falch yng nghanol ei dref enedigol; dywedodd y cerflunydd James "
    "Done y byddai Cooper wedi bod yn ‘ffŵl llys a gâi’r tâl uchaf mewn unrhyw deyrnas’."),
   "https://www.chortle.co.uk/news/2008/02/23/6449/statue%2C_plinth%3B_plinth%2C_statue")


def _put(key, after, en, cy, replace=False):
    """Insert (or replace) a line pair after the English line that starts with `after`."""
    e, c = ADD[key]["en"], ADD[key]["cy"]
    i = next(n for n, line in enumerate(e) if line.startswith(after))
    if replace:
        e[i], c[i] = en, cy
    else:
        e.insert(i + 1, en)
        c.insert(i + 1, cy)


_put("person:sian-phillips", "Her stage life has run",
     "Her awards and nominations, Swansea University records, take in the BAFTA, the Olivier, the National Television "
     "Award, the Tony and the Drama Desk, as well as lifetime achievement awards for radio drama, from a career of hundreds "
     "of plays, television programmes and films.[[cite:f19a-swansea-sphi]]",
     "Mae ei gwobrau a’i henwebiadau, yn ôl Prifysgol Abertawe, yn cynnwys y BAFTA, yr Olivier, y National Television "
     "Award, y Tony a’r Drama Desk, yn ogystal â gwobrau cyflawniad oes am ddrama radio, o yrfa o gannoedd o ddramâu, "
     "rhaglenni teledu a ffilmiau.[[cite:f19a-swansea-sphi]]")

_put("battle:shrewsbury1069", "Shrewsbury was now to be a Norman stronghold",
     "The town that the rising had burnt was now in the keeping of a soldier whom Orderic plainly admired.[[cite:f19a-orderic-1069]]",
     "Roedd y dref a losgwyd yn y gwrthryfel bellach yng ngofal milwr yr oedd Orderic yn amlwg yn ei edmygu.[[cite:f19a-orderic-1069]]")

_put("person:einion-frenin", "Einion’s parish runs down to the sea.",
     "The name Tudweiliog in Llŷn means ‘Tudwal’s land’, and in Brittany Tudwal is remembered as the founder of the great "
     "monastery of Tréguier and its patron saint.[[cite:g63-lbs-tudwal]]",
     "Ystyr yr enw Tudweiliog yn Llŷn yw ‘tir Tudwal’, ac yn Llydaw cofir am Dudwal fel sylfaenydd mynachlog fawr Tréguier "
     "a’i nawddsant.[[cite:g63-lbs-tudwal]]")

_put("person:gwynog", "Its great treasure is a rood screen",
     "The Rev. J. Parker recorded the screen in 1828–32, and it is for this screen, of exceptional quality, that Cadw lists "
     "the church in grade II*.[[cite:f19a-cadw-llanwnog]] Samuel Lewis, in 1849, found the screen and loft exquisitely "
     "carved and in excellent repair, in a church eighty-one feet long and twenty-four wide. In its window he saw the saint "
     "in a bishop’s robes, with a mitre and a crosier, above the words ‘Sanctus Gwynocus, cujus animæ propitietur Deus. "
     "Amen’: ‘Saint Gwynog, on whose soul may God have mercy. Amen.’ Old yew trees grew in the churchyard.[[cite:f19a-lewis-llanwnog]]",
     "Cofnododd y Parch. J. Parker y groglen yn 1828–32, ac am y groglen hon, o ansawdd eithriadol, y mae Cadw yn rhestru’r "
     "eglwys yng ngradd II*.[[cite:f19a-cadw-llanwnog]] Yn 1849 cafodd Samuel Lewis y groglen a’r groglofft wedi’u cerfio’n "
     "gain ac mewn cyflwr rhagorol, mewn eglwys 81 troedfedd o hyd a 24 o led. Yn "
     "ei ffenestr gwelodd y sant yng ngwisg esgob, gyda meitr a bagl, uwchben y geiriau ‘Sanctus Gwynocus, cujus animæ "
     "propitietur Deus. Amen’: ‘Sant Gwynog, y bo Duw drugarog wrth ei enaid. Amen.’ Tyfai hen goed yw yn y fynwent.[[cite:f19a-lewis-llanwnog]]")

_put("person:gwynog", "The ground Gwynog chose had mattered",
     "Lewis described the parish as hilly above and flat below, on the bank of the Severn, with three lakes among its hills, "
     "Llyn Mawr, Llyn Tarw and Llyn Du, and the hill of Alltwnnog rising in its north-west.[[cite:f19a-lewis-llanwnog]]",
     "Disgrifiodd Lewis y plwyf yn fryniog uchod ac yn wastad islaw, ar lan Hafren, gyda thri llyn ymhlith ei fryniau, Llyn "
     "Mawr, Llyn Tarw a Llyn Du, a bryn Allt Wnog yn codi yn ei ogledd-orllewin.[[cite:f19a-lewis-llanwnog]]")

_put("battle:henry1121", "William of Malmesbury, writing in England",
     "Lloyd adds a detail that the Brut leaves out. Before the king came, he writes, Maredudd had drawn back into the wild "
     "country of Snowdonia, and it was from there that he appealed for help to Gruffudd ap Cynan.[[cite:b3f-lloyd-1121]]",
     "Mae Lloyd yn ychwanegu manylyn a adawodd y Brut allan. Cyn i’r brenin ddod, meddai, roedd Maredudd wedi cilio i "
     "ddiffeithwch Eryri, ac oddi yno yr apeliodd am help at Ruffudd ap Cynan.[[cite:b3f-lloyd-1121]]", replace=True)

_put("battle:henry1121", "Maredudd’s house held firm",
     "When Einion died, the Brut says, he left Meirionydd to his brother, Maredudd ap Cadwgan. But Gruffudd ap Cynan then "
     "sent his sons Cadwaladr and Owain with a very large army into Meirionydd, and they carried its people and all their "
     "goods away with them into Llŷn.[[cite:f19a-brut-1121b]]",
     "Pan fu farw Einion, medd y Brut, gadawodd Feirionnydd i’w frawd, Maredudd ap Cadwgan. Ond yna anfonodd Gruffudd ap "
     "Cynan ei feibion Cadwaladr ac Owain â llu mawr iawn i Feirionnydd, a dygasant ei phobl a’u holl eiddo gyda hwy i "
     "Lŷn.[[cite:f19a-brut-1121b]]")

_put("person:tommy-cooper", "Tudor Jones, chairman of the Tommy Cooper Society",
     "Eric Morecambe put it most simply of all: ‘If you didn’t like Tommy Cooper, you didn’t like comedy’.[[cite:g56-telegraph-justliketommy]]",
     "Eric Morecambe a’i dywedodd yn symlaf oll: os nad oeddech yn hoffi Tommy Cooper, nid oeddech yn hoffi comedi.[[cite:g56-telegraph-justliketommy]]")

_put("person:tommy-cooper", "The society raised the money",
     "Its admirers had raised the £45,000 it cost over five years. Unveiling it, Sir Anthony Hopkins said he was delighted "
     "to remember ‘not just one of my heroes, but one of the greatest comics of all time’, and called Tommy ‘the comedian’s "
     "comedian’. Tudor Jones, then the society’s secretary, said that Tommy ‘was always larger than life’, so it was fitting "
     "that his statue should ‘stand proud in the centre of the town where he was born’, and James Done said Tommy would "
     "have been ‘the highest paid jester in any kingdom’.[[cite:f19a-chortle-cooper]]",
     "Roedd ei edmygwyr wedi codi’r £45,000 a gostiodd dros bum mlynedd. Wrth ei ddadorchuddio, dywedodd Syr Anthony Hopkins "
     "ei fod yn falch o goffáu nid yn unig un o’i arwyr ond un o’r digrifwyr mwyaf erioed, a galwodd Tommy yn ddigrifwr y "
     "digrifwyr. Dywedodd Tudor Jones, ysgrifennydd y gymdeithas ar y pryd, fod Tommy bob amser yn fwy na bywyd, felly mai "
     "addas oedd i’w gerflun sefyll yn falch yng nghanol y dref lle cafodd ei eni, a dywedodd James Done y byddai Tommy wedi "
     "bod yn ffŵl llys a gâi’r tâl uchaf mewn unrhyw deyrnas.[[cite:f19a-chortle-cooper]]")

_put("place:llysrhosyr", "Lewis tells too how Richard Kyffin",
     "Llanddwyn itself lay in the same parish, its church said to have been founded by Dwynwen about AD 465 and since "
     "swallowed by sea and sand. Its offerings were so great that under Henry IV it had a larger income than any other "
     "religious house in North Wales, and under Henry VIII it was the richest prebend in Wales.[[cite:t3d-lewis-newborough]]",
     "Roedd Llanddwyn ei hun yn yr un plwyf, a dywedir i’w heglwys gael ei sefydlu gan Ddwynwen tua 465 OC, cyn i’r môr a’r "
     "tywod ei llyncu. Roedd ei hoffrymau mor fawr nes bod ganddi dan Harri IV incwm mwy nag unrhyw dŷ crefydd arall yng "
     "Ngogledd Cymru, a than Harri VIII hi oedd y brebend gyfoethocaf yng Nghymru.[[cite:t3d-lewis-newborough]]")

_put("place:llysrhosyr", "The old corporation, of a mayor",
     "Lewis wrote too that fairs were held in the town on five days of the year. But an enclosure act had taken away the "
     "common, where the people’s horses, cows and sheep had grazed and many thousand loads of turf had been cut, and the "
     "rushes they wove into mats now had to be bought.[[cite:t3d-lewis-newborough]]",
     "Ysgrifennodd Lewis hefyd fod ffeiriau’n cael eu cynnal yn y dref ar bum diwrnod o’r flwyddyn. Ond roedd deddf cau tir "
     "wedi mynd â’r comin, lle bu ceffylau, gwartheg a defaid y bobl yn pori a lle torrwyd miloedd lawer o lwythi o dywyrch, "
     "a bellach rhaid oedd prynu’r brwyn a wehyddent yn fatiau.[[cite:t3d-lewis-newborough]]")

_put("person:ufelwy", "The saints of Wales were honoured all through it.",
     "The Book of Llandaf shows, Lloyd adds, that at the end of the eleventh century it was quite the rule in Archenfield, "
     "‘then altogether Welsh’, for sons to follow their fathers in the livings of its churches.[[cite:f8a-lloyd-erging]]",
     "Mae Llyfr Llandaf yn dangos, medd Lloyd, mai’r drefn arferol yn Erging ar ddiwedd yr unfed ganrif ar ddeg, a’r wlad "
     "‘yn gwbl Gymreig bryd hynny’, oedd i feibion ddilyn eu tadau ym mywoliaethau ei heglwysi.[[cite:f8a-lloyd-erging]]")

_put("book:talgarth", "He trained as a doctor at Swansea",
     "In 1903 he came home to Plas Llanstephan, to be closer to the Welsh cultural movements he loved, and in 1907 he was "
     "named the first president of the National Library.[[cite:pi-sjw-dwb]]",
     "Yn 1903 daeth adref i Blas Llansteffan, i fod yn nes at y mudiadau diwylliannol Cymreig yr oedd yn eu caru, ac yn "
     "1907 fe’i henwyd yn llywydd cyntaf y Llyfrgell Genedlaethol.[[cite:pi-sjw-dwb]]")

_put("person:isho", "On the north wall are a royal arms",
     "Coflein sees in all these fittings, gathered over a long span of time, a record of the great changes in the way the "
     "people of the valley worshipped.[[cite:oc-part-coflein]]",
     "Mae Coflein yn gweld yn yr holl gelfi hyn, a gasglwyd dros gyfnod hir, gofnod o’r newidiadau mawr yn y ffordd yr "
     "addolai pobl y cwm.[[cite:oc-part-coflein]]")

_put("place:cyfarthfa-castle", "Below the castle the works had grown",
     "The man who made the Crawshays’ fortune had come a long way. Richard Crawshay, born at Normanton near Leeds, left "
     "home at sixteen to work in a London iron warehouse, won his master’s trust and in time became its sole owner, before "
     "he took the lease of Cyfarthfa after Anthony Bacon’s death in 1786.[[cite:g12-dwb-crawshay]]",
     "Roedd y gŵr a wnaeth ffortiwn y Crawshays wedi dod yn bell. Gadawodd Richard Crawshay, a aned yn Normanton ger Leeds, "
     "ei gartref yn un ar bymtheg oed i weithio mewn warws haearn yn Llundain, enillodd ymddiriedaeth ei feistr ac ymhen "
     "amser daeth yn unig berchennog arni, cyn cymryd prydles Cyfarthfa wedi marw Anthony Bacon yn 1786.[[cite:g12-dwb-crawshay]]")

_put("place:cyfarthfa-castle", "William Pamplin’s view",
     "Under its new owners production stopped in 1910, apart from a short return to work in the First World War.[[cite:tc10-heneb-cyfarthfa]]",
     "Dan ei pherchnogion newydd daeth y cynhyrchu i ben yn 1910, ar wahân i gyfnod byr o waith eto yn y Rhyfel Byd Cyntaf.[[cite:tc10-heneb-cyfarthfa]]")

_put("place:cyfarthfa-castle", "One more relic of the works",
     "The iron bridge is thought to date from about 1793, so it already carried the works’ water and stone when the "
     "Crawshays were making Cyfarthfa the largest ironworks in the world.[[cite:tc10-heneb-cyfarthfa]]",
     "Credir bod y bont haearn yn dyddio o tua 1793, felly roedd eisoes yn cario dŵr a cherrig y gwaith pan oedd y "
     "Crawshays yn gwneud Cyfarthfa y gwaith haearn mwyaf yn y byd.[[cite:tc10-heneb-cyfarthfa]]")
