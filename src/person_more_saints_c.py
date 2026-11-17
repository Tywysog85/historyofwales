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
    "The Pabo stone is a slab of Flintshire sandstone of the late fourteenth century, and it shows the king himself: a bearded man wearing a crown, a sceptre in his right hand, his head resting on a cushion beneath an arch, with flowers all around him. Today it stands upright against the north wall inside the church.[[cite:pxk-pabo-ch]]",
    "## St Pabo’s, Llanbabo",
    "The little church near Llyn Alaw is mostly of the twelfth century, forty-five feet long and fourteen and a half wide, and it was already standing when the Norwich Valuation recorded it in 1254. Over its south doorway three weathered stone heads, probably of the twelfth century, look down beside stones carved in zigzags. It is listed at Grade II*.[[cite:pxk-pabo-ch]]",
], cy=[
    "## Y brenin ar y garreg",
    "Slab o dywodfaen sir y Fflint o ddiwedd y bedwaredd ganrif ar ddeg yw carreg Pabo, ac mae’n dangos y brenin ei hun: gŵr barfog yn gwisgo coron, teyrnwialen yn ei law dde, ei ben yn gorffwys ar glustog dan fwa, a blodau o’i gwmpas i gyd. Heddiw saif ar ei thraed yn erbyn y mur gogleddol y tu mewn i’r eglwys.[[cite:pxk-pabo-ch]]",
    "## Eglwys Pabo, Llanbabo",
    "O’r ddeuddegfed ganrif y mae’r rhan fwyaf o’r eglwys fach ger Llyn Alaw, pedair troedfedd a deugain o hyd a phedair troedfedd ar ddeg a hanner o led, ac roedd yn sefyll eisoes pan gofnododd Trethiant Norwich hi yn 1254. Uwchben ei drws deheuol mae tri phen carreg treuliedig, o’r ddeuddegfed ganrif mae’n debyg, yn edrych i lawr wrth ymyl cerrig wedi’u cerfio’n igam-ogam. Mae’n rhestredig Gradd II*.[[cite:pxk-pabo-ch]]",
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
    "His fortress still rises above the Clyde. Dumbarton Rock is a plug of volcanic basalt 240 feet high, and its British name, Alt Clut, means the Rock of the Clyde; the Gaels called it Dùn Breatainn, the fortress of the Britons. From the fifth century to the ninth it was the heart of the free British kingdom of Strathclyde, and no stronghold in Scotland has a longer recorded history.[[cite:pxk-rhy-dum]]",
    "## A grave in Llŷn",
    "Wales kept him as one of its own. The Stanzas of the Graves in the Black Book of Carmarthen place the grave of Rhydderch at Aber-erch, by Pwllheli in Llŷn.[[cite:pxk-rhy-dwb]]",
], cy=[
    "## Craig Clud",
    "Mae ei gaer yn dal i godi uwchben afon Clud. Plwg o fasalt folcanig 240 troedfedd o uchder yw Craig Dumbarton, ac ystyr ei henw Brythoneg, Alt Clut, yw Craig Clud; Dùn Breatainn oedd enw’r Gwyddyl arni, caer y Brythoniaid. O’r bumed ganrif hyd y nawfed hi oedd calon teyrnas Frythonig rydd Ystrad Clud, ac nid oes gan unrhyw amddiffynfa yn yr Alban hanes cofnodedig hwy.[[cite:pxk-rhy-dum]]",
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
    "## Summers at Meifod",
    "Brochwel made Meifod, in the valley of the Efyrnwy, his summer home, and there his son Tysilio founded his church. Its churchyard is a great one, and it once held three churches, Eglwys Gwyddfarch, Eglwys Fair and Eglwys Tysilio. In 1156 Madog ap Maredudd, the last prince of all Powys, raised a church of Mary there, and inside is the Meifod slab, carved in the late ninth or early tenth century with a great cross and a smaller cross in a circle. In 2003 and again in 2015 the National Eisteddfod came to Meifod, to the summer home of the king of the land of Brochwel.[[cite:pxk-bro-mei]]",
], cy=[
    "## Lle safai Pengwern",
    "Ni ŵyr neb i sicrwydd ymhle ar fryn Amwythig y safai neuadd Pengwern Brochwel: mae rhai yn ei gosod lle codwyd y castell yn ddiweddarach, eraill ar safle hen eglwys St Chad.[[cite:pxk-bro-dwb]]",
    "## Hafau ym Meifod",
    "Gwnaeth Brochwel Feifod, yn nyffryn Efyrnwy, yn gartref haf iddo, ac yno sefydlodd ei fab Tysilio ei eglwys. Mae ei mynwent yn un fawr, ac ar un adeg roedd tair eglwys ynddi, Eglwys Gwyddfarch, Eglwys Fair ac Eglwys Tysilio. Yn 1156 cododd Madog ap Maredudd, tywysog olaf Powys gyfan, eglwys i Fair yno, ac oddi mewn mae carreg Meifod, a gerfiwyd ddiwedd y nawfed ganrif neu ddechrau’r ddegfed gyda chroes fawr a chroes lai mewn cylch. Yn 2003 ac eto yn 2015 daeth yr Eisteddfod Genedlaethol i Feifod, i gartref haf brenin gwlad Brochwel.[[cite:pxk-bro-mei]]",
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
    "The Life of Cadog shows the great warrior choosing peace. Cynan, there called a king of Rheinwg, was set on a raid into Glamorgan, and its king begged the clergy of Cadog’s house to plead for him. When they came to the river Nedd and could not cross, one of them climbed a tree, and the tree bent down until it made a bridge to the far bank. Cynan saw the saint’s power, gave up his plans, and proclaimed peace over all the land. The story has been dated to about 577.[[cite:pxk-cyn,pxk-cyn-cy]]",
    "## A gift to Beuno",
    "The Welsh Life of Beuno names the land Cynan gave to the saint: Gwyddelwern, in Edeirnion. Some of the old pedigrees give the name of his queen, Gwenwynwyn.[[cite:pxk-cyn]]",
    "## The Book of Taliesin",
    "The poem for Cynan comes down to us in the Book of Taliesin, Peniarth Manuscript 2 in the National Library of Wales, written in the first quarter of the fourteenth century on thirty-eight leaves; its first leaf and others are lost. Edward Lhuyd gave it its name in the seventeenth century, Robert Vaughan kept it in his great library at Hengwrt, and Sir John Williams gave it to the nation in 1907. Of the poems in it, twelve are accepted as the work of Taliesin himself, and the song for Cynan Garwyn is one of them.[[cite:pxk-cyn-bt,ps-cynan-garwyn-cy]]",
], cy=[
    "## Y bont ar afon Nedd",
    "Mae Buchedd Cadog yn dangos y rhyfelwr mawr yn dewis heddwch. Roedd Cynan, a elwir yno yn frenin Rheinwg, yn benderfynol o ymosod ar Forgannwg, ac erfyniodd ei brenin ar glerigwyr tŷ Cadog i eiriol drosto. Pan ddaethant at afon Nedd a methu croesi, dringodd un ohonynt goeden, a phlygodd y goeden nes gwneud pont i’r lan bellaf. Gwelodd Cynan nerth y sant, rhoddodd y gorau i’w gynlluniau, a chyhoeddi heddwch dros yr holl wlad. Dyddiwyd yr hanes i tua 577.[[cite:pxk-cyn,pxk-cyn-cy]]",
    "## Rhodd i Beuno",
    "Mae Buchedd Gymraeg Beuno yn enwi’r tir a roddodd Cynan i’r sant: Gwyddelwern, yn Edeirnion. Mae rhai o’r hen achau’n rhoi enw ei frenhines, Gwenwynwyn.[[cite:pxk-cyn]]",
    "## Llyfr Taliesin",
    "Daw’r gerdd i Gynan i lawr atom yn Llyfr Taliesin, Llawysgrif Peniarth 2 yn Llyfrgell Genedlaethol Cymru, a ysgrifennwyd yn chwarter cyntaf y bedwaredd ganrif ar ddeg ar dri deg ac wyth o ddail; collwyd ei ddeilen gyntaf ac eraill. Edward Lhuyd a roddodd ei enw iddo yn yr ail ganrif ar bymtheg, cadwodd Robert Vaughan ef yn ei lyfrgell fawr yn Hengwrt, a rhoddodd Syr John Williams ef i’r genedl yn 1907. O’r cerddi sydd ynddo, derbynnir deuddeg yn waith Taliesin ei hun, ac mae’r gân i Gynan Garwyn yn un ohonynt.[[cite:pxk-cyn-bt,ps-cynan-garwyn-cy]]",
])

