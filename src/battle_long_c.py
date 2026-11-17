"""Battle write-ups, batch 3 (17 November 2026): Cefn Digoll, Painscastle, Maes Moydog and Agincourt, famous battles
that had no full page anywhere on the site. See src/battle_long.py for the format.

Painscastle quotes Brut y Tywysogion in John Williams ab Ithel's translation (1860) and J. E. Lloyd (1911); Maes Moydog
quotes Nicholas Trevet as given in Wikipedia; Agincourt quotes Shakespeare's Henry V. Bede's hostile lines on Cadwallon
are left out (EDITORIAL.md: positive passages only).
"""
from battle_long_a import BRUT, WARNER, COFLEIN_BATTLES, BRUT_URL, LLOYD2_URL, _book
from refs2 import LLOYD

C = "https://creativecommons.org/licenses/"
SA4 = ("CC BY-SA 4.0", C + "by-sa/4.0")
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


def _wiki(t, note_en, note_cy, slug):
    return dict(short=("Wikipedia", "Wikipedia"), t=t, by=("Wikipedia", "Wikipedia"), note=(note_en, note_cy),
                url="https://en.wikipedia.org/wiki/" + slug, lang="en")


LONG = {}

# ---------------------------------------------------------------- Cefn Digoll, 630
LONG["cefndigoll"] = dict(
    top="king",
    figs={"king": fig("History of the Kings (f.99.v) Cadwallon fab Cadfan.jpg", "Unknown artist", CC0,
                      "King Cadwallon ap Cadfan, drawn in a Welsh manuscript of the History of the Kings.",
                      "Y Brenin Cadwallon ap Cadfan, wedi’i dynnu mewn llawysgrif Gymraeg o Hanes y Brenhinoedd.", 725, 950)},
    people=["cadwallon", "cadfan"],
    en=[
        "In 630, on the Long Mountain above Welshpool, Cadwallon ap Cadfan, king of Gwynedd, back from exile, met the army of Edwin of Northumbria, the man who had driven him out. The battle of Cefn Digoll ended Northumbria’s rule over Gwynedd and opened the way to the greatest campaign of any British king after the coming of the English.[[cite:bt3-digoll-wiki]]",
        "## The overlord from the north",
        "Edwin of Northumbria was the most powerful king in Britain. He conquered the British kingdom of Elmet, in what is now west Yorkshire, and drove out its king, Ceredig. From there his power reached the Irish Sea, and he took the ‘Mevanian Islands’, Man and Môn.[[cite:bt3-cadwallon-wiki]]",
        "## Besieged on Ynys Lannog",
        "The Welsh Annals say that Cadwallon was besieged on the island of Glannauc, Ynys Lannog or Puffin Island off the eastern tip of Môn, in 629. After it he went into exile in Ireland, gathering his strength there before he came back.[[cite:bt3-cadwallon-wiki]] Geoffrey of Monmouth later told how Edwin kept a seer to warn him whenever Cadwallon tried to land in Britain.[[cite:bt3-cadwallon-wiki]]",
        "Geoffrey tells a fuller story of the return: that from Ireland Cadwallon sailed to Guernsey, then landed in the south-west, drove off the Mercians who were besieging Exeter, and made Penda of Mercia his ally, marrying Penda’s half-sister. The genealogies of the kings of Gwynedd make Cadwallon the son of Cadfan ap Iago, of the line of Maelgwn Gwynedd and Cunedda.[[cite:bt3-cadwallon-wiki]]",
        "## The battle on the mountain",
        "Cefn Digoll is the Long Mountain, the long ridge on the border of Powys and Shropshire that rises above the Severn at Welshpool. Here Cadwallon, with Penda of Mercia beside him, fought Edwin’s army and won. The Welsh poems and the Welsh Triads remember Cadwallon as a hero against Edwin, and they name the battle at Digoll.[[cite:bt3-digoll-wiki,bt3-cadwallon-wiki]] It is the first victory of a king of Gwynedd that later Welsh poets could point to on the map of Wales.",
        "## Into the north",
        "Three years later Cadwallon and Penda carried the war into Edwin’s own land. At Meigen, Hatfield Chase near Doncaster, on 12 October 633, Edwin and his son Osfrith were killed. The Anglo-Saxon Chronicle says that ‘Cadwallon and Penda went and did for the whole land of Northumbria’. When Osric, the new king of Deira, besieged Cadwallon in a strong town, Bede says, he ‘sallied out on a sudden with all his forces, by surprise, and destroyed him and all his army’.[[cite:bt3-cadwallon-wiki]]",
        "For a year Cadwallon ruled the provinces of the Northumbrians, one of the last Britons to hold so much of the east of the island before the house of Tudor. He fell in 634 near Hexham, by the Roman Wall, fighting Oswald of Bernicia. Even Bede admits that he came to that last battle with ‘most numerous forces, which he boasted nothing could withstand’.[[cite:bt3-cadwallon-wiki]]",
        "## Remembered",
        "Bede, a Northumbrian, wrote of him with hatred. In Wales he was remembered as a national hero. Uniquely among the Welsh kings of the seventh century, three poems are linked with him, which may come from his own lifetime, and some englynion in a later manuscript are headed ‘Cadwallon ap Cadfan sang them’.[[cite:bt3-cadwallon-wiki]] The historian John Koch has pointed out that a king of Wessex a generation later, Cædwalla, bore a name taken from Cadwallon’s own, so his name was honoured even among some of the English.[[cite:bt3-cadwallon-wiki]]",
    ],
    cy=[
        "Yn 630, ar Gefn Digoll uwchben y Trallwng, cyfarfu Cadwallon ap Cadfan, brenin Gwynedd, yn ôl o alltudiaeth, â byddin Edwin o Northumbria, y gŵr a’i gyrrodd allan. Rhoddodd brwydr Cefn Digoll ben ar reolaeth Northumbria dros Wynedd ac agor y ffordd i ymgyrch fwyaf unrhyw frenin Brythonig wedi dyfodiad y Saeson.[[cite:bt3-digoll-wiki]]",
        "## Y gor-arglwydd o’r gogledd",
        "Edwin o Northumbria oedd y brenin grymusaf ym Mhrydain. Gorchfygodd deyrnas Frythonig Elfed, yn yr hyn sydd heddiw’n orllewin Swydd Efrog, a gyrru ei brenin, Ceredig, allan. Oddi yno cyrhaeddodd ei rym Fôr Iwerddon, a chymerodd ‘Ynysoedd Mevania’, Manaw a Môn.[[cite:bt3-cadwallon-wiki]]",
        "## Dan warchae ar Ynys Lannog",
        "Dywed Annales Cambriae i Gadwallon gael ei warchae ar ynys Glannauc, Ynys Lannog neu Ynys Seiriol oddi ar benrhyn dwyreiniol Môn, yn 629. Wedi hynny aeth i alltudiaeth yn Iwerddon, gan gasglu ei nerth yno cyn dod yn ôl.[[cite:bt3-cadwallon-wiki]] Adroddodd Sieffre o Fynwy yn ddiweddarach sut y cadwai Edwin ddewin i’w rybuddio pryd bynnag y ceisiai Cadwallon lanio ym Mhrydain.[[cite:bt3-cadwallon-wiki]]",
        "Mae Sieffre’n adrodd stori lawnach am y dychwelyd: i Gadwallon hwylio o Iwerddon i Ynys y Garn, yna glanio yn y de-orllewin, gyrru ymaith y Mersiaid a warchaeai ar Gaerwysg, a gwneud Penda o Fersia yn gynghreiriad iddo, gan briodi hanner chwaer Penda. Mae achau brenhinoedd Gwynedd yn gwneud Cadwallon yn fab i Gadfan ap Iago, o linach Maelgwn Gwynedd a Chunedda.[[cite:bt3-cadwallon-wiki]]",
        "## Y frwydr ar y mynydd",
        "Cefn Digoll yw’r Long Mountain, y gefnen hir ar y ffin rhwng Powys a Swydd Amwythig sy’n codi uwchben Hafren yn y Trallwng. Yma ymladdodd Cadwallon, a Phenda o Fersia wrth ei ochr, â byddin Edwin ac ennill. Mae’r cerddi Cymraeg a Trioedd Ynys Prydain yn cofio Cadwallon yn arwr yn erbyn Edwin, ac yn enwi’r frwydr yn Nigoll.[[cite:bt3-digoll-wiki,bt3-cadwallon-wiki]] Dyma fuddugoliaeth gyntaf brenin Gwynedd y gallai beirdd diweddarach Cymru ei dangos ar fap Cymru.",
        "## I’r gogledd",
        "Dair blynedd yn ddiweddarach dygodd Cadwallon a Phenda’r rhyfel i wlad Edwin ei hun. Ym Meigen, Hatfield Chase ger Doncaster, ar 12 Hydref 633, lladdwyd Edwin a’i fab Osfrith. Dywed Cronicl yr Eingl-Sacsoniaid i ‘Gadwallon a Phenda fynd a difetha holl wlad Northumbria’. Pan warchaeodd Osric, brenin newydd Deifr, ar Gadwallon mewn tref gadarn, medd Beda, ‘rhuthrodd allan yn ddisymwth â’i holl luoedd, yn annisgwyl, a’i ddinistrio ef a’i holl fyddin’.[[cite:bt3-cadwallon-wiki]]",
        "Am flwyddyn rheolodd Cadwallon daleithiau Northumbria, un o’r Brythoniaid olaf i ddal cymaint o ddwyrain yr ynys cyn tŷ Tudur. Syrthiodd yn 634 ger Hexham, wrth Fur Rhufain, yn ymladd ag Oswald o Fryneich. Mae hyd yn oed Beda’n cyfaddef iddo ddod i’r frwydr olaf honno â ‘lluoedd niferus iawn, a ymffrostiai na allai dim eu gwrthsefyll’.[[cite:bt3-cadwallon-wiki]]",
        "## Ei gofio",
        "Ysgrifennodd Beda, gŵr o Northumbria, amdano â chasineb. Yng Nghymru fe’i cofiwyd yn arwr cenedlaethol. Yn unigryw ymhlith brenhinoedd Cymru’r seithfed ganrif, cysylltir tair cerdd ag ef, a all ddod o’i oes ei hun, ac mae englynion mewn llawysgrif ddiweddarach dan y pennawd ‘Katwallawn vab Katvan ae kant’.[[cite:bt3-cadwallon-wiki]] Nododd yr hanesydd John Koch fod brenin ar Wessex genhedlaeth yn ddiweddarach, Cædwalla, yn dwyn enw a gymerwyd o enw Cadwallon ei hun, felly anrhydeddwyd ei enw hyd yn oed ymhlith rhai o’r Saeson.[[cite:bt3-cadwallon-wiki]]",
    ],
)

