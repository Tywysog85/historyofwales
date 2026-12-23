"""The old Welsh texts (src/welshtexts.py), part nineteen: the poems of Dafydd Benfras in full, with Einion ap Gwgon's song
to Llywelyn ab Iorwerth and an awdl on taking the cross of Christ.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. This part gives the twelve poems of Dafydd Benfras in the Myvyrian: his praise and
elegies for Llywelyn ab Iorwerth and his sons Gruffudd and Dafydd, his songs to the young Llywelyn ap Gruffudd, the
elegy for Gruffudd ab Ednyfed and his englynion on death; then the poems printed straight after them. The Myvyrian
splits the 'Cynnydd Llywelyn' at a page turn with a stray heading; the verses run on, so it is printed whole here.
Same shape and shared sources as src/welshtexts_r.py. Welsh in src/welshtexts_s_text.py.
"""
from person_long_common import src
from poembox import full
from refs import B
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_s_text import FULL

CITES = {
    "gs-dwb-benfras": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Dafydd Benfras",
                          "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life and work of Dafydd Benfras.",
                          "Bywyd a gwaith Dafydd Benfras.", "https://biography.wales/article/s-DAFY-BEN-1230"),
    "gs-dwb-dafydd": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Dafydd ap Llywelyn",
                         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Dafydd ap Llywelyn, prince of Gwynedd 1240–1246.",
                         "Bywyd Dafydd ap Llywelyn, tywysog Gwynedd 1240–1246.", "https://biography.wales/article/s-DAFY-APL-1246"),
    "gs-dwb-llyw": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Llywelyn ap Gruffudd",
                       "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Llywelyn ap Gruffudd, the last prince.",
                       "Bywyd Llywelyn ap Gruffudd, y tywysog olaf.", "https://biography.wales/article/s-LLYW-APG-1200"),
    "gs-dwb-ednyfed": src("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Ednyfed Fychan",
                          "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "The life of Ednyfed Fychan and his family.",
                          "Bywyd Ednyfed Fychan a’i deulu.", "https://biography.wales/article/s-EDNY-FYC-1246"),
}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_LLEN = ("Llywelyn ab Iorwerth, Llywelyn the Great, was born in 1173, a grandson of Owain Gwynedd. He won Gwynedd in the 1190s, "
         "and by 1216 he was lord of almost all Wales. He married Joan, daughter of King John, held his court at Aberffraw, Garth Celyn "
         "and Trefriw, and died in 1240 at the abbey of Aberconwy.")
_LLCY = ("Ganwyd Llywelyn ab Iorwerth, Llywelyn Fawr, yn 1173, yn ŵyr i Owain Gwynedd. Enillodd Wynedd yn y 1190au, ac erbyn 1216 "
         "roedd yn arglwydd ar bron y cyfan o Gymru. Priododd Siwan, merch y Brenin John, cadwodd ei lys yn Aberffraw, Garth Celyn a "
         "Threfriw, a bu farw yn 1240 yn abaty Aberconwy.")
_LAG_EN = ("Llywelyn ap Gruffudd was the son of Gruffudd ap Llywelyn and a grandson of Llywelyn the Great. From 1255 he ruled all "
           "Gwynedd, in 1256 he won back the Perfeddwlad between the Conwy and the Dee, and by 1258 the princes of Wales took him as "
           "their lord. The treaty of Montgomery in 1267 named him Prince of Wales. He was betrayed and killed near Cilmeri, by Builth, on 11 December 1282.")
_LAG_CY = ("Roedd Llywelyn ap Gruffudd yn fab i Ruffudd ap Llywelyn ac yn ŵyr i Lywelyn Fawr. O 1255 rheolai Wynedd gyfan, yn 1256 "
           "enillodd y Berfeddwlad rhwng Conwy a Dyfrdwy yn ôl, ac erbyn 1258 roedd tywysogion Cymru’n ei dderbyn yn arglwydd. "
           "Galwodd cytundeb Trefaldwyn yn 1267 ef yn Dywysog Cymru. Fe’i bradychwyd a’i ladd ger Cilmeri, wrth Lanfair-ym-Muallt, ar 11 Rhagfyr 1282.")