# ---------------------------------------------------------------- Cynon ap Clydno
CITES["pxk-cnn"] = wp("Cynon ap Clydno", "Cynon_ap_Clydno",
    "In the tale of Owain, Cynon finds a shining castle by the sea whose lord, a yellow-haired man, shares his home with twenty-four maidens; after his defeat by the black knight, the lord of the castle tends him and gives him a new horse for the journey home, and Cynon says he still has that palfrey; when Owain does not return, Arthur gathers 3,000 men and, with Cynon as his guide, searches for him; Cynon takes the role given to Calogrenant in other versions of the story.",
    "Yn stori Owain, mae Cynon yn dod o hyd i gaer ddisglair ar lan y môr, a’i harglwydd, gŵr pengoch-felyn, yn rhannu ei gartref â phedair morwyn ar hugain; wedi iddo gael ei orchfygu gan y marchog du, mae arglwydd y gaer yn ei ymgeleddu ac yn rhoi ceffyl newydd iddo ar gyfer y daith adref, a dywed Cynon fod y palffrai hwnnw ganddo o hyd; pan na ddychwel Owain, mae Arthur yn casglu 3,000 o wŷr a, chyda Chynon yn dywysydd, yn chwilio amdano; mae Cynon yn cymryd y rhan a roddir i Calogrenant mewn fersiynau eraill o’r stori.")
