"""The old Welsh texts (src/welshtexts.py), part twenty-four: the last of the Poets of the Princes in the Myvyrian, in
full. Hywel Foel's two awdlau for Owain Goch in prison, Gruffudd ab yr Ynad Coch's two poems to God, and the whole Welsh of
Gruffudd's elegy for Llywelyn ap Gruffudd, added to the page that was already on the site (src/welshtexts_g.py).

Ifan (17 November 2026): every old Welsh poem up to 1282 on its own page, Welsh in full with a long bilingual guide on
what it says and who it was for. With this part the Myvyrian's Poets of the Princes are complete: the elegy for Llywelyn
is the last poem before its 'DIWEDD', the end. The two poems to God and the elegy come from a later copy (O L. E. D.) in
a later spelling, and are kept in it. Same shape and shared sources as src/welshtexts_w.py. Welsh in
src/welshtexts_x_text.py.
"""
from poembox import full
from welshtexts_n import _WHERE, _MYV, _C, _NOTE_EN, _NOTE_CY, _MYVR, _ANWYL
from welshtexts_u import _GBT7
from welshtexts_v import _WHO as _VWHO
from welshtexts_x_text import FULL

CITES = {}
_L = "[[cite:gg-lloyd2,gg-myv]]"


def _w(en, cy, h=("Who it was for", "I bwy y canwyd hi")):
    return (h[0], h[1], en, cy)


_WHO = {
    "owain-goch": _VWHO["owain-goch"],
    "god": _w("These poems are for God, and for the poet’s own soul. They praise God from beginning to end, ask Mary to "
              "plead for him, and look ahead to the grave and the day of judgement, so that the poet may come at the last to "
              "the court of heaven." + _C,
              "Mae’r cerddi hyn i Dduw, ac i enaid y bardd ei hun. Maent yn moli Duw o’r dechrau i’r diwedd, yn gofyn i Fair "
              "eiriol drosto, ac yn edrych ymlaen at y bedd a dydd y farn, er mwyn i’r bardd ddod yn y diwedd i lys y nef."
              + _C),
}

_POETS = {
    "hf": ("Hywel Foel ap Griffri ap Pwyll Wyddel", "Hywel Foel ap Griffri ap Pwyll Wyddel",
           "Hywel Foel was one of the last of the Poets of the Princes. Nothing is known of him beyond his poems, and only these "
           "two survive, both for Owain Goch while he was held in prison. The heading of the first says that Owain was set "
           "free in 1277." + _C,
           "Roedd Hywel Foel yn un o’r olaf o Feirdd y Tywysogion. Ni wyddys dim amdano y tu hwnt i’w gerddi, a dim ond y "
           "ddwy hyn sydd wedi goroesi, y ddwy i Owain Goch tra oedd yn y carchar. Mae pennawd y gyntaf yn dweud i Owain gael "
           "ei ryddhau yn 1277." + _C),
    "gyc": ("Gruffudd ab yr Ynad Coch", "Gruffudd ab yr Ynad Coch",
            "Gruffudd ab yr Ynad Coch, the son of the red judge, came of a family of lawyers in Gwynedd and sang in the second "
            "half of the 1200s. He is remembered above all for his elegy for Llywelyn ap Gruffudd, made after the prince was "
            "killed in December 1282, one of the greatest poems in Welsh. His other surviving poems are religious awdlau like "
            "these." + _C,
            "Daeth Gruffudd ab yr Ynad Coch o deulu o gyfreithwyr yng Ngwynedd a chanai yn ail hanner y 1200au. Fe’i cofir yn "
            "anad dim am ei farwnad i Lywelyn ap Gruffudd, a luniwyd wedi lladd y tywysog ym mis Rhagfyr 1282, un o’r cerddi "
            "mwyaf yn y Gymraeg. Awdlau crefyddol fel y rhain yw ei gerddi eraill sydd wedi goroesi." + _C),
}

_D = {"og": ("Made between 1255 and 1277", "Fe’i lluniwyd rhwng 1255 a 1277"),
      "late": ("Made in the second half of the 1200s", "Fe’i lluniwyd yn ail hanner y 1200au")}

