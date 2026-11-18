"""More for the Age of Saints person pages, third group: the kings and heroes of the Old North and of early Wales
(3-minute pages, Ifan, 17 November 2026). Loaded by src/person_long.py."""
from person_long_common import wp, src

CITES = {}
ADD = {}


def cyw(title, note_en, note_cy):
    """A chip for a Welsh Wikipedia article."""
    return src("Wicipedia", "Wicipedia", title, "Welsh Wikipedia", "Wicipedia Cymraeg", note_en, note_cy,
               url="https://cy.wikipedia.org/wiki/" + title.replace(" ", "_"), lang="cy")


# ---------------------------------------------------------------- Pabo Post Prydain
CITES["pxk-pabo-ch"] = wp("St Pabo’s Church, Llanbabo", "St_Pabo%27s_Church,_Llanbabo",
    "The building is largely 12th-century; a church existed before 1254, when it is recorded in the Norwich Valuation; it measures 45 feet by 14 feet 6 inches; the Pabo stone is a rectangular gravestone slab of Flintshire sandstone, usually dated to the late 14th century, showing a bearded man in a crown holding a sceptre in his right hand, his head resting on a cushion under an arch, with flowers in the background; it is displayed upright on the north wall inside the church; three weathered stone heads, probably 12th-century, sit over the south doorway with chevron-carved stones; Grade II* listed since 12 May 1970; near the Llyn Alaw reservoir.",
    "Mae’r adeilad o’r 12fed ganrif yn bennaf; roedd eglwys yno cyn 1254, pan y’i cofnodir yn Nhrethiant Norwich; mae’n mesur 45 troedfedd wrth 14 troedfedd 6 modfedd; slab bedd petryal o dywodfaen sir y Fflint yw carreg Pabo, a ddyddir fel arfer i ddiwedd y 14eg ganrif, yn dangos gŵr barfog mewn coron yn dal teyrnwialen yn ei law dde, ei ben ar glustog dan fwa, a blodau yn y cefndir; fe’i dangosir ar ei sefyll ar y mur gogleddol y tu mewn i’r eglwys; mae tri phen carreg treuliedig, o’r 12fed ganrif mae’n debyg, uwchben y drws deheuol gyda cherrig cerfiedig igam-ogam; rhestredig Gradd II* er 12 Mai 1970; ger cronfa Llyn Alaw.")
ADD["pabo-post-prydain"] = dict(en=[
    "## The king on the stone",
    "The Pabo stone, of the fourteenth century, shows the king himself: a bearded man wearing a crown, a sceptre in his right hand, his head resting on a cushion beneath a cusped arch, on a ground of flowers. Its worn Latin inscription begins HIC IACET PABO POST PRIID, here lies Pabo Post Prydain. By Lewis Morris’s account, the sexton found it in the churchyard opposite the south door while digging a grave in the later seventeenth century, and today it stands against the north wall inside the church.[[cite:g70-cadw-llanbabo]]",
    "## St Pabo’s, Llanbabo",
    "The little church at Llanbabo keeps walls of the twelfth century, and it was already standing when the Norwich Valuation recorded it in 1254. Over its south doorway three weathered stone heads, probably of the twelfth century, look down beside stones carved in zigzags, and inside are a twelfth-century font and a medieval roof. It is listed at Grade II* as a church scarcely altered, a rare survivor in Anglesey, where twenty-seven of the old churches were rebuilt in the nineteenth century.[[cite:g70-cadw-llanbabo]]",
], cy=[
    "## Y brenin ar y garreg",
    "Mae carreg Pabo, o’r bedwaredd ganrif ar ddeg, yn dangos y brenin ei hun: gŵr barfog yn gwisgo coron, teyrnwialen yn ei law dde, ei ben yn gorffwys ar glustog dan fwa, ar gefndir o flodau. Mae ei harysgrif Ladin dreuliedig yn dechrau HIC IACET PABO POST PRIID, yma y gorwedd Pabo Post Prydain. Yn ôl hanes Lewis Morris, cafodd y torrwr beddau hi yn y fynwent gyferbyn â’r drws deheuol wrth dorri bedd yn ail hanner yr ail ganrif ar bymtheg, a heddiw saif yn erbyn y mur gogleddol y tu mewn i’r eglwys.[[cite:g70-cadw-llanbabo]]",
    "## Eglwys Pabo, Llanbabo",
    "Mae’r eglwys fach yn Llanbabo yn cadw muriau o’r ddeuddegfed ganrif, ac roedd yn sefyll eisoes pan gofnododd Trethiant Norwich hi yn 1254. Uwchben ei drws deheuol mae tri phen carreg treuliedig, o’r ddeuddegfed ganrif mae’n debyg, yn edrych i lawr wrth ymyl cerrig wedi’u cerfio’n igam-ogam, a thu mewn mae bedyddfaen o’r ddeuddegfed ganrif a tho canoloesol. Mae’n rhestredig Gradd II* fel eglwys na newidiwyd fawr arni, goroeswr prin ym Môn, lle ailgodwyd saith ar hugain o’r hen eglwysi yn y bedwaredd ganrif ar bymtheg.[[cite:g70-cadw-llanbabo]]",
])

# ---------------------------------------------------------------- Rhydderch Hael
CITES["pxk-rhy-dum"] = wp("Dumbarton Castle", "Dumbarton_Castle",
    "Dumbarton Rock is 240 feet (73 m) high, a volcanic plug of basalt; Alt Clut (Alcluith), the Brythonic name for Dumbarton Rock, means ‘Rock of the Clyde’ and later stood for the kingdom; the Gaelic Dùn Breatainn means ‘the fortress of the Britons’; from the 5th to the 9th century the castle was the centre of the independent Brythonic Kingdom of Strathclyde; it has the longest recorded history of any stronghold in Scotland.",
    "Mae Craig Dumbarton yn 240 troedfedd (73 m) o uchder, plwg folcanig o fasalt; mae Alt Clut (Alcluith), yr enw Brythoneg ar y graig, yn golygu ‘Craig Clud’ a daeth yn ddiweddarach yn enw ar y deyrnas; ystyr yr enw Gaeleg Dùn Breatainn yw ‘caer y Brythoniaid’; o’r 5ed i’r 9fed ganrif y castell oedd canolfan teyrnas Frythonig annibynnol Ystrad Clud; mae ganddo’r hanes cofnodedig hiraf o unrhyw amddiffynfa yn yr Alban.")