ADD["cynon-ap-clydno"] = dict(en=[
    "## The shining castle",
    "Cynon’s tale is full of wonders. At the shining castle by the sea, its yellow-haired lord kept house with twenty-four maidens, and after Cynon’s bruising meeting with the black knight it was that lord who cared for him and gave him a fresh horse for the road home, a palfrey Cynon still had when he told the story. When Owain did not come back, Arthur gathered three thousand men, and Cynon led them. In the French romances the same part is played by a knight called Calogrenant.[[cite:pxk-cnn]]",
], cy=[
    "## Y gaer ddisglair",
    "Mae stori Cynon yn llawn rhyfeddodau. Yn y gaer ddisglair ar lan y môr, cadwai ei harglwydd penfelyn dŷ gyda phedair morwyn ar hugain, ac wedi i Gynon gyfarfod yn chwerw â’r marchog du, yr arglwydd hwnnw a’i hymgeleddodd ac a roddodd geffyl ffres iddo ar gyfer y ffordd adref, palffrai a oedd gan Gynon o hyd pan adroddodd y stori. Pan na ddaeth Owain yn ôl, casglodd Arthur dair mil o wŷr, a Chynon a’u harweiniodd. Yn y rhamantau Ffrangeg chwaraeir yr un rhan gan farchog o’r enw Calogrenant.[[cite:pxk-cnn]]",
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
    "In Old Welsh his name was written Mynydawc Mwynvawr. Mynyddog is the adjective from mynydd, a mountain, so that it means something like the mountainous one, and the poem names Gwlyged as the steward of his hall.[[cite:pxk-myn]]",
    "## Traprain Law",
    "One of the places put forward for his court is the great hill of Traprain Law, about 220 metres high, where a hill fort of some forty acres once stood. It is thought to have been the chief stronghold of the Votadini, the people whose kingdom became Gododdin, and perhaps their capital before Din Eiddyn. In 1919 Alexander Curle found there more than twenty-four kilograms of Roman silver, mostly fine table silver with some early Christian pieces, buried in the fifth century: the largest hoard of Roman silver ever found outside the Roman Empire.[[cite:pxk-myn-tl]]",
], cy=[
    "## Ei enw",
    "Mewn Hen Gymraeg ysgrifennid ei enw Mynydawc Mwynvawr. Mynyddog yw’r ansoddair o mynydd, fel ei fod yn golygu rhywbeth fel yr un mynyddig, ac mae’r gerdd yn enwi Gwlyged yn ddistain ei neuadd.[[cite:pxk-myn]]",
    "## Traprain Law",
    "Un o’r lleoedd a gynigiwyd ar gyfer ei lys yw bryn mawr Traprain Law, tua 220 metr o uchder, lle safai bryngaer o ryw ddeugain erw gynt. Credir mai hi oedd prif gadarnle’r Votadini, y bobl y daeth eu teyrnas yn Gododdin, ac efallai eu prifddinas cyn Din Eiddyn. Yn 1919 cafodd Alexander Curle yno dros bedwar cilogram ar hugain o arian Rhufeinig, llestri bwrdd cain yn bennaf gyda rhai darnau Cristnogol cynnar, a gladdwyd yn y bumed ganrif: y celc mwyaf o arian Rhufeinig a gafwyd erioed y tu allan i’r Ymerodraeth Rufeinig.[[cite:pxk-myn-tl]]",
])

