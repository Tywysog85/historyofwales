"""The old Welsh texts (src/welshtexts.py), part twenty-two: the poems of Bleddyn Fardd, Gruffudd ap Gwrgenau and Phylip
Brydydd, with Llygad Gŵr's elegy for Hywel ap Madog, in full.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. This part gives the poems printed in the Myvyrian after Llywelyn Fardd: Bleddyn Fardd's
elegies for the last princes and the men of their court, his elegy for Dafydd Benfras and his own deathbed poem;
Llygad Gŵr's elegy for Hywel ap Madog, printed among them; Gruffudd ap Gwrgenau's elegy for Gruffudd ap Cynan ab Owain and
his englynion for his companions; and Phylip Brydydd's poems to Rhys Gryg and Rhys Ieuanc, with the contest at Llanbadarn
Fawr. Bleddyn's elegies for the sons of Gruffudd run into 1283, when Dafydd was put to death: they close the age of the
princes, so they are here. The 1870 scan prints the Amrysson with a figure like '6' for w; it is read as w. Same shape and
shared sources as src/welshtexts_u.py. Welsh in src/welshtexts_v_text.py.
"""
from poembox import full
from refs import B
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_s import _LLEN, _LLCY, _LAG_EN, _LAG_CY, _GBT6
from welshtexts_u import _GBT7, _POETS as _UPOETS
from welshtexts_v_text import FULL

CITES = {}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_SONS_EN = ("Owain Goch, Llywelyn and Dafydd were sons of Gruffudd ap Llywelyn and grandsons of Llywelyn the Great. Llywelyn "
            "became prince of Wales; Owain, the eldest, was held at Dolbadarn for more than twenty years, freed in 1277, and died "
            "about 1282; Llywelyn was betrayed and killed near Cilmeri, by Builth, on 11 December 1282; and Dafydd, who led the Welsh after him, was taken "
            "in June 1283 and put to death by Edward I at Shrewsbury that October.")
_SONS_CY = ("Roedd Owain Goch, Llywelyn a Dafydd yn feibion i Ruffudd ap Llywelyn ac yn wyrion i Lywelyn Fawr. Daeth Llywelyn yn "
            "dywysog Cymru; cadwyd Owain, yr hynaf, yn Nolbadarn am fwy nag ugain mlynedd, fe’i rhyddhawyd yn 1277, a bu farw tua "
            "1282; bradychwyd Llywelyn a’i ladd ger Cilmeri, wrth Lanfair-ym-Muallt, ar 11 Rhagfyr 1282; a daliwyd Dafydd, a arweiniodd y Cymry ar ei ôl, ym mis "
            "Mehefin 1283, ac fe’i rhoddwyd i farwolaeth gan Edward I yn Amwythig y mis Hydref hwnnw.")

_WHO = {
    "sons": _w(_SONS_EN + " This elegy mourns all three together." + _L + "[[cite:gs-dwb-llyw]]",
               _SONS_CY + " Mae’r farwnad hon yn galaru am y tri ynghyd." + _L + "[[cite:gs-dwb-llyw]]"),
    "dafydd": _w("Dafydd ap Gruffudd was the youngest of the sons of Gruffudd ap Llywelyn to rule. On Palm Sunday 1282 he began the "
                 "last war by taking Hawarden castle, and Llywelyn joined him. After Llywelyn was killed in December 1282, Dafydd "
                 "led the Welsh as prince of Wales through the winter, in the mountains of Eryri. He was taken in June 1283 and put "
                 "to death by Edward I at Shrewsbury in October." + _L,
                 "Dafydd ap Gruffudd oedd yr ieuengaf o feibion Gruffudd ap Llywelyn i reoli. Ar Sul y Blodau 1282 dechreuodd y "
                 "rhyfel olaf drwy gipio castell Penarlâg, ac ymunodd Llywelyn ag ef. Wedi lladd Llywelyn ym mis Rhagfyr 1282, "
                 "arweiniodd Dafydd y Cymry yn dywysog Cymru drwy’r gaeaf, ym mynyddoedd Eryri. Fe’i daliwyd ym mis Mehefin 1283 "
                 "a’i roi i farwolaeth gan Edward I yn Amwythig ym mis Hydref." + _L),
    "owain-goch": _w("Owain Goch, Owain the Red, was the eldest son of Gruffudd ap Llywelyn. He shared Gwynedd with his brother "
                     "Llywelyn from 1246; after the battle of Bryn Derwin in 1255 he was held in the castle of Dolbadarn for more "
                     "than twenty years, until the peace of 1277 set him free with lands in Llŷn. He died about 1282. Hywel Foel "
                     "sang for his freedom while he was held." + _L,
                     "Owain Goch oedd mab hynaf Gruffudd ap Llywelyn. Rhannodd Wynedd gyda’i frawd Llywelyn o 1246; wedi brwydr "
                     "Bryn Derwin yn 1255 fe’i cadwyd yng nghastell Dolbadarn am fwy nag ugain mlynedd, nes i heddwch 1277 ei "
                     "ryddhau gyda thiroedd yn Llŷn. Bu farw tua 1282. Canodd Hywel Foel am ei ryddid tra oedd yn gaeth." + _L),
    "lag": _w(_LAG_EN + " Bleddyn Fardd’s awdl is one of the elegies made for him in the months after his death."
              + _L + "[[cite:gs-dwb-llyw]]",
              _LAG_CY + " Mae awdl Bleddyn Fardd yn un o’r marwnadau a luniwyd iddo yn y misoedd wedi ei farw."
              + _L + "[[cite:gs-dwb-llyw]]"),
    "rhysmar": _w("Rhys ap Maredudd was the son of Maredudd ap Rhys Gryg and a great-grandson of the Lord Rhys. From 1271 he was lord "
                  "of Dryslwyn and lands in Ystrad Tywi, the valley of the Tywi below Dinefwr. The poem calls him the eagle of "
                  "Carmarthen, ‘Eryr caer vyrddin’, and the brave dragon of Deheubarth." + _L,
                  "Roedd Rhys ap Maredudd yn fab i Faredudd ap Rhys Gryg ac yn orŵyr i’r Arglwydd Rhys. O 1271 roedd yn arglwydd "
                  "Dryslwyn a thiroedd yn Ystrad Tywi, dyffryn Tywi islaw Dinefwr. Mae’r gerdd yn ei alw’n ‘Eryr caer vyrddin’ "
                  "ac yn ‘Dewrddreic deheubarth’." + _L),
    "edeirnion": _w("The heading names him Dafydd ap Gruffudd, and the poem traces his line through Owain and Madog to Maredudd: "
                    "the royal house of Powys, through Madog ap Maredudd, king of Powys until 1160. It calls him the brave dragon "
                    "of Edeirnion, ‘Dewrddreic edeirnyawn’, the lordship in the Dee valley above Corwen held by Madog’s "
                    "descendants." + _L + "[[cite:gg-dwb-madog]]",
                    "Mae’r pennawd yn ei enwi’n Ddafydd ap Gruffudd, ac mae’r gerdd yn olrhain ei linach drwy Owain a Madog at "
                    "Faredudd: tŷ brenhinol Powys, drwy Fadog ap Maredudd, brenin Powys hyd 1160. Mae’n ei alw’n ‘Dewrddreic "
                    "edeirnyawn’, yr arglwyddiaeth yn nyffryn Dyfrdwy uwchlaw Corwen a ddelid gan ddisgynyddion Madog."
                    + _L + "[[cite:gg-dwb-madog]]"),
    "goronwy": _w("Goronwy ab Ednyfed was a son of Ednyfed Fychan, the steward of Llywelyn the Great. Like his father he was "
                  "steward, distain, of Gwynedd, the first man of the court after the prince, serving Llywelyn ap Gruffudd. He "
                  "died in 1268." + _L + "[[cite:gs-dwb-ednyfed]]",
                  "Roedd Goronwy ab Ednyfed yn fab i Ednyfed Fychan, distain Llywelyn Fawr. Fel ei dad bu’n ddistain Gwynedd, "
                  "gŵr cyntaf y llys ar ôl y tywysog, yn gwasanaethu Llywelyn ap Gruffudd. Bu farw yn 1268." + _L + "[[cite:gs-dwb-ednyfed]]"),
    "hywelgor": _w("The heading names him Hywel ap Goronwy, and the poem calls him ‘uab goronwy’, son of Goronwy, and says that "
                   "Gwynedd mourns him. He may well have been a son of Goronwy ab Ednyfed, whose elegy Bleddyn made too, but "
                   "nothing more of him is recorded." + _C,
                   "Mae’r pennawd yn ei enwi’n Hywel ap Goronwy, ac mae’r gerdd yn ei alw’n ‘uab goronwy’ ac yn dweud bod Gwynedd "
                   "yn galaru amdano. Efallai mai mab i Oronwy ab Ednyfed ydoedd, y lluniodd Bleddyn ei farwnad yntau, ond ni "
                   "chofnodir dim mwy amdano." + _C),
    "gruffiorw": _w("The heading names him Gruffudd ap Iorwerth ap Maredudd of Môn, and the poem calls him ‘Gruffut hil maredut "
                    "hael’ and grieves for Môn without him, ‘gwae uon’. He is known only from these englynion: a nobleman of "
                    "Anglesey, brave in war and generous with gold." + _C,
                    "Mae’r pennawd yn ei enwi’n Ruffudd ap Iorwerth ap Maredudd o Fôn, ac mae’r gerdd yn ei alw’n ‘Gruffut hil "
                    "maredut hael’ ac yn galaru am Fôn hebddo, ‘gwae uon’. Fe’i hadwaenir o’r englynion hyn yn unig: uchelwr o "
                    "Fôn, dewr mewn rhyfel a hael ag aur." + _C),
    "benfras": _w("Dafydd Benfras, the son of Llywarch, was one of the greatest poets of the princes: he sang to Llywelyn the Great, "
                  "to his sons Dafydd and Gruffudd, and to the young Llywelyn ap Gruffudd, and died about the middle of the 1200s. "
                  "The poem calls him ‘vnmab llywarch’, the only son of Llywarch." + _C + "[[cite:gs-dwb-benfras]]",
                  "Roedd Dafydd Benfras, mab Llywarch, yn un o feirdd mwyaf y tywysogion: canodd i Lywelyn Fawr, i’w feibion "
                  "Dafydd a Gruffudd, ac i Lywelyn ap Gruffudd ifanc, a bu farw tua chanol y 1200au. Mae’r gerdd yn ei alw’n "
                  "‘vnmab llywarch’." + _C + "[[cite:gs-dwb-benfras]]"),
    "self": _w("This poem is the poet’s own: a marwysgafn, a deathbed poem, which the poets of the princes made for themselves as "
               "they felt death coming, asking God for forgiveness and a place in heaven. Meilyr Brydydd’s is the oldest; this is "
               "Bleddyn Fardd’s." + _C,
               "Cerdd y bardd ei hun yw hon: marwysgafn, cerdd ar wely angau, a luniai Beirdd y Tywysogion iddynt eu hunain wrth "
               "deimlo angau’n dod, gan ofyn i Dduw am faddeuant a lle yn y nef. Un Meilyr Brydydd yw’r hynaf; hon yw un "
               "Bleddyn Fardd." + _C),
    "hywelmad": _w("The heading names him Hywel ap Madog, and the poem calls him ‘Hywel am madawc’, son of Madog. Llygad Gŵr "
                   "sang for the house of Madog ap Gruffudd Maelor in Powys Fadog, so he may have been one of Madog’s sons, a "
                   "brother of Gruffudd ap Madog; nothing more of him is recorded." + _C,
                   "Mae’r pennawd yn ei enwi’n Hywel ap Madog, ac mae’r gerdd yn ei alw’n ‘Hywel am madawc’. Canai Llygad Gŵr i "
                   "dŷ Madog ap Gruffudd Maelor ym Mhowys Fadog, felly efallai ei fod yn un o feibion Madog, yn frawd i Ruffudd ap "
                   "Madog; ni chofnodir dim mwy amdano." + _C),
    "grcynan": _w("Gruffudd ap Cynan was a grandson of Owain Gwynedd, the son of Owain’s son Cynan. He held Meirionnydd and "
                  "Ardudwy and was a lord beside his cousin, the young Llywelyn the Great. He died in 1200 at the abbey of "
                  "Aberconwy, where he had taken the habit of a monk. He is not the king Gruffudd ap Cynan, Owain Gwynedd’s father."
                  + _L,
                  "Roedd Gruffudd ap Cynan yn ŵyr i Owain Gwynedd, yn fab i Gynan fab Owain. Daliai Feirionnydd ac Ardudwy, ac "
                  "roedd yn arglwydd ochr yn ochr â’i gefnder, Llywelyn Fawr ifanc. Bu farw yn 1200 yn abaty Aberconwy, lle "
                  "cymerasai abid mynach. Nid y brenin Gruffudd ap Cynan, tad Owain Gwynedd, ydyw." + _L),
    "friends": _w("The heading says Gruffudd ap Gwrgenau made these englynion for his companions, ‘oe Gedymeithon’. The poem names "
                  "Gwilym Ryfel, himself a poet of the princes, Griffri and Einion, and grieves that they are gone: friends and "
                  "fellow poets, mourned together." + _C,
                  "Mae’r pennawd yn dweud i Ruffudd ap Gwrgenau lunio’r englynion hyn i’w gyfeillion, ‘oe Gedymeithon’. Mae’r "
                  "gerdd yn enwi Gwilym Ryfel, un o Feirdd y Tywysogion ei hun, Griffri ac Einion, ac yn galaru eu bod wedi mynd: "
                  "cyfeillion a chyd-feirdd, wedi’u galaru ynghyd." + _C),
    "rhysgryg": _w("Rhys Gryg, Rhys the hoarse, was a son of the Lord Rhys. He held Ystrad Tywi and the castle of Dinefwr, fought "
                   "beside Llywelyn the Great in the wars of the 1210s and 1220s, and died in 1234. He was buried at St Davids."
                   + _L,
                   "Roedd Rhys Gryg yn fab i’r Arglwydd Rhys. Daliai Ystrad Tywi a chastell Dinefwr, ymladdodd ochr yn ochr â "
                   "Llywelyn Fawr yn rhyfeloedd y 1210au a’r 1220au, a bu farw yn 1234. Fe’i claddwyd yn Nhyddewi." + _L),
    "rhysieuanc": _w("Rhys Ieuanc, the young Rhys, was a son of Gruffudd ap Rhys and a grandson of the Lord Rhys. With his brother "
                     "Owain he won back much of Deheubarth, and from 1216 he held lands in Ceredigion and Ystrad Tywi, with his "
                     "court at Llanbadarn Fawr. He died in 1222 and was buried at Strata Florida." + _L,
                     "Roedd Rhys Ieuanc yn fab i Ruffudd ap Rhys ac yn ŵyr i’r Arglwydd Rhys. Gyda’i frawd Owain enillodd lawer "
                     "o’r Deheubarth yn ôl, ac o 1216 daliai diroedd yng Ngheredigion ac Ystrad Tywi, gyda’i lys yn Llanbadarn "
                     "Fawr. Bu farw yn 1222 ac fe’i claddwyd yn Ystrad Fflur." + _L),
    "poets": _w("This poem is for the poets themselves, and for the prince who judges between them. Phylip Brydydd speaks for the "
                "trained court poets, the ‘beirdd’, against the ‘goueird’, the lesser rhymers, and calls on Llywelyn of Gwynedd "
                "as the lord whose judgement is true." + _C,
                "Mae’r gerdd hon i’r beirdd eu hunain, ac i’r tywysog sy’n barnu rhyngddynt. Mae Phylip Brydydd yn siarad dros "
                "feirdd y llys, y ‘beird’, yn erbyn y ‘goueird’, ac yn galw ar Lywelyn o Wynedd yn arglwydd y mae ei farn yn "
                "gywir." + _C),
}

