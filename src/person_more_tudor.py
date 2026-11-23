"""More for the Tudor and Stuart age person pages (3-minute pages, Ifan, 17 November 2026): the towns, churches,
castles, rivers and houses of the scholars, preachers, poets and seafarers. Loaded by src/person_long.py."""
from person_long_common import wp

CITES = {}
ADD = {}


# ---------------------------------------------------------------- Gruffydd Robert
CITES["pxt-grb-mi"] = wp("Milan Cathedral", "Milan_Cathedral",
    "The cathedral of Milan was begun in 1386 and its last portal was inaugurated on 6 January 1965; it is the largest church in Italy; it is built of Candoglia marble, has 135 spires, is about 158.6 metres long and can hold some 40,000 people; it was consecrated by Carlo Borromeo in 1577.",
    "Dechreuwyd eglwys gadeiriol Milan yn 1386 ac agorwyd ei phorth olaf ar 6 Ionawr 1965; hi yw eglwys fwyaf yr Eidal; fe’i codwyd o farmor Candoglia, mae ganddi 135 o feindyrau, mae tua 158.6 metr o hyd a gall ddal tua 40,000 o bobl; fe’i cysegrwyd gan Carlo Borromeo yn 1577.")
ADD["gruffydd-robert"] = dict(en=[
    "## The cathedral of Milan",
    "The great church Gruffydd served as canon is the cathedral of Milan, begun in 1386. Gian Galeazzo Visconti, Lord of Milan, chose to build it in the Gothic style and of Candoglia marble rather than Lombard brick, and craftsmen came from all over Europe to work on it; Pope Martin V consecrated its high altar in 1418, and Leonardo da Vinci was among those who tried to design its crossing. Gruffydd’s master, Carlo Borromeo, archbishop from 1564 to 1584, left his own mark on the inside, from the presbytery to the crypt, the baptistery and the floor, and the building went on so long that its last doors were only finished in 1965.[[cite:g71-duomo,pt-grobert-dwb]]",
], cy=[
    "## Eglwys gadeiriol Milan",
    "Yr eglwys fawr y bu Gruffydd yn ganon ynddi yw eglwys gadeiriol Milan, a ddechreuwyd yn 1386. Dewisodd Gian Galeazzo Visconti, Arglwydd Milan, ei chodi yn y dull Gothig ac o farmor Candoglia yn hytrach na bricsen Lombardia, a daeth crefftwyr o bob rhan o Ewrop i weithio arni; cysegrodd y Pab Martin V ei hallor uchel yn 1418, ac roedd Leonardo da Vinci ymhlith y rhai a geisiodd gynllunio ei chroesfa. Gadawodd meistr Gruffydd, Carlo Borromeo, archesgob o 1564 hyd 1584, ei ôl ei hun ar y tu mewn, o’r presbyteriwm i’r crypt, y fedyddfa a’r llawr, a pharhaodd yr adeiladu cyhyd fel na orffennwyd ei drysau olaf tan 1965.[[cite:g71-duomo,pt-grobert-dwb]]",
])

# ---------------------------------------------------------------- Richard Gwyn
CITES["pxt-gwy-ll"] = wp("Llanidloes", "Llanidloes",
    "Llanidloes is the first town on the River Severn; its Old Market Hall, built about 1600, where the assizes were held about 1605, is the only surviving building of its kind in Wales; John Wesley preached from a stone there in 1748; the arcade of St Idloes’ church came from Abbey Cwmhir.",
    "Llanidloes yw’r dref gyntaf ar afon Hafren; ei Hen Neuadd Farchnad, a godwyd tua 1600, lle cynhaliwyd y brawdlys tua 1605, yw’r unig adeilad o’i fath sydd wedi goroesi yng Nghymru; pregethodd John Wesley oddi ar garreg yno yn 1748; daeth arcêd eglwys Sant Idloes o Abaty Cwm-hir.")
ADD["richard-gwyn"] = dict(en=[
    "## Llanidloes",
    "Richard’s home town has medieval roots, and it is the first town on the River Severn. Its parish church carries a treasure from far away: part of the north nave arcade of the great abbey of Cwm-hir, where Llywelyn ap Gruffydd was buried in 1282, was taken to form the nave of the church at Llanidloes. The hills around the town were mined long before the Romans came, and in 1865 exceptionally large deposits of lead ore were found at the Van Mine nearby.[[cite:g02-powys-llanidloes,g05-cadw-cwmhir,g02-powys-van]]",
], cy=[
    "## Llanidloes",
    "Mae gwreiddiau tref enedigol Richard yn yr Oesoedd Canol, a hi yw’r dref gyntaf ar afon Hafren. Mae ei heglwys blwyf yn dal trysor o bell: aethpwyd â rhan o arcêd ogleddol corff abaty mawr Cwm-hir, lle claddwyd Llywelyn ap Gruffudd yn 1282, i ffurfio corff yr eglwys yn Llanidloes. Bu cloddio am fwynau yn y bryniau o gwmpas y dref ymhell cyn i’r Rhufeiniaid ddod, ac yn 1865 cafwyd dyddodion eithriadol o fawr o fwyn plwm yng ngwaith y Fan gerllaw.[[cite:g02-powys-llanidloes,g05-cadw-cwmhir,g02-powys-van]]",
])

# ---------------------------------------------------------------- Edmwnd Prys
CITES["pxt-pry-mt"] = wp("Maentwrog", "Maentwrog",
    "Maentwrog lies in the Vale of Ffestiniog beside the River Dwyryd, and the Roman road Sarn Helen passes through it; its church is dedicated to Twrog, a British saint of the 5th and 6th centuries; Edmund Prys was rector and is buried inside the church; Plas Tan y Bwlch was substantially rebuilt in the 19th century by the Oakeley family and is now the Snowdonia National Park Study Centre; the Maentwrog hydro-electric power station opened in 1928 and draws its water from Llyn Trawsfynydd.",
    "Saif Maentwrog yn Nyffryn Ffestiniog wrth afon Dwyryd, ac mae’r ffordd Rufeinig Sarn Helen yn mynd drwyddo; cysegrwyd ei eglwys i Dwrog, sant o’r Brythoniaid yn y 5ed a’r 6ed ganrif; Edmwnd Prys oedd y rheithor ac fe’i claddwyd yn yr eglwys; ailadeiladwyd Plas Tan y Bwlch i raddau helaeth yn y 19eg ganrif gan deulu Oakeley ac mae’n awr yn Ganolfan Astudio Parc Cenedlaethol Eryri; agorwyd gorsaf drydan dŵr Maentwrog yn 1928 ac mae’n cael ei dŵr o Lyn Trawsfynydd.")
CITES["pxt-huw-ll"] = wp("Huw Llwyd", "Huw_Llwyd",
    "Huw Llwyd, born around 1568, lived at Cynfal Fawr in the parish of Maentwrog; he was a soldier, physician and bard, and served in a Welsh regiment that fought in France and Holland; he wrote in both strict and free metre, and poems about hunting, foxes and hounds are among his best known; two poems to the fox have also been attributed to Edmund Prys; he lived at Cynfal Fawr at least until 1629 and outlived his neighbour, Archdeacon Edmund Prys; the poet Huw Machno described Cynfal Fawr in a poem of about 1630; the Book of William Wynne of Lasynys, a medical treatise, was copied by Ellis Wynne (Peniarth MS 123) and came from Huw Llwyd’s collection.",
    "Ganed Huw Llwyd tua 1568 a bu’n byw yng Nghynfal Fawr ym mhlwyf Maentwrog; roedd yn filwr, yn feddyg ac yn fardd, a bu mewn catrawd Gymreig a ymladdodd yn Ffrainc a’r Iseldiroedd; canai yn y mesurau caeth a rhydd, ac mae cerddi am hela, llwynogod a chŵn ymhlith ei rai enwocaf; priodolwyd dwy gerdd i’r llwynog i Edmwnd Prys hefyd; bu’n byw yng Nghynfal Fawr hyd o leiaf 1629 a goroesodd ei gymydog, yr Archddiacon Edmwnd Prys; disgrifiodd y bardd Huw Machno Gynfal Fawr mewn cerdd tua 1630; copïwyd Llyfr William Wynne o’r Lasynys, traethawd meddygol, gan Ellis Wynne (Llawysgrif Peniarth 123), a daeth o gasgliad Huw Llwyd.")
