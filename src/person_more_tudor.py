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
    "The great church Gruffydd served as canon is the cathedral of Milan, begun in 1386 and so long in the building that its last doorway was only opened on 6 January 1965. It is the largest church in Italy, about 158 metres long, built of marble from Candoglia and crowned with 135 spires, and it can hold some 40,000 people. His master Carlo Borromeo consecrated it in 1577.[[cite:pxt-grb-mi,pt-grobert-dwb]]",
], cy=[
    "## Eglwys gadeiriol Milan",
    "Yr eglwys fawr y bu Gruffydd yn ganon ynddi yw eglwys gadeiriol Milan, a ddechreuwyd yn 1386 ac a fu cyhyd yn cael ei hadeiladu fel na agorwyd ei drws olaf tan 6 Ionawr 1965. Hi yw eglwys fwyaf yr Eidal, tua 158 metr o hyd, wedi’i chodi o farmor Candoglia a’i choroni â 135 o feindyrau, a gall ddal tua 40,000 o bobl. Ei feistr, Carlo Borromeo, a’i cysegrodd yn 1577.[[cite:pxt-grb-mi,pt-grobert-dwb]]",
])

# ---------------------------------------------------------------- Richard Gwyn
CITES["pxt-gwy-ll"] = wp("Llanidloes", "Llanidloes",
    "Llanidloes is the first town on the River Severn; its Old Market Hall, built about 1600, where the assizes were held about 1605, is the only surviving building of its kind in Wales; John Wesley preached from a stone there in 1748; the arcade of St Idloes’ church came from Abbey Cwmhir.",
    "Llanidloes yw’r dref gyntaf ar afon Hafren; ei Hen Neuadd Farchnad, a godwyd tua 1600, lle cynhaliwyd y brawdlys tua 1605, yw’r unig adeilad o’i fath sydd wedi goroesi yng Nghymru; pregethodd John Wesley oddi ar garreg yno yn 1748; daeth arcêd eglwys Sant Idloes o Abaty Cwm-hir.")
ADD["richard-gwyn"] = dict(en=[
    "## Llanidloes",
    "Richard’s home town is the first town on the River Severn. At its heart stands the Old Market Hall, built about 1600, where the assizes were held about 1605; it is the only building of its kind left standing in Wales. John Wesley preached from a stone there in 1748, and the arcade of the church of St Idloes was brought to the town from the abbey of Cwm-hir.[[cite:pxt-gwy-ll]]",
], cy=[
    "## Llanidloes",
    "Tref enedigol Richard yw’r dref gyntaf ar afon Hafren. Yn ei chanol saif yr Hen Neuadd Farchnad, a godwyd tua 1600, lle cynhaliwyd y brawdlys tua 1605; hi yw’r unig adeilad o’i fath sy’n sefyll o hyd yng Nghymru. Pregethodd John Wesley oddi ar garreg yno yn 1748, a daethpwyd ag arcêd eglwys Sant Idloes i’r dref o abaty Cwm-hir.[[cite:pxt-gwy-ll]]",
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
    "Maentwrog lies in the Vale of Ffestiniog beside the River Dwyryd, on the old Roman road of Sarn Helen, and its church is dedicated to Twrog, a British saint of the fifth and sixth centuries. Above the village stands Plas Tan y Bwlch, rebuilt in the nineteenth century by the Oakeley family and now the study centre of the Snowdonia National Park, and since 1928 the village’s hydro-electric power station has made electricity with water from Llyn Trawsfynydd.[[cite:pxt-pry-mt]]",
    "## His neighbour at Cynfal",
    "One of his neighbours in the parish was the soldier, physician and bard Huw Llwyd of Cynfal Fawr, who outlived him. Huw was famous for his poems on hunting, the fox and the hound, and two poems to the fox have been attributed to Edmwnd Prys as well.[[cite:pxt-huw-ll]]",
], cy=[
    "## Maentwrog",
    "Saif Maentwrog yn Nyffryn Ffestiniog wrth afon Dwyryd, ar hen ffordd Rufeinig Sarn Helen, a chysegrwyd ei eglwys i Dwrog, sant o’r Brythoniaid yn y bumed a’r chweched ganrif. Uwchlaw’r pentref saif Plas Tan y Bwlch, a ailadeiladwyd yn y bedwaredd ganrif ar bymtheg gan deulu Oakeley ac sy’n awr yn ganolfan astudio Parc Cenedlaethol Eryri, ac er 1928 mae gorsaf drydan dŵr y pentref wedi gwneud trydan â dŵr o Lyn Trawsfynydd.[[cite:pxt-pry-mt]]",
    "## Ei gymydog yng Nghynfal",
    "Un o’i gymdogion yn y plwyf oedd y milwr, y meddyg a’r bardd Huw Llwyd o Gynfal Fawr, a’i goroesodd. Roedd Huw yn enwog am ei gerddi am hela, am y llwynog ac am y cŵn, a phriodolwyd dwy gerdd i’r llwynog i Edmwnd Prys hefyd.[[cite:pxt-huw-ll]]",
])