CITES["pxk-rhy-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "Rhydderch Hael (or Hen), king of Alclyde",
    "Thomas Jones, Dictionary of Welsh Biography, National Library of Wales", "Thomas Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "According to the Black Book of Carmarthen he was buried at Aber-erch.",
    "Yn ôl Llyfr Du Caerfyrddin fe’i claddwyd yn Aber-erch.",
    url="https://biography.wales/article/s-RHYD-HAE-0590")
ADD["rhydderch-hael"] = dict(en=[
    "## The Rock of the Clyde",
    "His fortress still rises above the Clyde. Its British name, Alt Clut, means the Rock of the Clyde, and Adomnán, in his Life of Columba, tells of King Roderc, son of Tothal, who reigned on the Rock of Cluaith. Riderch, king of Dumbarton, died about 612, and the rock stayed the heart of the British kingdom until the Vikings of Dublin took it in 870, after a siege of four months.[[cite:g64-adomnan-columba,g50-essh-strathclyde,g70-hes-dumbarton]]",
    "## A grave in Llŷn",
    "Wales kept him as one of its own. The Stanzas of the Graves in the Black Book of Carmarthen place the grave of Rhydderch at Aber-erch, by Pwllheli in Llŷn.[[cite:pxk-rhy-dwb]]",
], cy=[
    "## Craig Clud",
    "Mae ei gaer yn dal i godi uwchben afon Clud. Ystyr ei henw Brythoneg, Alt Clut, yw Craig Clud, ac mae Adomnán, yn ei Fuchedd Columba, yn sôn am y Brenin Roderc fab Tothal, a deyrnasai ar Graig Cluaith. Bu farw Riderch, brenin Dumbarton, tua 612, a pharhaodd y graig yn galon y deyrnas Frythonig nes i Lychlynwyr Dulyn ei chipio yn 870, wedi gwarchae o bedwar mis.[[cite:g64-adomnan-columba,g50-essh-strathclyde,g70-hes-dumbarton]]",
    "## Bedd yn Llŷn",
    "Cadwodd Cymru ef yn un o’i phobl ei hun. Mae Englynion y Beddau yn Llyfr Du Caerfyrddin yn gosod bedd Rhydderch yn Aber-erch, ger Pwllheli yn Llŷn.[[cite:pxk-rhy-dwb]]",
])

# ---------------------------------------------------------------- Brochwel Ysgithrog
CITES["pxk-bro-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "Brochwel Ysgythrog, prince",
    "Sir John Edward Lloyd, Dictionary of Welsh Biography, National Library of Wales", "Syr John Edward Lloyd, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "His royal seat at Shrewsbury, bearing the Welsh name of Pengwern, is variously placed on the site later occupied by the castle and on that of (old) St Chad’s.",
    "Gosodir ei lys brenhinol yn Amwythig, a ddygai’r enw Cymraeg Pengwern, naill ai ar safle’r castell diweddarach neu ar safle hen eglwys St Chad.",
    url="https://biography.wales/article/s-BROC-YSG-0502")
CITES["pxk-bro-mei"] = wp("Meifod", "Meifod",
    "Brochwel Ysgithrog made Meifod his summer residence; his son Tysilio is linked with Meifod; the church of St Tysilio and St Mary occupies a very large site, and the same churchyard once held three churches, Eglwys Gwydafarch, Eglwys Fair and Eglwys Tysilio; the first foundation was probably a clas; Madog ap Maredudd, the last prince of all Powys, built a church of St Mary consecrated in 1156; the Meifod slab, a carved stone of the late 9th or early 10th century with a large cross and a smaller cross in a circle, probably once covered a tomb; the National Eisteddfod was held at Meifod in 2003 and 2015.",
    "Gwnaeth Brochwel Ysgithrog Feifod yn gartref haf iddo; cysylltir ei fab Tysilio â Meifod; saif eglwys Tysilio a Mair ar safle mawr iawn, ac ar un adeg roedd tair eglwys yn yr un fynwent, Eglwys Gwyddfarch, Eglwys Fair ac Eglwys Tysilio; clas oedd y sefydliad cyntaf mae’n debyg; cododd Madog ap Maredudd, tywysog olaf Powys gyfan, eglwys Fair a gysegrwyd yn 1156; mae carreg Meifod, maen cerfiedig o ddiwedd y 9fed ganrif neu ddechrau’r 10fed gyda chroes fawr a chroes lai mewn cylch, yn gorchuddio bedd gynt mae’n debyg; cynhaliwyd yr Eisteddfod Genedlaethol ym Meifod yn 2003 a 2015.")
