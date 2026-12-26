"""Goose blood tart, cacen waed gwyddau: a long read (story-goose-blood-tart.html, /en/long-reads/goose-blood-tart,
/cy/erthyglau/cacen-waed-gwyddau). Ifan's request of 25 December 2026, for Christmas.

Read for this page (no Wikipedia): Amgueddfa Cymru, "Christmas Food Traditions in Wales" and its Cymraeg twin (2010; the museum blocks the cloud,
so both were read in the PC's built-in browser) with the museum's film (YouTube Ra1yHIyeH_E, 4 min 52 s, no maker or date given); Welsh Fare on
People's Collection Wales (items 512968, 513776, 514000, 512811, the bread note under Unleavened Bread); Richard Williams, "A History of the
Parish of Llanbrynmair", Montgomeryshire Collections 19 (1886), pp. 311-313 (the terrier of 1775); T. G. Jones (Cyffin), "Welsh Proverbs, Triads,
and Truisms", Mont. Coll. 13 (1880), p. 323; vol. 6 (1873), pp. 27-28, Garthbeibio; vol. 22 (1888), p. 322, Christmas at Llanbrynmair; the Leighton deeds, Mont. Coll. 26 (1892), pp. 302 and 310; the Laws of Hywel Dda; Cadw on the
Llawr-y-glyn smithy; Trefeglwys community council; DWB on Iorwerth Peate; Annie Levy's blog (2014); Carwyn Graves (2023).
Left out: "18th century" for the tart (an outside recipe page, no source) and the name and year sometimes given for the film (not on the
museum's own pages). Miles between the villages measured on the National Grid. The method is in our own words.
"""
from lrkit import BY2, SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-gbt-")
_MW = "https://museum.wales/blog/1210/Christmas-Food-Traditions-in-Wales/"
_MC = "https://amgueddfa.cymru/blog/1210/Traddodiadaur-Nadolig-Bwyd/"
_FILM = "https://www.youtube.com/watch?v=Ra1yHIyeH_E"
_REC = "https://www.peoplescollection.wales/items/512968"
_WF = "https://www.peoplescollection.wales/story/513776"
_TIB = "https://www.peoplescollection.wales/items/514000"
_BREAD = "https://www.peoplescollection.wales/collections/513337"
_CYF = "https://www.peoplescollection.wales/items/512811"
_M19 = "https://archive.org/details/collectionshisto19powyuoft"
_M13 = "https://archive.org/details/montycollections13powyuoft"
_M26 = "https://archive.org/details/collectionshisto26powyuoft"
_M6 = "https://archive.org/details/montycollections06powyuoft"
_M22 = "https://archive.org/details/collectionshisto22powyuoft"
_LAW = "https://maryjones.us/ctexts/laws_hywel_dda.html"
_CADW = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=13858"
_TCC = "https://www.trefeglwyscc.com/area-information"
_DWB = "https://biography.wales/article/s6-PEAT-CYF-1901"
_LEVY = "https://kitchencounterculture121.wordpress.com/2014/01/05/goose-blood-tart-christmas-in-mid-wales/"
_NC = "https://nation.cymru/culture/goose-and-plygain-welsh-christmas-food-traditions/"
_OWEN = "https://archive.org/details/welshfolkcustoms00owen"

FIGS = {
    "gbt-flock": fig("Flock of geese at Cwm Celyn Farm - geograph.org.uk - 7641062.jpg", "Eirian Evans", SA2,
        "A flock of geese on a Welsh farm, at Cwm Celyn near Llansteffan in Carmarthenshire",
        "Haid o wyddau ar fferm Gymreig, yng Nghwm Celyn ger Llansteffan, Sir Gaerfyrddin", 3839, 2880),
    "gbt-trefeglwys": fig("St Michael's Church, Trefeglwys - geograph.org.uk - 7097388.jpg", "Penny Mayes", SA2,
        "The churchyard at Trefeglwys, the village the museum’s recipe came from",
        "Y fynwent yn Nhrefeglwys, y pentref y daeth rysáit yr amgueddfa ohono", 1024, 768),
    "gbt-staylittle": fig("Staylittle - geograph.org.uk - 8420758.jpg", "Peter McDermott", SA2,
        "Capel y Graig and its chapel house at Staylittle, Penffordd-las",
        "Capel y Graig a’r tŷ capel ym Mhenffordd-las", 5567, 3711),
    "gbt-llanbrynmair": fig("Farmland south of Llanbrynmair - geograph.org.uk - 4293189.jpg", "David Purchase", SA2,
        "Farmland south of Llanbrynmair, where the parson was owed a goose from every flock",
        "Tir fferm i’r de o Lanbryn-mair, lle’r oedd gŵydd o bob haid yn ddyledus i’r person", 2592, 1944),
    "gbt-smithy": fig("Gefail Llawr-y-glyn (2008).jpg", "Kačka a Ondra", BY2,
        "The smithy from Llawr-y-glyn, in the hills above Trefeglwys, as it stands today at St Fagans",
        "Gefail Llawr-y-glyn, o’r bryniau uwchlaw Trefeglwys, fel y mae heddiw yn Sain Ffagan", 3872, 2592),
}

