"""Battle write-ups, batch 1 (17 November 2026): Crug Mawr, Mynydd Carn, Crogen, Irfon Bridge (Orewin Bridge),
Bryn Glas and Pwll Melyn. See src/battle_long.py for the format.

Every quotation was read in the named translation before it went in: Brut y Tywysogion in John Williams ab Ithel's
translation (Rolls Series, 1860), Gerald of Wales in Sir Richard Colt Hoare's translation (Everyman, 1908), the Life of
Gruffudd ap Cynan in Arthur Jones's translation (1910), Adam of Usk in E. Maunde Thompson's translation (1904) and
J. E. Lloyd's History of Wales (1911). The longbow at Crug Mawr is told as what some writers hold, because no chronicle
of 1136 names the weapons (Ifan asked for the Welsh longbowmen; EDITORIAL.md: proud and true).
"""
from refs import P, B, W
from refs2 import LLOYD

C = "https://creativecommons.org/licenses/"
SA2, SA4, BY25 = ("CC BY-SA 2.0", C + "by-sa/2.0"), ("CC BY-SA 4.0", C + "by-sa/4.0"), ("CC BY 2.5", C + "by/2.5")
PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


def _wiki(t, note_en, note_cy, slug):
    return dict(short=("Wikipedia", "Wikipedia"), t=t, by=("Wikipedia", "Wikipedia"), note=(note_en, note_cy),
                url="https://en.wikipedia.org/wiki/" + slug, lang="en")


def _book(short, t, by_en, by_cy, note_en, note_cy, url):
    return dict(short=short, t=t, by=(by_en, by_cy), note=(note_en, note_cy), url=url, lang="en")


AR = "https://archive.org/details/"
BRUT_URL = AR + "brutytywysogiono00cara"
GERALD_URL = AR + "itinerarythroug00girauoft"
LLOYD2_URL = AR + "historyofwalesfr02lloyuoft"
GRUFFUDD_URL = AR + "cu31924028052482"
USK_URL = AR + "chroniconadaedeu00adamuoft"

BRUT = (P, "John Williams ab Ithel (ed. and trans.)", "Brut y Tywysogion, or The Chronicle of the Princes", "Longman, 1860 (Rolls Series)",
        "The chronicle of the princes in Welsh with an English translation, year by year from 681 to 1282.",
        "Cronicl y tywysogion yn Gymraeg gyda chyfieithiad Saesneg, flwyddyn wrth flwyddyn o 681 hyd 1282.", BRUT_URL)
GERALD = (P, "Gerald of Wales, trans. Sir Richard Colt Hoare", "The Itinerary through Wales and The Description of Wales", "J. M. Dent (Everyman’s Library), 1908",
          "Gerald’s journey round Wales in 1188 and his picture of the Welsh at war and at home.",
          "Taith Gerallt o amgylch Cymru yn 1188 a’i ddarlun o’r Cymry wrth ryfela a gartref.", GERALD_URL)
LIFE_GRUFFUDD = (P, "Arthur Jones (ed. and trans.)", "The History of Gruffydd ap Cynan", "Manchester University Press, 1910",
                 "The life of the king of Gwynedd written within a lifetime of his death, in Welsh and English.",
                 "Buchedd brenin Gwynedd a ysgrifennwyd o fewn oes i’w farw, yn Gymraeg ac yn Saesneg.", GRUFFUDD_URL)
ADAM_USK_TR = (P, "E. Maunde Thompson (ed. and trans.)", "Chronicon Adae de Usk, A.D. 1377–1421", "Henry Frowde, 1904",
               "The chronicle of Adam of Usk, who lived through Owain Glyndŵr’s rising, with an English translation.",
               "Cronicl Adda o Frynbuga, a fu fyw drwy wrthryfel Owain Glyndŵr, gyda chyfieithiad Saesneg.", USK_URL)
DAVIES_REVOLT = (B, "R. R. Davies", "The Revolt of Owain Glyn Dŵr", "Oxford University Press, 1995",
                 "The standard history of Owain’s war, its battles and its people.",
                 "Prif hanes rhyfel Owain, ei frwydrau a’i bobl.")
WARNER = (B, "Philip Warner", "Famous Welsh Battles", "Fontana, 1977",
          "The great battles of Welsh history told one by one, with the ground they were fought over.",
          "Brwydrau mawr hanes Cymru fesul un, gyda’r tir lle’u hymladdwyd.")
SMITH_LLYWELYN = (B, "J. Beverley Smith", "Llywelyn ap Gruffudd, Prince of Wales", "University of Wales Press, 1998",
                  "The full life of the last prince, with every account of his death weighed.",
                  "Bywyd llawn y tywysog olaf, gyda phob hanes am ei farw wedi’i bwyso.")
COFLEIN_BATTLES = (W, "Royal Commission on the Ancient and Historical Monuments of Wales", "Coflein: the battlefields of Wales", "coflein.gov.uk",
                   "The national record of historic sites in Wales, with the battlefield entries of the Welsh Battlefields survey.",
                   "Cofnod cenedlaethol safleoedd hanesyddol Cymru, gyda chofnodion maes y frwydr arolwg Meysydd Brwydrau Cymru.",
                   "https://coflein.gov.uk")

LONG = {}

# ---------------------------------------------------------------- Crug Mawr, 1136
LONG["crugmawr"] = dict(
    top="map",
    figs={"map": fig("Crug Mawr.jpg", "Llywelyn2000", SA4, "Banc-y-Warren, the great hill near Cardigan where the battle of Crug Mawr was fought.",
                     "Banc-y-Warren, y bryn mawr ger Aberteifi lle’r ymladdwyd brwydr Crug Mawr.", 866, 652)},
    people=["owain-gwynedd", "gruffudd-ap-rhys", "gwenllian", "gerallt-gymro"],
    refs=[BRUT, GERALD, LLOYD, WARNER, COFLEIN_BATTLES],
    en=[
        "In the autumn of 1136 the princes of Gwynedd and Deheubarth stood together on a hill two miles from Cardigan and broke the Norman power in west Wales. Gerald of Wales, whose own family fought on the other side, called it ‘a signal victory’, won ‘by a furious onset’.[[cite:bt-gerald-crug]]",
        "## A year of revolt",
        "King Henry I died in December 1135, and all of Wales rose. On 1 January 1136 the men of Gŵyr beat a Norman force at Llwchwr. Princess Gwenllian fell leading an army at Kidwelly, and her name became a war cry. In April Richard fitz Gilbert de Clare, the Norman lord of Ceredigion, was killed in an ambush near Abergavenny.[[cite:bt-crug-wiki]]",
        "## Two lions of Gwynedd",
        "Owain and Cadwaladr, sons of Gruffudd ap Cynan, came south twice that year. The Brut, the chronicle of the princes, praises them as ‘the ornament of all the Britons, their safety, their liberty, and their strength’, ‘two dauntless ones; two brave lions’.[[cite:bt-brut-1136]] In the summer they burned the castles of northern Ceredigion. Near the end of the year they came again with, the Brut says, ‘about six thousand fine infantry, and two thousand one hundred cavalry in armour’, and Gruffudd ap Rhys of Deheubarth joined them with the men of the south.[[cite:bt-brut-1136]]",
        "Lloyd, the great historian of medieval Wales, noticed what that army shows: ‘the Welsh had now learnt the arts of knighthood’ and could put armoured horsemen in the field beside ‘the old national infantry’.[[cite:bt-lloyd-crug]]",
        "## The great hill",
        "Against them came every Norman lord of the south: Stephen the constable of Cardigan, Robert fitz Martin of Cemais, the sons of Gerald of Windsor, and ‘all the Flemings, and all the marchers, and all the French’.[[cite:bt-brut-1136]] They met at Crug Mawr, the great hill, now called Banc-y-Warren, beside the road north out of Cardigan. The hill already had that name in the ninth century.[[cite:bt-lloyd-crug,bt-crug-wiki]]",
        "> After joining battle, with cruel fighting on every side, the Flemings and the Normans took to flight. | Brut y Tywysogion, translated by John Williams ab Ithel, 1860",
        "## The bridge over the Teifi",
        "The Welsh drove them down to the river. The bridge over the Teifi broke under the fleeing army, and so many drowned that, in the words of an English chronicler, the river ‘was so choked with the carcasses of men and horses that folks passed over dry footed’. The Brut counts about three thousand of them lost. Cardigan town was taken and burned, though the castle held out.[[cite:bt-crug-wiki,bt-brut-1136]]",
        "## The Welsh longbow",
        "No chronicle of 1136 tells us which weapons won the day. But Gerald of Wales, writing fifty years later, knew the Welsh at war. ‘As South Wales excels in the use of the bow,’ he wrote, ‘so North Wales is distinguished for its skill in the lance.’ Both were on the hill at Crug Mawr.[[cite:bt-gerald-lance]]",
        "Gerald saw the arrows of Gwent driven through an oak door four fingers thick at Abergavenny, and heard of a knight pinned through his armoured thigh, his saddle and his horse. The longbows were of wild elm, ‘not calculated to shoot an arrow to a great distance, but to inflict very severe wounds in close fight’.[[cite:bt-gerald-bow]] Some modern writers hold that the Welsh longbowmen won Crug Mawr, and in 2018 Adam Price argued that the Welsh met the Norman threat with a weapon of their own.[[cite:bt-crug-wiki]]",
        "## Home in triumph",
        "‘Owain and Cadwalader returned, happy and rejoicing, to their country,’ says the Brut, ‘having obtained the victory honourably, with an immense number of prisoners, and spoils, and costly garments and arms.’[[cite:bt-brut-1136]] Ceredigion was free of the Normans for a generation. The next year Owain became king of Gwynedd, and he went on to rule as Owain Gwynedd, prince of the Welsh.[[cite:bt-crug-wiki]]",
    ],
    cy=[
        "Yn hydref 1136 safodd tywysogion Gwynedd a Deheubarth gyda’i gilydd ar fryn ddwy filltir o Aberteifi a thorri grym y Normaniaid yng ngorllewin Cymru. Galwodd Gerallt Gymro, yr oedd ei deulu ei hun yn ymladd ar yr ochr arall, hi’n ‘fuddugoliaeth nodedig’, a enillwyd ‘drwy ruthr ffyrnig’.[[cite:bt-gerald-crug]]",
        "## Blwyddyn o wrthryfel",
        "Bu farw’r Brenin Harri I ym mis Rhagfyr 1135, a chododd Cymru gyfan. Ar 1 Ionawr 1136 trechodd gwŷr Gŵyr lu Normanaidd yn Llwchwr. Syrthiodd y Dywysoges Gwenllian yn arwain byddin yng Nghydweli, a daeth ei henw’n gri ryfel. Ym mis Ebrill lladdwyd Richard fitz Gilbert de Clare, arglwydd Normanaidd Ceredigion, mewn cyrch ger y Fenni.[[cite:bt-crug-wiki]]",
        "## Dau lew Gwynedd",
        "Daeth Owain a Chadwaladr, meibion Gruffudd ap Cynan, tua’r de ddwywaith y flwyddyn honno. Mae’r Brut, cronicl y tywysogion, yn eu moli fel ‘tegwch yr holl Frytaniaid a’u diogelwch a’u rhyddid a’u cadernid’, ‘dau ddiofn, dau lew dewrion’.[[cite:bt-brut-1136]] Yn yr haf llosgasant gestyll gogledd Ceredigion. Tua diwedd y flwyddyn daethant eto gyda, medd y Brut, tua chwe mil o wŷr traed dethol a dwy fil a chant o farchogion arfog, ac ymunodd Gruffudd ap Rhys o Ddeheubarth â hwy gyda gwŷr y de.[[cite:bt-brut-1136]]",
        "Sylwodd Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, ar yr hyn y mae’r fyddin honno’n ei ddangos: roedd y Cymry bellach wedi dysgu crefft y marchog, a gallent roi gwŷr meirch arfog yn y maes wrth ochr hen wŷr traed y genedl.[[cite:bt-lloyd-crug]]",
        "## Y bryn mawr",
        "Yn eu herbyn daeth pob arglwydd Normanaidd yn y de: Ystyfan cwnstabl Aberteifi, Robert fitz Martin o Gemais, meibion Gerallt o Windsor, a’r holl Fflemiaid, holl wŷr y Mers a’r holl Ffrancod.[[cite:bt-brut-1136]] Cyfarfuant yng Nghrug Mawr, y bryn mawr, a elwir heddiw’n Fanc-y-Warren, wrth y ffordd tua’r gogledd o Aberteifi. Roedd yr enw hwnnw ar y bryn eisoes yn y nawfed ganrif.[[cite:bt-lloyd-crug,bt-crug-wiki]]",
        "> A gwedy kyrchu y vrwydyr ac ymlad yn greulawn o bop tu y kymerth y Fflemisseit ar Normanyeit eu ffo. | Brut y Tywysogion, golygwyd gan John Williams ab Ithel, 1860",
        "## Y bont dros Deifi",
        "Gyrrodd y Cymry hwy i lawr at yr afon. Torrodd y bont dros Deifi dan y fyddin a ffoai, a boddodd cynifer nes bod yr afon, yng ngeiriau croniclwr Seisnig, mor llawn o gyrff dynion a meirch nes i bobl groesi’n sych eu traed. Mae’r Brut yn cyfrif tua thair mil ohonynt wedi’u colli. Cipiwyd tref Aberteifi a’i llosgi, er i’r castell ddal.[[cite:bt-crug-wiki,bt-brut-1136]]",
        "## Y bwa hir Cymreig",
        "Nid oes yr un cronicl o 1136 yn dweud wrthym pa arfau a enillodd y dydd. Ond roedd Gerallt Gymro, a ysgrifennai hanner can mlynedd yn ddiweddarach, yn adnabod y Cymry wrth ryfela. ‘Fel y mae De Cymru’n rhagori yn y defnydd o’r bwa,’ meddai, ‘felly mae Gogledd Cymru’n nodedig am ei fedr gyda’r waywffon.’ Roedd y ddau ar y bryn yng Nghrug Mawr.[[cite:bt-gerald-lance]]",
        "Gwelodd Gerallt saethau Gwent wedi’u gyrru drwy ddrws derw bedwar bys o drwch yn y Fenni, a chlywodd am farchog wedi’i hoelio drwy ei glun arfog, ei gyfrwy a’i geffyl. O lwyfen wyllt y gwnaed y bwâu hir, nid i saethu ymhell, meddai, ond i roi clwyfau difrifol iawn mewn ymladd agos.[[cite:bt-gerald-bow]] Mae rhai awduron heddiw o’r farn mai’r saethwyr bwa hir Cymreig a enillodd Grug Mawr, ac yn 2018 dadleuodd Adam Price i’r Cymry ateb bygythiad y Normaniaid ag arf o’u heiddo eu hunain.[[cite:bt-crug-wiki]]",
        "## Adref mewn buddugoliaeth",
        "‘Ymchwelodd Owain a Chadwaladr i’w gwlad yn hyfryd lawen,’ medd y Brut, ‘wedi cael y fuddugoliaeth yn anrhydeddus, a chael dirfawr amlder o gaeth ac anrheithiau a gwisgoedd mawrwerthog ac arfau.’[[cite:bt-brut-1136]] Bu Ceredigion yn rhydd o’r Normaniaid am genhedlaeth. Y flwyddyn wedyn daeth Owain yn frenin Gwynedd, ac aeth ymlaen i deyrnasu fel Owain Gwynedd, tywysog y Cymry.[[cite:bt-crug-wiki]]",
    ],
)