_WHO = {
    "llywelyn": _w(_LLEN + " Dafydd Benfras was one of the poets of his last twenty years." + _L + "[[cite:gr-dwb-llywelyn]]",
                   _LLCY + " Roedd Dafydd Benfras yn un o feirdd ugain mlynedd olaf ei oes." + _L + "[[cite:gr-dwb-llywelyn]]"),
    "godll": _w("The first half of this awdl is for God, and the second for Llywelyn ab Iorwerth, whom the poet calls the second-best man "
                "after the One above. " + _LLEN + _L + "[[cite:gr-dwb-llywelyn]]",
                "Mae hanner cyntaf yr awdl hon i Dduw, a’r ail hanner i Lywelyn ab Iorwerth, y mae’r bardd yn ei alw’n ail ŵr gorau ar ôl yr "
                "Un uchod. " + _LLCY + _L + "[[cite:gr-dwb-llywelyn]]"),
    "einion": _w(_LLEN + " In December 1215 he led the princes of Wales south, and in a few weeks they took Carmarthen, Kidwelly, "
                 "Llansteffan, Cardigan and Cilgerran. This poem rings with that war." + _L + "[[cite:gr-dwb-llywelyn]]",
                 _LLCY + " Ym mis Rhagfyr 1215 arweiniodd dywysogion Cymru tua’r de, ac mewn ychydig wythnosau enillwyd Caerfyrddin, Cydweli, "
                 "Llansteffan, Aberteifi a Chilgerran. Mae’r gerdd hon yn atseinio’r rhyfel hwnnw." + _L + "[[cite:gr-dwb-llywelyn]]"),
    "gllywelyn": _w("Gruffudd ap Llywelyn was the eldest son of Llywelyn ab Iorwerth and the father of Llywelyn ap Gruffudd, the last prince. "
                    "In 1211 he was given to King John as a hostage, and he was set free in 1215. From 1241 he was held in the Tower of London, "
                    "and he died there on 1 March 1244, falling as he tried to escape on a rope of sheets." + _L,
                    "Gruffudd ap Llywelyn oedd mab hynaf Llywelyn ab Iorwerth a thad Llywelyn ap Gruffudd, y tywysog olaf. Yn 1211 fe’i rhoddwyd "
                    "i’r Brenin John yn wystl, ac fe’i rhyddhawyd yn 1215. O 1241 fe’i cadwyd yn Nhŵr Llundain, a bu farw yno ar 1 Mawrth 1244, "
                    "wrth syrthio wrth geisio dianc ar raff o gynfasau." + _L),
    "dafydd": _w("Dafydd ap Llywelyn was the son of Llywelyn ab Iorwerth and Joan, daughter of King John, so he was the grandson of a king "
                 "of England as well as the son of the ruler of Wales. He followed his father in 1240. In 1245 he led the princes of Wales "
                 "against Henry III, who brought a great army to Degannwy while ships from Ireland raided Môn. He died early in 1246, and "
                 "was buried beside his father at Aberconwy." + _L + "[[cite:gs-dwb-dafydd]]",
                 "Roedd Dafydd ap Llywelyn yn fab i Lywelyn ab Iorwerth a Siwan, merch y Brenin John, felly roedd yn ŵyr i frenin Lloegr "
                 "yn ogystal ag yn fab i reolwr Cymru. Dilynodd ei dad yn 1240. Yn 1245 arweiniodd dywysogion Cymru yn erbyn Harri III, a "
                 "ddaeth â byddin fawr i Ddegannwy tra oedd llongau o Iwerddon yn anrheithio Môn. Bu farw yn gynnar yn 1246, a’i gladdu "
                 "wrth ochr ei dad yn Aberconwy." + _L + "[[cite:gs-dwb-dafydd]]"),
    "tri": _w("This elegy is for three princes together: Llywelyn ab Iorwerth, who died in 1240, and his sons Gruffudd, who died in 1244, "
              "and Dafydd, who died in 1246. In 1248, the chronicle of the princes records, the abbots of Strata Florida and Aberconwy "
              "brought Gruffudd’s body home from London to be buried at Aberconwy, where his father and brother lay. The year before, "
              "by the treaty of Woodstock, Henry III had taken the lands of Gwynedd east of the Conwy." + _L,
              "Mae’r farwnad hon i dri thywysog ynghyd: Llywelyn ab Iorwerth, a fu farw yn 1240, a’i feibion Gruffudd, a fu farw yn 1244, "
              "a Dafydd, a fu farw yn 1246. Yn 1248, yn ôl Brut y Tywysogion, daeth abadau Ystrad Fflur ac Aberconwy â chorff Gruffudd adref "
              "o Lundain i’w gladdu yn Aberconwy, lle gorweddai ei dad a’i frawd. Y flwyddyn cynt, drwy gytundeb Woodstock, roedd Harri III "
              "wedi cymryd tiroedd Gwynedd i’r dwyrain o Gonwy." + _L),
    "lag": _w(_LAG_EN + _L + "[[cite:gs-dwb-llyw]]", _LAG_CY + _L + "[[cite:gs-dwb-llyw]]"),
    "wales": _w("This short poem speaks for the poet himself, a Welshman with no English, and for his own country, which it calls the "
                "land of Dafydd, where Welsh is spoken freely. From 1240 to 1246 the prince of Gwynedd was Dafydd ap Llywelyn, son of "
                "Llywelyn the Great." + _C + "[[cite:gs-dwb-benfras]]",
                "Mae’r gerdd fer hon yn siarad dros y bardd ei hun, Cymro heb Saesneg, a thros ei wlad ei hun, y mae’n ei galw’n wlad "
                "Dafydd, lle siaredir Cymraeg yn rhydd. O 1240 hyd 1246 tywysog Gwynedd oedd Dafydd ap Llywelyn, mab Llywelyn Fawr."
                + _C + "[[cite:gs-dwb-benfras]]"),
    "death": _w("These englynion are for everyone who hears them: a reminder that every man, great or small, comes in the end to the earth."
                + _C,
                "Mae’r englynion hyn i bawb a’u clywo: atgof y daw pob dyn, mawr neu fach, i’r ddaear yn y diwedd." + _C),
    "gedn": _w("Gruffudd ab Ednyfed was a son of Ednyfed Fychan, the steward of Llywelyn ab Iorwerth and of his son Dafydd, the first man "
               "of the court after the prince. Ednyfed’s family held lands in Rhos and in Môn, and his line led in time to the Tudors. "
               "The poem calls Gruffudd ‘y gwr o Ros’, the man of Rhos, and says he was laid to rest in the churchyard of Bangor."
               + _C + "[[cite:gs-dwb-ednyfed]]",
               "Roedd Gruffudd ab Ednyfed yn fab i Ednyfed Fychan, distain Llywelyn ab Iorwerth a’i fab Dafydd, gŵr cyntaf y llys ar ôl "
               "y tywysog. Daliai teulu Ednyfed diroedd yn Rhos ac ym Môn, ac arweiniodd ei linach maes o law at y Tuduriaid. Mae’r gerdd "
               "yn galw Gruffudd yn ‘y gwr o Ros’, ac yn dweud iddo gael ei gladdu ym mynwent Bangor." + _C + "[[cite:gs-dwb-ednyfed]]"),
    "god": _w("This poem is for God, and for any man ready to leave the world: it is about taking up ‘crefyd’, the religious life, under "
              "the cross of Christ, before death comes. Many lords of the age ended their days in the habit of a monk." + _C,
              "Mae’r gerdd hon i Dduw, ac i unrhyw ddyn sy’n barod i adael y byd: mae’n sôn am gymryd ‘crefyd’, bywyd crefydd, dan groes "
              "Crist, cyn i angau ddod. Gorffennodd llawer o arglwyddi’r oes eu dyddiau yn abid mynach." + _C),
}

_BENFRAS = ("Dafydd Benfras",
            "Dafydd Benfras sang from about 1220 until about 1260. He was a poet of Llywelyn ab Iorwerth, of his sons Gruffudd and Dafydd, "
            "and of his grandson Llywelyn ap Gruffudd, and he made the elegies for Llywelyn in 1240, for Gruffudd in 1244 and for Dafydd "
            "in 1246. In his song of Llywelyn ap Gruffudd’s raids he names himself the prince’s pencerdd, his chief poet. His poems stand "
            "with Cynddelw’s among the finest of the age of the princes.[[cite:gs-dwb-benfras]]",
            "Canai Dafydd Benfras o tua 1220 hyd tua 1260. Roedd yn fardd i Lywelyn ab Iorwerth, i’w feibion Gruffudd a Dafydd, ac i’w ŵyr "
            "Llywelyn ap Gruffudd, a lluniodd y marwnadau i Lywelyn yn 1240, i Ruffudd yn 1244 ac i Ddafydd yn 1246. Yn ei gân i "
            "gyrchoedd Llywelyn ap Gruffudd mae’n ei enwi ei hun yn bencerdd y tywysog. Saif ei gerddi gyda rhai Cynddelw ymhlith "
            "goreuon oes y tywysogion.[[cite:gs-dwb-benfras]]")
_EINION = ("Einion ap Gwgon",
           "Einion ap Gwgon is known by this one long awdl to Llywelyn ab Iorwerth, copied among the poems of the princes and printed in "
           "the Myvyrian after the poems of Dafydd Benfras. The poem shows a poet who knew Llywelyn’s war in the south at first hand, and "
           "who could pile up the old names of generous men, Nudd, Rhydderch, Mordaf and Rhun, to praise his lord." + _C,
           "Mae Einion ap Gwgon yn adnabyddus am yr un awdl hir hon i Lywelyn ab Iorwerth, a gopïwyd ymhlith cerddi’r tywysogion ac a "
           "argraffwyd yn y Myvyrian ar ôl cerddi Dafydd Benfras. Mae’r gerdd yn dangos bardd a adwaenai ryfel Llywelyn yn y de o lygad "
           "y ffynnon, ac a allai bentyrru hen enwau gwŷr hael, Nudd, Rhydderch, Mordaf a Rhun, i foli ei arglwydd." + _C)
_ANON = ("A poet of the princes, not named",
         "The heading in the old book is only ‘AWDYL’, an awdl, and gives no poet’s name. In the Myvyrian it follows the song of Einion "
         "ap Gwgon, among the poems of the princes, and it is printed in the old spelling of the early copies." + _C,
         "Dim ond ‘AWDYL’ yw’r pennawd yn yr hen lyfr, heb enw bardd. Yn y Myvyrian mae’n dilyn cân Einion ap Gwgon, ymhlith cerddi’r "
         "tywysogion, ac fe’i hargreffir yn hen orgraff y copïau cynnar." + _C)