# ---------------------------------------------------------------- Painscastle, 1198
LONG["painscastle"] = dict(
    people=["gwenwynwyn", "owain-cyfeiliog", "gruffudd-ap-rhys"],
    refs=[BRUT, LLOYD, WARNER, COFLEIN_BATTLES],
    en=[
        "In the summer of 1198 Gwenwynwyn of Powys led the princes of Wales against the castle of Painscastle in Elfael. He set out, the chronicle says, to restore to the Welsh ‘their ancient rights, their original property, and their boundaries’. The battle that followed was lost, but the cause he named was taken up by the princes of the next century.[[cite:bt3-brut-1198]]",
        "## The castle in Elfael",
        "Painscastle stands between Builth and Hay, a few miles from today’s border. Its first castle was built by Pain fitzJohn, probably on the site of a Roman fort. When Pain was killed by a Welsh raiding party in 1137, Elfael came back under its own Welsh ruler, Madog ab Idnerth. About 1195 William de Braose took it and built it up again, and his wife Maud held it against a Welsh attack.[[cite:bt3-pains-wiki,bt3-lloyd-pains]] In 1196 the Lord Rhys besieged it after his victory at Radnor, though terms were agreed and it was not taken.[[cite:bt3-pains-wiki]]",
        "## The prince of Powys",
        "Gwenwynwyn was the son of Owain Cyfeiliog, the poet-prince of Powys, who gave up his rule in 1195 to become a monk at Strata Marcella. Southern Powys was called Powys Wenwynwyn after him. Of the princes of his day, only Llywelyn ap Iorwerth of Gwynedd would rival him.[[cite:bt3-gwen-wiki]]",
        "## The ancient bounds of the Welsh",
        "Near the feast of Mary Magdalene, in late July 1198, Gwenwynwyn ‘meditated endeavouring the restoration of their ancient rights to the Welsh, their original property, and their boundaries. And when all the princes of Wales had agreed with him thereon, he collected a vast army, and proceeded to attack Pain’s castle’.[[cite:bt3-brut-1198]] Lloyd counted very many men of Gwynedd among his host, ‘willing allies in this patriotic enterprise’.[[cite:bt3-lloyd-pains]]",
        "> Talu y hen deilygdawt yr Kymry, ae hen briodolder ae teruyneu. | Brut y Tywysogion, 1198: ‘to restore to the Welsh their ancient dignity, their ancient property and their bounds’",
        "For nearly three weeks the Welsh pressed the siege, ‘without projectiles and engines of war’. The English government saw the danger. They let Gruffudd ap Rhys, son of the Lord Rhys, out of prison and sent him to the border to make peace. But the Welsh would not take peace from the English, and threatened to burn the towns of the March.[[cite:bt3-brut-1198,bt3-lloyd-pains]]",
        "## 13 August",
        "Geoffrey fitz Peter, the new justiciar of England, saw that only a victory in the open field could save the castle. On 13 August he attacked the Welsh host, drawn up in three divisions, one of foot, one of horse and one mixed, and at the first onset it broke.[[cite:bt3-lloyd-pains]] Among the fallen the Brut names Anarawd ab Einion, Rhirid ab Iestyn and Rhodri ap Hywel, and Maredudd ap Cynan was taken prisoner.[[cite:bt3-brut-1198]]",
        "## Moll Walbee",
        "The English annals called the place ‘Matilda’s castle’, after Maud de Braose. She lived on in the tales of the border as ‘Moll Walbee’, who was said to have built Hay Castle in a single night.[[cite:bt3-lloyd-pains]]",
        "## What it meant",
        "Lloyd called the battle a decisive triumph for English power in mid Wales, and with it the leadership of the Welsh passed from Powys to Gwynedd and Llywelyn ap Iorwerth.[[cite:bt3-lloyd-pains,bt3-gwen-wiki]] But the words of 1198 lived on. Llywelyn Fawr, and his grandson Llywelyn ap Gruffudd after him, fought for the same rights and bounds of the Welsh that Gwenwynwyn had sworn the princes to. Only the great earthworks of the castle remain today.[[cite:bt3-pains-wiki]]",
    ],
    cy=[
        "Yn haf 1198 arweiniodd Gwenwynwyn o Bowys dywysogion Cymru yn erbyn Castell Paen yn Elfael. Aeth allan, medd y cronicl, i dalu i’r Cymry ‘eu hen deilyngdod, eu hen briodolder a’u terfynau’. Collwyd y frwydr a ddilynodd, ond cododd tywysogion y ganrif nesaf yr achos a enwodd.[[cite:bt3-brut-1198]]",
        "## Y castell yn Elfael",
        "Saif Castell Paen rhwng Llanfair-ym-Muallt a’r Gelli, ychydig filltiroedd o’r ffin heddiw. Codwyd ei gastell cyntaf gan Pain fitzJohn, ar safle caer Rufeinig yn ôl pob tebyg. Pan laddwyd Pain gan fintai Gymreig yn 1137, daeth Elfael yn ôl dan ei rheolwr Cymreig ei hun, Madog ab Idnerth. Tua 1195 cipiodd William de Braose ef a’i gryfhau eto, a daliodd ei wraig Maud ef yn erbyn ymosodiad Cymreig.[[cite:bt3-pains-wiki,bt3-lloyd-pains]] Yn 1196 gwarchaeodd yr Arglwydd Rhys arno wedi ei fuddugoliaeth ym Maesyfed, er i delerau gael eu cytuno ac ni chymerwyd ef.[[cite:bt3-pains-wiki]]",
        "## Tywysog Powys",
        "Roedd Gwenwynwyn yn fab i Owain Cyfeiliog, tywysog-fardd Powys, a roddodd y gorau i’w deyrnas yn 1195 i fod yn fynach yn Ystrad Marchell. Galwyd de Powys yn Bowys Wenwynwyn ar ei ôl. O dywysogion ei ddydd, dim ond Llywelyn ap Iorwerth o Wynedd a fyddai’n cystadlu ag ef.[[cite:bt3-gwen-wiki]]",
        "## Hen derfynau’r Cymry",
        "Ger gŵyl Fair Fadlen, ddiwedd Gorffennaf 1198, ‘arfaethodd Gwenwynwyn geisio talu i’r Cymry eu hen deilyngdod, a’u hen briodolder a’u terfynau. Ac wedi i holl dywysogion Cymru gytuno ag ef ar hynny, casglodd fyddin ddirfawr, a mynd i ymladd â Chastell Paen’.[[cite:bt3-brut-1198]] Cyfrifai Lloyd lawer iawn o wŷr Gwynedd yn ei lu, cynghreiriaid parod yn y fenter wladgarol hon.[[cite:bt3-lloyd-pains]]",
        "> Talu y hen deilygdawt yr Kymry, ae hen briodolder ae teruyneu. | Brut y Tywysogion, 1198",
        "Am bron dair wythnos gwasgodd y Cymry’r gwarchae, ‘heb na blifiau na magnelau’. Gwelodd llywodraeth Lloegr y perygl. Gollyngwyd Gruffudd ap Rhys, mab yr Arglwydd Rhys, o garchar a’i anfon i’r ffin i wneud heddwch. Ond ni fynnai’r Cymry heddwch gan y Saeson, a bygythiasant losgi trefi’r Mers.[[cite:bt3-brut-1198,bt3-lloyd-pains]]",
        "## 13 Awst",
        "Gwelodd Geoffrey fitz Peter, ustus newydd Lloegr, mai dim ond buddugoliaeth ar dir agored a allai achub y castell. Ar 13 Awst ymosododd ar lu’r Cymry, wedi’i drefnu’n dair adran, un o wŷr traed, un o farchogion ac un gymysg, ac ar y rhuthr cyntaf fe’i torrwyd.[[cite:bt3-lloyd-pains]] Ymhlith y rhai a syrthiodd mae’r Brut yn enwi Anarawd ab Einion, Rhirid ab Iestyn a Rhodri ap Hywel, a daliwyd Maredudd ap Cynan yn garcharor.[[cite:bt3-brut-1198]]",
        "## Mallt Walbri",
        "Galwai’r cronicl Seisnig y lle yn ‘gastell Matilda’, ar ôl Maud de Braose. Bu fyw yn chwedlau’r ffin fel ‘Moll Walbee’ neu Fallt Walbri, y dywedid iddi godi Castell y Gelli mewn un noson.[[cite:bt3-lloyd-pains]]",
        "## Yr hyn a olygai",
        "Galwodd Lloyd y frwydr yn fuddugoliaeth bendant i rym Lloegr yng nghanolbarth Cymru, a chyda hi aeth arweiniad y Cymry o Bowys i Wynedd ac i Lywelyn ap Iorwerth.[[cite:bt3-lloyd-pains,bt3-gwen-wiki]] Ond bu geiriau 1198 fyw. Ymladdodd Llywelyn Fawr, a’i ŵyr Llywelyn ap Gruffudd ar ei ôl, dros yr un hawliau a therfynau’r Cymry ag y tyngodd Gwenwynwyn y tywysogion iddynt. Dim ond gwrthgloddiau mawr y castell sy’n aros heddiw.[[cite:bt3-pains-wiki]]",
    ],
)