CITES = dict([
    _src("mw", "Amgueddfa Cymru, Christmas Food Traditions", "Amgueddfa Cymru, Traddodiadau’r Nadolig: Bwyd", "Christmas Food Traditions in Wales",
         "Amgueddfa Cymru – Museum Wales, 10 May 2010", "Amgueddfa Cymru, 10 Mai 2010",
         "The goose on the Christmas table since late medieval times; the tart in Trefeglwys, Staylittle, Llanbrynmair and Llangurig, and nowhere else found so far; how it was made.",
         "Yr ŵydd ar fwrdd y Nadolig ers diwedd yr Oesoedd Canol; y gacen yn Nhrefeglwys, Penffordd-las, Llanbryn-mair a Llangurig, a neb wedi’i chael yn unman arall hyd yma; sut y’i gwneid.", _MW),
    _src("film", "Amgueddfa Cymru, Cacen Gwaed Gwyddau (film)", "Amgueddfa Cymru, Cacen Gwaed Gwyddau (ffilm)", "Cacen Gwaed Gwyddau | Traditional Goose Blood Tart",
         "Film from the museum’s archive, on YouTube since 2018", "Ffilm o archif yr amgueddfa, ar YouTube ers 2018",
         "The tart being made, in just under five minutes.", "Y gacen yn cael ei gwneud, mewn ychydig llai na phum munud.", _FILM),
    _src("rec", "Tibbott, Welsh Fare: Goose Blood Tart", "Tibbott, Welsh Fare: Goose Blood Tart", "Goose Blood Tart",
         "S. Minwel Tibbott, Amgueddfa Cymru, on People’s Collection Wales", "S. Minwel Tibbott, Amgueddfa Cymru, ar Gasgliad y Werin Cymru",
         "The recipe from Trefeglwys, with the amounts, and the note that the tart was an essential part of Christmas in the four districts.",
         "Y rysáit o Drefeglwys, gyda’r meintiau, a’r nodyn fod y gacen yn rhan hanfodol o’r Nadolig yn y pedair ardal.", _REC),
    _src("wf", "Tibbott, Welsh Fare, introduction", "Tibbott, Welsh Fare, cyflwyniad", "Welsh Fare, foreword and introduction",
         "S. Minwel Tibbott, Welsh Folk Museum, 1976, on People’s Collection Wales", "S. Minwel Tibbott, Amgueddfa Werin Cymru, 1976, ar Gasgliad y Werin Cymru",
         "Recipes gathered in Cymraeg on tape from the oldest people of Wales; some of the less palatable dishes kept for their history.",
         "Ryseitiau a gasglwyd yn Gymraeg ar dâp gan bobl hynaf Cymru; rhai bwydydd llai blasus wedi’u cadw am eu hanes.", _WF),
    _src("tib", "Amgueddfa Cymru, Minwel Tibbott", "Amgueddfa Cymru, Minwel Tibbott", "Minwel Tibbott conducting oral history field work, 1970",
         "Amgueddfa Cymru, on People’s Collection Wales", "Amgueddfa Cymru, ar Gasgliad y Werin Cymru",
         "She began in 1969, and interviewed, recorded and filmed women mostly in their eighties, whose memories went back to the end of the 1800s.",
         "Dechreuodd yn 1969, a bu’n holi, recordio a ffilmio menywod yn eu hwythdegau gan mwyaf, a’u cof yn ymestyn i ddiwedd y 1800au.", _TIB),
    _src("bread", "Tibbott, Welsh Fare: bread", "Tibbott, Welsh Fare: bara", "Welsh Fare, the bread recipes",
         "S. Minwel Tibbott, Amgueddfa Cymru, on People’s Collection Wales", "S. Minwel Tibbott, Amgueddfa Cymru, ar Gasgliad y Werin Cymru",
         "Under Unleavened Bread: soda bread at Pennant in Llanbryn-mair, bara cri at Bont Dolgadfan.",
         "Dan Unleavened Bread: bara soda ym Mhennant, Llanbryn-mair, a bara cri ym Mont Dolgadfan.", _BREAD),
    _src("cyf", "Tibbott, Welsh Fare: Toffee (Pennant)", "Tibbott, Welsh Fare: Cyflaith (Pennant)", "Toffee (Pennant, Montgomeryshire)",
         "S. Minwel Tibbott, Amgueddfa Cymru, on People’s Collection Wales", "S. Minwel Tibbott, Amgueddfa Cymru, ar Gasgliad y Werin Cymru",
         "The recipe for the pulled toffee of Christmas.", "Rysáit cyflaith y Nadolig.", _CYF),
    _src("ter", "The terrier of Llanbrynmair, 6 May 1775", "Terier Llanbryn-mair, 6 Mai 1775", "A History of the Parish of Llanbrynmair, pp. 311–313",
         "Richard Williams, Montgomeryshire Collections 19, Powys-land Club, 1886", "Richard Williams, Montgomeryshire Collections 19, Clwb Powysland, 1886",
         "The list of what every farm owed the church, with one goose from each flock of three goslings or more.",
         "Rhestr o’r hyn a oedd yn ddyledus i’r eglwys o bob fferm, gydag un ŵydd o bob haid o dri chyw neu fwy.", _M19),
    _src("lei", "Deeds of Leighton, 1578 and 1626", "Gweithredoedd Tre’r-llai, 1578 ac 1626", "Deeds relating to property in Leighton, Montgomeryshire, pp. 302 and 310",
         "Montgomeryshire Collections 26, Powys-land Club, 1892", "Montgomeryshire Collections 26, Clwb Powysland, 1892",
         "Leases with geese in the rent: two at Michaelmas in 1578, one fat goose at Christmas in 1626.",
         "Prydlesi â gwyddau yn y rhent: dwy adeg Gŵyl Mihangel yn 1578, ac un ŵydd dew adeg y Nadolig yn 1626.", _M26),
    _src("snow", "T. G. Jones (Cyffin), Welsh Proverbs (1880)", "T. G. Jones (Cyffin), Welsh Proverbs (1880)", "Welsh Proverbs, Triads, and Truisms, no. 692, p. 323",
         "Montgomeryshire Collections 13, Powys-land Club, 1880", "Montgomeryshire Collections 13, Clwb Powysland, 1880",
         "‘Pluo gwyddau’, feathering geese, said when it snows; and the Quarter Goose Fair at Llanrhaeadr-ym-Mochnant.",
         "‘Pluo gwyddau’ am fwrw eira; a’r ffair chwarter gŵydd yn Llanrhaeadr-ym-Mochnant.", _M13),
    _src("gar", "The Parish of Garthbeibio (1873)", "Plwyf Garthbeibio (1873)", "The Parish of Garthbeibio, pp. 27–28",
         "Montgomeryshire Collections 6, Powys-land Club, 1873", "Montgomeryshire Collections 6, Clwb Powysland, 1873",
         "Siôn de Benyon, the robber of the summer dwelling, and the goose his wife took to the prison.",
         "Siôn de Benyon, lleidr yr hafoty, a’r ŵydd a aeth ei wraig i’r carchar.", _M6),
    _src("xmas", "Williams, History of Llanbrynmair (1888)", "Williams, Hanes Llanbryn-mair (1888)", "A History of the Parish of Llanbrynmair, p. 322",
         "Richard Williams, Montgomeryshire Collections 22, Powys-land Club, 1888", "Richard Williams, Montgomeryshire Collections 22, Clwb Powysland, 1888",
         "Making cyflaith through the night of Christmas Eve, the bell from five to six and the carol singers at the plygain.",
         "Gwneud cyflaith drwy’r nos ar Noswyl Nadolig, y gloch o bump tan chwech a’r cantorion yn y plygain.", _M22),
    _src("law", "The Laws of Hywel Dda", "Cyfraith Hywel Dda", "The Laws of Hywel Dda",
         "Harleian MS 4353, in English translation", "Llawysgrif Harleian 4353, mewn cyfieithiad Saesneg",
         "What a farmer might do when he found geese in his corn.", "Yr hyn a gâi ffermwr ei wneud pan welai wyddau yn ei ŷd.", _LAW),
    _src("cadw", "Cadw, Llawr-y-glyn Smithy", "Cadw, Gefail Llawr-y-glyn", "Llawr-y-glyn Smithy, listed building 13858",
         "Cadw, full report", "Cadw, adroddiad llawn",
         "Probably late 18th century; stopped work in 1963; put up again at the museum in 1972.",
         "O ddiwedd y 18fed ganrif, yn ôl pob tebyg; peidiodd â gweithio yn 1963; ailgodwyd yn yr amgueddfa yn 1972.", _CADW),
    _src("tcc", "Trefeglwys Community Council", "Cyngor Cymuned Trefeglwys", "The History of the Local Area",
         "Trefeglwys Area Community Council", "Cyngor Cymuned Ardal Trefeglwys",
         "The draining of the Trannon valley in the 1870s, the quick blacksmiths of Staylittle and the Welsh-speaking farms of Llawr-y-glyn.",
         "Draenio dyffryn Trannon yn y 1870au, gofaint cyflym Penffordd-las a ffermydd Cymraeg Llawr-y-glyn.", _TCC),
    _src("dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Peate, Iorwerth Cyfeiliog (1901–1982)",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Born at Glan-llyn, Llanbryn-mair; head of the Welsh Folk Museum from 1948 until 1971.",
         "Ganed yng Nglan-llyn, Llanbryn-mair; pennaeth Amgueddfa Werin Cymru o 1948 hyd 1971.", _DWB),
    _src("levy", "Annie Levy, Goose Blood Tart (2014)", "Annie Levy, Goose Blood Tart (2014)", "Goose Blood Tart: Christmas in Mid-Wales",
         "Annie Levy, Kitchen Counter Culture, 5 January 2014", "Annie Levy, Kitchen Counter Culture, 5 Ionawr 2014",
         "The tart made again with the blood of two geese from the hills of Trefeglwys, and a neighbour’s memory of the plucking.",
         "Y gacen wedi’i gwneud eto â gwaed dwy ŵydd o fryniau Trefeglwys, ac atgof cymdoges am y pluo.", _LEVY),
    _src("nc", "Carwyn Graves, Nation.Cymru (2023)", "Carwyn Graves, Nation.Cymru (2023)", "Goose and Plygain: Welsh Christmas food traditions",
         "Carwyn Graves, Nation.Cymru, 24 December 2023", "Carwyn Graves, Nation.Cymru, 24 Rhagfyr 2023",
         "Goose for Christmas dinner into the 1980s, savoury goose blood puddings across Wales, and the Brecon Buff.",
         "Gŵydd i ginio Nadolig hyd y 1980au, pwdinau gwaed gwyddau sawrus ledled Cymru, a gŵydd Brycheiniog.", _NC),
    _src("owen", "Owen, Welsh Folk Customs, pp. 28–40", "Owen, Welsh Folk Customs, tt. 28–40", "Welsh Folk Customs, chapter 1, The Christmas Season",
         "Trefor M. Owen, National Museum of Wales, Cardiff, 1959", "Trefor M. Owen, Amgueddfa Genedlaethol Cymru, Caerdydd, 1959",
         "The Christmas goose pie of Llansanffraid in Montgomeryshire.", "Pastai gŵydd y Nadolig yn Llansanffraid, Sir Drefaldwyn.", _OWEN),
])