ADD["edmwnd-prys"] = dict(en=[
    "## Maentwrog",
    "Edmwnd was given the living of Ffestiniog and Maentwrog in 1572, and from 1576 until his death he lived at Tyddyn-du in Maentwrog. Not far away, both the northern and the southern roads to the Roman fort of Tomen y Mur still bear the old name Sarn Helen, Helen’s Causeway, the northern one a well-marked track over the hills between Dolwyddelan and Ffestiniog.[[cite:pt-prys-dwb,g43-lloyd-roads]]",
    "## His neighbour at Cynfal",
    "One of his neighbours in the parish was the soldier and bard Huw Llwyd of Cynfal Fawr, who is thought to have built the house that stands there now. Huw fought in France and Holland in a Welsh regiment raised against the armies of Spain, and he wrote poems in both the free and the strict metres. A pillar of rock in the river Cynfal below Ffestiniog is still called Pulpud Huw Llwyd, Huw Llwyd’s Pulpit.[[cite:g27-dwb-huwllwyd,g23-lewis-ffestiniog]]",
], cy=[
    "## Maentwrog",
    "Cafodd Edmwnd fywoliaeth Ffestiniog a Maentwrog yn 1572, ac o 1576 hyd ei farw bu’n byw yn Nhyddyn-du ym Maentwrog. Heb fod ymhell, mae’r ffyrdd gogleddol a deheuol at gaer Rufeinig Tomen y Mur yn dal i ddwyn yr hen enw Sarn Helen, a’r un ogleddol yn llwybr amlwg dros y bryniau rhwng Dolwyddelan a Ffestiniog.[[cite:pt-prys-dwb,g43-lloyd-roads]]",
    "## Ei gymydog yng Nghynfal",
    "Un o’i gymdogion yn y plwyf oedd y milwr a’r bardd Huw Llwyd o Gynfal Fawr, y credir iddo godi’r tŷ sy’n sefyll yno heddiw. Ymladdodd Huw yn Ffrainc a’r Iseldiroedd mewn catrawd Gymreig a godwyd yn erbyn byddinoedd Sbaen, ac ysgrifennodd gerddi yn y mesurau rhydd a chaeth. Gelwir colofn o graig yn afon Cynfal islaw Ffestiniog yn Bulpud Huw Llwyd hyd heddiw.[[cite:g27-dwb-huwllwyd,g23-lewis-ffestiniog]]",
])

# ---------------------------------------------------------------- Hugh Myddelton
CITES["pxt-myd-nr"] = wp("New River (England)", "New_River_(England)",
    "The New River was opened on 29 September 1613; its water comes from the Chadwell and Amwell springs near Ware; it falls only about 5 inches per mile; in 1612 King James I took a half share in the venture; today it carries about 220 million litres of water a day, around 8 per cent of London’s use; the New River Path follows it for 28 miles.",
    "Agorwyd yr Afon Newydd ar 29 Medi 1613; daw ei dŵr o ffynhonnau Chadwell ac Amwell ger Ware; mae’n disgyn tua 5 modfedd y filltir yn unig; yn 1612 cymerodd y Brenin Iago I hanner y cyfranddaliadau yn y fenter; heddiw mae’n cario tua 220 miliwn litr o ddŵr y dydd, tua 8 y cant o’r hyn a ddefnyddia Llundain; mae Llwybr yr Afon Newydd yn ei dilyn am 28 milltir.")
ADD["hugh-myddelton"] = dict(en=[
    "## The New River today",
    "The New River still flows. It was first planned about 1600 by Captain Edmund Colthurst, who could not pay for it, and Hugh built it between 1609 and 1613. It carries fresh water by gravity from the Chadwell and Amwell springs near Ware, on a route surveyed to follow the contours with a shallow, steady fall, over some 38 to 42 miles to New River Head in Clerkenwell. The New River Company, one of the first joint-stock utility companies, was founded in 1619, and the river is still an important part of London’s water supply, with stretches open to walkers and cyclists.[[cite:g27-tla-newriver]]",
], cy=[
    "## Yr Afon Newydd heddiw",
    "Mae’r Afon Newydd yn dal i lifo. Fe’i cynlluniwyd gyntaf tua 1600 gan y Capten Edmund Colthurst, na allai dalu amdani, ac adeiladodd Hugh hi rhwng 1609 a 1613. Mae’n cario dŵr croyw drwy ddisgyrchiant o ffynhonnau Chadwell ac Amwell ger Ware, ar hyd llwybr a fesurwyd i ddilyn y cyfuchliniau gyda chwymp bas, cyson, dros ryw 38 i 42 milltir i New River Head yn Clerkenwell. Sefydlwyd y New River Company, un o’r cwmnïau cyfleustod cyd-stoc cyntaf, yn 1619, ac mae’r afon yn dal yn rhan bwysig o gyflenwad dŵr Llundain, a rhannau ohoni ar agor i gerddwyr a beicwyr.[[cite:g27-tla-newriver]]",
])

# ---------------------------------------------------------------- John Penry
CITES["pxt-pen-ep"] = wp("Mynydd Epynt", "Mynydd_Epynt",
    "Mynydd Epynt is an upland plateau of about 400–450 metres, with its highest point at 478 metres, bounded by the valleys of the Usk, the Irfon and the Wye; drovers’ roads crossed it, with four droving inns; before 1940 it held an active Welsh-speaking community with a school, a church and chapels; since 1940 it has been part of the Sennybridge Training Area.",
    "Llwyfandir uchel tua 400–450 metr yw Mynydd Epynt, a’i fan uchaf yn 478 metr, rhwng dyffrynnoedd Wysg, Irfon a Gwy; croesai ffyrdd y porthmyn ef, gyda phedair tafarn i’r porthmyn; cyn 1940 roedd yno gymuned Gymraeg fywiog gydag ysgol, eglwys a chapeli; er 1940 bu’n rhan o Faes Hyfforddi Pontsenni.")
ADD["john-penry"] = dict(en=[
    "## Mynydd Epynt",
    "The hill country of John’s birth is Mynydd Epynt. Drovers crossed it, and four droving inns stood on its northern side: the Drover’s Arms, the Griffin, Tafarn y Mynydd and the Spite. Until 1940 a Welsh-speaking community of 219 people lived and farmed there on 54 farms, with its own school, chapel and church, until the land was taken for the Sennybridge army training area. The last family left on 30 June 1940, and the guns began the next day.[[cite:ep-coflein-drovers,ep-nfu,ep-llangammarch]]",
], cy=[
    "## Mynydd Epynt",
    "Mynydd Epynt yw bro fynyddig geni John. Croesai’r porthmyn drosto, ac roedd pedair tafarn y porthmyn ar ei ochr ogleddol: y Drover’s Arms, y Griffin, Tafarn y Mynydd a’r Spite. Hyd 1940 roedd cymuned Gymraeg o 219 o bobl yn byw ac yn ffermio yno ar 54 o ffermydd, gyda’i hysgol, ei chapel a’i heglwys ei hun, nes cymryd y tir ar gyfer maes hyfforddi’r fyddin yn Sennybridge. Gadawodd y teulu olaf ar 30 Mehefin 1940, a dechreuodd y gynnau tanio drannoeth.[[cite:ep-coflein-drovers,ep-nfu,ep-llangammarch]]",
])