_POETS = {"b": _BENFRAS, "e": _EINION, "a": _ANON}
_PCY = {"b": "Dafydd Benfras", "e": "Einion ap Gwgon", "a": "Bardd i’r tywysogion, heb ei enwi"}

_D = {"ll": ("Made between 1220 and 1240", "Fe’i lluniwyd rhwng 1220 a 1240"), "40": ("Made in 1240", "Fe’i lluniwyd yn 1240"),
      "44": ("Made in 1244", "Fe’i lluniwyd yn 1244"), "46": ("Made in 1246", "Fe’i lluniwyd yn 1246"),
      "48": ("Made about 1248", "Fe’i lluniwyd tua 1248"), "lag": ("Made between 1246 and 1260", "Fe’i lluniwyd rhwng 1246 a 1260"),
      "rai": ("Made between 1256 and 1260", "Fe’i lluniwyd rhwng 1256 a 1260"), "any": ("Made between 1220 and 1260", "Fe’i lluniwyd rhwng 1220 a 1260"),
      "mid": ("Made in the middle of the 1200s", "Fe’i lluniwyd yng nghanol y 1200au"), "16": ("Made about 1216", "Fe’i lluniwyd tua 1216"),
      "13c": ("Made in the 1200s", "Fe’i lluniwyd yn y 1200au")}

