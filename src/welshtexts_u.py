"""The old Welsh texts (src/welshtexts.py), part twenty-one: the poems of Llygad Gŵr, Elidir Sais and Llywelyn Fardd, in full.

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. This part gives the poems printed in the Myvyrian after Seisyll Bryffwrch: Llygad Gŵr's
four poems to the house of Powys Fadog and to Llywelyn ap Gruffudd; Elidir Sais's poems to Llywelyn ab Iorwerth, his
elegies and his poems to God; and the poems the Myvyrian gives to Llywelyn Fardd, among them the song to Cadfan and the
fifteen signs before Doomsday. The Myvyrian also prints a second, older-spelled copy of two of Elidir's poems to God from
another manuscript, run together as one; it is not a separate poem, so it has no page of its own (the guides say so). The
three-awdl and five-awdl sequences keep their parts apart with a row of stars. Same shape and shared sources as
src/welshtexts_t.py. Welsh in src/welshtexts_u_text.py.
"""
from person_long_common import src
from poembox import full
from refs import B
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_q import _LLFARDD
from welshtexts_s import _LLEN, _LLCY, _LAG_EN, _LAG_CY, _GBT6
from welshtexts_t import _GBT1, _WHO as _TWHO
from welshtexts_u_text import FULL

CITES = {}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_WHO = {
    "grmadog": _w("Gruffudd ap Madog was the son of Madog ap Gruffudd Maelor, the founder of Valle Crucis. He followed his father in 1236 "
                  "as lord of northern Powys, the land called Powys Fadog, with Maelor, Iâl and the Dee valley about Llangollen, and "
                  "held it until his death in 1269. In his last years he stood with Llywelyn ap Gruffudd, prince of Wales." + _L,
                  "Roedd Gruffudd ap Madog yn fab i Fadog ap Gruffudd Maelor, sefydlydd Glyn y Groes. Dilynodd ei dad yn 1236 yn "
                  "arglwydd ar ogledd Powys, y wlad a elwid yn Bowys Fadog, gyda Maelor, Iâl a dyffryn Dyfrdwy o gwmpas Llangollen, a’i "
                  "dal hyd ei farw yn 1269. Yn ei flynyddoedd olaf safodd gyda Llywelyn ap Gruffudd, tywysog Cymru." + _L),
    "llmaelor": _w("Llywelyn ap Gruffudd ap Madog was a son of Gruffudd ap Madog of Powys Fadog and a grandson of Madog ap Gruffudd "
                   "Maelor. After his father died in 1269 he held Maelor and his share of Powys Fadog with his brothers. He "
                   "is not the prince of Wales of the same name, of the house of Gwynedd, though the two were lords of "
                   "Wales in the same years." + _L,
                   "Roedd Llywelyn ap Gruffudd ap Madog yn fab i Ruffudd ap Madog o Bowys Fadog ac yn ŵyr i Fadog ap Gruffudd Maelor. Wedi marw ei dad yn 1269 daliodd "
                   "Faelor a’i gyfran o Bowys Fadog gyda’i frodyr. Nid yr un ydyw â thywysog Cymru o’r un enw, o dŷ Gwynedd, er bod "
                   "y ddau’n arglwyddi yng Nghymru yn yr un blynyddoedd." + _L),
    "lag": _w(_LAG_EN + " Llygad Gŵr’s five awdlau call him ‘Gwir urenin kymry’, the true king of the Welsh." + _L + "[[cite:gs-dwb-llyw]]",
              _LAG_CY + " Mae pumawdl Llygad Gŵr yn ei alw’n ‘Gwir urenin kymry’." + _L + "[[cite:gs-dwb-llyw]]"),
    "llywelyn": _w(_LLEN + _L + "[[cite:gr-dwb-llywelyn]]", _LLCY + _L + "[[cite:gr-dwb-llywelyn]]"),
    "ednyfed": _w("Ednyfed Fychan was the steward, the distain, of Llywelyn ab Iorwerth and of his son Dafydd, the first man of the court "
                  "after the prince, and he went on the prince’s business as far as the court of England. His family held lands in Rhos "
                  "and in Môn, and his line led in time to the Tudors. He died in 1246. Tegwared ab Iarddur, mourned with him in these "
                  "verses, is named only here." + _L + "[[cite:gs-dwb-ednyfed]]",
                  "Ednyfed Fychan oedd distain Llywelyn ab Iorwerth a’i fab Dafydd, gŵr cyntaf y llys ar ôl y tywysog, ac aeth ar "
                  "neges y tywysog hyd at lys Lloegr. Daliai ei deulu diroedd yn Rhos ac ym Môn, ac arweiniodd ei linach maes o law at "
                  "y Tuduriaid. Bu farw yn 1246. Ni enwir Tegwared ab Iarddur, a alarwyd gydag ef yn y penillion hyn, yn unman arall."
                  + _L + "[[cite:gs-dwb-ednyfed]]"),
    "hywel": _w("The heading names him Hywel ab Arthen. Nothing more of him is recorded, but the poem shows a nobleman loved by his "
                "poet: a brave man and a protector of song, ‘Hylawch cerdd oedd ef’." + _C,
                "Mae’r pennawd yn ei enwi’n Hywel ab Arthen. Ni chofnodir dim mwy amdano, ond mae’r gerdd yn dangos uchelwr a garwyd "
                "gan ei fardd: gŵr dewr a noddwr cerdd, ‘Hylawch cerdd oedd ef’." + _C),
    "rhodri": _w("Rhodri ab Owain was a son of Owain Gwynedd. After his father’s death in 1170 he held lands in Gwynedd, and in his "
                 "last years he ruled Môn. He died in 1195, and Elidir Sais made this elegy for him." + _L,
                 "Roedd Rhodri ab Owain yn fab i Owain Gwynedd. Wedi marw ei dad yn 1170 daliodd diroedd yng Ngwynedd, ac yn ei "
                 "flynyddoedd olaf rheolai Fôn. Bu farw yn 1195, a lluniodd Elidir Sais y farwnad hon iddo." + _L),
    "god": _w("This poem is for God. The poets of the princes made songs to God as well as to their lords, often as they grew old: "
              "poems of faith and of penance, asking for a place in heaven." + _C,
              "Mae’r gerdd hon i Dduw. Canai Beirdd y Tywysogion i Dduw yn ogystal ag i’w harglwyddi, yn aml wrth heneiddio: cerddi "
              "ffydd a phenyd, yn gofyn am le yn y nef." + _C),
    "jerusalem": _w("This poem is for God, but it is also news. In October 1187 Saladin, sultan of Egypt and Syria, took Jerusalem, and "
                    "the poem grieves for Christ’s tomb in the hands of strangers. In the spring of 1188 Archbishop Baldwin rode "
                    "through Wales with Gerald of Wales, preaching the crusade to win the city back." + _C,
                    "Mae’r gerdd hon i Dduw, ond mae hefyd yn newyddion. Ym mis Hydref 1187 cipiodd Saladin, swltan yr Aifft a "
                    "Syria, Gaersalem, ac mae’r gerdd yn galaru am fedd Crist yn nwylo dieithriaid. Yng ngwanwyn 1188 marchogodd yr "
                    "Archesgob Baldwin drwy Gymru gyda Gerallt Gymro, yn pregethu’r groesgad i ennill y ddinas yn ôl." + _C),
    "cedifor": _w("The heading names him Cedifor ap Genillin. He is known only from this poem: a nobleman of Argoed and a horseman of "
                  "war. The poem prays God to stand by Madog and grieves for the short lives of the generous line of Bleddyn, most "
                  "likely the royal house of Powys: Bleddyn ap Cynfyn, his son Maredudd, and Maredudd’s son Madog, king of Powys "
                  "until 1160." + _L,
                  "Mae’r pennawd yn ei enwi’n Gedifor ap Genillin. Fe’i hadwaenir o’r gerdd hon yn unig: uchelwr o Argoed a "
                  "marchog rhyfel. Mae’r gerdd yn gweddïo ar Dduw i sefyll gyda Madog ac yn galaru am oes fer haelion hil Bleddyn, "
                  "tŷ brenhinol Powys yn ôl pob tebyg: Bleddyn ap Cynfyn, ei fab Maredudd, a mab Maredudd, Madog, brenin Powys hyd "
                  "1160." + _L),
    "owain-gw": _w("Owain ap Gruffudd ap Gwenwynwyn was a son of Gruffudd ap Gwenwynwyn, lord of southern Powys, and a grandson of "
                   "Gwenwynwyn, after whom that land was called Powys Wenwynwyn. Owain followed his father as lord in 1286. The poem "
                   "names him ‘Mab Gruffudd’ and ‘Wyr Gwenwynwyn’, son of Gruffudd and grandson of Gwenwynwyn." + _L,
                   "Roedd Owain ap Gruffudd ap Gwenwynwyn yn fab i Ruffudd ap Gwenwynwyn, arglwydd de Powys, ac yn ŵyr i Wenwynwyn, "
                   "y galwyd y wlad yn Bowys Wenwynwyn ar ei ôl. Dilynodd Owain ei dad yn arglwydd yn 1286. Mae’r gerdd yn ei enwi’n "
                   "‘Mab Gruffudd’ ac yn ‘Wyr Gwenwynwyn’." + _L),
    "owain-fychan": _w("Owain Fychan was a son of Madog ap Maredudd, king of Powys. After his father died in 1160 Powys was shared among "
                       "Madog’s heirs, and Owain held his own lands in it, Mechain among them, until his death in 1187. A dadolwch is "
                       "a poem of reconciliation: a poet who had lost his lord’s favour sang one to win it back."
                       + _L + "[[cite:gg-dwb-madog]]",
                       "Roedd Owain Fychan yn fab i Fadog ap Maredudd, brenin Powys. Wedi marw ei dad yn 1160 rhannwyd Powys rhwng "
                       "etifeddion Madog, a daliodd Owain ei diroedd ei hun ynddi, Mechain yn eu plith, hyd ei farw yn 1187. Cerdd gymod "
                       "yw dadolwch: canai bardd a gollasai ffafr ei arglwydd un er mwyn ei hennill yn ôl." + _L + "[[cite:gg-dwb-madog]]"),
    "owain": _TWHO["owain"],
    "cadfan": _w("Saint Cadfan came from Brittany, Llydaw, in the 500s, Welsh tradition holds, with a company of saints. He founded "
                 "the church of Tywyn in Meirionnydd, between the Dysynni and the Dyfi, and the monastery on Ynys Enlli, Bardsey. In the "
                 "poet’s day Tywyn was a clas, a mother church with an abbot and a company of clergy, and Cadfan’s church was one of "
                 "the great churches of Gwynedd." + _C,
                 "Daeth Sant Cadfan o Lydaw yn y 500au, yn ôl traddodiad Cymru, gyda chwmni o seintiau. Sefydlodd eglwys Tywyn ym "
                 "Meirionnydd, rhwng Dysynni a Dyfi, a’r fynachlog ar Ynys Enlli. Yn oes y bardd roedd Tywyn yn glas, mam-eglwys gydag "
                 "abad a chwmni o glerigwyr, ac roedd eglwys Gadfan yn un o eglwysi mawr Gwynedd." + _C),
    "brawd": _w("This poem is for everyone: it is about the Day of Judgement, ‘dydd brawd’. It tells the fifteen signs that will come on "
                "the fifteen days before it, an old teaching known all over Christendom in the Middle Ages, which was said to come "
                "from Saint Jerome, who found it in the books of the Hebrews." + _C,
                "Mae’r gerdd hon i bawb: mae’n sôn am Ddydd y Farn, ‘dydd brawd’. Mae’n adrodd y pymtheg arwydd a ddaw ar y pymtheg "
                "diwrnod cyn hynny, hen ddysgeidiaeth a oedd yn hysbys drwy’r holl Gred yn yr Oesoedd Canol, y dywedid ei bod yn dod "
                "oddi wrth Sant Sierôm, a’i cafodd yn llyfrau’r Hebreaid." + _C),
}