# ---------------------------------------------------------------- William Wroth
CITES["pxt-wro-ll"] = wp("Llanvaches", "Llanvaches",
    "Llanvaches lies below Wentwood, about 7 miles from both Newport and Chepstow; its parish church is dedicated to St Dubricius (Dyfrig), is mostly of the 14th century and is Grade II listed; the Tabernacle chapel was remodelled in 1924; the community had 402 people in 2011.",
    "Saif Llanfaches o dan Goed Gwent, tua 7 milltir o Gasnewydd ac o Gas-gwent; cysegrwyd eglwys y plwyf i Ddyfrig (Dubricius), mae’n perthyn yn bennaf i’r 14eg ganrif ac mae’n adeilad rhestredig Gradd II; ailwampiwyd capel y Tabernacl yn 1924; roedd 402 o bobl yn y gymuned yn 2011.")
ADD["william-wroth"] = dict(en=[
    "## Llanfaches",
    "Wroth was rector of Llanfaches from 1611 or 1617. Here, in November 1639, the London preacher Henry Jessey came to help form the first Independent and first Nonconformist congregation in Wales. Its members met in houses and barns, it was nicknamed the ‘Jerusalem of Wales’, and within two years it had branches at Mynydd Islwyn, Cardiff and Swansea. In his will Wroth left three acres of land to the poor of the parish for ever.[[cite:lp-llanfaches-coflein,pt-wroth-dwb]]",
], cy=[
    "## Llanfaches",
    "Roedd Wroth yn rheithor Llanfaches o 1611 neu 1617. Yma, ym mis Tachwedd 1639, daeth y pregethwr Henry Jessey o Lundain i helpu ffurfio’r gynulleidfa Annibynnol gyntaf a’r gynulleidfa Anghydffurfiol gyntaf yng Nghymru. Cyfarfu ei haelodau mewn tai ac ysguboriau, cafodd y llysenw ‘Jerwsalem Cymru’, ac o fewn dwy flynedd roedd ganddi ganghennau ym Mynydd Islwyn, Caerdydd ac Abertawe. Yn ei ewyllys gadawodd Wroth dair erw o dir i dlodion y plwyf am byth.[[cite:lp-llanfaches-coflein,pt-wroth-dwb]]",
])

# ---------------------------------------------------------------- Rhys Prichard
CITES["pxt-pri-ll"] = wp("Llandovery", "Llandovery",
    "The Welsh name Llanymddyfri means the church among the waters, for the town stands between the rivers Tywi and Brân; St Dingat’s church is of the 14th century, Grade II* listed, and one of the largest medieval churches in Carmarthenshire; St Mary’s, Llanfair-ar-y-bryn, is of the 12th century and Grade I listed; the Bank of the Black Ox was founded by a drover at the King’s Head Inn and later became part of Lloyds Bank; the town hall was built in 1857–58; the rugby club, the Drovers, has played since at least 1877.",
    "Ystyr yr enw Llanymddyfri yw’r llan ymhlith y dyfroedd, gan fod y dref rhwng afonydd Tywi a Brân; mae eglwys Sant Dingad o’r 14eg ganrif, yn rhestredig Gradd II*, ac yn un o eglwysi canoloesol mwyaf sir Gaerfyrddin; mae eglwys y Santes Fair, Llanfair-ar-y-bryn, o’r 12fed ganrif ac yn rhestredig Gradd I; sefydlwyd Banc yr Eidion Du gan borthmon yn nhafarn y King’s Head ac yn ddiweddarach daeth yn rhan o Fanc Lloyds; codwyd neuadd y dref yn 1857–58; mae’r clwb rygbi, y Porthmyn, wedi chwarae er o leiaf 1877.")
ADD["rhys-prichard"] = dict(en=[
    "## The church among the waters",
    "Rhys was given the living of Llandovery in 1602. His chapel of St Mary at Llanfair-ar-y-bryn stands on the hill above the town, within a Roman site thought to be the auxiliary fort of Alabum, set up in the 70s AD, and its walls hold fragments of Roman tile; William Williams of Pantycelyn lies in its churchyard. Below it, the castle of Llandovery stands on a rocky outcrop: first a motte and bailey of the early twelfth century, it was lost again and again to the lords of Deheubarth, and Owain Glyndŵr besieged it in 1403.[[cite:tu-prichard-dwb,g03-coflein-llanfair-alabum,lp-llanymddyfri-cadw]]",
    "## A town of drovers",
    "Llanymddyfri was a town of the drovers. The Bank of the Black Ox was founded by David Jones to serve them, and from 1799 to 1848 it had its first office in the rear wing of the King’s Head, an inn of the sixteenth century on the Market Square. In the High Street stands the memorial chapel to William Williams of Pantycelyn, built in 1886–88 by national subscription, whose communion table and chairs were a gift from converts in the Khasi Hills of India.[[cite:g03-cadw-kingshead,g03-cadw-pantycelyn-chapel]]",
], cy=[
    "## Y llan ymhlith y dyfroedd",
    "Cafodd Rhys fywoliaeth Llanymddyfri yn 1602. Saif ei gapel, y Santes Fair yn Llanfair-ar-y-bryn, ar y bryn uwchben y dref, o fewn safle Rhufeinig y credir mai caer gynorthwyol Alabum ydoedd, a sefydlwyd yn y 70au OC, ac mae darnau o deils Rhufeinig yn ei waliau; mae William Williams Pantycelyn yn gorwedd yn ei fynwent. Islaw iddo saif castell Llanymddyfri ar frigiad creigiog: mwnt a beili o ddechrau’r ddeuddegfed ganrif i ddechrau, fe’i collwyd dro ar ôl tro i arglwyddi Deheubarth, a gwarchaeodd Owain Glyndŵr arno yn 1403.[[cite:tu-prichard-dwb,g03-coflein-llanfair-alabum,lp-llanymddyfri-cadw]]",
    "## Tref y porthmyn",
    "Tref y porthmyn oedd Llanymddyfri. Sefydlwyd Banc yr Eidion Du gan David Jones i’w gwasanaethu, ac o 1799 hyd 1848 roedd ei swyddfa gyntaf yn adain gefn y King’s Head, tafarn o’r unfed ganrif ar bymtheg ar y Sgwâr. Yn y Stryd Fawr saif capel coffa William Williams Pantycelyn, a godwyd yn 1886–88 drwy danysgrifiad cenedlaethol, a’i fwrdd cymun a’i gadeiriau’n rhodd gan gredinwyr ym Mryniau Khasi yn India.[[cite:g03-cadw-kingshead,g03-cadw-pantycelyn-chapel]]",
])