_LL = "Llywelyn ab Iorwerth"
_LAG = "Llywelyn ap Gruffudd"
# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "benfras-gwr-a-wnaeth": ("Dafydd Benfras’s awdl to Llywelyn ab Iorwerth: as Aneirin sang", "Awdl Dafydd Benfras i Lywelyn ab Iorwerth", "ll", _LL, _LL, "llywelyn", "b",
        "The poet asks God for the muse of Myrddin, to praise Llywelyn as Aneirin once sang the Gododdin.",
        "Mae’r bardd yn gofyn i Dduw am awen Myrddin, i foli Llywelyn fel y canodd Aneirin y Gododdin gynt.",
        "‘Gwr a wnaeth llewych o’r gorllewin’, the One who made light in the west, the sun and the cold moon: the poem opens with God, and asks him for the full muse of Myrddin, ‘I ganu moliant mal Aneirin gynt / Dydd y cant Ododin’, to sing praise as Aneirin did long ago, on the day he sang the Gododdin. The praise is for the people of Gwynedd and their lord, and since God made the first man, the poet says, he has made no one so strong in battle.",
        "‘Gwr a wnaeth llewych o’r gorllewin, haul a lloer addoer’: mae’r gerdd yn agor â Duw, ac yn gofyn iddo am ‘gyflawn awen awydd fyrddin’, ‘I ganu moliant mal Aneirin gynt / Dydd y cant Ododin’. Mae’r mawl i ‘wyndyd werin’ a’u harglwydd, ac ‘Er pan oreu Duw dyn gyssefin / Ni wnaeth ei gystal traws arial trin’.",
        "Then a run of lines beginning ‘Oedd’, there was, paints Llywelyn’s war when he tested himself against the king of England: swords clashing edge to edge, a wound in every arm, terror among the English of the border dyke at Knockin. His rule runs ‘hyd borth ysgewin’, as far as Porth Ysgewin in Gwent, the old end-point of Wales, and not even Constantine was his equal. Not even Taliesin, ‘Ni allai Daliessin’, could tell all his deeds. It ends with the One who turned water into wine, and the protection of the saints.",
        "Yna mae rhes o linellau yn dechrau ag ‘Oedd’ yn darlunio rhyfel Llywelyn ‘Pan fu’n ymbrofi a brenhin Lloegr’: ‘clywed cleddyfau finfin’, ‘clwyf ym mhob elin’, ‘braw saw saeson clawdd y Cnwckin’. Mae ei lywodraeth yn ymestyn ‘hyd borth ysgewin’ yng Ngwent, hen ffin eithaf Cymru, ac ‘Ny ryfu gystal Gwstennin ac ef’. ‘Ni allai Daliessin’ adrodd ei gampau i gyd. Mae’n gorffen â’r ‘Gwr a wnaeth or dwfr y gwin’, a ‘nawdd saint’.",
        ["llywelyn-fawr"], "g:person-llywelyn-fawr"),
    "benfras-hanbych-well": ("Dafydd Benfras to Llywelyn: ‘take what you will’", "Dafydd Benfras i Lywelyn: ‘Hanbych well o Dduw’", "ll", _LL, _LL, "llywelyn", "b",
        "A bold greeting to Llywelyn, king of the Welsh, with a plea for ten acres of land and a promise that what the poet foretells will come true.",
        "Cyfarchiad beiddgar i Lywelyn, brenin y Cymry, gydag ymbil am ddeg erw o dir ac addewid y daw’r hyn a ddarogana’r bardd yn wir.",
        "‘Hanbych well o Dduw’, hail from God: the poem greets Llywelyn as ‘Llyw Prydain’, ruler of Britain, whom a poet wakes with song. A long run of lines begins ‘Dy’, your: your greatness, your gifts, your mead, your thought, your pride, ‘Dy fryd wrth dy fryd frenhin Cymry’, your will as you will it, king of the Welsh.",
        "‘Hanbych well o Dduw eddewy’: mae’r gerdd yn cyfarch Llywelyn yn ‘Llyw Prydain’, y mae ‘prydydd ath ddeffry’. Mae rhes hir o linellau yn dechrau ag ‘Dy’: ‘Dy faint’, ‘Dy fudd’, ‘Dy fedd’, ‘Dy feddwl’, ‘Dy fod falch’, a ‘Dy fryd wrth dy fryd frenhin Cymry’.",
        "Then the poet speaks of his reward: ‘Nid mwy no deg erw’, no more than ten acres of land. He urges his lord, ‘Cymer a fynnych Cymry bendefig’, take what you will, prince of the Welsh, and begs him, ‘Na dilyssa fi’, do not cast me off. The end turns to prophecy: Llywelyn will take every gift that was foretold, ‘A ddarogenais a gynnyddy’, what I foretold you will bring to pass, and the last line calls him ‘daroganawr’, the man of the prophecies.",
        "Yna mae’r bardd yn sôn am ei wobr: ‘Nid mwy no deg erw os a ddygy’. Mae’n annog ei arglwydd, ‘Cymer a fynnych Cymry bendefig’, ac yn erfyn arno, ‘Na dilyssa fi’. Mae’r diwedd yn troi at ddarogan: ‘O bob darogan dawn a geffy’, ‘A ddarogenais a gynnyddy’, a’r llinell olaf yn ei alw’n ‘ddaroganawr’.",
        ["llywelyn-fawr"], "g:place-aberffraw"),
    "benfras-mab-duw": ("Dafydd Benfras’s awdl to God and to Llywelyn", "Awdl Dafydd Benfras i Dduw ac i Lywelyn ab Iorwerth", "ll", "God and Llywelyn ab Iorwerth", "Duw a Llywelyn ab Iorwerth", "godll", "b",
        "Half prayer, half praise: Christ harrows hell and Michael pleads for souls at the Judgement; then the poet turns to Llywelyn, famous as far as Brittany.",
        "Hanner gweddi, hanner mawl: Crist yn anrheithio uffern a Mihangel yn dadlau dros eneidiau yn y Farn; yna mae’r bardd yn troi at Lywelyn, sy’n enwog hyd Lydaw.",
        "‘Mab Duw dylyaf dy bwyllaw’, Son of God, I must set my mind on you: the first half is a prayer. Wealth and pride go with no man to the grave, and ‘Mab Duw dewiseis’, I have chosen the Son of God. Then a picture of hell before Christ came: ‘Yngwaelawd uffern’, in the depths of hell, the souls of the old ages of the world in torment, worms and burning fire and hosts of devils, until Christ came ‘Yn un boregwaith’, in one morning’s work, to plunder it. On the Day of Judgement Michael will come to plead against the devil for the soul.",
        "‘Mab Duw dylyaf dy bwyllaw’: gweddi yw’r hanner cyntaf. Nid â cyfoeth na balchder gyda neb i’r bedd, a ‘Mab Duw dewiseis’. Yna daw darlun o uffern cyn dyfod Crist: ‘Yngwaelawd uffern … Ydd oedd bedeiroes yn ymdaraw’, ‘llu o bryfed’, ‘lleng gythreuliaid’, nes i Grist ddod ‘Yn un boregwaith i’w hanrheithiaw’. Ar Ddydd y Farn daw ‘Mihangel … Yn erbyn cythraul’ i ddadlau dros yr enaid.",
        "Then the poet turns to ‘eil gwr goreu’, the second-best man after the One above: Llywelyn, whose battles are heard of ‘hyd yn llydaw’, as far as Brittany. Line after line begins ‘Gnawd’, it is his way: for the sword of Gwynedd to be red with blood, for the French to flee before him, for the Englishman to mourn, for battle beyond the Trent, for seven English hosts to fall at a stroke, and for ravens over a broken fortress. It ends with God and the poet’s lord together, ‘Duw fry / Am frenhin Aberffraw’, God above, for the king of Aberffraw.",
        "Yna mae’r bardd yn troi at yr ‘eil gwr goreu’ ar ôl yr Un uchod: Llywelyn, y clywir am ei frwydrau ‘ar lled hyd yn llydaw’. Mae llinell ar ôl llinell yn dechrau â ‘Gnawd’: ‘chledd gwawr Gwynedd a gwaed arnaw’, ‘Gnawd Ffrangc … a ffo’, ‘Gnawd Sais … yn cwynaw’, ‘o dduch Tren trin ymwriaw’, ‘seithgad o eingl yn syrthiaw’, a ‘Cigfrain a chaer … yn difuriaw’. Mae’n gorffen â Duw ac arglwydd y bardd ynghyd: ‘Duw fry / Am frenhin Aberffraw’.",
        ["llywelyn-fawr"], "g:trea-red-book"),
    "benfras-marwnad-llywelyn": ("Dafydd Benfras’s elegy for Llywelyn ab Iorwerth", "Marwnad Llywelyn ab Iorwerth gan Ddafydd Benfras", "40", _LL, _LL, "llywelyn", "b",
        "The great lament for Llywelyn the Great, who died in 1240: a cry of ‘Och’ for the head of fair Wales.",
        "Y galarnad mawr am Lywelyn Fawr, a fu farw yn 1240: cri o ‘Och’ am ben Cymru wen.",
        "‘Meu foli Crist’, mine is to praise Christ, the poem begins, though Christ has sent grief: ‘Mor draws fu Iesu’, how hard Jesus has been, now that the pallor of death is on Llywelyn’s cheek. Llywelyn was ‘Mawr benn Cymru wenn’, the great head of fair Wales. Then eleven lines begin ‘Och’, alas: alas for the sky, for the day, for the night, ‘Och Dduw o ddyfod i’n arglwydd’, alas, O God, that this has come to our lord.",
        "‘Meu foli Crist celi culwydd’, mae’r gerdd yn dechrau, er i Grist anfon galar: ‘Mor draws fu Iesu’, a gwelwder angau ‘Ar rudd Llywelyn’. Roedd Llywelyn yn ‘Mawr benn Cymru wenn’. Yna mae un llinell ar ddeg yn dechrau ag ‘Och’: ‘Och awyr’, ‘Och nos’, ‘Och ddydd’, ‘Och Dduw o ddyfod i’n arglwydd’.",
        "The poet remembers his lord’s wars, ‘Wedi tynnu Lloegr’, against England, and says ‘Cenais wawd … yn ei fywyd’, I sang his praise in his lifetime. A long run of lines beginning ‘Am dr…’ grieves for the wrongs done to Gwynedd and for ‘Am drueni mawr dwyn gwawr gwyndyd’, the great sorrow of losing the lord of the men of Gwynedd. His war band, his nobles, his servants, his poets and his feasting tables all miss him. It ends: he gave his heart to God, so may my lord have ‘Ei ran o wlad nef’, his share of the land of heaven.",
        "Mae’r bardd yn cofio rhyfeloedd ei arglwydd, ‘Wedi tynnu Lloegr’, ac yn dweud ‘Cenais wawd ufydd-dawd yn ei fywyd’. Mae rhes hir o linellau’n dechrau ag ‘Am dr…’ yn galaru am ‘drosedd gwynedd’ ac ‘Am drueni mawr dwyn gwawr gwyndyd’. Mae ‘Ei deulu’, ‘Ei wyrda’, ‘Ei weision’, ‘Ei feirdd’ ac ‘Ei fyrddoedd’ i gyd yn hiraethu amdano. Mae’n gorffen: ‘Ef rhoddai i Dduw ei ddihewyd’, felly boed i’m harglwydd ‘Ei ran o wlad nef’.",
        ["llywelyn-fawr"], "g:place-conwy"),
    "benfras-marwnad-gruffudd": ("Dafydd Benfras’s elegy for Gruffudd ap Llywelyn", "Marwnad Gruffudd ap Llywelyn gan Ddafydd Benfras", "44", "Gruffudd ap Llywelyn", "Gruffudd ap Llywelyn", "gllywelyn", "b",
        "For Gruffudd, who died at the Tower of London in 1244: a roll of the great lords of Wales the poet has seen, and grief that London has killed his lord.",
        "I Ruffudd, a fu farw yn Nhŵr Llundain yn 1244: rhestr o arglwyddi mawr Cymru a welodd y bardd, a galar i Lundain ladd ei arglwydd.",
        "‘Gwelsam ni gynt’, we saw once, the poem remembers: the hawks of Wales taking up arms, and the towers of England burning. Then comes a roll of lords the poet has seen: Madog of Maelor with his red spear, great Maelgwn son of Rhys, Owain son of Gruffudd, a son of Hywel at war, proud Rhys Gryg rushing on the south, and Rhys Fychan at the gates of Carmarthen with his hosts. ‘Gwael yw nad ynt fyw neud ynt feddeu’, it is sad that they no longer live: they are graves.",
        "‘Gwelsam ni gynt’, mae’r gerdd yn cofio: ‘Gweilch Cymru yn cymryd arfeu / Yn Lloeger yn llosgi ei thyrau’. Yna daw rhestr o arglwyddi a welodd y bardd: ‘Mygr fadawc’ Maelor, ‘faelgwn fawr’, ‘Owein … fab Gruffudd’, ‘fab Hywel yn rhyfelau’, ‘Rys falchgryg’ ‘ar y dehau’, a ‘Rys fychan … Ym mhyrth Caerfyrddin’. ‘Gwael yw nad ynt fyw neud ynt feddeu’.",
        "Then the poet turns to Gruffudd: ‘Am Ruffudd … gwae finnau’, for Gruffudd, woe is me. He was always a foe to London and its towers, and now ‘Mor llwyr y lladdawdd Llundain arnaf’, how utterly London has killed him, to my cost. Gruffudd had the strength of Hector, ‘Greddf Echdor’, and was ‘ail Nudd’, a second Nudd in giving. A long run of lines begins with ‘Gw’, and near the end the poet cries: though all of you may hide, ‘Am farwnad Ruffudd nid ymguddiaf’, I will not hide from the elegy for Gruffudd. It ends by commending him to heaven.",
        "Yna mae’r bardd yn troi at Ruffudd: ‘Am Ruffudd gwewrudd gwae finnau’. Roedd ‘Byth yn lladd Llundain ai thyrau’, a nawr ‘Mor llwyr y lladdawdd Llundain arnaf’. Roedd ganddo ‘Greddf Echdor’, ac roedd yn ‘ail Nudd’. Mae rhes hir o linellau’n dechrau â ‘Gw’, a thua’r diwedd mae’r bardd yn llefain: ‘Cud ymguddioch chwi oll mi ni allaf … Am farwnad Ruffudd nid ymguddiaf’. Mae’n gorffen gan ei gyflwyno i’r nef.",
        ["gruffudd-ap-llywelyn-fawr", "llywelyn-fawr", "rhys-gryg", "madog-ap-gruffudd-maelor", "maelgwn-ap-rhys"], "g:person-llywelyn-fawr"),
    "benfras-saesneg": ("Dafydd Benfras: ‘I never knew how to speak English’", "Dafydd Benfras: ‘Ni wybum erioed medru Saesneg’", "any", "the poet and his country", "y bardd a’i wlad", "wales", "b",
        "Twelve lines by a winter sea: the poet never learned English, and his heart is in the land of Dafydd, where Welsh is spoken freely.",
        "Deuddeg llinell ger môr y gaeaf: ni ddysgodd y bardd Saesneg erioed, ac mae ei galon yng ngwlad Dafydd, lle siaredir Cymraeg yn rhydd.",
        "‘Ys gorwyn ewyn’, white is the foam running: the short poem opens by a stormy sea in January. Then the poet speaks of language: ‘Ys gwae fi am iaith’, woe is me for want of a tongue, for ‘Ni wybum erioed medru Saesneg’, I never knew how to speak English. Whatever he sought, he could not win it in a strange tongue.",
        "‘Ys gorwyn ewyn rhyn yn rhedeg / Ys gwrdd yn Ionawr mawr morgroeg’: mae’r gerdd fer yn agor ger môr stormus ym mis Ionawr. Yna mae’r bardd yn sôn am iaith: ‘Ys gwae fi am iaith’, oherwydd ‘Ni wybum erioed medru Saesneg’. Beth bynnag a geisiai, ni allai ei ennill mewn iaith ddieithr.",
        "The poem asks the Son of God for a greater gift, and ends with Wales itself: ‘I wlad Dafydd rydd rwydd gymraeg’, to the land of Dafydd, of free and ready Welsh. Here the Welsh tongue is the mark of the poet’s own country, set against the English he never learned.",
        "Mae’r gerdd yn gofyn i fab Duw am ‘dawn arwaneg’, ac yn gorffen â Chymru ei hun: ‘I wlad Dafydd rydd rwydd gymraeg’. Yma iaith y Cymry yw nod gwlad y bardd ei hun, yn erbyn y Saesneg na ddysgodd erioed.",
        ["dafydd-ap-llywelyn"], "g:place-menai"),
    "benfras-marwnad-tri": ("Dafydd Benfras’s elegy for three princes", "Marwnad Dafydd Benfras i’r tri thywysog", "48", "Llywelyn ab Iorwerth and his sons Gruffudd and Dafydd", "Llywelyn ab Iorwerth a’i feibion Gruffudd a Dafydd", "tri", "b",
        "A lament for three princes at once, Llywelyn the Great and his sons Gruffudd and Dafydd, made when Gruffudd’s body came home from London.",
        "Galarnad am dri thywysog ynghyd, Llywelyn Fawr a’i feibion Gruffudd a Dafydd, a luniwyd pan ddaeth corff Gruffudd adref o Lundain.",
        "‘Neud mai’, it is May, the poem begins, the river in flood and grief growing. The poet remembers ‘Llywelyn glodfawr fawr ai feibion’, famous Llywelyn and his sons, and young Dafydd, whose life was like a day. Then he tells how the abbot brought Gruffudd home: ‘Dawn yr abad … Ai dug oi olo i fro frython’, the gift of the abbot, who brought him from his grave to the land of the Britons, ‘Dyfod corf Gruffudd’, the coming of Gruffudd’s body. Llywelyn and his sons are like David, Solomon and Absalom, a great king and his sons.",
        "‘Neud mai neud lleilai llif yn afon’, mae’r gerdd yn dechrau, a’r galar yn tyfu. Mae’r bardd yn cofio ‘Llywelyn glodfawr fawr ai feibion’, a’r Dafydd ifanc, ‘Hoeddyl Dafydd megis dydd’. Yna mae’n adrodd sut y daeth yr abad â Gruffudd adref: ‘Dawn yr abad gwirdad gwirion / Ai dug oi olo i fro frython’, ‘Dyfod corf Gruffudd’. Mae Llywelyn a’i blant fel ‘Dafydd a Selyf ac Absalon’.",
        "The poet grieves that the land is ‘tan Saeson’, under the English, and the men of Gwynedd strangers in their own country. Then come the triads: at ‘aber Conwy’ lie ‘Tri goreu dreigiau’, three of the best dragons of the dragon line; three heroes with golden torques, three eagles, three locks on their land against traitors. It ends with a prayer through Peter, chief of the gatekeepers, and Mary with her maidens: ‘I’m tri Arglwydd … boent cyfeillion’, may they be friends to my three lords.",
        "Mae’r bardd yn galaru bod y wlad ‘tan Saeson’, a gwŷr Gwynedd ‘yn eu tud hwy alltudion’. Yna daw’r trioedd: yn ‘aber Conwy’ mae ‘Tri goreu dreigiau sy or dragon’; ‘Tri arwr eurdwr eurdorchogion’, ‘Tri eryr’, ‘Tri chlo ar eu bro rhag bradogion’. Mae’n gorffen â gweddi ‘Trwy eirioledd Pedr pen porthorion / A mair’: ‘I’m tri Arglwydd byd boent cyfeillion’.",
        ["llywelyn-fawr", "gruffudd-ap-llywelyn-fawr", "dafydd-ap-llywelyn"], "g:place-conwy"),
    "benfras-marwnad-dafydd": ("Dafydd Benfras’s elegy for Dafydd ap Llywelyn", "Marwnad Dafydd ap Llywelyn gan Ddafydd Benfras", "46", "Dafydd ap Llywelyn", "Dafydd ap Llywelyn", "dafydd", "b",
        "The poet who sang elegies for Llywelyn and for Gruffudd must now sing for Dafydd, grandson of the king of England and son of the king of Wales.",
        "Mae’r bardd a ganodd farwnadau i Lywelyn ac i Ruffudd yn gorfod canu nawr i Ddafydd, ŵyr brenin Lloegr a mab brenin Cymru.",
        "‘Gynnefin ar ganu marwnad’, used to singing elegies: the poet says he sang one for Llywelyn, lord of the Perfeddwlad, and one for Gruffudd, and now ‘Canaf hon Ddafydd’, I sing this one for Dafydd. He never counted the cost of what he gave, fine clothes, wine or scarlet cloth. There was no man under God as good as Dafydd, and none more generous than him, not even the three generous men of old.",
        "‘Gynnefin ar ganu marwnad’: mae’r bardd yn dweud iddo ganu un i ‘Lywelyn lyw y berfeddwlad’, ac un i ‘Ruffydd rudd ei ruad’, a nawr ‘Canaf hon Ddafydd’. ‘Ni ddodai eirif’ ar ei roddion, na dillad, na ‘gwin grysgelo nac ysgarlad’. ‘Na bu gystal dyn y danad Dofydd / Ac y bu Ddafydd’, a ‘No’r trithael haelach yd gaffad’.",
        "The poet remembers Dafydd’s war: Ireland came to ride against Môn, with a host from Britain and a host of the French, for the crown of London, and yet ‘Ni roddes teyrn ty o wynedd’, the king gave up not one house of Gwynedd. He was ‘Wyr Brenhin Lloegr’, grandson of the king of England, and ‘Mab Brenhin Cymru’, son of the king of Wales, of the true line of kings. It ends: I was with him at his feast of wine and mead, ‘Boed y gyd a’i Dduw fo ei ddiwedd’, may his end be with his God.",
        "Mae’r bardd yn cofio rhyfel Dafydd: ‘Dyfod hyd attaw dyhedd Iwerddon / I farchogaeth Mon’, ‘llu o Brydain’ a ‘llu o Ffreingc’, ‘I goron Lundain’, ac eto ‘Ni roddes teyrn ty o wynedd’. Roedd yn ‘Wyr Brenhin Lloegr llu teyrnedd / Mab Brenhin Cymru cymraisg fonedd’, ‘O iawn deyrnllin y brenhinedd’. Mae’n gorffen: ‘Bum y gyd ag ef yd gefais ei wledd / Boed y gyd a’i Dduw fo ei ddiwedd’.",
        ["dafydd-ap-llywelyn", "llywelyn-fawr"], "g:place-conwy"),
    "benfras-moliant-llywelyn": ("Dafydd Benfras’s praise of Llywelyn ap Gruffudd", "Canu moliant Dafydd Benfras i Lywelyn ap Gruffudd", "lag", _LAG, _LAG, "lag", "b",
        "A short song in the manner of Cynddelw, hailing the young Llywelyn ap Gruffudd as a second Llywelyn; the rest of it is lost.",
        "Cân fer yn null Cynddelw, yn cyfarch y Llywelyn ap Gruffudd ifanc fel Llywelyn arall; collwyd y gweddill.",
        "‘Colofn nef’, pillar of heaven, the poet begins, I ask your strength, and the full gift of song. He will hold to the way of the old masters, ‘fal Cynddelw’, and names Llywarch, Prydydd y Moch, the great poet of the first Llywelyn. Then the new prince: ‘Llywelyn guall arall’, another Llywelyn, the joy of Wales.",
        "‘Colofn nef dy nerth a archaf’, mae’r bardd yn dechrau, a ‘Cyflawn dawn’. Bydd yn dal at ffordd yr hen feistri, ‘Arglwydd fal Cynddelw a gynhaliaf’, ac mae’n enwi ‘Llowarch’, Prydydd y Moch, bardd mawr y Llywelyn cyntaf. Yna’r tywysog newydd: ‘Llywelyn guall arall’, ‘Llawenydd Cymru’.",
        "There is no one beneath the earth or above it, the poet says, like him: he has the wisdom of Solomon, the beauty of Adam, and the courage of the bravest man alive. Here the printed text stops: the old book notes that the englynion that followed are lost.",
        "Nid oes neb ‘is dayar’ nac ‘odduch daiar’, medd y bardd, tebyg iddo: mae ganddo ‘Doethineb Selyf’, ‘thecced … Adaf’, a ‘dewred yr undyn dewraf’. Yma mae’r testun printiedig yn peidio: mae’r hen lyfr yn nodi bod yr englynion a ddilynai ar goll.",
        ["llywelyn-ap-gruffudd", "prydydd-y-moch", "cynddelw"], "g:person-llywelyn-ap-gruffudd"),
    "benfras-cynnydd-llywelyn": ("The rise of Llywelyn ap Gruffudd: raid after raid", "Cynnydd Llywelyn ap Gruffudd", "rai", _LAG, _LAG, "lag", "b",
        "A marching song in short lines that counts Llywelyn ap Gruffudd’s raids one by one, from Carreghofa to the far end of Dyfed.",
        "Cân ymdaith mewn llinellau byrion sy’n cyfrif cyrchoedd Llywelyn ap Gruffudd fesul un, o Garreghofa hyd waelod Dyfed.",
        "‘Traethws fy nhafawd / Trwy nerth y drindawd’, my tongue has spoken, through the strength of the Trinity: the poem praises the son of Gruffudd in quick short lines, three to a verse, with the third line rhyming on ‘-a’ all the way through. The ‘Brynaich’, the English, were driven back over Offa’s Dyke, their towers burned for their pride, and the young men of Wales rose behind him.",
        "‘Traethws fy nhafawd / Trwy nerth y drindawd’: mae’r gerdd yn moli mab Gruffudd mewn llinellau byrion cyflym, tair i’r pennill, a’r drydedd yn odli ar ‘-a’ drwy’r gerdd. Gyrrwyd y ‘Brynaich’ ‘dros glawdd offa’, ‘Llosged eu trefred am eu traha’, a chododd ‘Canawon Cymry’ y tu ôl iddo.",
        "Then comes the count: the second journey to Carreghofa; the third to Trefdraeth; the fourth to Penfro and Rhos; the fifth to Morgannwg; the sixth to Aber Tawy; the seventh to Cedweli and Ystrad Tywi; the eighth to Carnwyllion and Ceredigion; the ninth to Brycheiniog; the tenth to Buellt; the eleventh to Elfael; the twelfth to Gwerthrynion and Maelienydd; then Arwystli and Ceri, Cedewain, Powys, English Maelor, Allt Fuga, Gwynedd above Conwy, the land of St Asaph, and the twentieth to the Perfeddwlad, ‘Hendref ei hendad’, the old home of his grandfather, and on to the far end of Dyfed. ‘Mi yw ei bencerdd’, I am his chief poet, says Dafydd, and he ends with Mary, daughter of Anne. In the 1870 printing a heading for the next poem falls in the middle of this one at the turn of a page; the verses run on, so here they are printed whole.",
        "Yna daw’r cyfrif: ‘ail hynt’ i ‘garreghofa’; y ‘Trydydd’ i ‘drefdraeth’; y ‘Pedwaredd’ i ‘Benfro’ a ‘rhos’; y ‘Pummed’ i ‘Forgannwg’; y ‘Chweched’ i ‘aber Tawy’; y ‘Seithfed’ i ‘Gedweli’ ac ‘ystrad Tywi’; yr ‘Wythfed’ i ‘Garnewilliawn’ a ‘Cheredigiawn’; y ‘Nawfed’ i ‘Frycheiniawg’; y ‘Degfed’ i ‘Fuallt’; yr ‘Unarddeg’ i ‘Elfael’; y ‘Deuddegfed’ i ‘Werthryniawn’ a ‘Maelienydd’; yna ‘Arwystli keri’, ‘Cedewing’, ‘Powys’, ‘maelor Saesneg’, ‘allt fuga’, ‘Gwynedd uch Conwy’, ‘bro Assa’, a’r ‘Ugeinfed’ i’r ‘berfeddwlad’, ‘Hendref ei hendad’, ac ymlaen ‘Hyd waelawd Dyfed’. ‘Mi yw ei bencerdd’, medd Dafydd, ac mae’n gorffen â ‘fair ferch Anna’. Yn argraffiad 1870 mae pennawd y gerdd nesaf yn disgyn yng nghanol hon wrth droi tudalen; mae’r penillion yn rhedeg ymlaen, felly fe’u hargreffir yn gyfan yma.",
        ["llywelyn-ap-gruffudd"], "g:person-llywelyn-ap-gruffudd"),
    "benfras-englynion-angau": ("Dafydd Benfras’s englynion on death", "Englynion Dafydd Benfras ar angau", "any", "everyone who hears them", "pawb a’u clywo", "death", "b",
        "Three englynion on the end of every life: ‘Pawb a ddaw yr ddaear’, everyone comes to the earth.",
        "Tri englyn ar ddiwedd pob bywyd: ‘Pawb a ddaw yr ddaear’.",
        "‘Pawb a ddaw yr ddaear’, everyone comes to the earth: little people and poor people die, and whoever grows old comes in the end to the floor of the grave. The poet speaks of himself: he has followed those he loved, and now ‘Neut eddwyf yn oer dyddyn’, I have gone to a cold dwelling, where there is no life left.",
        "‘Pawb a ddaw yr ddaear’: ‘Pobyl vychein druhein a dreing’, a phwy bynnag a heneiddio a ddaw ‘yn vnawr y llawr’. Mae’r bardd yn sôn amdano’i hun: ‘A gereis ych hanlyn’, a nawr ‘Neut eddwyf yn oer dyddyn / Nyd oes dim einoes yddyn’.",
        "The last englyn chains on from the one before: every man in his cold dwelling belongs to death, an unfriendly companion who will heap the earth over him, ‘Y uedd or diwed y daw’, to the grave at the last he comes. Unlike most of Dafydd’s poems in the printed book, these three are in the old spelling of the early copies.",
        "Mae’r englyn olaf yn cadwyno o’r un o’i flaen: ‘Pob dyn oer dyddyn neut eiddaw agheu’, ‘Aghyueillwr iddaw’, a fydd yn pentyrru’r ddaear drosto: ‘Y uedd or diwed y daw’. Yn wahanol i’r rhan fwyaf o gerddi Dafydd yn y llyfr printiedig, mae’r tri hyn yn hen orgraff y copïau cynnar.",
        [], "g:trea-red-book"),
    "benfras-marwnad-gruffudd-ab-ednyfed": ("Dafydd Benfras’s elegy for Gruffudd ab Ednyfed", "Marwnad Gruffudd ab Ednyfed gan Ddafydd Benfras", "mid", "Gruffudd ab Ednyfed", "Gruffudd ab Ednyfed", "gedn", "b",
        "An elegy for a son of Ednyfed Fychan, the prince’s steward, laid to rest at Bangor: ‘Kalan Mai calon a dorrir’, on May Day a heart is broken.",
        "Marwnad i fab Ednyfed Fychan, distain y tywysog, a gladdwyd ym Mangor: ‘Kalan Mai calon a dorrir’.",
        "‘Gwyn ei fyd’, blessed is he who keeps his word, the poem opens: whatever a man may want, only what God wills can be. ‘Gweleis i wr’, I saw a man who is long mourned, who will never be seen again. Gruffudd of the red arms is named beside Llywarch son of Elidir, and now ‘Ym mynwent fangor’, in the churchyard of Bangor, he is laid to rest: ‘Kalan Mai calon a dorrir’, on May Day a heart is broken.",
        "‘Gwyn ei fyd am gyd a geidw ei wir’, mae’r gerdd yn agor: ‘Ond a fynno Duw dim ni ellir’. ‘Gweleis i wr a gwr a gwynir yn feith / Fyth bellach ni welir’. Enwir ‘Gruffudd arfeu rhudd’ wrth ochr ‘Llywarch fab Elidr’, a nawr ‘Ym mynwent fangor’ y’i claddwyd: ‘Kalan Mai calon a dorrir’.",
        "He is ‘Hael fab Ednyfed’, the generous son of Ednyfed, and ‘y gwr o Ros’, the man of Rhos. ‘Cedwis fi ei fardd im gelwir’, he kept me, and I am called his poet. Tears run down to the lap for Gruffudd, and the poet says ‘Cefais a fynnais cyn ei fyned’, I had all I wished for before he went. It ends with a prayer to the One who bought us at a hard price, to free Gruffudd’s soul from the prison of hell.",
        "Ef yw’r ‘Hael fab Ednyfed’, a ‘y gwr o Ros’. ‘Cedwis fi ei fardd im gelwir’. Mae’r dagrau’n rhedeg ‘hyd arffed’ am Ruffudd, ac mae’r bardd yn dweud ‘Cefais a fynnais cyn ei fyned’. Mae’n gorffen â gweddi i’r ‘gwr a’n prynws ni prydwerth galed / O Uffern gethern o geithiwed’.",
        ["ednyfed-fychan"], "g:place-menai"),
    "einion-ap-gwgon-llywelyn": ("Einion ap Gwgon’s song to Llywelyn ab Iorwerth", "Canu Einion ap Gwgon i Lywelyn ab Iorwerth", "16", _LL, _LL, "einion", "e",
        "A long and fiery awdl on Llywelyn’s war: the Dee and Rhuddlan, Carmarthen and Cilgerran, and a lord who is Nudd, Rhydderch, Mordaf and Rhun all in one.",
        "Awdl hir a thanbaid ar ryfel Llywelyn: Dyfrdwy a Rhuddlan, Caerfyrddin a Chilgerran, ac arglwydd sy’n Nudd, Rhydderch, Mordaf a Rhun ynghyd.",
        "‘Kyuarch om naf’, a greeting from my Lord, the Lord of heaven: the poet asks Christ for the art of praise, to praise ‘uy ri’, my king, Llywelyn. He drew the English to battle, and Rhuddlan is named among his wars. ‘Gweleis lywelyn’, I saw Llywelyn, the poet says again and again, and saw a battle on the Dee, the host on Offa’s Dyke, and the war bands of Gwynedd. Then the war in the south: at ‘caer uyrtyn’, Carmarthen, no tower or wall stood against him; at the gates the English fell; Cilgerran was taken whole, and ravens gathered over Aberteifi.",
        "‘Kyuarch om naf om neuawl Arglwyt’: mae’r bardd yn gofyn i Grist am grefft mawl, ‘Y uoli uy ri rwyf angertawl’. Tynnodd y Saeson i’r gad, ac enwir ‘rutlan’ ymhlith ei ryfeloedd. ‘Gweleis lywelyn’, medd y bardd dro ar ôl tro, a gwelodd ‘y dreis drosganawl dyfyrdwy’, ‘klawt offa’, a ‘thoruoet gwynet’. Yna’r rhyfel yn y de: yng nghaer ‘uyrtyn’, ‘Ny seuis na thwr na bwr’; ‘rac pyrth bu syrth saesson’; ‘Kilgerrann achlan’, ac ‘Yn aberteiuy … kicurein’.",
        "May Llywelyn live longer than Llywarch Hen, the byword for a long life; may he go to war ‘hyd yn ruuein’, as far as Rome, and his fame run to where the sun rises. Then a run of lines begins ‘Ysymy’, I have: in Llywelyn the poet has a lord and protector, and has Nudd for generosity, Rhydderch the giver of gold, Mordaf and Rhun, the generous men of the old stories, all in one. He ends: Llywelyn is a gentle ruler, wise and skilled, and may the One who gave him to us give him a fair land, ‘gwynn uryn vch ser’, a bright hill above the stars.",
        "Boed i Lywelyn fyw’n hwy ‘No llywarch hybarch’; aed i ryfel ‘hyd yn ruuein’, a’i glod ‘hyd y dwyre heul’. Yna mae rhes o linellau’n dechrau ag ‘Ysymy’: yn Llywelyn mae gan y bardd arglwydd a nawdd, ac mae ganddo ‘nut haelvut’, ‘ryterch rotyad eur melyn’, ‘mordaf’ a ‘run’, gwŷr hael yr hen chwedlau, i gyd mewn un. Mae’n gorffen: ‘Dyn yw llywelyn llywyawdyr tyner / Doeth koeth kywrennin’, a boed i’r Un a’i rhoddes roi iddo ‘gwennuro gwynn uryn vch ser’.",
        ["llywelyn-fawr"], "g:trea-llywelyn-seal"),
    "awdl-cymryd-crefydd": ("An awdl on taking the cross of Christ", "Awdl ar gymryd crefydd", "13c", "God, and a man ready to leave the world", "Duw, a dyn sy’n barod i adael y byd", "god", "a",
        "A poem for a man ready to leave the world: ‘Y gymryt crefyd Cristyonic groes’, to take up the religious life under Christ’s cross, before death comes.",
        "Cerdd i ddyn sy’n barod i adael y byd: ‘Y gymryt crefyd Cristyonic groes’, cyn i angau ddod.",
        "‘Eiddunyant i dyn’, it is a good wish for a man, the poem opens, to give his life ‘Y gymryt crefyd Cristyonic groes’, to take up the religious life of the Christian cross. Life is a short time, ‘Yspeit vyrr vydaul’, and death is near for every man; no one may speak a word against it but God and the Son of Mary. Then a run of lines begins ‘Guae’, woe: woe to those who anger God through pride, and woe to whoever goes the crooked way of Cain.",
        "‘Eiddunyant i dyn y duyn ar voes / Y gymryt crefyd Cristyonic groes’, mae’r gerdd yn agor. Mae bywyd yn ‘Yspeit vyrr vydaul’, ac angau’n agos at bob dyn; ‘Namyn y dyuettuy o Duu a mab Meir / Nyt oed iaun i dyn dyuedyt geir’. Yna mae rhes o linellau’n dechrau â ‘Guae’: ‘Guae a goduy Duu druy syberuyt’, ‘Guae a el ygkam ygkymlegyt Kayn’.",
        "God made us and will save us, ‘Kanys ef an goruc ac an gueryt’. The poet calls on ‘Glan Mechdeyrn’, the holy great King, Lord of heaven and earth; on all the orders of heaven; on Peter, on Hezekiah, and on Mary to pray to her Son, that he may not be lost in the place of Judas, nor go with Cain and Satan. It ends: ‘Poet ef vyn Duu nef vo vyn Dinas’, may the God of heaven be my fortress.",
        "Duw a’n gwnaeth ac a’n gwared: ‘Kanys ef an goruc ac an gueryt’. Mae’r bardd yn galw ar ‘Glan Mechdeyrn’, ‘Guledic nef a llaur’; ar ‘boll gradeu nef’; ar ‘Pedyr’, ar ‘saint Ezechias’, ac ar ‘Veir’ i weddïo ar ei mab, ‘Nat eluyf yn llugyr yn lloc Idas’, nac yn mynd gyda ‘Kayn’ a ‘Sathanas’. Mae’n gorffen: ‘Poet ef vyn Duu nef vo vyn Dinas’.",
        [], "g:trea-red-book"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("text-benfras.html", "The poems of Dafydd Benfras", "Gwaith Dafydd Benfras"),
          ("texts.html#poems-dafydd-benfras", "Every poem of Dafydd Benfras in full", "Pob cerdd gan Ddafydd Benfras yn llawn")]