# ---------------------------------------------------------------- Mynydd Carn, 1081
LONG["mynyddcarn"] = dict(
    people=["gruffudd-ap-cynan", "rhys-ap-tewdwr", "meilyr-brydydd", "sulien"],
    refs=[LIFE_GRUFFUDD, BRUT, LLOYD, WARNER],
    en=[
        "In 1081 two exiled kings met at the harbour below St Davids, swore friendship on the relics of Dewi, and marched north to win back their kingdoms in a single evening. The battle on the Mountain of the Cairn settled who would rule Gwynedd for two hundred years.[[cite:bt-carn-life,bt-carn-lloyd]]",
        "## Two kings without a kingdom",
        "Gruffudd ap Cynan, heir of the old line of Gwynedd, had been driven out to Ireland. Rhys ap Tewdwr, king of Deheubarth, had lost his kingdom to a league of three rulers: Caradog ap Gruffudd of Gwent and Morgannwg, with Norman crossbowmen in his pay, Meilyr ap Rhiwallon of Powys, and Trahaearn ap Caradog, king of Gwynedd.[[cite:bt-carn-life]]",
        "## The meeting at Porth Clais",
        "Gruffudd sailed from Waterford with ‘a kingly fleet’ of Danes, Irishmen and Britons, and landed at Porth Clais. Rhys came down to the harbour with Bishop Sulien and the clergy of St Davids. His biographer gives Rhys’s greeting: ‘Welcome Gruffydd, King of the Kings of Wales. To you I fly.’ Rhys promised half his kingdom, the two swore on the relics in the church of Dewi, and with the bishop’s blessing they set out that same day.[[cite:bt-carn-life,bt-carn-lloyd]]",
        "## An army of many peoples",
        "Gruffudd’s host was a sight to remember: ‘the men of Denmark and their two-edged axes, and the spear-armed Irishmen with their sharp iron pila, and the men of Gwynedd armed with sword and targe’.[[cite:bt-carn-life]] At its head went one hundred and sixty men of Gwynedd under Cynddelw son of Conus of Môn, and Rhys brought a small company of the men of the south.[[cite:bt-carn-life]]",
        "## Battle at evening",
        "After a long day’s march they came at dusk on the camp of the three kings on a mountain. Rhys wanted to wait for morning. Gruffudd would not: ‘I am for battle and shall charge upon them.’[[cite:bt-carn-life]]",
        "> Then there was a contest whose memory was mighty to posterity. The cries of the combatants rose in the air; the earth resounded with the tumult of the horses and footmen. | The History of Gruffydd ap Cynan, translated by Arthur Jones, 1910",
        "Gruffudd, the biography says, went into the fight ‘like a hero and a lion, without respite scattering his opponents with his gleaming sword’. Trahaearn fell, with twenty-five of his household around him, and Caradog and Meilyr died too. The pursuit went on through the night by the light of the moon and all the next day.[[cite:bt-carn-life,bt-carn-brut]]",
        "## The Mountain of the Cairn",
        "‘The hill on which the battle took place the people of the country call Mynydd Carn,’ the biography says, ‘that is to say, the Mountain of the Cairn, for a huge cairn of stones is there under which was buried a hero in olden times.’[[cite:bt-carn-life]] Where it was is no longer known. Lloyd thought it could not have been far from the borders of Dyfed, about a day’s march from St Davids.[[cite:bt-carn-lloyd]]",
        "## A poem for the day",
        "The court poet Meilyr Brydydd sang of the battle. Lloyd counted his poem the earliest piece of Welsh verse that can be dated by the events it names.[[cite:bt-carn-lloyd]]",
        "## What it won",
        "Rhys ap Tewdwr ruled Deheubarth again until 1093. Gruffudd ap Cynan, after years in a Norman prison and a daring escape, ruled Gwynedd until his death in 1137, and his sons Owain Gwynedd and Cadwaladr, his grandson Llywelyn Fawr and his great-great-grandson Llywelyn ap Gruffudd held it after him until 1283.[[cite:bt-carn-wiki]]",
    ],
    cy=[
        "Yn 1081 cyfarfu dau frenin alltud yn yr harbwr islaw Tyddewi, tyngu cyfeillgarwch ar greiriau Dewi, a gorymdeithio tua’r gogledd i ennill eu teyrnasoedd yn ôl mewn un noson. Penderfynodd y frwydr ar Fynydd y Garn pwy fyddai’n rheoli Gwynedd am ddau gan mlynedd.[[cite:bt-carn-life,bt-carn-lloyd]]",
        "## Dau frenin heb deyrnas",
        "Roedd Gruffudd ap Cynan, etifedd hen linach Gwynedd, wedi’i yrru i Iwerddon. Roedd Rhys ap Tewdwr, brenin Deheubarth, wedi colli ei deyrnas i gynghrair o dri rheolwr: Caradog ap Gruffudd o Went a Morgannwg, gyda bwasaethwyr Normanaidd yn ei gyflog, Meilyr ap Rhiwallon o Bowys, a Thrahaearn ap Caradog, brenin Gwynedd.[[cite:bt-carn-life]]",
        "## Y cyfarfod ym Mhorth Clais",
        "Hwyliodd Gruffudd o Waterford gyda llynges frenhinol o Ddaniaid, Gwyddelod a Brythoniaid, a glanio ym Mhorth Clais. Daeth Rhys i lawr i’r harbwr gyda’r Esgob Sulien a chlerigwyr Tyddewi. Mae ei gofiannydd yn rhoi cyfarchiad Rhys: ‘Hanbych well, Gruffudd, brenin brenhinoedd Cymru. Atat ti yr wyf i ar ffo.’ Addawodd Rhys hanner ei deyrnas, tyngodd y ddau ar y creiriau yn eglwys Dewi, a chyda bendith yr esgob cychwynasant yr un diwrnod.[[cite:bt-carn-life,bt-carn-lloyd]]",
        "## Byddin o lawer o bobloedd",
        "Roedd llu Gruffudd yn olygfa i’w chofio: gwŷr Denmarc a’u bwyeill daufiniog, y Gwyddyl â’u gwaywffyn haearn llym, a gwŷr Gwynedd â chleddyf a tharian.[[cite:bt-carn-life]] Ar ei flaen aeth cant a thrigain o wŷr Gwynedd dan Gynddelw fab Conus o Fôn, a daeth Rhys â mintai fach o wŷr y de.[[cite:bt-carn-life]]",
        "## Brwydr gyda’r hwyr",
        "Wedi taith diwrnod hir daethant gyda’r nos ar wersyll y tri brenin ar fynydd. Roedd Rhys am aros tan y bore. Ni fynnai Gruffudd: ‘Mi a’m byddin a ruthraf iddynt hwy.’[[cite:bt-carn-life]]",
        "> Gweiddi’r ymladdwyr a ddyrchafwyd i’r awyr; seinio a wnâi’r ddaear gan dwrf y meirch a’r pedyt. | Hanes Gruffudd ap Cynan, golygwyd gan Arthur Jones, 1910",
        "Aeth Gruffudd i’r frwydr, medd y cofiant, fel cawr ac fel llew, yn gwasgaru ei wrthwynebwyr heb orffwys â’i gleddyf disglair. Syrthiodd Trahaearn, gyda phump ar hugain o’i osgordd o’i gwmpas, a bu farw Caradog a Meilyr hefyd. Aeth yr ymlid ymlaen drwy’r nos wrth olau’r lleuad a thrwy’r dydd wedyn.[[cite:bt-carn-life,bt-carn-brut]]",
        "## Mynydd y Garn",
        "‘Y mynydd y bu’r frwydr arno,’ medd y cofiant, ‘a eilw cyfiaith y wlad Mynydd Carn, sef yw hynny Mynydd y Garnedd, canys yno y mae dirfawr garnedd o feini, a than honno y claddwyd rhyswr yng nghynoesoedd gynt.’[[cite:bt-carn-life]] Ni wyddys ble’r oedd bellach. Credai Lloyd na allai fod ymhell o ffiniau Dyfed, tua diwrnod o daith o Dyddewi.[[cite:bt-carn-lloyd]]",
        "## Cerdd i’r diwrnod",
        "Canodd bardd y llys, Meilyr Brydydd, am y frwydr. Cyfrifai Lloyd ei gerdd yn ddarn cynharaf o farddoniaeth Gymraeg y gellir ei ddyddio drwy’r digwyddiadau y mae’n eu henwi.[[cite:bt-carn-lloyd]]",
        "## Yr hyn a enillodd",
        "Rheolodd Rhys ap Tewdwr Ddeheubarth eto hyd 1093. Rheolodd Gruffudd ap Cynan, wedi blynyddoedd yng ngharchar y Normaniaid a dihangfa feiddgar, Wynedd hyd ei farw yn 1137, a daliodd ei feibion Owain Gwynedd a Chadwaladr, ei ŵyr Llywelyn Fawr a gor-or-ŵyr Llywelyn ap Gruffudd hi ar ei ôl hyd 1283.[[cite:bt-carn-wiki]]",
    ],
)