# ---------------------------------------------------------------- John Davies of Mallwyd
CITES["pxt-jdm-ma"] = wp("Mallwyd", "Mallwyd",
    "Mallwyd lies in the Dyfi valley on the A470, halfway between Dolgellau and Machynlleth, at the junction with the A458; the church of St Tydecho was by tradition founded in the 6th century, and the present building is of the 14th century; its timber bell tower bears the inscription SOLI DEO SACRUM ANNI CHRISTI MDCXL (1640); fossil bones of large prehistoric mammals hang over its doorways; John Davies was rector from 1604 to 1644 and has a memorial in the church.",
    "Saif Mallwyd yn nyffryn Dyfi ar yr A470, hanner ffordd rhwng Dolgellau a Machynlleth, lle mae’r A458 yn ymuno; yn ôl traddodiad sefydlwyd eglwys Sant Tydecho yn y 6ed ganrif, ac mae’r adeilad presennol o’r 14eg ganrif; ar ei chlochdy pren mae’r arysgrif SOLI DEO SACRUM ANNI CHRISTI MDCXL (1640); mae esgyrn ffosil mamaliaid mawr cynhanesyddol yn hongian uwchben ei drysau; John Davies oedd y rheithor o 1604 hyd 1644 ac mae cofeb iddo yn yr eglwys.")
ADD["john-davies-mallwyd"] = dict(en=[
    "## The church at Mallwyd",
    "John Davies was rector of Mallwyd from about 1604, and of Llan-ym-Mawddwy as well from 1614. He lived at Mallwyd, seldom leaving it in forty years, and there he made his grammar of 1621 and his great dictionary of 1632, its Welsh–Latin part his own work, begun in 1593. He died on 15 May 1644 and was buried at Mallwyd four days later.[[cite:pt-jdm-dwb]]",
], cy=[
    "## Yr eglwys ym Mallwyd",
    "Roedd John Davies yn rheithor Mallwyd o tua 1604, a Llan-ym-Mawddwy hefyd o 1614. Bu’n byw ym Mallwyd, heb ei gadael ond anaml mewn deugain mlynedd, ac yno y lluniodd ei ramadeg yn 1621 a’i eiriadur mawr yn 1632, a’r rhan Gymraeg–Lladin yn waith iddo ef ei hun, a ddechreuwyd yn 1593. Bu farw ar 15 Mai 1644 a’i gladdu ym Mallwyd bedwar diwrnod yn ddiweddarach.[[cite:pt-jdm-dwb]]",
])

# ---------------------------------------------------------------- Thomas Button
CITES["pxt-but-ne"] = wp("Nelson River", "Nelson_River",
    "The Nelson River is 644 km long and drains Lake Winnipeg into Hudson Bay; its mean discharge is 2,370 cubic metres a second and its basin covers 1,072,300 square kilometres; it was named after Robert Nelson, a ship’s master who died there; Port Nelson, near York Factory, is now a ghost town; the river is used for hydroelectric power, as at the Jenpeg station.",
    "Mae afon Nelson yn 644 km o hyd ac yn cario dŵr Llyn Winnipeg i Fae Hudson; mae 2,370 metr ciwbig yr eiliad yn llifo ynddi ar gyfartaledd ac mae ei dalgylch yn 1,072,300 cilometr sgwâr; fe’i henwyd ar ôl Robert Nelson, meistr llong a fu farw yno; mae Port Nelson, ger York Factory, yn wag yn awr; defnyddir yr afon i wneud trydan dŵr, fel yng ngorsaf Jenpeg.")
ADD["thomas-button"] = dict(en=[
    "## The Nelson River",
    "Button reached the river on 15 August 1612, after passing through Hudson Strait and sailing south-west across Hudson Bay. He named the place Port Nelson after the master of his ship the Resolution, whom he buried there, and he named the land New Wales. Three centuries later, in 1912, Nelson was chosen as the port at the end of the Hudson Bay Railway, and buildings went up there, but engineering problems and the First World War meant that the plans were never realised.[[cite:g27-mhs-button,g27-mhs-portnelson]]",
], cy=[
    "## Afon Nelson",
    "Cyrhaeddodd Button yr afon ar 15 Awst 1612, ar ôl mynd drwy Gulfor Hudson a hwylio i’r de-orllewin ar draws Bae Hudson. Enwodd y lle yn Port Nelson ar ôl meistr ei long y Resolution, a gladdodd yno, ac enwodd y tir yn Gymru Newydd. Dair canrif yn ddiweddarach, yn 1912, dewiswyd Nelson yn borthladd ar ben Rheilffordd Bae Hudson, a chodwyd adeiladau yno, ond oherwydd problemau peirianneg a’r Rhyfel Byd Cyntaf ni wireddwyd y cynlluniau.[[cite:g27-mhs-button,g27-mhs-portnelson]]",
])

# ---------------------------------------------------------------- George Herbert
CITES["pxt-her-mc"] = wp("Montgomery Castle", "Montgomery_Castle",
    "The stone castle was begun in the late summer of 1223 on a great rock above the later town, taking the place of an earlier castle at Hen Domen built in 1071–74; by the Treaty of Montgomery in 1267 Henry III granted Llywelyn ap Gruffudd the title Prince of Wales; Lord Herbert of Cherbury held the castle in the Civil War until September 1644; its walls were demolished in June 1649.",
    "Dechreuwyd y castell carreg ar ddiwedd haf 1223 ar graig fawr uwchlaw’r dref ddiweddarach, yn lle castell cynharach yn Hen Domen a godwyd yn 1071–74; trwy Gytundeb Trefaldwyn yn 1267 rhoddodd Harri III y teitl Tywysog Cymru i Lywelyn ap Gruffudd; daliodd yr Arglwydd Herbert o Chirbury y castell yn y Rhyfel Cartref hyd fis Medi 1644; dymchwelwyd ei furiau ym mis Mehefin 1649.")
ADD["george-herbert"] = dict(en=[
    "## Montgomery Castle",
    "The castle of the Herberts stands on a steep crag above the town. It was begun around 1223 on the orders of Henry III, to answer the growing power of Llywelyn ap Iorwerth, and it replaced a wooden fort nearby called Hen Domen. It held out against Llywelyn in 1228 and 1231 and against his son Dafydd in 1245. In the autumn of 1267, at the ford of Montgomery, Llywelyn ap Gruffudd did homage as Prince of Wales under the Treaty of Montgomery, a remarkable triumph for him. In 1644 the castle surrendered to Parliament, and a great battle was fought beneath it; in 1649 it was pulled down.[[cite:g02-cadw-montgomery,g07-lloyd-montgomery,bt4-phillips1]]",
], cy=[
    "## Castell Trefaldwyn",
    "Saif castell yr Herbertiaid ar glogwyn serth uwchben y dref. Fe’i dechreuwyd tua 1223 ar orchymyn Harri III, i ateb grym cynyddol Llywelyn ap Iorwerth, a daeth yn lle caer bren gerllaw o’r enw Hen Domen. Safodd yn erbyn Llywelyn yn 1228 a 1231 ac yn erbyn ei fab Dafydd yn 1245. Yn hydref 1267, wrth Ryd Chwima, rhyd Trefaldwyn, talodd Llywelyn ap Gruffudd wrogaeth fel Tywysog Cymru dan Gytundeb Trefaldwyn, buddugoliaeth ryfeddol iddo. Yn 1644 ildiodd y castell i’r Senedd, ac ymladdwyd brwydr fawr islaw iddo; yn 1649 fe’i tynnwyd i lawr.[[cite:g02-cadw-montgomery,g07-lloyd-montgomery,bt4-phillips1]]",
])

# ---------------------------------------------------------------- Morgan Llwyd
ADD["morgan-llwyd"] = dict(en=[
    "## Cynfal Fawr",
    "Morgan was born at Cynfal, in the parish of Maentwrog, the home of the soldier and bard Huw Llwyd, who is thought to have built the present house of Cynfal Fawr. Huw had fought in France and Holland in a Welsh regiment raised against the armies of Spain, and he wrote poems in both the strict and the free metres.[[cite:g27-dwb-huwllwyd,pt-mllwyd-dwb]]",
], cy=[
    "## Cynfal Fawr",
    "Ganed Morgan yng Nghynfal, ym mhlwyf Maentwrog, cartref y milwr a’r bardd Huw Llwyd, y credir iddo godi tŷ presennol Cynfal Fawr. Roedd Huw wedi ymladd yn Ffrainc a’r Iseldiroedd mewn catrawd Gymreig a godwyd yn erbyn byddinoedd Sbaen, ac ysgrifennodd gerddi yn y mesurau caeth a rhydd.[[cite:g27-dwb-huwllwyd,pt-mllwyd-dwb]]",
])