# ---------------------------------------------------------------- Hugh Myddelton
CITES["pxt-myd-nr"] = wp("New River (England)", "New_River_(England)",
    "The New River was opened on 29 September 1613; its water comes from the Chadwell and Amwell springs near Ware; it falls only about 5 inches per mile; in 1612 King James I took a half share in the venture; today it carries about 220 million litres of water a day, around 8 per cent of London’s use; the New River Path follows it for 28 miles.",
    "Agorwyd yr Afon Newydd ar 29 Medi 1613; daw ei dŵr o ffynhonnau Chadwell ac Amwell ger Ware; mae’n disgyn tua 5 modfedd y filltir yn unig; yn 1612 cymerodd y Brenin Iago I hanner y cyfranddaliadau yn y fenter; heddiw mae’n cario tua 220 miliwn litr o ddŵr y dydd, tua 8 y cant o’r hyn a ddefnyddia Llundain; mae Llwybr yr Afon Newydd yn ei dilyn am 28 milltir.")
ADD["hugh-myddelton"] = dict(en=[
    "## The New River today",
    "In 1612 the king took a half share in the venture. The New River still flows. Its water rises at the Chadwell and Amwell springs near Ware, and it falls only about five inches in every mile on its way to London. Today it carries some 220 million litres a day, about eight per cent of the water London uses, and the New River Path follows its banks for 28 miles.[[cite:pxt-myd-nr]]",
], cy=[
    "## Yr Afon Newydd heddiw",
    "Yn 1612 cymerodd y brenin hanner y cyfranddaliadau yn y fenter. Mae’r Afon Newydd yn llifo o hyd. Mae ei dŵr yn codi yn ffynhonnau Chadwell ac Amwell ger Ware, a dim ond tua phum modfedd ym mhob milltir y mae’n disgyn ar ei ffordd i Lundain. Heddiw mae’n cario tua 220 miliwn litr y dydd, tua wyth y cant o’r dŵr a ddefnyddia Llundain, ac mae Llwybr yr Afon Newydd yn dilyn ei glannau am 28 milltir.[[cite:pxt-myd-nr]]",
])

# ---------------------------------------------------------------- John Penry
CITES["pxt-pen-ep"] = wp("Mynydd Epynt", "Mynydd_Epynt",
    "Mynydd Epynt is an upland plateau of about 400–450 metres, with its highest point at 478 metres, bounded by the valleys of the Usk, the Irfon and the Wye; drovers’ roads crossed it, with four droving inns; before 1940 it held an active Welsh-speaking community with a school, a church and chapels; since 1940 it has been part of the Sennybridge Training Area.",
    "Llwyfandir uchel tua 400–450 metr yw Mynydd Epynt, a’i fan uchaf yn 478 metr, rhwng dyffrynnoedd Wysg, Irfon a Gwy; croesai ffyrdd y porthmyn ef, gyda phedair tafarn i’r porthmyn; cyn 1940 roedd yno gymuned Gymraeg fywiog gydag ysgol, eglwys a chapeli; er 1940 bu’n rhan o Faes Hyfforddi Pontsenni.")
ADD["john-penry"] = dict(en=[
    "## Mynydd Epynt",
    "The hill country of John’s birth is a high plateau of 400 to 450 metres, rising to 478 metres, bounded by the valleys of the Usk, the Irfon and the Wye. Drovers’ roads crossed it, with four inns for the drovers along the way, and until 1940 a lively Welsh-speaking community lived and farmed there, with its own school, church and chapels. Since 1940 Epynt has been part of the Sennybridge army training area.[[cite:pxt-pen-ep]]",
], cy=[
    "## Mynydd Epynt",
    "Llwyfandir uchel o 400 i 450 metr yw bro mebyd John, yn codi i 478 metr, rhwng dyffrynnoedd Wysg, Irfon a Gwy. Croesai ffyrdd y porthmyn ef, gyda phedair tafarn i’r porthmyn ar y ffordd, a hyd 1940 bu cymuned Gymraeg fywiog yn byw ac yn ffermio yno, gyda’i hysgol, ei heglwys a’i chapeli ei hun. Er 1940 bu Epynt yn rhan o faes hyfforddi’r fyddin ym Mhontsenni.[[cite:pxt-pen-ep]]",
])

# ---------------------------------------------------------------- William Wroth
CITES["pxt-wro-ll"] = wp("Llanvaches", "Llanvaches",
    "Llanvaches lies below Wentwood, about 7 miles from both Newport and Chepstow; its parish church is dedicated to St Dubricius (Dyfrig), is mostly of the 14th century and is Grade II listed; the Tabernacle chapel was remodelled in 1924; the community had 402 people in 2011.",
    "Saif Llanfaches o dan Goed Gwent, tua 7 milltir o Gasnewydd ac o Gas-gwent; cysegrwyd eglwys y plwyf i Ddyfrig (Dubricius), mae’n perthyn yn bennaf i’r 14eg ganrif ac mae’n adeilad rhestredig Gradd II; ailwampiwyd capel y Tabernacl yn 1924; roedd 402 o bobl yn y gymuned yn 2011.")
ADD["william-wroth"] = dict(en=[
    "## Llanfaches",
    "Llanfaches lies below the woods of Wentwood, about seven miles from both Newport and Chepstow. Its parish church, where Wroth was rector, is dedicated to St Dyfrig; it is mostly of the fourteenth century and is listed Grade II. The Tabernacle chapel was remodelled in 1924.[[cite:pxt-wro-ll,pt-wroth-dwb]]",
], cy=[
    "## Llanfaches",
    "Saif Llanfaches o dan goedwig Coed Gwent, tua saith milltir o Gasnewydd ac o Gas-gwent. Cysegrwyd eglwys y plwyf, lle bu Wroth yn rheithor, i Ddyfrig Sant; mae’n perthyn yn bennaf i’r bedwaredd ganrif ar ddeg ac mae’n adeilad rhestredig Gradd II. Ailwampiwyd capel y Tabernacl yn 1924.[[cite:pxt-wro-ll,pt-wroth-dwb]]",
])