_PLINK = {"llywelyn": [("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr")],
          "godll": [("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr")],
          "einion": [("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr"),
                     ("text-canu-llywelyn.html", "Prydydd y Moch’s songs to Llywelyn the Great", "Caneuon Prydydd y Moch i Lywelyn Fawr")],
          "gllywelyn": [("person-gruffudd-ap-llywelyn-fawr.html", "Gruffudd ap Llywelyn", "Gruffudd ap Llywelyn")],
          "dafydd": [("person-dafydd-ap-llywelyn.html", "Dafydd ap Llywelyn", "Dafydd ap Llywelyn")],
          "tri": [("person-dafydd-ap-llywelyn.html", "Dafydd ap Llywelyn", "Dafydd ap Llywelyn")],
          "lag": [("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd", "Llywelyn ap Gruffudd")],
          "gedn": [("person-ednyfed-fychan.html", "Ednyfed Fychan", "Ednyfed Fychan")]}
_ORDER = list(_P)


def _next(i):
    n = _ORDER[(_ORDER.index(i) + 1) % len(_ORDER)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, _dk, _fen, _fcy, _wk, _pk, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _ppl, _pic) in _P.items():
    _t = FULL[_id]
    _wh = _WHO[_wk]
    _den, _dcy = _D[_dk]
    _po = _POETS[_pk]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _t, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"), pic=_pic))
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_po[0]}", f"|| For | {_fen}", f"|| Length | {len(_t)} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en + _C, _b_en + _C,
        f"!! gg-{_id}", "## The poet", _po[1], "## The text on this page", _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_PCY[_pk]}", f"|| I | {_fcy}", f"|| Hyd | {len(_t)} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy + _C, _b_cy + _C,
        f"!! gg-{_id}", "## Y bardd", _po[2], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _PLINK.get(_wk, []) + _next(_id))