# ---------------------------------------------------------------- Henry Vaughan
CITES["pxt-vau-tc"] = wp("Tretower Court", "Tretower_Court",
    "Tretower Court, near Crickhowell, is a medieval fortified manor house and a very rare example of its type; its north range dates from as early as 1300 and had a hall open to its high roof; about 1450 Sir William Herbert, Earl of Pembroke, gave the property to his half-brother Sir Roger Vaughan, who added a new range that roughly doubled the accommodation; in the last quarter of the 15th century Sir Thomas Vaughan added a battlemented wall, wall walks and a gatehouse; Charles Vaughan added cellars and a new stair about 1630; the Court was the meeting point for the Welsh longbowmen who served at Agincourt; it was sold in 1783; in 1929 the Brecknock Society appealed for it to be bought for the nation, and it was restored in the 1930s; it is in the care of Cadw.",
    "Mae Llys Tre-tŵr, ger Crucywel, yn faenordy caerog canoloesol ac yn enghraifft brin iawn o’i fath; mae ei res ogleddol mor gynnar â 1300 ac roedd ynddi neuadd yn agored i’r to uchel; tua 1450 rhoddodd Syr William Herbert, Iarll Penfro, yr eiddo i’w hanner brawd Syr Roger Vaughan, a ychwanegodd res newydd a ddyblodd y llety fwy neu lai; yn chwarter olaf y 15fed ganrif ychwanegodd Syr Thomas Vaughan fur â bylchfuriau, rhodfeydd ar y mur a phorthdy; ychwanegodd Charles Vaughan seleri a grisiau newydd tua 1630; yno y cyfarfu’r saethwyr bwa hir Cymreig a wasanaethodd yn Agincourt; fe’i gwerthwyd yn 1783; yn 1929 apeliodd Cymdeithas Brycheiniog am ei brynu i’r genedl, ac fe’i hadferwyd yn y 1930au; mae yng ngofal Cadw.")
ADD["henry-vaughan"] = dict(en=[
    "## Tretower Court",
    "His family’s house of Tretower Court, near Crickhowell, is a fortified manor that took over from Tretower Castle as a home from about 1300. About 1450 Sir William Herbert gave Tretower to his elder half-brother Sir Roger Vaughan, who probably built the court, with a great hall, solar and kitchen in its west range, and the timber of the hall roof was felled in the winters of 1454–55 and 1455–56. Sir Thomas Vaughan added the battlemented gatehouse about 1480. A painted cloth behind the high table shows scenes from the Vaughans’ lives, from Agincourt in 1415 to the siege of Harlech in 1468.[[cite:lp-tretower-coflein,hh-tret-gatehouse,hh-tret-cadw,pt-vaughan-dwb]]",
    "## Saved for the nation",
    "The Vaughans left Tretower Court soon after 1700. It was sold in 1783 and became a farm, and under tenant farmers its rooms became a home for pigs. It was bought for the nation in 1934, and after four decades of care and a great restoration in 2010 its west range is furnished as it was in the 1460s. Cadw cares for it today.[[cite:hh-tret-cadw,hh-tret-gatehouse]]",
], cy=[
    "## Llys Tre-tŵr",
    "Mae tŷ ei deulu, Llys Tretŵr, ger Crucywel, yn faenor gaerog a ddaeth yn gartref yn lle Castell Tretŵr o tua 1300. Tua 1450 rhoddodd Syr William Herbert Dretŵr i’w hanner brawd hŷn Syr Roger Vaughan, a gododd y llys yn ôl pob tebyg, gyda neuadd fawr, ystafell solar a chegin yn ei res orllewinol, a thorrwyd coed to’r neuadd yng ngaeafau 1454–55 a 1455–56. Ychwanegodd Syr Thomas Vaughan y porthdy â bylchfuriau tua 1480. Mae lliain wedi’i baentio y tu ôl i’r bwrdd uchel yn dangos golygfeydd o fywydau’r Fychaniaid, o Agincourt yn 1415 i warchae Harlech yn 1468.[[cite:lp-tretower-coflein,hh-tret-gatehouse,hh-tret-cadw,pt-vaughan-dwb]]",
    "## Wedi’i achub i’r genedl",
    "Gadawodd y Fychaniaid Lys Tretŵr yn fuan ar ôl 1700. Fe’i gwerthwyd yn 1783 a daeth yn fferm, a than ffermwyr tenant aeth ei ystafelloedd yn gartref i foch. Fe’i prynwyd i’r genedl yn 1934, ac ar ôl pedwar degawd o ofal ac adferiad mawr yn 2010 mae ei res orllewinol wedi’i dodrefnu fel yr oedd yn y 1460au. Cadw sy’n gofalu amdano heddiw.[[cite:hh-tret-cadw,hh-tret-gatehouse]]",
])

# ---------------------------------------------------------------- John ap John
CITES["pxt-apj-ru"] = wp("Ruabon", "Ruabon",
    "Ruabon, in Welsh Rhiwabon, takes its name from St Mabon; near it is the Gardden, an Iron Age hillfort; both Offa’s Dyke and Wat’s Dyke run through the district; its clay and terracotta works earned it the name Terracottapolis; its church of St Mary is Grade I listed.",
    "Mae Rhiwabon yn cael ei enw o Sant Mabon; gerllaw mae’r Gardden, bryngaer o Oes yr Haearn; mae Clawdd Offa a Chlawdd Wat yn rhedeg drwy’r ardal; enillodd ei gweithfeydd clai a theracota yr enw Terracottapolis iddi; mae eglwys y Santes Fair yn adeilad rhestredig Gradd I.")
ADD["john-ap-john"] = dict(en=[
    "## Rhiwabon",
    "His home parish of Ruabon, Rhiwabon in Welsh, grew up between the two great dykes, with Offa’s Dyke to the west and Wat’s Dyke to the east. Its name, written Rywnabon in 1291, means Mabon’s hill, and its near-circular churchyard suggests an early llan. The church of St Mary is of the fourteenth century, with a fifteenth-century wall painting of the Seven Works of Mercy, and the Old Grammar School dates from 1618. In later centuries the mines of ironstone and coal made the parish important.[[cite:g24-cpat-ruabon,g24-lewis-ruabon]]",
], cy=[
    "## Rhiwabon",
    "Tyfodd ei blwyf genedigol, Rhiwabon, rhwng y ddau glawdd mawr, gyda Chlawdd Offa i’r gorllewin a Chlawdd Wat i’r dwyrain. Mae ei enw, a ysgrifennwyd Rywnabon yn 1291, yn golygu rhiw Mabon, ac mae’r fynwent bron yn grwn yn awgrymu llan gynnar. Mae eglwys y Santes Fair o’r bedwaredd ganrif ar ddeg, gyda phaentiad wal o’r bymthegfed ganrif o Saith Gweithred Trugaredd, ac mae’r Hen Ysgol Ramadeg yn dyddio o 1618. Mewn canrifoedd diweddarach daeth y plwyf yn bwysig oherwydd ei byllau mwyn haearn a glo.[[cite:g24-cpat-ruabon,g24-lewis-ruabon]]",
])