# ---------------------------------------------------------------- Gwrthefyr
CITES["pxk-gwr"] = wp("Vortiporius", "Vortiporius",
    "The stone’s original location at the church is next to a meadow known locally as Parc yr Eglwys; local tradition holds that ploughing must not be done near the church; examination of the meadow showed evidence of large hut-circles; Eric Hamp suggests that Protector may be a Latin translation of Uoteporix, which has essentially the same meaning, a sort of explanatory gloss; the ogham inscription shows that Primitive Irish was still in use in this part of Britain at that time; in Geoffrey’s account Uortiporius ruled peacefully for four years after defeating the Saxons.",
    "Mae safle gwreiddiol y garreg wrth yr eglwys yn ymyl dôl a elwir yn lleol yn Barc yr Eglwys; yn ôl traddodiad lleol ni ddylid aredig ger yr eglwys; dangosodd archwiliad o’r ddôl olion cytiau crynion mawr; mae Eric Hamp yn awgrymu mai cyfieithiad Lladin o Uoteporix yw Protector, sydd â’r un ystyr i bob pwrpas, math o eglurhad; mae’r arysgrif ogam yn dangos bod yr Wyddeleg Gyntefig yn dal i gael ei defnyddio yn y rhan hon o Brydain bryd hynny; yn hanes Sieffre teyrnasodd Uortiporius mewn heddwch am bedair blynedd wedi trechu’r Saeson.")
ADD["gwrthefyr"] = dict(en=[
    "## Protector in two languages",
    "The scholar Eric Hamp has suggested that the Latin title on the stone is simply a translation of the king’s own name, for Uoteporix in British means much the same as Protector in Latin. The ogham on its edge shows that the Irish tongue was still spoken in this corner of Wales in his day.[[cite:pxk-gwr]]",
    "## Parc yr Eglwys",
    "The meadow beside Castell Dwyran church, Parc yr Eglwys, has shown the marks of large round huts, and an old local rule says that no one must plough near the church. In Geoffrey’s History, after his victory over the Saxons, Gwrthefyr ruled in peace for four years.[[cite:pxk-gwr]]",
], cy=[
    "## Amddiffynnydd mewn dwy iaith",
    "Awgrymodd yr ysgolhaig Eric Hamp mai cyfieithiad o enw’r brenin ei hun yw’r teitl Lladin ar y garreg, oherwydd mae Uoteporix yn y Frythoneg yn golygu bron yr un peth â Protector yn Lladin. Mae’r ogam ar ei hymyl yn dangos bod yr iaith Wyddeleg yn dal i gael ei siarad yn y gornel hon o Gymru yn ei ddydd.[[cite:pxk-gwr]]",
    "## Parc yr Eglwys",
    "Mae’r ddôl wrth ymyl eglwys Castell Dwyran, Parc yr Eglwys, wedi dangos olion cytiau crynion mawr, ac mae hen reol leol yn dweud na ddylai neb aredig yn agos at yr eglwys. Yn Hanes Sieffre, wedi ei fuddugoliaeth dros y Saeson, teyrnasodd Gwrthefyr mewn heddwch am bedair blynedd.[[cite:pxk-gwr]]",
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
    "Llangadwaladr lies two miles east of Aberffraw, close to the old royal court, and it is said to have been the burial ground of the kings of Gwynedd. The stone of his grandfather has been there since the seventh century, and its Latin still reads Catamanus rex sapientisimus opinatisimus omnium regum. The church kept its royal link for centuries: until 1920 its priest was chosen by the Crown and not by the bishop.[[cite:pxk-cdw-ll]]",
    "## A name that lived",
    "Cadwaladr means battle-leader, and the Welsh never let the name go. Betsi Cadwaladr, the nurse who served in the Crimea, carried it, and so did the preacher Dafydd Cadwaladr, the poet Dilys Cadwaladr, and Cadwaladr Bryner Jones, the agriculturalist.[[cite:pxk-cdw-name]]",
], cy=[
    "## Mynwent y brenhinoedd",
    "Saif Llangadwaladr ddwy filltir i’r dwyrain o Aberffraw, yn agos at yr hen lys brenhinol, a dywedir mai yno oedd mynwent brenhinoedd Gwynedd. Mae carreg ei daid wedi bod yno er y seithfed ganrif, ac mae ei Lladin yn dal i ddarllen Catamanus rex sapientisimus opinatisimus omnium regum. Cadwodd yr eglwys ei chysylltiad brenhinol am ganrifoedd: hyd 1920 y Goron ac nid yr esgob a ddewisai ei hoffeiriad.[[cite:pxk-cdw-ll]]",
    "## Enw a fu fyw",
    "Ystyr Cadwaladr yw arweinydd brwydr, ac ni ollyngodd y Cymry’r enw erioed. Fe’i dygwyd gan Betsi Cadwaladr, y nyrs a wasanaethodd yn y Crimea, a chan y pregethwr Dafydd Cadwaladr, y bardd Dilys Cadwaladr, a Cadwaladr Bryner Jones, yr amaethwr.[[cite:pxk-cdw-name]]",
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
    "Talhaearn belongs to the first generation of the Cynfeirdd, the earliest poets of Welsh, perhaps a little older than Aneirin and Taliesin. A Middle Welsh poem kept only in the Book of Taliesin, Angar Kyfyndawt, has Taliesin himself speak of him twice, and call him mwyhaf y sywedydd, the greatest of the wise men.[[cite:pxk-tal]]",
    "## Hafod y Gân",
    "The poet who took his name, John Jones, Talhaiarn, lived from 1810 to 1869. The inn where he was born, the Harp at Llanfair Talhaearn, on the banks of the Elwy by its old three-arched bridge, is now called Hafod y Gân, the summer house of song.[[cite:pxk-tal-ll]]",
], cy=[
    "## Y mwyaf o’r doethion",
    "Mae Talhaearn yn perthyn i genhedlaeth gyntaf y Cynfeirdd, beirdd cynharaf y Gymraeg, ychydig yn hŷn nag Aneirin a Thaliesin efallai. Mae cerdd Gymraeg Canol a gadwyd yn Llyfr Taliesin yn unig, Angar Kyfyndawt, yn rhoi Taliesin ei hun i sôn amdano ddwywaith, a’i alw yn fwyhaf y sywedydd, y mwyaf o’r doethion.[[cite:pxk-tal]]",
    "## Hafod y Gân",
    "Bu’r bardd a gymerodd ei enw, John Jones, Talhaiarn, fyw o 1810 hyd 1869. Gelwir y dafarn lle’i ganwyd, y Delyn yn Llanfair Talhaearn, ar lan afon Elwy wrth ei hen bont dri bwa, yn Hafod y Gân bellach.[[cite:pxk-tal-ll]]",
])