ADD["brochwel-ysgithrog"] = dict(en=[
    "## Where Pengwern stood",
    "No one knows for certain where on the hill of Shrewsbury Brochwel’s hall of Pengwern stood: some place it where the castle was later built, others on the site of old St Chad’s.[[cite:pxk-bro-dwb]]",
    "## Meifod and Mathrafal",
    "Meifod lay close by Mathrafal, the royal seat of Brochwel, and there his son Tysilio fled to the abbot Gwyddfarch and in time followed him as abbot. Its churchyard is unusually large, some nine acres, and may once have held a line of small churches. In 1156 a church of Mary was consecrated there, raised by Madog ap Maredudd, king of Powys, and inside is a tomb slab of about the ninth century, perhaps from a princely grave. In 2015 the National Eisteddfod came to Meifod, to the land of Brochwel.[[cite:g06-cadw-lb-meifod,g64-lbs-tysilio,g06-dailypost-eist2015]]",
], cy=[
    "## Lle safai Pengwern",
    "Ni ŵyr neb i sicrwydd ymhle ar fryn Amwythig y safai neuadd Pengwern Brochwel: mae rhai yn ei gosod lle codwyd y castell yn ddiweddarach, eraill ar safle hen eglwys St Chad.[[cite:pxk-bro-dwb]]",
    "## Meifod a Mathrafal",
    "Roedd Meifod yn agos at Fathrafal, llys brenhinol Brochwel, ac yno y ffodd ei fab Tysilio at yr abad Gwyddfarch a’i ddilyn yn abad maes o law. Mae ei mynwent yn anarferol o fawr, rhyw naw erw, ac efallai iddi ddal rhes o eglwysi bychain gynt. Yn 1156 cysegrwyd eglwys Fair yno, a godwyd gan Fadog ap Maredudd, brenin Powys, ac ynddi mae slab bedd o tua’r nawfed ganrif, o fedd tywysogaidd efallai. Yn 2015 daeth yr Eisteddfod Genedlaethol i Feifod, i dir Brochwel.[[cite:g06-cadw-lb-meifod,g64-lbs-tysilio,g06-dailypost-eist2015]]",
])

# ---------------------------------------------------------------- Cynan Garwyn
CITES["pxk-cyn"] = wp("Cynan Garwyn", "Cynan_Garwyn",
    "In Lifris’ Life of St Cadog (written about 1100), Cynan Garwyn means to raid Glamorgan, whose king asks the clergy of Cadog’s house to intercede; when the clerics are halted at the River Neath, one climbs a tree, which bends to form a bridge to the opposite bank; having seen the saint’s power, Cynan gives up his plans and proclaims peace on all the land; Cynan is here called a king of Rheinwg; in the Welsh Life of St Beuno, Cynan grants land at Gwyddelwern in Edeirnion to the saint; some genealogies record that he married Gwenwynwyn ‘of the Scots’.",
    "Ym Muchedd Cadog gan Lifris (a ysgrifennwyd tua 1100), mae Cynan Garwyn yn bwriadu ymosod ar Forgannwg, ac mae ei brenin yn gofyn i glerigwyr tŷ Cadog eiriol drosto; pan atelir y clerigwyr wrth afon Nedd, mae un yn dringo coeden, sy’n plygu i ffurfio pont i’r lan arall; wedi gweld nerth y sant, mae Cynan yn rhoi’r gorau i’w gynlluniau ac yn cyhoeddi heddwch ar yr holl wlad; gelwir Cynan yma yn frenin Rheinwg; ym Muchedd Gymraeg Beuno, mae Cynan yn rhoi tir yng Ngwyddelwern yn Edeirnion i’r sant; mae rhai achau’n cofnodi iddo briodi Gwenwynwyn ‘o’r Albanwyr’.")
CITES["pxk-cyn-cy"] = cyw("Cynan Garwyn",
    "The planned raid on Morgannwg, stopped by Saint Cadog, may be dated about 577.",
    "Gellid cynnig dyddiad o tua 577 i’r cyrch arfaethedig ar Forgannwg a ataliwyd gan Gadog.")
CITES["pxk-cyn-bt"] = wp("Book of Taliesin", "Book_of_Taliesin",
    "Peniarth MS 2, held at the National Library of Wales; dated by Daniel Huws to the first quarter of the 14th century; 38 folios; it has lost a number of its original leaves including the first; Edward Lhuyd named it Llyfr Taliessin in the seventeenth century; part of the Hengwrt collection assembled by Robert Vaughan, given to the National Library of Wales in 1907 by Sir John Williams; Amy Mulligan says twelve poems are accepted as the canonical works of a historical Taliesin.",
    "Llawysgrif Peniarth 2, yn Llyfrgell Genedlaethol Cymru; dyddiwyd hi gan Daniel Huws i chwarter cyntaf y 14eg ganrif; 38 ffolio; collodd nifer o’i dail gwreiddiol gan gynnwys y cyntaf; Edward Lhuyd a’i henwodd yn Llyfr Taliessin yn yr 17eg ganrif; rhan o gasgliad Hengwrt a gasglwyd gan Robert Vaughan, a roddwyd i’r Llyfrgell Genedlaethol yn 1907 gan Syr John Williams; dywed Amy Mulligan fod deuddeg cerdd yn cael eu derbyn yn waith dilys Taliesin hanesyddol.")
ADD["cynan-garwyn"] = dict(en=[
    "## The bridge on the Nedd",
    "The Life of Cadog shows the great warrior choosing peace. There Cynan Carguinn, king of Rhieinwg, ravaged Brycheiniog and encamped on the Nedd, and when the clergy of Cadog’s house came and begged him for the land, he left it in peace.[[cite:g64-wcd-cynangarwyn]]",
    "## A gift to Beuno",
    "The Life of Beuno names the land Cynan gave to the saint, Gwyddelwern, and tells that on his deathbed he gave him a golden pin worth sixty cows. A triad counts his horse, Du Hir Tynnedig, among the Three Chief Steeds of the Island of Britain.[[cite:g64-wcd-cynangarwyn,ps-beuno]]",
    "## The Book of Taliesin",
    "The poem for Cynan comes down to us in the Book of Taliesin, Peniarth Manuscript 2 in the National Library of Wales, copied by a single scribe, probably in Glamorgan, in the first half of the fourteenth century; its first leaf is lost. Robert Vaughan kept it in his great library at Hengwrt, and from Peniarth it came to the National Library. Ifor Williams held that twelve of its poems could be the work of Taliesin himself, and the song for Cynan Garwyn is one of them.[[cite:nlw-taliesin,g10-mj-taliesin,g64-wcd-taliesin,g10-dwb-taliesin]]",
], cy=[
    "## Y bont ar afon Nedd",
    "Mae Buchedd Cadog yn dangos y rhyfelwr mawr yn dewis heddwch. Yno mae Cynan Carguinn, brenin Rhieinwg, yn anrheithio Brycheiniog ac yn gwersylla ar lan Nedd, a phan ddaeth clerigwyr tŷ Cadog ac erfyn arno am y tir, gadawodd ef mewn heddwch.[[cite:g64-wcd-cynangarwyn]]",
    "## Rhodd i Beuno",
    "Mae Buchedd Beuno yn enwi’r tir a roddodd Cynan i’r sant, Gwyddelwern, ac yn adrodd iddo roi iddo ar ei wely angau bin aur gwerth trigain o wartheg. Mae triawd yn cyfrif ei geffyl, Du Hir Tynnedig, ymhlith Tri Phrif Farch Ynys Prydain.[[cite:g64-wcd-cynangarwyn,ps-beuno]]",
    "## Llyfr Taliesin",
    "Daw’r gerdd i Gynan i lawr atom yn Llyfr Taliesin, Llawysgrif Peniarth 2 yn Llyfrgell Genedlaethol Cymru, a gopïwyd gan un copïydd, ym Morgannwg yn ôl pob tebyg, yn hanner cyntaf y bedwaredd ganrif ar ddeg; collwyd ei dalen gyntaf. Cadwodd Robert Vaughan hi yn ei lyfrgell fawr yn Hengwrt, ac o Beniarth daeth i’r Llyfrgell Genedlaethol. Daliai Ifor Williams y gallai deuddeg o’i cherddi fod yn waith Taliesin ei hun, ac mae’r gân i Gynan Garwyn yn un ohonynt.[[cite:nlw-taliesin,g10-mj-taliesin,g64-wcd-taliesin,g10-dwb-taliesin]]",
])

