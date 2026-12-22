"""Five-minute top-ups, batch b24a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LLOYD1 = ("J. E. Lloyd, A History of Wales, vol. I (1911)", "J. E. Lloyd, A History of Wales, cyf. I (1911)")
_LLOYD2 = ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)")
_L1URL = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_L2URL = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")

# ================================================================ sources
_c("f24a-elan-trust", ("Elan Valley Trust", "Ymddiriedolaeth Cwm Elan"), "Building of the Dams",
   ("Elan Valley Trust", "Ymddiriedolaeth Cwm Elan"),
   ("Building began in 1893; the dams were built in two phases, first the Elan and later the Claerwen, and the foundations "
    "of Dol y Mynach were laid in the first phase; local rock was used only inside the dams, and the hand-chiselled facing "
    "stones came from Glamorgan; the scheme cost £6 million and employed 50,000 men in all; in the workers’ village single "
    "men lived eight to a house with a married couple, a guard watched for liquor and unauthorised visitors, children went to "
    "school until eleven, and there were hospitals, a bath house, library, hall, shop and hydro-electric street lighting; a "
    "submerged dam at Garreg Ddu keeps water at the Foel Tower, since Caban Coch lies too low for gravity supply; the water "
    "passes into a brick-lined tunnel to 30 filter beds, added after blockages in a system supplying Liverpool and built high on "
    "the hillside east of Caban Coch at great extra cost to keep the gradient of 1 in 2,300; the aqueduct, built by outside "
    "contractors in sections from 1896, follows the contours, drops only 52 m and takes about 3 days; first continuous flow "
    "28 July 1904; little to be seen but red-brick service buildings and ornate bridges; about 360 million litres a day can be "
    "taken for Birmingham, with compensation water for the Elan and the Wye so that south Wales can benefit; the second phase "
    "was delayed by the First World War, began in 1946 with one large dam in place of three, of concrete faced with stone, "
    "built by 470 men with masonry by 100 Italian stonemasons while British masons rebuilt the House of Commons; completed "
    "1952 and opened by Queen Elizabeth II on 23 October; it nearly doubled the water available.",
    "Dechreuwyd adeiladu yn 1893; codwyd yr argaeau mewn dau gyfnod, yn gyntaf yn Elan ac yna yng Nghlaerwen, a gosodwyd "
    "sylfeini Dol y Mynach yn y cyfnod cyntaf; dim ond y tu mewn i’r argaeau y defnyddiwyd craig leol, a daeth y cerrig wyneb "
    "a naddwyd â llaw o Forgannwg; costiodd y cynllun £6 miliwn a chyflogi 50,000 o ddynion i gyd; yn y pentref gweithwyr roedd "
    "dynion dibriod yn byw wyth i dŷ gyda gŵr a gwraig, roedd gwyliwr rhag diod ac ymwelwyr diganiatâd, aeth plant i’r ysgol "
    "hyd un ar ddeg oed, ac roedd ysbytai, baddondy, llyfrgell, neuadd, siop a goleuadau stryd trydan dŵr; mae argae tanddwr "
    "yng Ngarreg Ddu yn cadw dŵr wrth Dŵr y Foel, gan fod Caban Coch yn rhy isel i’r dŵr redeg wrth ddisgyrchiant; â’r dŵr i "
    "dwnnel at 30 o welyau hidlo, a ychwanegwyd ar ôl tagfeydd mewn cynllun a gyflenwai Lerpwl ac a godwyd yn uchel ar y "
    "llethr i’r dwyrain o Gaban Coch ar gost fawr i gadw’r graddiant o 1 mewn 2,300; mae’r draphont ddŵr, a godwyd fesul darn "
    "gan gontractwyr o 1896, yn dilyn y tir, yn disgyn 52 m yn unig ac yn cymryd tua 3 diwrnod; llifodd y dŵr yn ddi-dor gyntaf "
    "ar 28 Gorffennaf 1904; nid oes llawer i’w weld ond adeiladau gwasanaeth o frics coch a phontydd addurnedig; gellir codi "
    "tua 360 miliwn litr y dydd i Birmingham, gyda dŵr i afonydd Elan a Gwy fel y gall de Cymru elwa; oedwyd yr ail gyfnod gan "
    "y Rhyfel Byd Cyntaf a’i ddechrau yn 1946 gydag un argae mawr yn lle tri, o goncrit ag wyneb o gerrig, gan 470 o ddynion "
    "gyda gwaith maen gan 100 o seiri maen o’r Eidal tra oedd seiri Prydain yn ailgodi Tŷ’r Cyffredin; fe’i gorffennwyd yn "
    "1952 a’i agor gan y Frenhines Elizabeth II ar 23 Hydref; bron iddo ddyblu’r dŵr oedd ar gael."),
   "https://elanvalley.org.uk/heritage/reservoir-dams/building-of-the-dams/")

_c("f24a-lewis-holyhead", ("Lewis 1849", "Lewis 1849"), "Holyhead (Heyop – Holyhead, pp. 418–430)", _LEWIS,
   ("On the summit of a mountain about three miles from the town are the remains of an ancient military post, a circular "
    "tower and walls in parts eight feet high running in a straight line for some distance, called Caer Twr and thought by "
    "some antiquaries to be Roman, on the mountain called Pen Caer Gybi; in 1825 several gold coins of Constantine were found "
    "on a hill near Holyhead, one kept by the Marquess of Anglesey, with the emperor’s head and a wreath; the Head’s cliffs are "
    "worn into caverns, one called the Parliament House reached only by boat at half ebb, sheltering gulls, razorbills, "
    "guillemots, ravens, cormorants and herons, with the peregrine on the crags; men were let down by rope to gather the eggs, "
    "prized for the table; South Stack lighthouse was raised by the Trinity House under Captain Evans in 1808 on an isolated "
    "rock about five miles west of Holyhead, cut off by a chasm ninety feet wide; the rock 140 feet above high water, the light "
    "212 feet, with 21 lamps on a revolving frame giving a full light every two minutes; Evans first crossed in a box on ropes, "
    "then a rope bridge was used for fifteen years without accident, and in 1827 a chain bridge of 110 feet span was hung on "
    "pillars of stone from the Moelfre quarries; seventy-three vessels were lost in the forty years before 1808, and very few "
    "in the forty years after.",
    "Ar gopa mynydd tua thair milltir o’r dref mae olion hen amddiffynfa, tŵr crwn a muriau hyd wyth troedfedd o uchder mewn "
    "mannau yn rhedeg mewn llinell syth am bellter, a elwir Caer Twr ac y tybiai rhai hynafiaethwyr ei fod yn Rhufeinig, ar y "
    "mynydd a elwir Pen Caer Gybi; yn 1825 cafwyd sawl darn aur o eiddo Cystennin ar fryn ger Caergybi, un ym meddiant Ardalydd "
    "Môn, â phen yr ymerawdwr a thorch; treuliwyd clogwyni’r Pen yn ogofâu, un a elwir y Parliament House na ellir ei chyrraedd "
    "ond mewn cwch ar hanner trai, yn gysgod i wylanod, llursod, gwylogod, cigfrain, mulfrain a chrehyrod, a’r hebog tramor ar y "
    "creigiau; gollyngid dynion ar raff i gasglu’r wyau, a oedd yn werthfawr i’r bwrdd; codwyd goleudy Ynys Lawd gan y Trinity "
    "House dan y Capten Evans yn 1808 ar graig unig tua phum milltir i’r gorllewin o Gaergybi, wedi’i thorri ymaith gan agen "
    "naw deg troedfedd o led; y graig 140 troedfedd uwchlaw’r penllanw, y golau 212 troedfedd, gydag 21 o lampau ar ffrâm a "
    "droai gan roi golau llawn bob dwy funud; croesodd Evans gyntaf mewn bocs ar raffau, yna bu pont raffau am bymtheng "
    "mlynedd heb ddamwain, ac yn 1827 crogwyd pont gadwyn 110 troedfedd ar bileri o gerrig chwareli Moelfre; collwyd saith deg "
    "tri o longau yn y deugain mlynedd cyn 1808, ac ychydig iawn yn y deugain wedyn."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp418-430")

_c("f24a-dwb-janewilliams", ("DWB", "Y Bywgraffiadur"),
   "WILLIAMS, JANE (Ysgafell; 1806 – 1885), Welsh historian and miscellaneous writer (Brinley Rees)", _DWB,
   ("Born at Riley Street, Chelsea, on 1 February 1806; her father was descended from Henry Williams of Ysgafell, near "
    "Newtown, a friend of Vavasor Powell; she spent the first half of her life at Neuadd Felen near Talgarth, where she learnt "
    "Welsh and grew interested in Welsh literature, and met Lady Llanover, who introduced her to many literary friends; from "
    "1856 she lived in London and died at Chelsea on 15 March 1885; her works include Artegall (1848), examining the witnesses "
    "of the Reports of the Commissioners on Education in Wales, The Literary Remains of the Rev. Thomas Price, Carnhuanawc "
    "(1854–55), The Autobiography of Elizabeth Davis, a Balaclava Nurse (1857) and A History of Wales (1869), her most "
    "ambitious work, not superseded until Sir John E. Lloyd’s researches.",
    "Fe’i ganed yn Riley Street, Chelsea, ar 1 Chwefror 1806; roedd ei thad yn disgyn o Henry Williams o Ysgafell, ger y "
    "Drenewydd, cyfaill i Vavasor Powell; treuliodd hanner cyntaf ei hoes yn Neuadd Felen ger Talgarth, lle dysgodd Gymraeg a "
    "dod i ymddiddori yn llenyddiaeth Cymru, a chwrdd ag Arglwyddes Llanofer, a’i cyflwynodd i lawer o gyfeillion llengar; o "
    "1856 bu’n byw yn Llundain, a bu farw yn Chelsea ar 15 Mawrth 1885; ymhlith ei gweithiau mae Artegall (1848), a holai "
    "dystion Adroddiadau’r Comisiynwyr ar Addysg yng Nghymru, The Literary Remains of the Rev. Thomas Price, Carnhuanawc "
    "(1854–55), The Autobiography of Elizabeth Davis, a Balaclava Nurse (1857) ac A History of Wales (1869), ei gwaith "
    "uchelgeisiolaf, na ddisodlwyd nes ymchwil Syr John E. Lloyd."),
   "https://biography.wales/article/s-WILL-JAN-1806")

_c("f24a-lloyd2-iestyn", ("Lloyd", "Lloyd"), "The Norman Conquest of Glamorgan and the lords of Afan, pp. 400–401, 439–440, 503–504, 545, 571–572", _LLOYD2,
   ("Robert fitz Hamon kept the coast from the Rhymni to the Afan, with the lands of Llandaff, Llanilltud and Llancarfan; "
    "the march west of the Neath went to Richard of Grainville; the land between the Neath and the Afan was ‘with wise "
    "generosity’ given to the dispossessed dynasty, and Iestyn’s son Caradog became lord of Rhwng Nedd ac Afan, first of a "
    "line who long held the district and its castle and borough of Aberafan; another son, Rhys, appears to have received "
    "Rhuthyn; Payn of Turbeville held Coety, William of London Ogmore, Robert of Humfreville Penmark; in 1153 the sons of "
    "Gruffudd ap Rhys destroyed the castle of Aberafan, held then, it seems, by Caradog ab Iestyn under the earl; at the "
    "council of Gloucester on 29 June 1175 the Lord Rhys came at the head of the princes of the south, among them Morgan ap "
    "Caradog ab Iestyn, who had succeeded his father at Aberafan and was the son of Rhys’s sister Gwladus, and Gruffudd of "
    "Senghenydd, son of Ifor Bach; in 1185 a great Welsh rising burnt Cardiff and Kenfig and beset the castle of Neath so "
    "closely that knights were sent by sea, and Morgan ap Caradog, lord in 1188, was most probably a prime mover.",
    "Cadwodd Robert fitz Hamon yr arfordir o Rymni i Afan, gyda thiroedd Llandaf, Llanilltud a Llancarfan; aeth y mers i’r "
    "gorllewin o Nedd i Richard de Grainville; rhoddwyd y tir rhwng Nedd ac Afan ‘with wise generosity’ i’r llinach a "
    "ddiorseddwyd, a daeth Caradog fab Iestyn yn arglwydd Rhwng Nedd ac Afan, y cyntaf o linach a ddaliodd y fro a’i "
    "chastell a bwrdeistref Aberafan yn hir; mae’n ymddangos i fab arall, Rhys, gael Rhuthun; daliai Payn de Turbeville "
    "Goety, William de Londres Ogwr, a Robert de Humfreville Benmarc; yn 1153 dinistriodd meibion Gruffudd ap Rhys gastell "
    "Aberafan, a ddelid bryd hynny, mae’n debyg, gan Garadog ab Iestyn dan yr iarll; yng nghyngor Caerloyw ar 29 Mehefin "
    "1175 daeth yr Arglwydd Rhys ar flaen tywysogion y de, yn eu plith Morgan ap Caradog ab Iestyn, a olynodd ei dad yn "
    "Aberafan ac a oedd yn fab i Wladus chwaer Rhys, a Gruffudd o Senghennydd, mab Ifor Bach; yn 1185 llosgodd gwrthryfel "
    "mawr Gaerdydd a Chynffig a gwarchae ar gastell Nedd mor dynn nes gyrru marchogion ar y môr, ac roedd Morgan ap Caradog, "
    "arglwydd yn 1188, yn fwyaf tebyg yn un o’r arweinwyr."),
   _L2URL)

_c("f24a-lloyd2-gwen", ("Lloyd", "Lloyd"), "The close of the twelfth century and the rivalry of Llywelyn and Gwenwynwyn, pp. 583–585, 612–617", _LLOYD2,
   ("Gwenwynwyn’s accession was followed by attacks on the English border so formidable that in September 1196 the "
    "justiciar, Archbishop Hubert, came in person; his army besieged Gwenwynwyn’s castle of Trallwng (Pool), failed to scale "
    "the walls and got in by undermining them, letting the garrison go with the honours of war; before the end of the year "
    "Gwenwynwyn recovered the castle and let the enemy retire unscathed in battle array; Lloyd thinks the view that Powis "
    "Castle, ‘Y Castell Coch’, marks the early castle of Trallwng without foundation, since Powis lies in the township of "
    "Trallwm Gollen; from the first he had no designs on his kinsmen of northern Powys but looked south, to reclaim for Powys "
    "its old predominance in Mid Wales; in 1197 he gave troops to Maelgwn, who took the town and castle of Aberystwyth, and "
    "Gruffudd ap Rhys fell into Maelgwn’s hands and was made over to Gwenwynwyn, who soon received the border castle of Carreg "
    "Hofa; these successes led him to dream of still greater conquests; the thirteenth century is the age of the two "
    "Llywelyns; in August 1202 Llywelyn raised a force against southern Powys, joined by the princes of the north except Elise "
    "ap Madog of Penllyn, but the clergy made peace before the rivals came to blows; the deciding influence was the English "
    "crown, and John’s accession in April 1199 was of much importance for Wales.",
    "Dilynwyd dyfodiad Gwenwynwyn i rym gan ymosodiadau ar y ffin mor gryf nes i’r ustus, yr Archesgob Hubert, ddod ei hun ym "
    "Medi 1196; gwarchaeodd ei fyddin ar gastell Gwenwynwyn yn y Trallwng, methu dringo’r muriau, a mynd i mewn drwy gloddio "
    "danynt, gan adael i’r gwarchodlu fynd ag anrhydedd rhyfel; cyn diwedd y flwyddyn adenillodd Gwenwynwyn y castell a "
    "gadael i’r gelyn ymadael yn ddianaf mewn trefn brwydr; nid yw Lloyd yn derbyn mai Castell Powis, ‘Y Castell Coch’, yw "
    "safle castell cynnar y Trallwng, gan ei fod yn nhrefgordd Trallwm Gollen; o’r dechrau nid oedd ganddo fryd ar ei "
    "geraint yng ngogledd Powys ond edrychai tua’r de, i adennill i Bowys ei hen flaenoriaeth yng nghanolbarth Cymru; yn 1197 "
    "rhoddodd filwyr i Faelgwn, a gipiodd dref a chastell Aberystwyth, a syrthiodd Gruffudd ap Rhys i ddwylo Maelgwn a’i "
    "drosglwyddo i Wenwynwyn, a gafodd yn fuan gastell Carreg Hofa ar y ffin; arweiniodd y llwyddiannau hyn ef i freuddwydio am "
    "fwy; y drydedd ganrif ar ddeg yw oes y ddau Lywelyn; yn Awst 1202 cododd Llywelyn lu yn erbyn de Powys, gyda thywysogion "
    "y gogledd ond Elise ap Madog o Benllyn, ond gwnaeth y glerigaeth heddwch cyn i’r ddau ymladd; y grym a benderfynai oedd "
    "coron Lloegr, ac roedd dyfodiad John yn Ebrill 1199 o bwys mawr i Gymru."),
   _L2URL)

_c("f24a-lloyd2-pentraeth", ("Lloyd", "Lloyd"), "Owain Gwynedd and the sons of Owain, pp. 499–500, 549–550", _LLOYD2,
   ("In 1157 Henry II’s fleet anchored in the harbour of Moelfre and knights landed for plunder, sparing neither Llanbedr "
    "Goch nor Llanfair Mathafarn Eithaf; in the night the men of the island mustered, and next day a battle ‘vindicated the "
    "outraged honour of the saints of Mon’: Henry fitz Henry, son of Henry I by Nest of Pembroke, fell beneath a shower of "
    "lances and his half-brother Robert fitz Stephen escaped badly wounded to the ships; O Oes Gwrtheyrn and the poet "
    "Gwalchmai place the battle at Tal Moelfre, and Lloyd knows no Moelfre in Anglesey but the one on the east coast; Brenhinedd y Saesson names Aber Menai as the landing place, and if so Gwalchmai’s line ‘A menai heb drai o drallanw gwaedryar’, ‘And Menai ebbed not, for the inflowing of the streams of blood’, is the more to the point; after "
    "Pentraeth peace reigned in Gwynedd for a season and the sons of Owain agreed on a partition; the death of Cadwaladr on "
    "the night of 29 February 1172 increased the divisible stock; an elegy by Seisyll Bryffwrch styles Iorwerth Drwyndwn "
    "‘ruler of Arfon’ and his grave is said to be at Penmachno, at the head of the Conwy valley, and there is good ground for "
    "the tradition that he held Nanconwy with its castle of Dolwyddelan; Maelgwn received Anglesey, and Cynan, it may be "
    "conjectured, held Ardudwy, Eifionydd and Meirionnydd, afterwards held by his sons; Pentraeth illustrates how fosterage "
    "put the attachment of foster-brothers brought up under one roof in place of the affection of brothers in blood (cf. "
    "Gerald, Description of Wales, ii. 4); Llywelyn ab Iorwerth Drwyndwn is indexed as Iorwerth’s son.",
    "Yn 1157 angorodd llynges Harri II yn harbwr Moelfre a glaniodd marchogion i ysbeilio, heb arbed Llanbedr-goch na Llanfair "
    "Mathafarn Eithaf; yn y nos ymgasglodd gwŷr yr ynys, a thrannoeth bu brwydr a ‘vindicated the outraged honour of the "
    "saints of Mon’: syrthiodd Harri fitz Harri, mab Harri I a Nest o Benfro, dan gawod o waywffyn, a dihangodd ei hanner "
    "brawd Robert fitz Stephen at y llongau wedi’i glwyfo’n dost; mae O Oes Gwrtheyrn a’r bardd Gwalchmai yn gosod y frwydr "
    "yn Nhal Moelfre, ac ni ŵyr Lloyd am Foelfre ym Môn ond yr un ar yr arfordir dwyreiniol; mae Brenhinedd y Saesson yn enwi Aber Menai yn fan glanio, ac os felly mae llinell Gwalchmai ‘A menai heb drai o drallanw gwaedryar’ (‘And Menai ebbed not, for the inflowing of the streams of blood’) yn fwy i’r pwynt; wedi Pentraeth bu heddwch yng "
    "Ngwynedd am dymor a chytunodd meibion Owain ar rannu’r tir; ychwanegodd marw Cadwaladr ar nos 29 Chwefror 1172 at y "
    "tir i’w rannu; mae marwnad gan Seisyll Bryffwrch yn galw Iorwerth Drwyndwn yn ‘rheolwr Arfon’ a dywedir bod ei fedd ym "
    "Mhenmachno, ar ben Dyffryn Conwy, ac mae sail dda i’r traddodiad iddo ddal Nanconwy a’i chastell Dolwyddelan; cafodd "
    "Maelgwn Fôn, a Chynan, gellir tybio, Ardudwy, Eifionydd a Meirionnydd, a ddaliwyd wedyn gan ei feibion; mae Pentraeth yn "
    "dangos sut y rhoddai maeth serch brodyr maeth a fagwyd dan yr un to yn lle serch brodyr gwaed (cymh. Gerallt, Disgrifiad "
    "o Gymru, ii. 4); mynegeir Llywelyn ab Iorwerth Drwyndwn yn fab i Iorwerth."),
   _L2URL)

_c("f24a-lloyd1-clynnog", ("Lloyd", "Lloyd"), "The age of the sea-rovers, and Rhun ap Maelgwn, pp. 168–169, 344–345, 349–351", _LLOYD1,
   ("In 969 Ieuaf was taken prisoner by his brother Iago and seems to have been held until 988; Iago, after a defeat in "
    "974, was taken captive in 979 by Hywel ab Ieuaf, who became king of Gwynedd and held it six years; on his death in 985 "
    "his brother Cadwallon succeeded, and in 986 Maredudd ab Owain of Deheubarth invaded, slew the new king and annexed "
    "Gwynedd, and the line of Idwal the Bald lost its royal rights for some years; in 983 Ælfhere of Mercia acted with Hywel "
    "ab Ieuaf in an attack on Einion ab Owain, who repelled it with much slaughter; scarcely a year passed without a raid on "
    "some important place; Anglesey, Llŷn, Dyfed and the Severn shores suffered most; save the sack of Aberffraw in 968, the "
    "places raided were sites of important churches: Holyhead 961, Tywyn 963, Penmon 971, Clynnog 978, Mynyw 982, 988 and "
    "999, and in 988 Llanbadarn Fawr, Llandudoch, Llanilltud and Llancarfan; much plunder was in captives for sale, the Danes "
    "being traders as well as pirates; the oldest copy of the Venedotian Laws tells how Elidyr the Bounteous was slain by the "
    "men of Arfon at Aber Meweddus, not far from Clynnog, bringing a punitive expedition under Rhydderch Hael and Clydno "
    "Eiddin, and how Rhun led a counter-expedition as far as the Forth; the story was recorded to support Arfon’s claim to "
    "lead the van of the host of Gwynedd, and probably rests on fact; Eben Fardd in Cyff Beuno (1863) noted the brook ‘yr afon "
    "Wefus’ running into the Desach from Bron yr Erw, and ‘Moweddus’ is among the possessions of Clynnog church.",
    "Yn 969 carcharwyd Ieuaf gan ei frawd Iago, a bu’n gaeth hyd 988 mae’n debyg; wedi colled yn 974, daliwyd Iago yn 979 gan "
    "Hywel ab Ieuaf, a ddaeth yn frenin Gwynedd am chwe blynedd; pan fu farw yn 985 dilynwyd ef gan ei frawd Cadwallon, ac yn "
    "986 goresgynnodd Maredudd ab Owain o Ddeheubarth, lladd y brenin newydd ac uno Gwynedd â’r de, a chollodd llinach Idwal "
    "Foel ei hawliau brenhinol am rai blynyddoedd; yn 983 ymunodd Ælfhere o Fersia â Hywel ab Ieuaf i ymosod ar Einion ab "
    "Owain, a’u gyrrodd yn ôl â lladdfa fawr; prin yr âi blwyddyn heb gyrch ar le o bwys; dioddefodd Môn, Llŷn, Dyfed a "
    "glannau Hafren fwyaf; ar wahân i ysbeilio Aberffraw yn 968, safleoedd eglwysi pwysig oedd y mannau a ysbeiliwyd: Caergybi "
    "961, Tywyn 963, Penmon 971, Clynnog 978, Mynyw 982, 988 a 999, ac yn 988 Llanbadarn Fawr, Llandudoch, Llanilltud a "
    "Llancarfan; caethion i’w gwerthu oedd llawer o’r ysbail, gan fod y Daniaid yn fasnachwyr yn ogystal â môr-ladron; mae’r "
    "copi hynaf o Gyfraith Gwynedd yn adrodd fel y lladdwyd Elidir Mwynfawr gan wŷr Arfon yn Aber Meweddus, heb fod ymhell o "
    "Glynnog, gan ddwyn cyrch dial dan Rydderch Hael a Chlydno Eidyn, ac fel yr arweiniodd Rhun lu hyd at Afon Forth; "
    "cofnodwyd yr hanes i gefnogi hawl Arfon i flaen y gad yng Ngwynedd, ac mae’n debyg ei fod yn seiliedig ar ffaith; nododd "
    "Eben Fardd yn Cyff Beuno (1863) y nant ‘yr afon Wefus’ sy’n rhedeg i’r Ddesach o Fron yr Erw, ac mae ‘Moweddus’ ymhlith "
    "eiddo eglwys Clynnog."),
   _L1URL)

_c("f24a-lloyd1-tathan", ("Lloyd", "Lloyd"), "Caerwent, St Tathan and Asser, pp. 82, 274, 279–280, 266–267 notes", _LLOYD1,
   ("Since the days of St Tathan Caerwent was the ecclesiastical and not the civil centre of Gwent; the saint was reputed a "
    "famous teacher, head of a studium of the same monastic type as Illtud’s; he founded a clas of the first rank, directed "
    "by an abbot; all the men of Gwent revered him as the father of their land, its guardian and the avenger of its wrongs; "
    "the palace to which King Caradog ab Ynyr moved when he resigned Caerwent to Tathan lay between the city and the Severn, "
    "perhaps at Caldicot; his Life, a saint’s day homily by a Norman writer, is printed in the Cambro-British Saints; the "
    "church is now St Stephen’s but Tathan was the original patron (Annals of Tewkesbury, 1235; Iolo MSS.); the Book of "
    "Llandaff names an ‘abbas guentonie urbis’, a ‘lector urbis guenti’ and five ‘presbiteri tathiu’, clergy of Caerwent; "
    "Caerwent’s walls enclosed some 40 acres within 10 miles of Caerleon, raised late in the Roman period; Asser, called to "
    "Alfred’s court, was kept for many months by illness at ‘Wintonia’, which Stevenson reads as Caerwent, an ancient "
    "ecclesiastical centre founded by Tathiu or Tatheus and on the Roman road from Wessex to St Davids; Asser died bishop of "
    "Sherborne about 910.",
    "Ers dyddiau Sant Tathan roedd Caerwent yn ganolfan eglwysig ac nid sifil Gwent; cofid y sant fel athro enwog, pennaeth "
    "‘studium’ o’r un math â’r eiddo Illtud; sefydlodd glas o’r radd flaenaf, dan abad; parchai holl wŷr Gwent ef fel tad eu "
    "gwlad, ei gwarcheidwad a dialydd ei cham; roedd y llys y symudodd y Brenin Caradog ab Ynyr iddo wrth ildio Caerwent i "
    "Dathan rhwng y ddinas a Môr Hafren, efallai yng Nghil-y-coed; pregeth gŵyl sant gan awdur Normanaidd yw ei Fuchedd, a "
    "argraffwyd yn y Cambro-British Saints; eglwys Sant Steffan yw hi bellach ond Tathan oedd y nawddsant cyntaf (Annales "
    "Tewkesbury, 1235; Llawysgrifau Iolo); mae Llyfr Llandaf yn enwi ‘abbas guentonie urbis’, ‘lector urbis guenti’ a phum "
    "‘presbiteri tathiu’, clerigwyr Caerwent; amgylchynai muriau Caerwent tua 40 erw o fewn 10 milltir i Gaerllion, a "
    "godwyd yn hwyr yn y cyfnod Rhufeinig; cadwyd Asser, a alwyd i lys Alffred, am fisoedd gan salwch yn ‘Wintonia’, a "
    "ddarllenir gan Stevenson fel Caerwent, hen ganolfan eglwysig a sefydlwyd gan Tathiu neu Tatheus ac ar y ffordd Rufeinig "
    "o Wessex i Dyddewi; bu Asser farw’n esgob Sherborne tua 910."),
   _L1URL)

_c("f24a-lloyd1-argoed", ("Lloyd", "Lloyd"), "The struggle of the Cymry and the English, pp. 163–165", _LLOYD1,
   ("The Saxon Genealogies, put together at the end of the seventh century and now at the end of the Historia Brittonum, "
    "say that against Theodric son of Ida (572–579) ‘Urien and his sons valiantly did battle’, and that against Hussa "
    "(585–592) four kings fought, Urien, Rhydderch the Aged, Gwallog and Morgan; Lloyd, following Rhys, thinks this "
    "struggle created the national name of Cymry: the Britons, Brython, of the whole line from the Severn to the Forth agreed "
    "to take the common name Combroges, ‘fellow-countrymen’, fighting for freedom, which explains its late appearance, its "
    "extension to the North, still kept in Cumberland, ‘the land of the Cymry’, and its failure to reach Devon, Cornwall and "
    "Brittany, kin but not allies; the leaders were the Men of the North, Gwŷr y Gogledd, among them Llywarch the Aged, "
    "Clydno Eiddin, Gwrgi and his brother Peredur and Gwenddoleu ap Ceidio, who seem to be real historical persons, fighting "
    "under local leaders; the writer of the Genealogies had a special interest in Urien, the most brilliant war-leader on the "
    "British side, who besieged the English for three days and three nights on the island of Lindisfarne (Insula Metcaud) "
    "and died in the course of the expedition; he also names Urien’s son Rhun and great-granddaughter Rhieinmelth; Urien of "
    "Rheged remained a figure of importance in Welsh tradition for many centuries; Rhydderch ap Tudwal, Rhydderch the Aged, "
    "later called Hael, is named in Adomnán’s Life of St Columba, written at the end of the seventh century, as a friend of "
    "the saint who ruled at the Rock of Clyde, Alclud, now Dumbarton.",
    "Dywed yr Achau Seisnig, a luniwyd ddiwedd y seithfed ganrif ac sydd bellach ar ddiwedd yr Historia Brittonum, i ‘Urien "
    "a’i feibion’ ymladd yn ddewr yn erbyn Theodric fab Ida (572–579), ac i bedwar brenin, Urien, Rhydderch Hen, Gwallog a "
    "Morgan, ymladd yn erbyn Hussa (585–592); cred Lloyd, gan ddilyn Rhys, mai’r frwydr hon a greodd yr enw cenedlaethol "
    "Cymry: cytunodd y Brython ar hyd y llinell o Hafren i Forth i arddel yr enw cyffredin Combroges, ‘cydwladwyr’, yn ymladd "
    "dros ryddid, sy’n egluro ymddangosiad hwyr yr enw, ei ledu i’r Gogledd, lle cedwir ef yn Cumberland, ‘gwlad y Cymry’, a’i "
    "fethiant i gyrraedd Dyfnaint, Cernyw a Llydaw, a oedd yn geraint ond nid yn gynghreiriaid; yr arweinwyr oedd Gwŷr y "
    "Gogledd, yn eu plith Llywarch Hen, Clydno Eidyn, Gwrgi a’i frawd Peredur a Gwenddolau ap Ceidio, a ymddengys yn bobl "
    "hanesyddol, yn ymladd dan arweinwyr lleol; roedd gan awdur yr Achau ddiddordeb arbennig yn Urien, rhyfelwr disgleiriaf "
    "y Brython, a warchaeodd ar y Saeson am dri diwrnod a thair nos ar ynys Lindisfarne (Insula Metcaud) ac a fu farw yn ystod "
    "yr ymgyrch; mae hefyd yn enwi Rhun fab Urien a’i or-wyres Rhieinmelth; bu Urien Rheged yn ffigwr o bwys yn nhraddodiad "
    "Cymru am ganrifoedd; enwir Rhydderch ap Tudwal, Rhydderch Hen, a elwid wedyn yn Hael, ym Muchedd Columba gan Adomnán, "
    "a ysgrifennwyd ddiwedd y seithfed ganrif, fel cyfaill i’r sant a deyrnasai yn Alclud, Dumbarton heddiw."),
   _L1URL)

_c("f24a-lloyd1-gwladys", ("Lloyd", "Lloyd"), "Brycheiniog, Glywysing and Gwynllŵg, pp. 158–159, 270–271, 278", _LLOYD1,
   ("Brycheiniog’s foundation was ascribed to Brychan, of Irish origin on his father’s side at least, from whom the land took the name it has borne ever since; the story-tellers of Brecknock had much to tell of his deeds of prowess; twelve sons and twenty-four "
    "daughters, most said to have taken the religious life, are given him in the old lists; the earliest references are in "
    "Gerald and Walter Map, who knew Brecknock and its people; the tract De Situ Brecheniauc in Cotton MS Vespasian A. xiv, "
    "written about 1200 and probably copied from an older source, has the earliest account of his origin and descendants; "
    "the later kings of Brycheiniog traced their descent to him through his son Rhain Dremrudd, and he may be regarded as the "
    "real founder of the dynasty; the land of Glywysing between the Tawe and the Usk was the special domain of Cadog, sprung "
    "from its princely house, his father Gwynllyw giving his name to the cantref of Gwynllwg; the cantref between the Rhymni "
    "and the Usk took from Gwynllyw, son of Glywys, the name Gwynllwg, surviving as Wentloog; on a height near the mouth of "
    "the Usk, looking over the marshy flats of the Severn estuary, was the church of Gwynllyw (now St Woolos), served by a "
    "clas ruled in later times by a dean and endeared to the cantref by many stories of help to the men of Gwynllwg in need; "
    "Bassaleg, a ‘basilica’ of high standing whose old traditions were submerged by the Norman Conquest, was the mother church "
    "of most of the land between the Rhymni and the Ebbw.",
    "Priodolid sefydlu Brycheiniog i Frychan, o dras Wyddelig ar ochr ei dad o leiaf, a roes i’r wlad yr enw a ddygodd byth er hynny; roedd gan storïwyr Brycheiniog lawer i’w adrodd am ei wrhydri; rhoddir iddo yn yr hen restrau ddeuddeg mab a "
    "phedair merch ar hugain, y rhan fwyaf, meddir, wedi troi at fywyd crefydd; mae’r cyfeiriadau cynharaf gan Gerallt a "
    "Walter Map, a adwaenai Frycheiniog a’i phobl; mae’r tract De Situ Brecheniauc yn llawysgrif Cotton Vespasian A. xiv, a "
    "ysgrifennwyd tua 1200 ac a gopïwyd, mae’n debyg, o ffynhonnell hŷn, yn rhoi’r hanes cynharaf am ei dras a’i ddisgynyddion; "
    "olrheiniai brenhinoedd diweddarach Brycheiniog eu llinach iddo trwy ei fab Rhain Dremrudd, a gellir ei ystyried yn wir "
    "sylfaenydd y llinach; Glywysing rhwng Tawe ac Wysg oedd tir arbennig Cadog, o’i thylwyth tywysogaidd, a’i dad Gwynllyw a "
    "roes ei enw i gantref Gwynllŵg; cymerodd y cantref rhwng Rhymni ac Wysg yr enw Gwynllŵg oddi wrth Wynllyw fab Glywys, a "
    "pharha fel Wentloog; ar fryn ger aber Wysg, yn edrych dros wastatir corsiog aber Hafren, roedd eglwys Gwynllyw (Sant "
    "Gwynllyw heddiw), dan glas a reolid wedyn gan ddeon ac yn annwyl i’r cantref am lawer stori am gymorth i wŷr Gwynllŵg; "
    "Basaleg, ‘basilica’ o fri y boddwyd ei hen draddodiadau gan y goresgyniad Normanaidd, oedd mam-eglwys y rhan fwyaf o’r "
    "tir rhwng Rhymni ac Ebwy."),
   _L1URL)

_c("f24a-lloyd1-cynwyl", ("Lloyd", "Lloyd"), "Bangor on the Dee, Augustine and Chester, and the commote of Caeo, pp. 80, 173–174, 180–181, 263", _LLOYD1,
   ("To Augustine’s second conference came seven British bishops and many learned men, especially, says Bede, from the "
    "great monastery of Bangor, presided over then by abbot Dunod; this is Bangor on the Dee, established in the middle of "
    "the sixth century by Deiniol, founder of the original Bangor on the Menai; Augustine asked them to keep the Roman Easter, "
    "complete baptism as at Rome and join him in preaching to the English, and to none of these would the Britons consent, "
    "nor accept him as archbishop; the conference was probably held not far from Bangor, and of Augustine’s Oak, the place of the first meeting, Lloyd favours Aust, known in Welsh as Penrhyn Awstin; at the battle of Chester many hundreds of monks of Bangor, after a three days’ fast, prayed "
    "for their countrymen; Æthelfrith, told why, said that if they cried to their God against him they fought against him, "
    "and ordered them attacked, and twelve hundred are said to have been slain, ‘a piteous tragedy’; Bede says Æthelfrith’s "
    "victory cost him considerable loss; the seventh commote of Cantref Mawr was Caeo, taking in the upper Cothi valley and "
    "forming the heart of the cantref, ‘the inmost retreat in a land where nature ever gave the sons of the soil her kindly, "
    "overshadowing protection’; Gerald called Cantref Mawr, thick with woods, the safest refuge of the people of south Wales; "
    "a Roman road from Llanio can be traced to the ancient mines of Gogofau on the Cothi.",
    "I ail gynhadledd Awstin daeth saith esgob Brythonig a llawer o wŷr dysgedig, yn enwedig, medd Beda, o fynachlog fawr "
    "Bangor, a lywyddid bryd hynny gan yr abad Dunod; Bangor Is-coed yw hon, a sefydlwyd ganol y chweched ganrif gan Ddeiniol, "
    "sylfaenydd y Bangor wreiddiol ar Fenai; gofynnodd Awstin iddynt gadw’r Pasg Rhufeinig, cwblhau bedydd fel yn Rhufain ac "
    "ymuno ag ef i bregethu i’r Saeson, ac ni chytunai’r Brythoniaid i ddim o’r rhain, na’i dderbyn yn archesgob; mae’n debyg i’r gynhadledd gael ei chynnal heb fod ymhell o Fangor, ac am Dderwen Awstin, man y cyfarfod cyntaf, mae Lloyd yn ffafrio Aust, a elwid yn Gymraeg yn Benrhyn Awstin; ym mrwydr "
    "Caer gweddïodd cannoedd o fynaich Bangor, wedi ympryd tri diwrnod, dros eu cydwladwyr; dywedodd Æthelfrith, o glywed "
    "pam, eu bod yn ymladd yn ei erbyn os gwaeddent ar eu Duw yn ei erbyn, a gorchmynnodd ymosod arnynt, a dywedir i ddeuddeg "
    "cant gael eu lladd, ‘a piteous tragedy’; dywed Beda i fuddugoliaeth Æthelfrith gostio’n ddrud iddo; seithfed cwmwd y "
    "Cantref Mawr oedd Caeo, yn cynnwys rhan uchaf dyffryn Cothi ac yn galon i’r cantref, ‘the inmost retreat in a land where "
    "nature ever gave the sons of the soil her kindly, overshadowing protection’; galwodd Gerallt y Cantref Mawr, trwchus ei "
    "goed, yn lloches ddiogelaf pobl de Cymru; gellir olrhain ffordd Rufeinig o Lanio hyd at hen fwynfeydd Gogofau ar Gothi."),
   _L1URL)

# ================================================================ people/james-mansergh
ADD["person:james-mansergh"] = dict(
    en=[
        "## Stone from Glamorgan",
        "Before any lake could fill the drowned valley, Mansergh’s dams had to be built, and that took an army of men. Over the whole life of the Elan scheme some 50,000 men worked on it, and the cost came to £6 million.[[cite:f24a-elan-trust]]",
        "The dams were built in two stages, first in the Elan valley and later in the Claerwen. The foundations of another dam, Dol y Mynach, were laid in the first stage, because its site would have been under water once Caban Coch had filled. The rock of the valley itself was good enough only for the inside of the dams. The hand-cut facing stones that give them their fine, even look were carried up from Glamorgan.[[cite:f24a-elan-trust]]",
        "Life in the workers’ village was strictly ordered. Single men lived eight to a house, sharing it with a married couple, and a guard watched for anyone bringing in drink or coming in without leave. Children went to school until they were eleven, and after that they were expected to work. There was a hospital for the injured, an isolation hospital, a bath house, a library, a public hall, a shop, and even street lights, powered by the water itself.[[cite:f24a-elan-trust]]",
        "## The Dam Under the Water",
        "Some of the cleverest work of the scheme is hidden under the lakes. The bottom of Caban Coch reservoir lies too low for water to run from it to Birmingham by gravity, so a dam was built under the water at Garreg Ddu. It holds back the water on its upstream side, so that there is always water at the Foel tower to be drawn off.[[cite:f24a-elan-trust]]",
        "At the Foel tower the water passes through screens and into a brick-lined tunnel to a set of thirty filter beds. These were not in the first plan. They were added after blockages in a similar scheme that supplied Liverpool, and to keep the fall of 1 in 2,300 they had to be built high on the hillside east of Caban Coch, at great extra cost.[[cite:f24a-elan-trust]]",
        "From there the aqueduct follows the lie of the land rather than a straight line, and it drops only 52 metres on its way to Frankley. The water takes about three days to reach Birmingham. The aqueduct was built by outside contractors in sections from 1896, and the first steady flow ran through it on 28 July 1904. Little of it can be seen today but its red-brick service buildings and the fine bridges where it crosses the river valleys.[[cite:f24a-elan-trust]]",
        "## Claerwen, the Second Stage",
        "Mansergh did not live to see the last part of the plan. The second stage, in the Claerwen valley, was held up by the First World War, and work did not begin until 1946. By then engineering had moved on, and in place of three smaller dams one great dam was built.[[cite:f24a-elan-trust]]",
        "The Claerwen dam is made of concrete, but it was faced with stone so that it would sit well beside the older dams. Its masonry was the work of about a hundred Italian stonemasons, because most British masons were then busy rebuilding the House of Commons and the other buildings damaged in the war. In all some 470 men worked on it, living in the villages round about. It was finished in 1952, and on 23 October that year Queen Elizabeth II came to open it.[[cite:f24a-elan-trust]]",
        "With Claerwen the water that could be drawn for Birmingham almost doubled. Today an average of 360 million litres a day can be taken from the valley for the city, while water is also let down the River Elan, and through it the Wye, so that south Wales can share in it in a dry season.[[cite:f24a-elan-trust]]",
        "So the scheme that Mansergh first pointed to in 1870 was finished almost half a century after his death. His aqueduct still carries the water of Cwm Elan to Birmingham by gravity alone, and the stones from Glamorgan still face the dams he planned.[[cite:f24a-elan-trust]]",
    ],
    cy=[
        "## Cerrig o Forgannwg",
        "Cyn y gallai unrhyw lyn lenwi’r cwm a foddwyd, roedd yn rhaid codi argaeau Mansergh, ac roedd angen byddin o ddynion i wneud hynny. Dros holl oes cynllun Elan bu tua 50,000 o ddynion yn gweithio arno, a daeth y gost i £6 miliwn.[[cite:f24a-elan-trust]]",
        "Codwyd yr argaeau mewn dau gyfnod, yn gyntaf yng nghwm Elan ac yn ddiweddarach yng Nghlaerwen. Gosodwyd sylfeini argae arall, Dol y Mynach, yn y cyfnod cyntaf, gan y byddai ei safle dan ddŵr unwaith y byddai Caban Coch wedi llenwi. Dim ond ar gyfer y tu mewn i’r argaeau yr oedd craig y cwm ei hun yn ddigon da. Cludwyd y cerrig wyneb a naddwyd â llaw, sy’n rhoi iddynt eu golwg gain a gwastad, i fyny o Forgannwg.[[cite:f24a-elan-trust]]",
        "Roedd bywyd ym mhentref y gweithwyr yn drefnus iawn. Roedd dynion dibriod yn byw wyth i dŷ, gan ei rannu â gŵr a gwraig, ac roedd gwyliwr yn cadw llygad am unrhyw un a ddôi â diod i mewn neu a ddôi heb ganiatâd. Âi’r plant i’r ysgol hyd nes eu bod yn un ar ddeg oed, ac wedi hynny disgwylid iddynt weithio. Roedd yno ysbyty i’r rhai a anafwyd, ysbyty ynysu, baddondy, llyfrgell, neuadd gyhoeddus, siop, a hyd yn oed goleuadau stryd, wedi’u gyrru gan y dŵr ei hun.[[cite:f24a-elan-trust]]",
        "## Yr Argae Dan y Dŵr",
        "Mae peth o waith mwyaf clyfar y cynllun ynghudd dan y llynnoedd. Mae gwaelod cronfa Caban Coch yn rhy isel i ddŵr redeg ohoni i Birmingham wrth ddisgyrchiant, felly codwyd argae dan y dŵr yng Ngarreg Ddu. Mae’n dal y dŵr yn ôl ar yr ochr uchaf, fel bod dŵr i’w godi wrth Dŵr y Foel bob amser.[[cite:f24a-elan-trust]]",
        "Wrth Dŵr y Foel mae’r dŵr yn mynd trwy sgriniau ac i dwnnel wedi’i leinio â brics at dri deg o welyau hidlo. Nid oedd y rhain yn y cynllun cyntaf. Fe’u hychwanegwyd ar ôl tagfeydd mewn cynllun tebyg a gyflenwai Lerpwl, ac i gadw’r cwymp o 1 mewn 2,300 bu’n rhaid eu codi’n uchel ar y llethr i’r dwyrain o Gaban Coch, ar gost fawr.[[cite:f24a-elan-trust]]",
        "Oddi yno mae’r draphont ddŵr yn dilyn siâp y tir yn hytrach na llinell syth, a dim ond 52 metr y mae’n disgyn ar ei ffordd i Frankley. Mae’r dŵr yn cymryd tua thri diwrnod i gyrraedd Birmingham. Codwyd y draphont fesul darn gan gontractwyr o’r tu allan o 1896 ymlaen, a llifodd y dŵr yn ddi-dor drwyddi gyntaf ar 28 Gorffennaf 1904. Ychydig ohoni sydd i’w weld heddiw ond ei hadeiladau gwasanaeth o frics coch a’r pontydd cain lle mae’n croesi’r dyffrynnoedd.[[cite:f24a-elan-trust]]",
        "## Claerwen, yr Ail Gyfnod",
        "Ni fu Mansergh fyw i weld rhan olaf y cynllun. Cafodd yr ail gyfnod, yng nghwm Claerwen, ei ddal yn ôl gan y Rhyfel Byd Cyntaf, ac ni ddechreuodd y gwaith tan 1946. Erbyn hynny roedd peirianneg wedi symud ymlaen, ac yn lle tri argae llai codwyd un argae mawr.[[cite:f24a-elan-trust]]",
        "Mae argae Claerwen wedi’i wneud o goncrit, ond rhoddwyd wyneb o gerrig arno er mwyn iddo weddu i’r argaeau hŷn. Gwaith tua chant o seiri maen o’r Eidal oedd ei waith maen, gan fod y rhan fwyaf o seiri maen Prydain yn brysur ar y pryd yn ailgodi Tŷ’r Cyffredin a’r adeiladau eraill a ddifrodwyd yn y rhyfel. At ei gilydd bu tua 470 o ddynion yn gweithio arno, yn byw yn y pentrefi o gwmpas. Fe’i gorffennwyd yn 1952, ac ar 23 Hydref y flwyddyn honno daeth y Frenhines Elizabeth II i’w agor.[[cite:f24a-elan-trust]]",
        "Gyda Chlaerwen bu bron i’r dŵr y gellid ei godi i Birmingham ddyblu. Heddiw gellir codi 360 miliwn litr y dydd ar gyfartaledd o’r cwm i’r ddinas, tra gollyngir dŵr hefyd i lawr afon Elan, a thrwyddi i afon Gwy, fel y gall de Cymru gael rhan ohono mewn tymor sych.[[cite:f24a-elan-trust]]",
        "Felly cafodd y cynllun y cyfeiriodd Mansergh ato gyntaf yn 1870 ei orffen bron hanner canrif ar ôl ei farw. Mae ei draphont ddŵr yn dal i gludo dŵr Cwm Elan i Birmingham wrth ddisgyrchiant yn unig, ac mae’r cerrig o Forgannwg yn dal ar wyneb yr argaeau a gynlluniodd.[[cite:f24a-elan-trust]]",
    ],
)

# ================================================================ people/annie-hughes-griffiths
ADD["person:annie-hughes-griffiths"] = dict(
    en=[
        "## The Words of the Appeal",
        "The Temple of Peace gave her cause a home in stone, but the appeal of 1923 was made of words and names. The idea of sending the women of Wales to America came from Gwilym Davies, the director of the Welsh League of Nations Union, which had been formed in 1922 and which Annie Hughes Griffiths led. The appeal spoke of the sacrifices of the war and of the long shared history of Wales and America.[[cite:mx-petition-wwi]]",
        "Its words were plain and strong. ‘We long for the day when the affairs of Nations shall be subject no longer to the verdict of the sword,’ it said, and ‘The future is big with hope if we as the women of this generation do our part.’[[cite:mx-petition-unric]]",
        "Any woman over eighteen could sign, and the campaign drew in women from every background and every political view. That was all the more remarkable because most women in Wales did not have the vote until 1928.[[cite:mx-petition-unric]]",
        "## Seven Miles of Names",
        "When it was done, the appeal was said to be seven miles long.[[cite:ma-petition-nlw]] Its 390,296 names stand on some 7,500 to 8,000 sheets, kept today in 33 boxes. Sheets from one district are mostly kept together, but the whole is not arranged by place.[[cite:pz-torf-help]] The names were about thirty per cent of the women of Wales at the time, and the canvassers reached almost every household in the land.[[cite:mx-petition-unric]]",
        "Among the sheets are the marks of women who could not write and signed with a cross, and on one, from Stanley Street in Senghennydd, a signature is followed by the words ‘No More War’. Catrin Stevens of Women’s Archive Wales counts 412 local organisers behind the work.[[cite:pz-pp-launch]]",
        "## A Peace Tour of America",
        "Mary Ellis went ahead as the first delegate and arrived in New York in January 1924, and that month Eleanor Roosevelt met her and the other delegates. Carrie Chapman Catt, the great campaigner for votes for women, was among the friends of the appeal.[[cite:mx-petition-wwi]]",
        "In Washington the delegates presented the appeal to the National Committee for the Prevention of War, and then they toured the country, giving speeches and talking to the press.[[cite:mx-petition-wwi]] Annie Hughes Griffiths kept a diary of the two-month Peace Tour, which took her to Chicago, Utah and Los Angeles.[[cite:mx-petition-unric]] The visit helped to lead to the founding of the National Committee on the Cause and Cure of War.[[cite:mx-petition-wwi]]",
        "## Every Name Found Again",
        "For almost a century the chest and its sheets stayed in Washington, and in Wales the story was nearly forgotten. Then in 2014 papers about the appeal were found in the Temple of Peace in Cardiff, and in 2018 the group Heddwch Nain/Mam-gu was founded to carry the story on.[[cite:mx-petition-wwi]]",
        "The petition and its oak chest reached the National Library of Wales on 29 March 2023.[[cite:pz-npr-2023]] Every page has now been photographed and put online, and volunteers are reading the names one by one so that they can be searched.[[cite:pz-nlw-digitised]] On the Library’s website anyone can now look for a name, a house, a street or a place, and perhaps find a grandmother or great-grandmother who signed for peace in 1923.[[cite:pz-pp-launch]]",
        "It is the best memorial Annie Hughes Griffiths could have. The names she carried across the Atlantic are home again in Aberystwyth, the town where she spent her last years.[[cite:pz-nlw-home]]",
    ],
    cy=[
        "## Geiriau’r Apêl",
        "Rhoddodd y Deml Heddwch gartref o garreg i’w hachos, ond o eiriau ac enwau y gwnaed apêl 1923. Daeth y syniad o anfon menywod Cymru i America gan Gwilym Davies, cyfarwyddwr Undeb Cynghrair y Cenhedloedd yng Nghymru, a ffurfiwyd yn 1922 ac a arweinid gan Annie Hughes Griffiths. Soniai’r apêl am aberth y rhyfel ac am yr hanes hir a rannai Cymru ac America.[[cite:mx-petition-wwi]]",
        "Roedd ei geiriau’n blaen ac yn gryf. ‘We long for the day when the affairs of Nations shall be subject no longer to the verdict of the sword,’ meddai, a ‘The future is big with hope if we as the women of this generation do our part.’[[cite:mx-petition-unric]]",
        "Gallai unrhyw fenyw dros ddeunaw oed lofnodi, a denodd yr ymgyrch fenywod o bob cefndir a phob safbwynt gwleidyddol. Roedd hynny’n fwy rhyfeddol fyth gan nad oedd gan y rhan fwyaf o fenywod Cymru bleidlais tan 1928.[[cite:mx-petition-unric]]",
        "## Saith Milltir o Enwau",
        "Wedi ei gorffen, dywedid bod yr apêl yn saith milltir o hyd.[[cite:ma-petition-nlw]] Mae ei 390,296 o enwau ar tua 7,500 i 8,000 o dudalennau, a gedwir heddiw mewn 33 o focsys. Cedwir tudalennau o’r un ardal at ei gilydd gan amlaf, ond nid yw’r cyfan wedi’i drefnu fesul lle.[[cite:pz-torf-help]] Roedd yr enwau tua thri deg y cant o fenywod Cymru ar y pryd, ac fe gyrhaeddodd y casglwyr bron bob aelwyd yn y wlad.[[cite:mx-petition-unric]]",
        "Ymhlith y tudalennau mae nodau menywod na allent ysgrifennu ac a lofnododd â chroes, ac ar un, o Stanley Street yn Senghennydd, daw’r geiriau ‘No More War’ ar ôl llofnod. Mae Catrin Stevens o Archif Menywod Cymru yn cyfrif 412 o drefnwyr lleol y tu ôl i’r gwaith.[[cite:pz-pp-launch]]",
        "## Taith Heddwch America",
        "Aeth Mary Ellis o flaen y lleill fel y gynrychiolydd gyntaf a chyrraedd Efrog Newydd ym mis Ionawr 1924, a’r mis hwnnw cyfarfu Eleanor Roosevelt â hi a’r cynrychiolwyr eraill. Roedd Carrie Chapman Catt, yr ymgyrchydd mawr dros bleidlais i fenywod, ymhlith cyfeillion yr apêl.[[cite:mx-petition-wwi]]",
        "Yn Washington cyflwynodd y cynrychiolwyr yr apêl i’r National Committee for the Prevention of War, ac yna aethant ar daith drwy’r wlad, yn areithio ac yn siarad â’r wasg.[[cite:mx-petition-wwi]] Cadwodd Annie Hughes Griffiths ddyddiadur o’r Daith Heddwch ddeufis, a aeth â hi i Chicago, Utah a Los Angeles.[[cite:mx-petition-unric]] Helpodd yr ymweliad i arwain at sefydlu’r National Committee on the Cause and Cure of War.[[cite:mx-petition-wwi]]",
        "## Dod o Hyd i Bob Enw Eto",
        "Am bron i ganrif arhosodd y gist a’i thudalennau yn Washington, ac yng Nghymru bu bron i’r hanes fynd yn angof. Yna yn 2014 cafwyd papurau am yr apêl yn y Deml Heddwch yng Nghaerdydd, ac yn 2018 sefydlwyd y grŵp Heddwch Nain/Mam-gu i ddwyn yr hanes yn ei flaen.[[cite:mx-petition-wwi]]",
        "Cyrhaeddodd y ddeiseb a’i chist dderw Lyfrgell Genedlaethol Cymru ar 29 Mawrth 2023.[[cite:pz-npr-2023]] Mae pob tudalen bellach wedi’i thynnu a’i rhoi ar-lein, ac mae gwirfoddolwyr yn darllen yr enwau fesul un fel y gellir chwilio amdanynt.[[cite:pz-nlw-digitised]] Ar wefan y Llyfrgell gall unrhyw un yn awr chwilio am enw, tŷ, stryd neu le, ac efallai ddod o hyd i nain neu hen nain a lofnododd dros heddwch yn 1923.[[cite:pz-pp-launch]]",
        "Dyma’r gofeb orau y gallai Annie Hughes Griffiths ei chael. Mae’r enwau a gariodd dros yr Iwerydd adref eto yn Aberystwyth, y dref lle treuliodd ei blynyddoedd olaf.[[cite:pz-nlw-home]]",
    ],
)

# ================================================================ people/iestyn-ap-gwrgant
ADD["person:iestyn-ap-gwrgant"] = dict(
    en=[
        "## The Lands Between Neath and Afan",
        "Whether Iestyn held court at Cardiff or on the hill at Dinas Powys, the Normans took the rich lowlands, but they did not take everything from his family. Robert Fitzhamon kept the fertile coast from the Rhymni to the Afan in his own hands, with the lands of Llandaf, Llanilltud and Llancarfan, and he gave the march west of the Neath to Richard of Grainville.[[cite:f24a-lloyd2-iestyn]]",
        "Around them the knights of Fitzhamon settled: Payn of Turbeville at Coety, between the Ogwr and the Ewenni, William of London at Ogmore and Robert of Humfreville at Penmark. Yet in the middle of all these new lords, the house of Iestyn kept land of its own.[[cite:f24a-lloyd2-iestyn]]",
        "The land between the Neath and the Afan, Rhwng Nedd ac Afan, was given, as Lloyd puts it, ‘with wise generosity’ to the royal line that Fitzhamon had put out. There Iestyn’s son Caradog became lord, the first of a line who long held the district, with its castle and its borough of Aberafan. Another son of Iestyn, Rhys, seems to have received the castle and lordship of Rhuthyn.[[cite:f24a-lloyd2-iestyn]]",
        "## Caradog and the House of Deheubarth",
        "Caradog ab Iestyn held Aberafan under the earls of Gloucester, the Norman lords of Glamorgan, and in 1153, when the sons of Gruffudd ap Rhys of Deheubarth carried their war from Tenby to the borders of Glamorgan, the castle of Aberafan was destroyed in the fighting.[[cite:f24a-lloyd2-iestyn]]",
        "But the two royal houses of the south were soon joined. Caradog’s wife was Gwladus, sister of the Lord Rhys, and their son Morgan was the nephew of the greatest prince of the south.[[cite:f24a-lloyd2-iestyn]]",
        "## Morgan ap Caradog",
        "Morgan ap Caradog succeeded his father at Aberafan, and he stood high among the princes of the south. On 29 June 1175 King Henry II held a council at Gloucester for the business of Wales, and the Lord Rhys came at the head of all the lesser princes of the south, most of them bound to him by kinship or marriage. Two came from Morgannwg: Morgan ap Caradog ab Iestyn, and Gruffudd of Senghenydd, son of Ifor Bach.[[cite:f24a-lloyd2-iestyn]]",
        "Ten years later the Welsh of Glamorgan rose. In 1185 Cardiff and Kenfig were burnt, and the castle of Neath was so closely beset that knights had to be sent by sea to its relief. Lloyd thought that Morgan ap Caradog, lord of Rhwng Nedd ac Afan, was most probably a prime mover in the rising, judging by how hard pressed the castle of Neath was.[[cite:f24a-lloyd2-iestyn]]",
        "## The Line Goes On",
        "Morgan’s son Morgan Gam followed his brother as lord of Afan about 1213, and, going back to his father’s policy of alliance with the Welsh princes, he served Llywelyn ap Iorwerth against the Norman lords of Glamorgan.[[cite:g08-dwb-morgangam]]",
        "So the kingdom of Iestyn ap Gwrgant ended in the 1090s, but his blood did not leave the land. His descendants long held the hills between the Neath and the Afan, and the lords of Afan kept a Welsh lordship alive in the heart of Norman Glamorgan.[[cite:f24a-lloyd2-iestyn]]",
    ],
    cy=[
        "## Y Tir Rhwng Nedd ac Afan",
        "Pa un ai yng Nghaerdydd neu ar y bryn yn Ninas Powys y cadwai Iestyn ei lys, cymerodd y Normaniaid y tir isel cyfoethog, ond ni chymerasant y cyfan oddi ar ei deulu. Cadwodd Robert Fitzhamon yr arfordir ffrwythlon o Rymni i Afan yn ei law ei hun, gyda thiroedd Llandaf, Llanilltud a Llancarfan, a rhoddodd y mers i’r gorllewin o Nedd i Richard de Grainville.[[cite:f24a-lloyd2-iestyn]]",
        "O’u cwmpas ymsefydlodd marchogion Fitzhamon: Payn de Turbeville yng Nghoety, rhwng Ogwr ac Ewenni, William de Londres yn Ogwr a Robert de Humfreville ym Mhenmarc. Ac eto, yng nghanol yr holl arglwyddi newydd hyn, cadwodd tŷ Iestyn dir iddo’i hun.[[cite:f24a-lloyd2-iestyn]]",
        "Rhoddwyd y tir rhwng Nedd ac Afan, fel y dywed Lloyd, ‘with wise generosity’ i’r llinach frenhinol yr oedd Fitzhamon wedi’i bwrw allan. Yno daeth Caradog fab Iestyn yn arglwydd, y cyntaf o linach a ddaliodd y fro yn hir, gyda’i chastell a’i bwrdeistref yn Aberafan. Mae’n ymddangos i fab arall i Iestyn, Rhys, gael castell ac arglwyddiaeth Rhuthun.[[cite:f24a-lloyd2-iestyn]]",
        "## Caradog a Thŷ Deheubarth",
        "Daliai Caradog ab Iestyn Aberafan dan ieirll Caerloyw, arglwyddi Normanaidd Morgannwg, ac yn 1153, pan ddygodd meibion Gruffudd ap Rhys o Ddeheubarth eu rhyfel o Ddinbych-y-pysgod hyd at ffiniau Morgannwg, dinistriwyd castell Aberafan yn yr ymladd.[[cite:f24a-lloyd2-iestyn]]",
        "Ond cyn hir unwyd dau dŷ brenhinol y de. Gwraig Caradog oedd Gwladus, chwaer yr Arglwydd Rhys, ac roedd eu mab Morgan yn nai i dywysog mwyaf y de.[[cite:f24a-lloyd2-iestyn]]",
        "## Morgan ap Caradog",
        "Olynodd Morgan ap Caradog ei dad yn Aberafan, ac roedd yn uchel ei barch ymhlith tywysogion y de. Ar 29 Mehefin 1175 cynhaliodd y Brenin Harri II gyngor yng Nghaerloyw ar faterion Cymru, a daeth yr Arglwydd Rhys yno ar flaen holl fân dywysogion y de, a’r rhan fwyaf ohonynt yn perthyn iddo drwy waed neu briodas. Daeth dau o Forgannwg: Morgan ap Caradog ab Iestyn, a Gruffudd o Senghennydd, mab Ifor Bach.[[cite:f24a-lloyd2-iestyn]]",
        "Ddeng mlynedd yn ddiweddarach cododd Cymry Morgannwg. Yn 1185 llosgwyd Caerdydd a Chynffig, a gwarchaewyd ar gastell Nedd mor dynn nes bu’n rhaid anfon marchogion ar y môr i’w achub. Credai Lloyd mai Morgan ap Caradog, arglwydd Rhwng Nedd ac Afan, oedd yn fwyaf tebyg un o brif sbardunau’r gwrthryfel, o farnu mor gyfyng oedd ar gastell Nedd.[[cite:f24a-lloyd2-iestyn]]",
        "## Y Llinach yn Parhau",
        "Dilynodd Morgan Gam, mab Morgan, ei frawd yn arglwydd Afan tua 1213, a chan ddychwelyd at bolisi ei dad o gynghrair â thywysogion Cymru, gwasanaethodd Llywelyn ap Iorwerth yn erbyn arglwyddi Normanaidd Morgannwg.[[cite:g08-dwb-morgangam]]",
        "Felly daeth teyrnas Iestyn ap Gwrgant i ben yn y 1090au, ond ni adawodd ei waed y tir. Daliodd ei ddisgynyddion y bryniau rhwng Nedd ac Afan yn hir, a chadwodd arglwyddi Afan arglwyddiaeth Gymreig yn fyw yng nghanol Morgannwg y Normaniaid.[[cite:f24a-lloyd2-iestyn]]",
    ],
)

# ================================================================ places/caerytwr
ADD["place:caerytwr"] = dict(
    en=[
        "## The Fort in 1849",
        "The birds of South Stack have long shared the mountain with people who came to see the old fort. In 1849 Samuel Lewis described the remains on the summit of the mountain about three miles from Holyhead: a round tower, and lengths of wall, in places eight feet high, running in a straight line for a long way.[[cite:f24a-lewis-holyhead]]",
        "Some antiquaries of his day thought the whole work Roman, and Lewis gives the mountain the name Pen Caer Gybi, ‘the summit of the fortress of Cybi’.[[cite:f24a-lewis-holyhead]]",
        "Lewis also tells of a find from the hills near the town. In 1825 several gold coins of the Emperor Constantine were found there in fine condition. One of them, kept by the Marquess of Anglesey, shows a head of the emperor on one side and a wreath on the other.[[cite:f24a-lewis-holyhead]]",
        "## The Caves of the Head",
        "Below the fort, the Head that shelters Holyhead harbour from the west falls to the sea in great sheer cliffs, worn by the waves into caves. The finest, called the Parliament House, can be reached only by boat at half ebb tide: a row of arches standing on tall pillars of rock.[[cite:f24a-lewis-holyhead]]",
        "The caves gave shelter to gulls, razorbills, guillemots, ravens, cormorants and herons, and the peregrine falcon kept to the highest crags. In Lewis’s day the eggs of these birds were prized for the table, and the bravest men of the district gathered them from the cliffs. One man was let down on a rope to fill a basket on his back, while his partner held the rope at the top and helped him back over the edge.[[cite:f24a-lewis-holyhead]]",
        "## The Light on South Stack",
        "Those same cliffs had cost many ships. In the forty years before 1808, seventy-three vessels were recorded as wholly lost off the Head. In 1808 the Trinity House raised a lighthouse on top of South Stack, an island rock about five miles west of Holyhead, cut off from the mainland by a chasm ninety feet wide, under the eye of Captain Evans.[[cite:f24a-lewis-holyhead]]",
        "The rock stands 140 feet above high water, and with its tower and lantern the light shone 212 feet above the sea. Twenty-one lamps with reflectors turned on a frame, showing a full light every two minutes.[[cite:f24a-lewis-holyhead]]",
        "Getting across to the rock was the hard part. Captain Evans first crossed in a box running on ropes, and later a bridge of ropes was used for fifteen years, and in all that time not one accident happened. In 1827 a chain bridge of 110 feet was hung across the sound, carried on pillars of stone from the Moelfre quarries.[[cite:f24a-lewis-holyhead]]",
        "In the forty years after the light was lit, only a very few ships were wrecked there. So the headland that the Britons once watched over from the walls of Caer y Twr was watched over again, this time by a light that kept the sailors of the Irish Sea safe.[[cite:f24a-lewis-holyhead]]",
    ],
    cy=[
        "## Y Gaer yn 1849",
        "Bu adar Ynys Lawd ers tro yn rhannu’r mynydd â phobl a ddôi i weld yr hen gaer. Yn 1849 disgrifiodd Samuel Lewis yr olion ar gopa’r mynydd tua thair milltir o Gaergybi: tŵr crwn, a darnau o fur, hyd at wyth troedfedd o uchder mewn mannau, yn rhedeg mewn llinell syth am bellter mawr.[[cite:f24a-lewis-holyhead]]",
        "Credai rhai hynafiaethwyr ei ddydd mai gwaith Rhufeinig oedd y cyfan, ac mae Lewis yn rhoi i’r mynydd yr enw Pen Caer Gybi, ‘copa caer Cybi’.[[cite:f24a-lewis-holyhead]]",
        "Mae Lewis hefyd yn sôn am ddarganfyddiad o’r bryniau ger y dref. Yn 1825 cafwyd yno sawl darn arian aur o eiddo’r Ymerawdwr Cystennin mewn cyflwr da. Mae un ohonynt, a gedwid gan Ardalydd Môn, yn dangos pen yr ymerawdwr ar un ochr a thorch ar y llall.[[cite:f24a-lewis-holyhead]]",
        "## Ogofâu’r Pen",
        "O dan y gaer, mae’r Pen sy’n cysgodi harbwr Caergybi o’r gorllewin yn disgyn i’r môr yn glogwyni serth, a’r tonnau wedi’u treulio’n ogofâu. Dim ond mewn cwch ar hanner trai y gellir cyrraedd yr harddaf, a elwir y Parliament House: rhes o fwâu yn sefyll ar bileri tal o graig.[[cite:f24a-lewis-holyhead]]",
        "Rhoddai’r ogofâu gysgod i wylanod, llursod, gwylogod, cigfrain, mulfrain a chrehyrod, a chadwai’r hebog tramor at y creigiau uchaf. Yn nyddiau Lewis roedd wyau’r adar hyn yn werthfawr i’r bwrdd, a chasglai dynion dewraf yr ardal hwy o’r clogwyni. Gollyngid un dyn ar raff i lenwi basged ar ei gefn, tra daliai ei bartner y rhaff ar y brig a’i helpu’n ôl dros yr ymyl.[[cite:f24a-lewis-holyhead]]",
        "## Y Golau ar Ynys Lawd",
        "Roedd yr un clogwyni wedi costio llawer o longau. Yn y deugain mlynedd cyn 1808 cofnodwyd bod saith deg tri o longau wedi’u colli’n llwyr ger y Pen. Yn 1808 cododd y Trinity House oleudy ar ben Ynys Lawd, craig ynys tua phum milltir i’r gorllewin o Gaergybi, wedi’i thorri ymaith o’r tir mawr gan agen naw deg troedfedd o led, dan ofal y Capten Evans.[[cite:f24a-lewis-holyhead]]",
        "Saif y graig 140 troedfedd uwchlaw’r penllanw, a chyda’i thŵr a’i llusern disgleiriai’r golau 212 troedfedd uwchben y môr. Troai un ar hugain o lampau ag adlewyrchyddion ar ffrâm, gan ddangos golau llawn bob dwy funud.[[cite:f24a-lewis-holyhead]]",
        "Croesi at y graig oedd y gamp. Croesodd y Capten Evans gyntaf mewn bocs a redai ar raffau, ac wedyn defnyddiwyd pont o raffau am bymtheng mlynedd, a than yr holl amser hwnnw ni fu’r un ddamwain. Yn 1827 crogwyd pont gadwyn 110 troedfedd ar draws y swnt, ar bileri o gerrig chwareli Moelfre.[[cite:f24a-lewis-holyhead]]",
        "Yn y deugain mlynedd wedi cynnau’r golau, ychydig iawn o longau a ddrylliwyd yno. Felly cafodd y pentir y bu’r Brythoniaid unwaith yn ei wylio o furiau Caer y Twr ei wylio eto, y tro hwn gan olau a gadwai forwyr Môr Iwerddon yn ddiogel.[[cite:f24a-lewis-holyhead]]",
    ],
)

# ================================================================ events/the-white-book-of-rhydderch
ADD["event:The White Book of Rhydderch"] = dict(
    en=[
        "## The Scribe of Gellilyfdy",
        "Each of the homes the book passed through has its own story. John Jones of Gellilyfdy, who had it for a time, was a true calligrapher, who decorated his copies with fine capitals and tail-pieces. He made his first copy of an old text in 1598, and in 1612 he was at Cardiff copying the Book of Llandaf.[[cite:g1a-dwb-gellilyfdy]]",
        "More than a hundred volumes in his hand survive, and most of them are in the Hengwrt–Peniarth collection, because of his friendship with Robert Vaughan of Hengwrt.[[cite:g1a-dwb-gellilyfdy]]",
        "## Robert Vaughan’s Library",
        "Robert Vaughan wrote to the leading scholars of his day, John Davies of Mallwyd, the Wynns of Gwydir, John Selden and James Ussher among them. The library of manuscripts he gathered at Hengwrt is the finest collection of Welsh manuscripts ever brought together by one person. He copied many texts himself, and he turned Brut y Tywysogion into English.[[cite:bk3-vaughan-dwb]]",
        "His library stayed at Hengwrt until 1859, when it passed by the will of Sir Robert Williames Vaughan to W. W. E. Wynne of Peniarth.[[cite:bk3-vaughan-dwb]] Wynne is remembered as the careful keeper, searcher and cataloguer of the Hengwrt manuscripts. He printed a catalogue of them in Archaeologia Cambrensis between 1861 and 1871, and he opened them generously to the scholars he trusted.[[cite:bk3-wynne-dwb]]",
        "## Home to Aberystwyth",
        "Sir John Williams bought the right to the Hengwrt–Peniarth library, meaning to give it to a national library at Aberystwyth, and that purchase was one of the deciding reasons why the National Library of Wales was set up there.[[cite:bk3-vaughan-dwb]] In 1905 a committee of the Privy Council chose Aberystwyth as the Library’s home, and before the end of January 1909 he passed the Peniarth manuscripts to the new Library.[[cite:mu2-dwb-sjw]]",
        "A leading part in the talks was taken by John Gwenogvryn Evans, who since 1894 had been inspector of Welsh manuscripts for the Historical Manuscripts Commission. He was a son of Ceredigion himself, born at Llanybydder in 1852 and raised in Llanwenog, whose name he took as his own.[[cite:b3c-dwb-gwenogvryn]] So the White Book, made for a patron of Llangeitho, came home at last to the county of Rhydderch.[[cite:bk3-vaughan-dwb]]",
        "## The White Book in Print",
        "Gwenogvryn Evans had been inspired by John Rhys’s lectures at Oxford to copy out the Red Book of Hergest, and from that came a series of exact ‘diplomatic’ editions of the old Welsh texts, printed letter for letter as the scribes wrote them.[[cite:b3c-dwb-gwenogvryn]]",
        "He printed some of them on his own small hand-press at Tremvan, Llanbedrog, in Llŷn, and among them was The White Book Mabinogion, dated Pwllheli 1907, though it came out in 1909. After his death his stock and his manuscripts went to the National Library too, so that Rhydderch’s book and its first full printed text are now kept in the same house in Aberystwyth.[[cite:f14b-dwb-gwenogvryn]]",
        "From the scribes of Strata Florida to the hand-press at Llanbedrog, the White Book has been carried, copied and cared for by the people of Wales for almost seven hundred years.[[cite:nlw-white]]",
    ],
    cy=[
        "## Copïwr Gellilyfdy",
        "Mae i bob un o’r cartrefi y bu’r llyfr ynddynt ei stori ei hun. Roedd John Jones o Gellilyfdy, a’i cadwodd am gyfnod, yn wir galigraffydd, a addurnai ei gopïau â phriflythrennau a therfyniadau cain. Gwnaeth ei gopi cyntaf o hen destun yn 1598, ac yn 1612 roedd yng Nghaerdydd yn copïo Llyfr Llandaf.[[cite:g1a-dwb-gellilyfdy]]",
        "Mae dros gant o gyfrolau yn ei law wedi goroesi, a’r rhan fwyaf ohonynt yng nghasgliad Hengwrt–Peniarth, oherwydd ei gyfeillgarwch â Robert Vaughan o’r Hengwrt.[[cite:g1a-dwb-gellilyfdy]]",
        "## Llyfrgell Robert Vaughan",
        "Gohebai Robert Vaughan ag ysgolheigion blaenaf ei ddydd, yn eu plith John Davies o Fallwyd, Wyniaid Gwydir, John Selden a James Ussher. Y llyfrgell o lawysgrifau a gasglodd yn yr Hengwrt yw’r casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan un person. Copïodd lawer o destunau ei hun, a throes Frut y Tywysogion i’r Saesneg.[[cite:bk3-vaughan-dwb]]",
        "Arhosodd ei lyfrgell yn yr Hengwrt tan 1859, pan aeth trwy ewyllys Syr Robert Williames Vaughan i W. W. E. Wynne o Beniarth.[[cite:bk3-vaughan-dwb]] Cofir Wynne fel ceidwad, chwiliwr a chatalogydd gofalus llawysgrifau’r Hengwrt. Argraffodd gatalog ohonynt yn Archaeologia Cambrensis rhwng 1861 a 1871, ac agorodd hwy’n hael i’r ysgolheigion yr ymddiriedai ynddynt.[[cite:bk3-wynne-dwb]]",
        "## Adref i Aberystwyth",
        "Prynodd Syr John Williams yr hawl i lyfrgell Hengwrt–Peniarth, gan fwriadu ei rhoi i lyfrgell genedlaethol yn Aberystwyth, a’r pryniant hwnnw oedd un o’r rhesymau pendant pam y sefydlwyd Llyfrgell Genedlaethol Cymru yno.[[cite:bk3-vaughan-dwb]] Yn 1905 dewisodd pwyllgor o’r Cyfrin Gyngor Aberystwyth yn gartref i’r Llyfrgell, a chyn diwedd Ionawr 1909 trosglwyddodd ef lawysgrifau Peniarth i’r Llyfrgell newydd.[[cite:mu2-dwb-sjw]]",
        "Cymerwyd rhan flaenllaw yn y trafodaethau gan John Gwenogvryn Evans, a fu er 1894 yn arolygydd llawysgrifau Cymraeg i’r Comisiwn Llawysgrifau Hanesyddol. Roedd yntau’n fab i Geredigion, wedi’i eni yn Llanybydder yn 1852 a’i fagu yn Llanwenog, ac fe gymerodd enw’r plwyf yn enw iddo’i hun.[[cite:b3c-dwb-gwenogvryn]] Felly daeth y Llyfr Gwyn, a wnaed i noddwr o Langeitho, adref o’r diwedd i sir Rhydderch.[[cite:bk3-vaughan-dwb]]",
        "## Y Llyfr Gwyn mewn Print",
        "Ysbrydolwyd Gwenogvryn Evans gan ddarlithiau John Rhys yn Rhydychen i gopïo Llyfr Coch Hergest, ac o hynny daeth cyfres o argraffiadau ‘diplomatig’ manwl o’r hen destunau Cymraeg, wedi’u hargraffu lythyren wrth lythyren fel yr ysgrifennodd y copïwyr hwy.[[cite:b3c-dwb-gwenogvryn]]",
        "Argraffodd rai ohonynt ar ei wasg law fach ei hun yn Nhremvan, Llanbedrog, yn Llŷn, ac yn eu plith roedd The White Book Mabinogion, a ddyddiwyd Pwllheli 1907, er mai yn 1909 y daeth allan. Wedi ei farw aeth ei stoc a’i lawysgrifau hefyd i’r Llyfrgell Genedlaethol, fel bod llyfr Rhydderch a’i destun printiedig llawn cyntaf yn cael eu cadw bellach yn yr un tŷ yn Aberystwyth.[[cite:f14b-dwb-gwenogvryn]]",
        "O gopïwyr Ystrad Fflur i’r wasg law yn Llanbedrog, bu pobl Cymru’n cludo, yn copïo ac yn gofalu am y Llyfr Gwyn ers bron i saith gan mlynedd.[[cite:nlw-white]]",
    ],
)

# ================================================================ places/newtown-textile-museum
ADD["place:newtown-textile-museum"] = dict(
    en=[
        "## Flannel by the Severn",
        "The looms that once filled the upper floors of this building wove the cloth that made Newtown’s name. When Samuel Lewis wrote in 1849, the town had about 7,000 people (from the census of 1841), counting its suburb in Llanllwchaearn, and it had grown since the start of the century through the fame of its flannel.[[cite:f15c-lewis-newtown]]",
        "Flannel had first been made there about sixty years before, at first only about ten pieces a week. Lewis put its quality down to the fine Welsh wool, the softness of the water of the Severn and the care the masters took in finishing, which gave Newtown flannels ‘unrivalled excellence’. The trade gave work to some thousands of people, and Newtown and Llanllwchaearn held the chief flannel factories of north Wales.[[cite:f15c-lewis-newtown]]",
        "The flannel market had once been held at Welshpool. It was brought to Newtown, to the Public Rooms opened in 1832 by shareholders of £25 each, and it was held every other Thursday, with flannel coming in from Radnor, Merioneth, Shropshire, Cardigan, Flint and Denbigh.[[cite:f15c-lewis-newtown]]",
        "## The Canal Comes to Town",
        "The cloth needed a way out, and coal and lime a way in. An act of 1814 carried the Montgomeryshire Canal eight miles on from Garthmyl to Newtown. This Western branch opened on 1 March 1819, and a basin 300 feet long and 100 feet wide was finished the next year, with wharfs and yards for coal, bricks, slates and timber, and lime-kilns along the banks. Goods now came to the town far more cheaply.[[cite:f15c-lewis-newtown]]",
        "The town kept its older trades too. Its markets were held on Tuesday and Saturday, great quantities of Welsh mutton were bought there for London, and at the September and October fairs many thousands of sheep changed hands.[[cite:f15c-lewis-newtown]]",
        "## A Son of Newtown: Robert Owen",
        "Newtown gave the world more than flannel. Robert Owen was born there on 14 May 1771, a saddler’s son, and he died there on 17 November 1858. He became the father of the co-operative movement across the world and a pioneer of free education and better working conditions for all.[[cite:t3b-rom-museum]]",
        "In his own account of his life, Owen wrote that his mother was of the Williams family, among the most respected farmers around Newtown. Before he was twenty he was managing a fine-spinning mill in Manchester, and about the first day of 1800 he took charge of the mills of New Lanark in Scotland.[[cite:g13-owen-life]]",
        "There he sold the people good food at cost price, opened his schools for the youngest children in 1816, and pressed Parliament to limit the mills to ten hours a day and to restrict child labour; at New Lanark he barred children under ten from working in the mills.[[cite:g47-owen-life-b,rv6-newlanark-owen]]",
        "His story is told in the Robert Owen Museum, in a timber-framed building opposite the Town Clock. Between them, the two museums tell how a small market town on the Severn wove flannel for the markets of Wales and the border, and sent out a man who changed the way the world thought about work.[[cite:t3b-rom-museum]]",
    ],
    cy=[
        "## Gwlanen ar Lan Hafren",
        "Y gwyddiau a lenwai loriau uchaf yr adeilad hwn unwaith a wehyddodd y brethyn a roes i’r Drenewydd ei henw. Pan ysgrifennodd Samuel Lewis yn 1849, roedd tua 7,000 o bobl (yn ôl cyfrifiad 1841) yn y dref, gan gyfrif ei maestref yn Llanllwchaearn, ac roedd wedi tyfu ers dechrau’r ganrif ar sail enwogrwydd ei gwlanen.[[cite:f15c-lewis-newtown]]",
        "Gwnaed gwlanen yno gyntaf tua thrigain mlynedd ynghynt, ar y dechrau ddim ond tua deg darn yr wythnos. Priodolai Lewis ei rhagoriaeth i’r gwlân Cymreig main, i feddalwch dŵr Hafren ac i’r gofal a gymerai’r meistri wrth orffen y brethyn, a roddai i wlanenni’r Drenewydd ‘unrivalled excellence’. Rhoddai’r fasnach waith i filoedd o bobl, ac yn y Drenewydd a Llanllwchaearn yr oedd prif ffatrïoedd gwlanen gogledd Cymru.[[cite:f15c-lewis-newtown]]",
        "Bu’r farchnad wlanen unwaith yn y Trallwng. Fe’i dygwyd i’r Drenewydd, i’r Public Rooms a agorwyd yn 1832 gan gyfranddalwyr o £25 yr un, a chynhelid hi bob yn ail ddydd Iau, a gwlanen yn dod iddi o sir Faesyfed, Meirionnydd, swydd Amwythig, Ceredigion, y Fflint a Dinbych.[[cite:f15c-lewis-newtown]]",
        "## Y Gamlas yn Cyrraedd y Dref",
        "Roedd angen ffordd allan i’r brethyn, a ffordd i mewn i’r glo a’r calch. Estynnodd deddf 1814 Gamlas Trefaldwyn wyth milltir o’r Garthmyl i’r Drenewydd. Agorodd y gangen Orllewinol hon ar 1 Mawrth 1819, a gorffennwyd basn 300 troedfedd o hyd a 100 troedfedd o led y flwyddyn wedyn, gyda glanfeydd ac iardiau i lo, brics, llechi a choed, ac odynau calch ar hyd y glannau. Dôi nwyddau i’r dref yn llawer rhatach yn awr.[[cite:f15c-lewis-newtown]]",
        "Cadwodd y dref ei hen fasnachau hefyd. Cynhelid ei marchnadoedd ar ddydd Mawrth a dydd Sadwrn, prynid llawer iawn o gig dafad Cymreig yno i Lundain, ac yn ffeiriau Medi a Hydref gwerthid miloedd lawer o ddefaid.[[cite:f15c-lewis-newtown]]",
        "## Un o Feibion y Drenewydd: Robert Owen",
        "Rhoddodd y Drenewydd fwy na gwlanen i’r byd. Ganed Robert Owen yno ar 14 Mai 1771, yn fab i gyfrwywr, a bu farw yno ar 17 Tachwedd 1858. Daeth yn dad y mudiad cydweithredol drwy’r byd ac yn arloeswr addysg rad ac amodau gwaith gwell i bawb.[[cite:t3b-rom-museum]]",
        "Yn ei hanes ei hun am ei fywyd, ysgrifennodd Owen fod ei fam o deulu’r Williamsiaid, ymhlith ffermwyr mwyaf parchus ardal y Drenewydd. Cyn ei fod yn ugain oed roedd yn rheoli melin nyddu main ym Manceinion, ac oddeutu dydd cyntaf 1800 cymerodd ofal melinau New Lanark yn yr Alban.[[cite:g13-owen-life]]",
        "Yno gwerthai fwyd da i’r bobl am bris cost, agorodd ei ysgolion i’r plant lleiaf yn 1816, a phwysodd ar y Senedd i gyfyngu’r melinau i ddeng awr y dydd ac i gyfyngu ar lafur plant; yn New Lanark gwaharddodd blant dan ddeg oed rhag gweithio yn y melinau.[[cite:g47-owen-life-b,rv6-newlanark-owen]]",
        "Adroddir ei hanes yn Amgueddfa Robert Owen, mewn adeilad ffrâm bren gyferbyn â Chloc y Dref. Rhyngddynt, mae’r ddwy amgueddfa’n adrodd sut y bu i dref farchnad fach ar lan Hafren wehyddu gwlanen i farchnadoedd Cymru a’r gororau, ac anfon allan ddyn a newidiodd y ffordd yr oedd y byd yn meddwl am waith.[[cite:t3b-rom-museum]]",
    ],
)

# ================================================================ people/gwenwynwyn
ADD["person:gwenwynwyn"] = dict(
    en=[
        "## The Siege of Trallwng, 1196",
        "Long before Powis became a great house, Welshpool, Y Trallwng, saw Gwenwynwyn’s first trial of strength. As soon as he came to power he struck at the English border, so hard that in September 1196 the justiciar of England, Archbishop Hubert Walter, came to the border in person.[[cite:f24a-lloyd2-gwen]]",
        "A great army laid siege to Gwenwynwyn’s castle of Trallwng. It failed to scale the walls and got in only by mining under them, and the justiciar let the garrison march out with the honours of war. But before the end of the year Gwenwynwyn had his castle back, and now it was his turn to be generous: he let the enemy go away unharmed, in battle array.[[cite:f24a-lloyd2-gwen]]",
        "Lloyd did not believe that this early castle of Trallwng stood where Powis Castle, Y Castell Coch, stands now, for Powis lies outside the old townships of the town, in the township of Trallwm Gollen.[[cite:f24a-lloyd2-gwen]]",
        "## Looking South",
        "Having shown he could hold his own against the English, Gwenwynwyn set out to widen his borders. Lloyd notes that from the first he had no designs on his kinsmen in northern Powys. He always looked south, for his aim was to win back for Powys its old leading place in the middle of Wales.[[cite:f24a-lloyd2-gwen]]",
        "In 1197, after the death of the Lord Rhys, he stepped into the affairs of Deheubarth. He gave troops to Maelgwn ap Rhys, who used them to take the town and castle of Aberystwyth. Gruffudd ap Rhys, the chosen heir of Deheubarth, fell into Maelgwn’s hands and was passed on to Gwenwynwyn. With Gruffudd in his keeping, Gwenwynwyn could bargain with the English crown, and soon he was given the border castle of Carreg Hofa.[[cite:f24a-lloyd2-gwen]]",
        "It was these early successes, Lloyd writes, that led the prince of Powys to dream of still greater things, and so to the great muster at Painscastle the following summer.[[cite:f24a-lloyd2-gwen]]",
        "## Llywelyn and Gwenwynwyn",
        "After Painscastle a new power was rising in the north. Lloyd calls the thirteenth century the age of the two Llywelyns, and in its first forty years the figure of Llywelyn ap Iorwerth grew until it stood over the whole of Wales. The rivalry between him and Gwenwynwyn ran through the early years of that rise.[[cite:f24a-lloyd2-gwen]]",
        "In August 1202 Llywelyn raised an army to bring southern Powys under him, and he called on the other princes of the north, who all came except Elise ap Madog, lord of Penllyn. But before the two rivals came to blows, the clergy stepped in and made peace between them.[[cite:f24a-lloyd2-gwen]]",
        "From then on, Lloyd writes, the deciding force in their struggle was the English crown, and the coming of King John to the throne in April 1199 had already changed much for Wales. Out of that came the seizure at Shrewsbury in 1208, the alliance of 1212 and the homage of 1215. Through it all, the land Gwenwynwyn had made his own kept his name.[[cite:f24a-lloyd2-gwen]]",
    ],
    cy=[
        "## Gwarchae’r Trallwng, 1196",
        "Ymhell cyn i Bowys ddod yn blasty mawr, gwelodd y Trallwng brawf cyntaf Gwenwynwyn o’i nerth. Cyn gynted ag y daeth i rym trawodd ar y ffin â Lloegr, mor galed nes i ustus Lloegr, yr Archesgob Hubert Walter, ddod i’r ffin ei hun ym mis Medi 1196.[[cite:f24a-lloyd2-gwen]]",
        "Gwarchaeodd byddin fawr ar gastell Gwenwynwyn yn y Trallwng. Methodd ddringo’r muriau, ac aeth i mewn dim ond trwy gloddio danynt, a gadawodd yr ustus i’r gwarchodlu ymadael ag anrhydedd rhyfel. Ond cyn diwedd y flwyddyn roedd Gwenwynwyn wedi adennill ei gastell, a’i dro ef oedd hi yn awr i fod yn hael: gadawodd i’r gelyn fynd ymaith yn ddianaf, yn nhrefn brwydr.[[cite:f24a-lloyd2-gwen]]",
        "Ni chredai Lloyd fod y castell cynnar hwn yn y Trallwng yn sefyll lle saif Castell Powis, Y Castell Coch, heddiw, gan fod Powis y tu allan i hen drefgorddau’r dref, yn nhrefgordd Trallwm Gollen.[[cite:f24a-lloyd2-gwen]]",
        "## Edrych tua’r De",
        "Wedi dangos y gallai ddal ei dir yn erbyn y Saeson, aeth Gwenwynwyn ati i ledu ei ffiniau. Noda Lloyd nad oedd ganddo o’r dechrau fryd ar ei geraint yng ngogledd Powys. Edrychai bob amser tua’r de, gan mai ei nod oedd ennill yn ôl i Bowys ei hen le blaenllaw yng nghanol Cymru.[[cite:f24a-lloyd2-gwen]]",
        "Yn 1197, wedi marw’r Arglwydd Rhys, camodd i mewn i faterion Deheubarth. Rhoddodd filwyr i Faelgwn ap Rhys, a’u defnyddiodd i gipio tref a chastell Aberystwyth. Syrthiodd Gruffudd ap Rhys, etifedd dewisedig Deheubarth, i ddwylo Maelgwn a’i drosglwyddo i Wenwynwyn. A Gruffudd yn ei ofal, gallai Gwenwynwyn fargeinio â choron Lloegr, a chyn hir rhoddwyd iddo gastell Carreg Hofa ar y ffin.[[cite:f24a-lloyd2-gwen]]",
        "Y llwyddiannau cynnar hyn, medd Lloyd, a barodd i dywysog Powys freuddwydio am bethau mwy fyth, a hynny a arweiniodd at y fyddin fawr ym Mhaun yr haf canlynol.[[cite:f24a-lloyd2-gwen]]",
        "## Llywelyn a Gwenwynwyn",
        "Wedi Paun roedd grym newydd yn codi yn y gogledd. Geilw Lloyd y drydedd ganrif ar ddeg yn oes y ddau Lywelyn, ac yn ei deugain mlynedd cyntaf tyfodd ffigwr Llywelyn ap Iorwerth nes ei fod yn sefyll uwchlaw Cymru gyfan. Rhedai’r ymryson rhyngddo a Gwenwynwyn drwy flynyddoedd cynnar y twf hwnnw.[[cite:f24a-lloyd2-gwen]]",
        "Yn Awst 1202 cododd Llywelyn fyddin i ddwyn de Powys dan ei law, a galwodd ar dywysogion eraill y gogledd, a daethant oll ond Elise ap Madog, arglwydd Penllyn. Ond cyn i’r ddau ymgeisydd ddod i ymladd, camodd y glerigaeth i mewn a gwneud heddwch rhyngddynt.[[cite:f24a-lloyd2-gwen]]",
        "O hynny ymlaen, medd Lloyd, coron Lloegr oedd y grym a benderfynai eu hymryson, ac roedd dyfodiad y Brenin John i’r orsedd yn Ebrill 1199 eisoes wedi newid llawer i Gymru. O hynny y daeth y dal yn Amwythig yn 1208, cynghrair 1212 a gwrogaeth 1215. Drwy’r cyfan, cadwodd y tir a wnaeth Gwenwynwyn yn eiddo iddo ei enw.[[cite:f24a-lloyd2-gwen]]",
    ],
)

# ================================================================ battles/clynnog-fawr-raided
ADD["battle:clynnog978"] = dict(
    en=[
        "## Churches Struck from the Sea",
        "Clynnog was not alone in its suffering. Lloyd calls the later tenth century the age of the sea-rovers, when hardly a year passed without an attack on some part of Wales important enough to be set down in a chronicle. Anglesey, Llŷn, Dyfed and the shores of the Severn suffered most.[[cite:f24a-lloyd1-clynnog]]",
        "Apart from the sack of Aberffraw, the royal seat of Gwynedd, in AD 968, the places struck were all the sites of great churches. Holyhead was plundered in AD 961, Tywyn in 963, Penmon in 971 and Clynnog in 978. Mynyw, St Davids, was struck in 982, 988 and 999, and in 988 a whole row of churches with it, Llanbadarn Fawr, Llandudoch, Llanilltud and Llancarfan among them.[[cite:f24a-lloyd1-clynnog]]",
        "Much of the plunder, Lloyd adds, was in people taken to be sold, for the raiders were traders as well as pirates.[[cite:f24a-lloyd1-clynnog]]",
        "## Hywel’s Six Years",
        "Hywel ab Ieuaf, whom the chronicle names as the leader at Llŷn and Clynnog, took his uncle Iago captive in AD 979 and became king of Gwynedd, and Lloyd gives him six years on the throne. His father Ieuaf had been taken prisoner by his own brother Iago in 969, and seems to have been held until 988.[[cite:f24a-lloyd1-clynnog]]",
        "In AD 983 Hywel is found with Ælfhere, the earl of Mercia, in an attack on Einion ab Owain of Deheubarth, who drove them back with great slaughter. When Hywel died in 985 his brother Cadwallon followed him, but only for a year. In 986 Maredudd ab Owain of Deheubarth came north, killed the new king and joined Gwynedd to the kingdom of the south, and for some years the line of Idwal Foel lost its royal rights in Gwynedd.[[cite:f24a-lloyd1-clynnog]]",
        "## Aber Meweddus",
        "Long before the sea-raiders came, this shore had known war. The oldest copy of the Gwynedd book of the Welsh Laws keeps the memory of how Elidir Mwynfawr, the Bounteous, a prince of the North, was slain on a visit to Gwynedd by the men of Arfon at Aber Meweddus, not far from Clynnog. An army of the North under Rhydderch Hael and Clydno Eiddin came to avenge him and gave Arfon to fire and sword, and in return Rhun ap Maelgwn led a great host that carried the arms of Gwynedd as far as the Forth.[[cite:f24a-lloyd1-clynnog]]",
        "The story was written down to show why the men of Arfon had the right to lead the van of the host of Gwynedd, and Lloyd thought it rested on a real event. Eben Fardd, in his book Cyff Beuno of 1863, pointed out that a brook running into the Desach from Bron yr Erw is still called yr afon Wefus, and ‘Moweddus’ appears in a list of the lands of Clynnog church.[[cite:f24a-lloyd1-clynnog]]",
        "So the shore of Beuno has a long memory: of a prince of the North, of the sea-raiders, and of the war of Hywel and Iago. Through all of it the church of Clynnog held its lands, and its saint was not forgotten.[[cite:f24a-lloyd1-clynnog]]",
    ],
    cy=[
        "## Eglwysi a Drawyd o’r Môr",
        "Nid Clynnog yn unig a ddioddefodd. Geilw Lloyd ddiwedd y ddegfed ganrif yn oes y môr-ladron, pan nad âi blwyddyn heibio prin heb ymosodiad ar ryw ran o Gymru a oedd yn ddigon pwysig i’w gofnodi mewn cronicl. Môn, Llŷn, Dyfed a glannau Hafren a ddioddefodd fwyaf.[[cite:f24a-lloyd1-clynnog]]",
        "Ar wahân i ysbeilio Aberffraw, llys brenhinol Gwynedd, yn 968 OC, safleoedd eglwysi mawr oedd yr holl fannau a drawyd. Ysbeiliwyd Caergybi yn 961 OC, Tywyn yn 963, Penmon yn 971 a Chlynnog yn 978. Trawyd Mynyw, Tyddewi, yn 982, 988 a 999, ac yn 988 res gyfan o eglwysi gyda hi, yn eu plith Llanbadarn Fawr, Llandudoch, Llanilltud a Llancarfan.[[cite:f24a-lloyd1-clynnog]]",
        "Pobl a ddygwyd i’w gwerthu oedd llawer o’r ysbail, ychwanega Lloyd, gan fod y gwŷr hyn yn fasnachwyr yn ogystal â môr-ladron.[[cite:f24a-lloyd1-clynnog]]",
        "## Chwe Blynedd Hywel",
        "Daliodd Hywel ab Ieuaf, a enwir gan y cronicl yn arweinydd yn Llŷn a Chlynnog, ei ewythr Iago yn 979 OC a dod yn frenin Gwynedd, ac mae Lloyd yn rhoi iddo chwe blynedd ar yr orsedd. Roedd ei dad Ieuaf wedi’i garcharu gan ei frawd ei hun, Iago, yn 969, ac ymddengys iddo gael ei ddal hyd 988.[[cite:f24a-lloyd1-clynnog]]",
        "Yn 983 OC ceir Hywel gydag Ælfhere, iarll Mersia, mewn ymosodiad ar Einion ab Owain o Ddeheubarth, a’u gyrrodd yn ôl â lladdfa fawr. Pan fu Hywel farw yn 985 dilynwyd ef gan ei frawd Cadwallon, ond am flwyddyn yn unig. Yn 986 daeth Maredudd ab Owain o Ddeheubarth i’r gogledd, lladd y brenin newydd ac uno Gwynedd â theyrnas y de, ac am rai blynyddoedd collodd llinach Idwal Foel ei hawliau brenhinol yng Ngwynedd.[[cite:f24a-lloyd1-clynnog]]",
        "## Aber Meweddus",
        "Ymhell cyn i’r môr-ladron ddod, roedd y glannau hyn wedi gweld rhyfel. Mae’r copi hynaf o lyfr Gwynedd o Gyfraith Hywel yn cadw’r cof am sut y lladdwyd Elidir Mwynfawr, tywysog o’r Gogledd, ar ymweliad â Gwynedd gan wŷr Arfon yn Aber Meweddus, heb fod ymhell o Glynnog. Daeth byddin o’r Gogledd dan Rydderch Hael a Chlydno Eidyn i’w ddial a rhoi Arfon i dân a chleddyf, ac yn ateb arweiniodd Rhun ap Maelgwn lu mawr a ddygodd arfau Gwynedd hyd at Afon Forth.[[cite:f24a-lloyd1-clynnog]]",
        "Cofnodwyd yr hanes i ddangos pam fod gan wŷr Arfon yr hawl i flaen y gad yn llu Gwynedd, a chredai Lloyd ei fod yn gorffwys ar ddigwyddiad go iawn. Nododd Eben Fardd, yn ei lyfr Cyff Beuno yn 1863, fod nant sy’n rhedeg i’r Ddesach o Fron yr Erw yn dal i gael ei galw’n afon Wefus, ac mae ‘Moweddus’ mewn rhestr o diroedd eglwys Clynnog.[[cite:f24a-lloyd1-clynnog]]",
        "Felly mae gan lannau Beuno gof hir: am dywysog o’r Gogledd, am y môr-ladron, ac am ryfel Hywel ac Iago. Drwy’r cyfan cadwodd eglwys Clynnog ei thiroedd, ac nid anghofiwyd ei sant.[[cite:f24a-lloyd1-clynnog]]",
    ],
)

# ================================================================ people/tathan
ADD["person:tathan"] = dict(
    en=[
        "## Father of Gwent",
        "From St Athan in the Vale back to Caerwent, Tathan’s name is joined above all to the land of Gwent. Lloyd writes that since the days of Saint Tathan, Caerwent had been the church centre of Gwent, not its seat of government. The saint was remembered as a famous teacher, the head of a college of the same kind as Illtud’s, and he founded a clas of the first rank, ruled by an abbot.[[cite:f24a-lloyd1-tathan]]",
        "All the men of Gwent, Lloyd says, honoured him as the father of their land, its guardian and the avenger of its wrongs.[[cite:f24a-lloyd1-tathan]]",
        "When King Caradog gave up Caerwent to Tathan, the Life says, he moved his own court to a place between the town and the Severn, which Lloyd thought may have been Caldicot.[[cite:f24a-lloyd1-tathan]]",
        "## Abbots of the City of Gwent",
        "The Book of Llandaf keeps the record of Tathan’s church long after his day. It names an ‘abbot of the city of Gwent’ and a ‘lector of the city of Gwent’, a reader and teacher, and it mentions five priests of Tathan, ‘presbiteri tathiu’, who were the clergy of Caerwent.[[cite:f24a-lloyd1-tathan]]",
        "The church is now dedicated to Saint Stephen as well, but there is good evidence that Tathan was its first patron. The Annals of Tewkesbury, under the year 1235, bear witness to it, and so do the Iolo manuscripts.[[cite:f24a-lloyd1-tathan]]",
        "His Life is a sermon for his feast day, written to be read on the day of his festival by a writer of the Norman age, and it was printed in the nineteenth century among the Lives of the Cambro-British Saints.[[cite:f24a-lloyd1-tathan]]",
        "## Asser at Caerwent",
        "Tathan’s town was an old one even in his day. The walls of Caerwent closed in about forty acres, only ten miles from the legion’s fortress at Caerleon, and Lloyd thought they were raised late in Roman times, when each town had to become a place of refuge.[[cite:f24a-lloyd1-tathan]]",
        "Centuries later the town of Tathan drew one famous guest. Asser of St Davids, the scholar whom King Alfred called to his court, agreed to divide his time between Wales and Wessex, but a long illness kept him for many months at a place his book calls ‘Wintonia’.[[cite:f24a-lloyd1-tathan]]",
        "Most readers took that to be Winchester, but W. H. Stevenson, Asser’s editor, read it as Caerwent, and Lloyd agreed. Caerwent, the ‘guentonia urbs’ of the Book of Llandaf, was an old church centre that owed its beginning to Tathan, and it lay on the old Roman road that would carry Asser from Wessex to St Davids.[[cite:f24a-lloyd1-tathan]]",
        "Asser died bishop of Sherborne about AD 910. If Stevenson was right, the house of learning that Tathan founded inside the Roman walls gave shelter to the man who wrote the life of Alfred the Great.[[cite:f24a-lloyd1-tathan]]",
    ],
    cy=[
        "## Tad Gwent",
        "O Sain Tathan yn y Fro yn ôl i Gaerwent, mae enw Tathan ynghlwm uwchlaw popeth wrth wlad Gwent. Ysgrifenna Lloyd mai ers dyddiau Sant Tathan y bu Caerwent yn ganolfan eglwysig Gwent, nid yn sedd ei llywodraeth. Cofid y sant fel athro enwog, pennaeth coleg o’r un math ag un Illtud, a sefydlodd glas o’r radd flaenaf, dan abad.[[cite:f24a-lloyd1-tathan]]",
        "Parchai holl wŷr Gwent ef, medd Lloyd, fel tad eu gwlad, ei gwarcheidwad a dialydd ei cham.[[cite:f24a-lloyd1-tathan]]",
        "Pan ildiodd y Brenin Caradog Gaerwent i Dathan, medd y Fuchedd, symudodd ei lys ei hun i fan rhwng y dref a Môr Hafren, a allai fod, ym marn Lloyd, yng Nghil-y-coed.[[cite:f24a-lloyd1-tathan]]",
        "## Abadau Dinas Gwent",
        "Mae Llyfr Llandaf yn cadw hanes eglwys Tathan ymhell wedi ei ddydd. Mae’n enwi ‘abad dinas Gwent’ a ‘lector dinas Gwent’, darllenydd ac athro, ac mae’n sôn am bum offeiriad Tathan, ‘presbiteri tathiu’, sef clerigwyr Caerwent.[[cite:f24a-lloyd1-tathan]]",
        "Mae’r eglwys yn awr wedi’i chysegru i Sant Steffan hefyd, ond mae tystiolaeth dda mai Tathan oedd ei nawddsant cyntaf. Mae Annales Tewkesbury, dan y flwyddyn 1235, yn tystio i hynny, a Llawysgrifau Iolo hefyd.[[cite:f24a-lloyd1-tathan]]",
        "Pregeth ar gyfer dydd ei ŵyl yw ei Fuchedd, a ysgrifennwyd i’w darllen ar ddydd ei ŵyl gan awdur o oes y Normaniaid, ac fe’i hargraffwyd yn y bedwaredd ganrif ar bymtheg ymhlith Bucheddau’r Cambro-British Saints.[[cite:f24a-lloyd1-tathan]]",
        "## Asser yng Nghaerwent",
        "Roedd tref Tathan yn hen hyd yn oed yn ei ddydd ef. Amgylchynai muriau Caerwent tua deugain erw, dim ond deng milltir o gaer y lleng yng Nghaerllion, a chredai Lloyd iddynt gael eu codi’n hwyr yn y cyfnod Rhufeinig, pan fu’n rhaid i bob tref droi’n lloches.[[cite:f24a-lloyd1-tathan]]",
        "Ganrifoedd wedyn denodd tref Tathan un gwestai enwog. Cytunodd Asser o Dyddewi, yr ysgolhaig a alwodd y Brenin Alffred i’w lys, i rannu ei amser rhwng Cymru a Wessex, ond cadwodd salwch hir ef am fisoedd lawer mewn man a elwir yn ei lyfr yn ‘Wintonia’.[[cite:f24a-lloyd1-tathan]]",
        "Tybiodd y rhan fwyaf o ddarllenwyr mai Caerwynt oedd hwnnw, ond darllenodd W. H. Stevenson, golygydd Asser, ef fel Caerwent, a chytunodd Lloyd. Roedd Caerwent, ‘guentonia urbs’ Llyfr Llandaf, yn hen ganolfan eglwysig a oedd yn ddyledus i Dathan am ei dechrau, ac roedd ar yr hen ffordd Rufeinig a ddygai Asser o Wessex i Dyddewi.[[cite:f24a-lloyd1-tathan]]",
        "Bu Asser farw’n esgob Sherborne tua 910 OC. Os oedd Stevenson yn iawn, rhoddodd y tŷ dysg a sefydlodd Tathan o fewn y muriau Rhufeinig loches i’r gŵr a ysgrifennodd fuchedd Alffred Fawr.[[cite:f24a-lloyd1-tathan]]",
    ],
)

# ================================================================ battles/argoed-llwyfain
ADD["battle:argoed"] = dict(
    en=[
        "## The Men of the North",
        "Owain’s answer at Argoed Llwyfain was one moment in a long war. A list of the kings of Bernicia, put together in the north at the end of the seventh century and now kept at the end of the Historia Brittonum, names two kings against whom the Britons fought. Against Theodric son of Ida, who reigned from AD 572 to 579, ‘Urien and his sons valiantly did battle’. Against Hussa, king from 585 to 592, four kings fought: Urien, Rhydderch the Aged, Gwallog and Morgan.[[cite:f24a-lloyd1-argoed]]",
        "Lloyd calls these leaders the Men of the North, Gwŷr y Gogledd. Others whose names have come down are Llywarch Hen, Clydno Eiddin, Gwrgi and his brother Peredur, and Gwenddoleu ap Ceidio, and they seem to be real people of history. They fought under their own kings, with no single high king above them.[[cite:f24a-lloyd1-argoed]]",
        "## Three Days at Lindisfarne",
        "Of all of them, the writer of that list had a special interest in Urien, and he calls him the most brilliant war-leader on the British side. Urien besieged the English for three days and three nights on the island of Lindisfarne, Ynys Metcaut, and it was on that campaign that he died.[[cite:f24a-lloyd1-argoed]]",
        "The same writer names Urien’s son Rhun, and a great-granddaughter, Rhieinmelth. For many centuries after, as Urien Rheged, the king remained a great figure in the memory of the Cymry.[[cite:f24a-lloyd1-argoed]]",
        "Another of the four kings is known from a writer of the same age. Rhydderch the Aged, later called Rhydderch Hael, the Generous, appears in Adomnán’s Life of Saint Columba, written at the end of the seventh century, as a friend of the saint, ruling at the Rock of Clyde, Alclud, now Dumbarton. So the men who stood with Urien against Hussa were real kings, remembered in more lands than one.[[cite:f24a-lloyd1-argoed]]",
        "## The Name of the Cymry",
        "Lloyd believed that this long struggle in the North was what made the very name of the Cymry. Until then, the people between the Severn and the Forth had called themselves Britons, Brython. But in the face of the English advance, he thought, the peoples of the whole line agreed to know themselves by one common name, Combroges, ‘fellow-countrymen’, fighting for freedom together. In this he followed John Rhys.[[cite:f24a-lloyd1-argoed]]",
        "That, Lloyd argued, is why the name appears so late in history, why it reached the North, where it lives on in Cumberland, ‘the land of the Cymry’, and why it never reached the Britons of Devon, Cornwall and Brittany, who were kin but not allies in this war.[[cite:f24a-lloyd1-argoed]]",
        "So the name the people of Wales still give themselves, and their land, Cymru, may have been made in wars like this one. When Owain and his father’s men stood together at Argoed Llwyfain and would not give hostages, they were fighting as fellow-countrymen, Cymry, side by side.[[cite:f24a-lloyd1-argoed]]",
    ],
    cy=[
        "## Gwŷr y Gogledd",
        "Un foment mewn rhyfel hir oedd ateb Owain yn Argoed Llwyfain. Mae rhestr o frenhinoedd Brynaich, a luniwyd yn y gogledd ddiwedd y seithfed ganrif ac a gedwir yn awr ar ddiwedd yr Historia Brittonum, yn enwi dau frenin y bu’r Brythoniaid yn ymladd yn eu herbyn. Yn erbyn Theodric fab Ida, a deyrnasodd o 572 hyd 579 OC, ‘Urien and his sons valiantly did battle’. Yn erbyn Hussa, brenin o 585 hyd 592, ymladdodd pedwar brenin: Urien, Rhydderch Hen, Gwallog a Morgan.[[cite:f24a-lloyd1-argoed]]",
        "Geilw Lloyd yr arweinwyr hyn yn Wŷr y Gogledd. Ymhlith eraill y daeth eu henwau i lawr mae Llywarch Hen, Clydno Eidyn, Gwrgi a’i frawd Peredur, a Gwenddolau ap Ceidio, ac ymddengys eu bod yn bobl go iawn mewn hanes. Ymladdent dan eu brenhinoedd eu hunain, heb un uchel frenin drostynt.[[cite:f24a-lloyd1-argoed]]",
        "## Tri Diwrnod yn Lindisfarne",
        "O’r rhain i gyd, roedd gan awdur y rhestr honno ddiddordeb arbennig yn Urien, ac mae’n ei alw’n rhyfelwr disgleiriaf y Brythoniaid. Gwarchaeodd Urien ar y Saeson am dri diwrnod a thair nos ar ynys Lindisfarne, Ynys Metcaut, ac yn ystod yr ymgyrch honno y bu farw.[[cite:f24a-lloyd1-argoed]]",
        "Mae’r un awdur yn enwi Rhun fab Urien, a gor-wyres, Rhieinmelth. Am ganrifoedd lawer wedyn, fel Urien Rheged, arhosodd y brenin yn ffigwr mawr yng nghof y Cymry.[[cite:f24a-lloyd1-argoed]]",
        "Mae un arall o’r pedwar brenin yn hysbys o waith awdur o’r un oes. Mae Rhydderch Hen, a elwid wedyn yn Rhydderch Hael, yn ymddangos ym Muchedd Sant Columba gan Adomnán, a ysgrifennwyd ddiwedd y seithfed ganrif, fel cyfaill i’r sant, yn teyrnasu yn Alclud, Dumbarton heddiw. Felly brenhinoedd go iawn oedd y gwŷr a safodd gydag Urien yn erbyn Hussa, a gofid amdanynt mewn mwy nag un wlad.[[cite:f24a-lloyd1-argoed]]",
        "## Enw’r Cymry",
        "Credai Lloyd mai’r frwydr hir hon yn y Gogledd a greodd enw’r Cymry ei hun. Hyd hynny, Brythoniaid, y Brython, y galwai’r bobl rhwng Hafren a Forth eu hunain. Ond yn wyneb ymlediad y Saeson, tybiai ef, cytunodd pobloedd yr holl linell i adnabod ei gilydd wrth un enw cyffredin, Combroges, ‘cydwladwyr’, yn ymladd dros ryddid gyda’i gilydd. Yn hyn dilynai John Rhys.[[cite:f24a-lloyd1-argoed]]",
        "Dyna, dadleuai Lloyd, pam y mae’r enw’n ymddangos mor hwyr mewn hanes, pam y cyrhaeddodd y Gogledd, lle mae’n byw yn Cumberland, ‘gwlad y Cymry’, a pham na chyrhaeddodd erioed Frythoniaid Dyfnaint, Cernyw a Llydaw, a oedd yn geraint ond nid yn gynghreiriaid yn y rhyfel hwn.[[cite:f24a-lloyd1-argoed]]",
        "Felly gall fod yr enw y mae pobl Cymru’n dal i’w roi arnynt eu hunain, ac ar eu gwlad, Cymru, wedi’i greu mewn rhyfeloedd fel hwn. Pan safodd Owain a gwŷr ei dad gyda’i gilydd yn Argoed Llwyfain a gwrthod rhoi gwystlon, ymladd yr oeddent fel cydwladwyr, Cymry, ochr yn ochr.[[cite:f24a-lloyd1-argoed]]",
    ],
)

# ================================================================ people/gwladys
ADD["person:gwladys"] = dict(
    en=[
        "## Brychan’s Daughters",
        "Gwladys’s story begins in her father’s kingdom of Brycheiniog. The earliest full account of Brychan’s family is the tract De Situ Brecheniauc, written about 1200 and kept in the Cotton manuscript Vespasian A. xiv, and it was probably copied from a still older source. Gerald of Wales and Walter Map, who both knew Brecknock and its people well, are the earliest writers to name Brychan.[[cite:f24a-lloyd1-gwladys]]",
        "Brychan, by tradition, was of Irish descent on his father’s side, and from him the country took the name it has borne ever since. The story-tellers of Brecknock had much to tell of him and of his deeds of prowess, and Gwladys was the daughter of a king long remembered in his own land.[[cite:f24a-lloyd1-gwladys]]",
        "The old lists give Brychan twelve sons and twenty-four daughters, and most of them, it is said, took up the religious life. Through his son Rhain Dremrudd the later kings of Brycheiniog traced their line to Brychan, and Lloyd thought he may be counted the real founder of their dynasty.[[cite:f24a-lloyd1-gwladys]]",
        "## Gwynllŵg, Her Husband’s Land",
        "Gwladys went from Brycheiniog to the kingdom of her husband. The old realm of King Glywys had a cantref between the Rhymni and the Usk, and it took its name, Gwynllŵg, from Glywys’s son Gwynllyw. In the English form Wentloog the name is still used today.[[cite:f24a-lloyd1-gwladys]]",
        "On a height near the mouth of the Usk, looking out over the marshy flats of the Severn estuary, stood the church of Gwynllyw, now St Woolos. It was served by a clas, ruled in later times by a dean, and the people of the cantref treasured many stories of the help the saint had given the men of Gwynllŵg in their days of need.[[cite:f24a-lloyd1-gwladys]]",
        "Lloyd adds that the wider land of Glywysing, between the Tawe and the Usk, was the special domain of Cadog, who was sprung from its royal house, so that the son of Gwladys and Gwynllyw became the saint of his father’s country.[[cite:f24a-lloyd1-gwladys]]",
        "## The Old Basilica of Bassaleg",
        "Gwladys’s first church of her own stood at Pencarn, in Bassaleg, and Bassaleg was itself a place of very old faith. Lloyd counts it as another church of high standing in the cantref. Its name is the Latin basilica, a church, and it was the mother church of most of the land between the Rhymni and the Ebbw.[[cite:f24a-lloyd1-gwladys]]",
        "Its old traditions, Lloyd writes, were swept away by the tide of the Norman conquest. But the memory of the queen of Gwynllŵg was not lost. Her name lived on at the Lady’s Well and on Gelligaer mountain, and her son’s name in the great monastery of Llancarfan, so that a daughter of Brychan is still remembered in the land of Gwent and Glamorgan fifteen centuries after her.[[cite:f24a-lloyd1-gwladys]]",
    ],
    cy=[
        "## Merched Brychan",
        "Mae stori Gwladys yn dechrau yn nheyrnas ei thad, Brycheiniog. Yr hanes llawn cynharaf am deulu Brychan yw’r tract De Situ Brecheniauc, a ysgrifennwyd tua 1200 ac a gedwir yn llawysgrif Cotton Vespasian A. xiv, ac mae’n debyg iddo gael ei gopïo o ffynhonnell hŷn fyth. Gerallt Gymro a Walter Map, a adwaenai Frycheiniog a’i phobl yn dda, yw’r awduron cynharaf i enwi Brychan.[[cite:f24a-lloyd1-gwladys]]",
        "Yn ôl traddodiad, roedd Brychan o dras Wyddelig ar ochr ei dad, ac ohono ef y cafodd y wlad yr enw a ddygodd byth er hynny. Roedd gan storïwyr Brycheiniog lawer i’w adrodd amdano ac am ei wrhydri. Roedd Gwladys yn ferch i frenin a gofiwyd yn hir yn ei wlad ei hun.[[cite:f24a-lloyd1-gwladys]]",
        "Mae’r hen restrau’n rhoi i Frychan ddeuddeg mab a phedair merch ar hugain, a’r rhan fwyaf ohonynt, meddir, wedi troi at fywyd crefydd. Trwy ei fab Rhain Dremrudd yr olrheiniai brenhinoedd diweddarach Brycheiniog eu llinach i Frychan, a chredai Lloyd y gellid ei gyfrif yn wir sylfaenydd eu llinach.[[cite:f24a-lloyd1-gwladys]]",
        "## Gwynllŵg, Gwlad ei Gŵr",
        "Aeth Gwladys o Frycheiniog i deyrnas ei gŵr. Roedd gan hen deyrnas y Brenin Glywys gantref rhwng Rhymni ac Wysg, a chymerodd ei enw, Gwynllŵg, oddi wrth Wynllyw fab Glywys. Yn y ffurf Saesneg Wentloog defnyddir yr enw hyd heddiw.[[cite:f24a-lloyd1-gwladys]]",
        "Ar fryn ger aber Wysg, yn edrych dros wastatir corsiog aber Hafren, safai eglwys Gwynllyw, Sant Gwynllyw heddiw. Fe’i gwasanaethid gan glas, a reolid yn ddiweddarach gan ddeon, a thrysorai pobl y cantref lawer stori am y cymorth a roddodd y sant i wŷr Gwynllŵg yn nyddiau eu hangen.[[cite:f24a-lloyd1-gwladys]]",
        "Ychwanega Lloyd mai gwlad ehangach Glywysing, rhwng Tawe ac Wysg, oedd tir arbennig Cadog, a oedd o’i thylwyth brenhinol, fel y daeth mab Gwladys a Gwynllyw yn sant gwlad ei dad.[[cite:f24a-lloyd1-gwladys]]",
        "## Hen Fasilica Basaleg",
        "Safai eglwys gyntaf Gwladys ei hun ym Mhencarn, ym Masaleg, ac roedd Basaleg ei hun yn lle o ffydd hen iawn. Mae Lloyd yn ei chyfrif yn eglwys arall o fri yn y cantref. Ei henw yw’r gair Lladin basilica, eglwys, a hi oedd mam-eglwys y rhan fwyaf o’r tir rhwng Rhymni ac Ebwy.[[cite:f24a-lloyd1-gwladys]]",
        "Ysgubwyd ei hen draddodiadau ymaith, medd Lloyd, gan lanw’r goresgyniad Normanaidd. Ond ni chollwyd y cof am frenhines Gwynllŵg. Bu ei henw fyw yn Ffynnon y Fonesig ac ar fynydd Gelligaer, ac enw ei mab ym mynachlog fawr Llancarfan, fel bod un o ferched Brychan yn dal yn y cof yng ngwlad Gwent a Morgannwg bymtheg canrif ar ei hôl.[[cite:f24a-lloyd1-gwladys]]",
    ],
)

# ================================================================ people/john-ap-john
ADD["person:john-ap-john"] = dict(
    en=[
        "## The Lyon Sails",
        "While John ap John looked back on twenty years with Fox, many of the Friends he had gathered were already looking west. The first Welsh party crossed on the Lyon, which reached the Delaware on 13 August 1682, and Dr Edward Jones wrote home that the English sent them venison and new milk, and that the native people brought venison to their door for sixpence a quarter.[[cite:g27-glenn-merion]]",
        "On the 13th of the first month, 1684, William Penn ordered that the lands bought by the Friends of north and south Wales and the neighbouring counties, about forty thousand acres, be laid out together as one Barony on the west side of the Schuylkill.[[cite:g27-glenn-merion]] From 1682 to 1700 the Welsh were the largest group coming into the colony.[[cite:g82-phmc-welsh]]",
        "## Merion, Haverford and Radnor",
        "The settlers of Merion came mostly from around Bala in Merioneth. John Roberts of Pen y Clwyd in Denbighshire, a millwright, built there in 1683 the first grist mill in the province. The Welsh made roads and mills at their own cost and a ferry over the Schuylkill, and their townships of Merion, Haverford and Radnor became garden spots beside other parts of the province.[[cite:g27-glenn-merion]]",
        "Their meeting house at Merion, begun about 1695 and finished by 1714, still stands and is still used for worship. It is the second-oldest Friends meeting house in the country, a stone building in the shape of a T, and a rare survivor of Welsh-inspired building in America.[[cite:g27-nhl-merion]]",
        "The Welsh held that their Barony should stay one, voting in Philadelphia and settling its own small disputes and taxes. In 1689 Haverford and Radnor were put into Chester County, and Thomas Lloyd spoke for the Welsh in protest. In time the Barony became a name only, but the three townships were still called the Great Welsh Tract until the Revolution. Many of the settlers spoke English and Latin as well, but they wished with pride to keep the old British tongue.[[cite:wt-glenn-county]]",
        "## The Friends He Won",
        "Many of those who crossed had been gathered by John ap John. Ellis Pugh of Penrhos, near Dolgellau, joined the Friends at eighteen under John ap John, and in 1686 set out for Pennsylvania with his family and many other Welsh people. His Annerch i’r Cymry, printed at Philadelphia in 1721, was the first book in Cymraeg published in America, and it is in that book that John is called Siôn ap Siôn.[[cite:wt-dwb-pugh,pt-apjohn-dwb]]",
        "Thomas Lloyd of Dolobran, of the family John had won, took his own family to Pennsylvania in 1683. He became president of the provincial council in 1684 and was deputy governor for William Penn until 1693. His brother Charles built a meeting house for the Friends at Dolobran.[[cite:wt-dwb-lloyd]]",
        "So the work John ap John began in his own home at Pen-y-cefn reached across the Atlantic, and the meetings he built in Wales had daughters in Pennsylvania.[[cite:pt-apjohn-dwb]]",
    ],
    cy=[
        "## Y Lyon yn Hwylio",
        "Tra edrychai John ap John yn ôl ar ugain mlynedd gyda Fox, roedd llawer o’r Cyfeillion a gasglodd eisoes yn edrych tua’r gorllewin. Croesodd y fintai Gymreig gyntaf ar y Lyon, a gyrhaeddodd afon Delaware ar 13 Awst 1682, ac ysgrifennodd Dr Edward Jones adref fod y Saeson wedi anfon cig carw a llaeth newydd atynt, a bod y brodorion yn dod â chig carw at eu drws am chwecheiniog y chwarter.[[cite:g27-glenn-merion]]",
        "Ar y 13eg o’r mis cyntaf, 1684, gorchmynnodd William Penn fod y tiroedd a brynwyd gan Gyfeillion gogledd a de Cymru a’r siroedd cyfagos, tua deugain mil o erwau, yn cael eu gosod gyda’i gilydd yn un Farwniaeth ar ochr orllewinol afon Schuylkill.[[cite:g27-glenn-merion]] O 1682 hyd 1700 y Cymry oedd y fintai fwyaf i ddod i’r wladfa.[[cite:g82-phmc-welsh]]",
        "## Merion, Haverford a Radnor",
        "O ardal y Bala ym Meirionnydd y daeth y rhan fwyaf o wladfawyr Merion. Cododd John Roberts o Ben y Clwyd yn sir Ddinbych, saer melinau, y felin ŷd gyntaf yn y dalaith yno yn 1683. Gwnaeth y Cymry ffyrdd a melinau ar eu cost eu hunain a fferi dros afon Schuylkill, a daeth eu trefgorddau, Merion, Haverford a Radnor, yn erddi o’u cymharu â rhannau eraill o’r dalaith.[[cite:g27-glenn-merion]]",
        "Mae eu tŷ cwrdd ym Merion, a ddechreuwyd tua 1695 ac a orffennwyd erbyn 1714, yn dal i sefyll ac yn dal i gael ei ddefnyddio i addoli. Dyma’r ail dŷ cwrdd hynaf i’r Cyfeillion yn y wlad, adeilad o gerrig ar ffurf T, ac enghraifft brin o adeiladu o ysbrydoliaeth Gymreig yn America.[[cite:g27-nhl-merion]]",
        "Daliai’r Cymry y dylai eu Barwniaeth aros yn un, yn pleidleisio yn Philadelphia ac yn setlo’i mân ddadleuon a’i threthi ei hun. Yn 1689 rhoddwyd Haverford a Radnor yn Sir Chester, a siaradodd Thomas Lloyd dros y Cymry mewn protest. Ymhen amser aeth y Farwniaeth yn ddim ond enw, ond gelwid y tair trefgordd yn Great Welsh Tract hyd y Chwyldro. Siaradai llawer o’r gwladfawyr Saesneg a Lladin hefyd, ond dymunent â balchder gadw’r hen iaith Frythoneg.[[cite:wt-glenn-county]]",
        "## Y Cyfeillion a Enillodd",
        "John ap John a gasglodd lawer o’r rhai a groesodd. Ymunodd Ellis Pugh o Benrhos, ger Dolgellau, â’r Cyfeillion yn ddeunaw oed dan John ap John, ac yn 1686 cychwynnodd am Bennsylvania gyda’i deulu a llawer o Gymry eraill. Ei Annerch i’r Cymry, a argraffwyd yn Philadelphia yn 1721, oedd y llyfr Cymraeg cyntaf a gyhoeddwyd yn America, ac yn y llyfr hwnnw y gelwir John yn Siôn ap Siôn.[[cite:wt-dwb-pugh,pt-apjohn-dwb]]",
        "Aeth Thomas Lloyd o Ddolobran, o’r teulu a enillodd John, â’i deulu ei hun i Bennsylvania yn 1683. Daeth yn llywydd cyngor y dalaith yn 1684 a bu’n ddirprwy lywodraethwr dros William Penn hyd 1693. Cododd ei frawd Charles dŷ cwrdd i’r Cyfeillion yn Nolobran.[[cite:wt-dwb-lloyd]]",
        "Felly cyrhaeddodd y gwaith a ddechreuodd John ap John yn ei gartref ei hun ym Mhen-y-cefn dros yr Iwerydd, ac roedd gan y cyfarfodydd a gododd yng Nghymru ferched ym Mhennsylvania.[[cite:pt-apjohn-dwb]]",
    ],
)

# ================================================================ battles/pentraeth
ADD["battle:pentraeth"] = dict(
    en=[
        "## The Men of Môn in 1157",
        "Pentraeth stands above Traeth Coch, and this same coast of Môn had seen a proud Welsh victory only thirteen years before Hywel fell. In 1157, while Owain Gwynedd and his sons faced Henry II on the mainland, the king’s fleet anchored in the harbour of Moelfre, and knights came ashore in search of plunder. They did not spare the churches of Llanbedr Goch and Llanfair Mathafarn Eithaf.[[cite:f24a-lloyd2-pentraeth]]",
        "In the night the men of the island gathered from every side, and the next day they fought a battle which, says Lloyd, ‘vindicated the outraged honour of the saints of Môn’. The invaders were beaten. Henry fitz Henry, a son of King Henry I by Nest of Pembroke, fell under a shower of spears, and his half-brother Robert fitz Stephen was badly wounded and barely reached the ships.[[cite:f24a-lloyd2-pentraeth]]",
        "The poet Gwalchmai and the old text O Oes Gwrtheyrn both place the fight at Tal Moelfre, and Lloyd knew of no Moelfre in Anglesey but the one on the east coast of the island. Another chronicle, Brenhinedd y Saesson, names Aber Menai as the landing place, and if that is right, Lloyd notes, a line of Gwalchmai’s is all the more to the point: ‘A menai heb drai o drallanw gwaedryar’, which Lloyd gives in English as ‘And Menai ebbed not, for the inflowing of the streams of blood’.[[cite:f24a-lloyd2-pentraeth]]",
        "## The Sharing of Gwynedd",
        "The peace that followed Pentraeth rested on a sharing of the land among the sons of Owain, and the death of their uncle Cadwaladr on the night of 29 February 1172 added to what there was to share.[[cite:f24a-lloyd2-pentraeth]]",
        "Iorwerth Drwyndwn, son of Gwladus, had his part. An elegy for him by Seisyll Bryffwrch calls him ‘ruler of Arfon’, and his grave is said to be at Penmachno, at the head of the Conwy valley. There is good ground, Lloyd thought, for the tradition that he held the commote of Nanconwy with its castle of Dolwyddelan.[[cite:f24a-lloyd2-pentraeth]]",
        "Maelgwn received Anglesey, the island where Hywel had fallen, and Lloyd thought Cynan was probably settled in Ardudwy, Eifionydd and Meirionnydd, the lands his sons held after him.[[cite:f24a-lloyd2-pentraeth]]",
        "## Brothers of the Same Roof",
        "Lloyd saw in Pentraeth a clear picture of the power of fosterage in Welsh life. Boys brought up under one roof grew up bound to one another as foster-brothers, and that bond could be stronger than the bond of blood. The sons of Cadifor, Hywel’s foster-brothers, gave their lives beside him.[[cite:f24a-lloyd2-pentraeth]]",
        "Lloyd points to Gerald of Wales, who wrote of this custom in his Description of Wales.[[cite:f24a-lloyd2-pentraeth]]",
        "And the story of Gwynedd did not end there. Iorwerth’s son was Llywelyn ab Iorwerth, the prince who would one day stand over all Wales. So from the hollow above Pentraeth, and from the sharing that followed it, the line of the greatest of the princes went on.[[cite:f24a-lloyd2-pentraeth]]",
    ],
    cy=[
        "## Gwŷr Môn yn 1157",
        "Saif Pentraeth uwchben Traeth Coch, ac roedd yr un arfordir hwn ym Môn wedi gweld buddugoliaeth falch i’r Cymry dim ond tair blynedd ar ddeg cyn i Hywel syrthio. Yn 1157, tra wynebai Owain Gwynedd a’i feibion Harri II ar y tir mawr, angorodd llynges y brenin yn harbwr Moelfre, a daeth marchogion i’r lan i chwilio am ysbail. Nid arbedasant eglwysi Llanbedr-goch a Llanfair Mathafarn Eithaf.[[cite:f24a-lloyd2-pentraeth]]",
        "Yn y nos ymgasglodd gwŷr yr ynys o bob cyfeiriad, a thrannoeth ymladdasant frwydr a wnaeth, medd Lloyd, ‘vindicated the outraged honour of the saints of Môn’. Trechwyd y goresgynwyr. Syrthiodd Harri fitz Harri, mab i’r Brenin Harri I a Nest o Benfro, dan gawod o waywffyn, a chlwyfwyd ei hanner brawd Robert fitz Stephen yn dost a phrin y cyrhaeddodd y llongau.[[cite:f24a-lloyd2-pentraeth]]",
        "Mae’r bardd Gwalchmai a’r hen destun O Oes Gwrtheyrn ill dau’n gosod yr ymladd yn Nhal Moelfre, ac ni wyddai Lloyd am yr un Moelfre ym Môn ond yr un ar arfordir dwyreiniol yr ynys. Mae cronicl arall, Brenhinedd y Saesson, yn enwi Aber Menai yn fan glanio, ac os yw hynny’n gywir, noda Lloyd, mae llinell o waith Gwalchmai yn fwy i’r pwynt fyth: ‘A menai heb drai o drallanw gwaedryar’, a roddir gan Lloyd yn Saesneg fel ‘And Menai ebbed not, for the inflowing of the streams of blood’.[[cite:f24a-lloyd2-pentraeth]]",
        "## Rhannu Gwynedd",
        "Gorffwysai’r heddwch a ddilynodd Bentraeth ar rannu’r tir rhwng meibion Owain, ac ychwanegodd marw eu hewythr Cadwaladr ar nos 29 Chwefror 1172 at yr hyn oedd i’w rannu.[[cite:f24a-lloyd2-pentraeth]]",
        "Cafodd Iorwerth Drwyndwn, mab Gwladus, ei ran. Mae marwnad iddo gan Seisyll Bryffwrch yn ei alw’n ‘rheolwr Arfon’, a dywedir bod ei fedd ym Mhenmachno, ar ben Dyffryn Conwy. Mae sail dda, ym marn Lloyd, i’r traddodiad iddo ddal cwmwd Nanconwy a’i gastell yn Nolwyddelan.[[cite:f24a-lloyd2-pentraeth]]",
        "Cafodd Maelgwn Fôn, yr ynys lle syrthiodd Hywel, a chredai Lloyd fod Cynan yn ôl pob tebyg wedi’i osod yn Ardudwy, Eifionydd a Meirionnydd, y tiroedd a ddaliodd ei feibion ar ei ôl.[[cite:f24a-lloyd2-pentraeth]]",
        "## Brodyr Dan yr Un To",
        "Gwelai Lloyd ym Mhentraeth ddarlun clir o rym magu plant mewn tŷ arall, y maeth, ym mywyd Cymru. Tyfai bechgyn a fagwyd dan yr un to yn rhwym i’w gilydd fel brodyr maeth, a gallai’r cwlwm hwnnw fod yn gryfach na chwlwm gwaed. Rhoddodd meibion Cadifor, brodyr maeth Hywel, eu bywydau wrth ei ochr.[[cite:f24a-lloyd2-pentraeth]]",
        "Mae Lloyd yn cyfeirio at Gerallt Gymro, a ysgrifennodd am yr arfer hwn yn ei Ddisgrifiad o Gymru.[[cite:f24a-lloyd2-pentraeth]]",
        "Ac ni ddaeth hanes Gwynedd i ben yno. Mab Iorwerth oedd Llywelyn ab Iorwerth, y tywysog a fyddai un dydd yn sefyll dros Gymru gyfan. Felly o’r pant uwchben Pentraeth, ac o’r rhannu a’i dilynodd, aeth llinach y mwyaf o’r tywysogion yn ei blaen.[[cite:f24a-lloyd2-pentraeth]]",
    ],
)

# ================================================================ people/betsi-cadwaladr
ADD["person:betsi-cadwaladr"] = dict(
    en=[
        "## The Bible from Thomas Charles",
        "Through all her voyages Betsi treasured one thing above the rest: the small Welsh Bible Thomas Charles had given her as a child.[[cite:pi-betsi-dwb]] Charles had married Sally Jones, the daughter of a Bala shopkeeper, in 1783, and on 2 July 1784 he joined the Methodist society at Bala, five years before Betsi was born.[[cite:pv-charles-dwb]]",
        "Troubled that the people knew so little of the Scriptures, he trained group after group of travelling teachers, who stayed six or nine months in a place teaching reading and the faith, and he set the Welsh Sunday schools on a firm footing.[[cite:pv-charles-dwb]] In 1800 Mary Jones walked to Bala, barefoot for most of the way, to buy a Bible from him, and the work of Charles and others to supply cheap Welsh Bibles led to the founding of the British and Foreign Bible Society in 1804.[[cite:g78-james-walk]]",
        "This was the Bala of Betsi’s girlhood. Her father Dafydd Cadwaladr was a well-known Methodist preacher and a close friend of Charles.[[cite:pi-betsi-dwb]] Charles died in 1814 and was buried at Llanycil, the church where Betsi had been christened.[[cite:pv-charles-dwb,pi-betsi-dwb]]",
        "## Welsh Friends in London",
        "Wherever she went, Betsi kept close to her own people. In London she stayed with Jac Glan-y-gors, and her younger sister Bridget became maid to Lady Llanover. It was at Bridget’s house in east London that Betsi died.[[cite:pi-betsi-dwb]]",
        "Lady Llanover, Augusta Hall, was the great patron of Welsh culture in her day. She favoured Welsh speakers as servants, had services in Cymraeg in Llanover church and Cymraeg taught in the two Llanover schools, and her home, Llys Llanover, became a centre of Welsh culture, visited by Carnhuanawc, Lady Charlotte Guest and scholars from Brittany and Germany.[[cite:pi-llan-dwb]]",
        "## Jane Williams, Who Wrote It Down",
        "Through that circle Betsi’s story found the woman who would save it. Jane Williams was born in Chelsea on 1 February 1806, but her father was descended from Henry Williams of Ysgafell, near Newtown. She spent the first half of her life at Neuadd Felen near Talgarth, where she learnt Cymraeg and came to love Welsh literature, and there she came to know Lady Llanover, who introduced her to many literary friends.[[cite:f24a-dwb-janewilliams]]",
        "Jane Williams was a writer of courage. In 1848 her pamphlet Artegall answered the reports of the commissioners on education in Wales, testing the witnesses they had called. She edited the writings of Carnhuanawc, and in 1869 she published a History of Wales that was not replaced until the work of Sir John Edward Lloyd.[[cite:f24a-dwb-janewilliams]]",
        "In 1857 she brought out The Autobiography of Elizabeth Davis, a Balaclava Nurse, put together from notes of Betsi’s own talk. Nearly everything known in detail of Betsi’s life comes from those two volumes, so that the voice of the faithfullest of Her Majesty’s nurses still speaks to Wales today.[[cite:pg-dwb-betsi]]",
    ],
    cy=[
        "## Y Beibl gan Thomas Charles",
        "Drwy ei holl fordeithiau trysorai Betsi un peth uwchlaw’r cyfan: y Beibl Cymraeg bach a roddodd Thomas Charles iddi pan oedd yn blentyn.[[cite:pi-betsi-dwb]] Roedd Charles wedi priodi Sally Jones, merch siopwr yn y Bala, yn 1783, ac ar 2 Gorffennaf 1784 ymunodd â’r seiat Fethodistaidd yn y Bala, bum mlynedd cyn geni Betsi.[[cite:pv-charles-dwb]]",
        "Gan ofidio bod y bobl yn gwybod cyn lleied am yr Ysgrythurau, hyfforddodd fintai ar ôl mintai o athrawon teithiol, a arhosai chwech neu naw mis mewn lle yn dysgu darllen a’r ffydd, a gosododd yr ysgolion Sul Cymraeg ar sail gadarn.[[cite:pv-charles-dwb]] Yn 1800 cerddodd Mary Jones i’r Bala, yn droednoeth y rhan fwyaf o’r ffordd, i brynu Beibl ganddo, ac arweiniodd ymdrech Charles ac eraill i gael Beiblau Cymraeg rhad at sefydlu’r Feibl Gymdeithas yn 1804.[[cite:g78-james-walk]]",
        "Dyma Fala dyddiau merch Betsi. Roedd ei thad, Dafydd Cadwaladr, yn bregethwr Methodistaidd adnabyddus ac yn gyfaill agos i Charles.[[cite:pi-betsi-dwb]] Bu Charles farw yn 1814 a’i gladdu yn Llanycil, yr eglwys lle bedyddiwyd Betsi.[[cite:pv-charles-dwb,pi-betsi-dwb]]",
        "## Cyfeillion Cymreig yn Llundain",
        "Lle bynnag yr âi, cadwai Betsi’n agos at ei phobl ei hun. Yn Llundain arhosodd gyda Jac Glan-y-gors, a daeth ei chwaer iau Bridget yn forwyn i Arglwyddes Llanofer. Yn nhŷ Bridget yn nwyrain Llundain y bu Betsi farw.[[cite:pi-betsi-dwb]]",
        "Arglwyddes Llanofer, Augusta Hall, oedd noddwr mawr diwylliant Cymru yn ei dydd. Ffafriai weision a morynion a siaradai Gymraeg, cadwai wasanaethau Cymraeg yn eglwys Llanofer a dysgu Cymraeg yn nwy ysgol Llanofer, a daeth ei chartref, Llys Llanofer, yn ganolfan i ddiwylliant Cymru, ac ymwelwyr fel Carnhuanawc, yr Arglwyddes Charlotte Guest ac ysgolheigion o Lydaw a’r Almaen.[[cite:pi-llan-dwb]]",
        "## Jane Williams, a’i Cofnododd",
        "Trwy’r cylch hwnnw cafodd stori Betsi y fenyw a fyddai’n ei hachub. Ganed Jane Williams yn Chelsea ar 1 Chwefror 1806, ond roedd ei thad yn disgyn o Henry Williams o Ysgafell, ger y Drenewydd. Treuliodd hanner cyntaf ei hoes yn Neuadd Felen ger Talgarth, lle dysgodd Gymraeg a dod i garu llenyddiaeth Cymru, ac yno daeth i adnabod Arglwyddes Llanofer, a’i cyflwynodd i lawer o gyfeillion llengar.[[cite:f24a-dwb-janewilliams]]",
        "Roedd Jane Williams yn awdur dewr. Yn 1848 atebodd ei phamffled Artegall adroddiadau’r comisiynwyr ar addysg yng Nghymru, gan brofi’r tystion a alwyd ganddynt. Golygodd ysgrifeniadau Carnhuanawc, ac yn 1869 cyhoeddodd A History of Wales na ddisodlwyd nes gwaith Syr John Edward Lloyd.[[cite:f24a-dwb-janewilliams]]",
        "Yn 1857 cyhoeddodd The Autobiography of Elizabeth Davis, a Balaclava Nurse, wedi’i llunio o nodiadau o sgwrs Betsi ei hun. O’r ddwy gyfrol honno y daw bron popeth a wyddys yn fanwl am fywyd Betsi, fel bod llais ffyddlonaf o nyrsys Ei Mawrhydi yn dal i siarad â Chymru heddiw.[[cite:pg-dwb-betsi]]",
    ],
)

# ================================================================ people/cynwyl
ADD["person:cynwyl"] = dict(
    en=[
        "## Dunawd and Augustine",
        "Long before Cynwyl’s name was set beside Arthur’s, his family’s monastery on the Dee had its own place in the history of Britain. Lloyd writes that the monastery of Bangor on the Dee had been set up in the middle of the sixth century by Deiniol, Cynwyl’s brother, who also founded the first Bangor on the Menai.[[cite:f24a-lloyd1-cynwyl]]",
        "Bede tells how Augustine, the missionary from Rome, met the bishops of the Britons. To the second meeting came seven British bishops and many learned men, above all from the great monastery of Bangor, which was ruled at that time by Abbot Dunod, Cynwyl’s father Dunawd.[[cite:f24a-lloyd1-cynwyl]]",
        "Augustine asked them to keep Easter by the Roman reckoning, to complete baptism in the Roman way, and to join him in preaching to the English. To none of these would the Britons agree, nor would they take Augustine as their archbishop.[[cite:f24a-lloyd1-cynwyl]]",
        "Lloyd thought the meetings were probably held not far from Bangor. Bede calls the place of the first one Augustine’s Oak, and Lloyd leaned to Aust, on the shore of the Severn, which was known in Cymraeg as Penrhyn Awstin.[[cite:f24a-lloyd1-cynwyl]]",
        "## The Monks at Chester",
        "Some years later the monks of Bangor paid dearly for their faith. When Æthelfrith of Northumbria came to fight the Britons at Chester, many hundreds of monks from Bangor, after a fast of three days, stood near the field to pray for their countrymen. Æthelfrith asked what they were doing, and when he was told, he said that if they cried to their God against him, they fought against him as surely as men with weapons. He ordered them to be attacked, and twelve hundred are said to have been killed.[[cite:f24a-lloyd1-cynwyl]]",
        "Lloyd calls it ‘a piteous tragedy’. Bede adds that Æthelfrith’s victory was not won without heavy loss on his own side.[[cite:f24a-lloyd1-cynwyl]]",
        "## Caeo, Heart of the Great Cantref",
        "Cynwyl chose his home in the south well. Caeo was one of the seven commotes of Cantref Mawr. It took in the upper valley of the Cothi and formed the heart of the cantref, ‘the inmost retreat’, Lloyd writes, ‘in a land where nature ever gave the sons of the soil her kindly, overshadowing protection’.[[cite:f24a-lloyd1-cynwyl]]",
        "Gerald of Wales called Cantref Mawr, with its thick woods, the safest refuge of the people of south Wales in time of need. The Romans had known the valley too, and a road from Llanio can still be traced as far as the ancient mines of Gogofau on the Cothi.[[cite:f24a-lloyd1-cynwyl]]",
        "So the son of the North, whose family had seen Bangor rise on the Dee, made his last home in the most sheltered valley of Deheubarth, in the heart of the Great Cantref, where the parish of Cynwyl Gaeo still carries his name.[[cite:f24a-lloyd1-cynwyl]]",
    ],
    cy=[
        "## Dunawd ac Awstin",
        "Ymhell cyn gosod enw Cynwyl wrth enw Arthur, roedd gan fynachlog ei deulu ar afon Dyfrdwy ei lle ei hun yn hanes Prydain. Ysgrifenna Lloyd mai Deiniol, brawd Cynwyl, a sefydlodd fynachlog Bangor Is-coed ganol y chweched ganrif, ac ef hefyd a sefydlodd y Bangor gyntaf ar lan Menai.[[cite:f24a-lloyd1-cynwyl]]",
        "Mae Beda’n adrodd sut y cyfarfu Awstin, y cenhadwr o Rufain, ag esgobion y Brythoniaid. I’r ail gyfarfod daeth saith esgob Brythonig a llawer o wŷr dysgedig, yn bennaf o fynachlog fawr Bangor, a reolid bryd hynny gan yr Abad Dunod, sef Dunawd tad Cynwyl.[[cite:f24a-lloyd1-cynwyl]]",
        "Gofynnodd Awstin iddynt gadw’r Pasg yn ôl cyfrif Rhufain, cwblhau bedydd yn null Rhufain, ac ymuno ag ef i bregethu i’r Saeson. Ni chytunai’r Brythoniaid i’r un o’r rhain, ac ni dderbynient Awstin yn archesgob arnynt.[[cite:f24a-lloyd1-cynwyl]]",
        "Credai Lloyd mai heb fod ymhell o Fangor, yn ôl pob tebyg, y cynhaliwyd y cyfarfodydd. Geilw Beda fan y cyntaf yn Dderwen Awstin, a phwysai Lloyd tuag at Aust, ar lan Hafren, a elwid yn Gymraeg yn Benrhyn Awstin.[[cite:f24a-lloyd1-cynwyl]]",
        "## Y Mynaich yng Nghaer",
        "Rai blynyddoedd wedyn talodd mynaich Bangor yn ddrud am eu ffydd. Pan ddaeth Æthelfrith o Northumbria i ymladd â’r Brythoniaid yng Nghaer, safodd cannoedd lawer o fynaich o Fangor, wedi ympryd o dri diwrnod, ger y maes i weddïo dros eu cydwladwyr. Gofynnodd Æthelfrith beth a wnaent, a phan ddywedwyd wrtho, dywedodd eu bod, os gwaeddent ar eu Duw yn ei erbyn, yn ymladd yn ei erbyn mor sicr â gwŷr arfog. Gorchmynnodd ymosod arnynt, a dywedir i ddeuddeg cant gael eu lladd.[[cite:f24a-lloyd1-cynwyl]]",
        "Geilw Lloyd hi’n ‘a piteous tragedy’. Ychwanega Beda na enillwyd buddugoliaeth Æthelfrith heb golled drom ar ei ochr ef ei hun.[[cite:f24a-lloyd1-cynwyl]]",
        "## Caeo, Calon y Cantref Mawr",
        "Dewisodd Cynwyl ei gartref yn y de yn dda. Roedd Caeo yn un o saith cwmwd y Cantref Mawr. Cynhwysai ran uchaf dyffryn Cothi ac roedd yn galon i’r cantref, ‘the inmost retreat’, medd Lloyd, ‘in a land where nature ever gave the sons of the soil her kindly, overshadowing protection’.[[cite:f24a-lloyd1-cynwyl]]",
        "Galwodd Gerallt Gymro y Cantref Mawr, â’i goedwigoedd trwchus, yn lloches ddiogelaf pobl de Cymru yn nydd eu hangen. Roedd y Rhufeiniaid wedi adnabod y dyffryn hefyd, a gellir olrhain ffordd o Lanio hyd heddiw at hen fwynfeydd Gogofau ar Gothi.[[cite:f24a-lloyd1-cynwyl]]",
        "Felly gwnaeth mab y Gogledd, y gwelodd ei deulu Fangor yn codi ar lan Dyfrdwy, ei gartref olaf yn nyffryn mwyaf cysgodol Deheubarth, yng nghalon y Cantref Mawr, lle mae plwyf Cynwyl Gaeo yn dal i gario ei enw.[[cite:f24a-lloyd1-cynwyl]]",
    ],
)