# ---------------------------------------------------------------- Crogen, 1165
LONG["crogen"] = dict(
    top="berwyn",
    figs={"berwyn": fig("Cadair Berwyn.jpg", "Stemonitis", PD, "The Berwyn ridge, where wind and rain drove back the army of Henry II in 1165.",
                        "Crib y Berwyn, lle gyrrodd gwynt a glaw fyddin Harri II yn ôl yn 1165.", 644, 450)},
    people=["owain-gwynedd", "yr-arglwydd-rhys", "owain-cyfeiliog"],
    refs=[BRUT, GERALD, LLOYD, WARNER],
    en=[
        "In the summer of 1165 the most powerful king in Europe marched into Wales to finish the Welsh for ever. He met, for once, a Wales united: every prince of the land in one camp at Corwen, and a few picked men in the woods of the Ceiriog valley who would not give way.[[cite:bt-crogen-brut]]",
        "## A king’s great army",
        "Henry II ruled England, Normandy and half of France. After Owain Gwynedd and the Lord Rhys rose against him in 1164, he gathered, in the words of the Brut, ‘a vast army of the choice warriors of England, Normandy, Flanders, Anjou, Gascony, and all Scotland’, and came to Oswestry, ‘purposing to transport and destroy the whole of the Britons’.[[cite:bt-crogen-brut]]",
        "## All Wales at Corwen",
        "Against him came Owain Gwynedd and his brother Cadwaladr ‘and the whole force of Gwynedd with them’, the Lord Rhys ‘accompanied by the whole of South Wales’, Owain Cyfeiliog and Iorwerth Goch with the men of Powys, and the sons of Madog ab Idnerth with all their country. ‘And together, united and undaunted, they came into Edeyrnion, and encamped at Corwen.’[[cite:bt-crogen-brut]]",
        "## The wood of the Ceiriog",
        "For a long time the two armies watched each other. Then the king, ‘extremely enraged’, moved into the woods of the Ceiriog valley and had his men cut the trees down to open a road.[[cite:bt-crogen-brut]]",
        "> And there a few chosen Welshmen came bravely to oppose him, who knew not what it was to be restrained in the absence of the princes; and many of the mightiest fell on each side. | Brut y Tywysogion, translated by John Williams ab Ithel, 1860",
        "Welsh tradition places the fight at a gap in Offa’s Dyke below Chirk, called Adwy’r Beddau, the Gap of the Graves, where the dead were buried in the ditch of the Dyke. An account of 1697 says the graves could still be seen. Thomas Pennant gave it the name the Battle of Crogen in 1778.[[cite:bt-crogen-wiki]]",
        "## The storm on the Berwyn",
        "Henry pushed on up onto the Berwyn, making for Corwen. There, after a few days, ‘he was overtaken by a dreadful tempest of the sky, and extraordinary torrents of rain’; his food ran out, and he led his army back down into the plains of England.[[cite:bt-crogen-brut]] Gerald of Wales told the same story, and added that the king had not listened to the men who knew the country.[[cite:bt-crogen-wiki]]",
        "## What Wales won",
        "The king took his anger out on the hostages he held, among them two sons of Owain Gwynedd. Then he waited at Chester for a fleet from Dublin, sent it home, and went back to his lands across the sea. He never again led an army into Wales to conquer it.[[cite:bt-crogen-brut,bt-crogen-wiki]] The same year the Lord Rhys took Cardigan and Cilgerran, and within a few years Henry was dealing with Rhys as the lord of all south Wales.[[cite:bt-crogen-brut,bt-crogen-wiki]]",
        "## The oak at the Gate of the Dead",
        "Beside the B4500 near Chirk Castle, on the Offa’s Dyke Path, stands Derwen Adwy’r Meirwon, the Oak at the Gate of the Dead, thought to be more than a thousand years old and called the only living witness to the battle. A plaque to the battle was put up beside it in 2009, and another stands at Castle Mill Bridge, Bronygarth.[[cite:k4-oak-wiki,bt-crogen-wiki]]",
    ],
    cy=[
        "Yn haf 1165 gorymdeithiodd brenin mwyaf grymus Ewrop i Gymru i roi terfyn ar y Cymry am byth. Fe gyfarfu, am unwaith, â Chymru unedig: pob tywysog yn y wlad mewn un gwersyll yng Nghorwen, ac ychydig wŷr dethol yng nghoed Dyffryn Ceiriog na fynnent ildio.[[cite:bt-crogen-brut]]",
        "## Byddin fawr brenin",
        "Rheolai Harri II Loegr, Normandi a hanner Ffrainc. Wedi i Owain Gwynedd a’r Arglwydd Rhys godi yn ei erbyn yn 1164, casglodd, yng ngeiriau’r Brut, ddirfawr lu o etholedigion ymladdwyr Lloegr, Normandi, Fflandrys, Anjou, Gwasgwyn a Phrydyn gyfan, a daeth i Groesoswallt, gan fwriadu difa’r Brytaniaid oll.[[cite:bt-crogen-brut]]",
        "## Cymru gyfan yng Nghorwen",
        "Yn ei erbyn daeth Owain Gwynedd a’i frawd Cadwaladr a holl lu Gwynedd gyda hwy, yr Arglwydd Rhys gyda holl Ddeheubarth, Owain Cyfeiliog ac Iorwerth Goch gyda gwŷr Powys, a meibion Madog ab Idnerth gyda’u holl wlad. Ac ynghyd, yn unfryd ac yn ddiofn, daethant i Edeirnion a gwersylla yng Nghorwen.[[cite:bt-crogen-brut]]",
        "## Coed Ceiriog",
        "Am hir bu’r ddwy fyddin yn gwylio’i gilydd. Yna symudodd y brenin, yn ddig iawn, i goed Dyffryn Ceiriog a pheri i’w wŷr dorri’r coed i agor ffordd.[[cite:bt-crogen-brut]]",
        "> Ac yno ychydig o Gymry etholedig a ddaethant yn ddewr i’w wrthwynebu, na wyddent beth oedd eu hatal yn absenoldeb y tywysogion; a syrthiodd llawer o’r cedyrn o bob tu. | Brut y Tywysogion, ar sail cyfieithiad John Williams ab Ithel, 1860",
        "Mae traddodiad Cymru’n gosod yr ymladd wrth fwlch yng Nghlawdd Offa islaw’r Waun, a elwir Adwy’r Beddau, lle claddwyd y meirw yn ffos y Clawdd. Dywed hanes o 1697 fod y beddau i’w gweld o hyd. Rhoddodd Thomas Pennant yr enw Brwydr Crogen arni yn 1778.[[cite:bt-crogen-wiki]]",
        "## Y storm ar y Berwyn",
        "Gwthiodd Harri ymlaen i fyny i’r Berwyn, gan anelu am Gorwen. Yno, wedi ychydig ddyddiau, daeth arno dymestl ofnadwy o’r awyr a llifeiriant mawr o law; pallodd ei fwyd, ac arweiniodd ei fyddin yn ôl i lawr i wastatir Lloegr.[[cite:bt-crogen-brut]] Adroddodd Gerallt Gymro yr un stori, gan ychwanegu nad oedd y brenin wedi gwrando ar y gwŷr a adwaenai’r wlad.[[cite:bt-crogen-wiki]]",
        "## Yr hyn a enillodd Cymru",
        "Dialodd y brenin ar y gwystlon a ddaliai, yn eu plith ddau fab i Owain Gwynedd. Yna arhosodd yng Nghaer am lynges o Ddulyn, ei hanfon adref, a mynd yn ôl i’w diroedd dros y môr. Nid arweiniodd fyddin i Gymru eto i’w gorchfygu.[[cite:bt-crogen-brut,bt-crogen-wiki]] Yr un flwyddyn cipiodd yr Arglwydd Rhys Aberteifi a Chilgerran, ac o fewn ychydig flynyddoedd roedd Harri’n trin Rhys fel arglwydd holl dde Cymru.[[cite:bt-crogen-brut,bt-crogen-wiki]]",
        "## Y dderwen wrth Adwy’r Meirwon",
        "Wrth ochr y B4500 ger Castell y Waun, ar Lwybr Clawdd Offa, saif Derwen Adwy’r Meirwon, y credir ei bod dros fil o flynyddoedd oed ac a elwir yr unig dyst byw i’r frwydr. Gosodwyd plac i’r frwydr wrth ei hochr yn 2009, ac mae un arall wrth Bont Castle Mill, Bronygarth.[[cite:k4-oak-wiki,bt-crogen-wiki]]",
    ],
)