EXTRA = {}
_GBT6 = (B, "N. G. Costigan and others (eds.)", "Gwaith Dafydd Benfras ac Eraill o Feirdd Hanner Cyntaf y Drydedd Ganrif ar Ddeg",
         "Cyfres Beirdd y Tywysogion VI, University of Wales Press, Cardiff, 1995",
         "The modern edition of the poems of Dafydd Benfras and the poets of his time, with notes.",
         "Yr argraffiad modern o gerddi Dafydd Benfras a beirdd ei gyfnod, gyda nodiadau.")
_DWB = {"llywelyn": ["llywelyn-fawr"], "godll": ["llywelyn-fawr"], "einion": ["llywelyn-fawr"],
        "gllywelyn": ["gruffudd-ap-llywelyn-fawr", "llywelyn-fawr"], "dafydd": ["dafydd-ap-llywelyn", "llywelyn-fawr"],
        "tri": ["llywelyn-fawr", "dafydd-ap-llywelyn"], "lag": ["llywelyn-ap-gruffudd"], "wales": ["dafydd-ap-llywelyn"],
        "gedn": ["ednyfed-fychan"]}
REFS = {f"text-{_id}": dict(dwb=_DWB.get(v[5], []), items=[_MYVR, _ANWYL, _GBT6]) for _id, v in _P.items()}