# ---------------------------------------------------------------- Cynon ap Clydno
CITES["pxk-cnn"] = wp("Cynon ap Clydno", "Cynon_ap_Clydno",
    "In the tale of Owain, Cynon finds a shining castle by the sea whose lord, a yellow-haired man, shares his home with twenty-four maidens; after his defeat by the black knight, the lord of the castle tends him and gives him a new horse for the journey home, and Cynon says he still has that palfrey; when Owain does not return, Arthur gathers 3,000 men and, with Cynon as his guide, searches for him; Cynon takes the role given to Calogrenant in other versions of the story.",
    "Yn stori Owain, mae Cynon yn dod o hyd i gaer ddisglair ar lan y môr, a’i harglwydd, gŵr pengoch-felyn, yn rhannu ei gartref â phedair morwyn ar hugain; wedi iddo gael ei orchfygu gan y marchog du, mae arglwydd y gaer yn ei ymgeleddu ac yn rhoi ceffyl newydd iddo ar gyfer y daith adref, a dywed Cynon fod y palffrai hwnnw ganddo o hyd; pan na ddychwel Owain, mae Arthur yn casglu 3,000 o wŷr a, chyda Chynon yn dywysydd, yn chwilio amdano; mae Cynon yn cymryd y rhan a roddir i Calogrenant mewn fersiynau eraill o’r stori.")
ADD["cynon-ap-clydno"] = dict(en=[
    "## The shining castle",
    "Cynon’s tale is full of wonders. At Arthur’s court he tells how he came to a castle where its lord greeted him and twenty-four maidens served him, how he threw water from a silver bowl on a marble slab beside a fountain, so that thunder roared, hail fell and birds sang, and how a knight on a black horse then rode at him and threw him. In Chrétien’s French romance of Ivain the same part is played by a knight called Calogrenant.[[cite:g29-bbc-owain,g64-wcd-cynon]]",
], cy=[
    "## Y gaer ddisglair",
    "Mae chwedl Cynon yn llawn rhyfeddodau. Yn llys Arthur mae’n adrodd sut y daeth at gastell lle cyfarchodd ei arglwydd ef a phedair morwyn ar hugain yn gweini arno, sut y taflodd ddŵr o gawg arian ar lech farmor wrth ffynnon, nes i’r daran ruo, i’r cenllysg ddisgyn ac i’r adar ganu, a sut y daeth marchog ar farch du i’w erbyn a’i fwrw i’r llawr. Yn rhamant Ffrangeg Chrétien am Ivain marchog o’r enw Calogrenant sy’n chwarae’r un rhan.[[cite:g29-bbc-owain,g64-wcd-cynon]]",
])

# ---------------------------------------------------------------- Mynyddog Mwynfawr
CITES["pxk-myn"] = wp("Mynyddog Mwynfawr", "Mynyddog_Mwynfawr",
    "Old Welsh Mynydawc Mwynvawr, Middle Welsh Mynyddawg Mwynfawr; the name Mynyddog is the adjectival form of mynydd ‘mountain’, i.e. ‘mountainous’; Gwlyget is described in the poem as Mynyddog’s steward.",
    "Hen Gymraeg Mynydawc Mwynvawr, Cymraeg Canol Mynyddawg Mwynfawr; ffurf ansoddeiriol mynydd yw’r enw Mynyddog, h.y. ‘mynyddig’; disgrifir Gwlyged yn y gerdd fel distain Mynyddog.")
CITES["pxk-myn-tl"] = wp("Traprain Law", "Traprain_Law",
    "About 220 m high; at its greatest a hill fort of about 16 ha (40 acres); generally thought to be the major settlement of the Votadini, the tribe that later became the kingdom of Gododdin, with Traprain Law possibly its capital before Din Eidyn; the Traprain Law Treasure, found in 1919 by Alexander Ormiston Curle, is over 24 kg of Roman-era silver, ‘the largest Roman silver hoard from anywhere outside the Roman Empire’, mostly table silver with early Christian items, dated by coins to the 5th century.",
    "Tua 220 m o uchder; ar ei mwyaf yn fryngaer o tua 16 ha (40 erw); credir yn gyffredinol mai yma oedd prif anheddiad y Votadini, y llwyth a ddaeth yn ddiweddarach yn deyrnas Gododdin, ac efallai mai Traprain Law oedd ei phrifddinas cyn Din Eidyn; mae Trysor Traprain Law, a gafwyd yn 1919 gan Alexander Ormiston Curle, yn dros 24 kg o arian o oes y Rhufeiniaid, ‘y celc mwyaf o arian Rhufeinig o unrhyw le y tu allan i’r Ymerodraeth Rufeinig’, llestri bwrdd yn bennaf gyda rhai eitemau Cristnogol cynnar, a ddyddir gan ddarnau arian i’r 5ed ganrif.")