# ---------------------------------------------------------------- Rhys Prichard
CITES["pxt-pri-ll"] = wp("Llandovery", "Llandovery",
    "The Welsh name Llanymddyfri means the church among the waters, for the town stands between the rivers Tywi and Brân; St Dingat’s church is of the 14th century, Grade II* listed, and one of the largest medieval churches in Carmarthenshire; St Mary’s, Llanfair-ar-y-bryn, is of the 12th century and Grade I listed; the Bank of the Black Ox was founded by a drover at the King’s Head Inn and later became part of Lloyds Bank; the town hall was built in 1857–58; the rugby club, the Drovers, has played since at least 1877.",
    "Ystyr yr enw Llanymddyfri yw’r llan ymhlith y dyfroedd, gan fod y dref rhwng afonydd Tywi a Brân; mae eglwys Sant Dingad o’r 14eg ganrif, yn rhestredig Gradd II*, ac yn un o eglwysi canoloesol mwyaf sir Gaerfyrddin; mae eglwys y Santes Fair, Llanfair-ar-y-bryn, o’r 12fed ganrif ac yn rhestredig Gradd I; sefydlwyd Banc yr Eidion Du gan borthmon yn nhafarn y King’s Head ac yn ddiweddarach daeth yn rhan o Fanc Lloyds; codwyd neuadd y dref yn 1857–58; mae’r clwb rygbi, y Porthmyn, wedi chwarae er o leiaf 1877.")
ADD["rhys-prichard"] = dict(en=[
    "## The church among the waters",
    "The Welsh name of his town, Llanymddyfri, means the church among the waters, for it stands between the rivers Tywi and Brân. His parish church of St Dingad is of the fourteenth century, one of the largest medieval churches in Carmarthenshire, and listed Grade II*, and his chapel of St Mary at Llanfair-ar-y-bryn is older still, a church of the twelfth century listed Grade I.[[cite:pxt-pri-ll,pt-prichard-dwb]]",
    "## A town of drovers",
    "Llanymddyfri was a town of the drovers. The Bank of the Black Ox was founded there by a drover at the King’s Head Inn, and in time it became part of Lloyds Bank. The town hall was built in 1857–58, and the town’s rugby club, which has played since at least 1877, is still called the Drovers.[[cite:pxt-pri-ll]]",
], cy=[
    "## Y llan ymhlith y dyfroedd",
    "Ystyr enw ei dref, Llanymddyfri, yw’r llan ymhlith y dyfroedd, gan ei bod yn sefyll rhwng afonydd Tywi a Brân. Mae eglwys ei blwyf, Llandingad, o’r bedwaredd ganrif ar ddeg, yn un o eglwysi canoloesol mwyaf sir Gaerfyrddin, ac yn rhestredig Gradd II*, ac mae ei gapel, eglwys y Santes Fair yn Llanfair-ar-y-bryn, yn hŷn eto, yn eglwys o’r ddeuddegfed ganrif sy’n rhestredig Gradd I.[[cite:pxt-pri-ll,pt-prichard-dwb]]",
    "## Tref y porthmyn",
    "Tref y porthmyn oedd Llanymddyfri. Sefydlwyd Banc yr Eidion Du yno gan borthmon yn nhafarn y King’s Head, ac ymhen amser daeth yn rhan o Fanc Lloyds. Codwyd neuadd y dref yn 1857–58, ac mae clwb rygbi’r dref, sydd wedi chwarae er o leiaf 1877, yn dal i gael ei alw’n Borthmyn.[[cite:pxt-pri-ll]]",
])

# ---------------------------------------------------------------- John Davies of Mallwyd
CITES["pxt-jdm-ma"] = wp("Mallwyd", "Mallwyd",
    "Mallwyd lies in the Dyfi valley on the A470, halfway between Dolgellau and Machynlleth, at the junction with the A458; the church of St Tydecho was by tradition founded in the 6th century, and the present building is of the 14th century; its timber bell tower bears the inscription SOLI DEO SACRUM ANNI CHRISTI MDCXL (1640); fossil bones of large prehistoric mammals hang over its doorways; John Davies was rector from 1604 to 1644 and has a memorial in the church.",
    "Saif Mallwyd yn nyffryn Dyfi ar yr A470, hanner ffordd rhwng Dolgellau a Machynlleth, lle mae’r A458 yn ymuno; yn ôl traddodiad sefydlwyd eglwys Sant Tydecho yn y 6ed ganrif, ac mae’r adeilad presennol o’r 14eg ganrif; ar ei chlochdy pren mae’r arysgrif SOLI DEO SACRUM ANNI CHRISTI MDCXL (1640); mae esgyrn ffosil mamaliaid mawr cynhanesyddol yn hongian uwchben ei drysau; John Davies oedd y rheithor o 1604 hyd 1644 ac mae cofeb iddo yn yr eglwys.")