# ---------------------------------------------------------------- Cadwallon Lawhir
CITES["pxk-cdl"] = wp("Llaneilian", "Llaneilian",
    "The parish contains the remains of Llys Caswallon, traditionally associated with the court of Cadwallon Lawhir; St Eilian’s Church is Grade I listed, a clas church, with a 12th-century tower, a 14th-century chapel, and a nave and chancel of the 15th century; the chancel has a 15th-century rood screen; a painting of a skeleton bears the words ‘Colyn angau yw pechod’ (The sting of death is sin); Saint Eilian was a 6th-century saint who came from Rome and lived as a hermit in the north of Anglesey, his feast day 13 January; Mynydd Eilian is 177 metres high; the first lighthouse at Point Lynas was built in 1779 and replaced in 1835 on the hilltop; on a clear day the Isle of Man can be seen from the north coast of Anglesey.",
    "Yn y plwyf mae olion Llys Caswallon, a gysylltir yn draddodiadol â llys Cadwallon Lawhir; mae Eglwys Eilian yn rhestredig Gradd I, eglwys clas, gyda thŵr o’r 12fed ganrif, capel o’r 14eg ganrif, a chorff a changell o’r 15fed ganrif; yn y gangell mae croglen o’r 15fed ganrif; mae llun o sgerbwd yn dwyn y geiriau ‘Colyn angau yw pechod’; sant o’r 6ed ganrif oedd Eilian a ddaeth o Rufain ac a fu’n byw fel meudwy yng ngogledd Môn, a’i ŵyl ar 13 Ionawr; mae Mynydd Eilian yn 177 metr o uchder; codwyd y goleudy cyntaf ar Drwyn Eilian yn 1779 a chodwyd un newydd ar ben y bryn yn 1835; ar ddiwrnod clir gellir gweld Ynys Manaw o arfordir gogleddol Môn.")