# ---------------------------------------------------------------- Isaac Carter
CITES["pxt-car-ne"] = wp("Newcastle Emlyn", "Newcastle_Emlyn",
    "Adpar, north of the River Teifi in Ceredigion, forms part of the built-up area of Newcastle Emlyn; it was formerly called Trefhedyn and was historically a borough in its own right; the town grew around its 13th-century castle, first mentioned in Brut y Tywysogion in 1215, when it was seized by Llywelyn the Great, and captured by Owain Glyndŵr in 1403; Cawdor Hall was completed in 1892; the former co-operative creamery was reopened in 1932 to make cheese; the town’s attractions include the National Woollen Museum.",
    "Mae Adpar, i’r gogledd o afon Teifi yng Ngheredigion, yn rhan o dref Castellnewydd Emlyn; Trefhedyn oedd ei hen enw, a bu’n fwrdeistref yn ei hawl ei hun; tyfodd y dref o gwmpas ei chastell o’r 13eg ganrif, a enwir gyntaf ym Mrut y Tywysogion yn 1215, pan gipiwyd ef gan Lywelyn Fawr, ac a gipiwyd gan Owain Glyndŵr yn 1403; cwblhawyd Neuadd Cawdor yn 1892; ailagorwyd yr hen hufenfa gydweithredol yn 1932 i wneud caws; ymhlith atyniadau’r dref mae Amgueddfa Wlân Cymru.")
CITES["pxt-car-cm"] = wp("Carmarthen", "Carmarthen",
    "Carmarthen claims to be the oldest town in Wales; the Romans built the fort of Moridunum there about AD 75; its Roman amphitheatre, one of seven known in Britain, was excavated in 1968; the Black Book of Carmarthen, of about 1250, is associated with the town’s priory; William Spurrell set up his press in the town in 1840.",
    "Mae Caerfyrddin yn hawlio mai hi yw tref hynaf Cymru; codwyd caer Moridunum yno gan y Rhufeiniaid tua 75 OC; cloddiwyd ei hamffitheatr Rufeinig, un o saith y gwyddys amdanynt ym Mhrydain, yn 1968; cysylltir Llyfr Du Caerfyrddin, o tua 1250, â phriordy’r dref; sefydlodd William Spurrell ei wasg yn y dref yn 1840.")
CITES["pxt-car-sp"] = wp("St Peter’s Church, Carmarthen", "St_Peter%27s_Church,_Carmarthen",
    "St Peter’s dates from at least the 14th century and is the oldest surviving building in Carmarthen; it lies within the site of Roman Moridunum, inside the presumed west gate; it is the largest church in the Diocese of St Davids, 170 feet long inside, and is Grade I listed; four of the eight bells in its tower were cast by Abraham Rudhall of Gloucester in 1722; the tomb of Rhys ap Thomas is in the church.",
    "Mae eglwys San Pedr yn dyddio o’r 14eg ganrif o leiaf a hi yw’r adeilad hynaf sydd wedi goroesi yng Nghaerfyrddin; saif o fewn safle Moridunum Rufeinig, y tu mewn i’r porth gorllewinol tybiedig; hi yw eglwys fwyaf Esgobaeth Tyddewi, 170 troedfedd o hyd y tu mewn, ac mae’n rhestredig Gradd I; castiwyd pedair o’r wyth cloch yn ei thŵr gan Abraham Rudhall o Gaerloyw yn 1722; mae beddrod Rhys ap Thomas yn yr eglwys.")
ADD["isaac-carter"] = dict(en=[
    "## Adpar and Newcastle Emlyn",
    "Adpar, where the first press stood in 1718, was also called Trefhedyn, in the parish of Llandyfrïog in Cardiganshire, beside Newcastle Emlyn. Owain Glyndŵr took the castle of Newcastle Emlyn in July 1403, and the town hall and market, built on the old market place at the heart of the town, are dated 1892.[[cite:pt-carter-dwb,gl-ogs-1403,g03-cadw-nce-townhall]]",
    "## Carmarthen",
    "Carmarthen, where Carter worked from about 1725, lays claim to being the oldest town in Wales. It has its roots in the Roman fort of Moridunum, built in AD 75, and digs have revealed its civic buildings and an amphitheatre. Welsh tradition says that Myrddin gave the town its name, Caerfyrddin, and the Black Book of Carmarthen was written by one scribe before and about the year 1250.[[cite:g03-coflein-carmarthen,nlw-black,pt-carter-dwb]]",
    "## St Peter’s",
    "The church of St Peter, where Carter was buried on 4 May 1741, is recorded from the twelfth century, and its nave and chancel may be of the thirteenth or fourteenth. It is listed Grade I as a great medieval church with a landmark tower and an outstanding collection of monuments, and the tomb of Sir Rhys ap Thomas, moved here from the friary after the Dissolution, lies in its south aisle with his effigy in armour.[[cite:g03-cadw-stpeter-carm,rv-carter-dwb]]",
], cy=[
    "## Adpar a Chastellnewydd Emlyn",
    "Gelwid Adpar, lle safai’r wasg gyntaf yn 1718, hefyd yn Drefhedyn, ym mhlwyf Llandyfrïog yng Ngheredigion, wrth ymyl Castellnewydd Emlyn. Cipiodd Owain Glyndŵr gastell Castellnewydd Emlyn ym mis Gorffennaf 1403, ac mae neuadd y dref a’r farchnad, a godwyd ar yr hen faes marchnad yng nghanol y dref, wedi’u dyddio 1892.[[cite:pt-carter-dwb,gl-ogs-1403,g03-cadw-nce-townhall]]",
    "## Caerfyrddin",
    "Mae Caerfyrddin, lle bu Carter yn gweithio o tua 1725, yn honni mai hi yw tref hynaf Cymru. Mae ei gwreiddiau yng nghaer Rufeinig Moridunum, a godwyd yn 75 OC, ac mae cloddio wedi datgelu ei hadeiladau dinesig ac amffitheatr. Yn ôl traddodiad Cymreig Myrddin a roddodd ei henw i’r dref, Caerfyrddin, ac ysgrifennwyd Llyfr Du Caerfyrddin gan un copïydd cyn ac oddeutu’r flwyddyn 1250.[[cite:g03-coflein-carmarthen,nlw-black,pt-carter-dwb]]",
    "## Eglwys San Pedr",
    "Cofnodir eglwys San Pedr, lle claddwyd Carter ar 4 Mai 1741, o’r ddeuddegfed ganrif, ac efallai fod ei chorff a’i changell o’r drydedd neu’r bedwaredd ganrif ar ddeg. Mae wedi’i rhestru’n Radd I fel eglwys ganoloesol fawr â thŵr amlwg a chasgliad rhagorol o gofebion, ac mae beddrod Syr Rhys ap Thomas, a symudwyd yma o’r brodordy ar ôl y Diddymiad, yn ei heil ddeheuol gyda’i ddelw mewn arfwisg.[[cite:g03-cadw-stpeter-carm,rv-carter-dwb]]",
])

# ---------------------------------------------------------------- Ellis Wynne
CITES["pxt-wyn-ta"] = wp("Talsarnau", "Talsarnau",
    "Talsarnau lies on the A496 coastal road between Maentwrog and Harlech; south of the village on the Harlech road is Glyn Cywarch, a former home of the Wynn family; the present house was built c. 1616 by William and Katherine Wynn and is Grade II* listed, and its gardens are also Grade II* on the Cadw/ICOMOS Register of Parks and Gardens.",
    "Saif Talsarnau ar yr A496, ffordd yr arfordir rhwng Maentwrog a Harlech; i’r de o’r pentref ar ffordd Harlech mae Glyn Cywarch, hen gartref teulu’r Wynniaid; codwyd y tŷ presennol tua 1616 gan William a Katherine Wynn ac mae’n rhestredig Gradd II*, ac mae ei erddi hefyd yn Radd II* ar Gofrestr Parciau a Gerddi Cadw/ICOMOS.")