# ---------------------------------------------------------------- Irfon Bridge (Orewin Bridge), 1282
LONG["cilmeri"] = dict(
    people=["llywelyn-ap-gruffudd", "gruffudd-ab-yr-ynad-coch"],
    refs=[LLOYD, SMITH_LLYWELYN, BRUT, WARNER],
    en=[
        "On 11 December 1282, by the river Irfon near Builth, the men of Llywelyn ap Gruffudd, Prince of Wales, held a bridge against the English. English writers call it the battle of Orewin Bridge, from an old spelling of Irfon; it is also called the battle of Irfon Bridge, or of Builth. There the last prince of Wales of the old line fell.[[cite:bt-orewin-wiki]]",
        "## Why Llywelyn came south",
        "The war of 1282 had begun well for Wales. On 16 June the Welsh beat the Earl of Gloucester’s army near Llandeilo, and on 6 November they destroyed the English force that crossed the Menai at Moel-y-don. Edward I was gathering his strength to close in on Eryri, so Llywelyn went south, in Lloyd’s words, to ‘create a diversion which would relieve the pressure upon Gwynedd’.[[cite:bt-irfon-lloyd]]",
        "In the hills of Builth the Welsh came over to him readily. The castle, rebuilt at great cost on the south side of the Irfon where it runs into the Wye, was held by John Giffard and men from Shropshire.[[cite:bt-irfon-lloyd]]",
        "## The bridge and the ford",
        "The fullest account, by the English chronicler Walter of Guisborough, says Llywelyn left his main army on the high ground and sent men down to hold the bridge. The English under John Giffard and Roger Mortimer the younger could not force it, until a local man showed them a ford upstream. Lloyd, the great historian of Wales, saw the prince’s ‘faithful troops’ ‘holding the north bank of the Irfon against a determined English attack’.[[cite:bt-orewin-wiki,bt-irfon-lloyd]]",
        "## How the prince fell",
        "Llywelyn was away from his men when a soldier named Stephen de Frankton struck him down with a lance, not knowing who he was. The Hagnaby Chronicle tells instead of a long fight, and the Welsh Brut of a prince betrayed with only a few men about him. J. Beverley Smith weighed every account and wrote: ‘We cannot decide between them.’[[cite:bt-orewin-wiki,bt-irfon-lloyd]]",
        "> Probably somewhere near Llanganten, above the Irfon in Buellt, on the feast of St Damasus in the heart of winter Llywelyn ap Gruffudd died by the hand of a soldier serving the king of England. | J. Beverley Smith, Llywelyn ap Gruffudd, Prince of Wales",
        "## The flower of his men",
        "Many Welshmen died with him. The English commander Roger Lestrange wrote to the king of the death of Llywelyn and ‘the flower of his men’.[[cite:bt-orewin-wiki]] The prince’s head was carried to Edward and then to London. His body was taken by monks to the abbey of Cwm-hir.[[cite:bt-irfon-lloyd]]",
        "## Is it not the end of the world?",
        "His poet, Gruffudd ab yr Ynad Coch, heard the end of the world in the storms of that December. Lloyd gave two of his lines in English: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’[[cite:bt-irfon-lloyd]]",
        "## Not in vain",
        "Llywelyn’s brother Dafydd fought on until the summer of 1283. Lloyd, writing in 1911, ended his history with the prince: ‘It was for a far distant generation to see that the last Prince had not lived in vain, but by his life-work had helped to build solidly the enduring fabric of Welsh nationality.’[[cite:bt-irfon-lloyd]]",
        "Today a great stone of granite from Llywelyn’s own Caernarfonshire stands at Cilmeri, beside the road west of Builth Wells, with the words ‘Near this spot was killed Llywelyn our last leader 1282’. People gather there every December.[[cite:lp-cilmeri-wiki]]",
    ],
    cy=[
        "Ar 11 Rhagfyr 1282, wrth afon Irfon ger Llanfair-ym-Muallt, daliodd gwŷr Llywelyn ap Gruffudd, Tywysog Cymru, bont yn erbyn y Saeson. Mae awduron Saesneg yn ei galw’n frwydr Orewin Bridge, o hen sillafiad o Irfon; fe’i gelwir hefyd yn frwydr Pont Irfon, neu Fuallt. Yno syrthiodd tywysog olaf Cymru o’r hen linach.[[cite:bt-orewin-wiki]]",
        "## Pam y daeth Llywelyn tua’r de",
        "Roedd rhyfel 1282 wedi dechrau’n dda i Gymru. Ar 16 Mehefin trechodd y Cymry fyddin Iarll Caerloyw ger Llandeilo, ac ar 6 Tachwedd dinistriwyd y llu Seisnig a groesodd y Fenai ym Moel-y-don. Roedd Edward I yn casglu ei nerth i gau am Eryri, felly aeth Llywelyn tua’r de, yng ngeiriau Lloyd, i dynnu sylw a lleddfu’r pwysau ar Wynedd.[[cite:bt-irfon-lloyd]]",
        "Ym mryniau Buallt daeth y Cymry ato’n rhwydd. Daliwyd y castell, a ailadeiladwyd ar gost fawr ar ochr ddeheuol Irfon lle mae’n llifo i Wy, gan John Giffard a gwŷr o Swydd Amwythig.[[cite:bt-irfon-lloyd]]",
        "## Y bont a’r rhyd",
        "Mae’r hanes llawnaf, gan y croniclwr Seisnig Walter o Guisborough, yn dweud i Lywelyn adael ei brif fyddin ar y tir uchel ac anfon gwŷr i lawr i ddal y bont. Ni allai’r Saeson dan John Giffard a Roger Mortimer yr ieuaf ei chipio, nes i ŵr lleol ddangos rhyd iddynt i fyny’r afon. Gwelai Lloyd, hanesydd mawr Cymru, filwyr ffyddlon y tywysog yn dal glan ogleddol Irfon yn erbyn ymosodiad Seisnig penderfynol.[[cite:bt-orewin-wiki,bt-irfon-lloyd]]",
        "## Sut y syrthiodd y tywysog",
        "Roedd Llywelyn i ffwrdd oddi wrth ei wŷr pan drawodd milwr o’r enw Stephen de Frankton ef i lawr â gwaywffon, heb wybod pwy ydoedd. Mae Cronicl Hagnaby yn sôn yn hytrach am ymladd hir, a’r Brut Cymraeg am dywysog wedi’i fradychu heb ond ychydig wŷr o’i gwmpas. Pwysodd J. Beverley Smith bob hanes ac ysgrifennu na allwn ddewis rhyngddynt.[[cite:bt-orewin-wiki,bt-irfon-lloyd]]",
        "> Rywle ger Llanganten, mae’n debyg, uwchben Irfon ym Muallt, ar ŵyl Sant Damasus yng nghanol gaeaf, bu farw Llywelyn ap Gruffudd drwy law milwr yng ngwasanaeth brenin Lloegr. | J. Beverley Smith, Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Blodau ei wŷr",
        "Bu farw llawer o Gymry gydag ef. Ysgrifennodd y cadlywydd Seisnig Roger Lestrange at y brenin am farw Llywelyn a blodau ei wŷr.[[cite:bt-orewin-wiki]] Cariwyd pen y tywysog at Edward ac yna i Lundain. Aed â’i gorff gan fynachod i abaty Cwm-hir.[[cite:bt-irfon-lloyd]]",
        "## Poni welwch chwi ddiwedd y byd?",
        "Clywodd ei fardd, Gruffudd ab yr Ynad Coch, ddiwedd y byd yn stormydd y Rhagfyr hwnnw: ‘Och hyd atat ti, Dduw, na ddaw môr dros dir! Pa beth y’n gedir i ohiriaw?’[[cite:bt-irfon-lloyd]]",
        "## Nid yn ofer",
        "Ymladdodd Dafydd, brawd Llywelyn, ymlaen hyd haf 1283. Gorffennodd Lloyd, a ysgrifennai yn 1911, ei hanes gyda’r tywysog: cenhedlaeth bell a fyddai’n gweld nad yn ofer y bu fyw’r Tywysog olaf, ond iddo, drwy waith ei oes, helpu i adeiladu’n gadarn wead parhaol cenedligrwydd Cymru.[[cite:bt-irfon-lloyd]]",
        "Heddiw saif maen mawr o wenithfaen o Sir Gaernarfon, sir Llywelyn ei hun, yng Nghilmeri, wrth y ffordd i’r gorllewin o Lanfair-ym-Muallt, gyda’r geiriau ‘Ger y fan hon y lladdwyd Llywelyn ein Llyw Olaf 1282’. Daw pobl ynghyd yno bob Rhagfyr.[[cite:lp-cilmeri-wiki]]",
    ],
)