_POETS = {
    "lg": ("Llygad Gŵr", "Llygad Gŵr",
           "Llygad Gŵr sang in the second half of the 1200s. His poems in the old books include two to "
           "Gruffudd ap Madog, lord of Powys Fadog, one to Gruffudd’s son Llywelyn, and a sequence of five awdlau to Llywelyn ap "
           "Gruffudd, prince of Wales, which calls him ‘Gwir urenin kymry’, the true king of the Welsh. Llygad Gŵr, meaning a man’s eye, is a "
           "byname, and nothing more is known of him than his poems." + _C,
           "Canai Llygad Gŵr yn ail hanner y 1200au. Mae ei gerddi yn yr hen lyfrau’n cynnwys dwy i "
           "Ruffudd ap Madog, arglwydd Powys Fadog, un i Lywelyn fab Gruffudd, a chyfres o bum awdl i Lywelyn ap Gruffudd, tywysog "
           "Cymru, sy’n ei alw’n ‘Gwir urenin kymry’. Llysenw yw Llygad Gŵr, ac ni wyddys dim mwy amdano na’i gerddi." + _C),
    "es": ("Elidir Sais", "Elidir Sais",
           "Elidir Sais sang between the 1190s and the 1240s, for the princes of Gwynedd and their men. He mourned Rhodri ab Owain in 1195 and "
           "Ednyfed Fychan in 1246, sang a poem of reconciliation to Llywelyn ab Iorwerth, and made many poems to God, one of them on "
           "the fall of Jerusalem in 1187. His byname Sais, Englishman, was given to Welshmen who had lived in England or spoke "
           "English. The modern edition prints his work with the poets of the family of Meilyr Brydydd." + _C,
           "Canai Elidir Sais rhwng y 1190au a’r 1240au, i dywysogion Gwynedd a’u gwŷr. Galarodd am Rodri ab Owain yn 1195 ac am "
           "Ednyfed Fychan yn 1246, canodd ddadolwch i Lywelyn ab Iorwerth, a lluniodd lawer o gerddi i Dduw, un ohonynt am gwymp "
           "Caersalem yn 1187. Rhoddid y llysenw Sais i Gymry a fu’n byw yn Lloegr neu a siaradai Saesneg. Mae’r argraffiad modern "
           "yn cyhoeddi ei waith gyda beirdd teulu Meilyr Brydydd." + _C),
    "lf": ("Llywelyn Fardd", "Llywelyn Fardd",
           "Llywelyn Fardd means Llywelyn the poet, and two poets of the princes bore the name. The first sang in the middle of the "
           "1100s, for Owain Gwynedd, for Owain Fychan of Powys and for Cadfan’s church at Tywyn; the second sang in the 1200s. The "
           "Myvyrian prints all their poems together under the one name, and the modern editions share them out between the two."
           + _C,
           "Ystyr Llywelyn Fardd yw Llywelyn y bardd, ac roedd dau o Feirdd y Tywysogion yn dwyn yr enw. Canai’r cyntaf yng nghanol y "
           "1100au, i Owain Gwynedd, i Owain Fychan o Bowys ac i eglwys Gadfan yn Nhywyn; canai’r ail yn y 1200au. Mae’r Myvyrian "
           "yn argraffu eu holl gerddi gyda’i gilydd dan yr un enw, ac mae’r argraffiadau modern yn eu rhannu rhwng y ddau." + _C),
}

_D = {"grm": ("Made between 1236 and 1269", "Fe’i lluniwyd rhwng 1236 a 1269"),
      "llm": ("Made between 1269 and 1282", "Fe’i lluniwyd rhwng 1269 a 1282"),
      "lag": ("Made between 1258 and 1282", "Fe’i lluniwyd rhwng 1258 a 1282"),
      "llf": ("Made between 1195 and 1240", "Fe’i lluniwyd rhwng 1195 a 1240"),
      "46": ("Made in 1246", "Fe’i lluniwyd yn 1246"), "95": ("Made in 1195", "Fe’i lluniwyd yn 1195"),
      "es": ("Made between 1190 and 1246", "Fe’i lluniwyd rhwng 1190 a 1246"),
      "jer": ("Made between 1187 and 1246", "Fe’i lluniwyd rhwng 1187 a 1246"),
      "ced": ("Made between 1132 and 1160", "Fe’i lluniwyd rhwng 1132 a 1160"),
      "ogw": ("Made in the second half of the 1200s", "Fe’i lluniwyd yn ail hanner y 1200au"),
      "of": ("Made between 1160 and 1187", "Fe’i lluniwyd rhwng 1160 a 1187"),
      "ll2": ("Made between 1194 and 1240", "Fe’i lluniwyd rhwng 1194 a 1240"),
      "og": ("Made between 1137 and 1170", "Fe’i lluniwyd rhwng 1137 a 1170"),
      "cad": ("Made between 1140 and 1175", "Fe’i lluniwyd rhwng 1140 a 1175"),
      "brawd": ("Made in the 1100s or 1200s", "Fe’i lluniwyd yn y 1100au neu’r 1200au")}

_GOD = ("God", "Duw")
_LL = "Llywelyn ab Iorwerth"
_LAG = "Llywelyn ap Gruffudd"
_GRM = "Gruffudd ap Madog of Powys Fadog"
_GRMC = "Gruffudd ap Madog o Bowys Fadog"
_RB = ("The Red Book of Hergest keeps another copy of these verses, in older spelling, running on after the second half of Elidir’s "
       "poem on the fall of Jerusalem; the Myvyrian prints it a few pages on, and this page follows the copy printed first.",
       "Mae Llyfr Coch Hergest yn cadw copi arall o’r penillion hyn, mewn orgraff hŷn, yn rhedeg ymlaen ar ôl ail hanner cerdd Elidir am "
       "gwymp Caersalem; mae’r Myvyrian yn ei argraffu ychydig dudalennau ymlaen, ac mae’r dudalen hon yn dilyn y copi a argraffwyd gyntaf.")
_RBJ = ("The Red Book of Hergest keeps another copy of the second half of this poem, from ‘Er mab cyfarchaf’, in older spelling, "
        "with the verses of Elidir’s poem on Holy Week running on after it; the Myvyrian prints it a few pages on, and this page "
        "follows the copy printed first.",
        "Mae Llyfr Coch Hergest yn cadw copi arall o ail hanner y gerdd hon, o ‘Er mab cyfarchaf’, mewn orgraff hŷn, gyda "
        "phenillion cerdd Elidir am yr Wythnos Fawr yn rhedeg ymlaen ar ei hôl; mae’r Myvyrian yn ei argraffu ychydig dudalennau "
        "ymlaen, ac mae’r dudalen hon yn dilyn y copi a argraffwyd gyntaf.")
# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "llygad-gwr-gruffudd-maelor": ("Llygad Gŵr’s awdl to Gruffudd of Maelor", "Awdl Llygad Gŵr i Ruffudd ap Madog o Faelor", "grm", _GRM, _GRMC, "grmadog", "lg",
        "An awdl on one rhyme for the lord of Maelor: open-handed, near the land of Tysilio, and terror of the English at Carreg Hofa.",
        "Awdl ar un odl i arglwydd Maelor: hael ei law, ger tir Tysilio, a dychryn y Saeson yng Ngharreg Hofa.",
        "‘Ysyt yn argluyt eurglet ganllau’, there is a lord with a golden sword, a stay to his people: so the poem opens, and line after line ends on the same sound, ‘-au’. He is ‘Gruffut eur dilut duylau egored’, golden Gruffudd, never held back, with open hands, the hero of Maelor, ‘Guaur maelaur’. It is fine for his poet to be at his side, ‘Kanyd hart y uart uod y urthau’; his poets are never poor, and no tongue is idle in his praise.",
        "‘Ysyt yn argluyt eurglet ganllau’, mae’r gerdd yn agor, ac mae llinell ar ôl llinell yn gorffen ar yr un sain, ‘-au’. Ef yw ‘Gruffut eur dilut duylau egored’, ‘Guaur maelaur’. ‘Kanyd hart y uart uod y urthau’; ‘Nyd anheirt yu ueirt’, ac ‘Nyd annaud tafaud diuyd itau’.",
        "Then his wars. He gives a feast to the ravens of Bernicia, ‘coeluein brein bryneich’, the poets’ old name for the English. He rules near the land of Tysilio, the saint of Meifod, ‘ker tir Tyssilyau’, and the poem names Carreg Hofa, a castle on the border of Powys, as a place of his triumph, with the English raiders put to flight, ‘Raud saesson lladron’. He is wise and fine, the stay of Powys, a flawless dragon, ‘Dinam ddreig dragon’. It ends with a prayer: ‘Duu o nef a uo nerth itau’, may God of heaven be his strength.",
        "Yna ei ryfeloedd. Mae’n rhoi gwledd i’r brain, ‘Aruyt coeluein brein bryneich dreissyau’, hen enw’r beirdd am y Saeson. Mae’n rheoli ‘ker tir Tyssilyau’, tir sant Meifod, ac mae’r gerdd yn enwi ‘carrec oua’, castell ar ffin Powys, yn lle ei fuddugoliaeth, gyda ‘Raud saesson lladron’. Mae’n ‘Doeth a choeth’, yn amddiffynfa Powys, yn ‘Dinam ddreig dragon’. Mae’n gorffen â gweddi: ‘Duu o nef a uo nerth itau’.",
        ["madog-ap-gruffudd-maelor"], "g:place-llangollen"),
    "llygad-gwr-llywelyn-maelor": ("Llygad Gŵr to Llywelyn of Maelor: as far as York", "Awdl Llygad Gŵr i Lywelyn ap Gruffudd ap Madog", "llm", "Llywelyn ap Gruffudd ap Madog", "Llywelyn ap Gruffudd ap Madog", "llmaelor", "lg",
        "A greeting from afar for Gruffudd ap Madog’s son: the vale of Ceiriog, raids on Drewen and Ellesmere, and a fame that will reach York.",
        "Cyfarchiad o bell i fab Gruffudd ap Madog: Dyffryn Ceiriog, cyrchoedd ar Drewen ac Ellesmere, a chlod a gyrraedd Efrog.",
        "‘Hanbych well o bell bwyll ardderchawc’, greetings from afar, man of noble wisdom, the poem opens, first from God, the Lord of hosts. ‘Llywelyn lluyt ueirch aruawc’, Llywelyn of the armed horsemen, has won fame and victory about the vale of Ceiriog, ‘geiryawc ddyffrynt’. The poem remembers his raids over the border: Drewen in flames, ‘Ar drewen yn boeth’, and a wound struck at Ellesmere, ‘Ac ar elsmer glwyf’.",
        "‘Hanbych well o bell bwyll ardderchawc / O duw yn gyntaf naf niuerawc’, mae’r gerdd yn agor. Mae ‘Llywelyn lluyt ueirch aruawc’ wedi ennill ‘A chlod a goruod am geiryawc ddyffrynt’. Mae’r gerdd yn cofio ei gyrchoedd dros y ffin: ‘Ar drewen yn boeth’, ac ‘Ac ar elsmer glwyf glud uygedawc’.",
        "He is an eagle with a spear in the front of the battle, and the dread of him will grow as far as York, ‘hyd gaer efrawc’. He is the son of Gruffudd and of the line of Madog, ‘o hil madawc’. Then the poet speaks of himself: ‘A mi mal athro ethrylithawc’, and I like a learned master, with a chair-worthy memory, make my deepest song for the heir of Powys. It ends with wishes for wealth, honour, and at the last, ‘Trugaret gan duw trugarawc’, mercy from merciful God.",
        "Mae’n eryr â gwaywffon ym mlaen y gad, a ‘Ef a dyf gorofyn hyd gaer efrawc’. Mae’n ‘Mab gruffut gleifrut’ ac ‘o hil madawc’. Yna mae’r bardd yn sôn amdano’i hun: ‘A mi mal athro ethrylithawc / Myfyr yw ynof cof cadeiryawc / Prydaf yn ddyfnaf ytt ddeifnyawc powys’. Mae’n gorffen â dymuniadau am gyfoeth ac anrhydedd, ac yn olaf, ‘Trugaret gan duw trugarawc’.",
        ["madog-ap-gruffudd-maelor"], "g:place-llangollen"),
    "llygad-gwr-deirawdl": ("Llygad Gŵr’s three awdlau to Gruffudd ap Madog", "Deirawdl Llygad Gŵr i Ruffudd ap Madog", "grm", _GRM, _GRMC, "grmadog", "lg",
        "Three awdlau in one for the lord of Powys Fadog: a pillar of Britain, a court of mead-horns, and the brave hawks of Maelor.",
        "Tair awdl yn un i arglwydd Powys Fadog: post Prydain, llys o fedgyrn, a gweilch dewr Maelor.",
        "The heading calls it ‘deirawdl’, three awdlau, and they run one after another. The first opens ‘Hanbych well ruffut’, hail Gruffudd, giver to poets, ‘Post prydein’, pillar of Britain, lord of Powys by right. ‘Kawssam ny ut pennaf pan yth aned’, we had our chief lord when you were born; ‘Ti ureiscaf mab dyn o dir cred a wn’, you are the mightiest man I know in all Christendom. His court is full of guests, of drinking cups and mead-horns, ‘metgyrn teyrn’.",
        "Mae’r pennawd yn ei galw’n ‘deirawdl’, ac maent yn rhedeg y naill ar ôl y llall. Mae’r gyntaf yn agor ‘Hanbych well ruffut ueirt uut uydked’, ‘Post prydein’, ‘Perchen gwir a thir a theyrnged’. ‘Kawssam ny ut pennaf pan yth aned’; ‘Ti ureiscaf mab dyn o dir cred a wn’. Mae ei lys yn llawn gwesteion, ‘Gorulycheu’ a ‘metgyrn teyrn tec haelged’.",
        "The second awdl is all glory, ‘Gogonyant’: a dragon of the line of Emrys, the terror of England, the famous descendant of Madog ap Maredudd, ‘Enwawc wyr madawc uap maredut’. The third begins ‘Dewissaf arglwyt’, the choicest of lords, and prays that Gruffudd may hold Powys, ‘a dalyo powys’, bold as Pabo of old. ‘Beilch yw y gadweilch gadarnglo maelawr’, proud are the battle-hawks of Maelor, its strong lock. ‘Donnyawc yw uy llyw llafyngoch gymro’, gifted is my lord, a Welshman with a red blade, and it ends: ‘Ny dwc duw y dawn a roto’, God does not take back the gift he gives.",
        "Gogoniant yw’r ail awdl i gyd, ‘Gogonyant frwythyant’: draig o linach ‘emreis’, ‘Gwryaf gorofyn lloegyr’, ‘Enwawc wyr madawc uap maredut’. Mae’r drydedd yn dechrau ‘Dewissaf arglwyt didramgwyt dro’, ac yn gweddïo i Ruffudd ‘a dalyo powys’, yn hy fel ‘pabo’ gynt. ‘Beilch yw y gadweilch gadarnglo maelawr’. ‘Donnyawc yw uy llyw llafyngoch gymro’, ac mae’n gorffen: ‘Ny dwc duw y dawn a roto’.",
        ["madog-ap-gruffudd-maelor"], "g:place-llangollen"),
    "llygad-gwr-bymhawdl": ("Llygad Gŵr’s five awdlau to Llywelyn ap Gruffudd: the true king of the Welsh", "Pumawdl Llygad Gŵr i Lywelyn ap Gruffudd", "lag", _LAG, _LAG, "lag", "lg",
        "Five awdlau for the last prince: Bryn Derwin, Degannwy, Haverfordwest to Cydweli, the three crowns of Aberffraw, Dinefwr and Mathrafal, and ‘Gwir urenin kymry’, the true king of the Welsh.",
        "Pum awdl i’r tywysog olaf: Bryn Derwin, Dyganwy, Hwlffordd hyd Gydweli, tair taleith Aberffraw, Dinefwr a Mathrafal, a ‘Gwir urenin kymry’.",
        "‘Kyuarchaf y dduw dawn oruolet’, I ask God for the gift of joy, to praise my king, ‘Y uoli uy ri’, ruler of Arllechwedd, heir of Gruffudd, bold as Caesar. ‘Nyd newidaf naf’, I would not trade my lord for any other. Around Degannwy his mead runs ever more freely; ‘Ny cheif seis y dreis y droeduet oe vro’, no Englishman takes a foot of his land by force, and no Welshman is his equal. The second awdl calls him ‘o hil Beli hir’, of the line of Beli, the hero of Eryri, whose rule runs to the Teifi and from Haverfordwest, ‘bwlffort’, to the far end of Cydweli. The third remembers ‘Brynn derwin’, Bryn Derwin, the battle of 1255 that made him master of Gwynedd, among the men of Arfon and Eifionydd.",
        "‘Kyuarchaf y dduw dawn oruolet’, ‘Y uoli uy ri rwyf arllechwet’, ‘Ruthyrlym grym gruffut etiuet’, ‘Ryuyg ut kessar’. ‘Nyd newidaf naf vn awruet a nep’. ‘Amgylch dyganwy mwyfwy y met’; ‘Ny cheif seis y dreis y droeduet oe vro / Nys oes o gymro y gymrodet’. Mae’r ail awdl yn ei alw’n ‘haelryw o hil Beli hir’, ‘Aeruleit arwreit o eryri’, a’i rym yn cyrraedd ‘hyd teiui’ ac ‘O bwlffort … Hyd eithaf kedweli’. Mae’r drydedd yn cofio ‘Brynn derwin clo byddin clodryt’, brwydr 1255, ‘Yg gymysc aruon ac eityonyt’.",
        "The fourth awdl gives him the three crowns of Wales: ‘Taleithawc … aberfraw’, crowned lord of Aberffraw in Gwynedd, ‘Talheithawc … dinefwr’, of Dinefwr in the south, ‘Talheithawc mathraual’, of Mathrafal in Powys, ‘y teir taleith’, the three diadems. The fifth sings his road: the hooves of his horses would go as far as Cornwall, ‘hyd gernyw’; he rules the people of Powys and the south; he fights in Rhos and in Pembroke; he is like Arthur with a spear of steel, ‘Mai arthur waew dur’. And then the line that gives the poem its fame: ‘Gwir urenin kymry kymreisc donyeu’, the true king of the Welsh, with Welsh gifts.",
        "Mae’r bedwaredd awdl yn rhoi iddo dair taleith Cymru: ‘Taleithawc deifnawc dyfynyeith aberfraw’, ‘Talheithawc aruawc aerbeith dinefwr’, ‘Talheithawc mathraual meith yw dy deruyn’, ‘y teir taleith’. Mae’r bumed yn canu ei lwybr: ‘Llyw yw hyd gernyw aed garnet y ueirch’; ‘Llywydr pobyl powys ar deheu’; ‘Yn ros a phenuro’; ‘Mai arthur waew dur’. Ac yna’r llinell sy’n rhoi i’r gerdd ei henwogrwydd: ‘Gwir urenin kymry kymreisc donyeu’.",
        ["llywelyn-ap-gruffudd"], "g:person-llywelyn-ap-gruffudd"),
    "elidir-dadolwch-llywelyn": ("Elidir Sais’s plea to Llywelyn the Great", "Dadolwch Elidir Sais i Lywelyn ab Iorwerth", "llf", _LL, _LL, "llywelyn", "es",
        "A poem of reconciliation: cuckoos in May and wine from the horn, Taliesin and Myrddin, counsel to a prince, and a poet who longs to be taken back.",
        "Cerdd gymod: cogau Mai a gwin o’r corn, Taliesin a Myrddin, cyngor i dywysog, a bardd sy’n hiraethu am gael ei dderbyn yn ôl.",
        "The heading calls it a ‘dadolwch’, a poem of reconciliation. It opens with the way things are: ‘Gnawd yr yfawdd glyw gloyw win o fual’, a lord drinks bright wine from the horn; ‘Gnawd cathleu cogeu cyntefin’, cuckoos sing in May; the ear of corn grows from the shoot. But the poet has no peace, only longing, ‘Hiraeth’. Then Llywelyn comes like a lion, and God and Mary smile. The poet is not used to such songs, he says, and he looks to the songs of Taliesin, ‘cerddau Taliessin’, and to what Myrddin foretold, ‘Ry ddywawd oi farddwawd Ferddin’.",
        "Mae’r pennawd yn ei galw’n ‘dadolwch’. Mae’n agor â threfn pethau: ‘Gnawd yr yfawdd glyw gloyw win o fual’; ‘Gnawd cathleu cogeu cyntefin’; ‘Gnawd y tyf tywys o egin’. Ond nid oes llonydd i’r bardd, dim ond ‘Hiraeth’. Yna ‘Dothyw llew’, a ‘Duw a mair a chwair yn chwerthin’. ‘Ni rybum gerddennin’, medd y bardd, ac mae’n edrych at ‘cerddau Taliessin’ ac at yr hyn a ‘Ry ddywawd oi farddwawd Ferddin’.",
        "Then counsel for a prince: ‘Bydd wrth wann gyfran gywrenin’, be fair to the weak; be generous to the true-born; be bold in battle, and drive out England, ‘Dilein Loegr’. The poet tells Llywelyn his anger has weighed on him, ‘Dy far Llywelyn a fu fawr i drwm’, heavier than any loss of wealth. Mordaf and your great father were the most generous of givers, ‘Haelaf oedd Fordaf ath fawrdad’, and no other land gives to me. It ends with Llywelyn as the brave lord of the great line of Merfyn, ‘cenedl fawr Merfyn’.",
        "Yna cyngor i dywysog: ‘Bydd wrth wann gyfran gywrenin’; ‘Bydd iawn llary wrth gorddau iownllin’; ‘Bydd wrddrud aer ddylud ddilin’, a ‘Dilein Loegr’. Mae’r bardd yn dweud wrth Lywelyn fod ei lid wedi pwyso arno, ‘Dy far Llywelyn a fu fawr i drwm’, yn drymach na cholli cyfoeth. ‘Haelaf oedd Fordaf ath fawrdad am ged’, a ‘Nym gedynt arallwlad’. Mae’n gorffen â Llywelyn yn ‘Glew llawr cenedl fawr Merfyn’.",
        ["llywelyn-fawr"], "g:person-llywelyn-fawr"),
    "elidir-ednyfed-fychan": ("Elidir Sais’s englynion for Ednyfed Fychan and Tegwared", "Englynion marwnad Ednyfed Fychan a Thegwared ab Iarddur", "46", "Ednyfed Fychan and Tegwared ab Iarddur", "Ednyfed Fychan a Thegwared ab Iarddur", "ednyfed", "es",
        "A poet weeps at a new grave: Ednyfed Fychan, steward of the princes, and Tegwared, brave as Cai and Bedwyr.",
        "Bardd yn wylo wrth fedd newydd: Ednyfed Fychan, distain y tywysogion, a Thegwared, dewr fel Cai a Bedwyr.",
        "‘Uwch ben bedd newydd Ednyfed y bum’, I stood above the new grave of Ednyfed, the englynion begin, ‘Ym bu deigr hyd arffed’, and my tears ran down to my lap. Ednyfed was the dread of England and a man of fine deeds. The deeds of Tegwared, too, are under the earth now; poets were glad in his good fortune, and his spear was often bloody. Generous Ednyfed Fychan, ‘Llary Ednyfed fychan’, was a giant in the fight.",
        "‘Uwch ben bedd newydd Ednyfed y bum / Ym bu deigr hyd arffed’, mae’r englynion yn dechrau. Roedd Ednyfed yn ‘Cymraw Lloegr’, yn ‘Cyman ced wychran weithred’. Mae ‘Gweithred Tegwared gynt y gweryd llawr’; roedd y beirdd yn ‘Llawen … oi wynfyd’, a ‘Gnawd oedd ei wayw yn waedlyd’. Roedd ‘Llary Ednyfed fychan’ yn gawr yn y frwydr.",
        "The poet asks heaven for both, ‘Tegwared Ednyfed nef’; their blows were like those of Cai and Bedwyr, ‘Arfod Cai a Bedwyr’, Arthur’s warriors. What the earth nurtures it takes back again, ‘Or a fag daear hi ai dwg’, her children and her people. They were dragons, plain to see in battle, but now they lie close as honeysuckle round a branch, ‘Fal gwyddfid cylch gwrysgen’, and God the Lord honours them above. In the old copy the last englyn breaks off after its first words, ‘Uch ben ys’.",
        "Mae’r bardd yn gofyn am y nef i’r ddau, ‘Tegwared Ednyfed nef’; roedd eu hergydion fel ‘Arfod Cai a Bedwyr’, milwyr Arthur. ‘Or a fag daear hi ai dwg ai phlant’. Roeddent yn ddreigiau, ‘amlwg’ yn y gad, ond yn awr maent ‘Fal gwyddfid cylch gwrysgen’, ac ‘Ai peirch Duw dofydd uch ben’. Yn yr hen gopi mae’r englyn olaf yn torri ar ôl ei eiriau cyntaf, ‘Uch ben ys’.",
        ["ednyfed-fychan"], "g:place-menai"),
    "elidir-hywel-ab-arthen": ("Elidir Sais’s elegy for Hywel ab Arthen", "Marwnad Hywel ab Arthen gan Elidir Sais", "es", "Hywel ab Arthen", "Hywel ab Arthen", "hywel", "es",
        "Fourteen lines on one rhyme for a brave man and a friend of poets, ending with a wish to rise at the age of thirty before the knees of God.",
        "Pedair llinell ar ddeg ar un odl i ŵr dewr a chyfaill beirdd, yn gorffen â dymuniad i godi’n ddeg ar hugain oed gerbron gliniau Duw.",
        "‘Hoed an cyferyw cyfarwydd / Yw duw’: the poem opens with grief, and God who knows it. The life of a brave man is ended, ‘Hoeddl dewrwr can deryw’, and the generous one lies cold. ‘Hylawch cerdd oedd ef’, he was a protector of song, and he was pure, without sin to the end. Every one of the fourteen lines ends on the same rhyme, ‘-wydd’.",
        "‘Hoed an cyferyw cyfarwydd / Yw duw am ein diheurwydd’: mae’r gerdd yn agor â galar, a Duw sy’n ei adnabod. ‘Hoeddl dewrwr can deryw ymgwydd’, ac mae’r hael yn gorwedd yn oer. ‘Hylawch cerdd oedd ef yngherthrwydd’, ac roedd yn ‘Pur … diben dibechrwydd’. Mae pob un o’r pedair llinell ar ddeg yn gorffen ar yr un odl, ‘-wydd’.",
        "Before the green turf closes over him the poet knows the pang of death is no stranger, ‘Gloes angeu nid anghyfarwydd’, and that the generous wait a long time in the grave. It ends with a wish: ‘Ys bwyf yn oed dyn dengmlwydd ar hugain / Rhag deulin fy Arglwydd’, may I be at the age of a man of thirty before the knees of my Lord. The old teachers said that all the dead would rise at the age of Christ in his prime, and the poet asks to stand there so.",
        "Cyn i’r dywarchen las gau drosto mae’r bardd yn gwybod nad yw ‘Gloes angeu nid anghyfarwydd’, a bod yr haelion yn aros yn hir yn y bedd. Mae’n gorffen â dymuniad: ‘Ys bwyf yn oed dyn dengmlwydd ar hugain / Rhag deulin fy Arglwydd’. Dywedai’r hen athrawon y codai’r holl feirw yn oed Crist yn ei anterth, ac mae’r bardd yn gofyn am sefyll yno felly.",
        [], "g:trea-red-book"),
    "elidir-rhodri-ab-owain": ("Elidir Sais’s elegy for Rhodri ab Owain", "Marwnad Rhodri ab Owain gan Elidir Sais", "95", "Rhodri ab Owain Gwynedd", "Rhodri ab Owain Gwynedd", "rhodri", "es",
        "An elegy that starts with Mary and heaven, with the five loaves and the fishes, and comes down to grief for a son of Owain Gwynedd who gave horses and harness.",
        "Marwnad sy’n dechrau gyda Mair a’r nef, gyda’r pum torth a’r pysgod, ac yn dod i lawr at alar am fab i Owain Gwynedd a roddai feirch a seirch.",
        "After a first line to Mary, ‘Da ym goreu Mair’, the poem turns to God, ‘Celfyddyd wasanaeth / Colofn nef’, the pillar of heaven, the maker of every good work, and the poet asks to be placed in the kingdom of heaven, ‘Lleha fi fy rhi yn rhyolaeth nef’. He remembers the miracle of the five loaves and the fishes, ‘Y pum torth ar pysg’, when Christ shared out a fair portion to a great crowd. His lord’s riches no tongue could tell.",
        "Ar ôl llinell gyntaf i Fair, ‘Da ym goreu Mair’, mae’r gerdd yn troi at Dduw, ‘Celfyddyd wasanaeth / Colofn nef’, ac mae’r bardd yn gofyn ‘Lleha fi fy rhi yn rhyolaeth nef’. Mae’n cofio ‘Y pum torth ar pysg pysgaduriaeth gwyr’, pan ‘Cyfran deg ei dygiaw a wnaeth’ i lu mawr. ‘Cyfoethau fy rhen nis rhydraeth tafawd’.",
        "Then the grief: ‘Hir ydd wyf oddnwyf yn alaeth’, long have I been without joy, in mourning; ‘Gwae brydain’, woe to Britain for its rightful lord. Rhodri was the giver of harness and horses for riding, ‘Rhoddi seirch a meirch marchogaeth’, and the humbler of England. ‘Och Dduw a ddaw ef etwaeth’, O God, will he come again? No living man has his own way; God has the victory. It ends with a prayer: Lord of heaven, take this lord into your lordship, ‘Argledr hwn ith arglwyddiaeth’.",
        "Yna’r galar: ‘Hir ydd wyf oddnwyf yn alaeth’; ‘Gwae brydain am briodoriaeth’. Roedd Rhodri’n ‘Rhoddi seirch a meirch marchogaeth’, ac yn ‘Echwng Lloegr’. ‘Och Dduw a ddaw ef etwaeth’. ‘Dyn yn fyw ni fedd oi arfaeth / Duw a fedd oi fuddugoliaeth’. Mae’n gorffen â gweddi: ‘Arglwydd nef nodded ddarparaeth / Argledr hwn ith arglwyddiaeth’.",
        ["owain-gwynedd"], "g:place-aberffraw"),
    "elidir-holy-week": ("Elidir Sais to God: the days of Holy Week", "Awdl Elidir Sais i Dduw: ‘Rhaid yw ymddillwng’", "es", *_GOD, "god", "es",
        "A poem of penance that walks through Holy Week day by day, from Judas’s Wednesday to the Sunday sunrise, and warns of the eight deadly sins.",
        "Cerdd benyd sy’n cerdded drwy’r Wythnos Fawr ddydd wrth ddydd, o ddydd Mercher Jwdas hyd godiad haul y Sul, ac yn rhybuddio am yr wyth pechod marwol.",
        "‘Rhaid yw ymddillwng tylluedd pressent’, I must free myself from this present world, the poem opens, for its vanity hurries on. The poet ran in sin, and asks the Trinity to bring him out of his distress. There are three ways the heirs of God will come to the Judgement; Eve took the apple and paid for it; Moses said it, and God says it: a measure will be laid on every folly. Best is to make peace with God before you go to the grave, ‘Cymmodi a Duw cyn mud ym medd’.",
        "‘Rhaid yw ymddillwng tylluedd pressent / Canys pryssyr ei hoferedd’, mae’r gerdd yn agor. ‘Rhedais o bechawd’, ac mae’r bardd yn gofyn ‘Trindod am dycco o'm dygnedd’. ‘Teirffordd y deuant etifedd ar Dduw / Yn y ddyfydd pawb i'r frawd gyhedd’; ‘Gomeddws Efa afal’; ‘Messur a ddodir ar bob maswedd / Moesen ai dywawd a Duw ai medd’. Gorau yw ‘Cymmodi a Duw cyn mud ym medd’.",
        "Then the second part walks through Holy Week. At Shrovetide a man should find a priest, ‘Periglawr ei gymryd’; Christ fasted forty days. ‘Am Ddiw merchyr y brad dybu bryd Iudas’, on Wednesday the betrayal came into Judas’s mind; on Thursday they seized Jesus; ‘Duw gwener bu crau’, Friday was blood, and the cross; on Saturday he went into the grave; ‘Duw Sul … y cyfyd haul / Cyfodes oi weryd’, on Sunday, at the hour the sun rises, he rose from his grave and led his children out of the cold swamp of hell. There are eight deadly sins, and the worst of the eight is pride, ‘gwaethaf syberwyd’. " + _RB[0],
        "Yna mae’r ail ran yn cerdded drwy’r Wythnos Fawr. ‘Goreu yw i ddyn diw ynyd peri / Periglawr ei gymryd’; ‘Dirwest Duw bu deugain pryd’. ‘Am Ddiw merchyr y brad dybu bryd Iudas’; ‘A difiau … Daly Iessu’; ‘Duw gwener bu crau bu creulyd’; ‘Duw Sadwrn ys aeth ys eithyd ym medd’; ‘Duw Sul dwysaf cof awr y cyfyd haul / Cyfodes oi weryd’, ac arweiniodd ei blant ‘O oerwern Uffern’. ‘Wyth brifwyd y sydd ys enbyd / Or wyth gwyth gwaethaf syberwyd’. " + _RB[1],
        [], "g:trea-red-book"),
    "elidir-jerusalem": ("Elidir Sais to God: the Judgement and the fall of Jerusalem", "Awdl Elidir Sais i Dduw: ‘Dir fydd ym brofi’", "jer", *_GOD, "jerusalem", "es",
        "Christ will come on Judgement Day; the poet will be God’s poet after Myrddin; and Jerusalem has fallen to Saladin.",
        "Daw Crist ar Ddydd y Farn; bydd y bardd yn fardd i Dduw ar ôl Myrddin; ac mae Caersalem wedi syrthio i Saladin.",
        "‘Dir fydd ym brofi’, I must taste death, the poem opens, like all of this frail world. Christ will come on the Day of Judgement, gentle and brave, ‘Crist a ddaw yn war yn wrawl dyddbrawd’; the good will be called to God, the wicked will stay in the fire of hell. The poet calls on Mary and Peter, Mary and Paul, and asks the Lord of heaven to hear him. Then a new beginning: ‘It tad cyfarchaf’, I greet the Father, and the Son and the bright Holy Spirit. ‘Llathraid fy marddair wedi merddin’, bright is my poet’s word after Myrddin, and ‘Bardd fyddaf i Dduw hyd tra fwyf ddyn’, I will be a poet to God as long as I am a man.",
        "‘Dir fydd ym brofi cyd coed breuawl byd’, mae’r gerdd yn agor. ‘Crist a ddaw yn war yn wrawl dyddbrawd’; ‘A fo da ef gelwir dwywawl / A fo drwg a drig yn ddidawl / Yn nhaerdan affan uffernawl’. Mae’r bardd yn galw ar ‘Mair a phedr Maria a Phawl’, ac yn gofyn ‘Erglyw fi arglwydd’. Yna dechrau newydd: ‘It tad cyfarchaf rhwydd af fy rhen / Ac ir mab ar yspryd gloywbryd glan’. ‘Llathraid fy marddair wedi merddin’, a ‘Bardd fyddaf i Dduw hyd tra fwyf ddyn’.",
        "He asks for shelter from the cold swamp of hell, and then the news: ‘Am fedd Crist creawdr’, for the tomb of Christ the creator, ‘Trais Ierusalem gan sy ladin’, Jerusalem seized by Saladin, a second hidden wound. His grief is enough, he says, and grief comes closer to home as well, for the great line of Maelgwn, and all Gwynedd laments, ‘Hyd ymdeu gwynedd am ei gwynfan’. The sky is torn, the fair weather late. It ends with the Trinity: ‘Can wyd tri’, since you are three, and one. " + _RBJ[0],
        "Mae’n gofyn am gysgod ‘Rhac oerwern gethern Uffern affan’, ac yna’r newyddion: ‘Am fedd Crist creawdr’, ‘Trais Ierusalem gan sy ladin / Ac ail dirglais’. Mae ei alar yn ddigon, ‘I'm ddigawn galar’, ac mae galar yn nes adref hefyd, ‘hil mawr maelgwn’, a ‘Hyd ymdeu gwynedd am ei gwynfan’. ‘Neud amddwll awyr neud hwyr hinon’. Mae’n gorffen â’r Drindod: ‘Can wyd tri nid rhaid yt amgen’. " + _RBJ[1],
        [], "g:trea-red-book"),
    "elidir-mawr-o-wr": ("Elidir Sais to God: the maker of sun and moon", "Awdl Elidir Sais i Dduw: ‘Mawr o wr’", "es", *_GOD, "god", "es",
        "Line after line begins ‘Ef’, He: He made the earth, the sun, the moon and the tides; and a poet asks to be God’s servant before the turf covers him.",
        "Llinell ar ôl llinell yn dechrau ag ‘Ef’: Ef a wnaeth y ddaear, yr haul, y lloer a’r llanw; a bardd yn gofyn am fod yn was i Dduw cyn i’r dywarchen ei orchuddio.",
        "‘Mawr o wr ei ddawn’, great of gift is the man who came to me: the poem opens with Jesus, son of Mary, ‘mab kwas Mair o Iesu’, born blessed. Then line after line begins ‘Ef’, He: ‘Ef wnaeth daear’, He made the earth; ‘Ef gwnaeth haul hwylfawr lewychu’, He made the great sun to shine; ‘Ef gwnaeth lloer’, He made the moon and its light in the dark; ‘Ef gwnaeth trai a llanw’, He made the ebb and the flood, and the rule of the worlds. Traitors wished to betray Christ, but cruelty had no power over him.",
        "‘Mawr o wr ei ddawn a ddyfu ym rhyd / I fryd mab kwas Mair o Iesu’, mae’r gerdd yn agor, ‘Mad ganed’. Yna mae llinell ar ôl llinell yn dechrau ag ‘Ef’: ‘Ef wnaeth daear’; ‘Ef gwnaeth haul hwylfawr lewychu’; ‘Ef gwnaeth lloer a llewych or du’; ‘Ef gwnaeth trai a llanw a llwyr feddu byd’. ‘Mynnesynt fradwyr fredychu Crist / Creulonedd heb allu’.",
        "Adam’s children tried to hide from the Lord and not confess their sin, and Eve with them, but God knew. The poet’s best gift from his Lord is fluent speech, the craft of making songs in the chief tongue to praise the Trinity, ‘Pryddestawd wawd or trindawd traethu’. ‘Gwaith dedwydd yw dadolychu’, it is a blessed work to make peace with God, before the grave and the turf on every side, ‘Tywarchen o bobtu’. It ends: may God summon me to heaven, ‘ym dyfynnu nef’, under his protection and into his household.",
        "Ceisiodd ‘Plant Addaf rhag addef i bechu’ guddio rhag yr Arglwydd, ‘Ac Efa’ gyda hwy, ond ‘Gwybid Duw’. Rhodd orau’r bardd gan ei Arglwydd yw ‘Rhwydd araith o brifiaith brydu’, i ‘Pryddestawd wawd or trindawd traethu’. ‘Gwaith dedwydd yw dadolychu / Cyn cystwng clwyf cyfrwng claddu’, cyn y bedd a’r ‘Tywarchen o bobtu’. Mae’n gorffen: ‘Am dyfynno Duw ym dyfynnu nef / Ar ei nawdd ai deulu’.",
        [], "g:trea-red-book"),
    "elidir-awdl-dduwiol": ("Elidir Sais’s godly awdl: I saw Llywelyn", "Awdyl dduwiol Elidir Sais", "es", *_GOD, "god", "es",
        "Look at your life before you go to your grave: the poet saw Llywelyn and the lords of Gwynedd and the south, and all of it passed like the turning tide.",
        "Edrych ar dy fuchedd cyn mynd i’th fedd: gwelodd y bardd Lywelyn ac arglwyddi Gwynedd a’r de, ac aeth y cyfan heibio fel troad y llanw.",
        "‘Brenhin gogonhet’, King of glory, the poem opens, whose work is noble; but some break his commandments and keep company with thieves. ‘Edrych dy vuched kyn myned ith ved’, look at your life before you go to your grave, the poet says to the sinner, for every debt will be paid before Jesus. Woe to those who trust in their wrongs. Then the poem looks back on the poet’s own life: ‘Gueleis Lyuelyn luoed eil Mervyn’, I saw Llywelyn of the hosts, a second Merfyn, and the bounds of Wales in his host; ‘Gueleis bennaetheu guyned a deheu’, I saw the chiefs of Gwynedd and the south, pillars of battle; I saw men in battle and war horses, wine and feasting every day.",
        "‘Brenhin gogonhet breinyaul y ueithret’, mae’r gerdd yn agor; ond mae rhai’n ‘Torri ygguahardon a chynnal lladron’. ‘Edrych dy vuched kyn myned ith ved’, medd y bardd, ‘Bot yn dir talu ger bron yr Iessu’. Yna mae’r gerdd yn edrych yn ôl ar fywyd y bardd: ‘Gueleis Lyuelyn luoed eil Mervyn / A chymry tervyn yn y tyrva’; ‘Gueleis bennaetheu guyned a deheu / Colofynnan cadeu’; ‘Gueleis uyr yn trin a meirch mysterin / A guin a guerin’; ‘Gueleis liossyd a chyved beunyd’.",
        "‘Hynny aeth heibyau mal ymchoel dylau’, all that passed away like the turning of the flood, and everyone is leaving. No rich man lives long. Then Christ at the Judgement shows his wounds, the nails, the blood and the cross: ‘Hynn a unaethum i beth a unaethost di’, this is what I did; what did you do? says Christ. The misers and the deceivers will see their penance in hell, and the good will see the glory of heaven, and the poem ends with the joy of a feast that never ends, ‘y uled ni dervyd’. The Myvyrian prints it from the Red Book of Hergest.",
        "‘Hynny aeth heibyau mal ymchoel dylau / Mae paub yn adau’. ‘Ny cheiff cyvoethauc vot yn hir hoedlauc’. Yna mae Crist yn y Farn yn dangos ‘ffrouylleu ae holl archolleu / Ae gethreu ae greu ae groc’: ‘Hynn a unaethum i beth a unaethost di / Med Crist Celi’. Bydd ‘kebydyon’ a thwyllwyr yn gweld eu penyd yn uffern, a’r da yn gweld ‘nef ogonet’, ac mae’r gerdd yn gorffen â ‘leuenyd y uled ni dervyd’. Mae’r Myvyrian yn ei hargraffu o Lyfr Coch Hergest.",
        ["llywelyn-fawr"], "g:trea-red-book"),
    "elidir-gogonawl-arglwydd": ("Elidir Sais: glorious Lord", "Elidir Sais: ‘Gogonawl Arglwydd’", "es", *_GOD, "god", "es",
        "A short awdl of prayer from the Red Book, every line ending ‘-awl’: Lord of heaven and earth, keep me from the cold swamp of hell.",
        "Awdl fer o weddi o’r Llyfr Coch, pob llinell yn gorffen ag ‘-awl’: Arglwydd nef a llawr, cadw fi rhag oerwern uffern.",
        "‘Gogonaul Argluyd gogonaul’, glorious Lord, glorious, the poem opens, glorious King, divine and all-knowing. ‘Differ vi vy ri’, defend me, my King, ruler of the spirit, from the treachery of the frail world and the pains of hell. Christ is gifted and without sorrow, his cross full of virtue, and the poet remembers the Friday of the passion, ‘dyd gueneraul’.",
        "‘Gogonaul Argluyd gogonaul / Gogonet vrenin Deuin duyaul’, mae’r gerdd yn agor. ‘Differ vi vy ri ruyf ysprydaul’, ‘rac brat breuaul gymlegyt’ a ‘boen uffernawl’. Mae Crist yn ‘Donyauc didrist’, a’i ‘groes rinuedaul’, ac mae’r bardd yn cofio ‘dyd gueneraul’, dydd Gwener y dioddefaint.",
        "He greets the Lord who received the host of the baptised, and asks for a place of happiness, ‘yn lle dedvaul’. ‘Argluyd Nef a llaur’, Lord of heaven and earth: ‘Ardeluaf o'th nawd’, I claim your protection against the fiery fold of hell, its cold and ugly swamp, its deathly bondage. The short poem ends with a poor man asking, ‘Erglyu die tlaud yn gnodaul erchi’, hear the poor man who asks as he always does. Every line of it ends on the same rhyme, ‘-awl’. The Myvyrian prints it from the Red Book of Hergest.",
        "Mae’n cyfarch yr Arglwydd a ‘Erbynieist llyuieist llu bedydyaul’, ac yn gofyn am le ‘yn lle dedvaul’. ‘Argluyd Nef a llaur guaur guerinaul’: ‘Ardeluaf o'th nawd rac taud tanaul’, ‘Oer hagyruern gethern gaethraut varuaul’. Mae’r gerdd fer yn gorffen â thlotyn yn gofyn: ‘Erglyu die tlaud yn gnodaul erchi’. Mae pob llinell yn gorffen ar yr un odl, ‘-awl’. Mae’r Myvyrian yn ei hargraffu o Lyfr Coch Hergest.",
        [], "g:trea-red-book"),
    "llywelyn-fardd-cedifor": ("Llywelyn Fardd’s elegy for Cedifor ap Genillin", "Marwnad Cedifor ap Genillin gan Llywelyn Fardd", "ced", "Cedifor ap Genillin", "Cedifor ap Genillin", "cedifor", "lf",
        "A chain of englynion, each picking up the last word of the one before: Cedifor of Argoed is dead, and the generous line of Bleddyn passes like trees before the wind.",
        "Cadwyn o englynion, pob un yn codi gair olaf yr un o’i flaen: mae Cedifor o Argoed wedi marw, ac mae haelion hil Bleddyn yn darfod fel coed rhag y gwynt.",
        "‘Cedifor eurgorf o Argoed’, golden Cedifor of Argoed, the poem opens, a weapon for his people. These are englynion linked in a chain: the last word of one is the first of the next, ‘erioed … Erioed’, ‘gwahalieth … Gwahalieth’, ‘mor nawd … Mor nawd’. Death has come as a steady tax, the poet says, and a nobleman’s life is a frail thing, ‘Hoedl breyr breuawl o beth’. My song is in my heart, ‘Fy ngherdd yn fy ngheudawd’, in the singing of an elegy.",
        "‘Cedifor eurgorf o Argoed pan oedd / Arf cyhoedd’, mae’r gerdd yn agor. Englynion cadwynog yw’r rhain: gair olaf un yw gair cyntaf y nesaf, ‘erioed … Erioed’, ‘wahalieth … Gwahalieth’, ‘mor nawd … Mor nawd’. Daeth angau fel ‘dyfal dreth’, medd y bardd, ac mae ‘Hoedl breyr breuawl o beth’. ‘Fy ngherdd yn fy ngheudawd / Ynghaniad marwnad’.",
        "The men of Meirionnydd are unlucky now, ‘Maon Meirionnydd’, and after Cedifor, the horseman of battle, ‘Sefid Duw gan Fadawg’, may God stand by Madog. ‘Hoedlfyrrion haelion hil Bleddynt’, short-lived are the generous of the line of Bleddyn, and heavy on me their grief: ‘Fal y derfydd gwydd rhag gwynt’, they pass as the trees pass before the wind. The poet remembers taking Cedifor’s gold and silver, his gifts. No one was ever like him for giving. It ends: ‘Neud gweryd cyd Cedifor’, the earth is Cedifor’s companion now.",
        "Mae ‘Maon Meirionnydd’ yn anffodus yn awr, ac ar ôl ‘Cedifor cad farchawg’, ‘Sefid Duw gan Fadawg / Hirwalch balch’. ‘Hoedlfyrrion haelion hil Bleddynt / Trwm arnaf eu lletcynt’: ‘Fal y derfydd gwydd rhag gwynt’. Mae’r bardd yn cofio ‘Cymmerais i aur a'i ariant attaf’. ‘Ni bu digyflu digyfludd am rodd’. Mae’n gorffen: ‘Neud gweryd cyd Cedifor’.",
        ["madog-ap-maredudd", "bleddyn-ap-cynfyn"], "g:place-mathrafal"),
    "llywelyn-fardd-owain-gwenwynwyn": ("Llywelyn Fardd to Owain ap Gruffudd ap Gwenwynwyn", "Awdl Llywelyn Fardd i Owain ap Gruffudd ap Gwenwynwyn", "ogw", "Owain ap Gruffudd ap Gwenwynwyn", "Owain ap Gruffudd ap Gwenwynwyn", "owain-gw", "lf",
        "An awdl on one rhyme for the heir of southern Powys, that ends with the words it began with: the terror of London, a Nudd for giving, famous as far as Rome.",
        "Awdl ar un odl i etifedd de Powys, sy’n gorffen â’r geiriau y dechreuodd â hwy: dychryn Llundain, Nudd am roi, enwog hyd Rufain.",
        "‘Clod ysgain Ywain clod ysgain’, the poem opens, Owain’s fame, wide fame, and every one of its forty lines ends on the rhyme ‘-ain’. He is a fearless pillar with a golden shield, a hero great and handsome, ‘Arwr mawr prydfawr warant Prydain’, the guarantor of Britain, and the dread of London, ‘orofn Llundain’. He is an eagle of the brave men of the east, ‘eryr dewrwyr dwyrain’.",
        "‘Clod ysgain Ywain clod ysgain’, mae’r gerdd yn agor, ac mae pob un o’i deugain llinell yn gorffen ar yr odl ‘-ain’. Mae’n ‘Cleu eofn golofn aur ei goelfain’, yn ‘Arwr mawr prydfawr warant Prydain’, ac yn ‘orofn Llundain lawr’. Mae’n ‘Aer bybyr eryr dewrwyr dwyrain’.",
        "‘Mab Gruffudd’, son of Gruffudd, and ‘Wyr Gwenwynwyn’, grandson of Gwenwynwyn, he is a Nudd in giving, ‘Ef Nudd’, Nudd Hael of the old stories, a golden king. Then a long run of lines begins ‘Rh’: he is the ruler with a red spear, the lord who binds and keeps Mechain, whose wealth is famous as far as Rome, ‘hyd yn Rhufain’. It ends where it began, ‘Clwyd ysgwyd clod ysgain’, a shield of wide fame, so that the song comes round like a ring.",
        "Mae ‘Mab Gruffudd’ ac ‘Wyr Gwenwynwyn’ yn Nudd wrth roi, ‘Ef Nudd ced ddiludd’, Nudd Hael yr hen chwedlau, yn ‘Eur-frenhin’. Yna mae rhes hir o linellau’n dechrau â ‘Rh’: ‘Rhi rhuddbar’, ‘Rhwyf ddifradw rhwym achadw mechain’, ‘Rheufedd nid rhyfedd hyd yn Rhufain’. Mae’n gorffen lle y dechreuodd, ‘Clwyd ysgwyd clod ysgain’, fel bod y gân yn dod yn ôl fel modrwy.",
        ["gwenwynwyn"], "g:place-mathrafal"),
    "llywelyn-fardd-owain-fychan": ("Llywelyn Fardd’s englynion to Owain Fychan: a plea for peace", "Englynion Llywelyn Fardd i Owain Fychan ap Madog", "of", "Owain Fychan ap Madog", "Owain Fychan ap Madog", "owain-fychan", "lf",
        "A lord is angry with his poet, and the poet sings for peace: he would not leave his lord to go as far as Rome, and a salmon does not leave the sea.",
        "Mae arglwydd yn ddig wrth ei fardd, a’r bardd yn canu am heddwch: ni adawai ei arglwydd i fynd hyd Rufain, ac nid yw’r gleisiad yn gadael y môr.",
        "The heading says Llywelyn Fardd made these englynion for Owain Fychan son of Madog when Owain had come to suspect him of a wrong; after the first englyn the old book adds a line of its own: then Owain set his displeasure on Llywelyn Fardd, and he sang these englynion. ‘Ni hepgoraf fy rhwyf hyd Rufain’, I will not give up my lord even for Rome, the best young man in Britain, ‘Goreu gwas ym Mhrydain’. ‘Dedwydd a gar dadolwch’, happy is he who loves reconciliation. ‘O dywedais drwg o dramgwydd synwyr’, if I spoke wrong from a slip of sense, the poet says, I will tell it truly, and I call on God about Owain’s anger.",
        "Mae’r pennawd yn dweud i Lywelyn Fardd lunio’r englynion hyn i Owain Fychan ap Madog pan ddaethai Owain i’w amau o gamwedd; ar ôl yr englyn cyntaf mae’r hen lyfr yn ychwanegu llinell ei hun: ‘Yna dodes Ywain ei anfodd ar Lywelyn Fardd, ac y cant yntau yr englynion.’ ‘Ni hepgoraf fy rhwyf hyd Rufain ygwys / Goreu gwas ym Mhrydain’. ‘Dedwydd a gar dadolwch’. ‘O dywedais drwg o dramgwydd synwyr’, medd y bardd, ac mae’n galw ‘Dduw arglwydd am arglais Ywain’.",
        "He asks for peace for what he sang, ‘Heddwch ym am a genais’; it is natural for a generous man to earn praise, ‘Gnawd i hael haeddu moliant’, and Owain is of the line of Madog, of the people of Merfyn. Englyn after englyn asks: the poet wants a faithful answer from the eagle of the spears; ‘Nawdd Duw yn eich cylch’, God’s protection around you. ‘Llochiad gwlad hygad bydd hygar wrthyf’, protector of the land, be kind to me. And it ends with an image of loyalty: ‘Ni hepgyr gleisiad glas for’, the salmon does not leave the blue sea.",
        "Mae’n gofyn ‘Heddwch ym am a genais’; ‘Gnawd i hael haeddu moliant’, ac mae Owain o ‘Hil Madawg’, yn ‘Hael Merfyniawn’. Englyn ar ôl englyn mae’n gofyn: ‘Archaf ytt atteb diwair / Eryr ongyr’; ‘Nawdd Duw yn eich cylch calchdoed’. ‘Llochiad gwlad hygad bydd hygar wrthyf’. Ac mae’n gorffen â llun o ffyddlondeb: ‘Ni hebaf gan ei hebgor / Ni hepgyr gleisiad glas for’.",
        ["madog-ap-maredudd"], "g:place-llangollen"),
    "llywelyn-fardd-llywelyn": ("Llywelyn Fardd to Llywelyn ab Iorwerth: every other line begins ‘Hand’", "Awdl Llywelyn Fardd i Lywelyn ab Iorwerth: ‘Handid’", "ll2", _LL, _LL, "llywelyn", "lf",
        "Twenty-two lines, every one beginning ‘Hand-’: the poet and his lord, as fine together as Lludd and Llefelys in talk, and Llywelyn of the line of great Owain.",
        "Dwy linell ar hugain, pob un yn dechrau â ‘Hand-’: y bardd a’i arglwydd, mor gain gyda’i gilydd â Lludd a Llefelys yn ymddiddan, a Llywelyn o hil Owain mawr.",
        "Every line of this short awdl begins with the same word, ‘Hand-’, it is, it shall be, and the lines turn between the poet and his lord. ‘Handid uyg gystlwn’, so is my kin, the poet begins; ‘Handwyf huawdyl was a wys yn llys’, may I be an eloquent man called to court, as fine as the talk of Lludd and Llefelys, ‘Val ymarwar llut a lleuelys’, the two royal brothers of the old story. ‘Handid uy arglwyt’, so is my lord, of a lineage without flaw.",
        "Mae pob llinell o’r awdl fer hon yn dechrau â’r un gair, ‘Hand-’, ac mae’r llinellau’n troi rhwng y bardd a’i arglwydd. ‘Handid uyg gystlwn nas gwn nas gwys’, mae’r bardd yn dechrau; ‘Handwyf huawdyl was a wys yn llys / Val ymarwar llut a lleuelys’, dau frawd brenhinol yr hen chwedl. ‘Handid uy arglwyt kyfrwyt kyfrwya / O ryw diamryw’.",
        "The poet is bold, he says, ‘mor ehofyn diofyn dilys’, as sure as the roof-beam that holds the two sides of a house. His lord’s forebears were of high blood; Llywelyn is an eagle of famous praise, the best of whelps like Cynon of old, ‘kynon vegys’. ‘Handym veirt heirtyon haelon’, we are splendid poets of generous men, ‘Am hil ywein mawr’, of the line of great Owain, Owain Gwynedd. It ends: ‘Handwyd lywelyn’, you are Llywelyn, the generous son of a hero, bright as lightning.",
        "Mae’r bardd yn hy, medd ef, ‘Handwyf mor ehofyn diofyn dilys / Or nennbren a deily y deu ystlys’. Roedd hynafiaid ei arglwydd ‘o vchelwrys’; mae Llywelyn yn ‘eryr clwyd clod enwerys’, ‘Yn oreu keneu kynon vegys’. ‘Handym veirt heirtyon haelon hwylurys / Am hil ywein mawr mae ae dengys’. Mae’n gorffen: ‘Handwyd lywelyn lwrw ddiechrys / O lary uab casnar llachar lluchvrys’.",
        ["llywelyn-fawr", "owain-gwynedd"], "g:person-llywelyn-fawr"),
    "llywelyn-fardd-arwyrain-owain": ("Llywelyn Fardd’s exaltation of Owain Gwynedd", "Arwyrain Owain gan Llywelyn Fardd", "og", "Owain Gwynedd", "Owain Gwynedd", "owain", "lf",
        "An arwyrain, a song of exaltation, for the dragon of Gwynedd: the poet’s journey to Powys and back, wine from Owain’s hand, and a battle where seven thousand seven hundred fell.",
        "Arwyrain, cân o ddyrchafiad, i ddraig Gwynedd: taith y bardd i Bowys ac yn ôl, gwin o law Owain, a brwydr lle syrthiodd saith mil a saith cant.",
        "‘Arwyrein ywein a gein ganaf’, I will sing the exaltation of Owain, the poem says: an arwyrain, a song to lift up a lord. The poet goes through open gates to his lord, ‘Ar pyrth agoret trwydet treidaf’, and loves him still, ‘a gereis ae i garaf heuyd’. He praises the soldier of the host on the shore of the Llwchwr, ‘traeth llychwr’. He tells of a journey to Powys, ‘Dygyrcheis i powys’, to Madog, and of coming back to seek his lord’s counsel: ‘Dothwyf attat’, I have come to you.",
        "‘Arwyrein ywein a gein ganaf’, medd y gerdd. Mae’r bardd yn mynd ‘Ar pyrth agoret trwydet treidaf’ at ei arglwydd, ac mae’n ‘Treideis a gereis ae i garaf heuyd’. Mae’n moli ‘Twryf torof traeth llychwr milwr’. Mae’n sôn am daith, ‘Dygyrcheis i powys pennes teckaf / Ar uadawc’, ac am ddod yn ôl i geisio cyngor ei arglwydd: ‘Dothwyf attat’.",
        "Owain is the eagle of Eryri, ‘Eryri getwi’, and the poet drank his wine from his own white hand, ‘Eryueis dy win oth wen adaf’, with gold and silver in his court. Then the lines run short: ‘Dragon dreic wyned / Dragon o uonhed’, dragon of Gwynedd, dragon by birth. ‘Mi a uum genhwch’, I was with you on the land of Deheubarth; when you met the hosts of England, ‘Seithmil a seith cant / Syrthyasant’, seven thousand and seven hundred fell. It ends with a greeting, ‘Hanpych guell’, and the poet commends Owain and his men to the generous Lord highest above.",
        "Owain yw ‘Eryr porth wygyr’, ‘Eryri getwi’, ac yfodd y bardd ‘Eryueis dy win oth wen adaf’, gydag ‘eur’ ac ‘aryant’ yn ei lys. Yna mae’r llinellau’n rhedeg yn fyr: ‘Dragon dreic wyned / Dragon o uonhed’. ‘Mi a uum genhwch … Ar tir deheubarth’; pan fu ‘gyfaruot … A lluoed lloegrwys’, ‘Seithmil a seith cant / Syrthyasant’. Mae’n gorffen â chyfarchiad, ‘Hanpych guell’, ac mae’r bardd yn cyflwyno Owain a’i wŷr ‘Yr haeluron vchot vchaf’.",
        ["owain-gwynedd"], "g:person-owain-gwynedd"),
    "llywelyn-fardd-cadfan": ("Llywelyn Fardd’s song to Cadfan: the church of Tywyn", "Canu i Gadfan gan Llywelyn Fardd", "cad", "Saint Cadfan and his church at Tywyn", "Sant Cadfan a’i eglwys yn Nhywyn", "cadfan", "lf",
        "A long song for the saint from Brittany and his white church by the sea: three altars, a crozier of miracles, Cadfan and his cousin Lleuddad of Enlli.",
        "Cân hir i’r sant o Lydaw a’i eglwys wen ger y môr: tair allor, bagl o wyrthiau, Cadfan a’i gefnder Lleuddad o Enlli.",
        "‘Y uoli caduan’, to praise Cadfan: the poet asks God for the gift, a fine awdl, and remembers that God kept Cadfan ‘Yn wr ac yn was’, as a man and as a boy, the son of Eneas. Cadfan came from Brittany, ‘Pan doeth o lydaw’, and his church stands between the sea and the hill, with three altars of wonderful miracles: ‘Allawr veir’, the altar of Mary, ‘Allawr bedyr’, the altar of Peter, and a third altar sent from heaven, ‘a anlloued o nef’. It is a white, limewashed church, ‘Eglwys wenn wyngalch’, a church of faith and creed and communion, like the church of Dewi.",
        "‘Y uoli caduan kedwyr noted’: mae’r bardd yn gofyn i Dduw am y ddawn, ‘Awdyl dec’, ac yn cofio i Dduw gadw Cadfan ‘Yn wr ac yn was / Y uab Eneas’. Daeth Cadfan ‘o lydaw’, ac mae ei eglwys ‘rwg mor a gorwyt’, gyda ‘Teir allawr gwyrthuawr’: ‘Allawr veir’, ‘Allawr bedyr’, a’r ‘drydet allawr a anlloued o nef’. Mae’n ‘Eglwys wenn wyngalch’, yn ‘Eglwys fyt a chreuyt a chred a chymun’, ‘Ual eglwys dewi’.",
        "This is high praise for Meirionnydd, ‘Vchel wawd yw honn y veiryonnyt’. Cadfan’s crozier works new miracles, and his abbot is a giver; no one loses land under his protection. His church is a sanctuary like Bangor, with bright relics, choirs, marble stones and miracles seen every day. ‘Deu wr a volaf’, two men I praise, the poet says: ‘Deu gefynderw oetynt’, they were two cousins, Cadfan, who kept his church, and Lleuddad, who kept Enlli against the world. In the land there is nothing lacking, only splendour, poets and poetry, mead in vessels, and learning equal to Dewi’s church. It ends: ‘Cedwid duw dewrdoeth cyuoeth caduan’, may God keep the land of Cadfan.",
        "‘Vchel wawd yw honn y veiryonnyt’. Mae ‘vagyl uerth werthuawr wyrtheu newyt’ Cadfan yn gweithio gwyrthiau, ac mae ‘Ae habad rotyad’. ‘Ny chollir oe thir’. Mae ei eglwys yn ‘Bangeibyr gadw gaduan uegys bangor’, gyda ‘chreiryeu ban-gleu’, ‘mein marmor’, a ‘gwyrthyeu goleu gwelhator beunyt’. ‘Deu wr a volaf’, medd y bardd: ‘Deu gefynderw oetynt’, ‘Caduan y gadw llan ef a lleudad’, ‘Yn cadw rac kyhoet anlloet enlli’. Nid oes ‘eissyeu yndi / Namyn heirt a beirt a bartoni’, ‘het a met y mewn llestri’, ac mae ‘yn llenn a llann dewi’. Mae’n gorffen: ‘Cedwid duw dewrdoeth cyuoeth caduan’.",
        ["cadfan"], "g:place-enlli"),
    "llywelyn-fardd-brawd": ("Llywelyn Fardd: the fifteen signs before Judgement Day", "Brawd: Llywelyn Fardd a’r pymtheg arwydd cyn Dydd y Farn", "brawd", "everyone who hears it", "pawb a’i clywo", "brawd", "lf",
        "What the books tell of the fifteen days before Judgement Day, counted down one by one: the sea rising to the sky, fish on the waves, rivers of fire, blood on the grass.",
        "Yr hyn a ddywed y llyfrau am y pymtheg diwrnod cyn Dydd y Farn, wedi’u cyfrif i lawr un wrth un: y môr yn codi i’r awyr, pysgod ar y tonnau, afonydd o dân, gwaed ar y gwellt.",
        "‘Gwyn gwarandaw di ar synhwyr / A draetha y llyfrau’, blessed is he who listens to what the books tell: the heading calls the poem ‘Brawd’, the Judgement. It counts down the fifteen days before Judgement Day, a sign for each. On the fifteenth day before, the sea rises as high as the air, ‘dyrchafael mor hyd awyr’. On the fourteenth it sinks into the depths of the earth, so far that no wave can reach the wind. On the thirteenth it is a great terror to look on the sea. On the twelfth the great beasts of the deep come up to the face of the ocean, ‘Hyd ar wyneb yr eigiawn’.",
        "‘Gwyn gwarandaw di ar synhwyr / A draetha y llyfrau mor llwyr’: mae’r pennawd yn galw’r gerdd yn ‘Brawd’. Mae’n cyfrif i lawr y pymtheg diwrnod cyn ‘dydd brawd’, arwydd i bob un. Ar y pymthegfed dydd cyn hynny, ‘Gwyrthau golau gwelhator dyrchafael mor hyd awyr’. Ar y pedwerydd ar ddeg ‘Yd gyrch mor mawr attreg / Yn nyfnder daiar’. Ar y trydydd ar ddeg mae’n ‘Mawr uthredd gweled gweilgi’. Ar y deuddegfed daw ‘Anifeiliaid mor’ ‘Hyd ar wyneb yr eigiawn’.",
        "On the eleventh every creature trembles and the birds will not eat; on the tenth come rivers of fire, ‘Ffrawdd ffrydiau tan’; on the eighth man and earth shake together, ‘Fal yd gryn dyn a daear’; on the seventh the stones break apart; on the sixth blood comes from the grass and the trees, ‘Y daw gwaed or gwellt ar gwydd’; on the fifth the churches fall; on the fourth the wild beasts roam the open land. On the third, and the second, the people are full of grief. And on the last day of all, ‘Pobloedd plant Addaf’, all the children of Adam, the dumb and the bold and the wanton, come together in their full understanding.",
        "Ar yr unfed ar ddeg ‘Creaduriau yd grynant’ ac ‘Adar daiar dirwestant’; ar y degfed daw ‘Ffrawdd ffrydiau tan’; ar yr wythfed ‘Fal yd gryn dyn a daear’; ar y seithfed mae’r meini’n hollti, ‘Main mwyaf oll a holldan’; ar y chweched ‘Y daw gwaed or gwellt ar gwydd’; ar y pumed ‘Eglwysau diau digwydd’; ar y pedwerydd mae ‘anifeiliaid byd’ yn crwydro. Ar y trydydd, a’r ail, mae’r bobl yn llawn galar. Ac ar y dydd olaf oll, ‘Pobloedd plant Addaf o bell / A mud a drud a drythyll’ yn dod ynghyd ‘yn eu llawn ddeall’.",
        [], "g:trea-red-book"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("texts.html#poems-llygad-elidir-llywelyn", "Every poem of Llygad Gŵr, Elidir Sais and Llywelyn Fardd",
           "Pob cerdd gan Lygad Gŵr, Elidir Sais a Llywelyn Fardd")]