_OG = ("Owain Goch, held in prison", "Owain Goch, yn y carchar")
# id: (EN, CY, date, for EN, for CY, who, poet, sum EN, sum CY, a EN, a CY, b EN, b CY, people, picture)
_P = {
    "hywel-foel-dillwg": ("Hywel Foel’s awdl for Owain Goch: ‘Release your hawk’", "Awdl Hywel Foel i Owain Goch: ‘Dillwg dy walch’", "og",
        _OG[0], _OG[1], "owain-goch", "hf",
        "‘Duw mawr amerawdyr dynyadon / Dillwg dy walch’: a prayer to God to free Owain Goch, in lines that almost all begin ‘Di-’.",
        "‘Duw mawr amerawdyr dynyadon / Dillwg dy walch’: gweddi ar Dduw i ryddhau Owain Goch, mewn llinellau sydd bron i gyd yn dechrau â ‘Di-’.",
        "‘Duw mawr amerawdyr dynyadon’, great God, emperor of men, the awdl begins: ‘Dillwg dy walch’, release your hawk, fierce and gentle, brave Owain with cheeks as red as foxgloves, ‘deurutliw fion’. Nearly every line after that begins with the same sound, ‘Di-’, as if the poet were counting what Owain is without: he is a red spear, bright, the dragon of the host. The earth has grown barren from his being in prison, ‘Diffrwythws daear oe uod ygharchar’.",
        "‘Duw mawr amerawdyr dynyadon / Dillwg dy walch terrwynualch tirion / Dewr ewein deurutliw fion’, mae’r awdl yn dechrau. Mae bron bob llinell wedyn yn dechrau â’r un sain, ‘Di-’: ‘Dur goch bar llachar’, ‘Dilwfyr gwych gweithfutig dragon’. ‘Diffrwythws daear oe uod ygharchar’.",
        "The poet is without a lord and without gifts: ‘Difro wyf hep rwyf hep rotyon / Hep ewein’, I am homeless without a ruler, without gifts, without Owain. He praises him as the lord of Gwynedd, ‘Rwyf gwynet’, fearless of shield, generous as Nudd and Mordaf, with the beauty of Adam, ‘Pryd Adaf’, and the strength of Pharaoh. The awdl ends: ‘Dinam hael o hil eryron / Dinac dreic dinas kertoryon’, faultless and generous, of the line of eagles, an unrefusing dragon, the fortress of poets.",
        "Mae’r bardd heb arglwydd a heb roddion: ‘Difro wyf hep rwyf hep rotyon / Hep ewein hebawc kynureinon’. Mae’n ei foli’n ‘Rwyf gwynet rwysc lleon’, yn ‘Diarswyd ysgwyd’, ‘ual nut’ a ‘mordaf’, gyda ‘Pryd Adaf prif haelon’ a ‘fyryfder faraon’. Mae’r awdl yn gorffen: ‘Dinam hael o hil eryron / Dinac dreic dinas kertoryon’.",
        ["llywelyn-ap-gruffudd", "gruffudd-ap-llywelyn-fawr"], "g:place-dolbadarn"),
    "hywel-foel-twr": ("Hywel Foel’s awdl for Owain Goch: ‘a man in a tower’", "Awdl Hywel Foel i Owain Goch: ‘Gwr yssyt yn twr’", "og",
        _OG[0], _OG[1], "owain-goch", "hf",
        "‘Gwr yssyt yn twr yn hir westi’: a man long held in a tower, and a prayer that God and his brother Llywelyn will set him free.",
        "‘Gwr yssyt yn twr yn hir westi’: gŵr a gadwyd yn hir mewn tŵr, a gweddi ar i Dduw a’i frawd Llywelyn ei ryddhau.",
        "‘Gwr yssyt yn twr yn hir westi’, there is a man in a tower, a long guest there, the awdl begins, and line after line starts with ‘Gwr’, a man. He is a lord of kings, a hawk; a man held by the lord of Eryri, ‘Gwr yn rwym gan rwyf eryri’; a man who, if he were free like Rhun son of Beli, would not let England burn his border. He is of the line of Merfyn, generous Owain who asked no surety, ‘Gwr oet ewein hael’.",
        "‘Gwr yssyt yn twr yn hir westi / Gwreit teyrneit teyrnwalch ri’, mae’r awdl yn dechrau, a llinell ar ôl llinell yn dechrau â ‘Gwr’: ‘Gwr yn rwym gan rwyf eryri / Gwr pei ryt ual run uab beli / Gwr ny adei loegyr y losgi y deruyn / Gwr o hil meruyn’. ‘Gwr oet ewein hael ny wnei holi mach’.",
        "Then the poet turns to prayer. ‘Yr gwir dduw yt wyf yn erchi’, I am asking the true God, the maker of the moon and the sun, for long peace without wrong, ‘hir gymod heb gam’, and for God to forgive. He asks why one brother should not forgive another, and says that none but God may take a man’s lands from him. The awdl closes in praise of Llywelyn too, a lion beyond the sea, a dragon of arms with tents of silk: ‘Dreic arueu pebylleu pali’.",
        "Yna mae’r bardd yn troi at weddi. ‘Yr gwir dduw yt wyf yn erchi’, i’r Duw a ‘beris lloer’ a ‘beris heul’, am ‘hir gymod heb gam ynni’ ac am faddeuant. ‘Pam na vadeu brawd y brovi arall’, mae’n gofyn, a ‘Ny uet namyn duw digyuoethi dyn’. Mae’r awdl yn cau gan foli Llywelyn hefyd: ‘Digart lywelyn lew tra gweilgi / Dewr dragon’, ‘Dreic arueu pebylleu pali’.",
        ["llywelyn-ap-gruffudd", "gruffudd-ap-llywelyn-fawr"], "g:place-dolbadarn"),
    "gyc-moli-duw": ("Gruffudd ab yr Ynad Coch’s awdl to God: ‘Moli Duw’", "Awdl Gruffudd ab yr Ynad Coch i Dduw: ‘Moli Duw’", "late",
        "God", "Duw", "god", "gyc",
        "‘Moli Duw yn nechreu a diwedd’: praise of God, a plea to Mary, old age coming on, and the cuckoo in May making the poet sadder.",
        "‘Moli Duw yn nechreu a diwedd’: moli Duw, ple ar Fair, henaint yn nesu, a’r gog ym mis Mai’n gwneud y bardd yn dristach.",
        "‘Moli Duw yn nechreu a diwedd’, to praise God at the beginning and the end, the awdl opens, the one Son of Mary, and it asks Mary, mother of Christ, to plead for him in her mercy; three short lines mix in the Latin, ‘Duw uch omne’, God above all. The poet asks God to set him right before he goes to the grave, ‘Cyn myned im gweryd’, into the dark without a candle, ‘Yn nhywyll heb ganwyll’, after the horses and the feasting and the women of his life.",
        "‘Moli Duw yn nechreu a diwedd / Ai cynnif ni wellyg ni ommedd / Un mab Mair’, mae’r awdl yn agor; ‘Mair mam Grist’, ‘Dy eiriawl er dy fawr drugaredd’; ‘Duw uch omne / Duw rhag omnne / Duw a fedd’. ‘Diwycco fi’, ‘Cyn myned im gweryd i'm hirwedd / Yn nhywyll heb ganwyll i'm gorfedd’, ‘Gwedi meirch’ ac ‘a gwragedd’.",
        "Pride feeds a body for toads and snakes, ‘Meithrin corph i lyffaint a nadredd’; old age comes near, and ear, sight and teeth fail, ‘Dy glust dy ddrem dy ddaint neud adwedd’, and the skin of the fingers wrinkles. Then spring, ‘Cyntefin ceinaf amser’, the fairest season, the plough in the furrow and the ox in the yoke; but when the cuckoos sing on the branch, ‘Handid mwy fy llawfrydedd’, my sadness is the greater. The poem ends with a prayer: ‘Am bo ffordd i borth rhiedd Crist / Ni bwyf trist yn dy orsedd’.",
        "‘Meithrin corph i lyffaint a nadredd’; ‘Dynessa henaint’, ‘Dy glust dy ddrem dy ddaint neud adwedd / Dychrycha croen dy fysedd’. Yna’r gwanwyn: ‘Cyntefin ceinaf amser’, ‘Ereidr yn rhych ych yngwedd’; ond ‘Pan ganont cogeu ar flaen gwyddgwiw / Handid mwy fy llawfrydedd’. Mae’r gerdd yn gorffen â gweddi: ‘Am bo ffordd i borth rhiedd Crist / Ni bwyf trist yn dy orsedd’.",
        ["gruffudd-ab-yr-ynad-coch"], "g:holy-penmon"),
    "gyc-yn-enw-domini": ("Gruffudd ab yr Ynad Coch’s awdl to God: ‘Yn enw Domini’", "Awdl Gruffudd ab yr Ynad Coch i Dduw: ‘Yn enw Domini’", "late",
        "God", "Duw", "god", "gyc",
        "‘Yn enw Domini’: short lines of praise on one rhyme, for the God who came to be imprisoned, took flesh, and saves us from the cross.",
        "‘Yn enw Domini’: llinellau byrion o fawl ar un odl, i’r Duw a ddaeth i’w garcharu, a gymerodd gnawd, ac a’n gwared o’r groes.",
        "‘Yn enw Domini’, in the name of the Lord, the poem begins in Latin, and runs on in short lines, every third one on the rhyme ‘-awd’. ‘Meu y moli’, it is mine to praise him, great his praise; ‘Molaf Ddofydd’, I praise the Lord. God made us and guards us; ‘Duw ein gobaith’, God is our hope, perfect and pure, the King of the Trinity, ‘Frenin trindawd’.",
        "‘Yn enw Domini / Meu y moli / Mawr ei folawd / Molaf Ddofydd’, mae’r gerdd yn dechrau, mewn llinellau byrion, pob trydedd ar yr odl ‘-awd’. ‘Duw an gorug / Duw an gwarawd / Duw ein gobaith’, ‘Frenin trindawd’.",
        "‘Duw a ddyfu / I'w garcharu / Gan ufulltawd’, God came to be imprisoned, in humility. May the blessed Lord make us free against the day of judgement, ‘Erbyn dydd brawd’, and lead us to the feast in paradise, away from the weight of sin, through his five wounds, ‘Ai bum dyrnawd’, when he took flesh. Man would have been lost had he not bought him: ‘Or grog greuled / Y daeth gwared’, from the bloody cross came salvation. The poem ends: ‘Cadarn fugail / Crist nid adfail / Ei deilyngdawd’.",
        "‘Duw a ddyfu / I'w garcharu / Gan ufulltawd’. ‘An gwnel ni'n rhyd / Erbyn dydd brawd / An dwg i'r wledd’, ‘Ym mharadwys’, ‘Rhag pwys pechawd’, ‘Ai bum dyrnawd’, ‘Pan gymyrth gnawd’. ‘Dyn a gollai / Pei nas prynai’; ‘Or grog greuled / Y daeth gwared’. Mae’r gerdd yn gorffen: ‘Cadarn fugail / Crist nid adfail / Ei deilyngdawd’.",
        ["gruffudd-ab-yr-ynad-coch"], "g:holy-bangor"),
}