ADD["mynyddog-mwynfawr"] = dict(en=[
    "## His name",
    "In the Welsh of the poem his name is written Mynydawc Mwynvawr. The Gododdin sings of gosgord mynydawc, the war band of Mynyddog, whose lives were the price of their feast of mead, after a year over mead and great their purpose.[[cite:g29-mj-gododdin-w,g38-gododdin-w]]",
    "## Traprain Law",
    "One of the places put forward for his court is the great hill of Traprain Law, about 220 metres high, where a hill fort of some forty acres once stood. It is thought to have been the chief stronghold of the Votadini, the people whose kingdom became Gododdin, and perhaps their capital before Din Eiddyn. In 1919 Alexander Curle found there more than twenty-four kilograms of Roman silver, mostly fine table silver with some early Christian pieces, buried in the fifth century: the largest hoard of Roman silver ever found outside the Roman Empire.[[cite:pxk-myn-tl]]",
], cy=[
    "## Ei enw",
    "Yng Nghymraeg y gerdd ysgrifennir ei enw yn Mynydawc Mwynvawr. Mae’r Gododdin yn canu am osgordd Mynyddog, y bu eu bywydau’n bris eu gwledd o fedd, wedi blwyddyn uwch medd a mawr eu harfaeth.[[cite:g29-mj-gododdin-w,g38-gododdin-w]]",
    "## Traprain Law",
    "Un o’r lleoedd a gynigiwyd ar gyfer ei lys yw bryn mawr Traprain Law, tua 220 metr o uchder, lle safai bryngaer o ryw ddeugain erw gynt. Credir mai hi oedd prif gadarnle’r Votadini, y bobl y daeth eu teyrnas yn Gododdin, ac efallai eu prifddinas cyn Din Eiddyn. Yn 1919 cafodd Alexander Curle yno dros bedwar cilogram ar hugain o arian Rhufeinig, llestri bwrdd cain yn bennaf gyda rhai darnau Cristnogol cynnar, a gladdwyd yn y bumed ganrif: y celc mwyaf o arian Rhufeinig a gafwyd erioed y tu allan i’r Ymerodraeth Rufeinig.[[cite:pxk-myn-tl]]",
])

# ---------------------------------------------------------------- Gwrthefyr
CITES["pxk-gwr"] = wp("Vortiporius", "Vortiporius",
    "The stone’s original location at the church is next to a meadow known locally as Parc yr Eglwys; local tradition holds that ploughing must not be done near the church; examination of the meadow showed evidence of large hut-circles; Eric Hamp suggests that Protector may be a Latin translation of Uoteporix, which has essentially the same meaning, a sort of explanatory gloss; the ogham inscription shows that Primitive Irish was still in use in this part of Britain at that time; in Geoffrey’s account Uortiporius ruled peacefully for four years after defeating the Saxons.",
    "Mae safle gwreiddiol y garreg wrth yr eglwys yn ymyl dôl a elwir yn lleol yn Barc yr Eglwys; yn ôl traddodiad lleol ni ddylid aredig ger yr eglwys; dangosodd archwiliad o’r ddôl olion cytiau crynion mawr; mae Eric Hamp yn awgrymu mai cyfieithiad Lladin o Uoteporix yw Protector, sydd â’r un ystyr i bob pwrpas, math o eglurhad; mae’r arysgrif ogam yn dangos bod yr Wyddeleg Gyntefig yn dal i gael ei defnyddio yn y rhan hon o Brydain bryd hynny; yn hanes Sieffre teyrnasodd Uortiporius mewn heddwch am bedair blynedd wedi trechu’r Saeson.")
ADD["gwrthefyr"] = dict(en=[
    "## Protector in two languages",
    "The Latin title on the stone, protector, was one the Romans in the last years of their Empire gave to notable leaders beyond their rule, and Voteporix no doubt bore it by inheritance. His name is cut in ogham too, VOTECORIGAS, for Irish settlers held land in Dyfed, and in the eighth century the Déisi of Waterford claimed its kings as kin.[[cite:g43-lloyd-deisi,st-voteporix]]",
    "## Castell Dwyran",
    "The stone came from the churchyard of Castell Dwyran, on the border of Pembrokeshire and Carmarthenshire, perhaps the chapel of a manor of the rulers of Dyfed. Found in 1895, it was given to the Carmarthenshire Museum in 1921, and it is kept there still at Abergwili.[[cite:g43-lloyd-deisi,st-voteporix,st-cofgar]]",
], cy=[
    "## Amddiffynnydd mewn dwy iaith",
    "Roedd y teitl Lladin ar y garreg, protector, yn un a roddai’r Rhufeiniaid ym mlynyddoedd olaf eu Hymerodraeth i arweinwyr nodedig y tu hwnt i’w rheolaeth, ac yn ddiau etifeddodd Voteporix ef. Mae ei enw wedi’i dorri mewn ogam hefyd, VOTECORIGAS, oherwydd daliai ymsefydlwyr Gwyddelig dir yn Nyfed, ac yn yr wythfed ganrif hawliai’r Déisi o Waterford ei brenhinoedd yn berthnasau.[[cite:g43-lloyd-deisi,st-voteporix]]",
    "## Castell Dwyran",
    "Daeth y garreg o fynwent Castell Dwyran, ar y ffin rhwng Sir Benfro a Sir Gaerfyrddin, capel maenor rheolwyr Dyfed efallai. Fe’i cafwyd yn 1895, a’i rhoi i Amgueddfa Sir Gaerfyrddin yn 1921, ac yno yn Abergwili y’i cedwir o hyd.[[cite:g43-lloyd-deisi,st-voteporix,st-cofgar]]",
])