ADD["john-davies-mallwyd"] = dict(en=[
    "## The church at Mallwyd",
    "Mallwyd lies in the Dyfi valley on the road halfway between Dolgellau and Machynlleth. Its church of St Tydecho was founded, by tradition, in the sixth century, and the present building is of the fourteenth. The timber bell tower bears the words SOLI DEO SACRUM ANNI CHRISTI MDCXL, sacred to God alone in the year of Christ 1640, raised while John Davies was rector, and the fossil bones of great prehistoric beasts hang over its doorways.[[cite:pxt-jdm-ma]]",
], cy=[
    "## Yr eglwys ym Mallwyd",
    "Saif Mallwyd yn nyffryn Dyfi ar y ffordd hanner ffordd rhwng Dolgellau a Machynlleth. Yn ôl traddodiad sefydlwyd ei heglwys, eglwys Sant Tydecho, yn y chweched ganrif, ac mae’r adeilad presennol o’r bedwaredd ganrif ar ddeg. Ar y clochdy pren mae’r geiriau SOLI DEO SACRUM ANNI CHRISTI MDCXL, wedi’i gysegru i Dduw yn unig ym mlwyddyn Crist 1640, a godwyd tra oedd John Davies yn rheithor, ac mae esgyrn ffosil anifeiliaid mawr cynhanesyddol yn hongian uwchben ei drysau.[[cite:pxt-jdm-ma]]",
])

# ---------------------------------------------------------------- Thomas Button
CITES["pxt-but-ne"] = wp("Nelson River", "Nelson_River",
    "The Nelson River is 644 km long and drains Lake Winnipeg into Hudson Bay; its mean discharge is 2,370 cubic metres a second and its basin covers 1,072,300 square kilometres; it was named after Robert Nelson, a ship’s master who died there; Port Nelson, near York Factory, is now a ghost town; the river is used for hydroelectric power, as at the Jenpeg station.",
    "Mae afon Nelson yn 644 km o hyd ac yn cario dŵr Llyn Winnipeg i Fae Hudson; mae 2,370 metr ciwbig yr eiliad yn llifo ynddi ar gyfartaledd ac mae ei dalgylch yn 1,072,300 cilometr sgwâr; fe’i henwyd ar ôl Robert Nelson, meistr llong a fu farw yno; mae Port Nelson, ger York Factory, yn wag yn awr; defnyddir yr afon i wneud trydan dŵr, fel yng ngorsaf Jenpeg.")
ADD["thomas-button"] = dict(en=[
    "## The Nelson River",
    "The river Button named is one of the great rivers of Canada, 644 kilometres long, carrying the waters of Lake Winnipeg down to Hudson Bay. Its basin covers more than a million square kilometres, and on average 2,370 cubic metres of water flow down it every second. Today it drives hydro-electric power stations such as Jenpeg, while Port Nelson, near York Factory, where he wintered, stands empty.[[cite:pxt-but-ne,pt-button-wiki]]",
], cy=[
    "## Afon Nelson",
    "Mae’r afon a enwodd Button yn un o afonydd mawr Canada, 644 cilometr o hyd, yn cario dyfroedd Llyn Winnipeg i lawr i Fae Hudson. Mae ei dalgylch dros filiwn o gilometrau sgwâr, ac ar gyfartaledd mae 2,370 metr ciwbig o ddŵr yn llifo i lawr ynddi bob eiliad. Heddiw mae’n gyrru gorsafoedd trydan dŵr fel Jenpeg, tra bo Port Nelson, ger York Factory, lle treuliodd ef y gaeaf, yn wag.[[cite:pxt-but-ne,pt-button-wiki]]",
])

# ---------------------------------------------------------------- George Herbert
CITES["pxt-her-mc"] = wp("Montgomery Castle", "Montgomery_Castle",
    "The stone castle was begun in the late summer of 1223 on a great rock above the later town, taking the place of an earlier castle at Hen Domen built in 1071–74; by the Treaty of Montgomery in 1267 Henry III granted Llywelyn ap Gruffudd the title Prince of Wales; Lord Herbert of Cherbury held the castle in the Civil War until September 1644; its walls were demolished in June 1649.",
    "Dechreuwyd y castell carreg ar ddiwedd haf 1223 ar graig fawr uwchlaw’r dref ddiweddarach, yn lle castell cynharach yn Hen Domen a godwyd yn 1071–74; trwy Gytundeb Trefaldwyn yn 1267 rhoddodd Harri III y teitl Tywysog Cymru i Lywelyn ap Gruffudd; daliodd yr Arglwydd Herbert o Chirbury y castell yn y Rhyfel Cartref hyd fis Medi 1644; dymchwelwyd ei furiau ym mis Mehefin 1649.")
ADD["george-herbert"] = dict(en=[
    "## Montgomery Castle",
    "The castle of the Herberts was begun in stone in the late summer of 1223 on a great rock above the town, taking the place of an earlier castle at Hen Domen, built in 1071–74. At Montgomery in 1267, by the Treaty of Montgomery, Henry III granted Llywelyn ap Gruffudd the title of Prince of Wales. George’s brother Edward, Lord Herbert of Chirbury, held the castle in the Civil War until September 1644, and in 1649 its walls were pulled down.[[cite:pxt-her-mc,pt-herbert-wiki]]",
], cy=[
    "## Castell Trefaldwyn",
    "Dechreuwyd castell yr Herbertiaid mewn carreg ar ddiwedd haf 1223 ar graig fawr uwchlaw’r dref, yn lle castell cynharach yn Hen Domen, a godwyd yn 1071–74. Yn Nhrefaldwyn yn 1267, trwy Gytundeb Trefaldwyn, rhoddodd Harri III y teitl Tywysog Cymru i Lywelyn ap Gruffudd. Daliodd Edward, brawd George, yr Arglwydd Herbert o Chirbury, y castell yn y Rhyfel Cartref hyd fis Medi 1644, ac yn 1649 tynnwyd ei furiau i lawr.[[cite:pxt-her-mc,pt-herbert-wiki]]",
])