CITES["pxt-wyn-lf"] = wp("Llanfair, Gwynedd", "Llanfair,_Gwynedd",
    "Llanfair lies in Ardudwy, east of the A496 between Llanbedr and Harlech, and the community includes Llandanwg and Pensarn; its parish church of St Mary dates from the 12th century, was restored in the 19th century and is Grade II* listed; the Chwarel Hen slate quarry, worked in the 19th and early 20th centuries, is close to the village and open to the public.",
    "Saif Llanfair yn Ardudwy, i’r dwyrain o’r A496 rhwng Llanbedr a Harlech, ac mae’r gymuned yn cynnwys Llandanwg a Phensarn; mae eglwys y plwyf, eglwys y Santes Fair, yn dyddio o’r 12fed ganrif, fe’i hadferwyd yn y 19eg ganrif ac mae’n rhestredig Gradd II*; mae chwarel lechi Chwarel Hen, a weithiwyd yn y 19eg ganrif a dechrau’r 20fed, yn agos at y pentref ac yn agored i’r cyhoedd.")
ADD["ellis-wynne"] = dict(en=[
    "## Glyn Cywarch",
    "The Lasynys lies near Harlech, in the parish of Llandanwg. Ellis’s father, Edward Wynne, came of the well-known family of Glyn Cywarch, and it was his mother who had inherited the Lasynys itself. Ellis married twice, and with his second wife, Lowry Lloyd of Hafod Lwyfog in Beddgelert, he had nine children.[[cite:pt-wynne-dwb,g12-dwb-wynne]]",
    "## A copyist",
    "Ellis was a man of learning as well as a writer of genius. In 1701 he published Rheol Buchedd Sanctaidd, a Welsh translation of Jeremy Taylor’s Holy Living, and in 1710 he edited the Welsh Book of Common Prayer, in which appeared his best-known hymn, ‘Myfi yw’r Adgyfodiad Mawr’. More of his hymns, and two carols for the plygain, were published by his son Edward in 1755.[[cite:pt-wynne-dwb]]",
    "## St Mary’s, Llanfair",
    "Ellis served first as incumbent of Llandanwg with Llanbedr, from 1 January 1705, and in 1706 he wrote that he and his parishioners were ‘extreamly desirous of a Chappell again at Harlech’. From July 1711 until his death he was incumbent of Llanfair, near Harlech, and when he died on 13 July 1734 he was buried under the altar of its church.[[cite:pt-wynne-dwb,g12-dwb-wynne]]",
], cy=[
    "## Glyn Cywarch",
    "Mae’r Lasynys ger Harlech, ym mhlwyf Llandanwg. Roedd Edward Wynne, tad Ellis, o deulu adnabyddus Glyn Cywarch, a’i fam oedd wedi etifeddu’r Lasynys ei hun. Priododd Ellis ddwywaith, a chyda’i ail wraig, Lowri Llwyd o Hafod Lwyfog ym Meddgelert, cafodd naw o blant.[[cite:pt-wynne-dwb,g12-dwb-wynne]]",
    "## Copïwr",
    "Roedd Ellis yn ŵr dysgedig yn ogystal ag yn awdur athrylithgar. Yn 1701 cyhoeddodd Rheol Buchedd Sanctaidd, cyfieithiad Cymraeg o Holy Living Jeremy Taylor, ac yn 1710 golygodd y Llyfr Gweddi Gyffredin Cymraeg, lle yr ymddangosodd ei emyn enwocaf, ‘Myfi yw’r Adgyfodiad Mawr’. Cyhoeddwyd rhagor o’i emynau, a dwy garol blygain, gan ei fab Edward yn 1755.[[cite:pt-wynne-dwb]]",
    "## Eglwys y Santes Fair, Llanfair",
    "Gwasanaethodd Ellis yn gyntaf yn beriglor Llandanwg gyda Llanbedr, o 1 Ionawr 1705, ac yn 1706 ysgrifennodd fod ei blwyfolion ac yntau’n ‘extreamly desirous of a Chappell again at Harlech’. O fis Gorffennaf 1711 hyd ei farw bu’n beriglor Llanfair, ger Harlech, a phan fu farw ar 13 Gorffennaf 1734 fe’i claddwyd dan allor ei heglwys.[[cite:pt-wynne-dwb,g12-dwb-wynne]]",
])

# ---------------------------------------------------------------- Barti Ddu
CITES["pxt-bar-ln"] = wp("Little Newcastle", "Little_Newcastle",
    "Little Newcastle, in Welsh Casnewydd-bach, is a village and parish in the community of Puncheston, Pembrokeshire; a map of 1578 shows the parish as Newcastle; Bartholomew Roberts was born in the village in 1682, and there is a monument to him on the green; St Peter’s church has medieval origins, was heavily restored in 1870 and is notable for modern stained glass windows commissioned from 1990 onwards.",
    "Pentref a phlwyf yng nghymuned Cas-mael, sir Benfro, yw Casnewydd-bach; mae map o 1578 yn dangos y plwyf fel Newcastle; ganed Bartholomew Roberts yn y pentref yn 1682, ac mae cofeb iddo ar y lawnt; mae gwreiddiau canoloesol i eglwys San Pedr, fe’i hadferwyd yn helaeth yn 1870 ac mae’n nodedig am ffenestri gwydr lliw modern a gomisiynwyd o 1990 ymlaen.")
CITES["pxt-bar-tr"] = wp("Trepassey", "Trepassey",
    "Trepassey is a small fishing community on Trepassey Bay, at the south-eastern corner of the Avalon Peninsula in Newfoundland; Jacques Cartier passed through in 1536, and Portuguese explorers called it Rio das Rosas, the River of Roses; Bartholomew Roberts arrived there on 21 June 1720; on 28 June 1928 Amelia Earhart left Trepassey as a passenger aboard the Friendship and became the first woman to fly across the Atlantic.",
    "Cymuned bysgota fechan ar Fae Trepassey yw Trepassey, yng nghornel de-ddwyreiniol Penrhyn Avalon yn Newfoundland; aeth Jacques Cartier drwyddi yn 1536, a’i henw gan fforwyr Portiwgal oedd Rio das Rosas, Afon y Rhosod; cyrhaeddodd Bartholomew Roberts yno ar 21 Mehefin 1720; ar 28 Mehefin 1928 gadawodd Amelia Earhart Trepassey yn deithiwr ar y Friendship a hi oedd y fenyw gyntaf i hedfan ar draws yr Iwerydd.")
ADD["barti-ddu"] = dict(en=[
    "## Casnewydd Bach",
    "His village of Casnewydd Bach, Little Newcastle, near Fishguard, remembers him with a stone memorial. Barti was born there in 1682, and he is believed to have been the most successful pirate of all, taking more than 400 ships.[[cite:g36-wo-barti]]",
    "## Newfoundland",
    "In 1720 he sailed into a harbour in Newfoundland, and the crews of more than twenty ships there fled and left them to him. Newfoundland has another link with south-west Wales (Dyfed): in 1928 Amelia Earhart flew from there in the seaplane Friendship, and twenty hours later came down on the water at Burry Port, the first woman ever to fly across the Atlantic.[[cite:g12-wo-barti,g03-bbc-earhart]]",
], cy=[
    "## Casnewydd Bach",
    "Mae ei bentref, Casnewydd Bach, ger Abergwaun, yn ei gofio â chofeb garreg. Ganed Barti yno yn 1682, a chredir mai ef oedd y môr-leidr mwyaf llwyddiannus oll, gan gipio dros 400 o longau.[[cite:g36-wo-barti]]",
    "## Newfoundland",
    "Yn 1720 hwyliodd i mewn i harbwr yn Newfoundland, a ffodd criwiau dros ugain o longau oedd yno gan eu gadael iddo. Mae gan Newfoundland gysylltiad arall â de-orllewin Cymru (Dyfed): yn 1928 hedfanodd Amelia Earhart oddi yno yn yr awyren fôr Friendship, ac ugain awr yn ddiweddarach disgynnodd ar y dŵr ym Mhorth Tywyn, y fenyw gyntaf erioed i hedfan ar draws yr Iwerydd.[[cite:g12-wo-barti,g03-bbc-earhart]]",
])