# ---------------------------------------------------------------- Bryn Glas (Pilleth), 1402
LONG["brynglas"] = dict(
    top="hill",
    figs={"hill": fig("Bryn Glâs and Pilleth Church - geograph.org.uk - 1861670.jpg", "Ian Paterson", SA2,
                      "Bryn Glas and the church of Pilleth, where the battle was fought", "Bryn Glas ac eglwys Pyllalai, lle’r ymladdwyd y frwydr", 1672, 1254),
          "drawing": fig("Brwydr Brynglas Llynnoedd Llonydd.jpg", "From a book of essays by Sir Owen M. Edwards", PD,
                         "The battle of Bryn Glas, an illustration in a book by Sir Owen M. Edwards", "Brwydr Bryn Glas, darlun mewn llyfr gan Syr Owen M. Edwards", 1306, 1114)},
    people=["owain-glyndwr", "catrin-glyndwr", "adam-of-usk"],
    refs=[ADAM_USK_TR, DAVIES_REVOLT, WARNER, COFLEIN_BATTLES],
    en=[
        "On 22 June 1402, St Alban’s day, Owain Glyndŵr’s army met the men of Herefordshire on the hillside of Bryn Glas above Pilleth, near Knighton, and destroyed them. It was one of the greatest Welsh victories ever won over an English army in the open field.[[cite:bt-brynglas-wiki]]",
        "## Owain’s third summer",
        "Owain had been proclaimed Prince of Wales in September 1400. In 1401 Conwy Castle was taken on Good Friday and Owain won at Mynydd Hyddgen. Early in 1402 his men captured Lord Grey of Ruthin, the neighbour whose quarrel had begun the war. By June Owain was in Maelienydd, a dozen miles from the English garrison town of Leominster.[[cite:bt-brynglas-wiki]]",
        "## Mortimer’s army",
        "To meet him came Sir Edmund Mortimer with the levies of Herefordshire. Mortimer was a great lord of the March, uncle to the young Earl of March, whose claim to the English crown was better than the king’s. Among his men were many Welsh longbowmen from his own lands.[[cite:bt-brynglas-wiki,bt-brynglas-mortimer]]",
        "## The trap on the hill",
        "The Wigmore Chronicle places the battle ‘upon the hill called Bryn Glas in Maelienydd near Knighton’.[[cite:bt-brynglas-wiki]] The ground has changed little, and it shows how Owain fought. He set part of his army on the slope, its longbowmen in plain view, and hid the rest in a valley to the side. As Mortimer’s army toiled up the hill, the Welsh longbowmen shot down into it from above, and the hidden men came out on its flank and rear.[[cite:bt-brynglas-wiki]]",
        "## The longbowmen change sides",
        "Then the Welsh longbowmen in Mortimer’s own army turned and loosed their arrows on the English. No one knows if they had planned it with Owain before the battle, or chose their side when they saw how it was going. Attacked from above, from the side and from behind, Mortimer’s army was destroyed.[[cite:bt-brynglas-wiki]]",
        "!! drawing",
        "> On the day of Saint Alban, near to Knighton in Wales, was a hard battle fought between the English under sir Edmund Mortimer and the Welsh under Owen Glendower, with woeful slaughter even to eight thousand souls, the victory being with Owen. | Adam of Usk, Chronicle, translated by E. Maunde Thompson, 1904",
        "Adam’s count is surely too high, but the dead included some of the leading men of the March: Sir Walter Devereux, Kinard de la Bere and Sir Robert Whitney.[[cite:bt-brynglas-wiki,bt-brynglas-usk]]",
        "## Mortimer joins Owain",
        "Mortimer himself was taken prisoner. Henry IV would not ransom him, and before the year was out Mortimer had joined Owain and married his daughter Catrin. Adam of Usk, who had been helped to his schooling by Mortimer’s father, wrote that his ‘wonderful deeds’ were still ‘told at the feast in song’.[[cite:bt-brynglas-usk,bt-brynglas-mortimer]]",
        "## Wales rises",
        "The news brought men who had waited to see which way the war would go flocking to Owain, and the English hurried soldiers into castles all over Wales. Shakespeare remembered the day in Henry IV, Part 1, where ‘the noble Mortimer, leading the men of Herefordshire to fight against the wild and irregular Glendower, was by the rude hand of that Welshman taken’.[[cite:bt-brynglas-wiki]]",
        "## Bryn Glas today",
        "St Mary’s church at Pilleth, older than the battle, stands on the slope of Bryn Glas with a holy well beside it. Above it a stand of Wellingtonia trees marks the place where the dead are said to be buried. The Royal Commission’s survey found that the exact field cannot be fixed, but the fighting was on or near Bryn Glas and its two neighbouring hills.[[cite:bt-brynglas-wiki]]",
    ],
    cy=[
        "Ar 22 Mehefin 1402, gŵyl Sant Alban, cyfarfu byddin Owain Glyndŵr â gwŷr Swydd Henffordd ar lethr Bryn Glas uwchben Pyllalai, ger Trefyclo, a’u dinistrio. Roedd yn un o’r buddugoliaethau Cymreig mwyaf erioed dros fyddin Seisnig yn y maes agored.[[cite:bt-brynglas-wiki]]",
        "## Trydydd haf Owain",
        "Cyhoeddwyd Owain yn Dywysog Cymru ym mis Medi 1400. Yn 1401 cipiwyd Castell Conwy ar Ddydd Gwener y Groglith ac enillodd Owain ar Fynydd Hyddgen. Yn gynnar yn 1402 daliodd ei wŷr yr Arglwydd Grey o Ruthun, y cymydog y dechreuodd ei gweryl y rhyfel. Erbyn Mehefin roedd Owain ym Maelienydd, ddwsin o filltiroedd o dref garsiwn Seisnig Llanllieni.[[cite:bt-brynglas-wiki]]",
        "## Byddin Mortimer",
        "I’w gyfarfod daeth Syr Edmund Mortimer gyda gwŷr Swydd Henffordd. Roedd Mortimer yn arglwydd mawr yn y Mers, yn ewythr i Iarll ifanc y Mers, yr oedd ei hawl i goron Lloegr yn well na hawl y brenin. Ymhlith ei wŷr roedd llawer o saethwyr bwa hir Cymreig o’i diroedd ei hun.[[cite:bt-brynglas-wiki,bt-brynglas-mortimer]]",
        "## Y fagl ar y bryn",
        "Mae Cronicl Wigmore yn gosod y frwydr ‘ar y bryn a elwir Bryn Glas ym Maelienydd ger Trefyclo’.[[cite:bt-brynglas-wiki]] Ychydig y newidiodd y tir, ac mae’n dangos sut yr ymladdodd Owain. Gosododd ran o’i fyddin ar y llethr, a’i saethwyr bwa hir yn amlwg, a chuddio’r gweddill mewn cwm i’r ochr. Wrth i fyddin Mortimer lafurio i fyny’r bryn, saethodd y saethwyr bwa hir Cymreig i lawr arni oddi uchod, a daeth y gwŷr cudd allan ar ei hystlys a’i chefn.[[cite:bt-brynglas-wiki]]",
        "## Y saethwyr bwa hir yn newid ochr",
        "Yna trodd y saethwyr bwa hir Cymreig ym myddin Mortimer ei hun a gollwng eu saethau ar y Saeson. Ni ŵyr neb a oeddent wedi trefnu hynny gydag Owain cyn y frwydr, ynteu dewis eu hochr pan welsant sut yr âi. Wedi’i tharo oddi uchod, o’r ochr ac o’r tu ôl, dinistriwyd byddin Mortimer.[[cite:bt-brynglas-wiki]]",
        "!! drawing",
        "> Ar ddydd Sant Alban, ger Trefyclo yng Nghymru, ymladdwyd brwydr galed rhwng y Saeson dan Syr Edmund Mortimer a’r Cymry dan Owain Glyndŵr, gyda lladdfa drist hyd at wyth mil o eneidiau, a’r fuddugoliaeth gydag Owain. | Adda o Frynbuga, Cronicl, ar sail cyfieithiad E. Maunde Thompson, 1904",
        "Mae cyfrif Adda’n sicr yn rhy uchel, ond ymhlith y meirw roedd rhai o brif wŷr y Mers: Syr Walter Devereux, Kinard de la Bere a Syr Robert Whitney.[[cite:bt-brynglas-wiki,bt-brynglas-usk]]",
        "## Mortimer yn ymuno ag Owain",
        "Daliwyd Mortimer ei hun yn garcharor. Ni fynnai Harri IV dalu ei bridwerth, a chyn diwedd y flwyddyn roedd Mortimer wedi ymuno ag Owain a phriodi ei ferch Catrin. Ysgrifennodd Adda o Frynbuga, a gafodd help i’w addysg gan dad Mortimer, fod ei weithredoedd rhyfeddol yn dal i gael eu hadrodd mewn cân yn y wledd.[[cite:bt-brynglas-usk,bt-brynglas-mortimer]]",
        "## Cymru’n codi",
        "Daeth y newyddion â gwŷr a fu’n aros i weld i ba ffordd yr âi’r rhyfel yn heidio at Owain, a brysiodd y Saeson filwyr i gestyll ledled Cymru. Cofiodd Shakespeare y diwrnod yn Henry IV, Part 1, lle daliwyd ‘y bonheddig Mortimer’, wrth arwain gwŷr Swydd Henffordd, gan law’r Cymro hwnnw, Glendower.[[cite:bt-brynglas-wiki]]",
        "## Bryn Glas heddiw",
        "Saif eglwys y Santes Fair ym Mhyllalai, sy’n hŷn na’r frwydr, ar lethr Bryn Glas gyda ffynnon sanctaidd wrth ei hochr. Uwch ei phen mae llwyn o goed Wellingtonia yn nodi’r man lle dywedir bod y meirw wedi’u claddu. Canfu arolwg y Comisiwn Brenhinol na ellir pennu’r union faes, ond bod yr ymladd ar Fryn Glas neu’n agos ato a’i ddau fryn cyfagos.[[cite:bt-brynglas-wiki]]",
    ],
)

# ---------------------------------------------------------------- Pwll Melyn, 1405
LONG["pwllmelyn"] = dict(
    people=["owain-glyndwr", "adam-of-usk", "hopcyn-ap-tomos"],
    refs=[ADAM_USK_TR, DAVIES_REVOLT, WARNER],
    visit=dict(see=("The pool of Pwll Melyn and the rising ground north of Usk Castle, towards Castle Farm and the Monkswood. A plaque near the spot has remembered the battle since 2007.",
                    "Llyn Pwll Melyn a’r tir sy’n codi i’r gogledd o Gastell Brynbuga, tua Castle Farm a Choed y Mynach. Mae plac ger y fan wedi cofio’r frwydr ers 2007."),
               access=("Usk town is open to all; the fields are farmland.", "Mae tref Brynbuga’n agored i bawb; tir fferm yw’r caeau.")),
    en=[
        "In the spring of 1405 Owain Glyndŵr’s eldest son led a bold attack on the castle of Usk, and his men made a stand in the hills and woods above the town. Owain’s brother fell there, with an abbot who stayed to tend the dying, and many brave men of Gwent and Morgannwg.[[cite:bt-pwll-wiki,bt-pwll-usk]]",
        "## The war in the south-east",
        "By 1405 Owain held most of Wales. He had made a treaty with the king of France, and a French army was coming. That March his men were beaten at Grosmont, and in the south-east the war needed a new victory.[[cite:bt-pwll-wiki]]",
        "## The attack on Usk",
        "Gruffudd ab Owain Glyndŵr, Owain’s eldest son, gathered ‘a great following’ and attacked the castle of Usk.[[cite:bt-pwll-usk]] It was stronger than he knew. Adam of Usk, who was born in the town, says it ‘had been put into some condition for defence’, and inside were Lord Grey of Codnor, Sir John Greyndour and many of the king’s soldiers. Dafydd Gam of Brecon was there too, and his knowledge of the country may have counted for much.[[cite:bt-pwll-usk,bt-pwll-wiki]]",
        "## The yellow pool",
        "The garrison came out against the Welsh, and the fighting spread north from the castle onto the rising ground by Pwll Melyn, the yellow pool. The historian J. E. Lloyd knew the place: ‘It is a well-known spot and the name has never been lost.’ When the pool was cleaned out long afterwards, many skeletons were found in it.[[cite:bt-pwll-wiki]]",
        "## Through the monks’ wood",
        "The English drove the Welsh back through the river Usk and up into the hill country, and the fighting went on through the Monkswood, a mile and a half north-west of the town. There Gruffudd was taken.[[cite:bt-pwll-usk]]",
        "> And they crushed them without ceasing, driving them through the monks’ wood, where the said Griffith was taken. | Adam of Usk, Chronicle, translated by E. Maunde Thompson, 1904",
        "## Those who fell",
        "Owain’s brother Tudur was killed in the field; he looked so like Owain that for a while the English believed Owain himself was dead. The abbot of Llantarnam, John ap Hywel, a firm friend of the rising, fell while he tended the wounded and dying of both sides.[[cite:bt-pwll-wiki]] Professor Gruffydd Aled Williams believes that Hopcyn ap Tomas of Ynysforgan, the scholar who owned the Red Book of Hergest, fell fighting for Owain here too.[[cite:pg-hopcyn-cy]]",
        "Adam of Usk writes that three hundred prisoners were beheaded in front of the castle. Gruffudd was taken to the king and held in captivity, and died in the Tower of London.[[cite:bt-pwll-usk]]",
        "## Two dates",
        "Adam gives the feast of St Gregory, 12 March, but other chronicles give 5 May, and R. R. Davies placed Grosmont in March and Pwll Melyn in May.[[cite:bt-pwll-usk,bt-pwll-wiki]]",
        "## The war goes on",
        "Pwll Melyn was a heavy blow, but the rising was far from over. That summer the French landed at Milford Haven, and Owain led a Welsh and French army deep into Worcestershire, further into England than any Welsh force for centuries. In 2005 Usk remembered the battle on its 600th anniversary, and in 2007 a plaque was put up near the spot.[[cite:bt-pwll-wiki]]",
    ],
    cy=[
        "Yng ngwanwyn 1405 arweiniodd mab hynaf Owain Glyndŵr ymosodiad beiddgar ar gastell Brynbuga, a gwnaeth ei wŷr safiad yn y bryniau a’r coed uwchben y dref. Syrthiodd brawd Owain yno, gydag abad a arhosodd i ymgeleddu’r rhai a oedd yn marw, a llawer o wŷr dewr Gwent a Morgannwg.[[cite:bt-pwll-wiki,bt-pwll-usk]]",
        "## Y rhyfel yn y de-ddwyrain",
        "Erbyn 1405 daliai Owain y rhan fwyaf o Gymru. Roedd wedi gwneud cytundeb â brenin Ffrainc, ac roedd byddin Ffrengig ar ei ffordd. Y mis Mawrth hwnnw trechwyd ei wŷr yn y Grysmwnt, ac yn y de-ddwyrain roedd ar y rhyfel angen buddugoliaeth newydd.[[cite:bt-pwll-wiki]]",
        "## Yr ymosodiad ar Frynbuga",
        "Casglodd Gruffudd ab Owain Glyndŵr, mab hynaf Owain, ganlyniad mawr ac ymosod ar gastell Brynbuga.[[cite:bt-pwll-usk]] Roedd yn gryfach nag a wyddai. Dywed Adda o Frynbuga, a aned yn y dref, ei fod wedi’i baratoi rywfaint i’w amddiffyn, a thu mewn roedd yr Arglwydd Grey o Codnor, Syr John Greyndour a llawer o filwyr y brenin. Roedd Dafydd Gam o Aberhonddu yno hefyd, ac efallai i’w wybodaeth am y wlad gyfrif am lawer.[[cite:bt-pwll-usk,bt-pwll-wiki]]",
        "## Y pwll melyn",
        "Daeth y garsiwn allan yn erbyn y Cymry, a lledodd yr ymladd tua’r gogledd o’r castell i’r tir sy’n codi ger Pwll Melyn. Roedd yr hanesydd J. E. Lloyd yn adnabod y lle: mae’n fan adnabyddus, meddai, ac ni chollwyd yr enw erioed. Pan lanhawyd y pwll ymhell wedyn, cafwyd llawer o sgerbydau ynddo.[[cite:bt-pwll-wiki]]",
        "## Drwy goed y mynaich",
        "Gyrrodd y Saeson y Cymry yn ôl drwy afon Wysg ac i fyny i’r bryniau, ac aeth yr ymladd ymlaen drwy Goed y Mynach, filltir a hanner i’r gogledd-orllewin o’r dref. Yno daliwyd Gruffudd.[[cite:bt-pwll-usk]]",
        "> A’u gwasgu’n ddi-baid, gan eu gyrru drwy goed y mynaich, lle daliwyd y Gruffudd hwnnw. | Adda o Frynbuga, Cronicl, ar sail cyfieithiad E. Maunde Thompson, 1904",
        "## Y rhai a syrthiodd",
        "Lladdwyd Tudur, brawd Owain, yn y maes; roedd mor debyg i Owain nes i’r Saeson gredu am ysbaid fod Owain ei hun wedi marw. Syrthiodd abad Llantarnam, John ap Hywel, cyfaill cadarn i’r gwrthryfel, wrth iddo ymgeleddu clwyfedigion a rhai’n marw o’r ddwy ochr.[[cite:bt-pwll-wiki]] Cred yr Athro Gruffydd Aled Williams i Hopcyn ap Tomas o Ynysforgan, yr ysgolhaig a oedd yn berchen ar Lyfr Coch Hergest, syrthio yma hefyd yn ymladd dros Owain.[[cite:pg-hopcyn-cy]]",
        "Mae Adda o Frynbuga yn ysgrifennu i dri chant o garcharorion gael eu dienyddio o flaen y castell. Aed â Gruffudd at y brenin a’i ddal yn gaeth, a bu farw yn Nhŵr Llundain.[[cite:bt-pwll-usk]]",
        "## Dau ddyddiad",
        "Mae Adda’n rhoi gŵyl Sant Grigor, 12 Mawrth, ond mae croniclau eraill yn rhoi 5 Mai, a gosododd R. R. Davies y Grysmwnt ym mis Mawrth a Phwll Melyn ym mis Mai.[[cite:bt-pwll-usk,bt-pwll-wiki]]",
        "## Y rhyfel yn mynd ymlaen",
        "Roedd Pwll Melyn yn ergyd drom, ond roedd y gwrthryfel ymhell o fod ar ben. Yr haf hwnnw glaniodd y Ffrancod yn Aberdaugleddau, ac arweiniodd Owain fyddin Gymreig a Ffrengig yn ddwfn i Swydd Gaerwrangon, ymhellach i Loegr nag unrhyw lu Cymreig ers canrifoedd. Yn 2005 cofiodd Brynbuga’r frwydr ar ei chwe chanmlwyddiant, ac yn 2007 gosodwyd plac ger y fan.[[cite:bt-pwll-wiki]]",
    ],
)