# ---------------------------------------------------------------- Morgan Llwyd
ADD["morgan-llwyd"] = dict(en=[
    "## Cynfal Fawr",
    "The house where Morgan was born was the home of his kinsman Huw Llwyd, soldier, physician and bard, who had served with a Welsh regiment in France and Holland and lived at Cynfal Fawr until at least 1629. Huw wrote in both the strict and the free metres, and his hunting poems are among his best known. About 1630 the poet Huw Machno described Cynfal Fawr in a poem.[[cite:pxt-huw-ll,pt-mllwyd-cy]]",
], cy=[
    "## Cynfal Fawr",
    "Y tŷ lle ganed Morgan oedd cartref ei berthynas Huw Llwyd, milwr, meddyg a bardd, a fu mewn catrawd Gymreig yn Ffrainc a’r Iseldiroedd ac a fu’n byw yng Nghynfal Fawr hyd o leiaf 1629. Canai Huw yn y mesurau caeth a rhydd, ac mae ei gerddi hela ymhlith ei rai enwocaf. Tua 1630 disgrifiodd y bardd Huw Machno Gynfal Fawr mewn cerdd.[[cite:pxt-huw-ll,pt-mllwyd-cy]]",
])

# ---------------------------------------------------------------- Henry Vaughan
CITES["pxt-vau-tc"] = wp("Tretower Court", "Tretower_Court",
    "Tretower Court, near Crickhowell, is a medieval fortified manor house and a very rare example of its type; its north range dates from as early as 1300 and had a hall open to its high roof; about 1450 Sir William Herbert, Earl of Pembroke, gave the property to his half-brother Sir Roger Vaughan, who added a new range that roughly doubled the accommodation; in the last quarter of the 15th century Sir Thomas Vaughan added a battlemented wall, wall walks and a gatehouse; Charles Vaughan added cellars and a new stair about 1630; the Court was the meeting point for the Welsh longbowmen who served at Agincourt; it was sold in 1783; in 1929 the Brecknock Society appealed for it to be bought for the nation, and it was restored in the 1930s; it is in the care of Cadw.",
    "Mae Llys Tre-tŵr, ger Crucywel, yn faenordy caerog canoloesol ac yn enghraifft brin iawn o’i fath; mae ei res ogleddol mor gynnar â 1300 ac roedd ynddi neuadd yn agored i’r to uchel; tua 1450 rhoddodd Syr William Herbert, Iarll Penfro, yr eiddo i’w hanner brawd Syr Roger Vaughan, a ychwanegodd res newydd a ddyblodd y llety fwy neu lai; yn chwarter olaf y 15fed ganrif ychwanegodd Syr Thomas Vaughan fur â bylchfuriau, rhodfeydd ar y mur a phorthdy; ychwanegodd Charles Vaughan seleri a grisiau newydd tua 1630; yno y cyfarfu’r saethwyr bwa hir Cymreig a wasanaethodd yn Agincourt; fe’i gwerthwyd yn 1783; yn 1929 apeliodd Cymdeithas Brycheiniog am ei brynu i’r genedl, ac fe’i hadferwyd yn y 1930au; mae yng ngofal Cadw.")
ADD["henry-vaughan"] = dict(en=[
    "## Tretower Court",
    "His grandfather’s house of Tretower Court, near Crickhowell, is a very rare medieval fortified manor. Its north range was built as early as 1300, with a hall open to the high roof. About 1450 the Earl of Pembroke gave it to his half-brother Sir Roger Vaughan, who added a new range that roughly doubled the house, and Sir Thomas Vaughan later closed the courtyard with a battlemented wall, wall walks and a gatehouse. The Welsh longbowmen who served at Agincourt gathered there.[[cite:pxt-vau-tc,pt-vaughan-wiki]]",
    "## Saved for the nation",
    "Charles Vaughan added cellars and a new stair about 1630, and the Vaughans kept the house until 1783. In 1929 the Brecknock Society appealed for it to be bought for the nation, and it was restored in the 1930s. Cadw cares for it today.[[cite:pxt-vau-tc]]",
], cy=[
    "## Llys Tre-tŵr",
    "Mae tŷ ei daid, Llys Tre-tŵr, ger Crucywel, yn faenordy caerog canoloesol prin iawn. Codwyd ei res ogleddol mor gynnar â 1300, gyda neuadd yn agored i’r to uchel. Tua 1450 rhoddodd Iarll Penfro ef i’w hanner brawd Syr Roger Vaughan, a ychwanegodd res newydd a ddyblodd y tŷ fwy neu lai, ac yn ddiweddarach caeodd Syr Thomas Vaughan y cwrt â mur â bylchfuriau, rhodfeydd ar y mur a phorthdy. Yno y cyfarfu’r saethwyr bwa hir Cymreig a wasanaethodd yn Agincourt.[[cite:pxt-vau-tc,pt-vaughan-wiki]]",
    "## Wedi’i achub i’r genedl",
    "Ychwanegodd Charles Vaughan seleri a grisiau newydd tua 1630, a chadwodd y Vaughaniaid y tŷ hyd 1783. Yn 1929 apeliodd Cymdeithas Brycheiniog am ei brynu i’r genedl, ac fe’i hadferwyd yn y 1930au. Cadw sy’n gofalu amdano heddiw.[[cite:pxt-vau-tc]]",
])