# ---------------------------------------------------------------- Cadwaladr
CITES["pxk-cdw-name"] = wp("Cadwaladr", "Cadwaladr",
    "A given name and surname of Welsh origin meaning ‘battle-leader’; people with the name include Betsi Cadwaladr (1789–1860), Welsh nurse who served in the Crimean War; Dafydd Cadwaladr (1752–1834), Calvinistic Methodist preacher; Dilys Cadwaladr (1902–1979), Welsh poet; and Cadwaladr Bryner Jones (1872–1954), Welsh agriculturalist.",
    "Enw bedydd a chyfenw o darddiad Cymreig sy’n golygu ‘arweinydd brwydr’; ymhlith y bobl o’r enw mae Betsi Cadwaladr (1789–1860), nyrs o Gymru a wasanaethodd yn Rhyfel y Crimea; Dafydd Cadwaladr (1752–1834), pregethwr Methodist Calfinaidd; Dilys Cadwaladr (1902–1979), bardd; a Cadwaladr Bryner Jones (1872–1954), amaethwr.")
CITES["pxk-cdw-ll"] = wp("Llangadwaladr", "Llangadwaladr",
    "About 2 miles east of Aberffraw, a short distance from the ancient llys of the kings of Gwynedd, and reputed to have been their royal burial ground; the stone in the church reads ‘Catamanus rex sapientisimus opinatisimus omnium regum’, King Cadfan, most wise and renowned of all kings, and has been at Llangadwaladr since the 7th century; until Disestablishment in 1920 the right to appoint the priest lay with the monarch rather than the bishop.",
    "Tua 2 filltir i’r dwyrain o Aberffraw, pellter byr o hen lys brenhinoedd Gwynedd, a dywedir mai yno oedd eu mynwent frenhinol; mae’r garreg yn yr eglwys yn darllen ‘Catamanus rex sapientisimus opinatisimus omnium regum’, Cadfan frenin, doethaf ac enwocaf o’r holl frenhinoedd, ac mae wedi bod yn Llangadwaladr er y 7fed ganrif; hyd y Datgysylltiad yn 1920 y frenhiniaeth ac nid yr esgob a benodai’r offeiriad.")
ADD["cadwaladr"] = dict(en=[
    "## The burial ground of kings",
    "Llangadwaladr lies near Aberffraw, where the kings of Gwynedd held court, and about 615 they founded a royal monastery there. The church was called Eglwys Ael, and it is best known as the burial place of King Cadfan, Cadwaladr’s grandfather, whose stone of the seventh century still reads Catamanus rex sapientisimus opinatisimus omnium regum, King Cadfan, the wisest and most renowned of all kings. When Cadwaladr died his body was brought back there, and the church was named for him. It kept its royal link for centuries: it stayed in the Crown’s hands until 1920.[[cite:g29-nct-llangadwaladr,g29-lbs-cadwaladr]]",
    "## A name that lived",
    "The Welsh never let the name go. By the seventh century the dragon was known as the red dragon of Cadwaladr, and marching to Bosworth in 1485 Henry Tudor, who claimed descent from him, flew it on the white and green of the Tudors, the beginning of the flag of Wales today. Betsi Cadwaladr, daughter of the Bala preacher Dafydd Cadwaladr, carried the name to the Crimea as a nurse at Scutari and Balaclava, and Wales’s largest health board now bears it.[[cite:g15-bbc-flagwar,g29-dwb-cadwaladr,pi-betsi-dwb,g47-bbc-betsi2012]]",
], cy=[
    "## Mynwent y brenhinoedd",
    "Saif Llangadwaladr ger Aberffraw, lle cadwai brenhinoedd Gwynedd lys, a thua 615 sefydlasant fynachlog frenhinol yno. Eglwys Ael oedd enw’r eglwys, ac mae’n fwyaf adnabyddus fel man claddu’r brenin Cadfan, taid Cadwaladr, y mae ei garreg o’r seithfed ganrif yn dal i ddarllen Catamanus rex sapientisimus opinatisimus omnium regum, y brenin Cadfan, y doethaf a’r enwocaf o’r holl frenhinoedd. Pan fu farw Cadwaladr dygwyd ei gorff yn ôl yno, ac enwyd yr eglwys ar ei ôl. Cadwodd ei chyswllt brenhinol am ganrifoedd: bu yn nwylo’r Goron hyd 1920.[[cite:g29-nct-llangadwaladr,g29-lbs-cadwaladr]]",
    "## Enw a fu fyw",
    "Ni ollyngodd y Cymry’r enw erioed. Erbyn y seithfed ganrif gelwid y ddraig yn ddraig goch Cadwaladr, ac wrth ymdeithio i Bosworth yn 1485 chwifiodd Harri Tudur, a hawliai ei fod o’i linach, hi ar wyn a gwyrdd y Tuduriaid, dechrau baner Cymru heddiw. Cariodd Betsi Cadwaladr, merch y pregethwr Dafydd Cadwaladr o’r Bala, yr enw i’r Crimea fel nyrs yn Scutari a Balaclafa, ac mae bwrdd iechyd mwyaf Cymru yn ei ddwyn heddiw.[[cite:g15-bbc-flagwar,g29-dwb-cadwaladr,pi-betsi-dwb,g47-bbc-betsi2012]]",
])

# ---------------------------------------------------------------- Talhaearn
CITES["pxk-tal"] = wp("Talhaearn Tad Awen", "Talhaearn_Tad_Awen",
    "One of the earliest, if not the earliest, named poets to have composed and performed in Welsh; with Aneirin and Taliesin, who may have been slightly younger, he belongs to the first generation of the Cynfeirdd, the ‘first poets’; he is mentioned in Angar Kyfyndawt, a Middle Welsh poem preserved only in the Book of Taliesin, where Taliesin speaks once of Cian and twice of Talhaearn, and praises Talhaearn as the ‘greatest of the wise men’ (mwyhaf y sywedyd).",
    "Un o’r beirdd enwog cynharaf, os nad y cynharaf oll, i gyfansoddi a datgan yn Gymraeg; gydag Aneirin a Thaliesin, a allai fod ychydig yn iau, mae’n perthyn i genhedlaeth gyntaf y Cynfeirdd; fe’i crybwyllir yn Angar Kyfyndawt, cerdd Gymraeg Canol a gadwyd yn Llyfr Taliesin yn unig, lle mae Taliesin yn sôn unwaith am Gian a dwywaith am Dalhaearn, ac yn moli Talhaearn fel ‘mwyhaf y sywedydd’, y mwyaf o’r doethion.")