# ---------------------------------------------------------------- Theophilus Evans
CITES["pxt-the-lw"] = wp("Llanwrtyd Wells", "Llanwrtyd_Wells",
    "Llanwrtyd Wells, on the River Irfon, grew into a spa town after Theophilus Evans’s discovery of the healing water; its spring is known as Ffynnon Ddrewllyd, the Stinking Well; the Belle Vue Hotel dates from 1843; the town is known today for bog snorkelling and the Man versus Horse race.",
    "Tyfodd Llanwrtyd, ar afon Irfon, yn dref ffynhonnau ar ôl i Theophilus Evans ddarganfod y dŵr iachusol; gelwir ei ffynnon yn Ffynnon Ddrewllyd; mae Gwesty’r Belle Vue yn dyddio o 1843; mae’r dref yn adnabyddus heddiw am snorclo mewn cors a’r ras Dyn yn erbyn Ceffyl.")
ADD["theophilus-evans"] = dict(en=[
    "## Llanwrtyd Wells",
    "Llanwrtyd grew into a spa town, and Theophilus himself is said to have found the virtue of its waters. From 1738 he held Llangamarch, joined with Llanwrtyd and Abergwesyn, and his curate there until 1743 was William Williams of Pantycelyn, the chief hymn-writer of the Methodist awakening.[[cite:rv-theo-dwb,pt-theo-dwb,g12-dwb-pantycelyn]]",
], cy=[
    "## Llanwrtyd",
    "Tyfodd Llanwrtyd yn dref ffynhonnau, a dywedir mai Theophilus ei hun a ddarganfu rinwedd ei dyfroedd. O 1738 daliai Langamarch, ynghyd â Llanwrtyd ac Abergwesyn, a’i gurad yno hyd 1743 oedd William Williams Pantycelyn, prif emynydd y diwygiad Methodistaidd.[[cite:rv-theo-dwb,pt-theo-dwb,g12-dwb-pantycelyn]]",
])

# ---------------------------------------------------------------- Lewis Morris
ADD["lewis-morris"] = dict(en=[
    "## The earliest natives",
    "Lewis’s brother Richard was the first president of the Cymmrodorion, from its founding in London in 1751 until his death in 1779, and Lewis probably devised its name, from cyn-frodorion, the earliest natives. The society was revived in 1820 and again in 1873, its meetings helped bring about the National Library and the National Museum, and it published the Dictionary of Welsh Biography.[[cite:g12-cymm-history]]",
], cy=[
    "## Y brodorion cyntaf",
    "Richard, brawd Lewis, oedd llywydd cyntaf y Cymmrodorion, o’i sefydlu yn Llundain yn 1751 hyd ei farw yn 1779, ac mae’n debyg mai Lewis a ddyfeisiodd ei henw, o cyn-frodorion, y brodorion cyntaf. Adfywiwyd y gymdeithas yn 1820 ac eto yn 1873, helpodd ei chyfarfodydd i esgor ar y Llyfrgell Genedlaethol a’r Amgueddfa Genedlaethol, a chyhoeddodd y Bywgraffiadur Cymreig.[[cite:g12-cymm-history]]",
])

# ---------------------------------------------------------------- Daniel Rowland
CITES["pxt-row-lg"] = wp("Llangeitho", "Llangeitho",
    "Llangeitho lies on the upper River Aeron, about four miles west of Tregaron; the church of St Ceitho stands across the river to the north of the village on an ancient site and was wholly rebuilt in 1821; St Ceitho’s Spring is said to be cool in summer and tepid in winter; Daniel Rowland is buried in the village, where a memorial column to him remains; a Calvinistic Methodist school was founded in the village in 1821; Cwrt Mawr, about 1.5 miles north, was the home of J. H. Davies (1871–1926), who built the Cwrtmawr manuscripts collection, now in the National Library of Wales.",
    "Saif Llangeitho ar afon Aeron uchaf, tua phedair milltir i’r gorllewin o Dregaron; mae eglwys Sant Ceitho dros yr afon i’r gogledd o’r pentref ar safle hynafol ac fe’i hailadeiladwyd yn llwyr yn 1821; dywedir bod Ffynnon Geitho yn oer yn yr haf ac yn llugoer yn y gaeaf; claddwyd Daniel Rowland yn y pentref, lle mae colofn goffa iddo o hyd; sefydlwyd ysgol gan y Methodistiaid Calfinaidd yn y pentref yn 1821; Cwrt Mawr, tua milltir a hanner i’r gogledd, oedd cartref J. H. Davies (1871–1926), a gasglodd lawysgrifau Cwrtmawr, sydd yn awr yn y Llyfrgell Genedlaethol.")
ADD["daniel-rowland"] = dict(en=[
    "## Llangeitho today",
    "Daniel’s father held the living of Nantcwnlle and Llangeitho, and Daniel became curate there to his brother John. Under him Llangeitho became the centre of Welsh Methodism, with thousands gathering on communion Sundays. He was put out of his curacy about 1763, but the people still came, and when he died on 16 October 1790 he was buried at Llangeitho.[[cite:pt-rowland-dwb,ag-dwb-rowland]]",
    "## Cwrt Mawr",
    "Cwrt Mawr, near Llangeitho, was the birthplace in 1873 of Annie Jane Hughes Griffiths, one of ten children. In 1924 she and three companions carried to America, in an oak chest, the peace petition of 390,296 women of Wales, calling on the women of America to press their country to join the League of Nations, and they met President Calvin Coolidge at the White House.[[cite:pm-ahg-dwb,ma-petition-dwb]]",
], cy=[
    "## Llangeitho heddiw",
    "Daliai tad Daniel fywoliaeth Nantcwnlle a Llangeitho, a daeth Daniel yn gurad yno i’w frawd John. Dan ei weinidogaeth daeth Llangeitho yn ganolfan Methodistiaeth Cymru, gyda miloedd yn ymgynnull ar Suliau cymun. Fe’i bwriwyd o’i guradiaeth tua 1763, ond daliodd y bobl i ddod, a phan fu farw ar 16 Hydref 1790 fe’i claddwyd yn Llangeitho.[[cite:pt-rowland-dwb,ag-dwb-rowland]]",
    "## Cwrt Mawr",
    "Yng Nghwrt Mawr, ger Llangeitho, y ganed Annie Jane Hughes Griffiths yn 1873, un o ddeg o blant. Yn 1924 cariodd hi a thair cydymaith i America, mewn cist dderw, ddeiseb heddwch 390,296 o fenywod Cymru, yn galw ar fenywod America i bwyso ar eu gwlad i ymuno â Chynghrair y Cenhedloedd, a chawsant gwrdd â’r Arlywydd Calvin Coolidge yn y Tŷ Gwyn.[[cite:pm-ahg-dwb,ma-petition-dwb]]",
])