CITES = {
    # Crug Mawr
    "bt-brut-1136": _book(("Brut y Tywysogion", "Brut y Tywysogion"), "Brut y Tywysogion, or The Chronicle of the Princes, year 1135 (= 1136), pp. 158–161",
                          "ed. and trans. John Williams ab Ithel, Rolls Series, 1860", "gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, 1860",
                          "Owain and Cadwaladr, sons of Gruffudd ap Cynan, praised as ‘the ornament of all the Britons, their safety, their liberty, and their strength … two dauntless ones; two brave lions’; their first campaign burned the castles of northern Ceredigion; at the close of the year they came again with ‘about six thousand fine infantry, and two thousand one hundred cavalry in armour’, joined by Gruffudd ap Rhys; against them came Stephen the constable, Robert son of Martin, the sons of Gerald the steward, ‘all the Flemings, and all the marchers, and all the French’; ‘after joining battle, with cruel fighting on every side, the Flemings and the Normans took to flight’; about three thousand lost; ‘Owain and Cadwalader returned, happy and rejoicing … having obtained the victory honourably, with an immense number of prisoners, and spoils, and costly garments and arms.’",
                          "Molir Owain a Chadwaladr, meibion Gruffudd ap Cynan, fel ‘tegwch yr holl Frytaniaid a’u diogelwch a’u rhyddid a’u cadernid … dau ddiofn, dau lew dewrion’; llosgodd eu hymgyrch gyntaf gestyll gogledd Ceredigion; ar ddiwedd y flwyddyn daethant eto gyda thua chwe mil o wŷr traed a dwy fil a chant o farchogion arfog, gyda Gruffudd ap Rhys; yn eu herbyn daeth Ystyfan y cwnstabl, Robert fab Martin, meibion Gerallt ystiward a’r holl Fflemiaid, gwŷr y Mers a’r Ffrancod; wedi ymladd yn greulon o bob tu ffodd y Fflemiaid a’r Normaniaid; collwyd tua thair mil; dychwelodd Owain a Chadwaladr yn hyfryd lawen gyda’r fuddugoliaeth, carcharorion, anrhaith, gwisgoedd ac arfau.",
                          BRUT_URL),
    "bt-gerald-crug": _book(("Gerald of Wales, 1191", "Gerallt Gymro, 1191"), "The Itinerary through Wales, book II, chapter III",
                            "Gerald of Wales, trans. Sir Richard Colt Hoare (Everyman, 1908), p. 109", "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Everyman, 1908), t. 109",
                            "‘Leaving Cruc Mawr, i.e. the great hill, near Aberteivi, on our left hand. On this spot Gruffydd, son of Rhys ap Tewdwr, soon after the death of king Henry I., by a furious onset gained a signal victory against the English army.’",
                            "‘Gan adael Crug Mawr, sef y bryn mawr, ger Aberteifi, ar ein llaw chwith. Yn y fan hon enillodd Gruffudd fab Rhys ap Tewdwr, yn fuan wedi marw’r brenin Harri I, drwy ruthr ffyrnig, fuddugoliaeth nodedig yn erbyn y fyddin Seisnig.’",
                            GERALD_URL),
    "bt-gerald-lance": _book(("Gerald of Wales, 1191", "Gerallt Gymro, 1191"), "The Itinerary through Wales, book II, chapter V",
                             "Gerald of Wales, trans. Sir Richard Colt Hoare (Everyman, 1908), p. 114", "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Everyman, 1908), t. 114",
                             "‘The lances of this country are very long; for as South Wales excels in the use of the bow, so North Wales is distinguished for its skill in the lance; insomuch that an iron coat of mail will not resist the stroke of a lance thrown at a small distance.’ The Description of Wales says the same: the men of North Wales ‘excel in the use of long lances, as those of Monmouthshire are distinguished for their management of the bow’.",
                             "‘Mae gwaywffyn y wlad hon yn hir iawn; oherwydd fel y mae De Cymru’n rhagori yn y defnydd o’r bwa, felly mae Gogledd Cymru’n nodedig am ei fedr gyda’r waywffon; cymaint felly fel na wrthsaif llurig haearn ergyd gwaywffon a deflir o bellter bach.’ Mae’r Disgrifiad o Gymru yn dweud yr un peth.",
                             GERALD_URL),
    "bt-gerald-bow": _book(("Gerald of Wales, 1191", "Gerallt Gymro, 1191"), "The Itinerary through Wales, book I, chapter IV",
                           "Gerald of Wales, trans. Sir Richard Colt Hoare (Everyman, 1908), pp. 49–50", "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Everyman, 1908), tt. 49–50",
                           "The people of Gwent ‘are more accustomed to war, more famous for valour, and more expert in archery, than those of any other part of Wales’; at Abergavenny the Welsh ‘penetrated with their arrows the oaken portal of the tower, which was four fingers thick’; William de Braose told of a soldier whose thigh, armour, saddle and horse were pierced by one arrow; the longbows are ‘not made of horn, ivory, or yew, but of wild elm; unpolished, rude, and uncouth, but stout; not calculated to shoot an arrow to a great distance, but to inflict very severe wounds in close fight’.",
                           "Mae pobl Gwent ‘yn fwy cyfarwydd â rhyfel, yn enwocach am eu gwroldeb, ac yn fwy medrus mewn saethyddiaeth, na rhai unrhyw ran arall o Gymru’; yn y Fenni gyrrodd y Cymry eu saethau drwy ddrws derw’r tŵr, bedwar bys o drwch; adroddodd William de Breos am filwr y tyllwyd ei glun, ei arfwisg, ei gyfrwy a’i geffyl gan un saeth; o lwyfen wyllt y gwneir y bwâu hir, yn arw ond yn gadarn, nid i saethu ymhell ond i roi clwyfau difrifol iawn mewn ymladd agos.",
                           GERALD_URL),
    "bt-lloyd-crug": _book(("Lloyd, History of Wales", "Lloyd, History of Wales"), "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 472–473",
                           "J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911",
                           "The Welsh host of Michaelmas 1136 had ‘foot soldiers innumerable, but also many hundreds of well-armed horsemen, for the Welsh had now learnt the arts of knighthood … and could put heavy cavalry in the field as well as the old national infantry’; the battle was at Crug Mawr, ‘two miles out of the town’, the knoll ‘now commonly called Banc y Warren’, one of the wonders named in the Historia Brittonum; ‘It was a signal victory for the Welsh.’",
                           "Roedd gan lu Cymreig Gŵyl Fihangel 1136 wŷr traed dirifedi a channoedd o wŷr meirch arfog, oherwydd roedd y Cymry wedi dysgu crefft y marchog ac yn gallu rhoi marchoglu trwm yn y maes yn ogystal â hen wŷr traed y genedl; ymladdwyd yng Nghrug Mawr, ddwy filltir o’r dref, y bryncyn a elwir yn gyffredin Banc y Warren, un o ryfeddodau’r Historia Brittonum; roedd yn fuddugoliaeth nodedig i’r Cymry.",
                           LLOYD2_URL),
    "bt-crug-wiki": _wiki("Battle of Crug Mawr",
                          "Fought in September or October 1136 near Penparc, probably on Banc-y-Warren; the war of 1136: Llwchwr on 1 January (about 500 killed), the ambush of Richard fitz Gilbert de Clare in April; the hill was called Crug Mawr by the ninth century; the Normans fled to the Teifi, the bridge broke, and John of Worcester wrote that the river ‘was so choked with the carcasses of men and horses that folks passed over dry footed’; Cardigan was taken and burned but the castle held; ‘some modern writers have speculated that the victory was won by longbows’, Gerald noted that the longbowmen of Gwent used powerful longbows, no contemporary source on the battle mentions bows, and in 2018 Adam Price argued that the Norman threat led the Welsh to a new solution; Ceredigion was annexed by Gwynedd and Owain became king the next year.",
                          "Ymladdwyd ym mis Medi neu Hydref 1136 ger Penparc, ar Fanc-y-Warren mae’n debyg; rhyfel 1136: Llwchwr ar 1 Ionawr, lladd Richard fitz Gilbert de Clare ym mis Ebrill; galwyd y bryn yn Grug Mawr erbyn y nawfed ganrif; ffodd y Normaniaid i Deifi, torrodd y bont, ac ysgrifennodd John o Gaerwrangon fod yr afon mor llawn o gyrff dynion a meirch nes i bobl groesi’n sych eu traed; llosgwyd Aberteifi ond daliodd y castell; mae rhai awduron diweddar o’r farn mai bwâu hir a enillodd, nododd Gerallt fod saethwyr bwa hir Gwent yn defnyddio bwâu hir cryf, nid oes ffynhonnell gyfoes yn sôn am fwâu, ac yn 2018 dadleuodd Adam Price i fygythiad y Normaniaid arwain y Cymry at ateb newydd; cyfeddiannodd Gwynedd Geredigion a daeth Owain yn frenin y flwyddyn wedyn.",
                          "Battle_of_Crug_Mawr"),
    # Mynydd Carn
    "bt-carn-life": _book(("Life of Gruffudd ap Cynan", "Hanes Gruffudd ap Cynan"), "The History of Gruffydd ap Cynan, section 6, pp. 125–131",
                          "ed. and trans. Arthur Jones, Manchester University Press, 1910", "gol. a chyf. Arthur Jones, Gwasg Prifysgol Manceinion, 1910",
                          "Gruffudd sailed from Waterford with ‘a kingly fleet … full of Danes, Irishmen, and Britons’ to Porthclais; Rhys came with the bishop and clergy: ‘Welcome Gruffydd, King of the Kings of Wales. To you I fly’; his enemies were Caradog ap Gruffudd of Gwent and Glamorgan ‘and many Norman arbalisters’, Meilir ap Rhiwallon and the men of Powys, King Trahaearn and the men of Arwystli; Rhys promised half his kingdom; they swore on the relics in the church of St Davids; 160 men of Gwynedd under Cynddelw son of Conus of Anglesey; at eventide Rhys wished to delay; Gruffudd: ‘I am for battle and shall charge upon them’; ‘the men of Denmark and their two-edged axes, and the spear-armed Irishmen with their sharp iron pila, and the men of Gwynedd armed with sword and targe’; Gruffudd ‘like a hero and a lion … with his gleaming sword’; ‘a contest whose memory was mighty to posterity’; Trahaearn fell with twenty-five of his household; the pursuit ‘throughout that night by the moon and throughout the following day’; the hill is called ‘Mynydd Carn … The Mountain of the Cairn, for a huge cairn of stones is there under which was buried a hero in olden times’.",
                          "Hwyliodd Gruffudd o Waterford gyda llynges frenhinol o Ddaniaid, Gwyddelod a Brythoniaid i Borth Clais; daeth Rhys gyda’r esgob a’r clerigwyr: ‘Hanbych well, Gruffudd, brenin brenhinoedd Cymru’; ei elynion oedd Caradog ap Gruffudd o Went gyda bwasaethwyr Normanaidd, Meilyr ap Rhiwallon a gwŷr Powys, a’r brenin Trahaearn a gwŷr Arwystli; addawodd Rhys hanner ei deyrnas; tyngasant ar y creiriau; 160 o wŷr Gwynedd dan Gynddelw fab Conus o Fôn; gyda’r hwyr roedd Rhys am oedi, ond ymosododd Gruffudd; Daniaid â bwyeill daufiniog, Gwyddyl â gwaywffyn, gwŷr Gwynedd â chleddyf a tharian; syrthiodd Trahaearn gyda phump ar hugain o’i osgordd; ymlid drwy’r nos wrth y lleuad a thrwy’r dydd wedyn; gelwir y mynydd yn Fynydd Carn, oherwydd y garnedd fawr lle claddwyd rhyswr gynt.",
                          GRUFFUDD_URL),
    "bt-carn-brut": _book(("Brut y Tywysogion", "Brut y Tywysogion"), "Brut y Tywysogion, or The Chronicle of the Princes, year 1079 (= 1081)",
                          "ed. and trans. John Williams ab Ithel, Rolls Series, 1860", "gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, 1860",
                          "‘The battle on Carn mountain took place, when were slain Trahaiarn, son of Caradog, the son of Gruffudd, grandson of Iago, and with him the Scots, his auxiliaries’; one manuscript adds ‘the sons of Rhiwallon, Caradog and Gruffudd and Meilir, by Rhys, son of Tewdwr’.",
                          "‘Y bu frwydr ym Mynydd Carn, ac yna y llas Trahaearn fab Caradog’ a’i gynorthwywyr; mae un llawysgrif yn ychwanegu meibion Rhiwallon, gan Rys fab Tewdwr.",
                          BRUT_URL),
    "bt-carn-lloyd": _book(("Lloyd, History of Wales", "Lloyd, History of Wales"), "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 383–385",
                           "J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911",
                           "‘The memorable battle of Mynydd Carn, in which all the leading figures of the period took part, and which left its impress permanently on the history of Gwynedd and of Deheubarth’; Gruffudd joined Rhys at Porth Clais near St Davids; Danes with two-edged axes, Irish footmen with darts; the host ‘marched out from St. David’s with the solemn blessing of Bishop Sulien and his clergy’; Mynydd Carn ‘has not been identified, though it cannot have been far from the borders of Dyfed’; Meilyr Brydydd’s poem on the battle ‘is the earliest piece of Welsh verse of which the date can be fixed by means of its historical allusions’.",
                           "‘Brwydr gofiadwy Mynydd Carn’, a adawodd ei hôl yn barhaol ar hanes Gwynedd a Deheubarth; ymunodd Gruffudd â Rhys ym Mhorth Clais; aeth y llu allan o Dyddewi gyda bendith yr Esgob Sulien; ni chafodd Mynydd Carn ei leoli, ond ni allai fod ymhell o ffiniau Dyfed; cerdd Meilyr Brydydd ar y frwydr yw’r darn cynharaf o farddoniaeth Gymraeg y gellir pennu ei ddyddiad drwy ei gyfeiriadau hanesyddol.",
                           LLOYD2_URL),
    "bt-carn-wiki": _wiki("Battle of Mynydd Carn",
                          "Fought in 1081 for Gwynedd and Deheubarth, about a day’s march north of St David’s; Trahaearn, Caradog ap Gruffydd and Meilir ap Rhiwallon were killed; Gruffudd ap Cynan, later captured and imprisoned by the Normans for some years, escaped and reigned until 1137; Rhys ap Tewdwr regained Deheubarth and reigned until 1093.",
                          "Ymladdwyd yn 1081 am Wynedd a Deheubarth, tua diwrnod o daith i’r gogledd o Dyddewi; lladdwyd Trahaearn, Caradog ap Gruffudd a Meilyr ap Rhiwallon; dihangodd Gruffudd ap Cynan o garchar y Normaniaid a theyrnasu hyd 1137; adferodd Rhys ap Tewdwr Ddeheubarth a theyrnasu hyd 1093.",
                          "Battle_of_Mynydd_Carn"),
    # Crogen
    "bt-crogen-brut": _book(("Brut y Tywysogion", "Brut y Tywysogion"), "Brut y Tywysogion, or The Chronicle of the Princes, year 1164 (= 1165), pp. 200–203",
                            "ed. and trans. John Williams ab Ithel, Rolls Series, 1860", "gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, 1860",
                            "Henry ‘collected a vast army of the choice warriors of England, Normandy, Flanders, Anjou, Gascony, and all Scotland, and came to Oswestry, purposing to transport and destroy the whole of the Britons’; against him came Owain Gwynedd and Cadwaladr ‘and the whole force of Gwynedd’, the lord Rhys ‘accompanied by the whole of South Wales’, Owain Cyfeiliog and Iorwerth the Red with ‘the whole of Powys’, and the two sons of Madog ab Idnerth; ‘together, united and undaunted, they came into Edeyrnion, and encamped at Corwen’; the king, ‘extremely enraged’, moved into the woods of the Vale of Ceiriog and had them cut down; ‘there a few chosen Welshmen came bravely to oppose him, who knew not what it was to be restrained in the absence of the princes; and many of the mightiest fell on each side’; on the Berwyn ‘he was overtaken by a dreadful tempest of the sky, and extraordinary torrents of rain’; he blinded the hostages, among them two sons of Owain; waited at Chester for ships from Dublin and sent them home; the same year the lord Rhys took Aberteifi and Cilgerran.",
                            "Casglodd Harri ddirfawr lu o etholedigion ymladdwyr Lloegr, Normandi, Fflandrys, Anjou, Gwasgwyn a Phrydyn a dod i Groesoswallt i ddifa’r Brytaniaid oll; yn ei erbyn daeth Owain Gwynedd a Chadwaladr a holl lu Gwynedd, yr Arglwydd Rhys a holl Ddeheubarth, Owain Cyfeiliog ac Iorwerth Goch a holl Bowys, a meibion Madog ab Idnerth; yn unfryd ac yn ddiofn gwersyllasant yng Nghorwen; torrodd y brenin goed Dyffryn Ceiriog; ychydig o Gymry etholedig a’i gwrthwynebodd yn ddewr, a syrthiodd llawer o’r cedyrn o bob tu; ar y Berwyn daeth tymestl ofnadwy a llifeiriant glaw; dallodd y gwystlon, gan gynnwys dau fab Owain; arhosodd yng Nghaer am longau o Ddulyn; yr un flwyddyn cipiodd yr Arglwydd Rhys Aberteifi a Chilgerran.",
                            BRUT_URL),
    "bt-crogen-wiki": _wiki("Battle of Crogen",
                            "Henry II’s campaign of summer 1165 against the princes led by Owain Gwynedd; the Brut tells of a few picked Welshmen who fought the king’s army in the Ceiriog valley; the dead were said to have been buried in the ditch of Offa’s Dyke at Adwy’r Beddau, where an account of 1697 says graves were still visible; the name ‘Battle of Crogen’ first appears in Thomas Pennant in 1778; Gerald of Wales told the same story of the storm and added that Henry did not listen to his local advisors; Henry abandoned the campaign, a considerable humiliation; Rhys was within a few years confirmed in the lands he had taken; a plaque stands at Castle Mill Bridge, Bronygarth.",
                            "Ymgyrch Harri II yn haf 1165 yn erbyn y tywysogion dan Owain Gwynedd; mae’r Brut yn sôn am ychydig Gymry dethol a ymladdodd fyddin y brenin yn Nyffryn Ceiriog; dywedir i’r meirw gael eu claddu yn ffos Clawdd Offa yn Adwy’r Beddau, lle’r oedd y beddau i’w gweld o hyd yn ôl hanes o 1697; mae’r enw ‘Brwydr Crogen’ yn ymddangos gyntaf gan Thomas Pennant yn 1778; adroddodd Gerallt Gymro hanes y storm ac ychwanegu na wrandawodd Harri ar ei gynghorwyr lleol; rhoes Harri’r gorau i’r ymgyrch; cadarnhawyd Rhys yn y tiroedd a enillodd; mae plac wrth Bont Castle Mill, Bronygarth.",
                            "Battle_of_Crogen"),
    # Irfon Bridge
    "bt-orewin-wiki": _wiki("Battle of Orewin Bridge",
                            "Also known as the battle of Irfon Bridge or the battle of Builth, fought on 11 December 1282 near Builth Wells; Walter of Guisborough’s account: Llywelyn left his main army in the mountains and sent a small force to guard the bridge of Orewin; the English under John Giffard and Roger Mortimer the younger were told of a ford upstream; Llywelyn was struck down by Stephen de Frankton; the Hagnaby Chronicle tells of a lengthy battle; the Brut tells of Llywelyn coming with only a few men; J. Beverley Smith: ‘We cannot decide between them … probably somewhere near Llanganten, above the Irfon in Buellt, on the feast of St Damasus in the heart of winter Llywelyn ap Gruffudd died by the hand of a soldier serving the king of England’; Roger Lestrange wrote to Edward of the death of Llywelyn and ‘the flower of his men’.",
                            "Fe’i gelwir hefyd yn frwydr Pont Irfon neu frwydr Buallt, ar 11 Rhagfyr 1282 ger Llanfair-ym-Muallt; hanes Walter o Guisborough: gadawodd Llywelyn ei brif fyddin yn y mynyddoedd ac anfon mintai i warchod y bont; dywedwyd wrth y Saeson dan John Giffard a Roger Mortimer am ryd i fyny’r afon; trawyd Llywelyn gan Stephen de Frankton; mae Cronicl Hagnaby yn sôn am frwydr hir; mae’r Brut yn sôn am Lywelyn yn dod gydag ychydig wŷr; J. Beverley Smith: ni allwn ddewis rhyngddynt; ysgrifennodd Roger Lestrange at Edward am farw Llywelyn a blodau ei wŷr.",
                            "Battle_of_Orewin_Bridge"),
    "bt-irfon-lloyd": _book(("Lloyd, History of Wales", "Lloyd, History of Wales"), "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 762–764",
                            "J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911",
                            "On 16 June a force under the Earl of Gloucester was defeated near Llandeilo Fawr; on 6 November the troops crossing the Menai were overwhelmed; Llywelyn went south to ‘create a diversion which would relieve the pressure upon Gwynedd’; Builth castle, ‘standing on the south side of the Irfon where it falls into the Wye, had lately been rebuilt at considerable cost’, defended by John Giffard and Shropshire levies; Llywelyn was ‘hastening … to rejoin the troops who were holding the north bank of the Irfon against a determined English attack’ when Stephen Frankton ‘struck him down with his lance’ not knowing who he was; the head was sent to Edward and to London, the body buried at Cwm Hir; the lament of Gruffudd ab yr Ynad Coch, ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’; ‘It was for a far distant generation to see that the last Prince had not lived in vain, but by his life-work had helped to build solidly the enduring fabric of Welsh nationality.’",
                            "Ar 16 Mehefin trechwyd llu Iarll Caerloyw ger Llandeilo Fawr; ar 6 Tachwedd gorchfygwyd y milwyr a groesai’r Fenai; aeth Llywelyn tua’r de i leddfu’r pwysau ar Wynedd; safai castell Buallt ar ochr ddeheuol Irfon lle mae’n llifo i Wy, wedi’i ailadeiladu ar gost fawr, a’i amddiffyn gan John Giffard a gwŷr Swydd Amwythig; roedd Llywelyn yn brysio i ailymuno â’r milwyr a ddaliai lan ogleddol Irfon yn erbyn ymosodiad Seisnig penderfynol pan drawyd ef gan Stephen Frankton; anfonwyd y pen at Edward ac i Lundain, claddwyd y corff yng Nghwm-hir; marwnad Gruffudd ab yr Ynad Coch; cenhedlaeth bell a fyddai’n gweld nad yn ofer y bu fyw’r Tywysog olaf.",
                            LLOYD2_URL),
    # Bryn Glas
    "bt-brynglas-wiki": _wiki("Battle of Bryn Glas",
                              "Fought on 22 June 1402 near Knighton and Presteigne; Glyndŵr’s earlier successes (Conwy, Hyddgen, the capture of Grey of Ruthin); the force was the Herefordshire levy under Sir Edmund Mortimer; the Wigmore Chronicle: ‘upon the hill called Bryn Glas in Maelienydd near Knighton’; Glyndŵr placed longbowmen on the slope and hid the rest of his army in a valley; Welsh longbowmen in Mortimer’s army changed sides; dead included Sir Walter Devereux, Kinard de la Bere and Sir Robert Whitney; ‘one of the greatest Welsh victories against an English army in the open field’; news brought undecided Welshmen to Glyndŵr; Mortimer married Catrin; Shakespeare, Henry IV Part 1; St Mary’s church at Pilleth predates the battle, with a spring-fed well, and a stand of Wellingtonia marks where the dead are said to be buried; the RCAHMW could not fix the exact site but places it near Bryn Glas and two neighbouring hills.",
                              "Ymladdwyd ar 22 Mehefin 1402 ger Trefyclo a Llanandras; llwyddiannau cynharach Glyndŵr; gwŷr Swydd Henffordd dan Syr Edmund Mortimer; Cronicl Wigmore: ‘ar y bryn a elwir Bryn Glas ym Maelienydd ger Trefyclo’; gosododd Glyndŵr saethwyr bwa hir ar y llethr a chuddio gweddill ei fyddin mewn cwm; newidiodd saethwyr bwa hir Cymreig ym myddin Mortimer ochr; ymhlith y meirw roedd Walter Devereux, Kinard de la Bere a Robert Whitney; un o’r buddugoliaethau Cymreig mwyaf yn erbyn byddin Seisnig yn y maes agored; priododd Mortimer Gatrin; Shakespeare; mae eglwys y Santes Fair ym Mhyllalai yn hŷn na’r frwydr, gyda ffynnon, a choed Wellingtonia yn nodi’r beddau; ni allai’r Comisiwn Brenhinol bennu’r union safle.",
                              "Battle_of_Bryn_Glas"),
    "bt-brynglas-usk": _book(("Adam of Usk", "Adda o Frynbuga"), "Chronicon Adae de Usk, A.D. 1377–1421, pp. 246–247",
                             "ed. and trans. E. Maunde Thompson, Henry Frowde, 1904", "gol. a chyf. E. Maunde Thompson, Henry Frowde, 1904",
                             "‘On the day of Saint Alban (22nd June), near to Knighton in Wales, was a hard battle fought between the English under sir Edmund Mortimer and the Welsh under Owen Glendower, with woeful slaughter even to eight thousand souls, the victory being with Owen’; Mortimer, ‘whose father, the lord of Usk, gave me an exhibition at the schools’, was taken, could not pay ransom, wedded Owen’s daughter, and died at Harlech, ‘his wonderful deeds being to this day told at the feast in song’.",
                             "Ar ddydd Sant Alban, ger Trefyclo, ymladdwyd brwydr galed rhwng y Saeson dan Syr Edmund Mortimer a’r Cymry dan Owain, gyda lladdfa hyd at wyth mil, a’r fuddugoliaeth gydag Owain; daliwyd Mortimer, y rhoes ei dad gymorth i Adda yn yr ysgolion; priododd ferch Owain a bu farw yn Harlech, a’i weithredoedd rhyfeddol yn dal i gael eu canu yn y wledd.",
                             USK_URL),
    "bt-brynglas-mortimer": _wiki("Edmund Mortimer (1376–1409)",
                                  "Sir Edmund Mortimer, uncle of the Earl of March, led the Herefordshire levies at Bryn Glas, where he was captured; Henry IV refused to ransom him; he joined Owain Glyndŵr and married his daughter Catrin, and died at the siege of Harlech in 1409.",
                                  "Arweiniodd Syr Edmund Mortimer, ewythr Iarll y Mers, wŷr Swydd Henffordd ym Mryn Glas, lle daliwyd ef; gwrthododd Harri IV dalu ei bridwerth; ymunodd ag Owain Glyndŵr a phriodi ei ferch Catrin, a bu farw yng ngwarchae Harlech yn 1409.",
                                  "Edmund_Mortimer_(1376–1409)"),
    # Pwll Melyn
    "bt-pwll-wiki": _wiki("Battle of Pwll Melyn",
                          "Also called the battle of Usk; the date is given as 5 May 1405, and R. R. Davies places Grosmont in March and Pwll Melyn in May; J. E. Lloyd (1933): Pwll Melyn is the pond north-east of Usk Castle, numerous skeletons were found in it when it was cleaned out, and ‘it is a well-known spot and the name has never been lost’; Gruffudd ab Owain Glyndŵr attacked Usk Castle; Dafydd Gam may have played a significant part; Owain’s brother Tudur was slain, his likeness briefly convincing the English that Owain had fallen; John ap Hywel, abbot of Llantarnam, was killed while ministering to the wounded of both sides; a son-et-lumière marked the 600th anniversary in 2005 and a plaque was placed near the spot in 2007; months later Owain faced Henry IV at Woodbury Hill.",
                          "Fe’i gelwir hefyd yn frwydr Brynbuga; rhoddir 5 Mai 1405, a gosododd R. R. Davies y Grysmwnt ym mis Mawrth a Phwll Melyn ym mis Mai; J. E. Lloyd (1933): Pwll Melyn yw’r pwll i’r gogledd-ddwyrain o Gastell Brynbuga, cafwyd llawer o sgerbydau ynddo pan lanhawyd ef, ac mae’n fan adnabyddus na chollwyd ei enw erioed; ymosododd Gruffudd ab Owain Glyndŵr ar y castell; efallai i Ddafydd Gam chwarae rhan bwysig; lladdwyd Tudur, brawd Owain; lladdwyd John ap Hywel, abad Llantarnam, wrth ymgeleddu clwyfedigion y ddwy ochr; cofiwyd y chwe chanmlwyddiant yn 2005 a gosodwyd plac yn 2007.",
                          "Battle_of_Pwll_Melyn"),
    "bt-pwll-usk": _book(("Adam of Usk", "Adda o Frynbuga"), "Chronicon Adae de Usk, A.D. 1377–1421, p. 282",
                         "ed. and trans. E. Maunde Thompson, Henry Frowde, 1904", "gol. a chyf. E. Maunde Thompson, Henry Frowde, 1904",
                         "On the feast of St Gregory, ‘Griffith, eldest son of Owen, with a great following made assault … on the castle of Usk, which had been put into some condition for defence, and wherein at that time were the lord Grey, of Codnor, sir John Greyndour, and many other soldiers of the king’; pursuing his men ‘even to the hill-country of Higher Gwent, through the river Usk’, they slew many, ‘above all the abbot of Llanthony, and they crushed them without ceasing, driving them through the monks’ wood, where the said Griffith was taken’; three hundred captives were beheaded in front of the castle; Griffith was held captive and died in the Tower of London. Thompson’s note: Monkswood lies about a mile and a half north-west of Usk, and the Annales Henrici quarti give 5 May.",
                         "Ar ŵyl Sant Grigor ymosododd Gruffudd, mab hynaf Owain, gyda chanlyniad mawr ar gastell Brynbuga, a oedd wedi’i baratoi i’w amddiffyn ac yr oedd yr Arglwydd Grey o Codnor a Syr John Greyndour ynddo; erlidiwyd ei wŷr hyd fryniau Gwent Uwch Coed drwy afon Wysg, a lladdwyd llawer, gan gynnwys yr abad, gan eu gyrru drwy goed y mynaich lle daliwyd Gruffudd; dienyddiwyd tri chant o garcharorion o flaen y castell; bu farw Gruffudd yn Nhŵr Llundain. Nodyn Thompson: mae Coed y Mynach filltir a hanner i’r gogledd-orllewin o Frynbuga.",
                         USK_URL),
}
