"""The old Welsh texts (src/welshtexts.py), part thirteen: 11 poems of the Red Book of Hergest printed in full, one page each.

Ifan (17 November 2026): "i want every old welsh poem on the site. all of them", from the old printed editions. These are
the 11 poems of the Red Book of Hergest (Jesus College MS 111, written about 1400) in the hub's "red" group that had no
page yet: the nature poems of wise sayings, the poems of prophecy, and the Gosymddaith of Llefoed Wynebglawr. Each page
has a long guide (src/welshtexts_m_guide.py) and the whole poem: the Welsh as J. Gwenogvryn Evans printed it from the manuscript (1911)
and the English translation made by D. Silvan Evans for W. F. Skene (1868, vol. 1). Both are out of copyright. The texts
are in src/welshtexts_m_text.py. The five Red Book poems by poets of the princes (group "princes-red") come with the
Poets of the Princes.

Every guide says only what the poem itself says, or what the printed editions and their notes say about it.
"""
from person_long_common import src
from poembox import full
from welshtexts_m_guide import G as _G
from refs import P, B
from welshtexts_m_text import FULL

_SK1 = "https://archive.org/details/fourancientbooks01skenuoft"
_SK2 = "https://archive.org/details/fourancientbooks02skenuoft"
_EV = "https://archive.org/details/poetryinredbooko00evanuoft"

CITES = {
    "rb-skene1": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 1",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The English translation of the Red Book poems, made by D. Silvan Evans of Llanymawddwy.",
                     "Cyfieithiad Saesneg cerddi’r Llyfr Coch, gwaith D. Silvan Evans o Lanymawddwy.", _SK1),
    "rb-skene2": src("Skene 1868", "Skene 1868", "The Four Ancient Books of Wales, vol. 2",
                     "W. F. Skene, The Four Ancient Books of Wales, 1868", "W. F. Skene, The Four Ancient Books of Wales, 1868",
                     "The Welsh text of the Red Book poems, with notes on each poem.",
                     "Testun Cymraeg cerddi’r Llyfr Coch, gyda nodiadau ar bob cerdd.", _SK2),
    "rb-evans": src("Evans 1911", "Evans 1911", "The Poetry in the Red Book of Hergest",
                    "J. Gwenogvryn Evans, 1911", "J. Gwenogvryn Evans, 1911",
                    "All the poetry of the manuscript printed letter by letter, column by column.",
                    "Holl farddoniaeth y llawysgrif wedi’i hargraffu lythyren wrth lythyren, golofn wrth golofn.", _EV, lang="cy"),
}

_WHERE = ("Welsh: The Poetry in the Red Book of Hergest, J. Gwenogvryn Evans, 1911. English: D. Silvan Evans in W. F. Skene, The Four Ancient Books of Wales, 1868, vol. 1",
          "Cymraeg: The Poetry in the Red Book of Hergest, J. Gwenogvryn Evans, 1911. Saesneg: D. Silvan Evans yn W. F. Skene, The Four Ancient Books of Wales, 1868, cyfrol 1")

_K_WISE = ("a nature poem of wise sayings", "cerdd natur a dywediadau doeth")
_K_PROPH = ("a poem of prophecy", "cerdd ddarogan")