TITLE = "Goose Blood Tart: Montgomeryshire’s Own Christmas Treat"
TITLE_CY = "Cacen Waed Gwyddau: Danteithfwyd Nadolig Sir Drefaldwyn"

_T = [
 ("In the hills of Montgomeryshire there was a Christmas tart that was made with the blood of geese. It had currants in it, brown sugar, suet, spice and golden syrup, all baked between two layers of pastry, and it was sweet. People in Trefeglwys, Staylittle, Llanbrynmair and Llangurig remembered it as something no Christmas could do without.[[rec]] So far Amgueddfa Cymru has found no evidence of it being made anywhere else in Wales.[[mw]]",
  "Ym mryniau Sir Drefaldwyn roedd cacen Nadolig a wneid â gwaed gwyddau. Roedd cyrens ynddi, siwgr brown, siwet, sbeis a thriog melyn, y cyfan wedi’i grasu rhwng dwy haen o grwst, ac un felys oedd hi. Cofiai pobl Trefeglwys, Penffordd-las, Llanbryn-mair a Llangurig amdani fel rhywbeth na allai’r un Nadolig fod hebddo.[[rec]] Hyd yma nid yw Amgueddfa Cymru wedi cael tystiolaeth iddi gael ei gwneud yn unman arall yng Nghymru.[[mw]]"),
 ("In English it is a tart. In Cymraeg (Welsh) it is cacen waed gwyddau, goose blood cake, and the museum’s Welsh page calls it simply the Christmas cake of parts of the county.[[mw]] The valleys of the south had their loaf cake at Christmas.[[mw]] These four places had this.",
  "Tarten yw hi yn Saesneg. Cacen yw hi yn Gymraeg, a dywed yr amgueddfa mai hon oedd y gacen Nadolig mewn rhannau o’r sir.[[mw]] Teisen dorth oedd gan gymoedd y de adeg y Nadolig.[[mw]] Hon oedd gan y pedair ardal hyn."),
 ("|| Name in Cymraeg | Cacen waed gwyddau", "|| Enw Saesneg | Goose blood tart"),
 ("|| Where | Trefeglwys, Staylittle, Llanbrynmair and Llangurig, in Montgomeryshire (Powys today)", "|| Ble | Trefeglwys, Penffordd-las, Llanbryn-mair a Llangurig, yn Sir Drefaldwyn (Powys heddiw)"),
 ("|| When | December, when the geese were killed for Christmas", "|| Pryd | Rhagfyr, pan leddid y gwyddau at y Nadolig"),
 ("|| What was in it | Goose blood, currants, brown sugar, suet, mixed spice and golden syrup", "|| Beth oedd ynddi | Gwaed gwyddau, cyrens, siwgr brown, siwet, sbeis cymysg a thriog melyn"),
 ("|| How many geese | About three", "|| Sawl gŵydd | Tua thair"),
 ("|| Who saved the recipe | S. Minwel Tibbott of the Welsh Folk Museum, St Fagans", "|| Pwy achubodd y rysáit | S. Minwel Tibbott o Amgueddfa Werin Cymru, Sain Ffagan"),
 ("## A Goose in the Corn", "## Gŵydd yn yr Ŷd"),
 ("The Cymry have kept geese for a very long time. The laws of Hywel Dda had to deal with them, because geese walk where they like and they like corn. A man who found his neighbour’s geese in his crop could cut himself a stick, as long as from his elbow to the end of his little finger and as thick as he pleased, and kill them with it. That was only while they were in the corn. If he killed one outside it, he paid for it.[[law]]",
  "Mae’r Cymry’n cadw gwyddau ers amser maith iawn. Bu’n rhaid i gyfraith Hywel Dda ymdrin â nhw, am fod gwyddau’n cerdded lle y mynnant ac yn hoff o ŷd. Câi dyn a welai wyddau ei gymydog yn ei gnwd dorri ffon, cyhyd â’r pellter o’i benelin hyd flaen ei fys bach ac mor drwchus ag y dymunai, a’u lladd â hi. Dim ond tra oeddent yn yr ŷd y câi wneud hynny. Os lladdai un y tu allan iddo, talai amdani.[[law]]"),
 ("After the harvest it was another matter. Then the geese were turned out into the stubble on purpose, to pick up the grain that had been dropped, and they grew fat on what would otherwise have been lost. It cost the farmer next to nothing. Many farmers gave a goose to their tenants and workers at Michaelmas, 29 September, and kept the rest to fatten for the Christmas market.[[mw]]",
  "Wedi’r cynhaeaf roedd pethau’n wahanol. Bryd hynny gollyngid y gwyddau i’r sofl yn fwriadol, i bigo’r grawn a gollwyd, ac aent yn dew ar yr hyn a fyddai fel arall wedi mynd yn ofer. Ni chostiai fawr ddim i’r ffermwr. Rhoddai llawer o ffermwyr ŵydd i’w tenantiaid a’u gweithwyr adeg Gŵyl Mihangel, 29 Medi, a chadw’r lleill i’w pesgi at farchnad y Nadolig.[[mw]]"),
 ("!! gbt-flock", "!! gbt-flock"),
 ("Michaelmas had its own goose dinner. At Llanrhaeadr-ym-Mochnant there was a fair on that day known as the Quarter Goose Fair. Geese were roasted and cut in four, and people who could afford it bought a quarter from poorer neighbours, who made an honest penny that way.[[snow]] The goose had been the Christmas bird since late medieval times. Turkeys had come to Britain in the 1500s, but they were for the rich, and in the Welsh countryside they did not take the place of the goose until the second half of the 1900s.[[mw]]",
  "Roedd gan Ŵyl Mihangel ei chinio gŵydd ei hun. Yn Llanrhaeadr-ym-Mochnant cynhelid ffair y diwrnod hwnnw a elwid yn Quarter Goose Fair, y ffair chwarter gŵydd. Rhostid gwyddau a’u torri’n bedwar, a phrynai’r rhai a allai fforddio chwarter gan gymdogion tlotach, a enillai geiniog onest felly.[[snow]] Yr ŵydd oedd aderyn y Nadolig ers diwedd yr Oesoedd Canol. Daethai’r twrci i Brydain yn y 1500au, ond i’r cyfoethog yr oedd hwnnw, ac ni chymerodd le’r ŵydd yng nghefn gwlad Cymru tan ail hanner y 1900au.[[mw]]"),
 ("Geese were as good as money in this county. In 1578 a house at Leighton, near Welshpool, was let for £5 a year, two geese at Michaelmas, two capons at Christmas and two hens at Easter. In 1626 William Whittingham of Cilcewydd owed Edward Waties of Leighton ‘1 fat goose at Christmas’ on top of his rent.[[lei]] The church took its share as well. At Llanbrynmair a list of the parson’s dues was drawn up on 6 May 1775, and there among the lambs, the wool and the honey is this: ‘One goose out of every man’s flock where there are three Goselings at least is the due tithe’. If the flock was bigger than ten, it was still one goose.[[ter]]",
  "Roedd gŵydd cystal ag arian yn y sir hon. Yn 1578 gosodwyd tŷ yn Nhre’r-llai, ger y Trallwng, am £5 y flwyddyn, dwy ŵydd adeg Gŵyl Mihangel, dau gapwllt adeg y Nadolig a dwy iâr adeg y Pasg. Yn 1626 roedd ar William Whittingham o Gilcewydd un ŵydd dew bob Nadolig i Edward Waties o Dre’r-llai, ar ben ei rent.[[lei]] Câi’r eglwys ei chyfran hefyd. Yn Llanbryn-mair lluniwyd rhestr o ddegymau’r person ar 6 Mai 1775, ac yno, ymhlith yr ŵyn, y gwlân a’r mêl, nodir bod un ŵydd yn ddyledus o haid pob dyn a chanddo o leiaf dri chyw gŵydd. Os oedd mwy na deg yn yr haid, un ŵydd oedd hi o hyd.[[ter]]"),
 ("!! gbt-llanbrynmair", "!! gbt-llanbrynmair"),
 ("So geese had been counted, owed and handed over in this county for hundreds of years before anybody wrote down the tart.",
  "Felly bu cyfrif gwyddau, a’u talu, yn y sir hon am gannoedd o flynyddoedd cyn i neb gofnodi’r gacen."),
 ("One Christmas goose even broke a man out of prison. Siôn de Benyon was a robber who hid in an old summer dwelling high in the hills on the edge of Garthbeibio, in the north of the county, until Lewis Thomas of Coed Ladur caught him. At Christmas his wife was allowed to visit him, and to bring him a fat goose so that he could be merry in his cell. She had put tools inside it to break the bars, and he was away. He was caught again in the end. At the gallows he asked his friends to give Lewis Thomas his favourite stick, for the courage he had shown.[[gar]]",
  "Bu i un ŵydd Nadolig hyd yn oed ryddhau dyn o’r carchar. Lleidr oedd Siôn de Benyon, a ymguddiai mewn hen hafoty yn uchel yn y bryniau ar gyrion Garthbeibio, yng ngogledd y sir, nes i Lewis Thomas o Goed Ladur ei ddal. Adeg y Nadolig cafodd ei wraig fynd i’w weld, a mynd â gŵydd dew iddo gael bod yn llawen yn ei gell. Roedd hi wedi rhoi offer y tu mewn iddi i dorri’r barrau, ac i ffwrdd ag ef. Fe’i daliwyd eto yn y diwedd. Wrth y crocbren gofynnodd i’w ffrindiau roi ei hoff ffon i Lewis Thomas, am ei ddewrder.[[gar]]"),
 ("## The Week of the Killing", "## Wythnos y Lladd"),
 ("In December the geese had to be killed, plucked and dressed in time for Christmas, some for the house and some for the market. One family in the hills above Trefeglwys kept sheep and cattle, and geese for Christmas, and sent them dressed to the markets of south Wales. On another farm nearby, neighbours went over to help with the feathering, as they called it. And with every goose there was blood, a good cupful from a pair.[[levy]]",
  "Ym mis Rhagfyr rhaid oedd lladd y gwyddau, eu pluo a’u trin mewn pryd at y Nadolig, rhai at y tŷ a rhai at y farchnad. Cadwai un teulu yn y bryniau uwchlaw Trefeglwys ddefaid a gwartheg, a gwyddau at y Nadolig, a’u hanfon wedi’u trin i farchnadoedd y de. Ar fferm arall gerllaw âi cymdogion draw i helpu gyda’r pluo. A chyda phob gŵydd roedd gwaed, cwpanaid da o bob pâr.[[levy]]"),
 ("Nobody who has fed an animal since the spring throws part of it away. All over Wales goose blood went into a savoury pudding, much like black pudding, that was eaten with bacon.[[nc]] In the four Montgomeryshire districts they did something different with it. They reached for the currants and the sugar.",
  "Nid yw neb sydd wedi bwydo anifail ers y gwanwyn yn taflu rhan ohono. Ledled Cymru âi gwaed gwyddau i bwdin sawrus, digon tebyg i bwdin gwaed, a fwyteid gyda chig moch.[[nc]] Yn y pedair ardal yn Sir Drefaldwyn gwneid rhywbeth gwahanol ag ef. Estyn am y cyrens a’r siwgr a wnaent hwy."),
 ("It is not as strange as it sounds. The mincemeat in a mince pie once had real meat in it, with the fruit and the spice.[[mw]] And at Llansanffraid, in the same county, there was a Christmas pie made of a boned goose with a tongue inside it, wrapped in pastry with a layer of mincemeat.[[owen]] Fruit and spice were the taste of Christmas, whatever they were cooked with.",
  "Nid yw mor rhyfedd ag y mae’n swnio. Roedd cig go iawn ar un adeg yn y briwgig a âi i fins peis, gyda’r ffrwythau a’r sbeis.[[mw]] Ac yn Llansanffraid, yn yr un sir, roedd pastai Nadolig o ŵydd wedi’i diesgyrnu a thafod y tu mewn iddi, wedi’i lapio mewn crwst gyda haen o friwgig melys.[[owen]] Ffrwythau a sbeis oedd blas y Nadolig, beth bynnag a goginid gyda nhw."),
 ("-> story-welsh-christmas-customs.html | Noson Gyflaith and the old Welsh Christmas", "-> story-welsh-christmas-customs.html | Noson Gyflaith a hen Nadolig y Cymry"),
 ("## How It Was Made {#recipe}", "## Sut y’i Gwneid {#recipe}"),
 ("This is the recipe from Trefeglwys. It was given in pounds, and the grams are my own rounding.[[rec]]",
  "Dyma’r rysáit o Drefeglwys. Mewn pwysi y’i rhoddwyd, a fi sydd wedi talgrynnu’r gramau.[[rec]]"),
 ("|| For the crust | Shortcrust pastry, enough for a bottom and a lid", "|| At y crwst | Crwst brau, digon i’r gwaelod a’r caead"),
 ("|| Blood | From about three geese; 225 g (half a pound) once it has set", "|| Gwaed | O ryw dair gŵydd; 225 g (hanner pwys) wedi iddo galedu"),
 ("|| Fruit | 450 g (1 lb) currants", "|| Ffrwythau | 450 g (1 pwys) o gyrens"),
 ("|| Sugar | 450 g (1 lb) soft brown sugar", "|| Siwgr | 450 g (1 pwys) o siwgr brown meddal"),
 ("|| Fat | 225 g (half a pound) shredded suet", "|| Braster | 225 g (hanner pwys) o siwet wedi’i dorri’n fân"),
 ("|| Spice and salt | 3 teaspoons mixed spice and a little salt", "|| Sbeis a halen | 3 llwy de o sbeis cymysg ac ychydig halen"),
 ("|| Syrup | 4 wooden spoonfuls of golden syrup", "|| Triog | Llond 4 llwy bren o driog melyn"),
 ("The blood was the slow part. It went into a greased basin, and the basin was stood in a saucepan half full of water. It was boiled for about three hours, then left to go cold. By then it had set solid. The cook took half a pound of it and rubbed it between her fingers until it fell into fine crumbs, much as you rub fat into flour.[[rec]]",
  "Y gwaed oedd y gwaith araf. Fe’i rhoddid mewn basn wedi’i iro, a’r basn mewn sosban hanner llawn o ddŵr. Fe’i berwid am ryw dair awr, a’i adael i oeri. Erbyn hynny byddai wedi caledu drwyddo. Cymerai’r gogyddes hanner pwys ohono a’i rwbio rhwng ei bysedd nes ei fod yn friwsion mân, yn debyg i rwbio braster i flawd.[[rec]]"),
 ("After that it was like any other filling. The crumbs were stirred with the syrup, fruit, sugar, suet, spice and salt, using a wooden spoon, and the mixture was spread thickly between two layers of pastry on a plate or in a shallow tin. It had about half an hour in a hot oven.[[rec]] The hot oven of Welsh Fare is 218°C, gas mark 7.[[wf]] In the museum’s other account a little flour goes in as well.[[mw]]",
  "Wedyn roedd yn debyg i unrhyw lenwad arall. Cymysgid y briwsion â’r triog, y ffrwythau, y siwgr, y siwet, y sbeis a’r halen â llwy bren, a thaenu’r cymysgedd yn dew rhwng dwy haen o grwst ar blât neu mewn tun bas. Câi ryw hanner awr mewn ffwrn boeth.[[rec]] Ffwrn boeth Welsh Fare yw 218°C, marc nwy 7.[[wf]] Yn hanes arall yr amgueddfa mae ychydig flawd gwyn yn mynd i mewn hefyd.[[mw]]"),
 ("You can watch it being done. The museum has a film of the tart from its own archive, a little under five minutes long, and has put it on YouTube for anyone to see.[[film]] Annie Levy, a food writer who lives in the old county, picked out the way the cook winds the golden syrup round her wooden spoon.[[levy]]",
  "Gallwch wylio’r gwaith. Mae gan yr amgueddfa ffilm o’r gacen yn ei harchif ei hun, ychydig yn llai na phum munud o hyd, ac mae wedi’i rhoi ar YouTube i bawb ei gweld.[[film]] Sylwodd Annie Levy, awdur bwyd sy’n byw yn yr hen sir, ar y ffordd y mae’r gogyddes yn troelli’r triog melyn o amgylch ei llwy bren.[[levy]]"),
 ("-> story-welsh-recipes.html | Traditional Welsh recipes to cook at home", "-> story-welsh-recipes.html | Ryseitiau traddodiadol Cymru i’w coginio gartref"),
 ("## Four Places in the Hills", "## Pedwar Lle yn y Bryniau"),
 ("The four places lie close together in the west of the county, where the Severn and the Wye begin. From Llangurig in the south to Llanbrynmair in the north is about 14 miles, and the other two are in between.",
  "Mae’r pedwar lle’n agos at ei gilydd yng ngorllewin y sir, lle mae afonydd Hafren a Gwy yn tarddu. Mae rhyw 14 milltir o Langurig yn y de i Lanbryn-mair yn y gogledd, a’r ddau arall yn y canol."),
 ("Trefeglwys is in the valley of the Trannon. The valley floor was very wet until it was drained in the 1870s, and it became one of the most fertile valleys in Wales.[[tcc]] The recipe that was printed came from here.[[rec]]",
  "Yn nyffryn Trannon y mae Trefeglwys. Roedd llawr y dyffryn yn wlyb iawn nes ei ddraenio yn y 1870au, a daeth yn un o ddyffrynnoedd mwyaf ffrwythlon Cymru.[[tcc]] Oddi yma y daeth y rysáit a argraffwyd.[[rec]]"),
 ("!! gbt-trefeglwys", "!! gbt-trefeglwys"),
 ("Staylittle is up at the head of the Clywedog. The story goes that two blacksmiths there were so quick at shoeing a horse that a rider had only to stay a little and be off again. In Cymraeg it is Penffordd-las, the top of the green road.[[tcc]] The museum’s recordings name it with the other three.[[mw]]",
  "Ym mlaen afon Clywedog y mae Penffordd-las. Staylittle yw ei enw Saesneg, a’r hanes yw fod dau of yno mor gyflym yn pedoli ceffyl nes nad oedd raid i’r marchog ond aros ychydig, ‘stay a little’, cyn mynd ymlaen.[[tcc]] Mae recordiadau’r amgueddfa yn ei enwi gyda’r tri arall.[[mw]]"),
 ("!! gbt-staylittle", "!! gbt-staylittle"),
 ("Between the two is Llawr-y-glyn, where the county’s first Board School opened in 1873. Nearly everyone in the place spoke Cymraeg, and most of them farmed.[[tcc]] Llangurig has the Wye running past it and the church of Saint Curig above the river. Llanbrynmair is the northern one, and it turns up again and again in the museum’s collection. The pulled toffee of Christmas was written down at Pennant,[[cyf]] and Pennant and Bont Dolgadfan each had their own name for the flat loaf that was baked when the week’s bread ran short.[[bread]]",
  "Rhwng y ddau y mae Llawr-y-glyn, lle’r agorwyd Ysgol Fwrdd gyntaf y sir yn 1873. Cymraeg a siaradai bron pawb yn y lle, a ffermio a wnâi’r rhan fwyaf.[[tcc]] Mae afon Gwy yn llifo heibio i Langurig, ac eglwys Curig Sant uwchlaw’r afon. Llanbryn-mair yw’r un gogleddol, ac mae’n codi dro ar ôl tro yng nghasgliad yr amgueddfa. Ym Mhennant y cofnodwyd cyflaith y Nadolig,[[cyf]] ac roedd gan Bennant a Bont Dolgadfan bob un ei enw ei hun ar y dorth fflat a bobid pan âi bara’r wythnos yn brin.[[bread]]"),
 ("The parish historian of Llanbrynmair described the Christmas the tart belonged to. On Christmas Eve a number of people shared the cost of the sugar, butter and spice for cyflaith, and met at one house to make it. While some saw to the pan, others told stories, sang and danced, and often it lasted the whole night. The church bell rang from five until six, and some of the party went straight there for the plygain, the carol service before dawn. The singers brought their own home-made candles, of rush or tallow. Crowds had once come to hear three famous singers, Dafydd, Thomas and Mary Rhys. That was printed in 1888, when the cyflaith was still being made.[[xmas]]",
  "Disgrifiodd hanesydd plwyf Llanbryn-mair y Nadolig yr oedd y gacen yn rhan ohono. Ar Noswyl Nadolig rhannai nifer o bobl gost y siwgr, y menyn a’r sbeis at y cyflaith, a chwrdd mewn un tŷ i’w wneud. Tra gofalai rhai am y badell, byddai eraill yn adrodd straeon, yn canu ac yn dawnsio, ac yn aml parhâi drwy’r nos. Canai cloch yr eglwys o bump tan chwech, ac âi rhai o’r cwmni yno’n syth i’r plygain, y gwasanaeth carolau cyn y wawr. Deuai’r cantorion â’u canhwyllau eu hunain, rhai brwyn neu wêr o waith cartref. Bu tyrfaoedd gynt yn dod i wrando ar dri chantor enwog, Dafydd, Thomas a Mary Rhys. Yn 1888 yr argraffwyd hynny, a’r cyflaith yn dal i gael ei wneud.[[xmas]]"),
 ("-> story-llangurig.html | Llangurig in Arwystli, and Saint Curig’s church", "-> story-llangurig.html | Llangurig yn Arwystli, ac eglwys Curig Sant"),
 ("## The Woman Who Wrote It Down", "## Y Wraig a’i Cofnododd"),
 ("We know about the tart because somebody asked. In 1969 Minwel Tibbott came to work at the Welsh Folk Museum at St Fagans. She was to study the traditional food of Wales, and she soon saw that it was not in books. She went and found the women who had cooked it. She travelled the length of the country to question them, record them and film them. Most were in their eighties, and they could remember the end of the 1800s.[[tib]]",
  "Gwyddom am y gacen am fod rhywun wedi gofyn. Yn 1969 daeth Minwel Tibbott i weithio i Amgueddfa Werin Cymru yn Sain Ffagan. Astudio bwyd traddodiadol Cymru oedd ei gwaith, a buan y gwelodd nad mewn llyfrau yr oedd hwnnw. Aeth i chwilio am y menywod a fu’n ei goginio. Teithiodd ar hyd a lled y wlad i’w holi, eu recordio a’u ffilmio. Roedd y rhan fwyaf yn eu hwythdegau, ac yn cofio diwedd y 1800au.[[tib]]"),
 ("Her book Welsh Fare was made from those recordings, which were in Cymraeg. She knew that some of the dishes would not go back on anybody’s table. She put those in too, the ‘less palatable ones perhaps’, because they were part of the history.[[wf]] Goose blood tart went into the chapter on cakes, among the cakes of other counties, with the name of Trefeglwys underneath.",
  "O’r recordiadau hynny, a oedd yn Gymraeg, y gwnaed ei llyfr Welsh Fare. Gwyddai na fyddai rhai o’r bwydydd yn dychwelyd i fwrdd neb. Cynhwysodd y rheini hefyd, y rhai llai blasus efallai, am eu bod yn rhan o’r hanes.[[wf]] Aeth y gacen waed gwyddau i’r bennod ar deisennau, ymhlith teisennau siroedd eraill, ag enw Trefeglwys oddi tani."),
 ("The museum had a tie with these hills from the start. Iorwerth Peate, who was at its head from the opening in 1948 until 1971, was a carpenter’s son from Glan-llyn, Llanbrynmair.[[dwb]] And there is more of the district there than a recipe. When the smithy at Llawr-y-glyn stopped work in 1963 it was given a second life, and in 1972 it was put up again at St Fagans.[[cadw]] It still stands there with its hearth, its bellows and its anvil.",
  "Roedd gan yr amgueddfa gyswllt â’r bryniau hyn o’r dechrau. Mab i saer coed o Lan-llyn, Llanbryn-mair, oedd Iorwerth Peate, a fu’n ben arni o’r agoriad yn 1948 hyd 1971.[[dwb]] Ac mae mwy o’r ardal yno na rysáit. Pan beidiodd gefail Llawr-y-glyn â gweithio yn 1963 cafodd ail fywyd, ac yn 1972 fe’i codwyd eto yn Sain Ffagan.[[cadw]] Mae’n sefyll yno o hyd, gyda’i phentan, ei meginau a’i heinion."),
 ("!! gbt-smithy", "!! gbt-smithy"),
 ("-> place-stfagans.html | St Fagans, the museum of the people of Wales", "-> place-stfagans.html | Sain Ffagan, amgueddfa pobl Cymru"),
 ("## ‘Catch the Goose’s Blood, Fred!’", "## Dal y Gwaed"),
 ("Annie Levy found the recipe on the museum’s website and wanted to make it. The first year she was too late. It was the middle of December, and her butcher told her that the farm had finished its killing and no one had kept the blood. She asked her friends who had grown up in the district. None of them had ever eaten the tart. But one, a farmer’s daughter called Dawn, remembered her parents going to a neighbour’s farm to help with the feathering, and the farmer’s wife there shrieking across the yard: ‘Catch the goose’s blood, Fred!’ She wanted it for the tarts.[[levy]]",
  "Daeth Annie Levy o hyd i’r rysáit ar wefan yr amgueddfa ac roedd arni eisiau ei gwneud. Y flwyddyn gyntaf roedd yn rhy hwyr. Canol Rhagfyr oedd hi, a dywedodd ei chigydd wrthi fod y fferm wedi gorffen lladd a neb wedi cadw’r gwaed. Holodd ffrindiau a fagwyd yn yr ardal. Nid oedd yr un ohonynt wedi bwyta’r gacen erioed. Ond cofiai un, merch fferm o’r enw Dawn, am ei rhieni’n mynd i fferm gyfagos i helpu gyda’r pluo, a gwraig y fferm honno’n gweiddi nerth ei phen ar ei gŵr, Fred, i ddal gwaed yr ŵydd. At y cacennau yr oedd arni ei eisiau.[[levy]]"),
 ("The next Christmas a smallholding in the hills of Trefeglwys kept the blood of two geese for her. It would not set. She thought that the drop of vinegar put in to keep it fresh might be the reason. So she cooked it into a thick, dark cream with syrup, butter, raisins, flour and spice, baked it in pastry, and early in January 2014 asked the people who had raised the geese to come and share it. The filling tasted, she wrote, something like chocolate.[[levy]]",
  "Y Nadolig wedyn cadwodd tyddyn ym mryniau Trefeglwys waed dwy ŵydd iddi. Ni fynnai galedu. Tybiai mai’r diferyn o finegr a roddwyd ynddo i’w gadw’n ffres oedd y rheswm. Felly coginiodd ef yn hufen tew, tywyll gyda thriog, menyn, rhesins, blawd a sbeis, ei bobi mewn crwst, ac yn gynnar yn Ionawr 2014 gwahodd y bobl a fagodd y gwyddau i’w rannu. Roedd blas y llenwad, meddai, yn debyg i siocled.[[levy]]"),
 ("Anyone who wants to try it should do as she did and speak to a farm early, well before the geese are killed. In some parts of Wales goose was still the Christmas dinner in the 1980s, and Wales has a goose of its own, the Brecon Buff.[[nc]]",
  "Dylai unrhyw un sydd am roi cynnig arni wneud fel y gwnaeth hi a siarad â fferm yn gynnar, ymhell cyn lladd y gwyddau. Mewn rhai rhannau o Gymru gŵydd oedd y cinio Nadolig o hyd yn y 1980au, ac mae gan Gymru ei gŵydd ei hun, gŵydd Brycheiniog, y Brecon Buff.[[nc]]"),
 ("## Feathering Geese", "## Pluo Gwyddau"),
 ("In 1880 a collector of old sayings who signed himself Cyffin had a long list of them printed by the Powys-land Club, the county’s history society. Number 692 is two words, ‘pluo gwyddau’, feathering geese. It is what people said when it was snowing.[[snow]]",
  "Yn 1880 argraffodd Clwb Powysland, cymdeithas hanes y sir, restr hir o hen ddywediadau gan gasglwr a’i galwai ei hun yn Cyffin. Dau air yw rhif 692, ‘pluo gwyddau’. Dyna a ddywedai pobl pan fyddai’n bwrw eira.[[snow]]"),
 ("He set beside it a line of Dafydd ap Gwilym, the great poet of the fourteenth century, who called the snow the feathers of the saints’ geese. The saints in heaven, said Cyffin, were well supplied with roast goose, and the snow was what came down from the plucking.[[snow]] It is a good saying for the hills between the Wye and Llanbrynmair in the week before Christmas, with the geese to be feathered in the yard and a basin of blood on the boil in the kitchen for the tart.",
  "Cysylltodd ef â Dafydd ap Gwilym, bardd mawr y bedwaredd ganrif ar ddeg, a alwodd yr eira yn blu gwyddau’r saint. Roedd gan y saint yn y nef, meddai Cyffin, ddigonedd o ŵydd rost, a’r hyn a ddisgynnai o’r pluo oedd yr eira.[[snow]] Mae’n ddywediad da i’r bryniau rhwng afon Gwy a Llanbryn-mair yn yr wythnos cyn y Nadolig, a’r gwyddau i’w pluo ar y buarth a basnaid o waed yn berwi yn y gegin at y gacen."),
]
P_EN = _own([a for a, _ in _T])
P_CY = _own([b for _, b in _T])