_POETS = {
    "bf": ("Bleddyn Fardd", "Bleddyn Fardd",
           "Bleddyn Fardd, Bleddyn the poet, sang in the second half of the 1200s for the house of Gwynedd and its men: Llywelyn "
           "ap Gruffudd and his brothers, the sons of Ednyfed Fychan, and lords in Môn, Powys and the south. His elegies for "
           "Llywelyn, Dafydd and Owain, made in 1282 and 1283, are among the last poems of the Poets of the Princes. He also "
           "mourned the poet Dafydd Benfras and made his own deathbed poem." + _C,
           "Canai Bleddyn Fardd yn ail hanner y 1200au i dŷ Gwynedd a’i wŷr: Llywelyn ap Gruffudd a’i frodyr, meibion Ednyfed "
           "Fychan, ac arglwyddi ym Môn, Powys a’r de. Mae ei farwnadau i Lywelyn, Dafydd ac Owain, a luniwyd yn 1282 a 1283, "
           "ymhlith cerddi olaf Beirdd y Tywysogion. Galarodd hefyd am y bardd Dafydd Benfras a lluniodd ei farwysgafn ei hun." + _C),
    "lg": _UPOETS["lg"],
    "gg": ("Gruffudd ap Gwrgenau", "Gruffudd ap Gwrgenau",
           "Gruffudd ap Gwrgenau sang about the year 1200. Two of his poems survive: an elegy for Gruffudd ap Cynan, grandson of "
           "Owain Gwynedd, which counts the sins of the world one by one, and englynion for his companions, among them the poet "
           "Gwilym Ryfel." + _C,
           "Canai Gruffudd ap Gwrgenau tua’r flwyddyn 1200. Mae dwy o’i gerddi wedi goroesi: marwnad i Ruffudd ap Cynan, ŵyr "
           "Owain Gwynedd, sy’n cyfrif pechodau’r byd fesul un, ac englynion i’w gyfeillion, yn eu plith y bardd Gwilym Ryfel." + _C),
    "pb": ("Phylip Brydydd", "Phylip Brydydd",
           "Phylip Brydydd, Phylip the poet, sang in the first half of the 1200s in Deheubarth, for Rhys Gryg and for Rhys "
           "Ieuanc. He is remembered most for a contest at Rhys Ieuanc’s court at Llanbadarn Fawr, where he stood for the trained "
           "court poets against the lesser rhymers, the ‘goueird’: two of his poems tell of it, and they are among the best "
           "witnesses to the order of poets in the age of the princes." + _C,
           "Canai Phylip Brydydd yn hanner cyntaf y 1200au yn y Deheubarth, i Rys Gryg ac i Rys Ieuanc. Fe’i cofir yn bennaf am "
           "ymryson yn llys Rhys Ieuanc yn Llanbadarn Fawr, lle safodd dros feirdd y llys yn erbyn y beirdd is, y ‘goueird’: "
           "mae dwy o’i gerddi’n sôn amdano, ac maent ymhlith y tystion gorau i urdd y beirdd yn oes y tywysogion." + _C),
}

_D = {"83": ("Made in 1283", "Fe’i lluniwyd yn 1283"), "82": ("Made about 1282", "Fe’i lluniwyd tua 1282"),
      "llyw": ("Made after December 1282", "Fe’i lluniwyd ar ôl Rhagfyr 1282"),
      "late": ("Made in the second half of the 1200s", "Fe’i lluniwyd yn ail hanner y 1200au"),
      "68": ("Made in 1268", "Fe’i lluniwyd yn 1268"),
      "mid": ("Made about the middle of the 1200s", "Fe’i lluniwyd tua chanol y 1200au"),
      "1200s": ("Made in the 1200s", "Fe’i lluniwyd yn y 1200au"),
      "1200": ("Made in 1200", "Fe’i lluniwyd yn 1200"), "c1200": ("Made about 1200", "Fe’i lluniwyd tua 1200"),
      "gryg": ("Made between 1216 and 1234", "Fe’i lluniwyd rhwng 1216 a 1234"),
      "ieu": ("Made between 1216 and 1222", "Fe’i lluniwyd rhwng 1216 a 1222"),
      "22": ("Made in 1222", "Fe’i lluniwyd yn 1222")}