# id: (English title, Welsh title, (kind EN, kind CY), summary EN, summary CY, [paragraph EN, paragraph CY] x2)
_P = {
    "bid-goch-crib-ceiliog": (
        "Red is the cock’s comb", "Bid goch crib ceiliog", ("a poem of wise sayings", "cerdd o ddywediadau doeth"),
        "A long string of sayings that almost all begin with the word ‘bid’, ‘let it be’: let the cock’s comb be red, let the swineherds be merry.",
        "Rhes hir o ddywediadau sydd bron i gyd yn dechrau â’r gair ‘bid’: bid goch crib ceiliog, bid lawen meichiaid.",
        "‘Let the cock’s comb be red; naturally loud be his voice, from his triumphant bed.’ Line after line sets down how the world should be: the swineherds merry at the sighing of the wind, the knight conspicuous, the thief wary, the lapdog snarling.[[cite:rb-skene1]]",
        "‘Bit goch crib keilyawc,’ medd y llinell gyntaf, ‘bit annyanawl y lef.’ Mae llinell ar ôl llinell yn gosod sut y dylai’r byd fod: y meichiaid yn llawen wrth ochenaid y gwynt, y marchog yn amlwg, y lleidr yn ochelgar, y ci bach yn chwyrnu.[[cite:rb-skene1,rb-evans]]",
        "D. Silvan Evans’s note says these three-line verses were called Bidiau, from ‘bid’, the first word of almost every line, and that the word could be put into English as ‘fiats’. Among the sayings: ‘He that loves a bard, let him be a handsome giver.’[[cite:rb-skene1,rb-skene2]]",
        "Mae nodyn D. Silvan Evans yn dweud mai Bidiau oedd enw’r penillion tair llinell hyn, o ‘bid’, gair cyntaf bron pob llinell. Yn eu plith mae’r dywediad: ‘A garo bardd, bid hardd rhoddiad.’[[cite:rb-skene1,rb-skene2]]"),
    "gnawd-gwynt": (
        "The south wind is usual", "Gnawd gwynt o’r deau", _K_WISE,
        "Verses on what is usual in the world, each beginning ‘Gnawd’: wind from the south, a blackbird among thorns, thatch in the meadows.",
        "Penillion am yr hyn sy’n arferol yn y byd, pob un yn dechrau â ‘Gnawd’: gwynt o’r de, mwyalch ymhlith drain, to yn y gweunydd.",
        "‘Usual is wind from the south; usual is noise in the village.’ Each verse takes a wind, from the south, the east, the north, the sea and the mountain, and sets beside it what is usual in the life of people: a blackbird among the thorns, a fair man in Gwynedd, a king at the head of the feast.[[cite:rb-skene1]]",
        "‘Gnawt gwynt or deheu,’ medd y llinell gyntaf. Mae pob pennill yn cymryd gwynt, o’r de, o’r dwyrain, o’r gogledd, o’r môr ac o’r mynydd, ac yn gosod wrth ei ochr yr hyn sy’n arferol ym mywyd pobl: mwyalch ymhlith drain, gŵr teg yng Ngwynedd, teyrn ar ben y wledd.[[cite:rb-skene1,rb-evans]]",
        "‘Gnawd’, says the note, means natural, usual, what is seen in the ordinary course of things. The poem ends with the leaf driven by the wind, the birds building in the trees, and a word of trust: ‘Trust in God, he will not deceive thee.’[[cite:rb-skene1,rb-skene2]]",
        "Ystyr ‘gnawd’, medd y nodyn, yw naturiol, arferol, yr hyn a welir yn nhrefn gyffredin pethau. Mae’r gerdd yn gorffen â’r ddeilen a yrrir gan y gwynt, yr adar yn nythu yn y coed, a gair o ffydd: ‘Ymddiried i Dduw, ni’th dwylla.’[[cite:rb-skene1,rb-skene2]]"),
    "calan-gaeaf": (
        "The first day of winter", "Calan gaeaf", _K_WISE,
        "Verses for the first day of winter: hard is the grain, yellow the tops of the birch, and woe to him who trusts a stranger.",
        "Penillion i ddydd cyntaf y gaeaf: caled y grawn, melyn blaen y bedw, a gwae a ymddiriedo i estron.",
        "Each verse begins ‘Calan gaeaf’, the calends of winter, the first day of November, as Calan Mai is the first day of summer. ‘The Calends of winter, hard is the grain; the leaves are on the move, the plash is full.’[[cite:rb-skene1,rb-skene2]]",
        "Mae pob pennill yn dechrau â ‘Calan gaeaf’, dydd cyntaf Tachwedd, fel mai Calan Mai yw dydd cyntaf yr haf. ‘Kalangaeaf kalet grawn; deil ar gychwyn, llynnwynn llawn.’[[cite:rb-skene1,rb-skene2,rb-evans]]",
        "Each picture of the season ends with a saying: woe to him that trusts a stranger, uproar comes from the mouth of the wicked, and except God there is none that divines. The raven is very black and the arrow quick from the bow.[[cite:rb-skene1]]",
        "Mae pob darlun o’r tymor yn gorffen â dywediad: gwae a ymddiriedo i estron, o ben direidi daw terfysg, a namyn Duw nid oes dewin. Mae’r frân yn ddu iawn a’r saeth yn chwim o’r bwa.[[cite:rb-skene1,rb-evans]]"),
    "baglawg-byddin": (
        "The host with spears of ash", "Baglawg byddin", _K_WISE,
        "Verses of the long night and the rain: the ducks on the pond, the wind over the trees, and ‘reason is the fairest lamp for man’.",
        "Penillion y nos hir a’r glaw: yr hwyaid ar y llyn, y gwynt uwch y coed, a phwyll yn lamp decaf i ddyn.",
        "The poem opens with the ash and the ducks on the pond, then a run of verses on the long night: ‘Long the night, boisterous is the sea-shore’, and the mountain, and the wind whistling over the tree-tops. Then the saplings of the birch and the oak, which will free the poet’s foot from the shackle.[[cite:rb-skene1]]",
        "Mae’r gerdd yn agor â’r onnen a’r hwyaid ar y llyn, yna daw rhes o benillion am y nos hir: ‘Hir nos, gordyar morfa’, a’r mynydd, a’r gwynt yn chwibanu uwch blaen y coed. Yna daw blagur y fedwen a’r dderwen, a ryddha droed y bardd o’r hual.[[cite:rb-skene1,rb-evans]]",
        "Every verse ends with a saying: disclose no secret to a youth, to a maid or to a babbler; the liar will never be silent. The last verses all begin ‘Rain without’, with the fern drenched, the furze yellow and the sea pale.[[cite:rb-skene1]]",
        "Mae pob pennill yn gorffen â dywediad: na ddatgela gyfrinach i lanc, i forwyn nac i siaradwr; ni thau’r celwyddog byth. Mae’r penillion olaf i gyd yn dechrau â’r glaw y tu allan, gyda’r rhedyn yn wlyb, yr eithin yn felyn a’r môr yn welw.[[cite:rb-skene1]]"),
    "gorwyn-blaen-onn": (
        "Bright are the ash-tops", "Gorwyn blaen onn", _K_WISE,
        "Over thirty verses, each beginning ‘Gorwyn blaen’, bright are the tops: of the ash, the willow, the broom, the apple-tree, the oaks.",
        "Dros ddeg ar hugain o benillion, pob un yn dechrau â ‘Gorwyn blaen’: blaen yr onn, yr helyg, y banadl, y pren afalau, y derw.",
        "Each verse names a tree or plant in bloom, ‘bright the tops of the willow’, ‘bright the tops of the broom’, ‘bright the hazel-tops by the hill of Digoll’, then a picture of the season, and then a saying about people.[[cite:rb-skene1]]",
        "Mae pob pennill yn enwi coeden neu blanhigyn yn ei flodau, ‘gorwyn blaen helyg’, ‘gorwyn blaen banadl’, ‘gorwyn blaen coll, geir digoll bre’, yna darlun o’r tymor, ac yna dywediad am bobl.[[cite:rb-skene1,rb-evans]]",
        "The sayings run from the tender to the sharp: ‘it is the act of the wise to love with sincerity’, ‘against famine there is no bashfulness’, ‘except God, there is no avenger’.[[cite:rb-skene1]]",
        "Mae’r dywediadau’n amrywio o’r tyner i’r miniog: ‘gweithred call yw caru’n iawn’, ‘rhag newyn nid oes wyledd’, ‘namyn Duw nid oes dialydd’.[[cite:rb-skene1,rb-evans]]"),
    "mal-rhod-yn-troi": (
        "Like a turning wheel", "Mal rhod yn troi", _K_PROPH,
        "A prophecy of a world turning like a wheel: heavy taxes, wars, the Franks coming on a Thursday, and in the end joy for the men of Gwynedd.",
        "Darogan am fyd sy’n troi fel olwyn: trethi trwm, rhyfeloedd, y Ffrancod yn dod ar ddydd Iau, ac yn y diwedd llawenydd i wŷr Gwynedd.",
        "‘Like a wheel revolving immense courses,’ the poem begins, and it foresees heavy taxes, conflict about the ports and ferries, chieftains at war, and the key of Rome in the hands of commanders.[[cite:rb-skene1]]",
        "‘Mal rot yn troi tramhweilyeu,’ medd y dechrau, ac mae’n rhagweld trethi trwm, ymladd am y porthladdoedd a’r fferïau, penaethiaid yn rhyfela, ac allwedd Rhufain yn nwylo rhyfelwyr.[[cite:rb-skene1,rb-evans]]",
        "Then the tide turns: happiness to the men of Gwynedd, weakness to the Saxon from his own treaties, and Lloegr brought low by the treachery of its chiefs and the battle of Dover. It ends with a prayer for a share of God’s feast for ever.[[cite:rb-skene1]]",
        "Yna mae’r llanw’n troi: llawenydd i wŷr Gwynedd, gwendid i’r Sais o’i gytundebau ei hun, a Lloegr wedi’i darostwng gan frad ei phenaethiaid a brwydr Dofr. Mae’n gorffen â gweddi am ran o wledd Duw am byth.[[cite:rb-skene1]]"),
    "mochdaw-byd": (
        "Soon it will come", "Mochdaw byd", _K_PROPH,
        "A prophecy in which line after line begins ‘Soon will come’: war among the Saxons, the men of Manaw rising, and the Brythyon victorious.",
        "Darogan lle mae llinell ar ôl llinell yn dechrau ‘Mochdaw’: rhyfel ymhlith y Saeson, gwŷr Manaw’n codi, a’r Brythoniaid yn fuddugol.",
        "‘Soon will it happen that kindred by nature will be in the shout of war,’ the poem begins. Soon there will be fighting among the Saxons, the men of Manaw will come to win praise, and around Lloegr there will be loud complaint at the fall of the son of Henry.[[cite:rb-skene1]]",
        "‘Moch daw byt yngryt yngredyf carant,’ medd y dechrau. Cyn bo hir bydd ymladd ymhlith y Saeson, daw gwŷr Manaw i ennill clod, ac o amgylch Lloegr bydd cwyno uchel am gwymp mab Harri.[[cite:rb-skene1,rb-evans]]",
        "The poet foresees fleets on the seas, towers and strongholds brought down, and at the last an age of rest that the Creator will bring, when ‘the Brythyon will scatter them, chief they will be’.[[cite:rb-skene1]]",
        "Mae’r bardd yn rhagweld llynges ar y moroedd, tyrau a chaerau’n cwympo, ac yn y diwedd oes o lonydd a ddaw gan y Creawdwr, pan wasgara’r Brythoniaid hwy, a phenaethiaid fyddant.[[cite:rb-skene1]]"),
    "llynges-fon": (
        "The fleet of Môn", "Llynges Fôn", _K_PROPH,
        "A prophecy that opens with the fleet of Môn and the Conwy in flood, and looks for Owain, ‘the joy of Gwynedd’, to rule the kingdom.",
        "Darogan sy’n agor â llynges Môn a’r Conwy dan lifogydd, ac yn disgwyl i Owain, ‘gorawen Gwynedd’, lywodraethu’r deyrnas.",
        "‘The fleet of Mona’ opens the poem, with the noise of oars around her, the Conwy in flood and the men of the eagle of Eryri fallen. The son of Henry and the ruler of Normandy are named, and the poet calls on the chief of bards of every region.[[cite:rb-skene1]]",
        "Llynges Môn sy’n agor y gerdd, gyda sŵn rhwyfau o’i chwmpas, y Conwy dan lif a gwŷr eryr Eryri wedi syrthio. Enwir mab Harri a gwledig Normandi, ac mae’r bardd yn galw ar ben beirdd pob elfydd.[[cite:rb-skene1,rb-evans]]",
        "Then the hope: Owain will be the ruler of the kingdom, a ruddy man, the joy of Gwynedd, of the line of Merfyn, and the Allmyn will take flight. An old dictionary gave the poem to Golyddan, bard of Cadwallon ap Cadfan, but the note in Skene’s edition says nobody knew on what grounds.[[cite:rb-skene1,rb-skene2]]",
        "Yna daw’r gobaith: Owain fydd rhwyf y deyrnas, gŵr coch, gorawen Gwynedd, o hil Merfyn, a bydd yr Almyn yn ffoi. Rhoddodd hen eiriadur y gerdd i Olyddan, bardd Cadwallon ap Cadfan, ond mae’r nodyn yn argraffiad Skene yn dweud nad oedd neb yn gwybod pam.[[cite:rb-skene1,rb-skene2]]"),
    "crist-iesu-lleufer": (
        "Christ Jesus, lord of light", "Crist Iesu, llwyr feddu lleufer", _K_PROPH,
        "A long prophecy that begins as a prayer and foresees battle at Buellt, Maelienydd and Aber Cammarch, with the sons of the Cymry calling on Dewi.",
        "Darogan hir sy’n dechrau fel gweddi ac yn rhagweld brwydro ym Muellt, Maelienydd ac Aber Cammarch, a meibion y Cymry’n galw ar Dewi.",
        "‘Christ Jesus! who art in complete possession of light,’ the poet begins, and he prays that his song from the golden chair may be kept and read above books. Then he foretells: tumult in Maelienydd, a gory scene on the banks of Gwyran, and tumult at Buellt at the close of day.[[cite:rb-skene1]]",
        "‘Crist Iessu llwyr uedu lleuuer,’ medd y bardd ar y dechrau, ac mae’n gweddïo am gadw ei gerdd o’r gadair aur a’i darllen uwch llyfrau. Yna mae’n darogan: terfysg ym Maelienydd, golygfa waedlyd ar lannau Gwyran, a therfysg ym Muellt ar ddiwedd dydd.[[cite:rb-skene1,rb-evans]]",
        "A man will come out of hiding to lead a host, a banner and a dragon will be seen at Aber Cammarch, and the sons of the Cymry will call on Dewi. An old dictionary gave the poem to Adda Fras, and D. Silvan Evans noted that some words in the manuscript could no longer be read.[[cite:rb-skene1,rb-skene2]]",
        "Daw gŵr o guddfan i arwain llu, gwelir lluman a draig yn Aber Cammarch, a bydd meibion y Cymry’n galw ar Dewi. Rhoddodd hen eiriadur y gerdd i Adda Fras, a nododd D. Silvan Evans na ellid darllen rhai geiriau yn y llawysgrif mwyach.[[cite:rb-skene1,rb-skene2]]"),
    "mor-yw-gwael-gweled": (
        "How sad it is to see", "Mor yw gwael gweled", _K_PROPH,
        "A prophecy in short lines: after tumult and hard fate, deliverance will come, the White Mount will be thrown open and the Cymry will move like lightning.",
        "Darogan mewn llinellau byrion: ar ôl terfysg a thynged galed, daw gwared, agorir y Gwynfryn a bydd y Cymry’n symud fel mellt.",
        "‘How miserable it is to see tumult, commotion, wounds and confusion, the Brithwyr in motion.’ The Brithwyr, says Skene’s note, are the speckled men, the Picts. After the hard Calends comes the hope: deliverance through the wished-for man, who will throw open the White Mount and make his entry into Gwynedd.[[cite:rb-skene1,rb-skene2]]",
        "‘Mor yw gwael gwelet, kynnwryf kynniret,’ medd y dechrau. Y Brithwyr, medd nodyn Skene, yw’r gwŷr brith, y Pictiaid. Ar ôl y Calan caled daw’r gobaith: gwared drwy’r gŵr dymunedig, a fydd yn agor y Gwynfryn ac yn dod i Wynedd.[[cite:rb-skene1,rb-skene2,rb-evans]]",
        "‘The forces of the Cymry will be of one course with the lightning’, and Camlan will be heard again. The poem ends with a red banner, fleets on the water, an end to tax and tribute, and a prayer for a place in the blissful region, ‘from Mona to Mynneu’.[[cite:rb-skene1]]",
        "Bydd lluoedd y Cymry yn un cyffred â’r mellt, a chlywir Camlan eto. Mae’r gerdd yn gorffen â lluman coch, llynges ar y dŵr, diwedd ar dreth a theyrnged, a gweddi am le yn y wenwlad, ‘o Fôn hyd Fynnau’.[[cite:rb-skene1,rb-evans]]"),
    "gosymddaith-llefoed": (
        "The journey-gift of Llefoed Wynebglawr", "Gosymddaith Llefoed Wynebglawr", ("a poem of wise sayings", "cerdd o ddywediadau doeth"),
        "A bard’s provisions for the journey through life: a long poem of proverbs with the refrain ‘The wealth of the world, let it go, it will come.’",
        "Lluniaeth y bardd ar daith bywyd: cerdd hir o ddiarhebion gyda’r gytgan ‘Golud byd, eid, dyfod.’",
        "D. Silvan Evans’s note says the poem is a collection of proverbs in verse, given to Llefoed, called Wynebglawr, ‘the broad-faced’, who was said to have lived about the beginning of the tenth century. It is the only poem that bears his name. Gosymddaith means provisions for a journey: the bard’s store for the road through life.[[cite:rb-skene2]]",
        "Mae nodyn D. Silvan Evans yn dweud mai casgliad o ddiarhebion ar gân yw’r gerdd, a roddir i Lefoed, a elwid Wynebglawr, y dywedid iddo fyw tua dechrau’r ddegfed ganrif. Hi yw’r unig gerdd sy’n dwyn ei enw. Ystyr gosymddaith yw lluniaeth ar gyfer taith: stôr y bardd ar gyfer ffordd bywyd.[[cite:rb-skene2]]",
        "Again and again comes the refrain, ‘The wealth of the world, let it go, it will come.’ Around it run some hundred lines of sayings: there will be fair weather after rain, a mirror is not visible in the dark, and ‘blessed is he to whom are given the favour of God and long life’.[[cite:rb-skene1]]",
        "Dro ar ôl tro daw’r gytgan, ‘Golut byt eyt dy daw.’ O’i chwmpas mae tua chant o linellau o ddywediadau: daw hindda wedi glaw, ni welir drych yn y tywyllwch, a gwyn ei fyd y sawl a gaiff ffafr Duw a hir oes.[[cite:rb-skene1,rb-evans]]"),
}