# ---------------------------------------------------------------- Maes Moydog, 1295
LONG["moydog"] = dict(
    top="banwy",
    figs={"banwy": fig("St Mary's Church, Llanfair Caereinion. View from the River Banwy Bridge.jpg", "Rosser1954", SA4,
                       "The River Banwy at Llanfair Caereinion, where many of Madog’s men were drowned in the flood after Maes Moydog.",
                       "Afon Banwy yn Llanfair Caereinion, lle boddwyd llawer o wŷr Madog yn y llif wedi Maes Meidog.", 1280, 719)},
    people=["madog-ap-llywelyn"],
    en=[
        "On 5 March 1295, in a valley near Castle Caereinion in Powys, the army of Madog ap Llywelyn, who called himself Prince of Wales, stood in a hedge of spears against a night attack by the Earl of Warwick. It was the last great battle of the rising of 1294, which lasted longer than any Welsh war against the English crown until Owain Glyndŵr’s.[[cite:bt3-moydog-wiki,bt3-madog-wiki]]",
        "## Madog ap Llywelyn",
        "Madog came of a junior branch of the royal house of Aberffraw. His father, Llywelyn ap Maredudd, was the last lord of Meirionnydd, and he himself was a distant kinsman of Llywelyn ap Gruffudd, the last prince. In a grant of land made during the rising he used the title ‘Prince of Wales’.[[cite:bt3-madog-wiki]]",
        "## Michaelmas 1294",
        "The rising had been planned for months, and on Michaelmas, 29 September 1294, the attacks came on the same day across Wales, while King Edward’s army waited to sail for France. Madog led in the north; Cynan ap Maredudd, Maelgwn ap Rhys and Morgan ap Maredudd led in the middle and the south.[[cite:bt3-madog-wiki]]",
        "Caernarfon was overrun and its castle taken. Castell y Bere, Hawarden, Ruthin and Denbigh fell, and Criccieth and Harlech were besieged for months; at one point Harlech was held by only thirty-seven men. Outside Denbigh on 11 November the Welsh routed Henry de Lacy’s army. When Edward came himself, he was ambushed, lost his baggage train, and was shut up in Conwy until his ships relieved him.[[cite:bt3-madog-wiki]]",
        "## The march into Powys",
        "Early in 1295 Madog led ‘the elite of his Welshmen’ into Powys, as a newsletter of the time put it, and went as far as Cydewain, the country around Newtown. The Earl of Warwick’s spies brought word to him at Oswestry, and on the night of 4 to 5 March he marched to surround the Welsh camp in the field of Moydog. Trevet says the Welsh had gathered in great numbers in a valley between two woods, and that Warwick brought a chosen force of knights, crossbowmen and longbowmen.[[cite:bt3-moydog-wiki]]",
        "## The hedge of spears",
        "The Welsh did not break. The chronicler Nicholas Trevet, who wrote about 1320 and was well informed, described how they met the charge of the knights.[[cite:bt3-moydog-wiki]]",
        "> In order to defend themselves against a cavalry charge, they planted their spear butts in the ground with the tips pointing towards the enemy. | Nicholas Trevet, about 1320",
        "It was the same square of spearmen, the schiltron, that the Scots used against English knights, and the charge could not get through it. Warwick put a crossbowman or longbowman between every two horsemen, and only when many spearmen had fallen to the bolts and arrows did his cavalry charge again. Madog’s men were driven from the field, and many were drowned crossing the River Banwy, swollen with the winter rains, near Llanfair Caereinion.[[cite:bt3-moydog-wiki]] The same newsletter says that the Welsh host waited for the English on open ground, and that a second English force fell on the men bringing the prince’s food and took about 120 laden pack animals.[[cite:bt3-moydog-wiki]]",
        "## The end of the rising",
        "Madog never recovered from Maes Moydog. He was taken in late July 1295 and lived on as a prisoner in London until at least 1305.[[cite:bt3-moydog-wiki,bt3-madog-wiki]] The rising failed, but for ten months the man who called himself Prince of Wales had held the castles of the north and made the king of England a prisoner in his own fortress at Conwy.",
    ],
    cy=[
        "Ar 5 Mawrth 1295, mewn dyffryn ger Castell Caereinion ym Mhowys, safodd byddin Madog ap Llywelyn, a alwai ei hun yn Dywysog Cymru, mewn gwrych o waywffyn yn erbyn ymosodiad nos gan Iarll Warwick. Hon oedd brwydr fawr olaf gwrthryfel 1294, a barhaodd yn hwy nag unrhyw ryfel Cymreig yn erbyn coron Lloegr hyd ryfel Owain Glyndŵr.[[cite:bt3-moydog-wiki,bt3-madog-wiki]]",
        "## Madog ap Llywelyn",
        "Roedd Madog o gangen iau o dŷ brenhinol Aberffraw. Ei dad, Llywelyn ap Maredudd, oedd arglwydd olaf Meirionnydd, ac roedd yntau’n perthyn o bell i Lywelyn ap Gruffudd, y tywysog olaf. Mewn rhodd o dir a wnaed yn ystod y gwrthryfel defnyddiodd y teitl ‘Tywysog Cymru’.[[cite:bt3-madog-wiki]]",
        "## Gŵyl Fihangel 1294",
        "Roedd y gwrthryfel wedi’i gynllunio ers misoedd, ac ar ŵyl Fihangel, 29 Medi 1294, daeth yr ymosodiadau ar yr un diwrnod ar draws Cymru, tra arhosai byddin y Brenin Edward i hwylio i Ffrainc. Arweiniodd Madog yn y gogledd; arweiniodd Cynan ap Maredudd, Maelgwn ap Rhys a Morgan ap Maredudd yn y canolbarth a’r de.[[cite:bt3-madog-wiki]]",
        "Gorchfygwyd Caernarfon a chipiwyd ei chastell. Syrthiodd Castell y Bere, Penarlâg, Rhuthun a Dinbych, a gwarchaewyd Cricieth a Harlech am fisoedd; ar un adeg dim ond dau ar bymtheg ar hugain o wŷr a ddaliai Harlech. Y tu allan i Ddinbych ar 11 Tachwedd chwalodd y Cymry fyddin Henry de Lacy. Pan ddaeth Edward ei hun, fe’i rhwystrwyd mewn cyrch, collodd ei drên paciau, a chaewyd ef yng Nghonwy nes i’w longau ei achub.[[cite:bt3-madog-wiki]]",
        "## Yr ymdaith i Bowys",
        "Yn gynnar yn 1295 arweiniodd Madog ‘ddewis wŷr ei Gymry’ i Bowys, fel y dywedodd llythyr newyddion o’r cyfnod, ac aeth cyn belled â Chedewain, y wlad o amgylch y Drenewydd. Daeth ysbïwyr Iarll Warwick â’r newydd ato yng Nghroesoswallt, ac ar noson 4 i 5 Mawrth gorymdeithiodd i amgylchynu gwersyll y Cymry ym maes Meidog. Dywed Trevet fod y Cymry wedi ymgynnull yn niferus iawn mewn dyffryn rhwng dwy goedwig, a bod Warwick wedi dod â llu dethol o farchogion, bwasaethwyr a saethwyr bwa hir.[[cite:bt3-moydog-wiki]]",
        "## Y gwrych o waywffyn",
        "Ni thorrodd y Cymry. Disgrifiodd y croniclwr Nicholas Trevet, a ysgrifennai tua 1320 ac a oedd yn wybodus iawn, sut y cyfarfuont â rhuthr y marchogion.[[cite:bt3-moydog-wiki]]",
        "> I’w hamddiffyn eu hunain rhag rhuthr marchogion, plannasant fonion eu gwaywffyn yn y ddaear a’r blaenau’n pwyntio at y gelyn. | Nicholas Trevet, tua 1320",
        "Dyma’r un sgwâr o waywffonwyr, y schiltron, a ddefnyddiai’r Albanwyr yn erbyn marchogion Lloegr, ac ni allai’r rhuthr dorri drwyddo. Gosododd Warwick fwasaethwr neu saethwr bwa hir rhwng pob dau farchog, a dim ond wedi i lawer o’r gwaywffonwyr syrthio i’r bolltau a’r saethau y rhuthrodd ei farchogion eto. Gyrrwyd gwŷr Madog o’r maes, a boddwyd llawer wrth groesi afon Banwy, yn llifo’n uchel wedi glawogydd y gaeaf, ger Llanfair Caereinion.[[cite:bt3-moydog-wiki]] Dywed yr un llythyr newyddion i lu’r Cymry aros am y Saeson ar dir agored, ac i ail lu Seisnig ymosod ar y gwŷr a ddygai fwyd y tywysog a chipio tua 120 o anifeiliaid pwn llwythog.[[cite:bt3-moydog-wiki]]",
        "## Diwedd y gwrthryfel",
        "Ni ddaeth Madog dros Faes Meidog. Daliwyd ef ddiwedd Gorffennaf 1295 a bu fyw yn garcharor yn Llundain hyd o leiaf 1305.[[cite:bt3-moydog-wiki,bt3-madog-wiki]] Methodd y gwrthryfel, ond am ddeng mis roedd y gŵr a alwai ei hun yn Dywysog Cymru wedi dal cestyll y gogledd a gwneud brenin Lloegr yn garcharor yn ei gaer ei hun yng Nghonwy.",
    ],
)