ADD["cadwallon-lawhir"] = dict(en=[
    "## The parish of Llaneilian",
    "Llys Caswallon lies in the parish of Llaneilian, below Mynydd Eilian, a hill 177 metres high. Its church of St Eilian, once a clas, is listed at Grade I: its tower is of the twelfth century, its chapel of the fourteenth, and its nave and chancel of the fifteenth, with a rood screen of the same age and a painted skeleton bearing the Welsh words Colyn angau yw pechod, the sting of death is sin. Eilian himself, by tradition, came from Rome in the sixth century to live as a hermit in the north of Môn.[[cite:pxk-cdl]]",
    "## The lighthouse on the point",
    "Below the hill, on Point Lynas, the first lighthouse was built in 1779 and a new one raised on the hilltop in 1835, and on a clear day the Isle of Man can be seen across the sea from this northern coast of the island that Cadwallon won.[[cite:pxk-cdl]]",
], cy=[
    "## Plwyf Llaneilian",
    "Mae Llys Caswallon ym mhlwyf Llaneilian, islaw Mynydd Eilian, bryn 177 metr o uchder. Mae ei eglwys, eglwys Eilian, a fu’n glas gynt, yn rhestredig Gradd I: o’r ddeuddegfed ganrif y mae ei thŵr, o’r bedwaredd ar ddeg ei chapel, ac o’r bymthegfed ei chorff a’i changell, gyda chroglen o’r un oes a sgerbwd wedi’i baentio a’r geiriau Colyn angau yw pechod. Daeth Eilian ei hun, yn ôl traddodiad, o Rufain yn y chweched ganrif i fyw fel meudwy yng ngogledd Môn.[[cite:pxk-cdl]]",
    "## Y goleudy ar y trwyn",
    "Islaw’r bryn, ar Drwyn Eilian, codwyd y goleudy cyntaf yn 1779 a chodwyd un newydd ar ben y bryn yn 1835, ac ar ddiwrnod clir gellir gweld Ynys Manaw dros y môr o arfordir gogleddol yr ynys a enillodd Cadwallon.[[cite:pxk-cdl]]",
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
    "The rock of Din Eidyn, the stronghold that gave Clydno his name, is the core of an old volcano, formed some 350 million years ago. Its summit stands 130 metres above the sea and its cliffs rise up to 80 metres above the land around it, and Edinburgh Castle crowns it today.[[cite:pxk-cly-rock]]",
    "## His grandson’s town",
    "In Wales, Clydno’s line lives on through his grandson Grwst, who gave his name to Llanrwst. The first church of St Grwst stood where Seion chapel is now. About 1170 Rhun ap Nefydd Hardd, of the royal house of Gwynedd, gave a new site on the banks of the Conwy, and the church that stands there today was built late in the fifteenth century. It is listed at Grade I, and it keeps the stone coffin of Llywelyn the Great. Nearby, the Pont Fawr, built in 1636 by Sir Richard Wynn of Gwydir and said to have been designed by Inigo Jones, carries the road over the Conwy on three stone arches.[[cite:pxk-cly-llr]]",
], cy=[
    "## Craig Eidyn",
    "Craig Din Eidyn, y gaer a roddodd ei enw i Glydno, yw craidd hen losgfynydd, a ffurfiwyd tua 350 miliwn o flynyddoedd yn ôl. Saif ei chopa 130 metr uwchlaw’r môr ac mae ei chlogwyni’n codi hyd at 80 metr uwchlaw’r tir o’i chwmpas, ac mae Castell Caeredin ar ei phen heddiw.[[cite:pxk-cly-rock]]",
    "## Tref ei ŵyr",
    "Yng Nghymru, mae llinach Clydno yn byw drwy ei ŵyr Grwst, a roddodd ei enw i Lanrwst. Safai eglwys gyntaf Grwst lle mae capel Seion heddiw. Tua 1170 rhoddodd Rhun ap Nefydd Hardd, o deulu brenhinol Gwynedd, safle newydd ar lan afon Conwy, a chodwyd yr eglwys sy’n sefyll yno heddiw ddiwedd y bymthegfed ganrif. Mae’n rhestredig Gradd I, ac ynddi cedwir arch garreg Llywelyn Fawr. Gerllaw, mae’r Bont Fawr, a godwyd yn 1636 gan Syr Richard Wynn o Wydir ac y dywedir mai Inigo Jones a’i cynlluniodd, yn cario’r ffordd dros afon Conwy ar dri bwa carreg.[[cite:pxk-cly-llr]]",
])