_WLINK = {"grmadog": [("person-madog-ap-gruffudd-maelor.html", "Madog ap Gruffudd Maelor", "Madog ap Gruffudd Maelor")],
          "llmaelor": [("person-madog-ap-gruffudd-maelor.html", "Madog ap Gruffudd Maelor", "Madog ap Gruffudd Maelor")],
          "lag": [("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd, the last prince", "Llywelyn ap Gruffudd, y tywysog olaf")],
          "llywelyn": [("person-llywelyn-fawr.html", "Llywelyn the Great", "Llywelyn Fawr")],
          "ednyfed": [("person-ednyfed-fychan.html", "Ednyfed Fychan", "Ednyfed Fychan")],
          "rhodri": [("person-owain-gwynedd.html", "Owain Gwynedd", "Owain Gwynedd")],
          "cedifor": [("person-madog-ap-maredudd.html", "Madog ap Maredudd", "Madog ap Maredudd")],
          "owain-gw": [("person-gwenwynwyn.html", "Gwenwynwyn ab Owain", "Gwenwynwyn ab Owain")],
          "owain-fychan": [("person-madog-ap-maredudd.html", "Madog ap Maredudd", "Madog ap Maredudd")],
          "owain": [("person-owain-gwynedd.html", "Owain Gwynedd", "Owain Gwynedd")],
          "cadfan": [("person-cadfan.html", "Saint Cadfan", "Sant Cadfan")]}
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
                      kept=("The Hendregadredd Manuscript (NLW MS 6680B), the Red Book of Hergest and other copies",
                            "Llawysgrif Hendregadredd (LlGC 6680B), Llyfr Coch Hergest a chopïau eraill"), pic=_pic))
    PAGES[_id] = dict(pEn=[
        f"|| Poet | {_po[0]}", f"|| For | {_fen}", f"|| Length | {_n} lines in the printed Welsh",
        f"## {_wh[0]}", _wh[2], "## What it says", _a_en + _C, _b_en + _C,
        f"!! gg-{_id}", "## The poet", _po[2], "## The text on this page", _NOTE_EN,
    ], pCy=[
        f"|| Bardd | {_po[1]}", f"|| I | {_fcy}", f"|| Hyd | {_n} o linellau yn y Gymraeg brintiedig",
        f"## {_wh[1]}", _wh[3], "## Beth mae’n ei ddweud", _a_cy + _C, _b_cy + _C,
        f"!! gg-{_id}", "## Y bardd", _po[3], "## Y testun ar y dudalen hon", _NOTE_CY,
    ], people=_ppl, links=_LINKS + _WLINK.get(_wk, []) + _next(_id))