# ---------------------------------------------------------------- Agincourt, 1415
LONG["agincourt"] = dict(
    people=["gwladys"],
    en=[
        "On St Crispin’s Day, 25 October 1415, near the village of Azincourt in northern France, a small, tired English army beat the chivalry of France. Longbowmen made up nearly four men in every five of Henry V’s army, English and Welsh, and among the dead that day was Dafydd Gam of Brecon.[[cite:bt3-agin-wiki,bt3-gam-wiki]]",
        "## The longbowmen of Wales",
        "The longbow had been the weapon of South Wales for centuries. Gerald of Wales saw the arrows of Gwent driven through an oak door four fingers thick.[[cite:bt-gerald-bow]] Dafydd Gam’s own forebear Einion Sais had fought at Crécy and at Poitiers.[[cite:bt3-gam-wiki]] At Agincourt Henry drew up about 1,500 men-at-arms and 7,000 longbowmen across a gap 750 yards wide between two woods, and the longbowmen on the flanks drove pointed stakes into the ground to turn the horses.[[cite:bt3-agin-wiki]]",
        "## Dafydd Gam",
        "Dafydd ap Llywelyn ap Hywel was called Gam, from the Welsh cam, because he was said to be one-eyed or to squint. His family was among the leading families of Brycheiniog and traced its line back to the old kings of that land through Bleddyn ap Maenarch. His father bought the estate of Penywaun near Brecon, where Dafydd was probably born.[[cite:bt3-gam-wiki]] The family had served the lords of Brecon for generations, and Dafydd stood with that lord, Henry Bolingbroke, when he became King Henry IV, and so against Owain Glyndŵr in the great war. He went to France with Henry V in 1415, bringing three longbowmen on foot.[[cite:bt3-gam-wiki]]",
        "## The battle",
        "The French men-at-arms came on through the mud and, as a French monk wrote, ‘a terrifying hail of arrow shot’, and drove the English line back. The longbowmen on the flanks shot on at close range, and when their arrows ran out they took up hatchets, swords and the mallets they had used for the stakes and fell on the tired French.[[cite:bt3-agin-wiki]] Late in the day the Duke of Alençon led a counter-charge, and the king himself fought hand to hand.[[cite:bt3-gam-wiki]]",
        "## Saving the king",
        "By Tudor times it was told everywhere that in that charge a band of Welsh knights of the king’s guard, led by Dafydd Gam, saved Henry’s life, and that Dafydd and his son-in-law Sir Roger Vaughan were killed doing it. The chronicles of the time record his death but not how it came. The historian Juliet Barker holds that he was knighted on the field before he fell, and that his Welsh comrade William ap Thomas, who survived, may have been knighted too.[[cite:bt3-gam-wiki]]",
        "## Star of Abergavenny",
        "Dafydd’s daughter Gwladys, called ‘Seren y Fenni’, the Star of Abergavenny, married Roger Vaughan, and after his death William ap Thomas of Raglan. Her son was William Herbert, Earl of Pembroke. Dafydd’s descendants took the surname Games, and for two and a half centuries they were leading men of Brycheiniog, at Aberbrân, Newton near Brecon, Tre-gaer, Buckland and Penderyn.[[cite:bt3-gam-dwb]] They were known for their support of the Welsh poets. Huw Cae Llwyd, the poet from Llandderfel who made his home in Brycheiniog, sang the praises of the Gams with the Havards, Vaughans and Herberts, and described a contest of poets at Tretower.[[cite:bt3-gam-wiki,bt5-huwcae-wiki]] A window in Llantilio Crossenny church still names him ‘golden haired knight… killed on the field of Agincourt 1415’.[[cite:bt3-gam-wiki]]",
        "## Davy Gam and the leek",
        "Shakespeare put ‘Davy Gam, esquire’ among the fallen whose names are read to the king in Henry V (Act 4, Scene 8).[[cite:bt3-henryv]] In the scene before it, Fluellen, the Welsh captain of the play, reminds Henry, the king born at Monmouth, of the leek.[[cite:bt3-henryv]]",
        "> The Welshmen did good service in a garden where leeks did grow, wearing leeks in their Monmouth caps, which, your Majesty know, to this hour is an honorable badge of the service. | Fluellen, in Shakespeare’s Henry V, Act 4, Scene 7",
        "‘I wear it for a memorable honor’, the king answers in the play, ‘for I am Welsh, you know, good countryman.’ And Fluellen replies: ‘All the water in Wye cannot wash your Majesty’s Welsh plood out of your pody.’[[cite:bt3-henryv]]",
    ],
    cy=[
        "Ar ddydd Sant Crispin, 25 Hydref 1415, ger pentref Azincourt yng ngogledd Ffrainc, trechodd byddin fechan, flinedig o Loegr farchogion Ffrainc. Saethwyr bwa hir oedd bron i bedwar o bob pump ym myddin Harri V, yn Saeson ac yn Gymry, ac ymhlith y meirw y diwrnod hwnnw roedd Dafydd Gam o Aberhonddu.[[cite:bt3-agin-wiki,bt3-gam-wiki]]",
        "## Saethwyr bwa hir Cymru",
        "Y bwa hir oedd arf De Cymru ers canrifoedd. Gwelodd Gerallt Gymro saethau Gwent wedi’u gyrru drwy ddrws derw bedwar bys o drwch.[[cite:bt-gerald-bow]] Roedd hynafiad Dafydd Gam ei hun, Einion Sais, wedi ymladd yn Crécy ac yn Poitiers.[[cite:bt3-gam-wiki]] Yn Agincourt gosododd Harri tua 1,500 o wŷr arfog a 7,000 o saethwyr bwa hir ar draws bwlch 750 llath o led rhwng dwy goedwig, a gyrrodd y saethwyr bwa hir ar yr ystlysau bolion pigog i’r ddaear i droi’r meirch.[[cite:bt3-agin-wiki]]",
        "## Dafydd Gam",
        "Galwyd Dafydd ap Llywelyn ap Hywel yn Gam am y dywedid ei fod yn unllygeidiog neu’n llygatgam. Roedd ei deulu ymhlith teuluoedd blaenaf Brycheiniog ac olrheiniai ei linach yn ôl at hen frenhinoedd y wlad honno drwy Fleddyn ap Maenarch. Prynodd ei dad stad Penywaun ger Aberhonddu, lle ganed Dafydd yn ôl pob tebyg.[[cite:bt3-gam-wiki]] Bu’r teulu’n gwasanaethu arglwyddi Aberhonddu ers cenedlaethau, a safodd Dafydd gyda’r arglwydd hwnnw, Harri Bolingbroke, pan ddaeth yn Frenin Harri IV, ac felly yn erbyn Owain Glyndŵr yn y rhyfel mawr. Aeth i Ffrainc gyda Harri V yn 1415, gan ddod â thri saethwr bwa hir ar droed.[[cite:bt3-gam-wiki]]",
        "## Y frwydr",
        "Daeth gwŷr arfog Ffrainc ymlaen drwy’r llaid a, fel yr ysgrifennodd mynach o Ffrainc, ‘cenllysg dychrynllyd o saethau’, a gyrru rheng Lloegr yn ôl. Saethodd y saethwyr bwa hir ar yr ystlysau ymlaen yn agos, a phan ddaeth eu saethau i ben cymerasant fwyeill, cleddyfau a’r gyrdd a ddefnyddiwyd ar gyfer y bolion a disgyn ar y Ffrancod blinedig.[[cite:bt3-agin-wiki]] Yn hwyr yn y dydd arweiniodd Dug Alençon wrthymosodiad, ac ymladdodd y brenin ei hun law yn llaw.[[cite:bt3-gam-wiki]]",
        "## Achub y brenin",
        "Erbyn oes y Tuduriaid adroddid ym mhobman mai mintai o farchogion Cymreig gwarchodlu’r brenin, dan arweiniad Dafydd Gam, a achubodd fywyd Harri yn y rhuthr hwnnw, ac i Ddafydd a’i fab-yng-nghyfraith Syr Roger Vaughan gael eu lladd wrth wneud hynny. Mae croniclau’r cyfnod yn cofnodi ei farw ond nid sut y digwyddodd. Mae’r hanesydd Juliet Barker o’r farn iddo gael ei urddo’n farchog ar y maes cyn syrthio, ac efallai i’w gyfaill Cymreig Wiliam ap Thomas, a oroesodd, gael ei urddo hefyd.[[cite:bt3-gam-wiki]]",
        "## Seren y Fenni",
        "Priododd Gwladys, merch Dafydd, a elwid yn ‘Seren y Fenni’, â Roger Vaughan, ac wedi ei farw ef â Wiliam ap Thomas o Raglan. Ei mab hi oedd Wiliam Herbert, Iarll Penfro. Cymerodd disgynyddion Dafydd y cyfenw Games, ac am ddwy ganrif a hanner buont yn wŷr blaenllaw ym Mrycheiniog, yn Aberbrân, Newton ger Aberhonddu, Tre-gaer, Buckland a Phenderyn.[[cite:bt3-gam-dwb]] Roeddent yn adnabyddus am eu nawdd i feirdd Cymru. Canodd Huw Cae Llwyd, y bardd o Landderfel a wnaeth ei gartref ym Mrycheiniog, glodydd y Gemiaid gyda’r Hafardiaid, y Fychaniaid a’r Herbertiaid, a disgrifiodd ymryson beirdd yn Nhretŵr.[[cite:bt3-gam-wiki,bt5-huwcae-wiki]] Mae ffenestr yn eglwys Llantilio Crossenny yn ei enwi o hyd yn ‘farchog euraid ei wallt… a laddwyd ar faes Agincourt 1415’.[[cite:bt3-gam-wiki]]",
        "## Davy Gam a’r genhinen",
        "Rhoddodd Shakespeare ‘Davy Gam, esquire’ ymhlith y meirw y darllenir eu henwau i’r brenin yn Henry V (Act 4, Golygfa 8).[[cite:bt3-henryv]] Yn yr olygfa cynt mae Fluellen, capten Cymreig y ddrama, yn atgoffa Harri, y brenin a aned yn Nhrefynwy, am y genhinen.[[cite:bt3-henryv]]",
        "> Gwnaeth y Cymry wasanaeth da mewn gardd lle tyfai cennin, yn gwisgo cennin yn eu capiau Mynwy, sydd, fel y gŵyr eich Mawrhydi, hyd heddiw yn fathodyn anrhydeddus o’r gwasanaeth. | Fluellen, yn Henry V Shakespeare, Act 4, Golygfa 7",
        "‘Fe’i gwisgaf er anrhydedd cofiadwy’, ateba’r brenin yn y ddrama, ‘oherwydd Cymro wyf, wyddoch chi, fy nghydwladwr da.’ Ac ateba Fluellen: ‘Ni all holl ddŵr Gwy olchi gwaed Cymreig eich Mawrhydi o’ch corff.’[[cite:bt3-henryv]]",
    ],
)