FIGS = {}
TEXTS = []
PAGES = {}

_NOTE_EN = ("The Red Book’s scribe wrote these poems straight across the column like prose, marking the ends of lines with points. "
            "The Welsh here is the manuscript as J. Gwenogvryn Evans printed it, letter by letter, in 1911, broken into lines at the "
            "scribe’s own points, so some lines hold more than one line of verse. The scribe’s own letters for w and ll are printed here as w and ll. The English beside it is the translation D. Silvan "
            "Evans made for W. F. Skene in 1868. It keeps close to the words, and in the hardest lines it can only guess, so scholars "
            "today read some lines differently.[[cite:rb-evans,rb-skene1]]")
_NOTE_CY = ("Ysgrifennodd copïydd y Llyfr Coch y cerddi hyn yn syth ar draws y golofn fel rhyddiaith, gan nodi diwedd llinellau â "
            "phwyntiau. Mae’r Gymraeg yma fel yr argraffodd J. Gwenogvryn Evans y llawysgrif, lythyren wrth lythyren, yn 1911, wedi’i "
            "thorri’n llinellau wrth bwyntiau’r copïydd ei hun, felly mae rhai llinellau’n dal mwy nag un llinell o farddoniaeth. Mae llythrennau arbennig y copïydd am w ac ll wedi’u hargraffu yma fel w ac ll. Y Saesneg "
            "wrth ei hochr yw’r cyfieithiad a wnaeth D. Silvan Evans i W. F. Skene yn 1868. Mae’n cadw’n agos at y geiriau, ac yn y "
            "llinellau anoddaf ni all ond dyfalu, felly mae ysgolheigion heddiw’n darllen rhai llinellau’n wahanol.[[cite:rb-evans,rb-skene1]]")