FIGS, TEXTS, PAGES = {}, [], {}
_LINKS = [("texts.html#poems-hywel-foel-gruffudd", "Every poem of Hywel Foel and Gruffudd ab yr Ynad Coch",
           "Pob cerdd gan Hywel Foel a Gruffudd ab yr Ynad Coch")]
_PLINK = {"hf": [("text-owain-goch.html", "Hywel Foel’s poems for Owain Goch", "Cerddi Hywel Foel i Owain Goch")],
          "gyc": [("text-marwnad-llywelyn.html", "Gruffudd ab yr Ynad Coch’s elegy for Llywelyn", "Marwnad Llywelyn gan Ruffudd ab yr Ynad Coch"),
                  ("person-gruffudd-ab-yr-ynad-coch.html", "Gruffudd ab yr Ynad Coch", "Gruffudd ab yr Ynad Coch")]}
_WLINK = {"owain-goch": [("place-dolbadarn.html", "Dolbadarn Castle", "Castell Dolbadarn"),
                         ("person-llywelyn-ap-gruffudd.html", "Llywelyn ap Gruffudd, the last prince", "Llywelyn ap Gruffudd, y tywysog olaf")]}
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

# the whole Welsh of the elegy for Llywelyn, on the page that was already on the site
FIGS["gg-marwnad-llywelyn"] = full(("The elegy for Llywelyn ap Gruffudd", "Marwnad Llywelyn ap Gruffudd"), FULL["marwnad-llywelyn"],
                                   [], _WHERE, _MYV)
EXTRA = {"marwnad-llywelyn": (
    ["## The whole poem in Welsh",
     "Here is the whole elegy, all 104 lines on the one rhyme, as the Myvyrian printed it from a later copy, in that copy’s "
     "spelling. It is the last poem of the Poets of the Princes in the Myvyrian, and the book marks the end of them after it."
     + _C, "!! gg-marwnad-llywelyn", _NOTE_EN],
    ["## Y gerdd gyfan yn Gymraeg",
     "Dyma’r farwnad gyfan, y 104 llinell ar yr un odl, fel yr argraffodd y Myvyrian hi o gopi diweddarach, yn orgraff y copi "
     "hwnnw. Dyma gerdd olaf Beirdd y Tywysogion yn y Myvyrian, ac mae’r llyfr yn nodi eu diwedd ar ei hôl." + _C,
     "!! gg-marwnad-llywelyn", _NOTE_CY])}
_DWB = {"owain-goch": ["llywelyn-ap-gruffudd"]}
REFS = {f"text-{_id}": dict(dwb=_DWB.get(v[5], []), items=[_MYVR, _ANWYL, _GBT7]) for _id, v in _P.items()}