EXTRA = {}
_GBT7 = (B, "Rhian M. Andrews and others (eds.)", "Gwaith Bleddyn Fardd a Beirdd Eraill Ail Hanner y Drydedd Ganrif ar Ddeg",
         "Cyfres Beirdd y Tywysogion VII, University of Wales Press, Cardiff, 1996",
         "The modern edition of the poems of Llygad Gŵr, Bleddyn Fardd and the other poets of the last years of the princes.",
         "Yr argraffiad modern o gerddi Llygad Gŵr, Bleddyn Fardd a beirdd eraill blynyddoedd olaf y tywysogion.")
_DWB = {"lag": ["llywelyn-ap-gruffudd"], "llywelyn": ["llywelyn-fawr"], "ednyfed": ["ednyfed-fychan"], "rhodri": ["owain-gwynedd"],
        "owain": ["owain-gwynedd"], "grmadog": ["madog-ap-gruffudd-maelor"], "llmaelor": ["madog-ap-gruffudd-maelor"],
        "owain-fychan": ["madog-ap-maredudd"], "cedifor": ["madog-ap-maredudd"], "owain-gw": ["gwenwynwyn"]}
_BOOK = {"lg": [_GBT7], "es": [_GBT1], "lf": [_LLFARDD, _GBT6]}
REFS = {f"text-{_id}": dict(dwb=_DWB.get(v[5], []), items=[_MYVR, _ANWYL] + _BOOK[v[6]]) for _id, v in _P.items()}