STORY = dict(id="goose-blood-tart", era="modern", art="book", mins=10, figs=FIGS, people=["iorwerth-peate"], places=["stfagans"],
  links=[("story-welsh-recipes.html", "Traditional Welsh Recipes", "Ryseitiau Traddodiadol Cymru"),
         ("story-welsh-christmas-customs.html", "Noson Gyflaith and the old Welsh Christmas", "Noson Gyflaith a hen Nadolig y Cymry"),
         ("story-traditional-welsh-food.html", "The history of Welsh food", "Hanes bwyd Cymru"),
         ("story-llangurig.html", "Llangurig in Arwystli", "Llangurig yn Arwystli")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Goose blood, currants, brown sugar, spice and golden syrup, baked in pastry: the Christmas tart of Trefeglwys, Staylittle, Llanbrynmair and Llangurig, found nowhere else in Wales. The recipe, the geese that paid the rent, and the woman who wrote it down.",
  sumCy="Gwaed gwyddau, cyrens, siwgr brown, sbeis a thriog melyn, wedi’u crasu mewn crwst: cacen Nadolig Trefeglwys, Penffordd-las, Llanbryn-mair a Llangurig, na chafwyd mohoni yn unman arall yng Nghymru. Y rysáit, y gwyddau a dalai’r rhent, a’r wraig a’i cofnododd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"goose-blood-tart": dict(cy_slug="cacen-waed-gwyddau", picture="c:BrEcOnBUFFpair.jpg",
    related=["welsh-recipes", "welsh-christmas-customs", "traditional-welsh-food", "llangurig"], subjects=[], dwb=["s6-PEAT-CYF-1901"],
    refs=[
      (_W, "Amgueddfa Cymru – Museum Wales", "Christmas Food Traditions in Wales", "2010", "The goose, the tart and the film.", "Yr ŵydd, y gacen a’r ffilm.", _MW),
      (_B, "S. Minwel Tibbott", "Welsh Fare", "Welsh Folk Museum, 1976 (People’s Collection Wales)", "The recipe from Trefeglwys.", "Y rysáit o Drefeglwys.", _REC),
      (_O, "Richard Williams", "A History of the Parish of Llanbrynmair", "Montgomeryshire Collections 19, 1886 (archive.org)", "The terrier of 1775 and the tithe goose.", "Terier 1775 a’r ŵydd ddegwm.", _M19),
      (_O, "T. G. Jones (Cyffin)", "Welsh Proverbs, Triads, and Truisms", "Montgomeryshire Collections 13, 1880 (archive.org)", "‘Pluo gwyddau’ and the Quarter Goose Fair.", "‘Pluo gwyddau’ a’r ffair chwarter gŵydd.", _M13),
      (_O, "Powys-land Club", "Deeds relating to property in Leighton, Montgomeryshire", "Montgomeryshire Collections 26, 1892 (archive.org)", "Geese in the rent.", "Gwyddau yn y rhent.", _M26),
      (_O, "The Laws of Hywel Dda", "Harleian MS 4353", "in translation, maryjones.us", "Geese in the corn.", "Gwyddau yn yr ŷd.", _LAW),
      (_B, "Trefor M. Owen", "Welsh Folk Customs", "National Museum of Wales, Cardiff, 1959", "The Christmas season in Wales.", "Tymor y Nadolig yng Nghymru.", _OWEN),
      (_W, "Annie Levy", "Goose Blood Tart: Christmas in Mid-Wales", "Kitchen Counter Culture, 2014", "The tart made again.", "Y gacen wedi’i gwneud eto.", _LEVY),
      (_W, "Carwyn Graves", "Goose and Plygain: Welsh Christmas food traditions", "Nation.Cymru, 2023", "The Christmas goose in Wales.", "Gŵydd y Nadolig yng Nghymru.", _NC),
    ])}