# ---------------------------------------------------------------- John ap John
CITES["pxt-apj-ru"] = wp("Ruabon", "Ruabon",
    "Ruabon, in Welsh Rhiwabon, takes its name from St Mabon; near it is the Gardden, an Iron Age hillfort; both Offa’s Dyke and Wat’s Dyke run through the district; its clay and terracotta works earned it the name Terracottapolis; its church of St Mary is Grade I listed.",
    "Mae Rhiwabon yn cael ei enw o Sant Mabon; gerllaw mae’r Gardden, bryngaer o Oes yr Haearn; mae Clawdd Offa a Chlawdd Wat yn rhedeg drwy’r ardal; enillodd ei gweithfeydd clai a theracota yr enw Terracottapolis iddi; mae eglwys y Santes Fair yn adeilad rhestredig Gradd I.")
ADD["john-ap-john"] = dict(en=[
    "## Rhiwabon",
    "His home parish of Ruabon, Rhiwabon in Welsh, takes its name from St Mabon, and its church of St Mary is listed Grade I. Near the town stands the Gardden, a hillfort of the Iron Age, and both Offa’s Dyke and Wat’s Dyke run through the district. In later centuries Ruabon’s clay and terracotta works won it the name Terracottapolis.[[cite:pxt-apj-ru]]",
], cy=[
    "## Rhiwabon",
    "Mae plwyf ei gartref, Rhiwabon, yn cael ei enw o Sant Mabon, ac mae ei eglwys, eglwys y Santes Fair, yn rhestredig Gradd I. Ger y dref saif y Gardden, bryngaer o Oes yr Haearn, ac mae Clawdd Offa a Chlawdd Wat yn rhedeg drwy’r ardal. Mewn canrifoedd diweddarach enillodd gweithfeydd clai a theracota Rhiwabon yr enw Terracottapolis iddi.[[cite:pxt-apj-ru]]",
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
    "Adpar, where the first press stood, is today the part of Newcastle Emlyn that lies north of the Teifi. The town grew up around its castle of the thirteenth century, which first appears in Brut y Tywysogion in 1215, when Llywelyn the Great took it, and which Owain Glyndŵr took again in 1403. Cawdor Hall was completed in 1892, the creamery reopened in 1932 to make cheese, and the National Wool Museum is among the sights of the town.[[cite:pxt-car-ne]]",
    "## Carmarthen",
    "Carmarthen, where Carter worked from about 1725, claims to be the oldest town in Wales. The Romans built their fort of Moridunum there about AD 75, and the town’s Roman amphitheatre, one of only seven known in Britain, was uncovered in 1968. The Black Book of Carmarthen, of about 1250, is linked with the town’s priory, and in 1840 William Spurrell set up another famous press in the town.[[cite:pxt-car-cm,pt-carter-dwb]]",
    "## St Peter’s",
    "The church of St Peter, where Carter was buried, is the oldest building in Carmarthen, dating from at least the fourteenth century, and it stands within the site of Roman Moridunum, inside its west gate. It is the largest church in the diocese of St Davids, 170 feet long inside, and listed Grade I. Four of the eight bells in its tower were cast in 1722, while Carter was printing at Adpar, and the tomb of Sir Rhys ap Thomas lies within.[[cite:pxt-car-sp,pt-carter-dwb]]",
], cy=[
    "## Adpar a Chastellnewydd Emlyn",
    "Heddiw Adpar, lle safai’r wasg gyntaf, yw’r rhan o Gastellnewydd Emlyn sydd i’r gogledd o afon Teifi. Tyfodd y dref o gwmpas ei chastell o’r drydedd ganrif ar ddeg, a enwir gyntaf ym Mrut y Tywysogion yn 1215, pan gipiodd Llywelyn Fawr ef, ac a gipiodd Owain Glyndŵr eto yn 1403. Cwblhawyd Neuadd Cawdor yn 1892, ailagorodd yr hufenfa yn 1932 i wneud caws, ac mae Amgueddfa Wlân Cymru ymhlith atyniadau’r dref.[[cite:pxt-car-ne]]",
    "## Caerfyrddin",
    "Mae Caerfyrddin, lle bu Carter yn gweithio o tua 1725, yn hawlio mai hi yw tref hynaf Cymru. Codwyd caer Moridunum yno gan y Rhufeiniaid tua 75 OC, a chloddiwyd amffitheatr Rufeinig y dref, un o ddim ond saith y gwyddys amdanynt ym Mhrydain, yn 1968. Cysylltir Llyfr Du Caerfyrddin, o tua 1250, â phriordy’r dref, ac yn 1840 sefydlodd William Spurrell wasg enwog arall yn y dref.[[cite:pxt-car-cm,pt-carter-dwb]]",
    "## Eglwys San Pedr",
    "Eglwys San Pedr, lle claddwyd Carter, yw’r adeilad hynaf yng Nghaerfyrddin, yn dyddio o’r bedwaredd ganrif ar ddeg o leiaf, ac mae’n sefyll o fewn safle Moridunum Rufeinig, y tu mewn i’w phorth gorllewinol. Hi yw eglwys fwyaf esgobaeth Tyddewi, 170 troedfedd o hyd y tu mewn, ac mae’n rhestredig Gradd I. Castiwyd pedair o’r wyth cloch yn ei thŵr yn 1722, tra oedd Carter yn argraffu yn Adpar, ac mae beddrod Syr Rhys ap Thomas ynddi.[[cite:pxt-car-sp,pt-carter-dwb]]",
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
    "The Lasynys lies near Talsarnau, on the coast road between Maentwrog and Harlech. South of the village stands Glyn Cywarch, the old home of the Wynns, his father’s family. The present house was built about 1616 by William and Katherine Wynn, and both the house and its gardens are listed Grade II*.[[cite:pxt-wyn-ta,pt-wynne-dwb]]",
    "## A copyist",
    "Ellis was a keeper of old learning too. He copied the Book of William Wynne of Lasynys, a treatise on medicine that had come from the collection of the soldier-poet Huw Llwyd of Cynfal, and his copy is kept today as Peniarth Manuscript 123.[[cite:pxt-huw-ll]]",
    "## St Mary’s, Llanfair",
    "His church at Llanfair, where he lies, is dedicated to St Mary and dates from the twelfth century; it was restored in the nineteenth century and is listed Grade II*. The parish also takes in Llandanwg, where he once served, and close to the village the old Chwarel Hen slate quarry is open to visitors.[[cite:pxt-wyn-lf,pt-wynne-dwb]]",
], cy=[
    "## Glyn Cywarch",
    "Saif y Lasynys ger Talsarnau, ar ffordd yr arfordir rhwng Maentwrog a Harlech. I’r de o’r pentref saif Glyn Cywarch, hen gartref y Wynniaid, teulu ei dad. Codwyd y tŷ presennol tua 1616 gan William a Katherine Wynn, ac mae’r tŷ a’i erddi yn rhestredig Gradd II*.[[cite:pxt-wyn-ta,pt-wynne-dwb]]",
    "## Copïwr",
    "Roedd Ellis yn geidwad hen ddysg hefyd. Copïodd Lyfr William Wynne o’r Lasynys, traethawd ar feddygaeth a ddaethai o gasgliad y milwr-fardd Huw Llwyd o Gynfal, a chedwir ei gopi heddiw fel Llawysgrif Peniarth 123.[[cite:pxt-huw-ll]]",
    "## Eglwys y Santes Fair, Llanfair",
    "Cysegrwyd ei eglwys yn Llanfair, lle mae’n gorwedd, i’r Santes Fair ac mae’n dyddio o’r ddeuddegfed ganrif; fe’i hadferwyd yn y bedwaredd ganrif ar bymtheg ac mae’n rhestredig Gradd II*. Mae’r plwyf hefyd yn cynnwys Llandanwg, lle bu’n gwasanaethu, ac yn agos at y pentref mae hen chwarel lechi Chwarel Hen yn agored i ymwelwyr.[[cite:pxt-wyn-lf,pt-wynne-dwb]]",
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
    "His village, which a map of 1578 already shows as Newcastle, remembers him with a monument on its green. Its church of St Peter has medieval beginnings; it was restored in 1870 and is known for its modern stained glass, made from 1990 onwards.[[cite:pxt-bar-ln]]",
    "## Trepassey",
    "The harbour he sailed into in June 1720 is a small fishing community on the south-eastern corner of the Avalon Peninsula of Newfoundland. Jacques Cartier passed through in 1536, and Portuguese sailors called it the River of Roses. In 1928 Amelia Earhart set out from Trepassey as a passenger aboard the Friendship and became the first woman to fly across the Atlantic.[[cite:pxt-bar-tr]]",
], cy=[
    "## Casnewydd Bach",
    "Mae ei bentref, sydd eisoes i’w weld fel Newcastle ar fap o 1578, yn ei gofio â chofeb ar y lawnt. Mae gwreiddiau canoloesol i’w eglwys, eglwys San Pedr; fe’i hadferwyd yn 1870 ac mae’n adnabyddus am ei gwydr lliw modern, a wnaed o 1990 ymlaen.[[cite:pxt-bar-ln]]",
    "## Trepassey",
    "Cymuned bysgota fechan yng nghornel de-ddwyreiniol Penrhyn Avalon yn Newfoundland yw’r harbwr yr hwyliodd iddo ym mis Mehefin 1720. Aeth Jacques Cartier drwyddi yn 1536, a’i henw gan forwyr Portiwgal oedd Afon y Rhosod. Yn 1928 cychwynnodd Amelia Earhart o Trepassey yn deithiwr ar y Friendship, a hi oedd y fenyw gyntaf i hedfan ar draws yr Iwerydd.[[cite:pxt-bar-tr]]",
])