_GOD = ("God", "Duw")
_LAG = "Llywelyn ap Gruffudd"
_DAF = "Dafydd ap Gruffudd"
# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "bleddyn-tri-meib-gruffudd": ("Bleddyn Fardd’s elegy for the three sons of Gruffudd", "Marwnad tri meib Gruffudd ab Llywelyn gan Bleddyn Fardd", "83", "Owain, Llywelyn and Dafydd, sons of Gruffudd ap Llywelyn", "Owain, Llywelyn a Dafydd, meibion Gruffudd ap Llywelyn", "sons", "bf",
        "Winter on the sea, Eryri bare and Enlli under the white waves: a poet who has lost three lords at once, Owain, Llywelyn and Dafydd.",
        "Gaeaf ar y môr, Eryri’n llwm ac Enlli dan y tonnau gwyn: bardd a gollodd dri arglwydd ar unwaith, Owain, Llywelyn a Dafydd.",
        "‘Neud amser gaeaf’, it is winter now, the poem opens, the sea at its palest, the snow on Eryri, the white waves high on the land of Enlli. ‘Neud wyf hoen hyboen heb arglwyti’, I am pale and pained without lords. ‘Trywyr a golleis’, I have lost three men, three rightful heirs, generous kinsmen of the line of Rhodri. Christ of the cross of light has made us sad; heavy was their anger in the fight, brave men who would not bow down to Ystrad Tywi.",
        "‘Neud amser gaeaf gwelwaf gweilgi’, mae’r gerdd yn agor, ‘Neud arllen aryen eryri weithyon / Neud vchel gwenndonn gwyndir enlli’. ‘Neud wyf hoen hyboen heb arglwyti’. ‘Trywyr a golleis tri dyledogyon / Brodoryon haelon o hil rodri’. ‘Rydrist yn gwnaeth crist croes oleuni’; roeddent yn ‘Gwyr hoedlwydyr gwyr hydyr eu gwrhydri’, ac ‘Ny edynt ystwng ystrad Tywi’.",
        "Then each brother in turn. ‘Ywein uab gruffut’, Owain son of Gruffudd, a horseman, an eagle no one could match for goodness. ‘Llywyawdyr llv kymry’, the leader of the host of the Welsh, ‘Llywelyn’, with his red blade. ‘Dauyt’, Dafydd, famous before he was struck down, with the ways of Drystan and a spear like Arthur’s at the fort of Benlli. ‘Dyurydet gwynet’, the grief of Gwynedd: they were dragons, and the poet says the three are as the sons of Llŷr. He prays to God, to Cybi, to Dewi and to Mary for them, and asks a place among the saints of the court of heaven.",
        "Yna pob brawd yn ei dro. ‘Ywein uab gruffut uut uynogi’, ‘Awytawc uarchawc’, ‘Eryr fraw’. ‘Llywyawdyr llv kymry hy y henwi / Llywelyn’, ‘Llafyngoch’. ‘Dauyt glod gynnyt gyn y dreghi’, gyda ‘Deuodeu drystan’ a ‘Gwaewddur ual arthur wrth gaer uenlli’. ‘Dyurydet gwynet gwae ni ry allad’: roeddent yn ddreigiau, ‘Uegys meibyon llyr’. Mae’n gweddïo ar Dduw, ‘y gybi ureinyawl’, ‘dewi’ a ‘Y ueir uawr gadeir’ drostynt, ac yn gofyn am le ‘Ym plith hartureint saint’.",
        ["llywelyn-ap-gruffudd", "dafydd-ap-gruffudd", "gruffudd-ap-llywelyn-fawr"], "g:place-ybere"),
    "bleddyn-dafydd-ap-gruffudd": ("Bleddyn Fardd’s englynion for Dafydd ap Gruffudd", "Englynion Bleddyn Fardd i Ddafydd ap Gruffudd", "83", _DAF, _DAF, "dafydd", "bf",
        "‘Och uab duw dy leas’: a chain of englynion of grief for the last prince to fight on, the pride of the Welsh, the woe of Môn and Arfon.",
        "‘Och uab duw dy leas’: cadwyn o englynion galar i’r tywysog olaf i ddal ati i ymladd, balchder y Cymry, gwae Môn ac Arfon.",
        "‘Vy arglwyt’, my lord, the englynion begin, famous and high; ‘Och uab duw dy leas’, O Son of God, that you were killed. The poet grieves for his golden gift, his fair bearing, his honour, the honour the Welsh longed for; sorrow has come on the Welsh ‘Am ddauyt’, for Dafydd, son of Gruffudd. ‘Och’, alas, the englynion cry again and again: tears have changed the colour of my cheeks; alas for ever, to death; ‘Och veir’, Mary, for my great loss.",
        "‘Vy arglwyt cludlwyt clod adas vchel / Och uab duw dy leas’, mae’r englynion yn dechrau. Mae’r bardd yn galaru ‘Am eurdawn’, ‘Am arddelw tec am vrddas’, ‘adas eiddunvryd kymry’; daeth tristwch ‘Am ddauyt’, ‘Ap Gruffut’. ‘Och’, medd yr englynion dro ar ôl tro: ‘Ry due lliw vyg gruddyeu’; ‘Och veith och vyth hyd angheu’; ‘Och veir am y mawreir meu’.",
        "From grief his breast is torn, ‘Val yt hyll tec erchyll tonn’, as a wave breaks; Dafydd was a golden pillar without fear. Before Dafydd was struck down he was strong as the line of Merfyn, with swift horses and gifts of clothing for his poets: a Rhydderch for giving, ‘Eur disserch rydderch roddyon’, with the aim of Llŷr and the arms of the great men of Môn. ‘Gwae von ac aruon’, woe to Môn and Arfon who have lost their ruler. The killing of the king is a great blow to me, the poet ends, and it has taken from him his lord, ‘arglwyt’.",
        "O alar mae ei fron yn hollti, ‘Val yt hyll tec erchyll tonn’; roedd Dafydd yn ‘Eur golofyn diofyn’. ‘Kyn no llat dauyt’ roedd yn ‘Nerthawclym mervynnyawn’, gyda ‘vreisc ueirch’ a ‘wiscoet’ i’w feirdd: ‘Eur disserch rydderch roddyon’, ‘Aruaeth llyr aryf mawrwyr mon’. ‘Gwae von ac aruon goruod kolli rwyf’. ‘Llat y ri ymi mawr o dramgwyt hwnn’, mae’r bardd yn gorffen, a dygodd oddi arno ei ‘arglwyt’.",
        ["dafydd-ap-gruffudd"], "g:trea-llywelyn-seal"),
    "bleddyn-marwnad-dafydd": ("Bleddyn Fardd’s awdl of mourning for Dafydd ap Gruffudd", "Marwnad Dafydd ap Gruffudd gan Bleddyn Fardd", "83", _DAF, _DAF, "dafydd", "bf",
        "‘Colleis chwech tyyrn’, I have lost six kings: an awdl for Dafydd, the last of Llywelyn’s line, in a long run of lines that begin ‘Gwr’, a man.",
        "‘Colleis chwech tyyrn’: awdl i Ddafydd, yr olaf o linach Llywelyn, mewn rhes hir o linellau’n dechrau â ‘Gwr’.",
        "‘Duw dy nawd’, God, your protection, the poem opens, from the fire of hell, and line after line describes that place, ‘Yny may’, where there is captivity and boiling and the depths of the earth. Then the grief: ‘Colleis a gereis’, I have lost the one I loved, kinsman and lord. ‘Colleis chwech tyyrn’, I have lost six kings, six eagles: Llywelyn and his children, generous kinsmen, cold their mourning. Last of them, the great scattering: ‘Dd.’, Dafydd, brave when he was struck down in bright armour.",
        "‘Duw dy nawd rac tlawd tan llachar vffern’, mae’r gerdd yn agor, ac mae llinell ar ôl llinell yn disgrifio’r lle hwnnw, ‘Yny may kethern’, ‘Yny may trallawt’, ‘Yny may perued dygned dayar’. Yna’r galar: ‘Colleis a gereis o gar ac arglwyd’. ‘Colleis chwech tyyrn kedyrn kytvar / Chwech eryr ketwyr’: ‘Llewelyn ay blant blayngar vrodoryon’, ‘oer eu galar’. Yr olaf ohonynt, ‘Diwethaf ym bu buduawr wasgar / Dd.’, ‘Dewr o was pan lias yn llassar arueu’.",
        "Then a long run of lines begins ‘Gwr’, a man: a man of fine laws, a man who reddened the spear around Aberteifi, a warlike king; a man proud of his shield; a man who left the birds feeding on the war-band, like the ravens of Owain, ‘Val kicvrein ywein’; a man like Cadwallon, ‘Gwr val kadwallawn’, fearless. ‘Llawhir oed ddauyd’, long-handed was Dafydd, with hosts. It ends with a prayer to the one who holds up heaven: ‘Gwawr gwerthuawr gwrthaw boet trugar’, may he be merciful to this precious lord.",
        "Yna mae rhes hir o linellau’n dechrau â ‘Gwr’: ‘Gwr harddeddyf’, ‘Gwr a wnayth a gwayw gwyar yn cochi / Ych aberteiui ri ryuelgar’; ‘Gwr bolch y daryan’; ‘Gwr a wnayth adaw adar ar gynrein / Val kicvrein ywein’; ‘Gwr val kadwallawn dawn diarchar’. ‘Llawhir oed ddauyd lluoed auar’. Mae’n gorffen â gweddi: ‘Gwr a gynnheil nef gwir oddef gwar / Gwawr gwerthuawr gwrthaw boet trugar’.",
        ["dafydd-ap-gruffudd", "llywelyn-ap-gruffudd"], "g:place-ybere"),
    "bleddyn-owain-ap-gruffudd": ("Bleddyn Fardd’s englynion for Owain ap Gruffudd", "Englynion Bleddyn Fardd i Owain ap Gruffudd", "82", "Owain Goch ap Gruffudd", "Owain Goch ap Gruffudd", "owain-goch", "bf",
        "Englynion of grief for Owain, the eldest brother, linked one to the next: a lord better than Nudd, a brave lion of the line of Cadwallon.",
        "Englynion galar i Owain, y brawd hynaf, wedi’u cysylltu y naill wrth y llall: arglwydd gwell na Nudd, llew dewr o linach Cadwallon.",
        "‘Dothyw am Oweyn’, it has come for Owain, the englynion begin, wise lord, and his loss: it is natural to let tears fall to the ground. There is great sadness in the world that the long cold covering lies on ‘ywein vap gruffut’, Owain son of Gruffudd. The lord of the red blade has gone to heaven; he was as generous as Nudd, and better than Nudd, ‘Gwell no nud’. ‘Gwael neut bed gwae vi nat byw’, it is a grave now, woe that he does not live.",
        "‘Dothyw am Oweyn doethwawr oe gollet / Gnawt gollwng deigyr hyd lawr’, mae’r englynion yn dechrau. ‘Mawr a dristyd byd bot hir orchud oer / Ar ywein vap gruffut’. ‘Nef neud ethyw llyw llafynrud’; roedd yn ‘Ner niver naw haelder nud’, ac yn ‘Gwell no nud’. ‘Gwael neut bed gwae vi nat byw’.",
        "The englynion run in a chain, each picking up a word from the one before, ‘byw … Nyt byw’, ‘nef … Gwlat nef’. God has taken him home, ‘Ry due duw oe gartref’, to the land of heaven. He was a brave lion of the line of Cadwallon, ‘Glew lew o lin Gadwallawn’: and now that he is not living, ‘ba wnawn’, what shall we do? Death took him cruelly; no one saw such wealth given, nor such a wrong. It is heavy to lose a lord, ‘Trwm golli arglwyd’, and the englynion end with his name: ‘Aerwalch awydvalch ywein’, Owain, the eager, proud hawk of battle.",
        "Mae’r englynion yn rhedeg yn gadwyn, pob un yn codi gair o’r un o’i flaen, ‘byw … Nyt byw’, ‘nef … Gwlat nef’. ‘Ry due duw oe gartref’, i ‘wlat nef’. Roedd yn ‘Glew lew o lin Gadwallawn’: a chan nad yw’n fyw, ‘Glyw lyw ganyt byw ba wnawn’. ‘Noc a wnaeth agheu aghyffret avael’; ‘Ny weles uolud am get / Ny weleis dreis gyn diymet’. ‘Trwm golli arglwyd’, ac mae’r englynion yn gorffen â’i enw: ‘Aerwalch awydvalch ywein’.",
        ["gruffudd-ap-llywelyn-fawr", "llywelyn-ap-gruffudd"], "g:place-dolbadarn"),
    "bleddyn-owain-goch": ("Bleddyn Fardd’s awdl of mourning for Owain Goch", "Awdl farwnad Bleddyn Fardd i Owain Goch", "82", "Owain Goch ap Gruffudd", "Owain Goch ap Gruffudd", "owain-goch", "bf",
        "Death comes to every lord, as it came through Eve’s apple; and the poet weeps for Owain, heir of Aberffraw, of the line of Gruffudd, Owain Gwynedd and Bleddyn.",
        "Daw angau i bob arglwydd, fel y daeth drwy afal Efa; ac mae’r bardd yn wylo am Owain, etifedd Aberffraw, o linach Gruffudd, Owain Gwynedd a Bleddyn.",
        "The awdl opens with the way death came into the world: through Eve and the apple, ‘Aual bu dechryn dechreu arnaw’, the apple was the first of the fear. ‘Agheu pob rieu diheu y daw’, death surely comes to every lord. Without Owain the poet’s life is harsh: ‘Am ywein’, for Owain, the hawk, the generous one, it is right to weep; for the eagle of warriors of the line of Merfyn, ‘Mor digllawn digrawn deigyr yn syrthyaw’, how fast and full the tears fall.",
        "Mae’r awdl yn agor â’r ffordd y daeth angau i’r byd: ‘Yg draa eua a vu vraw y dyn / Aual bu dechryn dechreu arnaw’. ‘Agheu pob rieu diheu y daw’. Heb Owain mae bywyd y bardd yn galed: ‘Aghadyr yw uy myw uy mod hebdaw’. ‘Am ywein gyfyrgein’, ‘Am aerwalch haelualch hawt yw wylaw’, ‘Am eryr kedwyr kyduraw meruynyawn / Mor digllawn digrawn deigyr yn syrthyaw’.",
        "Then his line, each line beginning ‘Hil’, of the line of: ‘Hil gruffut’, of Gruffudd of the red spear; ‘Haeluab llywelyn llyw Aberfraw’, generous son of Llywelyn, ruler of Aberffraw; of Iorwerth, of ‘ywein gwynet’, Owain Gwynedd, of Madog and Maredudd, of Bleddyn. Then lines beginning ‘Hir’, long: long is the grief, long the longing, ‘Hiraeth’, to see him laid low. His poets were splendid in praising him, and it ends: ‘Haeluab rad y tad ae due attaw’, the generous son of grace, whom the Father has taken to himself.",
        "Yna ei linach, pob llinell yn dechrau â ‘Hil’: ‘Hil gruffut waew rut rotuawr eurllaw’; ‘Haeluab llywelyn llyw Aberfraw’; ‘Hil yoruerth’, ‘Hil ywein gwynet’, ‘Hil madawc’, ‘Hil maredut’, ‘Hil eduynt bletynt’. Yna llinellau’n dechrau â ‘Hir’: ‘Hirgwyn’, ‘Hir darpar galar’, ‘Hiraeth am gwalaeth’. ‘Heirt oet y uilueirt uolyant itaw’, ac mae’n gorffen: ‘Haeluab rad y tad ae due attaw’.",
        ["gruffudd-ap-llywelyn-fawr", "owain-gwynedd"], "g:place-dolbadarn"),
    "bleddyn-marwnad-llywelyn": ("Bleddyn Fardd’s elegy for Llywelyn ap Gruffudd", "Marwnad Llywelyn ap Gruffudd gan Bleddyn Fardd", "llyw", _LAG, _LAG, "lag", "bf",
        "‘Gwr a las drosom’, a man who was killed for us: the elegy for the last prince, the best of the Welsh, famous from the Taff to Porth Wygyr.",
        "‘Gwr a las drosom’: y farwnad i’r tywysog olaf, y gorau o’r Cymry, enwog o Daf hyd Borth Wygyr.",
        "‘Crist vawr arglwyt’, great Christ, Lord, the poem opens: the poet asks for grace, and thinks of Christ who bore the deepest pain for mankind, who came into the world to free Adam and his people from the prison of hell. Then: ‘Kolles kymry vawr gwawr gwreitaf’, great Wales has lost its bravest lord. ‘Gwreitlyw nyd byw ba wnaf oe golled’, the brave ruler does not live; what shall I do at his loss?",
        "‘Crist vawr arglwyt rwyt rad a archaf’, mae’r gerdd yn agor: mae’r bardd yn gofyn am ras, ac yn meddwl am Grist ‘A porthes y ddelw ddolur ddyknaf’, a ddaeth i’r byd i ryddhau Adda a’i bobl ‘yn vffern gethern gaethaf’. Yna: ‘Kolles kymry vawr gwawr gwreitaf’. ‘Gwreitlyw nyd byw ba wnaf oe golled’.",
        "Then the line that has made the poem famous: ‘Gwr a las drosom gwr oet drossaf’, a man who was killed for us, a man who was most for us; ‘Gwr oet dros gymry’, a man who was for the Welsh. Line after line begins ‘Gwr’: a man who would not flee, a man strong in attacking the host, a son of Gruffudd as generous as Nudd and Mordaf, a man like Priam of Troy, ‘Gwr gwaewrut gwr prut uegys priaf’, a worthy king. His fame went as far as the sun goes; he was the best of the men of Môn, as far as Caerleon, ‘Hyd yg caer llion’, as far as the Taff, and the eagle as far as Porth Wygyr. The man who took on himself the death of the five ages, ‘Agheu dros bymhoes’, may he take my lord into the share of his great mercy.",
        "Yna’r llinell sydd wedi gwneud y gerdd yn enwog: ‘Gwr a las drosom gwr oet drossaf / Gwr oet dros gymry hy y henwaf’. Mae llinell ar ôl llinell yn dechrau â ‘Gwr’: ‘Gwr ny garei ffo’, ‘Gwr gwrt yn kyrchu llu’, ‘Gwreituab gruffut’ ‘Yn deddyfeu mawrdec nut a mordaf’, ‘Gwr gwaewrut gwr prut uegys priaf’, ‘Gwr gwiw yn vrenhin’. Aeth ei glod ‘Hyd yd gertei yr heul’; roedd yn ‘detholaf o uon / Hyd yg caer llion’, ‘ger teruyn taf’, ac yn eryr ‘Hyd ym porth wegyr’. ‘Y gwr a gymyrth eghyrth yghaf / Agheu dros bymhoes’, boed iddo gymryd ‘uy rwyf’ ‘Yn rann trugaret vawret vwyhaf’.",
        ["llywelyn-ap-gruffudd"], "g:place-cilmeri"),
    "bleddyn-rhys-ap-maredudd": ("Bleddyn Fardd’s awdl to Rhys ap Maredudd", "Awdl Bleddyn Fardd i Rys ap Maredudd", "late", "Rhys ap Maredudd of Dryslwyn", "Rhys ap Maredudd o’r Dryslwyn", "rhysmar", "bf",
        "Praise for the lord of Ystrad Tywi, in lines that begin ‘Tyyrn’, king: the eagle of Carmarthen, as brave as Peredur and Arthur.",
        "Mawl i arglwydd Ystrad Tywi, mewn llinellau sy’n dechrau â ‘Tyyrn’: eryr Caerfyrddin, mor ddewr â Pheredur ac Arthur.",
        "‘Ardwyreaf naf’, I will exalt a lord, the poem opens, a strengthener of kings. Then line after line begins ‘Tyyrn’ or ‘Teyrn’, king: a king generous of hand, a kingdom fit for him, a mighty king above the vale of the Tywi, ‘tros ystrat tywy’, a king who shelters guests, a king in iron, proud in his fine clothes. He is ‘Ayruab maredud’, the battle-son of Maredudd, red his attack, and ‘Eryr caer vyrddin’, the eagle of Carmarthen.",
        "‘Ardwyreaf naf neirthyat tyyrnet’, mae’r gerdd yn agor. Yna mae llinell ar ôl llinell yn dechrau â ‘Tyyrn’ neu ‘Teyrn’: ‘Tyyrnvud llaw rodyat’, ‘Tyyrnas addas iddaw boed mat’, ‘Tyyrnwawr trawsuawr tros ystrat tywy’, ‘Tyyrnwyr lochi gwesti gwastat’, ‘Teyrn yn heyrn yn hard wisgat balch’. Mae’n ‘Ayruab maredud rud e ruat’, ac yn ‘Eryr caer vyrddin vyddin veiddyat’.",
        "He fights like Peredur, ‘Aruot peredur’, a knight in battle, the arms of Britain scattering scarlet; his shield blazes with fire and his spear is swift. ‘Aesgur val Arthur’, a shield-breaker like Arthur. The poet’s love for him is plain from his own tongue, and he wishes Rhys a wise end, a share in the mercy and grace of the Trinity, free of sin. It ends: ‘Dewrddreic deheubarth’, brave dragon of Deheubarth, ‘Dawn adlam dinam duw am danat’, may God’s gift be a home without flaw around you.",
        "Mae’n ymladd fel ‘Aruot peredur’, yn ‘cadyr uarchawc cat’, ‘Aryf prydein ysgein ysgarlat wasgar’; mae ei ‘Ysgwyt tan llachar’ a’i ‘Esgut waew’. ‘Aesgur val Arthur’. Mae cariad y bardd ato’n amlwg ‘Om tavawt’, ac mae’n dymuno iddo ‘Ys bo dy orffen gymhen’, ‘Yn ran drugared yn rat y drindawt / Yn ryd oth bechawt’. Mae’n gorffen: ‘Dewrddreic deheubarth’, ‘Dawn adlam dinam duw am danat’.",
        ["rhys-gryg", "yr-arglwydd-rhys"], "g:place-dinefwr"),
    "bleddyn-dafydd-ap-gruffudd-powys": ("Bleddyn Fardd’s elegy for Dafydd ap Gruffudd of Edeirnion", "Marwnad Dafydd ap Gruffudd o Edeirnion gan Bleddyn Fardd", "late", "Dafydd ap Gruffudd of Edeirnion", "Dafydd ap Gruffudd o Edeirnion", "edeirnion", "bf",
        "God has taken a lord of Edeirnion: an elegy in a long run of lines that begin ‘Gwr’, for a man as brave as Bedwyr.",
        "Mae Duw wedi cymryd arglwydd o Edeirnion: marwnad mewn rhes hir o linellau’n dechrau â ‘Gwr’, i ŵr mor ddewr â Bedwyr.",
        "‘Duw a ddwc ataw’, God has taken to himself, the poem opens, the generous one from the world below: ‘Dewrddreic edeirnyawn’, the brave dragon of Edeirnion, rich in strength. It is no easy thing, our grief, now he has gone to his earth; the longing will last until Judgement Day. ‘Dd ab gruffud’, Dafydd son of Gruffudd, ‘Vab ywein … Vab madawc … Vab maredud’, son of Owain, son of Madog, son of Maredudd: the poem names his forefathers one by one.",
        "‘Duw a ddwc ataw bud waelaw byt’, mae’r gerdd yn agor: ‘Dewrddreic edeirnyawn gadernyt frwythlawn’. ‘Nyt hawd am yn kawd kan aeth oe dymyr’; ‘Hyt vrawt herw ddevawt hiraeth’. ‘Dd ab gruffud grym gythrud gryt / Vab ywein virein vawr syberwyt / Vab madawc … Vab maredud’: mae’r gerdd yn enwi ei hynafiaid fesul un.",
        "Then line after line begins ‘Gwr’, a man: a man with a true spear, a man with bright arms, a man of wealth quick to the host; ‘Gwr balch yn eurgalch’, a man proud in gilded armour; ‘Gwr bolch y daryan dewr wryt bedwyr’, a man with a battered shield and the courage of Bedwyr; a man whose court was open to guests. ‘Gwr am gwnayth hirayth’, a man who has left me long longing. It ends with a prayer to God to place Dafydd ‘yn lle diwyt’, in a faithful place, where the One and the Three are, the Son, the Father and the fair Spirit.",
        "Yna mae llinell ar ôl llinell yn dechrau â ‘Gwr’: ‘Gwr kyvriw e wayw’, ‘Gwr goleu e arveu’, ‘Gwr golut esgut’; ‘Gwr balch yn eurgalch ayrgwn waytlyt’; ‘Gwr bolch y daryan dewr wryt bedwyr’; ‘Gwr kygyrch e lys’. ‘Gwr am gwnayth hirayth hirhyt’. Mae’n gorffen â gweddi ar Dduw: ‘Llehav dd yn lle diwyt / Lle may'r vn ar tri’, ‘Lle may'r mab ar tat ar tec ysbryt’.",
        ["madog-ap-maredudd"], "g:place-llangollen"),
    "bleddyn-goronwy-ab-ednyfed": ("Bleddyn Fardd’s elegy for Goronwy ab Ednyfed", "Marwnad Goronwy ab Ednyfed gan Bleddyn Fardd", "68", "Goronwy ab Ednyfed", "Goronwy ab Ednyfed", "goronwy", "bf",
        "Englynion for the steward of Gwynedd, son of Ednyfed Fychan: a lion of a noble line, wise in speech, a fortress in battle.",
        "Englynion i ddistain Gwynedd, mab Ednyfed Fychan: llew o linach fonheddig, doeth ei ymadrodd, caer yn y frwydr.",
        "‘Kolli goronwy’, the loss of Goronwy, the englynion begin, a man without fault, the dread of the host with his blade. He was a generous lion of a noble line, ‘Llew hael or llin wehelyth’, and his loss is a grief that will be told for ever. ‘Byth am walch’, for ever for the hawk: the poet links each englyn to the next. He was a pillar of wealth, a hero, an eagle, brave and wise, golden and loving.",
        "‘Kolli goronwy gwr diemyth vu / Gorofyn llu llafyn dilyth’, mae’r englynion yn dechrau. Roedd yn ‘Llew hael or llin wehelyth’, ac mae ei golli’n alar ‘vyth’. ‘Byth am walch rwydvalch ryndoeth’: mae’r bardd yn cysylltu pob englyn â’r nesaf. Roedd yn ‘golofyn kyuoeth’, yn ‘Arwr’, yn ‘eryr ddewrdoeth’, yn ‘Eurwawr karueddvawr koeth’.",
        "In foreign lands he was brave with his host; he was a fortress, ‘Dinas’, quick in the attack. ‘Bu aruthyr’, he was terrible in the onset of battle, ‘Traws haeluab ednyued’, the strong, generous son of Ednyfed; faithful and true with his gifts. ‘Kedawl oronwy’, generous Goronwy, wise in speech, the friend of song; and the englynion end: ‘Keissyaw bot hebdaw nyt hawd’, it is not easy to try to be without him.",
        "Mewn ‘llu arallwlad’ roedd yn ‘Dewrgoeth’; roedd yn ‘Dinas esbyd gyd gyrchu’. ‘Bu aruthyr gwythruthyr yn nyd gweithret trin / Traws haeluab ednyued’; ‘Byd wir bud gywir am get’. ‘Kedawl oronwy’, ‘kwbyldoeth ymadrawd’; ac mae’r englynion yn gorffen: ‘Keissyaw bot hebdaw nyt hawd’.",
        ["ednyfed-fychan", "llywelyn-ap-gruffudd"], "g:place-menai"),
    "bleddyn-hywel-ap-goronwy": ("Bleddyn Fardd’s elegy for Hywel ap Goronwy", "Marwnad Hywel ap Goronwy gan Bleddyn Fardd", "late", "Hywel ap Goronwy", "Hywel ap Goronwy", "hywelgor", "bf",
        "Englynion for a son of Goronwy: a red-bladed lion, generous as Nudd, and lines that begin ‘Oet’, he was, as the poet counts what Gwynedd has lost.",
        "Englynion i fab Goronwy: llew â llafn coch, hael fel Nudd, a llinellau’n dechrau ag ‘Oet’ wrth i’r bardd gyfrif yr hyn a gollodd Gwynedd.",
        "‘Rym goreu agheu’, death has done me harm, the englynion begin, for the strong son of Goronwy, ‘uab goronwy’; God has given me a share of longing. Who would give away the sea as he did? His fame was in every land; he was as generous as Nudd, ‘Rut val nut’. He was the leader of a great host, of a line of wise, generous and gentle men; ‘Llew llavyngroch kledyfgoch clod’, a lion with a red blade and a red sword.",
        "‘Rym goreu agheu anghen ordwy dreis / Am draws uab goronwy’, mae’r englynion yn dechrau; ‘Rym dirwnaeth rann hiraeth rwy’. ‘Pwy y roddei vor a orwu e glod’? Roedd ei glod ‘Ym pob gwlad’; roedd yn ‘Rut val nut rotvawr vut vu’. Roedd o ‘Hil doethyon hael tiryon tec’; ‘Llew llavyngroch kledyfgoch clod’.",
        "Hywel, ‘hywel’, is named, an eagle of the hosts, a golden shield in battle. Then a run of lines begins ‘Oet’, he was: he was terrible in the charge of war, he was generous; ‘Oet glew oet llew’, he was brave, he was a lion; he was fair and kind, Hywel. Now he lies in the earth, ‘Nyd vy mot nas gwelwn’, it is not my will that I should not see him. ‘Gwae wynet hir orwet hwnn’, woe to Gwynedd that he lies so long; death has taken him and left the poet in anger and want.",
        "Enwir ‘hywel’, ‘Eryr triuawr aryf toruoet’, ‘eur ysgwyd’. Yna mae rhes o linellau’n dechrau ag ‘Oet’: ‘Oet gleifruthyr aruthyr aryf ryuel oet hael’; ‘Oet glew oet llew’; ‘Oet glwys digart hart hywel’. Yn awr mae ‘Gwar hywel vchel’ yn y pridd: ‘Nyd vy mot nas gwelwn’. ‘Gwae wynet hir orwet hwnn’; ‘Hwn oet draws gyghaws ac angeu ae dvc / Dic am gwnaeth ac eisseu’.",
        [], "g:place-aberffraw"),
    "bleddyn-gruffudd-ap-iorwerth": ("Bleddyn Fardd’s englynion for Gruffudd ap Iorwerth of Môn", "Englynion Bleddyn Fardd i Ruffudd ap Iorwerth o Fôn", "late", "Gruffudd ap Iorwerth ap Maredudd of Môn", "Gruffudd ap Iorwerth ap Maredudd o Fôn", "gruffiorw", "bf",
        "Gravel and earth over a brave man’s cheeks: englynion for a nobleman of Môn, generous with gold, a dragon in war like Drystan.",
        "Graean a phridd dros ruddiau gŵr dewr: englynion i uchelwr o Fôn, hael ag aur, draig mewn rhyfel fel Drystan.",
        "‘Gro a gut deurut dewrwas’, gravel and earth cover the cheeks of a brave young man, the englynion begin; his death is a loss, though he won great fame. He was a mighty dragon of battle, ‘Gruffut hil maredut hael’, Gruffudd of the line of generous Maredudd. Death came to him, and the news was hard to hear: ‘Gwawr dragon gwae uon y uod’, a lord and dragon, woe to Môn that it is so, to be without a fine hawk like Drystan, ‘kynhebyc drystan’.",
        "‘Gro a gut deurut dewrwas gwael y varw’, mae’r englynion yn dechrau. Roedd yn ‘aerddreic’, yn ‘Gruffut hil maredut hael’. Daeth angau iddo, ac roedd yn ‘achweddyl’ caled ei glywed: ‘Gwawr dragon gwae uon y uod / Bod heb walch keinvalch kynhebyc drystan’.",
        "Line after line begins ‘Oet’, he was: he was the breaker of the press when the people crowded, he was a generous giver of gold, he was a strong dragon at the head of the hunt, a help in battle. ‘Ayr uab ioruerth’, the battle-son of Iorwerth, was great in war. Tears will not let the poet play; ‘Gruffut y maengut y mae’, Gruffudd lies under a stone, a Welshman without fault, with the ways of Dunod son of Pabo. It ends: ‘Llew prut neud llawn prit a gro’, the wise lion, now earth and gravel are full of him.",
        "Mae llinell ar ôl llinell yn dechrau ag ‘Oet’: ‘Oet plyc dwyn terrwyn yny tyrrei bobyl’, ‘Oet dilyuyn eur a dalei’, ‘Oet kadarn dreic benn eic berth’, ‘Oet ked gynnyt kad gannerth’. Roedd ‘ayr uab ioruerth yn ryuel’. ‘Nym gad deigyr y warae’; ‘Gruffut y maengut y mae / Lle y mae argae ar gymro dinam’, gyda ‘Detyf dunawd ap pabo’. Mae’n gorffen: ‘Llew prut neud llawn prit a gro’.",
        [], "g:holy-penmon"),
    "bleddyn-dafydd-benfras": ("Bleddyn Fardd’s elegy for Dafydd Benfras", "Marwnad Dafydd Benfras gan Bleddyn Fardd", "mid", "Dafydd Benfras", "Dafydd Benfras", "benfras", "bf",
        "A poet mourns a poet: the nobles of Gwynedd are falling, and Dafydd Benfras, the only son of Llywarch, is gone.",
        "Bardd yn galaru am fardd: mae uchelwyr Gwynedd yn darfod, ac mae Dafydd Benfras, unig fab Llywarch, wedi mynd.",
        "‘Mae gwyrda gwynet’, where are the noblemen of Gwynedd, the englynion begin: woe to us for their want, they are dying; every pair of people is hard to lose, every hour is pain. He was a gentle friend, the poet says, his song fresh in our memory, and now the longing is daily. ‘Oet cwyn dwyn difefyl dauyt’, the taking of faultless Dafydd is a lament. While Dafydd lived, he was strong in his labour, generous and steadfast in the struggle, wise without anger.",
        "‘Mae gwyrda gwynet gwae ni yr eissywed / Yssywaeth yn treghi’, mae’r englynion yn dechrau; ‘Pob deu pobyl dygyn eu colli’. ‘Oet tringar an car cof newyt an peir’, ac yn awr ‘Perygyl hiraeth peunyt’. ‘Oet cwyn dwyn difefyl dauyt’. ‘Tra vu ddyt davyt’, ‘Oet cadarn y gynnif / Oet kedawl oet cadyr yg gnif’.",
        "‘Trist wyf’, I am sad, the poet says: ‘Traws dauyt lawryt ry las’, strong Dafydd, generous of hand, is dead. ‘Lias vnmab llywarch’, the only son of Llywarch is dead, a lion of grip, a gentle and generous man, a true friend who will not be seen again. How sad that the generous one should go to the bed of the grave; the precious floor of the church covers him. Woe without play, bitter lament: ‘Eithyr gwynet ymet y mae’, he lies in the grave beyond Gwynedd.",
        "‘Trist wyf treis Duw ry gallas / Traws dauyt lawryt ry las’. ‘Lias vnmab llywarch llew afael yn reid’, ‘Car coeth doeth’, ‘Cywir nas gwelir’. ‘Mor wael myned hael’ i’r ‘gwely manro’; mae ‘Llawr gwerthvawr llan ae gortho’. ‘Trist achwetyl heb warae’, ‘gwynuan chwerw’: ‘Eithyr gwynet ymet y mae’.",
        [], "g:trea-red-book"),
    "bleddyn-marwysgafn": ("Bleddyn Fardd’s deathbed poem", "Marwysgafn Bleddyn Fardd", "late", *_GOD, "self", "bf",
        "The poet’s own marwysgafn: before he leaves this dreamlike world for the churchyard, he asks God to keep him from the fire of hell.",
        "Marwysgafn y bardd ei hun: cyn gadael y byd breuddwydiol hwn am y fynwent, mae’n gofyn i Dduw ei gadw rhag tân uffern.",
        "‘Erbyn vi vy ri’, receive me, my King, the poem opens, ruler of the baptised, with the honour of the high saints and the privilege of a king. You received the souls from the cruel hands of the devil, and you redeemed the five ages by the bloody cross. ‘Arglwyd dat’, Lord Father, do not let me go to the fire of hell, and line after line describes it: ‘Yny may’, where there is great pain without end, where there is the great loss of the dying soul, where there is pain every day.",
        "‘Erbyn vi vy ri rwyf bedydyawl / Erbarch vchelseint breint brenhinyawl’, mae’r gerdd yn agor. ‘Erbynneist keueist kyuawl eneideu / Yr agheu gethreu y gan gythrawl’; ‘Erbynyat pym oes o groes greuawl’. ‘Arglwyd dat nam gat gyllestrigawl dan’, ac mae llinell ar ôl llinell yn ei ddisgrifio: ‘Yny may mawrway heb ymeiryawl’, ‘Yny may mawrwall eneit marwawl’, ‘Yny may peunyd poen angerddawl’.",
        "‘Kyn mynet o'r byd bryd breuddwydawl’, before I leave this world of dreams, the poet says, for the fair churchyard, the land of bodies, before my end may I make my confession to God; before it overtakes me may I be at prayer. Since you nursed a royal King, he says to Mary, and since your word is victorious, ‘Gwna dan gof yrof eiryawl ym dangnef’, remember me and pray for my peace, in the kingdom of heaven, the Lord of the spirit.",
        "‘Kyn mynet o'r byd bryd breuddwydawl / Kein vynwent brouent bro gorfforawl’, ‘Kyn maynved diwed bwyf dwywawl gyffes / Kyn nom goddiwes bwyf gweddiawl’. Wrth Fair mae’n dweud: ‘Kan gwneuthost veithrin brenhin breinyawl / Kan gwneir yr dy eir veir vuddugawl / Gwna dan gof yrof eiryawl ym dangnef / Yn teyrnas nef naf ysprydawl’.",
        [], "g:holy-bangor"),
    "llygad-gwr-hywel-ap-madog": ("Llygad Gŵr’s elegy for Hywel ap Madog", "Marwnad Hywel ap Madog gan Lygad Gŵr", "1200s", "Hywel ap Madog", "Hywel ap Madog", "hywelmad", "lg",
        "A long cry of grief, line after line beginning ‘Och’, alas: for a lord whose court was open to all, whose spear was red as blood in the wind.",
        "Cri hir o alar, llinell ar ôl llinell yn dechrau ag ‘Och’: am arglwydd yr oedd ei lys yn agored i bawb, a’i waywffon yn goch fel gwaed yn y gwynt.",
        "‘Gwae ui duw or diruawr golled’, woe to me, God, for the great loss, the poem opens; it cannot be mended. A lord of a golden court has died, a hawk of courage, whose hawks walked proudly. ‘Hywel am madawc’, Hywel son of Madog, is not well laid in the bosom of the earth. It is long, for ever, to be without him; his court was easy to reach, with its mead-horns and its welcome, and may he be at the right hand of the Son of God, finding the gate of heaven open.",
        "‘Gwae ui duw or diruawr golled / Ry golleisy nym gellir gwared’, mae’r gerdd yn agor. Bu farw arglwydd ‘eurglawr trefred’, ‘Gwalch gwrawl gwrhyd’. ‘Hywel am madawc ny mad doded / Y mywn mynwes llawr’. ‘Hir yw byth bellach belled bod hebdaw’; ‘Hygyrch oet y lys’, ‘Ae uetgyrn kyfyved’, a ‘Ar deheu mab duw bo y dyghed ef / Drwy gaffael porth nef yn agored’.",
        "Christ has made us sad, the poet says, and the grief is open, not hidden. His spear was red as blood in the wind, ‘Ae bar oet gwaedliw ual gwaed awel’. Then the cry: line after line begins ‘Och’, alas: ‘Och am rwyf’, alas for the ruler; ‘Och am arglwyt’, alas for the lord; ‘Och ueith byth bellach ny dychwel’, alas, for ever now he will not return; ‘Och pa wneir och ueir och uihagel’, alas, what will be done, Mary, Michael? It ends with a prayer that Hywel may go with honour into heaven, ‘ar nef yt el’.",
        "‘Trist yn gorug Crist’, medd y bardd, ac mae’r galar yn ‘Treis dirgwyn ac nyd treis dirgel’. ‘Ae bar oet gwaedliw ual gwaed awel’. Yna’r gri: mae llinell ar ôl llinell yn dechrau ag ‘Och’: ‘Och am rwyf aer glwyf’, ‘Och am arglwyt rwyt’, ‘Och ueith byth bellach ny dychwel’, ‘Och pa wneir och ueir och uihagel / Och hyd attad duw yr dwyn hywel’. Mae’n gorffen â gweddi: ‘Yn barchussaf naf ar nef yt el’.",
        ["madog-ap-gruffudd-maelor"], "g:place-llangollen"),
    "gruffudd-ap-gwrgenau-gruffudd-ap-cynan": ("Gruffudd ap Gwrgenau’s elegy for Gruffudd ap Cynan: the ten evils", "Marwnad Gruffudd ap Cynan gan Ruffudd ap Gwrgenau", "1200", "Gruffudd ap Cynan ab Owain Gwynedd", "Gruffudd ap Cynan ab Owain Gwynedd", "grcynan", "gg",
        "The God who keeps the moon in her fullness, ten evils of the world counted one by one, and a lord of the line of Owain Gwynedd mourned.",
        "Y Duw sy’n cynnal y lloer yn ei llawnder, deg drwg y byd wedi’u cyfrif fesul un, a galar am arglwydd o linach Owain Gwynedd.",
        "‘Gwr a gynneil y lloer yny llawnwet’, the One who keeps the moon in her fullness, the poem opens, who makes the sun shine in its court, may he bring us at our end into mercy. Then the poet counts the evils of the world: the first is our wicked life; ‘Eil drwc’, the second, our foul bed; ‘Trydyt twyll’, the third, deceit; the fourth and fifth; ‘Chweched’, the sixth, the love of gold and the glory of the world; ‘Seithued’, the seventh, proud words; ‘Wythued yw llat’, the eighth is killing, red blades and corpses for the ravens; the ninth, the thief who cannot look at Christ on the cross; ‘Decued’, the tenth, the wildness of the wild.",
        "‘Gwr a gynneil y lloer yny llawnwet’, mae’r gerdd yn agor, ‘Llewychedic heul yny gynted’, ‘Ac ynteu an dwc on diwet / Oe dyg trigyant yn drugaret’. Yna mae’r bardd yn cyfrif drygau’r byd: ‘Drwg yw ynn dryked an buchet’; ‘Eil drwc’; ‘Trydyt twyll’; ‘Pedweryt’ a ‘pymhed’; ‘Chweched am galed amgelet am eur’; ‘Seithued’, ‘Geir syberw’; ‘Wythued yw llat a llafneu cochwet / Kelein a chathyl brein’; ‘Nawued … Lleidyr na all edrych crist yn y grocwet’; ‘Decued anwaraed’.",
        "God will come to his judgement seat; death is a robber over every army. Then the lord: ‘O Ruffut gwaewrut’, from Gruffudd of the red spear I had joy, he gave me gold and horses; ‘Hil kynan’, of the line of Cynan, ‘hil ywein gwynet’, of the line of Owain Gwynedd, of the line of Madog. Poets were never poor among his kin. The poet has parted from a man who is no more; to part the living and the dead is cruel. No one lives to a hundred and fifty years, and the poet ends praying God not to be narrow with him at the great gathering.",
        "‘Duw a uynn dyuod yw orset’; ‘Treisswr yw agheu ar bob trosset’. Yna’r arglwydd: ‘O Ruffut gwaewrut goruolet ym ken / Am kynnygyws eur a meirch hywet’; ‘Hil kynan erwan erwydet / Hael y wan hil ywein gwynet / Hil madawc’. ‘Ny bu oesdlawd beirt oe ystlynet’. ‘Ysgar byw a marw garw argywet’. ‘Ny byt kyuoed pawb pymcan mlynet’, ac mae’r bardd yn gorffen: ‘Ny bo kyuyg duw ym kyuet yg kyuawr’.",
        ["owain-gwynedd"], "g:place-conwy"),
    "gruffudd-ap-gwrgenau-englynion": ("Gruffudd ap Gwrgenau’s englynion for his companions", "Englynion Gruffudd ap Gwrgenau i’w gyfeillion", "c1200", "his companions, Gwilym Ryfel, Griffri and Einion", "ei gyfeillion, Gwilym Ryfel, Griffri ac Einion", "friends", "gg",
        "Long tears for dead friends: the red bed of Gwilym Ryfel, Griffri gone, Einion dead, and nothing is good any more.",
        "Dagrau hir am gyfeillion marw: gwely coch Gwilym Ryfel, Griffri wedi mynd, Einion yn farw, a dim yn dda mwyach.",
        "‘Marw merwyd hirwlyd am hirwlych’, death has numbed me with long tears, the englynion begin; tears fall without stopping, and often. A man’s years are not his old age; ‘Nyt hyn oes dyn noc oes drych’, a man’s life is no longer than the life of a reflection in a mirror. Let us lament the warriors; God does not leave us in loss for ever. ‘Marw merwyd meirw uydwn oll’, death numbs us: we shall all be dead.",
        "‘Marw merwyd hirwlyd am hirwlych / Dagreu digrawn ynt a mynych’, mae’r englynion yn dechrau. ‘Nyt heneint gwr ae gwrthrych / Nyt hyn oes dyn noc oes drych’. ‘Ystyrywu kwynwn ketwyr’; ‘Ny ad duw yghyuyrgoll’. ‘Marw merwyd meirw uydwn oll’.",
        "Far from Powys is the one who would avenge the blood; low lies the house, the quiet earth: ‘Gwely rud gwilim ryuel’, the red bed of Gwilym Ryfel, Gwilym of war, the poet. ‘Gweleis le am de am danaw heddiw’, I saw the place where he lies today; it is easy for me to weep. Then the last englyn: greatness and strength are dead; heavy was the death of Griffri; Einion of the faultless gift is dead; ‘O dyna ny byd da dim’, after that, nothing will be good.",
        "‘Pell yw o Bowys pwyll argel y dyn / Y ddial gwaet auel’; ‘Gwaelawt ty tywawt tawel / Gwely rud gwilim ryuel’. ‘Gweleis le am de am danaw heddiw / Hawd y gallaf wylaw’. Yna’r englyn olaf: ‘Kanys marw mawred a grym / Griffri y treghi oed trwm / Marw vyd einawn dawn dinam / O dyna ny byd da dim’.",
        [], "g:trea-black-book"),
    "phylip-rhys-gryg": ("Phylip Brydydd’s awdl to Rhys Gryg: I saw Rhys", "Awdl Phylip Brydydd i Rys Gryg", "gryg", "Rhys Gryg", "Rhys Gryg", "rhysgryg", "pb",
        "‘Gweleis Rys’, I saw Rhys: an awdl on one rhyme for the son of the Lord Rhys, a dragon of a lord who gives horses, of the line of Cadfan and Cynan.",
        "‘Gweleis Rys’: awdl ar un odl i fab yr Arglwydd Rhys, draig o arglwydd sy’n rhoi meirch, o linach Cadfan a Chynan.",
        "‘Gweleis Rys yn llys’, I saw Rhys in his court, the poem opens, an enemy to his foes, generous and noble, a famous Welshman, ‘Glot edmyc kymhengryc kymro’. He is a dragon-lord of hosts, ‘Dragonllyw lluoed’, a dragon among lords, long may his truth stand; mighty is his force, his tribute comes from Pembroke, ‘y dreth o benuro’. He is a hawk of wealth not hoarded, and a poet’s name is known by what he sees.",
        "‘Gweleis Rys yn llys eissidlo’, mae’r gerdd yn agor, ‘Hyuoluawc hael’, ‘Glot edmyc kymhengryc kymro’. Mae’n ‘Dragonllyw lluoed anwosgo’, yn ‘Dreic vnbyn’; ‘Hir y wir y wr dra sauo’; ‘Hydyr y dreis y dreth o benuro’. Mae’n ‘Gwalch gwylwalch golut anghryno’, ac ‘Enw y uard y uarn a welho’.",
        "He is a lion in a golden coat of mail, a king who honours the poets who sing to him. The poet remembers the white wave at the harbour of Gwyddno, ‘porth gwydno’, the rough sea and the white shingle; winter brings wealth in his shelter. ‘Teleis y ueirch’, his horses paid me, the horseman of the vale, a worthy reward. It ends with his lineage: generous, tall, a lion, ‘Hil catuan kynan vab iago’, of the line of Cadfan and of Cynan son of Iago, the old kings of Gwynedd.",
        "Mae’n ‘Baran llew yn lluryc eurdo’, yn ‘Brenhin beird breinyawl a ganho’. Mae’r bardd yn cofio’r ‘Gorwenn tonn tued porth gwydno’, ‘Garw y llenn a grann wenn y gro’; ‘Gnaws gaeaf alaf yng godo’. ‘Teleis y ueirch y uarchawc mwydno / Teilwng yng talv an rodho’. Mae’n gorffen â’i linach: ‘Hael hir lew hir llew hir llwydho / Hil catuan kynan vab iago’.",
        ["rhys-gryg", "yr-arglwydd-rhys"], "g:place-dinefwr"),
    "phylip-dadolwch-rhys-gryg": ("Phylip Brydydd’s plea to Rhys Gryg: why are you angry with me?", "Cyngor dadolwch Phylip Brydydd i Rys Gryg", "gryg", "Rhys Gryg", "Rhys Gryg", "rhysgryg", "pb",
        "Rhys Gryg was angry that his poet sang to anyone but him; the poet answers, between Rhos and Epynt: ‘if he loved me, does he hate me now?’",
        "Roedd Rhys Gryg yn ddig bod ei fardd yn canu i neb ond ef; mae’r bardd yn ateb, rhwng Rhos ac Epynt: ‘Os am carwys am cassa?’",
        "The heading tells the story: Phylip made these englynion to Rhys Gryg after Rhys was angry with him for singing to anyone but him. ‘Pa gessidy ni’, what have you against us, the poet opens, bloody spear in your hand? Why, lord, the leap of a wolf? ‘Pa gam a gefeisty arnaf’, what wrong have you found in me? He will take a wise answer to Rhys in his court: ‘mawrglod ym arglwyt rys’, great praise to my lord Rhys, the shield of Ystrad Tywi, ‘Taryan ystrad tywi’, the troops of Lloegr his to tame.",
        "Mae’r pennawd yn adrodd y stori: lluniodd Phylip yr englynion hyn i Rys Gryg ‘Gwedy sorri wrthaw am brydu y neb namyn itaw ef’. ‘Pa gessidy ni uodrydaf kreugar / Kroewgoch gwaew oth adaf’, mae’r bardd yn agor; ‘Pa ham veirt adlam vleit naf / Pa gam a gefeisty arnaf’. Bydd yn mynd ag ateb ‘Hyd attaw yny lys’: ‘A mawrglod ym arglwyt rys / Taryan ystrad tywi’.",
        "‘Mi ath fum borthwr’, I was your doorkeeper, a supporter of your host, the poet says; it cannot be denied, when you were a lord in battle on every hill. Do not reject me in your anger. ‘Os am carwys am cassa’, if he loved me, does he hate me now? Between Rhos and Epynt, ‘Y rwng ros ac eppynt’, I was your poet and your companion a hundred times before. He prays God’s protection, with nine thousand saints, and asks Rhys to give again, ‘Rys rut bar’, Rhys of the red spear: the man who keeps him in his chair, ‘ym kadeir’, he will praise, and God takes no harm from it.",
        "‘Mi ath fum borthwr borthyad riallu / Ny ellir y ddiwad’, medd y bardd, ‘Pan oet lyw kyhoet lew cad / Ym pob riw ryuel arnad’. ‘Nam gwrthod yn dduruyg’. ‘Os am carwys am cassa’? ‘Y rwng ros ac eppynt / Bart vum itt trimud tremynt / A chedymddeith kanweith kynt’. Mae’n gweddïo am ‘Nawt duw mawr’ ‘Gyda nawt naw mil o seint’, ac mae’n gofyn i ‘Rys rut bar’ roi eto: ‘Gwr yssy ym kadw ym kadeir’, a ‘Difwyn a gymer duw ury’.",
        ["rhys-gryg"], "g:place-dinefwr"),
    "phylip-englynion-rhys-ieuanc": ("Phylip Brydydd’s englynion to Rhys Ieuanc", "Englynion Phylip Brydydd i Rys Ieuanc", "ieu", "Rhys Ieuanc", "Rhys Ieuanc", "rhysieuanc", "pb",
        "A chain of englynion for the young lord of Deheubarth: Rhys of the battle-host, son of Gruffudd, ruler of the land of Cadell, eagle of Britain.",
        "Cadwyn o englynion i arglwydd ifanc y Deheubarth: Rhys y gad, mab Gruffudd, rheolwr gwlad Cadell, eryr Prydain.",
        "‘Rys rwysc chuel ryuel rwyf naf deyrn’, Rhys of the swift attack, war-lord, king, the englynion begin, the bond of the mighty, the stay of battle. The poet will have no other patron. ‘Ys gwneuthum ytt glot’, I have made you praise, the poet says, a song for Rhys’s court; he is a lord and a lion, with great cause for pride. Great to me is the dragon, and it is his to have the home of heaven and the whole world beneath him.",
        "‘Rys rwysc chuel ryuel rwyf naf deyrn / Rwym kedyrn cat worssaf’, mae’r englynion yn dechrau. ‘Eithyr kenyt kynelw ny wnaf’. ‘Ys gwneuthum ytt glot glut rwyf gawr ygwrys / Gwawt vrys rys’; mae’n ‘Llyw ior llew’. ‘Mawr yw ym dreic’, a’i ran yw ‘Bot addef nef yn eiddiaw / Ar byt achlan y danaw’.",
        "‘Dan Rys vab … grufut’, under Rhys son of Gruffudd, the englynion go on, many blades are red with blood; Rhys is far-reaching in battle, a claim to the royal land of Cadell, ‘teyrnvro gadell’, the old kingdom of Deheubarth. ‘Hanbych gwell’, hail to you, the poet greets him twice, a lord whose strength is famous far and wide, the red-armed wise man of the island of Britain. It ends: ‘Eryr aer glwyf arglwyd Rys’, the eagle of the battle wound, the lord Rhys.",
        "‘Dan Rys vab greifwrys grufut’, mae’r englynion yn mynd ymlaen, mae ‘llawer llauyn lletrud’; mae Rhys ‘rwysc hiryell yn aer’, yn ‘Hawl toryf teyrnvro gadell’. ‘Hanbych gwell’, mae’r bardd yn ei gyfarch ddwywaith, ‘Kedernyt enwerys / Aryfrud prud prydein ynys’. Mae’n gorffen: ‘Eryr aer glwyf arglwyd Rys’.",
        ["yr-arglwydd-rhys"], "g:place-strataflorida"),
    "phylip-llanbadarn": ("Phylip Brydydd at Llanbadarn: the contest on Christmas Day", "Awdl Phylip Brydydd yn llys Rhys Ieuanc yn Llanbadarn Fawr", "ieu", "Rhys Ieuanc and his court at Llanbadarn Fawr", "Rhys Ieuanc a’i lys yn Llanbadarn Fawr", "rhysieuanc", "pb",
        "Who should sing first on Christmas Day? At Rhys Ieuanc’s court the poet stands for the chair of Maelgwn and the rights of the true poets against the rhymers.",
        "Pwy ddylai ganu gyntaf ar Ddydd Nadolig? Yn llys Rhys Ieuanc mae’r bardd yn sefyll dros gadair Maelgwn a hawliau’r gwir feirdd yn erbyn y rhigymwyr.",
        "The heading tells the story: Phylip made this awdl at the court of the Lord Rhys Ieuanc at Llanbadarn Fawr, when there was a contest between him and the lesser poets, ‘Beird ysbydeit’, over which of them should come first with a song on Christmas Day. ‘Bu dioual ny bu diofit’, he was without care, the poem begins: with the pillar of the Welsh, ‘golofyn kymry’, the poet had gifts every day and every night; in the court of the line of Tewdwr he was honoured. He will tell no lie: Rhys is a man of the bright sword, giver of horses and harness and purple.",
        "Mae’r pennawd yn adrodd y stori: lluniodd Phylip yr awdl hon ‘yn Llys yr Arglwyd Rys ieuanc yn Llan Padarn Vawr pan vu amrysson yrygthaw a Beird ysbydeit pwy gyntaf o honynt a delei a cherd Dduw Nadolyc’. ‘Bu dioual ny bu diofit / Gan golofyn kymry’; ‘Peunyd yn rwyddryt ym rodit’, ‘Peunoeth a rygoeth ym anregit’, ‘Ac yn llys hil tewdwr tec ym hurdit’. ‘Ny thraethaf i gelwyd’: mae Rhys yn ‘cledyfysgwnn’, yn rhoi ‘Disseirch meirch a seirch’ a ‘borfor’.",
        "Then the heart of the matter: ‘Kadeir vaelgwn hir’, the chair of Maelgwn the Tall, was given to his poets, ‘Ac nyt yr goueird’, and not to the lesser rhymers. If the chair were judged today by truth and right, the poets of Britain would be ‘derwyddyon’, druids. A chief poet is not made without song. He remembers a New Year’s night, ‘Nos galan ionor’, the roar of shields and the mead, horses and clothes given away after the battle, feasting before the golden king. It ends with the poet’s sorrow: Rhys had left him, ‘Ym hadawssei rys’, without his reward.",
        "Yna craidd y mater: ‘Kadeir vaelgwn hir a huberit y veird / Ac nyt yr goueird yt gyuerchit’. Pe bai’r gadair ‘heddiw’ yn cael ei barnu ‘herwyd gwir a breynt’, ‘Bydynt derwyddyon prydyon prydein’. ‘Penkerd o digerd ny ddigonit’. Mae’n cofio ‘Nos galan ionor mwynwawr medwit’, ‘thwryf ysgwydawr’, ‘Llawer march a gwisc wesgerit’ wedi’r gad, gwledda ‘Rac bronn eurdeyrn’. Mae’n gorffen â thristwch y bardd: ‘Ym hadawssei rys nam diddolit’.",
        ["maelgwn-gwynedd"], "g:holy-llanbadarn"),
    "phylip-amrysson": ("Phylip Brydydd’s contest with the lesser poets", "Amrysson Phylip Brydydd â’r gofeirdd ysbyddaid", "ieu", "the poets, and Llywelyn the Great as judge", "y beirdd, a Llywelyn Fawr yn farnwr", "poets", "pb",
        "Since Elffin’s day at Maelgwn’s court the true poets have contended with the false: Phylip appeals to Llywelyn, true lord of Gwynedd, and to the old song of Taliesin.",
        "Er dydd Elffin yn llys Maelgwn mae’r gwir feirdd wedi ymryson â’r gau feirdd: mae Phylip yn apelio at Lywelyn, gwir arglwydd Gwynedd, ac at hengerdd Taliesin.",
        "‘Arglwyd nef a llawr mawr a ryued’, Lord of heaven and earth, it is a great wonder, the poem opens, how wrong is sought from every wrong. ‘Y goueird ar beird yn kywryssed’, the rhymers and the poets in contention: it has been so since Elffin was in the contest at Maelgwn’s court, ‘Yr pan vu elffin yghywryssed vaelgwn’, the story of how the young Taliesin outsang Maelgwn’s poets. Many a foolish tale has come to Gwynedd; the false poets are clumsy in their craft and honour.",
        "‘Arglwyd nef a llawr mawr a ryued / Val y keissyr cam o bop kamwed’, mae’r gerdd yn agor. ‘Y goueird ar beird yn kywryssed / Yr pan vu elffin yghywryssed vaelgwn’. ‘Llawer chwedel anoeth a doeth wyned’; mae’r ‘Geuveird aghyfrwys’ yn eu crefft a’u ‘henryded’.",
        "Now there is a true lord of Gwynedd, ‘O byd arglwyd gwir gwyned dywyssawc’, of the line of Madog: ‘Llewelyn’, a lion, a lord of famous sword, honoured far and wide, a man who does not judge falsely, a man to whom the taxes beyond London belong, ‘tretheu … llundein’, a man who knows the wisdom of the saints and the right of kings. The poet’s calling is to sing at the courts of the line of Tewdwr; ‘Hengerd talyessin’, the old song of Taliesin, was new for nine times seven years. ‘Ny dervyd awen’, the muse will not end, he says, while moon and sun keep their course, and the lie will not beat the truth.",
        "Yn awr mae arglwydd gwir: ‘O byd arglwyd gwir gwyned dywyssawc / Essillyd madawc’: ‘Llewelyn llew gwawr clotvawr cleddyfir’, ‘Pell yd etmygir’, ‘Gwr ny uarn kamvarn’, ‘Gwr biheu tretheu trathued llundein’, ‘Gwr yn llwyr a wyr synnwyr sened seint’. Galwad y bardd yw canu yn llysoedd ‘llwyth Tewdwr’; bu ‘Hengerd talyessin’ yn ‘newyd naw seith mlyned’. ‘Ny dervyd awen y ar darwed treul / Tra vo lloer a heul ar y rodwed’, ac ni fydd ‘kelwyd’ yn drech na ‘gwiryoned’.",
        ["taliesin", "elffin", "maelgwn-gwynedd", "llywelyn-fawr"], "g:person-taliesin"),
    "phylip-marwnad-rhys-ieuanc": ("Phylip Brydydd’s elegy for Rhys Ieuanc", "Awdl farwnad Phylip Brydydd i Rys Ieuanc", "22", "Rhys Ieuanc", "Rhys Ieuanc", "rhysieuanc", "pb",
        "Fourteen lines on one rhyme: death has laid its need on Rhys, the poet’s nets are wet with tears, and he looks on his place in the hall from the far end.",
        "Pedair llinell ar ddeg ar un odl: mae angau wedi rhoi ei angen ar Rys, mae rhwydau’r bardd yn wlyb gan ddagrau, ac mae’n edrych ar ei le yn y neuadd o’r pen pellaf.",
        "‘Goruchel arglwyd’, highest Lord, most glorious, the poem opens; my tongue will sing a song of praise. The poet’s heart is wounded within him, for ‘Goruc angheu rys anghen arnaf’, the death of Rhys has laid its need on me. My nets are soaked with my many tears, ‘Gorwlychawt vyng rwydeu om dracgeu mynych’, and what I see is like a picture in a mirror.",
        "‘Goruchel arglwyd goreythoylaf / Goruedawt vyn tauawt gwawt a ganaf’, mae’r gerdd yn agor. Mae calon y bardd wedi’i chlwyfo, oherwydd ‘Goruc angheu rys anghen arnaf’. ‘Gorwlychawt vyng rwydeu om dracgeu mynych / Neud val drych gwrthrych gwrth a welaf’.",
        "The strong lord, a host’s stay, is gone, a young king’s life cut short: ‘Hoedyl egin vrenhin’, the life of a sprouting king. ‘Gwae ui oe vynet vyn nas gwelaf’, woe to me that he has gone and I do not see him. After the son of Gruffudd, ‘Gwedy mab gruffud’, I do not know what I shall do. It ends with a cry to God: ‘O welet vy lle ar llet eithyaf’, at seeing my place now at the farthest end of the hall, a poet without his lord.",
        "Mae’r arglwydd cryf wedi mynd: ‘Hoedyl egin vrenhin hoet a borthaf’. ‘Gwae ui oe vynet vyn nas gwelaf’. ‘Gwedy mab gruffud gwaewrud gurhaf / Ysgwnn vyng hystlwnn ny wnn py wnaf’. Mae’n gorffen â chri at Dduw: ‘Och hyt attat ti duw a dotaf yn dde / O welet vy lle ar llet eithyaf’.",
        ["yr-arglwydd-rhys"], "g:place-strataflorida"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("texts.html#poems-bleddyn-phylip", "Every poem of Bleddyn Fardd, Gruffudd ap Gwrgenau and Phylip Brydydd",
           "Pob cerdd gan Fleddyn Fardd, Gruffudd ap Gwrgenau a Phylip Brydydd")]