CITES = {
    "bt3-henryv": dict(short=("Shakespeare, Henry V", "Shakespeare, Henry V"), t="The Life of King Henry the Fifth, Act 4, Scenes 7 and 8",
        by=("William Shakespeare, first printed 1600; Folger Shakespeare edition", "William Shakespeare, argraffwyd gyntaf 1600; argraffiad Folger Shakespeare"),
        note=("Act 4, Scene 7: Fluellen, ‘the Welshmen did good service in a garden where leeks did grow, wearing leeks in their Monmouth caps, which, your Majesty know, to this hour is an honorable badge of the service’; King Henry, ‘I wear it for a memorable honor, / For I am Welsh, you know, good countryman’; Fluellen, ‘All the water in Wye cannot wash your Majesty’s Welsh plood out of your pody’. Act 4, Scene 8: ‘Davy Gam, esquire’ among the English dead.",
              "Act 4, Golygfa 7: Fluellen ar y Cymry a’u cennin yn eu capiau Mynwy; y Brenin Harri: ‘I wear it for a memorable honor, / For I am Welsh, you know, good countryman’; Fluellen: ‘All the water in Wye cannot wash your Majesty’s Welsh plood out of your pody’. Act 4, Golygfa 8: ‘Davy Gam, esquire’ ymhlith meirw Lloegr."),
        url="https://www.folger.edu/explore/shakespeares-works/henry-v/read/4/7/", lang="en"),
    "bt3-gam-dwb": _book(("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"), "DAFYDD GAM (died 1415), Welsh warrior",
        "J. E. Lloyd, Dictionary of Welsh Biography, 1959", "J. E. Lloyd, Y Bywgraffiadur Cymreig, 1959",
        "Son of Llywelyn ap Hywel Fychan of Pen-pont; king’s esquire from April 1400; at Pwll Melyn in 1405 according to Walter Bower; ransomed from Glyndŵr in 1412; killed at Agincourt; ‘for two centuries and a half the Games clan were prominent in Brecknock affairs, at Aberbrân, Newton (near Brecon), Tre-gaer, Buckland, and Penderyn’; the last sheriff of the name was Hoo Games of Newton (1657); through his daughter Gwladus forefather of all the Herberts.",
        "Mab Llywelyn ap Hywel Fychan o Ben-pont; ysgwier y brenin o Ebrill 1400; ym Mhwll Melyn yn 1405 yn ôl Walter Bower; rhyddhawyd gan Lyndŵr am bridwerth yn 1412; lladdwyd yn Agincourt; am ddwy ganrif a hanner bu tylwyth y Games yn flaenllaw ym Mrycheiniog, yn Aberbrân, Newton, Tre-gaer, Buckland a Phenderyn; Hoo Games o Newton oedd y siryf olaf o’r enw (1657); trwy ei ferch Gwladus yn hynafiad i’r holl Herbertiaid.",
        "https://biography.wales/article/s-DAFY-GAM-1415"),
    "bt3-digoll-wiki": _wiki("Battle of Cefn Digoll",
        "Fought in 630 at Long Mountain near Welshpool between the army of Edwin of Northumbria and Cadwallon of Gwynedd allied with Penda of Mercia; ended the Northumbrian domination of Gwynedd and preceded the campaign into Northumbria that led to Edwin’s death at Hatfield Chase.",
        "Ymladdwyd yn 630 ar Gefn Digoll ger y Trallwng rhwng byddin Edwin o Northumbria a Chadwallon o Wynedd mewn cynghrair â Phenda o Fersia; rhoddodd ben ar oruchafiaeth Northumbria dros Wynedd a rhagflaenu’r ymgyrch i Northumbria a arweiniodd at farw Edwin yn Hatfield Chase.",
        "Battle_of_Cefn_Digoll"),
    "bt3-cadwallon-wiki": _wiki("Cadwallon ap Cadfan",
        "King of Gwynedd from about 625 to 634; Edwin conquered Elmet, ejected its king Cerdic and took the ‘Mevanian Islands’, Man and Anglesey; the Annales Cambriae: Cadwallon besieged at Glannauc (Puffin Island) in 629; Welsh poetry and the Triads portray him as a heroic leader against Edwin and refer to a battle at Digoll and his time in Ireland; with Penda he won at Hatfield Chase, 12 October 633; the Anglo-Saxon Chronicle: ‘Cadwallon and Penda went and did for the whole land of Northumbria’; Bede: he ‘sallied out on a sudden with all his forces’ and destroyed Osric; ruled Northumbria for a year; killed by Oswald at Heavenfield, 634; remembered as a national hero by the Britons; three poems linked with him; englynion in Peniarth MS 21 headed ‘Cadwallon ap Cadfan sang them’; John T. Koch notes Cædwalla of Wessex bore a name derived from his.",
        "Brenin Gwynedd o tua 625 hyd 634; gorchfygodd Edwin Elfed, gyrrodd ei brenin Ceredig allan a chymryd Manaw a Môn; Annales Cambriae: gwarchae ar Gadwallon yn Glannauc (Ynys Seiriol) yn 629; mae barddoniaeth Gymraeg a’r Trioedd yn ei bortreadu’n arweinydd arwrol yn erbyn Edwin ac yn sôn am frwydr yn Nigoll a’i gyfnod yn Iwerddon; gyda Phenda enillodd yn Hatfield Chase, 12 Hydref 633; Cronicl yr Eingl-Sacsoniaid: aeth Cadwallon a Phenda a difetha holl wlad Northumbria; Beda: rhuthrodd allan yn ddisymwth a dinistrio Osric; rheolodd Northumbria am flwyddyn; lladdwyd gan Oswald yn Heavenfield, 634; cofiwyd yn arwr cenedlaethol gan y Brythoniaid; cysylltir tair cerdd ag ef; englynion yn Peniarth 21; noda John T. Koch fod enw Cædwalla o Wessex yn tarddu o’i enw ef.",
        "Cadwallon_ap_Cadfan"),
    "bt3-brut-1198": _book(("Brut y Tywysogion", "Brut y Tywysogion"), "Brut y Tywysogion, or The Chronicle of the Princes, year 1198, pp. 252–253",
        "John Williams ab Ithel, Rolls Series, 1860", "John Williams ab Ithel, Cyfres y Rolls, 1860",
        "‘Gwenwynwyn meditated endeavouring the restoration of their ancient rights to the Welsh, their original property, and their boundaries. And when all the princes of Wales had agreed with him thereon, he collected a vast army, and proceeded to attack Pain’s castle’, fighting ‘without projectiles and engines of war’ for nearly three weeks; the English released Gruffudd son of Rhys to make peace; the Welsh refused and threatened to burn the towns; routed in the first battle; Anarawd son of Einion, Rhirid son of Iestyn and Rhodri son of Hywel slain, Maredudd son of Cynan captured. The Welsh text: ‘talu y hen deilygdawt yr Kymry, ae hen briodolder ae teruyneu’.",
        "‘Arfaethodd Gwenwynwyn geisio talu y hen deilygdawt yr Kymry, ae hen briodolder ae teruyneu’, ac wedi i holl dywysogion Cymru gytuno casglodd fyddin ddirfawr a mynd i ymladd â Chastell Paen, heb na blifiau na magnelau am bron dair wythnos; rhyddhaodd y Saeson Ruffudd ap Rhys i wneud heddwch; gwrthododd y Cymry a bygwth llosgi’r trefi; ffoesant yn y frwydr gyntaf; lladdwyd Anarawd ab Einion, Rhirid ab Iestyn a Rhodri ap Hywel, daliwyd Maredudd ap Cynan.",
        BRUT_URL),
    "bt3-lloyd-pains": _book(("Lloyd, History of Wales", "Lloyd, History of Wales"), "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 585–586",
        "J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911",
        "Painscastle had been ‘stoutly defended against a Welsh attack in 1195 by Maud of St. Valery’; in July 1198 Gwenwynwyn beset it ‘with a great army, in which were very many of the men of Gwynedd, willing allies in this patriotic enterprise’; Gruffydd ap Rhys released to treat; on 13 August Geoffrey fitz Peter attacked the Welsh host ‘marshalled in three divisions, one of infantry, one of cavalry, and one mixed’; ‘a decisive triumph was won for English ascendancy in Mid Wales’; the English annals’ ‘Matildis castrum’ is Painscastle; Breconshire tradition of ‘Moll Walbee’, believed to have built Hay Castle in a single night.",
        "Roedd Castell Paen wedi’i amddiffyn yn gadarn yn erbyn ymosodiad Cymreig yn 1195 gan Maud o St Valery; ym mis Gorffennaf 1198 gwarchaeodd Gwenwynwyn arno â byddin fawr, a llawer iawn o wŷr Gwynedd ynddi, cynghreiriaid parod yn y fenter wladgarol hon; rhyddhawyd Gruffudd ap Rhys i drafod; ar 13 Awst ymosododd Geoffrey fitz Peter ar lu’r Cymry mewn tair adran; buddugoliaeth bendant i oruchafiaeth Lloegr yng nghanolbarth Cymru; ‘Matildis castrum’ yw Castell Paen; traddodiad Brycheiniog am ‘Moll Walbee’ a gododd Gastell y Gelli mewn un noson.",
        LLOYD2_URL),
    "bt3-pains-wiki": _wiki("Painscastle Castle",
        "Between Builth and Hay-on-Wye; first built by Pain fitzJohn, probably on a Roman fort; Pain killed by a Welsh raiding party in 1137 and Elfael taken by Madog ab Idnerth; recaptured about 1195 by William de Braose; his wife Maud held it against the Welsh; in 1196 the Lord Rhys besieged it after Radnor but terms were agreed; in 1198 Gwenwynwyn’s army was defeated by the justiciar Geoffrey fitz Peter; little remains but the massive earthworks.",
        "Rhwng Llanfair-ym-Muallt a’r Gelli; codwyd gyntaf gan Pain fitzJohn, ar gaer Rufeinig yn ôl pob tebyg; lladdwyd Pain gan fintai Gymreig yn 1137 a chymerodd Madog ab Idnerth Elfael; ailgipiwyd tua 1195 gan William de Braose; daliodd ei wraig Maud ef yn erbyn y Cymry; yn 1196 gwarchaeodd yr Arglwydd Rhys arno wedi Maesyfed ond cytunwyd ar delerau; yn 1198 trechwyd byddin Gwenwynwyn gan yr ustus Geoffrey fitz Peter; dim ond y gwrthgloddiau mawr sy’n aros.",
        "Painscastle_Castle"),
    "bt3-gwen-wiki": _wiki("Gwenwynwyn ab Owain",
        "Ruled southern Powys, Powys Wenwynwyn, from 1195, when his father Owain Cyfeiliog, a notable poet, retired to the abbey of Strata Marcella; one of the few native rulers to rival Llywelyn the Great; his ambitions checked by his failure at the siege of Painscastle.",
        "Rheolodd dde Powys, Powys Wenwynwyn, o 1195, pan ymneilltuodd ei dad Owain Cyfeiliog, bardd nodedig, i abaty Ystrad Marchell; un o’r ychydig reolwyr brodorol i gystadlu â Llywelyn Fawr; rhwystrwyd ei uchelgais gan ei fethiant yng ngwarchae Castell Paen.",
        "Gwenwynwyn_ab_Owain"),
    "bt3-moydog-wiki": _wiki("Battle of Maes Moydog",
        "5 March 1295, probably at Moydog Fawr near Castle Caereinion; spies brought news to the Earl of Warwick at Oswestry; a night march of 4–5 March; Madog formed his spearmen into a square (schiltron); a newsletter in the Hagnaby Chronicle: ‘the prince came into Powys with the elite of his Welshmen’; Nicholas Trevet (about 1320): ‘in order to defend themselves against a cavalry charge, [the Welshmen] planted their spear butts in the ground with the tips pointing towards the enemy. But the earl placed a crossbowman [or archer] between every two horsemen’; many drowned crossing the swollen River Banwy near Llanfair Caereinion; Madog captured late July 1295, died in captivity after 1305.",
        "5 Mawrth 1295, ym Moydog Fawr ger Castell Caereinion yn ôl pob tebyg; daeth ysbïwyr â’r newydd at Iarll Warwick yng Nghroesoswallt; ymdaith nos 4–5 Mawrth; ffurfiodd Madog ei waywffonwyr yn sgwâr (schiltron); llythyr yng Nghronicl Hagnaby: daeth y tywysog i Bowys gyda dewis wŷr ei Gymry; Nicholas Trevet (tua 1320): plannasant fonion eu gwaywffyn yn y ddaear a’r blaenau at y gelyn, ond gosododd yr iarll fwasaethwr rhwng pob dau farchog; boddwyd llawer yn afon Banwy ger Llanfair Caereinion; daliwyd Madog ddiwedd Gorffennaf 1295, bu farw’n garcharor wedi 1305.",
        "Battle_of_Maes_Moydog"),
    "bt3-madog-wiki": _wiki("Madog ap Llywelyn",
        "Leader of the revolt of 1294–95, ‘surpassed in longevity only by the revolt of Owain Glyndŵr’; of a junior branch of the House of Aberffraw, son of Llywelyn ap Maredudd, last lord of Meirionydd; used the title ‘Prince of Wales’ in a land grant; attacks on the same day across Wales at Michaelmas 1294, with Cynan ap Maredudd, Maelgwn ap Rhys and Morgan ap Maredudd; Caernarfon overrun, Castell y Bere, Hawarden, Ruthin and Denbigh taken; Criccieth and Harlech besieged, Harlech once held by just 37 men; Henry de Lacy routed outside Denbigh on 11 November; Edward ambushed, lost his baggage train, besieged at Conwy until relieved by sea.",
        "Arweinydd gwrthryfel 1294–95, na pharhaodd unrhyw wrthryfel yn hwy nag ef ond un Owain Glyndŵr; o gangen iau o dŷ Aberffraw, mab Llywelyn ap Maredudd, arglwydd olaf Meirionnydd; defnyddiodd y teitl ‘Tywysog Cymru’ mewn rhodd o dir; ymosodiadau ar yr un diwrnod ar draws Cymru ar ŵyl Fihangel 1294; gorchfygu Caernarfon, cipio Castell y Bere, Penarlâg, Rhuthun a Dinbych; gwarchae ar Gricieth a Harlech, Harlech unwaith dan ddim ond 37 o wŷr; chwalu Henry de Lacy ger Dinbych 11 Tachwedd; Edward wedi’i rwystro, colli ei baciau, dan warchae yng Nghonwy nes ei achub o’r môr.",
        "Madog_ap_Llywelyn"),
    "bt3-agin-wiki": _wiki("Battle of Agincourt",
        "25 October 1415, St Crispin’s Day, near Azincourt; ‘English and Welsh archers comprised nearly 80 percent of Henry’s army’; about 1,500 men-at-arms and 7,000 longbowmen across a 750-yard defile; stakes driven in to turn the cavalry; ‘a terrifying hail of arrow shot’ (the monk of Saint Denis); when the longbowmen ran out of arrows they took hatchets, swords, spears and mallets to the French men-at-arms.",
        "25 Hydref 1415, dydd Sant Crispin, ger Azincourt; saethwyr bwa hir o Loegr a Chymru oedd bron i 80 y cant o fyddin Harri; tua 1,500 o wŷr arfog a 7,000 o saethwyr bwa hir ar draws bwlch 750 llath; gyrrwyd bolion i’r ddaear i droi’r meirch; cenllysg dychrynllyd o saethau (mynach Saint-Denis); pan ddaeth y saethau i ben cymerodd y saethwyr bwa hir fwyeill, cleddyfau, gwaywffyn a gyrdd at wŷr arfog Ffrainc.",
        "Battle_of_Agincourt"),
    "bt3-gam-wiki": _wiki("Dafydd Gam",
        "Dafydd ap Llewelyn ap Hywel (about 1380 to 25 October 1415); ‘Gam’ from cam, one-eyed or cross-eyed; of a leading Brecknock family claiming descent from the kings of Brycheiniog through Bleddyn ap Maenarch; his forebear Einion Sais served at Crécy and Poitiers; his father bought Penywaun near Brecon; loyal to Henry Bolingbroke and an opponent of Glyndŵr; served in the Agincourt campaign with three foot longbowmen; his death noted in several contemporary chronicles; the Tudor story of Welsh knights led by him saving Henry V in the Duke of Alençon’s charge, he and his son-in-law Sir Roger Vaughan killed; Juliet Barker: knighted on the field; William ap Thomas survived; daughter Gwladys, ‘Seren y Fenni’, mother of William Herbert, Earl of Pembroke; descendants named Games, patrons of the bards; window at Llantilio Crossenny: ‘David Gam, golden haired knight … killed on the field of Agincourt 1415’; ‘Davy Gam, esquire’ in Henry V and perhaps the model for Fluellen; Fluellen: ‘the Welshmen did good service in a garden where leeks did grow…’; King Henry: ‘I wear it for a memorable honour; for I am Welsh, you know, good my countryman.’",
        "Dafydd ap Llywelyn ap Hywel (tua 1380 hyd 25 Hydref 1415); ‘Gam’ o cam, unllygeidiog; o deulu blaenllaw ym Mrycheiniog a hawliai dras o frenhinoedd Brycheiniog drwy Fleddyn ap Maenarch; bu ei hynafiad Einion Sais yn Crécy a Poitiers; prynodd ei dad Benywaun ger Aberhonddu; ffyddlon i Harri Bolingbroke ac yn wrthwynebydd i Lyndŵr; yn ymgyrch Agincourt gyda thri saethwr bwa hir ar droed; cofnodir ei farw mewn sawl cronicl cyfoes; stori’r Tuduriaid am farchogion Cymreig dan ei arweiniad yn achub Harri V; Juliet Barker: urddwyd yn farchog ar y maes; ei ferch Gwladys, Seren y Fenni, mam Wiliam Herbert; disgynyddion o’r enw Games, noddwyr beirdd; ffenestr yn Llantilio Crossenny; ‘Davy Gam, esquire’ yn Henry V ac efallai patrwm Fluellen.",
        "Dafydd_Gam"),
    "bt3-cadwallon-dwb": dict(short=("Welsh Biography", "Y Bywgraffiadur"),
        t="CADWALLON (died 633), prince",
        by=("J. E. Lloyd, Dictionary of Welsh Biography, 1959", "J. E. Lloyd, Y Bywgraffiadur Cymreig, 1959"),
        note=("Son of Cadfan, succeeded about 625; Edwin’s advance along the coast of north Wales and conquest of Anglesey drove him into exile, ‘probably, as tradition avers, in Ireland, with a faithful body of retainers’; narrow escape from capture in 631 on Priestholm; with Penda he invaded Deira and on 12 October defeated and slew Edwin at Heathfield, ‘known to Welsh tradition as Meigen’; ‘The victory placed Northumbria at his feet and was so signal as to suggest that the hour had come to re-establish British supremacy in the island’; ‘himself a professing Christian’; the last weeks of 633 found him ‘encamped with a large army in the moorlands south of Hexham (a spot known to the Welsh as Cantysgol and Cantscawl)’; Oswald fell on him ‘after a night march from the Roman Wall; the surprise was complete’; Cadwallon slain in the rout. Lloyd’s sources: his History of Wales (1911), pp. 182–8.",
              "Mab Cadfan, olynodd tua 625; gyrrodd ymdaith Edwin ar hyd arfordir y gogledd a’i oresgyniad o Fôn ef i alltudiaeth, i Iwerddon yn ôl pob tebyg, gyda mintai ffyddlon; dihangodd o drwch blewyn ar Ynys Seiriol yn 631; gyda Phenda ymosododd ar Ddeifr a lladd Edwin yn Heathfield, Meigen yn nhraddodiad Cymru, ar 12 Hydref; gosododd y fuddugoliaeth Northumbria wrth ei draed; Cristion; yn wythnosau olaf 633 roedd yn gwersyllu gyda byddin fawr ar y rhostir i’r de o Hexham, Cantysgol neu Cantscawl; ymosododd Oswald arno wedi gorymdaith nos o’r Mur, a bu’r syndod yn llwyr; lladdwyd Cadwallon yn y ffoi."),
        url="https://biography.wales/article/s-CADW-APC-0591", lang="en"),
}