# ---------------------------------------------------------------- Theophilus Evans
CITES["pxt-the-lw"] = wp("Llanwrtyd Wells", "Llanwrtyd_Wells",
    "Llanwrtyd Wells, on the River Irfon, grew into a spa town after Theophilus Evans’s discovery of the healing water; its spring is known as Ffynnon Ddrewllyd, the Stinking Well; the Belle Vue Hotel dates from 1843; the town is known today for bog snorkelling and the Man versus Horse race.",
    "Tyfodd Llanwrtyd, ar afon Irfon, yn dref ffynhonnau ar ôl i Theophilus Evans ddarganfod y dŵr iachusol; gelwir ei ffynnon yn Ffynnon Ddrewllyd; mae Gwesty’r Belle Vue yn dyddio o 1843; mae’r dref yn adnabyddus heddiw am snorclo mewn cors a’r ras Dyn yn erbyn Ceffyl.")
ADD["theophilus-evans"] = dict(en=[
    "## Llanwrtyd Wells",
    "The village on the River Irfon grew into a spa town. Its spring is still known as Ffynnon Ddrewllyd, the Stinking Well, and the Belle Vue Hotel dates from 1843. Today Llanwrtyd is famous for its unusual contests, from bog snorkelling to the Man versus Horse race.[[cite:pxt-the-lw]]",
], cy=[
    "## Llanwrtyd",
    "Tyfodd y pentref ar afon Irfon yn dref ffynhonnau. Gelwir ei ffynnon o hyd yn Ffynnon Ddrewllyd, ac mae Gwesty’r Belle Vue yn dyddio o 1843. Heddiw mae Llanwrtyd yn enwog am ei chystadlaethau anarferol, o snorclo mewn cors i’r ras Dyn yn erbyn Ceffyl.[[cite:pxt-the-lw]]",
])