_PLINK = {"bf": [("text-bleddyn.html", "Bleddyn Fardd’s elegies for the last princes", "Marwnadau Bleddyn Fardd i’r tywysogion olaf")],
          "lg": [("texts.html#poems-llygad-elidir-llywelyn", "Every poem of Llygad Gŵr, Elidir Sais and Llywelyn Fardd",
                  "Pob cerdd gan Lygad Gŵr, Elidir Sais a Llywelyn Fardd")]}
_WLINK = {"sons": [("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd, the last prince", "Llywelyn ap Gruffudd, y tywysog olaf"),
                   ("person-dafydd-ap-gruffudd.html", "Dafydd ap Gruffudd", "Dafydd ap Gruffudd")],
          "dafydd": [("person-dafydd-ap-gruffudd.html", "Dafydd ap Gruffudd", "Dafydd ap Gruffudd")],
          "owain-goch": [("text-owain-goch.html", "Hywel Foel’s poems for Owain Goch", "Cerddi Hywel Foel i Owain Goch")],
          "lag": [("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd, the last prince", "Llywelyn ap Gruffudd, y tywysog olaf"),
                  ("text-marwnad-llywelyn.html", "Gruffudd ab yr Ynad Coch’s elegy for Llywelyn", "Marwnad Llywelyn gan Ruffudd ab yr Ynad Coch")],
          "rhysmar": [("person-rhys-gryg.html", "Rhys Gryg", "Rhys Gryg")],
          "edeirnion": [("person-madog-ap-maredudd.html", "Madog ap Maredudd", "Madog ap Maredudd")],
          "goronwy": [("person-ednyfed-fychan.html", "Ednyfed Fychan", "Ednyfed Fychan")],
          "benfras": [("text-benfras.html", "Dafydd Benfras", "Dafydd Benfras"), ("texts.html#poems-dafydd-benfras", "Every poem of Dafydd Benfras", "Pob cerdd gan Ddafydd Benfras")],
          "hywelmad": [("person-madog-ap-gruffudd-maelor.html", "Madog ap Gruffudd Maelor", "Madog ap Gruffudd Maelor")],
          "grcynan": [("person-owain-gwynedd.html", "Owain Gwynedd", "Owain Gwynedd")],
          "rhysgryg": [("person-rhys-gryg.html", "Rhys Gryg", "Rhys Gryg")],
          "rhysieuanc": [("person-yr-arglwydd-rhys.html", "The Lord Rhys", "Yr Arglwydd Rhys")],
          "poets": [("person-taliesin.html", "Taliesin", "Taliesin"), ("person-elffin.html", "Elffin", "Elffin")]}