_LINKS = [("book-red.html", "The Red Book of Hergest", "Llyfr Coch Hergest"),
          ("texts.html#poems-red", "Every poem of the Red Book", "Pob cerdd yn y Llyfr Coch")]
_WISE = {"bid-goch-crib-ceiliog", "gnawd-gwynt", "calan-gaeaf", "baglawg-byddin", "gorwyn-blaen-onn"}
_PROPH = {"mal-rhod-yn-troi", "mochdaw-byd", "llynges-fon", "crist-iesu-lleufer", "mor-yw-gwael-gweled"}
_ORDER = list(FULL)


def _next(i):
    """A link to the next poem of the same kind, so a reader can walk through the set."""
    same = [x for x in _ORDER if (x in _WISE) == (i in _WISE) and (x in _PROPH) == (i in _PROPH)]
    if len(same) < 2:
        return []
    n = same[(same.index(i) + 1) % len(same)]
    return [(f"text-{n}.html", _P[n][0], _P[n][1])]


for _id, (_en, _cy, (_ken, _kcy), _sen, _scy, _a_en, _a_cy, _b_en, _b_cy) in _P.items():
    _num, _w, _t = FULL[_id]
    FIGS[f"rb-{_id}"] = full((_en, _cy), _w, _t,
                             (f"Red Book of Hergest {_num}. " + _WHERE[0], f"Llyfr Coch Hergest {_num}. " + _WHERE[1]), _EV)
    TEXTS.append(dict(id=_id, en=_en, cy=_cy, date="Written down about 1400", dateCy="Ysgrifennwyd tua 1400", era="medieval",
                      sumEn=_sen, sumCy=_scy,
                      kept=("The Red Book of Hergest (Jesus College MS 111), Bodleian Library, Oxford",
                            "Llyfr Coch Hergest (Coleg Iesu MS 111), Llyfrgell Bodley, Rhydychen"),
                      pic="g:trea-red-book"))
    PAGES[_id] = dict(pEn=[
        f"|| Book | the Red Book of Hergest, poem {_num}",
        f"|| Kind | {_ken}",
        f"|| Length | {len(_t)} lines in the English translation",
        "## Who it was for", _G[_id][0],
        "## What it says", _a_en, _b_en, _G[_id][2],
        f"!! rb-{_id}",
        "## The text on this page",
        _NOTE_EN,
    ], pCy=[
        f"|| Llyfr | Llyfr Coch Hergest, cerdd {_num}",
        f"|| Math | {_kcy}",
        f"|| Hyd | {len(_t)} o linellau yn y cyfieithiad Saesneg",
        "## I bwy y canwyd hi", _G[_id][1],
        "## Beth mae’n ei ddweud", _a_cy, _b_cy, _G[_id][3],
        f"!! rb-{_id}",
        "## Y testun ar y dudalen hon",
        _NOTE_CY,
    ], people=[], links=_LINKS + _next(_id))