# ---------------------------------------------------------------- Lewis Morris
ADD["lewis-morris"] = dict(en=[
    "## The earliest natives",
    "Lewis’s brother Richard was the first president of the Cymmrodorion. The society took its name from cynfrodorion, the earliest natives, for the Welsh are the heirs of the ancient Britons. It was revived in 1820 and again in 1873, it published the journal Y Cymmrodor and, from 1897, its Transactions, and it is still based in London, though two-thirds of its members now live in Wales.[[cite:rv-cymmrod-wiki]]",
], cy=[
    "## Y brodorion cyntaf",
    "Richard, brawd Lewis, oedd llywydd cyntaf y Cymmrodorion. Cafodd y gymdeithas ei henw o cynfrodorion, y brodorion cyntaf, gan mai’r Cymry yw etifeddion yr hen Frythoniaid. Fe’i hadfywiwyd yn 1820 ac eto yn 1873, cyhoeddodd y cylchgrawn Y Cymmrodor ac, er 1897, ei Thrafodion, ac mae’n dal yn Llundain, er bod dwy ran o dair o’i haelodau yn byw yng Nghymru heddiw.[[cite:rv-cymmrod-wiki]]",
])

# ---------------------------------------------------------------- Daniel Rowland
CITES["pxt-row-lg"] = wp("Llangeitho", "Llangeitho",
    "Llangeitho lies on the upper River Aeron, about four miles west of Tregaron; the church of St Ceitho stands across the river to the north of the village on an ancient site and was wholly rebuilt in 1821; St Ceitho’s Spring is said to be cool in summer and tepid in winter; Daniel Rowland is buried in the village, where a memorial column to him remains; a Calvinistic Methodist school was founded in the village in 1821; Cwrt Mawr, about 1.5 miles north, was the home of J. H. Davies (1871–1926), who built the Cwrtmawr manuscripts collection, now in the National Library of Wales.",
    "Saif Llangeitho ar afon Aeron uchaf, tua phedair milltir i’r gorllewin o Dregaron; mae eglwys Sant Ceitho dros yr afon i’r gogledd o’r pentref ar safle hynafol ac fe’i hailadeiladwyd yn llwyr yn 1821; dywedir bod Ffynnon Geitho yn oer yn yr haf ac yn llugoer yn y gaeaf; claddwyd Daniel Rowland yn y pentref, lle mae colofn goffa iddo o hyd; sefydlwyd ysgol gan y Methodistiaid Calfinaidd yn y pentref yn 1821; Cwrt Mawr, tua milltir a hanner i’r gogledd, oedd cartref J. H. Davies (1871–1926), a gasglodd lawysgrifau Cwrtmawr, sydd yn awr yn y Llyfrgell Genedlaethol.")
ADD["daniel-rowland"] = dict(en=[
    "## Llangeitho today",
    "Llangeitho lies on the upper Aeron, about four miles west of Tregaron. Its church of St Ceitho stands across the river on an ancient site; it was wholly rebuilt in 1821, the same year the Methodists founded a school in the village, and St Ceitho’s Spring is said to stay cool in summer and mild in winter. A memorial column to Daniel Rowland stands in the village where he lies.[[cite:pxt-row-lg]]",
    "## Cwrt Mawr",
    "About a mile and a half to the north is Cwrt Mawr, home of the scholar J. H. Davies, whose great Cwrtmawr collection of Welsh manuscripts is now in the National Library of Wales.[[cite:pxt-row-lg]]",
], cy=[
    "## Llangeitho heddiw",
    "Saif Llangeitho ar afon Aeron uchaf, tua phedair milltir i’r gorllewin o Dregaron. Mae eglwys Sant Ceitho dros yr afon ar safle hynafol; fe’i hailadeiladwyd yn llwyr yn 1821, yr un flwyddyn ag y sefydlodd y Methodistiaid ysgol yn y pentref, a dywedir bod Ffynnon Geitho yn aros yn oer yn yr haf ac yn llugoer yn y gaeaf. Saif colofn goffa i Daniel Rowland yn y pentref lle mae’n gorwedd.[[cite:pxt-row-lg]]",
    "## Cwrt Mawr",
    "Tua milltir a hanner i’r gogledd mae Cwrt Mawr, cartref yr ysgolhaig J. H. Davies, y mae ei gasgliad mawr o lawysgrifau Cymraeg, casgliad Cwrtmawr, yn awr yn y Llyfrgell Genedlaethol.[[cite:pxt-row-lg]]",
])