_ORDER = list(_P)


def _next(i):
    n = _ORDER[(_ORDER.index(i) + 1) % len(_ORDER)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, _dk, _fen, _fcy, _wk, _pk, _sen, _scy, _a_en, _a_cy, _b_en, _b_cy, _ppl, _pic) in _P.items():
    _t = FULL[_id]
    _n = sum(1 for x in _t if x != "* * *")
    _wh = _WHO[_wk]
    _den, _dcy = _D[_dk]
    _po = _POETS[_pk]
    FIGS[f"gg-{_id}"] = full((_en, _cy), _t, [], _WHERE, _MYV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date=_den, dateCy=_dcy, era="medieval", sumEn=_sen, sumCy=_scy,
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B) and other copies, National Library of Wales",
                            "Llawysgrif Hendregadredd (LlGC 6680B) a chopïau eraill, Llyfrgell Genedlaethol Cymru"), pic=_pic))
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_po[0]}", f"|| For | {_fen}", f"|| Length | {_n} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en + _C, _b_en + _C,
        f"!! gg-{_id}", "## The poet", _po[2], "## The text on this page", _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_po[1]}", f"|| I | {_fcy}", f"|| Hyd | {_n} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy + _C, _b_cy + _C,
        f"!! gg-{_id}", "## Y bardd", _po[3], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _PLINK.get(_pk, []) + _WLINK.get(_wk, []) + _next(_id))

EXTRA = {}
_DWB = {"sons": ["llywelyn-ap-gruffudd", "dafydd-ap-gruffudd"], "dafydd": ["dafydd-ap-gruffudd"], "lag": ["llywelyn-ap-gruffudd"],
        "rhysmar": ["rhys-gryg"], "edeirnion": ["madog-ap-maredudd"], "goronwy": ["ednyfed-fychan"],
        "hywelmad": ["madog-ap-gruffudd-maelor"], "grcynan": ["owain-gwynedd"], "rhysgryg": ["rhys-gryg"],
        "rhysieuanc": ["yr-arglwydd-rhys"], "poets": ["taliesin", "llywelyn-fawr"]}
_BOOK = {"bf": [_GBT7], "lg": [_GBT7], "gg": [_GBT6], "pb": [_GBT6]}
REFS = {f"text-{_id}": dict(dwb=_DWB.get(v[5], []), items=[_MYVR, _ANWYL] + _BOOK[v[6]]) for _id, v in _P.items()}