_SKENE = (P, "W. F. Skene (ed.), translations by D. Silvan Evans and Robert Williams", "The Four Ancient Books of Wales",
          "two volumes, Edmonston and Douglas, Edinburgh, 1868",
          "The Red Book poems in Welsh with D. Silvan Evans’s English translation and notes. The translation these pages print.",
          "Cerddi’r Llyfr Coch yn Gymraeg gyda chyfieithiad Saesneg a nodiadau D. Silvan Evans. Y cyfieithiad a argreffir ar y tudalennau hyn.", _SK1)
_EVANS = (P, "J. Gwenogvryn Evans (ed.)", "The Poetry in the Red Book of Hergest", "Llanbedrog, 1911",
          "All the poetry of the manuscript, letter by letter. The Welsh these pages print.",
          "Holl farddoniaeth y llawysgrif, lythyren wrth lythyren. Y Gymraeg a argreffir ar y tudalennau hyn.", _EV)
_JACKSON = (B, "Kenneth Jackson (ed.)", "Early Welsh Gnomic Poems", "University of Wales Press, Cardiff, 1935",
            "The old Welsh poems of nature and wise sayings, edited with notes.", "Hen gerddi natur a dywediadau doeth Cymru, wedi’u golygu gyda nodiadau.")
_GRIFFITHS = (B, "Margaret Enid Griffiths", "Early Vaticination in Welsh with English Parallels", "University of Wales Press, Cardiff, 1937",
              "The old Welsh poems of prophecy and where they came from.", "Hen gerddi darogan Cymru a’u tarddiad.")

REFS = {f"text-{_id}": dict(dwb=[], items=[_SKENE, _EVANS] + ([_JACKSON] if _id in _WISE else [_GRIFFITHS] if _id in _PROPH else []))
        for _id in _P}
