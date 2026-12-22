"""Castell Dolbadarn: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole
Dolbadarn set (the castle, Llywelyn ap Gruffudd, Bryn Derwin 1255, Dafydd ap Gruffudd) are all kept here, prefix db-.
The older keys (lp-, g05-, g07-, g23-, g77-, g83-, b3g- ...) stay where they were and are reused."""
from person_long_common import src

LONG, CITES = {}, {}

_ARCH = "https://archive.org/stream/"
_LL = _ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


CITES["db-cadw-visit"] = _s(
    "Cadw", "Cadw",
    "Castell Dolbadarn: Welsh castle and solitary guardian of Eryri’s Llanberis Pass",
    "Cadw, the Welsh Government’s historic environment service: places to visit",
    "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: lleoedd i ymweld â nhw",
    ("On a lofty, lonely spot above Llyn Padarn, the native-built castle was once a vital link in the defences of the kingdom "
     "of Gwynedd; most likely built by Llywelyn ap Iorwerth in the late 12th or early 13th century, it watched over the route "
     "inland from Caernarfon to the upper Conwy valley; the sturdy round tower, very different in style from the unmortared "
     "slate slabs of the curtain walls, stands 50 ft (15.2 m) high, its design probably inspired by towers built by "
     "Llywelyn’s rivals in the southern March; open all year in reasonable daylight hours; a pay and display car park "
     "across the road, then a 10 to 25 minute walk on farm tracks, steeper near the castle; one ruinous stair leads to the "
     "top; half a mile south-east of Llanberis on the A4086, postcode LL55 4UB.",
     "Ar lecyn uchel, unig uwchben Llyn Padarn, roedd y castell Cymreig hwn unwaith yn ddolen hanfodol yn amddiffynfeydd "
     "teyrnas Gwynedd; fe’i codwyd yn fwyaf tebyg gan Lywelyn ab Iorwerth ddiwedd y 12fed ganrif neu ddechrau’r 13eg, a "
     "gwyliai’r ffordd o Gaernarfon i flaenau dyffryn Conwy; mae’r tŵr crwn cadarn, mor wahanol i slabiau llechfaen di-forter "
     "y llenfuriau, yn 50 troedfedd (15.2 m) o uchder, a’i gynllun yn debyg o fod wedi’i ysbrydoli gan dyrau cystadleuwyr "
     "Llywelyn yn y Mers deheuol; ar agor drwy’r flwyddyn yn ystod oriau golau dydd rhesymol; maes parcio talu ac arddangos "
     "dros y ffordd, yna taith gerdded 10 i 25 munud ar hyd traciau fferm, yn fwy serth ger y castell; mae un grisiau "
     "adfeiliedig yn arwain i’r copa; hanner milltir i’r de-ddwyrain o Lanberis ar yr A4086, cod post LL55 4UB."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-dolbadarn")

CITES["db-cadw-listed"] = _s(
    "Cadw, listed building 21854", "Cadw, adeilad rhestredig 21854",
    "Dolbadarn Castle (listed building 21854, Grade I): full report",
    "Cadw, Full Report for Listed Buildings (designated 28 May 1999)",
    "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig (dynodwyd 28 Mai 1999)",
    ("On a natural rock outcrop at the north-west end of Llyn Peris, a prominent feature in the landscape; probably built by "
     "Llywelyn ap Iorwerth towards the end of his life; partly dismantled after the conquest, some of its timber taken to "
     "Caernarfon for the royal castle in 1284; the curtain wall and outbuildings, now fragmentary, post-date the keep and "
     "may have been added by the English; painted by many artists, Turner among them; the circular keep stands about 14.5 m, "
     "of regularly coursed, tightly packed slate-stone slabs, its original entrance on the north-west side under a steeply "
     "pointed arch, with a well-preserved garderobe tower beside it and narrow windows lighting the spiral stair; inside, "
     "the stair, the remains of two large fireplaces and the sockets of the floor beams; listed Grade I as a well-preserved "
     "thirteenth-century native Welsh castle.",
     "Ar frigiad craig naturiol ym mhen gogledd-orllewinol Llyn Peris, nodwedd amlwg yn y tirwedd; fe’i codwyd yn ôl pob "
     "tebyg gan Lywelyn ab Iorwerth tua diwedd ei oes; fe’i datgymalwyd yn rhannol wedi’r goncwest, a chymryd peth o’i goed "
     "i Gaernarfon ar gyfer y castell brenhinol yn 1284; mae’r llenfur a’r tai allan, darnau’n unig erbyn hyn, yn ddiweddarach "
     "na’r gorthwr ac efallai i’r Saeson eu hychwanegu; fe’i peintiwyd gan lawer o arlunwyr, Turner yn eu plith; saif y "
     "gorthwr crwn tua 14.5 m, o slabiau llechfaen mewn cyrsiau rheolaidd, tyn, a’i fynedfa wreiddiol ar yr ochr ogledd-"
     "orllewinol dan fwa pigfain serth, gyda thŵr geudy wedi’i gadw’n dda wrth ei hochr a ffenestri cul yn goleuo’r grisiau "
     "tro; y tu mewn, y grisiau, olion dau le tân mawr a thyllau trawstiau’r lloriau; rhestredig Gradd I fel castell Cymreig "
     "o’r drydedd ganrif ar ddeg sydd wedi’i gadw’n dda."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=21854")

CITES["db-morris-1283"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, chapter V, ‘The War of 1282 and 1283’, pp. 190–195",
    "John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    ("In January 1283 Edward’s army, with 3,000 foot from Chester under William de Ryther, 1,000 from Shropshire under Richard de Boys and 1,000 from the south-east March under Hugh de Turberville, crossed from the Clwyd by Llangernyw to the upper Conwy and laid siege to Dolwyddelan; "
     "the queen at Rhuddlan paid messengers who brought news of its fall on 24 January, and Morris calls it the birthplace "
     "of Llywelyn the Great; it was given to Gruffudd ap Tudur as constable; in March Edward moved to Conwy, which was his "
     "headquarters for the rest of the war, while Otto de Grandison and John de Vescy spread west from Bangor to Caernarfon "
     "and Harlech; very many small bands, mostly of Welshmen in English pay, were sent into Snowdonia to hunt Dafydd, who "
     "broke out into the country of Cadair Idris and made a new centre of resistance at Bere castle, lying ‘in a cwm rising out of the heart of Cader’, commanding the valley and passes and approachable only from the south; when he fled back to "
     "Snowdonia, Edward filled the valley and went in from Llanrwst and Betws with 7,000 foot, 6,000 of them raised by Hugh "
     "de Turberville, and through May and June 3,000 to 4,000 were kept searching for him; many hostages were given up as "
     "the Welsh made their peace; at last he was caught and handed over ‘per homines lingue sue’, by men of his own tongue; "
     "Edward announced it in writs of 28 June summoning his barons to Shrewsbury to decide his fate; early in September he "
     "was escorted through Rhuddlan, and his two sons, Owain and Llywelyn, were sent to Bristol; Caernarfon and Conwy "
     "castles were begun in 1283.",
     "Ym mis Ionawr 1283 croesodd byddin Edward, gyda 3,000 o wŷr traed o Gaer dan William de Ryther, 1,000 o swydd Amwythig dan Richard de Boys a 1,000 o’r Mers de-ddwyreiniol dan Hugh de Turberville, o Glwyd heibio Llangernyw i flaenau Conwy a gwarchae ar Ddolwyddelan; talodd y "
     "frenhines yn Rhuddlan i negeswyr a ddaeth â’r newydd am ei gwymp ar 24 Ionawr, a geilw Morris ef yn fan geni Llywelyn "
     "Fawr; fe’i rhoddwyd i Ruffudd ap Tudur yn gwnstabl; ym mis Mawrth symudodd Edward i Gonwy, ei bencadlys am weddill y "
     "rhyfel, tra lledodd Otto de Grandison a John de Vescy i’r gorllewin o Fangor i Gaernarfon a Harlech; anfonwyd llawer "
     "iawn o fintai bychain, Cymry yng nghyflog y Saeson gan mwyaf, i Eryri i hela Dafydd, a dorrodd allan i wlad Cadair "
     "Idris a gwneud canolfan wrthsafiad newydd yng nghastell y Bere, mewn cwm yn codi o galon Cadair, yn rheoli’r dyffryn a’r bylchau, a dim ond o’r de y gellid dod ato; pan ffodd yn ôl i Eryri, llanwodd Edward y dyffryn a mynd i mewn "
     "o Lanrwst a Betws gyda 7,000 o wŷr traed, 6,000 ohonynt wedi’u codi gan Hugh de Turberville, a thrwy Fai a Mehefin "
     "cadwyd 3,000 i 4,000 yn chwilio amdano; rhoddwyd llawer o wystlon wrth i’r Cymry wneud eu heddwch; o’r diwedd daliwyd "
     "ef a’i drosglwyddo ‘per homines lingue sue’, gan wŷr o’i iaith ei hun; cyhoeddodd Edward hynny mewn gwritiau ar 28 "
     "Mehefin yn galw ei farwniaid i Amwythig i benderfynu ei dynged; ddechrau Medi fe’i hebryngwyd drwy Ruddlan, ac "
     "anfonwyd ei ddau fab, Owain a Llywelyn, i Fryste; dechreuwyd cestyll Caernarfon a Chonwy yn 1283."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["db-lloyd-1263"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 730–731 and note 75",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("In the spring of 1263, as the barons’ war was about to break out in England, Dafydd left his brother’s side for the "
     "king’s and was promised the cantrefs of Rhufoniog and Dyffryn Clwyd; Lloyd notes that the Chester annals say Dafydd "
     "was anxious to bring about the freeing of his brother Owain.",
     "Yng ngwanwyn 1263, a rhyfel y barwniaid ar fin torri yn Lloegr, gadawodd Dafydd ochr ei frawd am ochr y brenin, ac "
     "addawyd iddo gantrefi Rhufoniog a Dyffryn Clwyd; noda Lloyd fod blwyddnodion Caer yn dweud bod Dafydd yn awyddus i sicrhau "
     "rhyddid ei frawd Owain."),
    url=_LL)

CITES["db-lloyd-1269"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 742–743",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    ("J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive"),
    ("Llywelyn was unmarried in these years; another brother, Rhodri, was also kept in custody, and in 1272 an effort was "
     "made to give him money to marry an Irish heiress, but the match did not come off and he went to England; Dafydd, "
     "specially provided for in the peace of 1267, was settled in 1269 on land of his own through the mediation of the "
     "bishops of Bangor and St Asaph; he was with his brother at the siege of Caerphilly in November 1271, and is named as "
     "one of his council in September 1273.",
     "Roedd Llywelyn yn ddibriod yn y blynyddoedd hyn; cadwyd brawd arall, Rhodri, yn y ddalfa hefyd, ac yn 1272 ceisiwyd "
     "rhoi arian iddo briodi aeres o Iwerddon, ond ni ddaeth y briodas i ddim ac aeth i Loegr; cafodd Dafydd, y gwnaed "
     "darpariaeth arbennig iddo yn heddwch 1267, ei sefydlu yn 1269 ar dir ei hun drwy gyfryngu esgobion Bangor a Llanelwy; "
     "roedd gyda’i frawd yng ngwarchae Caerffili ym mis Tachwedd 1271, ac fe’i henwir yn un o’i gyngor ym mis Medi 1273."),
    url=_LL)

CITES["db-tate-turner"] = _s(
    "Tate", "Tate",
    "J. M. W. Turner: Dolbadarn Sketchbook (1799), Dolbadarn Castle and Lake Llanberis (1798), Dolbadarn Castle: Colour Study (?1799–1800) and related works",
    "Tate, collection online (the Turner Bequest)",
    "Tate, y casgliad ar-lein (Cymynrodd Turner)",
    ("Tate holds a whole Dolbadarn Sketchbook of 1799 and many of Turner’s drawings of the castle from his tours of 1798 and "
     "1799: Dolbadarn Castle and Lake Llanberis and View from Dolbadarn towards the Pass of Llanberis (1798), Dolbadarn "
     "Castle from Llyn Padarn, Dolbadarn Castle Seen from Below and Two Studies of the Tower of Dolbadarn Castle (1799), and "
     "colour studies of about 1799–1800, among them Llanberis Lake and Dolbadarn Castle, with Snowdon Beyond.",
     "Mae gan Tate Lyfr Brasluniau Dolbadarn cyfan o 1799 a llawer o luniau Turner o’r castell o’i deithiau yn 1798 a 1799: "
     "Dolbadarn Castle and Lake Llanberis a View from Dolbadarn towards the Pass of Llanberis (1798), Dolbadarn Castle from "
     "Llyn Padarn, Dolbadarn Castle Seen from Below a Two Studies of the Tower of Dolbadarn Castle (1799), ac astudiaethau "
     "lliw o tua 1799–1800, yn eu plith Llanberis Lake and Dolbadarn Castle, with Snowdon Beyond."),
    url="https://www.tate.org.uk/art/artworks/dolbadarn-sketchbook-65699")

CITES["db-ra-turner"] = _s(
    "Royal Academy", "Yr Academi Frenhinol",
    "Explore J. M. W. Turner’s painting, ‘Dolbadern Castle’",
    "Royal Academy of Arts, on Google Arts & Culture",
    "Academi Frenhinol y Celfyddydau, ar Google Arts & Culture",
    ("Turner’s Dolbadern Castle shows the thirteenth-century castle at Llanberis; it was exhibited at the Royal Academy in "
     "1800 with lines of verse, probably Turner’s own: ‘How awful is the silence of the waste, / Where nature lifts her "
     "mountains to the sky. / Majestic solitude, behold the tower / Where hopeless OWEN, long imprison’d, pin’d, / And wrung "
     "his hands for liberty in vain’; Owain Goch ap Gruffydd was imprisoned in the castle by his brother Llywelyn for two "
     "decades, until he was released under a new treaty.",
     "Mae Dolbadern Castle Turner yn dangos castell y drydedd ganrif ar ddeg yn Llanberis; fe’i harddangoswyd yn yr Academi "
     "Frenhinol yn 1800 gyda llinellau o farddoniaeth, gan Turner ei hun yn ôl pob tebyg, am y tŵr lle bu Owen, yn "
     "anobeithiol ac yn hir ei garchar, yn hiraethu ac yn gwasgu ei ddwylo am ryddid yn ofer; carcharwyd Owain Goch ap "
     "Gruffudd yn y castell gan ei frawd Llywelyn am ugain mlynedd, nes ei ryddhau dan gytundeb newydd."),
    url="https://artsandculture.google.com/story/kAXRW2sW6AH-JQ")

CITES["db-nmw-wilson"] = _s(
    "Amgueddfa Cymru", "Amgueddfa Cymru",
    "Richard Wilson, Dolbadarn Castle (NMW A 72)",
    "Amgueddfa Cymru – Museum Wales, Collections Online",
    "Amgueddfa Cymru, Casgliadau Ar-lein",
    ("Oil on canvas, 92.4 × 126.2 cm, probably painted about 1764–65, bought in 1937; the castle’s circular keep, probably "
     "built in the thirteenth century by Llywelyn the Great, stands at the centre above Llyn Padarn, with Snowdon in the "
     "background; by 1283 the castle had been seized by the English army and its timber taken for Caernarfon Castle, and it "
     "played a part in the fight for Welsh independence in Owain Glyndŵr’s rising; Wilson’s journey to Italy in the 1750s "
     "transformed his work, and he reshaped the scene as a classical composition; the painting helped to raise the standing "
     "of the Welsh landscape in cultural circles; X-rays show that the castle was painted over a portrait of a woman.",
     "Olew ar gynfas, 92.4 × 126.2 cm, wedi’i beintio tua 1764–65 yn ôl pob tebyg, a’i brynu yn 1937; saif gorthwr crwn y "
     "castell, a godwyd yn y drydedd ganrif ar ddeg gan Lywelyn Fawr yn ôl pob tebyg, yn y canol uwchben Llyn Padarn, gyda’r "
     "Wyddfa yn y cefndir; erbyn 1283 roedd byddin Lloegr wedi cipio’r castell a mynd â’i goed i Gastell Caernarfon, a bu iddo "
     "ran yn y frwydr dros annibyniaeth Cymru yng ngwrthryfel Owain Glyndŵr; trawsnewidiodd taith Wilson i’r Eidal yn y "
     "1750au ei waith, ac ail-luniodd yr olygfa yn gyfansoddiad clasurol; helpodd y llun i godi statws tirwedd Cymru mewn "
     "cylchoedd diwylliannol; dengys pelydrau X i’r castell gael ei beintio dros bortread o wraig."),
    url="https://museum.wales/collections/online/object/79d4d7b5-a5c0-3b83-ab20-b821bbd19ffb/Dolbadarn-Castle/")


LONG["dolbadarn"] = dict(
    en=[
        "Castell Dolbadarn stands on a rock between two lakes at the foot of the Llanberis Pass, with Yr Wyddfa rising behind it. It was built by Llywelyn Fawr, the greatest of the princes of Gwynedd, to hold the road into the heart of Eryri. Its round tower has stood for almost eight hundred years. It saw the prince’s grandson Llywelyn ap Gruffudd keep his elder brother here for twenty years, and it saw Dafydd ap Gruffudd, the last prince of the house of Aberffraw, write his letters here as Prince of Wales in the final summer of Welsh freedom.[[cite:lp-dolbadarn-coflein,g23-cadw-dolbadarn,g83-lloyd-owaingoch,g07-dwb-dafyddg]]",
        "|| Builder | Llywelyn Fawr, Llywelyn ab Iorwerth[[cite:lp-dolbadarn-coflein,g05-cadw-dolbadarn]]",
        "|| Round tower | 1230s; about 15 metres high[[cite:lp-dolbadarn-coflein,db-cadw-visit]]",
        "|| Guarding | The road from Caernarfon to the upper Conwy valley[[cite:db-cadw-visit]]",
        "|| Prisoner | Owain Goch, by tradition, 1255–1277[[cite:g05-coflein-dolbadarn,g83-lloyd-owaingoch]]",
        "|| Last stand | Dafydd ap Gruffudd, Prince of Wales, 1283[[cite:g07-dwb-dafyddg,g77-her-dolbadarn]]",
        "|| Care | Cadw; open all year[[cite:db-cadw-visit]]",
        "## Between two lakes",
        "The road from the Menai coast to the high valleys of Eryri climbs past Llyn Padarn, about two miles long, and Llyn Peris, about a mile long. A neck of land some two hundred yards wide parts the two lakes, and Dolbadarn stands on its rock right there.[[cite:g23-lewis-llanberis,db-cadw-listed]] Whoever held the rock held the way through the pass to Pen-y-pass and on to Dyffryn Conwy, and kept watch over the rich cattle pastures of the valley floor.[[cite:lp-dolbadarn-coflein,db-cadw-visit]]",
        "The names are older than the castle. Llanberis takes its name from the church of Saint Peris, who is said to have lived here in the sixth century with the hermit Padarn, and Dolbadarn means Padarn’s meadow. Samuel Lewis, writing in 1849, called the castle the chief defence of this part of Wales in its day.[[cite:g23-lewis-llanberis]] Some believe there was a fort here as early as the sixth century, raised by Maelgwn Gwynedd, though no remains of it have been found.[[cite:g77-her-dolbadarn]]",
        "## Llywelyn Fawr’s castle",
        "The stone castle was built by Llywelyn ab Iorwerth, Llywelyn Fawr, who ruled Gwynedd from about 1200 to 1240 and led the princes of Wales for a generation. It was one of three castles he began to guard the passes into Eryri, with Dolwyddelan in the Lledr valley and Castell y Bere below Cadair Idris.[[cite:lp-dolbadarn-coflein,ct-coflein-dolwyddelan]]",
        "From the spring of 1230 Llywelyn styled himself prince of Aberffraw and lord of Snowdon. The title said what Dolbadarn was for. Aberffraw on Môn was the old royal seat of his house, and Snowdon, Eryri, was the mountain fortress at the heart of his power.[[cite:g04-lloyd-titles]]",
        "The first castle was simple and strong. A curtain wall of slate slabs, laid without mortar, ran round the top of the rock, with a hall and other buildings inside it. Then, in the 1230s, Llywelyn added the great round tower, built in a very different style from the walls around it.[[cite:lp-dolbadarn-coflein,db-cadw-visit]] Cadw thinks its design was probably inspired by the round towers that the lords of the southern March were building at the same time. Llywelyn knew his rivals’ castles well, and he built as well as any of them.[[cite:db-cadw-visit]]",
        "## The round tower",
        "The tower is built of slate-stone slabs, laid in tight, regular courses, and it still stands about fifteen metres high.[[cite:db-cadw-listed,db-cadw-visit]] It once held three floors. Its door was on the first floor, reached by a timber stair, and it was guarded, which is rare in a Welsh castle, by a portcullis.[[cite:lp-dolbadarn-coflein,g77-her-dolbadarn]]",
        "Beside the door a small garderobe tower, the castle’s latrine, still clings to the wall, and a line of narrow windows climbs the other side, lighting the stair inside. The stair winds up within the thickness of the wall to the main chamber, and halfway up it turns the other way.[[cite:db-cadw-listed,lp-dolbadarn-coflein]] Inside, now open to the sky, are the remains of two large fireplaces and the holes where the great beams of the floors once rested.[[cite:db-cadw-listed]] Cadw lists the tower at Grade I as a well-preserved native Welsh castle of the thirteenth century.[[cite:db-cadw-listed]]",
        "## The heirs of Llywelyn Fawr",
        "Llywelyn Fawr died in April 1240 and was buried at Aberconwy. His son Dafydd ap Llywelyn held Gwynedd against Henry III with great courage, until he too died at Aber in March 1246, with no son to follow him.[[cite:g05-brut,b3g-brut-1244]] The chronicler called him the shield of Wales.[[cite:g04-lloyd-titles]]",
        "Gwynedd then passed to the sons of Llywelyn Fawr’s eldest son, Gruffudd, who had died in 1244 trying to escape from the Tower of London. There were four of them: Owain Goch, Owain the Red, the eldest; Llywelyn; Dafydd; and Rhodri.[[cite:pm-gllew-dwb,b3g-brut-1244]] Owain and Llywelyn ruled together, and by the advice of good men they divided the land between them in two halves. In 1247 the Treaty of Woodstock left them only the land west of the Conwy.[[cite:b3g-brut-1255,g07-dwb-llywg]]",
        "## Bryn Derwin",
        "For eight years the brothers shared that smaller realm. Then, in the summer of 1255, the quarrel over it came to war. Owain Goch and the young Dafydd brought an army against Llywelyn, and he waited for them at Bryn Derwin, in the pass between Arfon and Eifionydd.[[cite:b3g-lloyd-1255,g07-dwb-llywg]]",
        "> Llywelyn and his men awaited, without fear, confiding in God, at Bryn Derwin, the cruel coming of his brothers, accompanied by a vast army; and before the end of one hour, Owain the Red was taken, and David fled. | Brut y Tywysogion, the year 1255",
        "Llywelyn took the lands of both brothers without opposition, and from that hour he was master of Gwynedd west of the Conwy. Dafydd was set free the next year and given a high place at his brother’s court. Owain was kept a prisoner.[[cite:b3g-brut-1255,g05-dwb-dafydd3]] The battle has its own page on this site.",
        "## The prisoner in the tower",
        "Owain Goch was held for more than twenty years. The tradition, set down by John Leland in the sixteenth century, is that he spent those years at Dolbadarn, and the Royal Commission thinks the round tower was probably his prison from 1255 to 1277.[[cite:g83-lloyd-owaingoch,g05-coflein-dolbadarn]]",
        "Owain was much loved by the poets. Hywel Foel ap Griffri made two poems for him, and they are among the saddest of the age. He was bold enough to tell Llywelyn that brother should forgive brother, since both hoped for the mercy of God, and that God alone might take away a man’s rightful inheritance.[[cite:g83-lloyd-owaingoch]] He sang that if Owain were free, like Rhun ap Beli in the old days, he would not let the English burn the borders of Wales.[[cite:g83-wcd-hywelfoel]]",
        "Llywelyn had his reasons. Gwynedd had been split once already, and he meant to make it whole and lead all Wales. Owain was set free at last after the war of 1277, and Llywelyn, with his full consent, gave him the cantref of Llŷn.[[cite:b3g-brut-1255,g05-dwb-owaingoch]] He is thought to have died before 1282.[[cite:g05-dwb-owaingoch]]",
        "-> text-owain-goch.html | Hywel Foel’s poems for Owain Goch",
        "## The prince who held the pass",
        "In the years that Owain sat in the tower, his brother did more than any prince before him. In 1256 he crossed the Conwy and freed the Four Cantrefs, and in 1258 the lords of Wales did homage to him as Prince of Wales.[[cite:b3g-lloyd-1256,g04-lloyd-titles]] By the Treaty of Montgomery in 1267 the king of England himself recognised Llywelyn and his heirs as Princes of Wales.[[cite:g05-lloyd-1267]]",
        "Through all those years Dolbadarn kept the pass behind him. When Edward I invaded in 1277, Llywelyn kept Gwynedd west of the Conwy, Eryri and its castles with it. When the last war came in 1282, the mountains were the fortress of the Welsh.[[cite:g05-lloyd-1277,g05-lloyd-1282]]",
        "## Dafydd’s last stand",
        "On 11 December 1282 Llywelyn was betrayed and killed near Builth, far away on the Irfon. His brother Dafydd took up the title Prince of Wales and fought on from the mountains.[[cite:g05-dwb-llew2,g05-dwb-dafydd3]] In January 1283 Edward’s army came up the Conwy valley and took Dolwyddelan, and from March his headquarters were at Conwy, while his other army spread west from Bangor to Caernarfon and Harlech.[[cite:db-morris-1283,g05-cadw-dolwyddelan]]",
        "Dafydd held on. In the spring he broke out to Castell y Bere, and when Bere fell in April he came back into Eryri.[[cite:g81-morris-1283]] By May 1283 Dolbadarn was his stronghold. From here, a month before he was betrayed, he was still writing as Prince of Wales, and he issued deeds here as Prince of Wales and Lord of Snowdon, the old title of his grandfather.[[cite:g07-dwb-dafyddg,g77-her-dolbadarn]]",
        "Seven thousand men were sent into the mountains from Llanrwst and Betws, and through May and June three or four thousand were kept searching for him.[[cite:db-morris-1283]] In June he was taken and handed over by men of his own tongue.[[cite:g81-morris-1283]] He was put to death at Shrewsbury on 3 October 1283. The Dictionary of Welsh Biography says of him that he was a man of exceptional courage.[[cite:g05-dwb-dafydd3]]",
        "## Timber for Caernarfon",
        "Edward had no wish to keep the princes’ castle. In 1284 timber was taken from Dolbadarn to build his great new castle at Caernarfon, begun the year before, and the old castle was partly pulled down and left.[[cite:db-cadw-listed,db-morris-1283,g05-coflein-dolbadarn]] Cadw thinks the curtain wall and the outbuildings, now only low ruins, came later than the tower, and may have been added by the English. The tower itself, Llywelyn’s work, outlasted them all.[[cite:db-cadw-listed]]",
        "## In Glyndŵr’s time",
        "The castle had one more part to play in the story of Welsh freedom. Amgueddfa Cymru says that it played a part in the fight for Welsh independence in Owain Glyndŵr’s rising.[[cite:db-nmw-wilson]] A. G. Bradley, in his history of Glyndŵr, counted Dolbadarn among the castles still held for the king in 1401. He wrote that when Owain took Reginald Grey of Ruthin prisoner, he carried him into the mountains of Snowdon and kept him at Dolbadarn, until Grey paid a ransom of ten thousand marks.[[cite:b3h-brad-carnarvon,b3h-brad-grey2]]",
        "## The painters’ castle",
        "Four hundred years later Dolbadarn found a new life in art. Many painters came to set its tower against the lakes and the mountains, and two of the greatest were Richard Wilson and J. M. W. Turner.[[cite:g05-cadw-dolbadarn,db-cadw-listed]]",
        "Richard Wilson came from Montgomeryshire, and he is often called the father of British landscape painting.[[cite:g61-nmw-wilson]] His Dolbadarn Castle, painted about 1764 or 1765, puts the round tower in the centre of the picture, above Llyn Padarn, with Yr Wyddfa behind. Wilson had been to Italy in the 1750s, and he gave the Welsh scene the calm and grandeur of the Italian masters. Amgueddfa Cymru, which holds the picture in Cardiff, says that it helped to raise the standing of the Welsh landscape in the world of art. X-rays have shown that Wilson painted the castle over a portrait of a woman.[[cite:db-nmw-wilson]]",
        "Turner came in 1798 and again in 1799, and filled a whole sketchbook with Dolbadarn. He drew it from the lake, from below and from the pass, and made colour studies of it with Yr Wyddfa beyond.[[cite:db-tate-turner]] In 1800 he showed his painting Dolbadern Castle at the Royal Academy, the tower dark against the light, and printed beside it lines of verse that remembered Owain Goch.[[cite:db-ra-turner]]",
        "> Majestic solitude, behold the tower where hopeless Owen, long imprison’d, pin’d, and wrung his hands for liberty in vain. | Lines printed with Turner’s Dolbadern Castle, Royal Academy, 1800",
        "## Slate all around",
        "Look up from the castle today and the mountain across Llyn Peris is cut into great steps. This is Dinorwig, which in its time was the second largest slate quarry in the world. It was worked from 1787 to 1969, with more than thirty galleries rising one above another up the slope of Elidir.[[cite:g16-llechi-dinorwig,g13-mw-storyofslate]] By the 1870s it employed more than three thousand men, and in 1898 the slate trade of Wales reached its peak, with seventeen thousand men producing 485,000 tons of slate.[[cite:g13-mw-storyofslate]]",
        "In the 1840s a railway was laid along the shore of Llyn Padarn, just below the castle, the first slate-quarry railway to use steam engines, to carry the slate down to the sea.[[cite:g16-llechi-dinorwig]] The quarry’s workshops at Gilfach Ddu, across the lake, are now the National Slate Museum, and the whole landscape became part of a World Heritage Site in 2021.[[cite:g16-llechi-dinorwig,tx-slt-gov]] Deep inside the mountain, water runs down from Marchlyn Mawr to Llyn Peris to drive the Dinorwig power station.[[cite:g72-coflein-dinorwigpower]]",
        "In the eighteenth century Marged vch Ifan lived at Penllyn, at the foot of Llyn Padarn, and ferried copper ore down the lake in boats she built herself.[[cite:pv-marged-dwb]] In July 1958 the rowing races of the British Empire and Commonwealth Games, held in Wales that year, were rowed on the waters below the castle.[[cite:fin3-rowing1958]]",
        "## Visiting Dolbadarn",
        "The castle stands half a mile south-east of Llanberis, beside the A4086, and Cadw keeps it open all year, in daylight hours. There is a car park across the road, and from there a walk of ten to twenty-five minutes on farm tracks, steeper as you near the castle, brings you to the foot of the tower. A stair inside still climbs to the top.[[cite:db-cadw-visit]] Cadw now uses its Welsh name, Castell Dolbadarn, in English too.[[cite:g77-gov-cadwnames]]",
        "Below the castle lies Llanberis, at the foot of Yr Wyddfa, and the Llanberis Path, the longest and gentlest of the main paths to the summit, begins there.[[cite:fin3-dp-snowdonpaths]] Stand by the tower and look up the pass, and you are standing where the princes of Gwynedd stood, guarding the heart of their country.",
        "## More on Dolbadarn",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> battle-bryn-derwin.html | The battle of Bryn Derwin, 1255",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, the last stand",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, who built the tower",
    ],
    cy=[
        "Saif Castell Dolbadarn ar graig rhwng dau lyn wrth droed Bwlch Llanberis, a’r Wyddfa’n codi y tu ôl iddo. Fe’i codwyd gan Lywelyn Fawr, y mwyaf o dywysogion Gwynedd, i ddal y ffordd i galon Eryri. Mae ei dŵr crwn wedi sefyll ers bron i wyth can mlynedd. Gwelodd ŵyr y tywysog, Llywelyn ap Gruffudd, yn cadw’i frawd hŷn yma am ugain mlynedd, a gwelodd Ddafydd ap Gruffudd, tywysog olaf tŷ Aberffraw, yn ysgrifennu ei lythyrau yma fel Tywysog Cymru yn haf olaf rhyddid Cymru.[[cite:lp-dolbadarn-coflein,g23-cadw-dolbadarn,g83-lloyd-owaingoch,g07-dwb-dafyddg]]",
        "|| Adeiladydd | Llywelyn Fawr, Llywelyn ab Iorwerth[[cite:lp-dolbadarn-coflein,g05-cadw-dolbadarn]]",
        "|| Tŵr crwn | 1230au; tua 15 metr o uchder[[cite:lp-dolbadarn-coflein,db-cadw-visit]]",
        "|| Yn gwarchod | Y ffordd o Gaernarfon i flaenau dyffryn Conwy[[cite:db-cadw-visit]]",
        "|| Carcharor | Owain Goch, yn ôl traddodiad, 1255–1277[[cite:g05-coflein-dolbadarn,g83-lloyd-owaingoch]]",
        "|| Y safiad olaf | Dafydd ap Gruffudd, Tywysog Cymru, 1283[[cite:g07-dwb-dafyddg,g77-her-dolbadarn]]",
        "|| Gofal | Cadw; ar agor drwy’r flwyddyn[[cite:db-cadw-visit]]",
        "## Rhwng dau lyn",
        "Mae’r ffordd o lannau’r Fenai i ddyffrynnoedd uchel Eryri yn dringo heibio Llyn Padarn, tua dwy filltir o hyd, a Llyn Peris, tua milltir o hyd. Mae gwddf o dir rhyw ddau gan llath o led yn gwahanu’r ddau lyn, ac yno, ar ei graig, y saif Dolbadarn.[[cite:g23-lewis-llanberis,db-cadw-listed]] Pwy bynnag a ddaliai’r graig a ddaliai’r ffordd drwy’r bwlch i Ben-y-pas ac ymlaen i Ddyffryn Conwy, ac a gadwai olwg ar borfeydd gwartheg cyfoethog gwaelod y dyffryn.[[cite:lp-dolbadarn-coflein,db-cadw-visit]]",
        "Mae’r enwau’n hŷn na’r castell. Daw enw Llanberis o eglwys Sant Peris, y dywedir iddo fyw yma yn y chweched ganrif gyda’r meudwy Padarn, ac ystyr Dolbadarn yw dôl Padarn. Galwodd Samuel Lewis, yn 1849, y castell yn brif amddiffynfa’r rhan hon o Gymru yn ei ddydd.[[cite:g23-lewis-llanberis]] Cred rhai fod caer yma mor gynnar â’r chweched ganrif, a godwyd gan Faelgwn Gwynedd, er na chafwyd dim o’i holion.[[cite:g77-her-dolbadarn]]",
        "## Castell Llywelyn Fawr",
        "Codwyd y castell carreg gan Lywelyn ab Iorwerth, Llywelyn Fawr, a reolodd Wynedd o tua 1200 hyd 1240 ac a arweiniodd dywysogion Cymru am genhedlaeth. Roedd yn un o dri chastell a ddechreuodd i warchod y bylchau i Eryri, gyda Dolwyddelan yn nyffryn Lledr a Chastell y Bere islaw Cadair Idris.[[cite:lp-dolbadarn-coflein,ct-coflein-dolwyddelan]]",
        "O wanwyn 1230 galwai Llywelyn ei hun yn dywysog Aberffraw ac arglwydd Eryri. Dywedai’r teitl beth oedd diben Dolbadarn. Aberffraw ym Môn oedd hen lys brenhinol ei deulu, ac Eryri oedd y gaer fynyddig yng nghalon ei rym.[[cite:g04-lloyd-titles]]",
        "Roedd y castell cyntaf yn syml ac yn gadarn. Rhedai llenfur o slabiau llechfaen, wedi’u gosod heb forter, o amgylch pen y graig, gyda neuadd ac adeiladau eraill y tu mewn iddo. Yna, yn yr 1230au, ychwanegodd Llywelyn y tŵr crwn mawr, mewn arddull wahanol iawn i’r muriau o’i gwmpas.[[cite:lp-dolbadarn-coflein,db-cadw-visit]] Cred Cadw fod ei gynllun wedi’i ysbrydoli, yn ôl pob tebyg, gan y tyrau crwn yr oedd arglwyddi’r Mers deheuol yn eu codi yr un pryd. Roedd Llywelyn yn adnabod cestyll ei gystadleuwyr yn dda, a chododd gystal ag unrhyw un ohonynt.[[cite:db-cadw-visit]]",
        "## Y tŵr crwn",
        "Codwyd y tŵr o slabiau llechfaen, mewn cyrsiau tyn, rheolaidd, ac mae’n dal i sefyll tua phymtheg metr o uchder.[[cite:db-cadw-listed,db-cadw-visit]] Roedd tri llawr iddo ar un adeg. Roedd ei ddrws ar y llawr cyntaf, a gyrhaeddid gan risiau pren, ac fe’i gwarchodid, peth prin mewn castell Cymreig, gan borthcwlis.[[cite:lp-dolbadarn-coflein,g77-her-dolbadarn]]",
        "Wrth ymyl y drws mae tŵr geudy bychan, tŷ bach y castell, yn dal i lynu wrth y mur, ac mae rhes o ffenestri cul yn dringo’r ochr arall, yn goleuo’r grisiau y tu mewn. Mae’r grisiau’n troelli i fyny yn nhrwch y mur i’r brif siambr, a hanner ffordd i fyny maent yn troi’r ffordd arall.[[cite:db-cadw-listed,lp-dolbadarn-coflein]] Y tu mewn, yn agored i’r awyr bellach, mae olion dau le tân mawr a’r tyllau lle gorffwysai trawstiau mawr y lloriau.[[cite:db-cadw-listed]] Mae Cadw yn rhestru’r tŵr yn Radd I fel castell Cymreig o’r drydedd ganrif ar ddeg sydd wedi’i gadw’n dda.[[cite:db-cadw-listed]]",
        "## Etifeddion Llywelyn Fawr",
        "Bu farw Llywelyn Fawr ym mis Ebrill 1240 a’i gladdu yn Aberconwy. Daliodd ei fab Dafydd ap Llywelyn Wynedd yn erbyn Harri III yn ddewr iawn, nes iddo yntau farw yn Aber ym mis Mawrth 1246, heb fab i’w ddilyn.[[cite:g05-brut,b3g-brut-1244]] Galwodd y croniclydd ef yn darian Cymru.[[cite:g04-lloyd-titles]]",
        "Aeth Gwynedd wedyn i feibion mab hynaf Llywelyn Fawr, Gruffudd, a fu farw yn 1244 wrth geisio dianc o Dŵr Llundain. Roedd pedwar ohonynt: Owain Goch, yr hynaf; Llywelyn; Dafydd; a Rhodri.[[cite:pm-gllew-dwb,b3g-brut-1244]] Rheolodd Owain a Llywelyn gyda’i gilydd, a thrwy gyngor gwŷr da rhanasant y wlad rhyngddynt yn ddau hanner. Yn 1247 gadawodd Cytundeb Woodstock iddynt y tir i’r gorllewin o Gonwy yn unig.[[cite:b3g-brut-1255,g07-dwb-llywg]]",
        "## Bryn Derwin",
        "Am wyth mlynedd rhannodd y brodyr y deyrnas lai honno. Yna, yn haf 1255, trodd y gynnen drosti’n rhyfel. Daeth Owain Goch a’r Dafydd ifanc â byddin yn erbyn Llywelyn, ac arhosodd yntau amdanynt ym Mryn Derwin, yn y bwlch rhwng Arfon ac Eifionydd.[[cite:b3g-lloyd-1255,g07-dwb-llywg]]",
        "> Ac yna yd aruolles Llywelyn ae wyr yn diofyn ym Bryn Derwin drwy ymdiret y Duw creulawn dyuotyat y vrodyr a diruawr lu gantunt, a chyn penn vn awr y delit Owein Goch, ac y foes Dauyd. | Brut y Tywysogion, y flwyddyn 1255",
        "Cymerodd Llywelyn diroedd y ddau frawd heb wrthwynebiad, ac o’r awr honno ef oedd meistr Gwynedd i’r gorllewin o Gonwy. Rhyddhawyd Dafydd y flwyddyn wedyn a chael lle uchel yn llys ei frawd. Cadwyd Owain yn garcharor.[[cite:b3g-brut-1255,g05-dwb-dafydd3]] Mae gan y frwydr ei thudalen ei hun ar y wefan hon.",
        "## Y carcharor yn y tŵr",
        "Cadwyd Owain Goch am fwy nag ugain mlynedd. Y traddodiad, a gofnodwyd gan John Leland yn yr unfed ganrif ar bymtheg, yw iddo dreulio’r blynyddoedd hynny yn Nolbadarn, a chred y Comisiwn Brenhinol mai’r tŵr crwn oedd ei garchar, yn ôl pob tebyg, o 1255 hyd 1277.[[cite:g83-lloyd-owaingoch,g05-coflein-dolbadarn]]",
        "Roedd y beirdd yn hoff iawn o Owain. Lluniodd Hywel Foel ap Griffri ddwy gerdd iddo, ac maent ymhlith tristaf yr oes. Roedd yn ddigon hy i ddweud wrth Lywelyn y dylai brawd faddau i frawd, gan fod y ddau’n gobeithio am drugaredd Duw, ac mai Duw yn unig a gâi ddwyn etifeddiaeth gyfiawn dyn oddi arno.[[cite:g83-lloyd-owaingoch]] Canodd pe bai Owain yn rhydd, fel Rhun ap Beli gynt, na adawai i’r Saeson losgi ffiniau Cymru.[[cite:g83-wcd-hywelfoel]]",
        "Roedd gan Lywelyn ei resymau. Roedd Gwynedd wedi’i rhannu unwaith eisoes, a’i fwriad oedd ei gwneud yn gyfan ac arwain Cymru gyfan. Rhyddhawyd Owain o’r diwedd wedi rhyfel 1277, a rhoddodd Llywelyn, o’i lwyr fodd, gantref Llŷn iddo.[[cite:b3g-brut-1255,g05-dwb-owaingoch]] Credir iddo farw cyn 1282.[[cite:g05-dwb-owaingoch]]",
        "-> text-owain-goch.html | Awdlau Hywel Foel i Owain Goch",
        "## Y tywysog a ddaliai’r bwlch",
        "Yn y blynyddoedd y bu Owain yn y tŵr, gwnaeth ei frawd fwy nag unrhyw dywysog o’i flaen. Yn 1256 croesodd Gonwy a rhyddhau’r Pedwar Cantref, ac yn 1258 talodd arglwyddi Cymru wrogaeth iddo fel Tywysog Cymru.[[cite:b3g-lloyd-1256,g04-lloyd-titles]] Drwy Gytundeb Trefaldwyn yn 1267 cydnabu brenin Lloegr ei hun Lywelyn a’i etifeddion yn Dywysogion Cymru.[[cite:g05-lloyd-1267]]",
        "Drwy’r holl flynyddoedd hynny cadwodd Dolbadarn y bwlch y tu ôl iddo. Pan ymosododd Edward I yn 1277, cadwodd Llywelyn Wynedd i’r gorllewin o Gonwy, ac Eryri a’i chestyll gyda hi. Pan ddaeth y rhyfel olaf yn 1282, y mynyddoedd oedd caer y Cymry.[[cite:g05-lloyd-1277,g05-lloyd-1282]]",
        "## Safiad olaf Dafydd",
        "Ar 11 Rhagfyr 1282 bradychwyd a lladdwyd Llywelyn ger Llanfair-ym-Muallt, ymhell i ffwrdd ar lan Irfon. Cymerodd ei frawd Dafydd y teitl Tywysog Cymru ac ymladd ymlaen o’r mynyddoedd.[[cite:g05-dwb-llew2,g05-dwb-dafydd3]] Ym mis Ionawr 1283 daeth byddin Edward i fyny dyffryn Conwy a chipio Dolwyddelan, ac o fis Mawrth roedd ei bencadlys yng Nghonwy, tra lledai ei fyddin arall i’r gorllewin o Fangor i Gaernarfon a Harlech.[[cite:db-morris-1283,g05-cadw-dolwyddelan]]",
        "Daliodd Dafydd ati. Yn y gwanwyn torrodd allan i Gastell y Bere, a phan syrthiodd y Bere ym mis Ebrill daeth yn ôl i Eryri.[[cite:g81-morris-1283]] Erbyn Mai 1283 Dolbadarn oedd ei gadarnle. Oddi yma, fis cyn ei fradychu, roedd yn dal i ysgrifennu fel Tywysog Cymru, a rhoddodd weithredoedd yma fel Tywysog Cymru ac Arglwydd Eryri, hen deitl ei daid.[[cite:g07-dwb-dafyddg,g77-her-dolbadarn]]",
        "Anfonwyd saith mil o wŷr i’r mynyddoedd o Lanrwst a Betws, a thrwy Fai a Mehefin cadwyd tair neu bedair mil yn chwilio amdano.[[cite:db-morris-1283]] Ym mis Mehefin daliwyd ef a’i drosglwyddo gan wŷr o’i iaith ei hun.[[cite:g81-morris-1283]] Fe’i rhoddwyd i farwolaeth yn Amwythig ar 3 Hydref 1283. Dywed y Bywgraffiadur amdano ei fod yn ŵr o ddewrder eithriadol.[[cite:g05-dwb-dafydd3]]",
        "## Coed i Gaernarfon",
        "Nid oedd Edward am gadw castell y tywysogion. Yn 1284 cymerwyd coed o Ddolbadarn i godi ei gastell mawr newydd yng Nghaernarfon, a ddechreuwyd y flwyddyn cynt, a thynnwyd yr hen gastell i lawr yn rhannol a’i adael.[[cite:db-cadw-listed,db-morris-1283,g05-coflein-dolbadarn]] Cred Cadw i’r llenfur a’r tai allan, adfeilion isel yn unig bellach, ddod yn ddiweddarach na’r tŵr, ac efallai i’r Saeson eu hychwanegu. Goroesodd y tŵr ei hun, gwaith Llywelyn, y cyfan ohonynt.[[cite:db-cadw-listed]]",
        "## Yn oes Glyndŵr",
        "Roedd gan y castell un rhan arall i’w chwarae yn hanes rhyddid Cymru. Dywed Amgueddfa Cymru iddo chwarae rhan yn y frwydr dros annibyniaeth Cymru yng ngwrthryfel Owain Glyndŵr.[[cite:db-nmw-wilson]] Yn ei hanes am Glyndŵr, rhestrodd A. G. Bradley Ddolbadarn ymhlith y cestyll a ddelid o hyd dros y brenin yn 1401. Ysgrifennodd, pan ddaliodd Owain Reginald Grey o Ruthun, iddo’i gludo i fynyddoedd Eryri a’i gadw yn Nolbadarn, nes i Grey dalu pridwerth o ddeng mil o farciau.[[cite:b3h-brad-carnarvon,b3h-brad-grey2]]",
        "## Castell yr arlunwyr",
        "Bedwar can mlynedd yn ddiweddarach cafodd Dolbadarn fywyd newydd mewn celf. Daeth llawer o arlunwyr i osod ei dŵr yn erbyn y llynnoedd a’r mynyddoedd, a dau o’r mwyaf oedd Richard Wilson a J. M. W. Turner.[[cite:g05-cadw-dolbadarn,db-cadw-listed]]",
        "O Sir Drefaldwyn y daeth Richard Wilson, ac fe’i gelwir yn aml yn dad peintio tirluniau Prydain.[[cite:g61-nmw-wilson]] Mae ei Dolbadarn Castle, a beintiwyd tua 1764 neu 1765, yn gosod y tŵr crwn yng nghanol y llun, uwchben Llyn Padarn, gyda’r Wyddfa y tu ôl. Bu Wilson yn yr Eidal yn y 1750au, a rhoddodd i’r olygfa Gymreig dawelwch a mawredd meistri’r Eidal. Dywed Amgueddfa Cymru, sy’n cadw’r llun yng Nghaerdydd, iddo helpu i godi statws tirwedd Cymru ym myd celf. Dengys pelydrau X i Wilson beintio’r castell dros bortread o wraig.[[cite:db-nmw-wilson]]",
        "Daeth Turner yn 1798 ac eto yn 1799, a llenwi llyfr brasluniau cyfan â Dolbadarn. Fe’i lluniodd o’r llyn, oddi tano ac o’r bwlch, a gwneud astudiaethau lliw ohono gyda’r Wyddfa y tu hwnt.[[cite:db-tate-turner]] Yn 1800 dangosodd ei lun Dolbadern Castle yn yr Academi Frenhinol, y tŵr yn dywyll yn erbyn y golau, ac argraffu wrth ei ochr linellau o farddoniaeth a gofiai Owain Goch.[[cite:db-ra-turner]]",
        "> Majestic solitude, behold the tower where hopeless Owen, long imprison’d, pin’d, and wrung his hands for liberty in vain. | Llinellau a argraffwyd gyda Dolbadern Castle Turner, yr Academi Frenhinol, 1800",
        "## Llechi o bob tu",
        "Edrychwch i fyny o’r castell heddiw ac mae’r mynydd dros Lyn Peris wedi’i dorri’n risiau mawr. Dyma Ddinorwig, a fu yn ei dydd yn ail chwarel lechi fwyaf y byd. Fe’i gweithiwyd o 1787 hyd 1969, gyda mwy na deg ar hugain o bonciau’n codi un uwchben y llall i fyny llethr Elidir.[[cite:g16-llechi-dinorwig,g13-mw-storyofslate]] Erbyn yr 1870au cyflogai fwy na thair mil o ddynion, ac yn 1898 cyrhaeddodd masnach lechi Cymru ei hanterth, gyda dwy fil ar bymtheg o ddynion yn cynhyrchu 485,000 tunnell o lechi.[[cite:g13-mw-storyofslate]]",
        "Yn yr 1840au gosodwyd rheilffordd ar hyd glan Llyn Padarn, ychydig islaw’r castell, y rheilffordd chwarel lechi gyntaf i ddefnyddio injans stêm, i gludo’r llechi i lawr at y môr.[[cite:g16-llechi-dinorwig]] Gweithdai’r chwarel yng Ngilfach Ddu, dros y llyn, yw’r Amgueddfa Lechi Genedlaethol bellach, a daeth y dirwedd gyfan yn rhan o Safle Treftadaeth y Byd yn 2021.[[cite:g16-llechi-dinorwig,tx-slt-gov]] Yn ddwfn y tu mewn i’r mynydd, mae dŵr yn rhedeg i lawr o Farchlyn Mawr i Lyn Peris i yrru gorsaf bŵer Dinorwig.[[cite:g72-coflein-dinorwigpower]]",
        "Yn y ddeunawfed ganrif roedd Marged vch Ifan yn byw ym Mhenllyn, wrth droed Llyn Padarn, yn cludo mwyn copr ar hyd y llyn mewn cychod a wnaeth ei hun.[[cite:pv-marged-dwb]] Ym mis Gorffennaf 1958 rhwyfwyd rasys Gemau’r Ymerodraeth Brydeinig a’r Gymanwlad, a gynhaliwyd yng Nghymru y flwyddyn honno, ar y dyfroedd islaw’r castell.[[cite:fin3-rowing1958]]",
        "## Ymweld â Dolbadarn",
        "Saif y castell hanner milltir i’r de-ddwyrain o Lanberis, wrth ymyl yr A4086, ac mae Cadw yn ei gadw ar agor drwy’r flwyddyn, yn ystod oriau golau dydd. Mae maes parcio dros y ffordd, ac oddi yno mae taith gerdded o ddeg i bum munud ar hugain ar hyd traciau fferm, yn fwy serth wrth nesáu at y castell, yn dod â chi at droed y tŵr. Mae grisiau y tu mewn yn dal i ddringo i’r copa.[[cite:db-cadw-visit]] Mae Cadw bellach yn defnyddio’i enw Cymraeg, Castell Dolbadarn, yn Saesneg hefyd.[[cite:g77-gov-cadwnames]]",
        "Islaw’r castell mae Llanberis, wrth droed yr Wyddfa, ac yno mae Llwybr Llanberis, yr hiraf a’r esmwythaf o’r prif lwybrau i’r copa, yn cychwyn.[[cite:fin3-dp-snowdonpaths]] Sefwch wrth y tŵr ac edrych i fyny’r bwlch, ac rydych yn sefyll lle safai tywysogion Gwynedd, yn gwarchod calon eu gwlad.",
        "## Rhagor am Ddolbadarn",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> battle-bryn-derwin.html | Brwydr Bryn Derwin, 1255",
        "-> person-dafydd-ap-gruffudd.html | Dafydd ap Gruffudd, y safiad olaf",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, a gododd y tŵr",
    ],
)