CITES["pxk-tal-ll"] = wp("Llanfair Talhaiarn", "Llanfair_Talhaiarn",
    "John Jones (Talhaiarn), poet and architect, was born in January 1810 and died in October 1869; he was born at the Harp Inn, now known as Hafod y Gân; the village lies on the flood plain of the river Elwy, crossed by an ancient three-arched bridge.",
    "Ganwyd John Jones (Talhaiarn), bardd a phensaer, ym mis Ionawr 1810 a bu farw ym mis Hydref 1869; fe’i ganwyd yn y Delyn, a elwir bellach yn Hafod y Gân; saif y pentref ar orlifdir afon Elwy, a chroesir hi gan hen bont dri bwa.")
ADD["talhaearn"] = dict(en=[
    "## The greatest of the wise",
    "Talhaearn belongs to the first generation of the poets of Welsh. The History of the Britons names him first of five, Talhaearn Tad Awen, the father of the muse, with Neirin, Taliesin, Blwchfardd and Cian, all famed for poetry in the days of the wars against Ida.[[cite:ho-hb,ps-aneirin]]",
    "## Hafod y Gân",
    "The poet who took his name, John Jones, Talhaiarn, lived from 1810 to 1869. The inn where he was born, the Harp at Llanfair Talhaearn, on the banks of the Elwy by its old three-arched bridge, is now called Hafod y Gân, the summer house of song.[[cite:pxk-tal-ll]]",
], cy=[
    "## Y mwyaf o’r doethion",
    "Perthyn Talhaearn i genhedlaeth gyntaf beirdd y Gymraeg. Mae Hanes y Brytaniaid yn ei enwi’n gyntaf o bump, Talhaearn Tad Awen, gyda Neirin, Taliesin, Blwchfardd a Chian, i gyd yn enwog am eu prydyddiaeth yn nyddiau’r rhyfeloedd yn erbyn Ida.[[cite:ho-hb,ps-aneirin]]",
    "## Hafod y Gân",
    "Bu’r bardd a gymerodd ei enw, John Jones, Talhaiarn, fyw o 1810 hyd 1869. Gelwir y dafarn lle’i ganwyd, y Delyn yn Llanfair Talhaearn, ar lan afon Elwy wrth ei hen bont dri bwa, yn Hafod y Gân bellach.[[cite:pxk-tal-ll]]",
])

# ---------------------------------------------------------------- Cadwallon Lawhir
CITES["pxk-cdl"] = wp("Llaneilian", "Llaneilian",
    "The parish contains the remains of Llys Caswallon, traditionally associated with the court of Cadwallon Lawhir; St Eilian’s Church is Grade I listed, a clas church, with a 12th-century tower, a 14th-century chapel, and a nave and chancel of the 15th century; the chancel has a 15th-century rood screen; a painting of a skeleton bears the words ‘Colyn angau yw pechod’ (The sting of death is sin); Saint Eilian was a 6th-century saint who came from Rome and lived as a hermit in the north of Anglesey, his feast day 13 January; Mynydd Eilian is 177 metres high; the first lighthouse at Point Lynas was built in 1779 and replaced in 1835 on the hilltop; on a clear day the Isle of Man can be seen from the north coast of Anglesey.",
    "Yn y plwyf mae olion Llys Caswallon, a gysylltir yn draddodiadol â llys Cadwallon Lawhir; mae Eglwys Eilian yn rhestredig Gradd I, eglwys clas, gyda thŵr o’r 12fed ganrif, capel o’r 14eg ganrif, a chorff a changell o’r 15fed ganrif; yn y gangell mae croglen o’r 15fed ganrif; mae llun o sgerbwd yn dwyn y geiriau ‘Colyn angau yw pechod’; sant o’r 6ed ganrif oedd Eilian a ddaeth o Rufain ac a fu’n byw fel meudwy yng ngogledd Môn, a’i ŵyl ar 13 Ionawr; mae Mynydd Eilian yn 177 metr o uchder; codwyd y goleudy cyntaf ar Drwyn Eilian yn 1779 a chodwyd un newydd ar ben y bryn yn 1835; ar ddiwrnod clir gellir gweld Ynys Manaw o arfordir gogleddol Môn.")
ADD["cadwallon-lawhir"] = dict(en=[
    "## The parish of Llaneilian",
    "Llys Caswallon, probably named after him, lies on Mynydd Eilian, a little south of the church of Llaneilian. That church, once a clas, is listed at Grade I: its tower, with its pyramid spire of stone, is of the twelfth century, its nave and chancel of the late fifteenth, dated by consecration crosses of 1480 and 1481, and St Eilian’s chapel of the fourteenth, joined to the chancel by a passage of 1614. Its rood screen of the same late age survives, and on the coving of the loft is painted a skeleton bearing the Welsh words Colyn angau yw pechod, the sting of death is sin. Eilian himself, by tradition, came from Rome with his family and his oxen and built his church in the time of Caswallon Lawhir.[[cite:g45-wcd-cadwallon,g45-lbs-elian,g70-cadw-llaneilian,g70-coflein-llaneilian]]",
    "## Eilian’s well",
    "Near the shore below the church is Ffynnon Eilian, where water springs from a crag in the cliffs and a little chapel once stood over it. People came from all the counties of North Wales to make offerings there, for blessings on their cattle and their corn and for cures, and Porth Eilian and Pwynt y Leinws close by keep the saint’s memory on this northern coast of the island that Cadwallon won.[[cite:g45-coflein-ffynnoneilian,g45-lbs-elian]]",
], cy=[
    "## Plwyf Llaneilian",
    "Mae Llys Caswallon, a enwyd ar ei ôl mae’n debyg, ar Fynydd Eilian, ychydig i’r de o eglwys Llaneilian. Mae’r eglwys honno, a fu’n glas gynt, yn rhestredig Gradd I: o’r ddeuddegfed ganrif y mae ei thŵr, â’i feindwr carreg pyramidaidd, o ddiwedd y bymthegfed ei chorff a’i changell, a ddyddiwyd gan groesau cysegru 1480 a 1481, ac o’r bedwaredd ar ddeg gapel Eilian, a gysylltwyd â’r gangell gan dramwyfa yn 1614. Mae ei chroglen o’r un oes ddiweddar wedi goroesi, ac ar lofft y groglen mae sgerbwd wedi’i baentio a’r geiriau Colyn angau yw pechod. Daeth Eilian ei hun, yn ôl traddodiad, o Rufain gyda’i deulu a’i ychen a chodi ei eglwys yn amser Caswallon Lawhir.[[cite:g45-wcd-cadwallon,g45-lbs-elian,g70-cadw-llaneilian,g70-coflein-llaneilian]]",
    "## Ffynnon Eilian",
    "Ger y lan islaw’r eglwys mae Ffynnon Eilian, lle mae dŵr yn tarddu o graig yn y clogwyni ac y safai capel bach drosti gynt. Deuai pobl o holl siroedd Gogledd Cymru i offrymu yno, am fendith ar eu gwartheg a’u hŷd ac am wellhad, ac mae Porth Eilian a Phwynt y Leinws gerllaw yn cadw cof y sant ar arfordir gogleddol yr ynys a enillodd Cadwallon.[[cite:g45-coflein-ffynnoneilian,g45-lbs-elian]]",
])

# ---------------------------------------------------------------- Clydno Eidyn
CITES["pxk-cly-rock"] = wp("Castle Rock, Edinburgh", "Castle_Rock,_Edinburgh",
    "The summit is 130 m above sea level and the cliffs rise up to 80 m from the land around; the rock formed about 350 million years ago, in the early Carboniferous period, the remains of a volcanic pipe.",
    "Mae’r copa 130 m uwchlaw’r môr ac mae’r clogwyni’n codi hyd at 80 m o’r tir o’u cwmpas; ffurfiwyd y graig tua 350 miliwn o flynyddoedd yn ôl, yn y cyfnod Carbonifferaidd cynnar, olion pibell folcanig.")
CITES["pxk-cly-llr"] = wp("Llanrwst", "Llanrwst",
    "St Grwst was a 6th-century saint from whom Llanrwst takes its name; the first church dedicated to him stood on a site now occupied by Seion Methodist Chapel; a second church was built a short distance south, on the banks of the Conwy, on a site given about 1170 by Rhun ap Nefydd Hardd of the royal family of Gwynedd; it was replaced by the present building in the late 15th century; the church holds the stone coffin of Llywelyn the Great and is Grade I listed; Pont Fawr was built in 1636 by Sir Richard Wynn of Gwydir, a three-arched stone bridge said to have been designed by Inigo Jones.",
    "Sant o’r 6ed ganrif oedd Grwst, ac ohono y cymer Llanrwst ei henw; safai’r eglwys gyntaf a gysegrwyd iddo ar safle sydd bellach dan Gapel Methodist Seion; codwyd ail eglwys bellter byr i’r de, ar lan afon Conwy, ar safle a roddwyd tua 1170 gan Rhun ap Nefydd Hardd o deulu brenhinol Gwynedd; daeth yr adeilad presennol yn ei lle ddiwedd y 15fed ganrif; yn yr eglwys mae arch garreg Llywelyn Fawr ac mae’n rhestredig Gradd I; codwyd y Bont Fawr yn 1636 gan Syr Richard Wynn o Wydir, pont gerrig dri bwa y dywedir mai Inigo Jones a’i cynlluniodd.")
ADD["clydno-eidyn"] = dict(en=[
    "## The rock of Eidyn",
    "Din Eidyn, the stronghold that gave Clydno his name, is Edinburgh, and from there, the Gododdin tells, the host of three hundred marched to Catraeth to win it back from the Saxons.[[cite:ps-aneirin]]",
    "## His grandson’s town",
    "In Wales, Clydno’s line lives on through his grandson Grwst, son of his daughter Euronwy, who is the patron of Llanrwst, where Rhaeadr Rwst also bears his name. In the Gwydir Chapel beside the church, built by Sir Richard Wynn, lies the stone coffin of Llywelyn the Great, brought from Maenan at the Dissolution. Nearby the Pont Fawr, dated 1636, carries the road over the Conwy on three arches, and long tradition gives its design to Inigo Jones.[[cite:g70-lbs-grwst,g23-lewis-llanrwst,g23-cadw-pontfawr]]",
], cy=[
    "## Craig Eidyn",
    "Caeredin yw Din Eidyn, y gaer a roddodd ei enw i Glydno, ac oddi yno, medd y Gododdin, yr ymdeithiodd y llu o dri chant i Gatraeth i’w hennill yn ôl oddi ar y Saeson.[[cite:ps-aneirin]]",
    "## Tref ei ŵyr",
    "Yng Nghymru mae llinach Clydno’n parhau drwy ei ŵyr Grwst, mab ei ferch Euronwy, nawddsant Llanrwst, lle mae Rhaeadr Rwst hefyd yn dwyn ei enw. Yng Nghapel Gwydir wrth ymyl yr eglwys, a godwyd gan Syr Richard Wynn, gorwedd arch garreg Llywelyn Fawr, a ddygwyd o Faenan adeg y Diddymu. Gerllaw mae’r Bont Fawr, a ddyddiwyd 1636, yn cario’r ffordd dros afon Conwy ar dri bwa, ac mae traddodiad hir yn priodoli ei chynllun i Inigo Jones.[[cite:g70-lbs-grwst,g23-lewis-llanrwst,g23-cadw-pontfawr]]",
])
