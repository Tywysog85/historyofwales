"""Five-minute top-ups, batch b28a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (London, 1911), Internet Archive",
          "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest (Llundain, 1911), Internet Archive")
_LL1 = ("Lloyd, History of Wales I", "Lloyd, Hanes Cymru I")
_LL2 = ("Lloyd, History of Wales II", "Lloyd, Hanes Cymru II")
_L1 = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2 = "https://archive.org/details/historyofwalesfr02lloyuoft"
_DWB = ("Dictionary of Welsh Biography, National Library of Wales",
        "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_DS = ("DWB", "Y Bywgraffiadur")

# ---------------------------------------------------------------- Lloyd
_c("f28a-lloyd-roads", _LL1, "Wales under Roman Rule: the forts and roads of the Demetae", _LLOYD,
   ("A road ran south into Cardiganshire which from the Wyre onwards bears the name Sarn Helen; at the passage of the "
    "Teifi it was guarded by the fort of Llanio, perhaps Ptolemy’s Luentinum; four inscriptions dug from its ruins point "
    "to a military site, and one names the second cohort of Astures, Spanish auxiliaries. Another road took the line of the "
    "Tywi, passing not far from Llandeilo, as the milestone of the Emperor Tacitus (275–276) found nearby shows, to the "
    "hillock near Llandovery now crowned by the church of Llanfair-ar-y-bryn, where there is some evidence of a third fort; "
    "from there the road, joined by a branch from Llanio clearly traced as far as the ancient mines of Gogofau on the "
    "Cothi, struck eastward across the watershed, and near the old Black Cock Inn a milestone of Postumus (258–268) has "
    "been found; it then followed the valley of the Usk to the fort at Y Gaer, near Brecon.",
    "Rhedai ffordd tua’r de i Sir Aberteifi a elwir o’r Wyre ymlaen yn Sarn Helen; wrth groesi’r Teifi fe’i gwarchodid "
    "gan gaer Llanio, efallai Luentinum Ptolemi; mae pedwar arysgrif a gloddiwyd o’i hadfeilion yn dangos safle milwrol, "
    "ac mae un yn enwi ail fintai’r Astures, milwyr cynorthwyol o Sbaen. Dilynai ffordd arall ddyffryn Tywi, heb fod ymhell "
    "o Landeilo, fel y dengys carreg filltir yr Ymerawdwr Tacitus (275–276) a gafwyd gerllaw, at y twmpath ger Llanymddyfri "
    "lle saif eglwys Llanfair-ar-y-bryn, lle mae peth tystiolaeth o drydedd gaer; oddi yno trôi’r ffordd, ac ymunai â hi "
    "gangen o Lanio y gellir ei holrhain yn glir hyd at hen weithfeydd y Gogofau ar Gothi, tua’r dwyrain dros y blaenau, "
    "a ger hen dafarn y Black Cock cafwyd carreg filltir Postumus (258–268); yna dilynai ddyffryn Wysg at y gaer yn Y Gaer, "
    "ger Aberhonddu."),
   _L1)
_c("f28a-lloyd-paulinus", _LL1, "The Age of the Saints: the Paulinus inscriptions", _LLOYD,
   ("Of three early inscriptions bearing the name Paulinus, the third, found at Maes Llanwrthwl and now kept at Dolau "
    "Cothi, Carmarthenshire, is the most elaborate, and Lloyd renders it: ‘Keeper of the faith and constant lover of his "
    "country, Paulinus lies here: he was a most devoted follower of the right’; when first described the stone was a "
    "footbridge at ‘Pant y Polion’, still the name of a field on Bron Deilo farm opposite Maes Llanwrthwl; its emphatic "
    "praise may record the virtues of the Paulinus of tradition, but, the name being in common use then, this is not certain.",
    "O dri arysgrif cynnar ag enw Paulinus arnynt, y trydydd, a gafwyd ym Maes Llanwrthwl ac a gedwir yn Nolau Cothi, Sir "
    "Gaerfyrddin, yw’r mwyaf cywrain, ac mae Lloyd yn ei gyfieithu: yma y gorwedd Paulinus, ceidwad y ffydd a charwr cyson "
    "ei wlad, dilynwr ffyddlon iawn i’r iawn; pan ddisgrifiwyd hi gyntaf roedd y garreg yn bompren ym ‘Mhant y Polion’, enw "
    "cae ar fferm Bron Deilo gyferbyn â Maes Llanwrthwl o hyd; gall ei mawl pendant gofnodi rhinweddau Paulinus y "
    "traddodiad, ond gan fod yr enw’n gyffredin bryd hynny, nid yw hyn yn sicr."),
   _L1)
_c("f28a-lloyd-offa", _LL1, "The Struggle with the English: Offa and his Dyke", _LLOYD,
   ("Offa, king of Mercia 757–796, was one of the most powerful kings of the early English period, formidable in Kent, "
    "Wessex and East Anglia and dealt with as an equal by Charles the Great; his realm lay open to the Welsh from the "
    "Severn to the Dee; a battle of Hereford between Welsh and English is recorded under 760, and the annals note a "
    "devastation of Rheinwg (Dyfed) by Offa. From the fourteenth century to the time of Pennant the northern end of the "
    "dyke was thought to be at Basingwerk, but those earthworks, locally called Clawdd Offa, were shown in the first "
    "edition of Pennant’s Tour (1773) to be part of Wat’s Dyke, which lies a few miles east of Offa’s Dyke and runs parallel "
    "to it as far as the borders of Montgomeryshire; Offa’s Dyke probably touched the sea not far from Prestatyn, but its "
    "course through most of Flintshire is quite uncertain; between Llandysilio and Buttington there is a break of about "
    "5 miles where the Severn itself was probably the boundary. In 796, the year of Offa’s death, a battle was fought at "
    "Rhuddlan, perhaps as the English defended their new frontier in Tegeingl; under Cenwulf the English harried Rhufoniog "
    "and Snowdon in 816 and Dyfed in 818; Cenwulf died in 821 at Basingwerk, perhaps on a new campaign; in 822 Degannwy, "
    "once the stronghold of Maelgwn Gwynedd, was destroyed and Powys overrun; soon afterwards the supremacy of Britain "
    "passed from Mercia to Wessex and the Welsh were able to breathe more freely.",
    "Roedd Offa, brenin Mersia 757–796, yn un o frenhinoedd cryfaf y cyfnod Seisnig cynnar, yn rym yng Nghaint, Wessex ac "
    "East Anglia, a deliai Siarlymaen ag ef fel cydradd; roedd ei deyrnas yn agored i’r Cymry o Hafren hyd Ddyfrdwy; "
    "cofnodir brwydr Henffordd rhwng Cymry a Saeson dan 760, ac mae’r annalau’n nodi difrodi Rheinwg (Dyfed) gan Offa. O’r "
    "bedwaredd ganrif ar ddeg hyd amser Pennant tybid bod pen gogleddol y clawdd yn Ninas Basing, ond dangoswyd yn argraffiad "
    "cyntaf Tour Pennant (1773) mai rhan o Glawdd Wat oedd y gwrthgloddiau hynny, a elwid yn lleol yn Glawdd Offa; mae "
    "Clawdd Wat ychydig filltiroedd i’r dwyrain o Glawdd Offa ac yn rhedeg yn gyfochrog ag ef hyd ffiniau Sir Drefaldwyn; "
    "mae’n debyg i Glawdd Offa gyrraedd y môr heb fod ymhell o Brestatyn, ond mae ei gwrs drwy’r rhan fwyaf o Sir y Fflint "
    "yn ansicr iawn; rhwng Llandysilio a Thal-y-bont (Buttington) mae bwlch o tua 5 milltir lle mae’n debyg mai Hafren ei "
    "hun oedd y ffin. Yn 796, blwyddyn marw Offa, ymladdwyd brwydr yn Rhuddlan, efallai wrth i’r Saeson amddiffyn eu ffin "
    "newydd yn Nhegeingl; dan Cenwulf anrheithiodd y Saeson Rufoniog ac Eryri yn 816 a Dyfed yn 818; bu farw Cenwulf yn "
    "821 yn Ninas Basing, efallai ar ymgyrch newydd; yn 822 dinistriwyd Degannwy, hen gadarnle Maelgwn Gwynedd, a goresgynnwyd "
    "Powys; yn fuan wedyn aeth yr oruchafiaeth ar Brydain o Fersia i Wessex a chafodd y Cymry anadlu’n rhwyddach."),
   _L1)
_c("f28a-lloyd-eliseg", _LL1, "The Kingdom of Powys: Elise and Cyngen", _LLOYD,
   ("Elise, son of Gwylog and of Sanan, daughter of Noe ab Arthur of Dyfed, flourished in the middle of the eighth "
    "century and, so far as old readings of the now obliterated inscription on his monument show, waged successful war "
    "against the English; his grandson Cadell died king of Powys in 808; Cadell’s son Cyngen set up the stone cross, "
    "popularly known as Eliseg’s Pillar, to his great-grandfather’s memory, and after a long reign closed his career with a "
    "pilgrimage to Rome, where he died in or about 854, the last king of Powys of the line of Cadell.",
    "Blodeuai Elise, mab Gwylog a Sanan, merch Noe ab Arthur o Ddyfed, yng nghanol yr wythfed ganrif, ac, hyd y gellir "
    "barnu o hen ddarlleniadau o’r arysgrif sydd bellach wedi treulio ar ei gofeb, bu’n rhyfela’n llwyddiannus yn erbyn y "
    "Saeson; bu farw ei ŵyr Cadell yn frenin Powys yn 808; cododd mab Cadell, Cyngen, y groes garreg a elwir yn Golofn "
    "Eliseg er cof am ei hen hendaid, ac wedi teyrnasiad hir gorffennodd ei yrfa ar bererindod i Rufain, lle bu farw yn "
    "854 neu tua hynny, brenin olaf Powys o linach Cadell."),
   _L1)
_c("f28a-lloyd-didius", _LL1, "Wales under Roman Rule: the governors and the Silures", _LLOYD,
   ("After the death of Ostorius the Second Legion suffered a grave reverse; his successor Aulus Didius Gallus resolved to "
    "abandon the attempt to subjugate the Silures, and during the five years of his governorship (AD 52–57) the limits of "
    "the province remained practically unaltered; Tacitus says he held what his predecessors had won, with a very few "
    "forts pushed further forward; after the total failure of Ostorius this was not an unreasonable policy. Quintus "
    "Veranius (AD 58) attacked the Silures again but died before the end of his first year; Suetonius Paulinus followed, "
    "leaving the Silures to themselves for a time and turning north.",
    "Wedi marw Ostorius cafodd yr Ail Leng golled drom; penderfynodd ei olynydd Aulus Didius Gallus roi’r gorau i’r ymgais "
    "i ddarostwng y Silwriaid, ac yn ystod pum mlynedd ei lywodraeth (52–57 OC) ni symudodd ffiniau’r dalaith fawr ddim; "
    "dywed Tacitus iddo ddal yr hyn a enillasai ei ragflaenwyr, gydag ychydig iawn o gaerau wedi’u gwthio ymhellach; wedi "
    "methiant llwyr Ostorius nid oedd hwn yn bolisi afresymol. Ymosododd Quintus Veranius (58 OC) eto ar y Silwriaid ond "
    "bu farw cyn diwedd ei flwyddyn gyntaf; dilynodd Suetonius Paulinus, gan adael y Silwriaid am y tro a throi tua’r gogledd."),
   _L1)
_c("f28a-lloyd-burrium", _LL1, "Wales under Roman Rule: Isca and its roads", _LLOYD,
   ("Ptolemy assigns to the Silures a town which is reasonably, but not certainly, identified with the Burrium (Usk) of the "
    "Antonine Itinerary; roads led from Isca (Caerleon) in at least three directions, east to Venta, north to Burrium and "
    "west to the forts of Glamorgan; there was a station called Gobannium from its position on the Gafenni; at Usk, the "
    "Burrium of the Itinerary, there was certainly a fort, near the present county gaol, where Roman tiles and pottery have "
    "been found, with fragmentary inscriptions of the ever-busy Second Legion.",
    "Mae Ptolemi’n rhoi i’r Silwriaid dref a uniaethir yn rhesymol, ond nid yn sicr, â Burrium (Brynbuga) yn Itinerariwm "
    "Antoninus; arweiniai ffyrdd o Isca (Caerllion) i dri chyfeiriad o leiaf, i’r dwyrain i Venta, i’r gogledd i Burrium "
    "ac i’r gorllewin i gaerau Morgannwg; roedd gorsaf o’r enw Gobannium ar afon Gafenni; ym Mrynbuga, Burrium yr "
    "Itinerariwm, yn sicr roedd caer, ger carchar presennol y sir, lle cafwyd teils a chrochenwaith Rhufeinig, gyda darnau "
    "o arysgrifau’r Ail Leng brysur."),
   _L1)
_c("f28a-lloyd-norse", _LL1, "The Age of the Danes: the raids on Anglesey", _LLOYD,
   ("Anglesey was ravaged in 853 (or 854) by the Dubhgaill, the ‘black’ Danes newly come into Irish waters; in 856 Rhodri "
    "killed their leader Horm; he was still fighting the ‘black gentiles’ at the close of his life: the ‘gwaith dyw Sul’ "
    "or Sunday’s fight was fought in Anglesey in 877, and the Irish chronicles say Rhodri, king of the Welsh, that year "
    "sought safety in Ireland; the next year he was back. In 902 Dublin was cleared of its heathen folk and many, under "
    "Ingimund, made for Anglesey and were stoutly resisted. Holyhead was despoiled in 961, Tywyn in 963, Penmon in 971, "
    "Clynnog in 978; much of the plunder took the form of saleable captives, for the Danes were traders as well as pirates; "
    "the sons of Abloec in 961 ravaged Holyhead and Llŷn; the Danish house of Limerick, master of the Hebrides and Man, "
    "was more prominent: Magnus son of Harold in 971 made a descent on Penmon, and his brother Godfrey, who succeeded him "
    "about 977, ravaged Anglesey in 972 and in 987, in a third irruption into Anglesey, won a victory over the Welsh in which "
    "a thousand were left dead and two thousand carried into captivity, a fame that reached the annals of Ireland; the "
    "Welsh of the age of Maredudd ab Owain had no more persistent foe than Godfrey Haroldson.",
    "Anrheithiwyd Môn yn 853 (neu 854) gan y Dubhgaill, y Daniaid ‘duon’ a oedd newydd ddod i foroedd Iwerddon; yn 856 "
    "lladdodd Rhodri eu harweinydd Horm; roedd yn dal i ymladd y ‘paganiaid duon’ ar ddiwedd ei oes: ymladdwyd ‘gwaith dyw "
    "Sul’ ym Môn yn 877, a dywed croniclau Iwerddon i Rodri, brenin y Cymry, geisio diogelwch yn Iwerddon y flwyddyn honno; "
    "y flwyddyn wedyn roedd yn ôl. Yn 902 cliriwyd Dulyn o’i phaganiaid ac aeth llawer, dan Ingimund, am Fôn, lle cawsant "
    "eu gwrthsefyll yn gadarn. Ysbeiliwyd Caergybi yn 961, Tywyn yn 963, Penmon yn 971, Clynnog yn 978; caethion i’w gwerthu "
    "oedd llawer o’r ysbail, oherwydd masnachwyr yn ogystal â môr-ladron oedd y Daniaid; anrheithiodd meibion Abloec "
    "Gaergybi a Llŷn yn 961; amlycach oedd tŷ Danaidd Limerick, meistr Ynysoedd Heledd a Manaw: disgynnodd Magnus fab "
    "Harald ar Benmon yn 971, ac anrheithiodd ei frawd Godfrey, a’i holynodd tua 977, Fôn yn 972, ac yn 987, yn ei drydydd "
    "cyrch ar Fôn, enillodd fuddugoliaeth ar y Cymry pan adawyd mil yn farw a dygwyd dwy fil yn gaethion, newydd a "
    "gyrhaeddodd annalau Iwerddon; nid oedd gan Gymry oes Maredudd ab Owain elyn mwy dyfal na Godfrey fab Harald."),
   _L1)
_c("f28a-lloyd-maridunum", _LL1, "Wales under Roman Rule: Maridunum (Carmarthen)", _LLOYD,
   ("The other undoubted fort of the district was at Carmarthen, at the head of the tidal Tywi, a hill-fort of the Demetae "
    "known as Maridunum; under the Romans it became a centre of roads branching to the north, east and south-east; in "
    "the days of Giraldus Cambrensis the walls were still standing and their circuit was known as ‘the old city’; it is "
    "now only possible to conjecture that Maridunum lay east of medieval Carmarthen, St Peter’s church and the priory, but "
    "not the castle, being within its limits, and the Parade representing its river front.",
    "Roedd caer ddiamheuol arall yr ardal yng Nghaerfyrddin, ym mhen llanw afon Tywi, bryngaer y Demetae a elwid yn "
    "Maridunum; dan y Rhufeiniaid daeth yn ganolfan ffyrdd yn ymestyn i’r gogledd, y dwyrain a’r de-ddwyrain; yn nyddiau "
    "Gerallt Gymro roedd y muriau’n sefyll o hyd a gelwid eu cylch yn ‘yr hen ddinas’; dim ond dyfalu y gellir bellach fod "
    "Maridunum i’r dwyrain o Gaerfyrddin yr Oesoedd Canol, gydag eglwys Sant Pedr a’r priordy, ond nid y castell, o fewn "
    "ei therfynau, a’r Parêd yn cynrychioli ei glan afon."),
   _L1)

_c("f28a-lloyd-rhydygors", _LL2, "The Norman Conquest: Rhydygors, Carmarthen and Llandeulyddog", _LLOYD,
   ("William fitz Baldwin, sheriff of Devon, was commissioned by Rufus to plant a Norman post, which he set at Rhydygors, a "
    "ford on the Tywi a mile south of the old Roman fort of Carmarthen and the church of Llandeulyddog; Gruffudd, elder son "
    "of Rhys ap Tewdwr, was carried by his friends to Ireland. In the rising of 1094 every Norman post in the region fell save Pembroke and Rhydygors, and in 1096, on the death of William fitz Baldwin, the garrison he had placed in Rhydygors abandoned the castle. Rhydygors and the claims of Richard fitz Baldwin disappear "
    "together in 1106, and in 1109 the local fortress is Carmarthen, where Walter, sheriff of Gloucester, was busy in the "
    "royal interest. The king gave Battle Abbey a church of St Peter at Carmarthen and another ancient church there (the "
    "church of Teulyddog); at Carmarthen St John the Evangelist was set before, and finally ousted, Teulyddog, as at Llandaf St Peter took precedence over the ancient patron St Teilo.",
    "Comisiynwyd William fitz Baldwin, siryf Dyfnaint, gan Rufus i blannu safle Normanaidd, a gosododd ef yn Rhydygors, "
    "rhyd ar afon Tywi filltir i’r de o hen gaer Rufeinig Caerfyrddin ac eglwys Llandeulyddog; dygwyd Gruffudd, mab hynaf "
    "Rhys ap Tewdwr, gan ei gyfeillion i Iwerddon. Yng ngwrthryfel 1094 syrthiodd pob safle Normanaidd yn y rhanbarth ond Penfro a Rhydygors, ac yn 1096, wedi marw William fitz Baldwin, gadawodd y garsiwn a osodasai yn Rhydygors y castell. Diflanna Rhydygors a hawliau Richard fitz Baldwin gyda’i gilydd yn 1106, "
    "ac yn 1109 Caerfyrddin yw’r gaer leol, lle roedd Walter, siryf Caerloyw, yn brysur dros y brenin. Rhoddodd y brenin i "
    "Abaty Battle eglwys Sant Pedr yng Nghaerfyrddin ac eglwys hynafol arall yno (eglwys Teulyddog); yng Nghaerfyrddin "
    "gosodwyd Ioan yr Efengylwr o flaen Teulyddog, ac yn y diwedd yn ei le yn llwyr, fel y cafodd Sant Pedr y blaen ar Deilo, hen nawddsant y lle, yn Llandaf."),
   _L2)
_c("f28a-lloyd-uskcastle", _LL2, "The castle of Usk in the twelfth and thirteenth centuries", _LLOYD,
   ("In the rising after the death of Henry I, Morgan ab Owain, in the valley of the lower Usk, seized the castle of Usk "
    "and made himself lord of Caerleon; in 1174 Hywel ab Iorwerth held the castle of Usk, which soon afterwards was "
    "betrayed into the hands of Earl Richard’s men; in 1233 Henry III, at odds with Richard Marshal, earl of Pembroke, laid "
    "siege on 6 September to the castle of Usk, and his failure to take it put him for a time into a wiser frame of mind, "
    "so that a brief pacification followed.",
    "Yn y gwrthryfel wedi marw Harri I, cipiodd Morgan ab Owain, yn nyffryn Wysg isaf, gastell Brynbuga a’i wneud ei hun yn "
    "arglwydd Caerllion; yn 1174 daliai Hywel ab Iorwerth gastell Brynbuga, a fradychwyd yn fuan wedyn i ddwylo gwŷr Iarll "
    "Richard; yn 1233 gosododd Harri III, a oedd yn groes i Richard Marshal, iarll Penfro, warchae ar gastell Brynbuga ar 6 "
    "Medi, a’i fethiant i’w gipio a’i rhoes am dro mewn meddwl doethach, fel y dilynodd heddwch byr."),
   _L2)
_c("f28a-lloyd-ifor", _LL2, "Ifor Bach of Senghennydd", _LLOYD,
   ("The hills of Senghennydd, between the Rhymni and the Taf, were held in 1158 as a dependent barony of the lordship of "
    "Glamorgan by Ifor ap Meurig, whose wife Nest was a sister of Rhys ap Gruffudd; short of stature, he was called Ifor "
    "Bach, but no man excelled him in daring and resource. Quarrelling with his overlord Earl William over the extent of "
    "his holding, he planned to seize the earl, the countess and the heir in Cardiff castle; the castle was strongly walled "
    "and watched and the town full of knights and soldiers, but with ladders and probably secret allies within, Ifor and "
    "his companions reached the earl’s rooms, seized him, Countess Hawise and their young son Robert, and were in their own "
    "woods before a hand could be lifted; Ifor’s demands were conceded, and the deed showed that the Welsh of Glamorgan, "
    "though conquered, were not yet crushed. At the Gloucester council of 29 June 1175 the Lord Rhys came at the head of the "
    "lesser princes of the South, among them Gruffudd of Senghennydd, son of Ifor Bach and Rhys’s nephew.",
    "Yn 1158 daliai Ifor ap Meurig fryniau Senghennydd, rhwng Rhymni a Thaf, yn farwniaeth ddibynnol ar arglwyddiaeth "
    "Morgannwg; roedd ei wraig Nest yn chwaer i Rys ap Gruffudd; gan ei fod yn fyr o gorff fe’i gelwid yn Ifor Bach, ond "
    "nid oedd neb yn rhagori arno mewn beiddgarwch a dyfeisgarwch. Wedi ffrae â’i arglwydd, Iarll William, ynghylch maint "
    "ei dir, cynlluniodd i gipio’r iarll, yr iarlles a’r etifedd yng nghastell Caerdydd; roedd y castell â muriau cryfion "
    "a gwylwyr, a’r dref yn llawn marchogion a milwyr, ond ag ysgolion, a chyfeillion cudd y tu mewn mae’n debyg, "
    "cyrhaeddodd Ifor a’i gymdeithion ystafelloedd yr iarll, ei gipio ef, yr Iarlles Hawise a’u mab ifanc Robert, a bod yn "
    "eu coedwigoedd eu hunain cyn y gellid codi llaw; caniatawyd gofynion Ifor, a dangosodd y weithred nad oedd Cymry "
    "Morgannwg, er eu gorchfygu, wedi eu llethu eto. Yng nghyngor Caerloyw ar 29 Mehefin 1175 daeth yr Arglwydd Rhys ar "
    "ben mân dywysogion y De, yn eu plith Gruffudd o Senghennydd, mab Ifor Bach a nai Rhys."),
   _L2)
_c("f28a-lloyd-caerph", _LL2, "Llywelyn ap Gruffudd, Senghennydd and Caerphilly", _LLOYD,
   ("Perhaps for undue favour to Llywelyn, Gruffudd ap Rhys, last of the ruling house of Senghennydd, was taken prisoner "
    "at Cardiff at the beginning of 1267 and sent across the sea for safe keeping to Kilkenny; early in 1268 Gilbert de "
    "Clare began the fortress of Caerphilly to stand sentinel at the entrance of the Rhymni valley and guard the lowlands "
    "round Cardiff from their dangerous new neighbour; in September 1268 the two agreed at Gwenddwr to lay their claims "
    "before four Welsh and four English arbiters, Llywelyn meanwhile keeping Senghennydd north of the Caeach; in October "
    "1270 war broke out again and Llywelyn destroyed the castle at Caerphilly, whose rising towers he had watched so "
    "jealously; the next year Gilbert set to building it once more.",
    "Efallai am ffafrio Llywelyn yn ormodol, cymerwyd Gruffudd ap Rhys, olaf tŷ llywodraethol Senghennydd, yn garcharor yng "
    "Nghaerdydd ar ddechrau 1267 a’i anfon dros y môr i’w gadw’n ddiogel yn Kilkenny; yn gynnar yn 1268 dechreuodd Gilbert "
    "de Clare gaer Caerffili i sefyll yn wyliwr wrth fynedfa dyffryn Rhymni a gwarchod y tir isel o gwmpas Caerdydd rhag eu "
    "cymydog newydd peryglus; ym Medi 1268 cytunodd y ddau yng Ngwenddwr i osod eu hawliau gerbron pedwar canolwr o Gymry a "
    "phedwar o Saeson, a Llywelyn yn y cyfamser yn cadw Senghennydd i’r gogledd o’r Caeach; ym mis Hydref 1270 torrodd "
    "rhyfel allan eto a dinistriodd Llywelyn y castell yng Nghaerffili, y gwyliasai ei dyrau’n codi mor genfigennus; y "
    "flwyddyn wedyn dechreuodd Gilbert ei adeiladu unwaith eto."),
   _L2)
_c("f28a-lloyd-eleanor", _LL2, "Llywelyn ap Gruffudd: the marriage with Eleanor de Montfort", _LLOYD,
   ("A little before his fall Earl Simon had planned a marriage between his only daughter Eleanor and the prince of Wales "
    "(asserted by Trevet and the Winchester annals); it was abandoned, but revived in 1275, perhaps in connection with the "
    "death of the countess of Leicester that spring (between 9 January and 3 June 1275), who had been fully reconciled to "
    "her nephew the king and had received her dower lands; the bride’s beauty befitted the consort of a prince; she sailed "
    "with her brother Amaury, who was a cleric; Llywelyn called her his wife in 1276. Eleanor died in childbirth in June "
    "1282 and was buried in the friary at Llan-faes; little Gwenllian, their only child, soon fell into the hands of the "
    "king and spent her days as a nun of Sempringham; no heir carried on the traditions of the lost leader, and Lloyd quotes "
    "the lament of Gruffudd ab yr Ynad Coch: ‘O God! that the sea might engulf the land! Why are we left to long-drawn "
    "weariness?’ It was for a far distant generation, Lloyd adds, to see that the last prince had not lived in vain, but by his life-work had helped to build solidly the enduring fabric of Welsh nationality.",
    "Ychydig cyn ei gwymp roedd Iarll Simon wedi cynllunio priodas rhwng ei unig ferch Eleanor a thywysog Cymru (yn ôl Trevet "
    "ac annalau Caerwynt); rhoddwyd hi heibio, ond fe’i hadfywiwyd yn 1275, efallai mewn cysylltiad â marw iarlles Caerlŷr "
    "y gwanwyn hwnnw (rhwng 9 Ionawr a 3 Mehefin 1275), a oedd wedi cymodi’n llwyr â’i nai y brenin ac wedi cael ei thiroedd "
    "gweddw; roedd prydferthwch y briodferch yn gweddu i wraig tywysog; hwyliodd gyda’i brawd Amaury, a oedd yn glerigwr; "
    "galwai Llywelyn hi’n wraig iddo yn 1276. Bu farw Eleanor wrth eni plentyn ym Mehefin 1282 a’i chladdu ym mrodordy "
    "Llan-faes; syrthiodd Gwenllian fach, eu hunig blentyn, yn fuan i ddwylo’r brenin, a threuliodd ei dyddiau’n lleian yn "
    "Sempringham; nid oedd etifedd i gynnal traddodiadau’r arweinydd coll, ac mae Lloyd yn dyfynnu galarnad Gruffudd ab yr "
    "Ynad Coch, sy’n galw ar Dduw i’r môr ddod dros y tir ac yn gofyn pam y gadawyd hwy i hir flinder; i genhedlaeth bell, medd Lloyd, y perthynai gweld nad yn ofer y bu’r tywysog olaf fyw, ond iddo drwy waith ei fywyd helpu i adeiladu’n gadarn wead parhaol cenedligrwydd Cymru."),
   _L2)
_c("f28a-lloyd-1194", _LL2, "The Close of the Twelfth Century: Llywelyn’s rise in Gwynedd", _LLOYD,
   ("When Gerald passed through North Wales in 1188 the young Llywelyn had already begun to harass his uncles Dafydd and "
    "Rhodri, who between them held most of their father’s realm; about 1190 the sons of Cynan drove Rhodri out of "
    "Anglesey; he sought the help of Reginald, king of Man, marrying his daughter, and in 1193 with a Manx contingent "
    "expelled his rivals and again held Aberffraw; thus passed the ‘Gaelic Summer’ (haf y gwyddyl), so called no doubt from "
    "the Gaelic-speaking allies from Man; before the year was out the sons of Cynan had ejected Rhodri again. In 1194, with "
    "Gruffudd and Maredudd ap Cynan, Llywelyn defeated Dafydd in a fiercely contested battle at the mouth of the Conwy; "
    "Cynddelw sang ‘Many were the foes of my lord, but there fell of them in the fight seven times the number of the "
    "stars’; Prydydd y Moch said that ‘at ten he was the bold darling of fortune — the terrible Llywelyn’; after Aberconwy "
    "Llywelyn won fresh triumphs at the passage of the Menai at Porthaethwy (‘Over the sounding surge we rode our steeds as "
    "they swam’) and at Coedaneu in the heart of Anglesey, but the story can only be told in the barest outline. Rhodri "
    "died in 1195; for the next five years Gruffudd ap Cynan ruled Anglesey, Arfon, Arllechwedd and Llŷn, excluding Llywelyn "
    "from Aberffraw; Maredudd no doubt had Meirionnydd; Llywelyn’s portion was east of the Conwy, where Dafydd had ruled. "
    "Gruffudd died in 1200 and was buried at Aberconwy.",
    "Pan aeth Gerallt drwy Ogledd Cymru yn 1188 roedd y Llywelyn ifanc eisoes wedi dechrau poeni ei ewythrod Dafydd a "
    "Rhodri, a ddaliai rhyngddynt y rhan fwyaf o deyrnas eu tad; tua 1190 gyrrodd meibion Cynan Rodri o Fôn; ceisiodd "
    "gymorth Rhagnall, brenin Manaw, gan briodi ei ferch, ac yn 1193 gyda mintai o Fanaw gyrrodd ei wrthwynebwyr allan a "
    "dal Aberffraw eto; felly yr aeth ‘Haf y Gwyddyl’ heibio, a elwid felly, mae’n siŵr, oherwydd y cynghreiriaid "
    "Gaeleg eu hiaith o Fanaw; cyn diwedd y flwyddyn roedd meibion Cynan wedi bwrw Rhodri allan eto. Yn 1194, gyda Gruffudd "
    "a Maredudd ap Cynan, trechodd Llywelyn Ddafydd mewn brwydr ffyrnig yn aber Conwy; canodd Cynddelw fod saith gwaith "
    "nifer y sêr o elynion ei arglwydd wedi syrthio yn y frwydr; dywedodd Prydydd y Moch ei fod yn ddeg oed yn anwylyd "
    "beiddgar ffawd, y Llywelyn ofnadwy; wedi Aberconwy enillodd Llywelyn fuddugoliaethau newydd wrth groesi’r Fenai ym "
    "Mhorthaethwy, lle bu’n marchogaeth meirch yn nofio dros y dygyfor, ac yng Nghoedana ym mherfedd Môn, ond dim ond yn "
    "ei amlinelliad moelaf y gellir adrodd yr hanes. Bu farw Rhodri yn 1195; am y pum mlynedd nesaf rheolai Gruffudd ap "
    "Cynan Fôn, Arfon, Arllechwedd a Llŷn, gan gadw Llywelyn o Aberffraw; mae’n siŵr mai Maredudd a gafodd Feirionnydd; "
    "roedd cyfran Llywelyn i’r dwyrain o Gonwy, lle bu Dafydd yn rheoli. Bu farw Gruffudd yn 1200 a’i gladdu yn Aberconwy."),
   _L2)

# ---------------------------------------------------------------- other printed sources
_c("f28a-lbs-pumsaint", ("Baring-Gould and Fisher, Lives of the British Saints III", "Baring-Gould a Fisher, Lives of the British Saints III"),
   "SS. Gwyn, Gwyno, Gwynoro, Celynin and Ceitho, Confessors",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. III (London, 1911), Internet Archive",
    "S. Baring-Gould a J. Fisher, The Lives of the British Saints, cyf. III (Llundain, 1911), Internet Archive"),
   ("The Demetian Calendar, earliest known copy in Cwrtmawr MS 44 (sixteenth century), says the festival of the Five Saints "
    "(Y Pumpsaint) is on All Saints’ Day; they were five brothers born at one birth, sons of Cynyr Farfwyn of the parish of "
    "Cynwyl Gaio, named Gwyn, Gwyno, Gwynoro, Celynin and Ceitho, and Ceitho has a special festival (5 August). The church "
    "of Llanpumpsaint is dedicated to them, and formerly a chapel called Pumpsaint in Cynwyl Gaio; Llangeitho is Ceitho’s. "
    "Carreg Pumpsaint, a block of sandstone shaped like a column with large oval hollows in its sides, three and a half feet "
    "high, stands at the foot of the hill below the Ogofau, the old Roman gold mines; tradition says the five saints laid "
    "their heads against it in a storm, sleep in the caverns of the Ogofau, and will wake when King Arthur returns.",
    "Dywed Calendr Dyfed, y mae’r copi hynaf hysbys ohono yn llawysgrif Cwrtmawr 44 (yr unfed ganrif ar bymtheg), fod gŵyl "
    "y Pumsaint ar Ŵyl yr Holl Saint; pum brawd a aned ar un enedigaeth oeddent, meibion Cynyr Farfwyn o blwyf Cynwyl Gaeo, "
    "o’r enwau Gwyn, Gwyno, Gwynoro, Celynin a Cheitho, ac mae gan Geitho ŵyl arbennig (5 Awst). Cysegrwyd eglwys "
    "Llanpumsaint iddynt, a chapel o’r enw Pumpsaint gynt yng Nghynwyl Gaeo; Ceitho biau Llangeitho. Saif Carreg Pumpsaint, "
    "maen tywodfaen ar ffurf colofn â phantiau hirgrwn mawr yn ei hochrau, tair troedfedd a hanner o uchder, wrth droed y "
    "bryn islaw’r Ogofau, yr hen weithfeydd aur Rhufeinig; yn ôl y traddodiad gosododd y pum sant eu pennau yn ei herbyn "
    "mewn storm, maent yn cysgu yn ogofeydd yr Ogofau, a byddant yn deffro pan ddaw’r Brenin Arthur yn ôl."),
   "https://archive.org/details/livesofbritishsa03bariuoft")
_c("f28a-wcd-custennin", ("Bartrum, WCD", "Bartrum, WCD"), "Custennin Gorneu; Custennin Fendigaid; Custennin Goronog",
   ("P. C. Bartrum, A Welsh Classical Dictionary (National Library of Wales, 1993), Internet Archive",
    "P. C. Bartrum, A Welsh Classical Dictionary (Llyfrgell Genedlaethol Cymru, 1993), Internet Archive"),
   ("Custennin Gorneu appears in Bonedd y Saint as ancestor of SS. Cybi and Iestyn through his son Erbin, and a later text "
    "makes him father of St Digain; Bonedd y Saint §76 gives his ancestry as Erbin ap Custennin Gorneu ap Cynfar ap Tudwal, "
    "the same as that of Custennin Fendigaid; the much earlier pedigree of Erbin (Jesus College MS 20) makes Erbin son of "
    "Cynfor ap Tudwal, the name Custennin evidently omitted by accident; so Custennin Gorneu and Custennin, grandfather of "
    "Arthur, have been tacitly identified; in ‘Geraint and Enid’ Erbin ap Custennin is Arthur’s uncle and Geraint ab Erbin "
    "his first cousin; from his cognomen he was a man of Cornwall, and his descendants, including Arthur, are people of Devon "
    "and Cornwall; a late pedigree makes King March of Cornwall son of Meirchion ap Custennin. Custennin Fendigaid is the "
    "Brut y Brenhinedd name for Geoffrey’s Constantine, who came from Armorica with 2,000 men when the Britons asked for "
    "help, won the victory and was made king, father of Constans, Emrys Wledig and Uthr Bendragon; the tract of the "
    "Twenty-four Mightiest Kings says he founded Caer Wimbyr, Caer Went and Caer Wrangon (Warwick, Chepstow, Worcester) and "
    "was called Custennin Waredwr, ‘the deliverer’, and Custennin Fendigaid, ‘the blessed’; Bartrum sees no good reason to "
    "doubt the pedigree, but thinks it more probable he or his near ancestors came from Arfon. ‘Goronog’, ‘crowned’, is a "
    "corruption of ‘Gorneu’ traceable through versions of Bonedd y Saint; Henry Rowlands (Mona Antiqua Restaurata, 2nd ed. "
    "1766) took Cystennyn Goronawg to be Geoffrey’s Constantine ap Cadwr, and called Geraint ab Erbin grandson of "
    "Constantine, duke of Cornwall, successor of King Arthur.",
    "Mae Custennin Gorneu yn ymddangos ym Monedd y Saint yn hynafiad i’r Saint Cybi ac Iestyn drwy ei fab Erbin, ac mae "
    "testun diweddarach yn ei wneud yn dad i Sant Digain; mae Bonedd y Saint §76 yn rhoi ei ach fel Erbin ap Custennin "
    "Gorneu ap Cynfar ap Tudwal, yr un ach â Chustennin Fendigaid; mae ach Erbin sy’n llawer cynharach (llawysgrif Coleg Iesu "
    "20) yn gwneud Erbin yn fab Cynfor ap Tudwal, a’r enw Custennin wedi’i hepgor yn ddamweiniol; felly uniaethwyd Custennin "
    "Gorneu a Chustennin, taid Arthur, yn ddistaw; yn ‘Geraint ac Enid’ mae Erbin ap Custennin yn ewythr i Arthur a Geraint "
    "ab Erbin yn gefnder iddo; o’i gyfenw gŵr o Gernyw ydoedd, a phobl Dyfnaint a Chernyw yw ei ddisgynyddion, Arthur yn eu "
    "plith; mae ach ddiweddar yn gwneud y Brenin March o Gernyw yn fab Meirchion ap Custennin. Custennin Fendigaid yw enw "
    "Brut y Brenhinedd ar Gystennin Sieffre, a ddaeth o Lydaw gyda 2,000 o wŷr pan ofynnodd y Brythoniaid am gymorth, a "
    "enillodd y fuddugoliaeth ac a wnaed yn frenin, tad Constans, Emrys Wledig ac Uthr Bendragon; dywed traethawd y "
    "Pedwar Brenin ar Hugain Cryfaf iddo sefydlu Caer Wimbyr, Caer Went a Chaer Wrangon (Warwick, Cas-gwent, Caerwrangon) a’i "
    "alw’n Gustennin Waredwr a Chustennin Fendigaid; ni wêl Bartrum reswm da dros amau’r ach, ond tybia ei bod yn fwy "
    "tebygol iddo ef neu ei hynafiaid agos ddod o Arfon. Llygriad o ‘Gorneu’ yw ‘Goronog’, y gellir ei olrhain drwy fersiynau "
    "o Fonedd y Saint; credai Henry Rowlands (Mona Antiqua Restaurata, ail arg. 1766) mai Cystennin Goronog oedd Cystennin ap "
    "Cadwr Sieffre, a galwodd Geraint ab Erbin yn ŵyr i Gystennin, dug Cernyw, olynydd y Brenin Arthur."),
   "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")
_c("f28a-guest-lleu", ("Guest, The Mabinogion", "Guest, The Mabinogion"), "Math the Son of Mathonwy: the death of Lleu",
   ("Lady Charlotte Guest (trans.), The Mabinogion (Everyman edition, 1902), Internet Archive",
    "Yr Arglwyddes Charlotte Guest (cyf.), The Mabinogion (argraffiad Everyman, 1902), Internet Archive"),
   ("Lleu tells Blodeuwedd that the spear that strikes him must be a year in the forming, with nothing done towards it "
    "except during the sacrifice on Sundays; he cannot be slain within a house nor without, on horseback nor on foot, but "
    "only by making a bath by the side of a river, with a roof over the cauldron thatched well and tightly, and a buck "
    "beside it, if he stands with one foot on the buck’s back and the other on the edge of the cauldron. Gronw toiled at "
    "the spear and in a twelvemonth it was ready; Blodeuwedd bade him lie in ambush on the hill now called Bryn Kyvergyr, "
    "on the bank of the river Cynvael, and had all the goats of the cantref brought to the other side of the river; Lleu "
    "went into the bath, a buck was brought, he stood as he had said, and Gronw rose on the hill, rested on one knee and "
    "struck him in the side with the dart; Lleu flew up in the form of an eagle with a fearful scream. Afterwards Gronw "
    "withdrew to Penllyn and sent an embassy offering land, domain, gold or silver; Lleu would accept no less than to stand "
    "where Gronw had stood and aim at him in turn.",
    "Dywed Lleu wrth Flodeuwedd fod rhaid i’r waywffon a’i trawai fod flwyddyn yn cael ei gwneud, heb wneud dim ati ond "
    "yn ystod yr aberth ar y Suliau; ni ellir ei ladd mewn tŷ nac allan, ar farch nac ar droed, ond drwy wneud baddon ar "
    "lan afon, a tho dros y pair wedi’i doi’n dda ac yn dynn, a bwch wrth ei ymyl, os saif ag un droed ar gefn y bwch a’r "
    "llall ar ymyl y pair. Llafuriodd Gronw ar y waywffon ac ymhen blwyddyn roedd yn barod; gorchmynnodd Blodeuwedd iddo "
    "ymguddio ar y bryn a elwir yn awr Bryn Cyfergyr, ar lan afon Cynfal, a pheri dwyn holl eifr y cantref i ochr arall yr "
    "afon; aeth Lleu i’r baddon, dygwyd bwch, safodd fel y dywedasai, a chododd Gronw ar y bryn, gorffwys ar un ben-glin a’i "
    "daro yn ei ystlys â’r bicell; ehedodd Lleu i fyny ar ffurf eryr gan roi sgrech ofnadwy. Wedyn ciliodd Gronw i Benllyn "
    "ac anfon cennad yn cynnig tir, daear, aur neu arian; ni fynnai Lleu ddim llai na sefyll lle safodd Gronw ac anelu ato "
    "yntau yn ei dro."),
   "https://archive.org/details/TheMabinogionGuest1902")
_c("f28a-hb-emrys", ("History of the Britons", "Historia Brittonum"), "History of the Britons, chapters 42, 48 and 66",
   ("Nennius, History of the Britons, translated by J. A. Giles; Internet Medieval Sourcebook, Fordham University",
    "Nennius, Historia Brittonum, cyfieithiad Saesneg J. A. Giles; Internet Medieval Sourcebook, Prifysgol Fordham"),
   ("Asked his name, the boy answers ‘I am called Ambrose (in British Embresguletic)’ and ‘A Roman consul was my father’; "
    "the king assigned him that city, with all the western provinces of Britain, and departing with his wise men to the "
    "region named Gueneri built a city called after his name Cair Guorthegirn (ch. 42). Pascent, son of Vortigern, reigned in "
    "the two provinces Builth and Guorthegirnaim after his father’s death, granted him by Ambrosius, ‘who was the great king "
    "among the kings of Britain’ (ch. 48). From the reign of Vortigern to the quarrel between Guitolinus and Ambrosius are "
    "twelve years, ‘which is Guolopum, that is Catgwaloph’ (ch. 66).",
    "Pan ofynnir ei enw, ateba’r bachgen mai Ambrosius y’i gelwir (yn y Frythoneg Embresguletic) ac mai conswl Rhufeinig "
    "oedd ei dad; rhoes y brenin iddo’r ddinas honno, gyda holl daleithiau gorllewinol Prydain, ac wedi ymadael â’i ddoethion "
    "i’r ardal a elwid Gueneri adeiladodd ddinas a alwyd ar ei enw, Cair Guorthegirn (pen. 42). Teyrnasodd Pasgen fab "
    "Gwrtheyrn yn nwy dalaith Buellt a Gwrtheyrnion wedi marw ei dad, a roddwyd iddo gan Ambrosius, y brenin mawr ymhlith "
    "brenhinoedd Prydain (pen. 48). O deyrnasiad Gwrtheyrn hyd y ffrae rhwng Guitolinus ac Ambrosius mae deuddeng mlynedd, "
    "sef Guolopum, hynny yw Catgwaloph (pen. 66)."),
   "https://sourcebooks.web.fordham.edu/basis/nennius-full.asp")
_c("f28a-geof-emrys", ("Geoffrey of Monmouth", "Sieffre o Fynwy"), "Histories of the Kings of Britain, book VIII: Aurelius Ambrosius",
   ("Geoffrey of Monmouth, translated by Sebastian Evans (Everyman’s Library); Internet Archive",
    "Sieffre o Fynwy, cyfieithiad Sebastian Evans (Everyman’s Library); Internet Archive"),
   ("Aurelius turned all his thought to the restoration of the realm and of the churches, the renewal of peace and law; at "
    "Winchester, by the advice of Bishop Eldad, he went to the monastery near Kaercaradoc, now Salisbury, where the earls "
    "and princes lay buried whom Hengist had betrayed, a convent of three hundred brethren on the Mount of Ambrius; looking "
    "on the place he was moved to tears and resolved to make it memorable for men who had died for their country; the stones "
    "were fetched and set up again round the burial-place, and at Whitsuntide, with clergy and people summoned from all "
    "Britain to the Mount of Ambrius, he wore his crown and gave York to Samson and Caerleon to Dubricius. Later Eopa, a "
    "Saxon, made a compact with Pascentius, shaved his beard, took the habit of a monk and came to Winchester as a "
    "physician, and gave the king a poisoned drink; while this was done a star of marvellous size and brightness appeared, "
    "with a ray on which was a ball of fire in the likeness of a dragon; the king was buried by the bishops within the "
    "Giants’ Dance, nigh the convent of Ambrius, as he had instructed when alive, and Uther was crowned.",
    "Trodd Aurelius ei holl feddwl at adfer y deyrnas a’r eglwysi, ac adnewyddu heddwch a chyfraith; yng Nghaerwynt, ar "
    "gyngor yr Esgob Eldad, aeth i’r fynachlog ger Caer Garadog, sef Caersallog yn awr, lle gorweddai’r ieirll a’r "
    "tywysogion a fradychwyd gan Hengist, cwfaint o dri chant o frodyr ar Fynydd Ambrius; wrth edrych ar y lle daeth dagrau "
    "i’w lygaid a phenderfynodd wneud y lle’n gofiadwy i wŷr a fu farw dros eu gwlad; cyrchwyd y meini a’u gosod eto o gylch "
    "y fynwent, ac ar y Sulgwyn, a’r clerigwyr a’r bobl wedi’u galw o bob rhan o Brydain i Fynydd Ambrius, gwisgodd ei goron "
    "a rhoi Efrog i Samson a Chaerllion i Ddyfrig. Yn ddiweddarach gwnaeth Eopa, Sais, gytundeb â Phasgen, eilliodd ei farf, "
    "gwisgodd abid mynach a dod i Gaerwynt yn feddyg, a rhoi diod wenwynig i’r brenin; tra gwnaed hyn ymddangosodd seren "
    "ryfeddol o faint a disgleirdeb, ag un pelydryn arni a phelen o dân ar lun draig; claddwyd y brenin gan yr esgobion o "
    "fewn Côr y Cewri, ger cwfaint Ambrius, fel y gorchmynasai pan oedd fyw, a choronwyd Uthr."),
   "https://archive.org/stream/geoffreyofmonmou00geofuoft/geoffreyofmonmou00geofuoft_djvu.txt")
_c("f28a-dickens", ("Dickens, The Uncommercial Traveller", "Dickens, The Uncommercial Traveller"),
   "The Uncommercial Traveller, chapter II: The Shipwreck",
   ("Charles Dickens, The Uncommercial Traveller (1860), Internet Archive",
    "Charles Dickens, The Uncommercial Traveller (1860), Internet Archive"),
   ("Dickens came to the bay on the last day but one of 1859, having travelled two hundred miles; a tug-steamer, a lighter, "
    "a boat and a turning windlass lay in the calm, and the ‘slight obstruction’ a few yards from his feet was the uppermost "
    "fragment of the wreck of the Royal Charter; divers were lifting that day the gold found the day before, some "
    "twenty-five thousand pounds; of £350,000 worth of gold about £300,000 had been recovered; sovereigns at first drifted in "
    "with the sand and lay scattered over the beach like sea-shells; the sea had beaten one great ingot of gold deep into a "
    "heavy piece of the ship’s iron work. A man on the nearest hill-top, blown out of bed about daybreak by the wind "
    "stripping his roof, saw from a ladder with his neighbour a dark troubled object close in with the land; they went down, "
    "found the sea beating over a great broken ship, and gave the alarm; the scattered quarrymen and fishermen came running, "
    "their clergyman among them, and wool from the cargo blew in with the foam; the people were none the richer for the "
    "wreck, for it was the season of the herring shoal. The clergyman, the Rev. Stephen Roose Hughes of Llanallgo, had had "
    "forty-four of the drowned in his little church at one time, and worked alone among them for hours, cutting off "
    "buttons, hair and marks from linen to help identification; his wife and two sisters-in-law came among the bodies to "
    "help mourners; one hundred and forty-five bodies then lay in the churchyard; the unidentified were buried four to a "
    "grave, each numbered in a register with a matching number on coffin and grave; the identified were buried singly, and "
    "where bodies were recognised from the register and reburied he read the funeral service a second time; Dickens doubted "
    "whether the Master’s service had ever been done better than ‘in this bleak spot upon the rugged coast of Wales’.",
    "Daeth Dickens i’r bae ar y diwrnod olaf ond un o 1859, wedi teithio dau gan milltir; gorweddai tynfad stêm, ysgraff, "
    "cwch a chwimsi’n troi yn y llonyddwch, a’r ‘rhwystr bach’ ychydig lathenni o’i draed oedd darn uchaf llongddrylliad y "
    "Royal Charter; codai’r deifwyr y diwrnod hwnnw yr aur a gafwyd y diwrnod cynt, gwerth rhyw bum mil ar hugain o "
    "bunnoedd; o werth £350,000 o aur roedd tua £300,000 wedi’i adfer; ar y dechrau daeth sofrenni i mewn gyda’r tywod a "
    "gorwedd ar wasgar dros y traeth fel cregyn; roedd y môr wedi curo un ingot mawr o aur yn ddwfn i ddarn trwm o haearn y "
    "llong. Gwelodd dyn ar y copa agosaf, a chwythwyd o’i wely tua’r wawr gan y gwynt a oedd yn rhwygo’i do, o ysgol gyda’i "
    "gymydog wrthrych tywyll cythryblus yn agos at y tir; aethant i lawr, cael y môr yn curo dros long fawr ddrylliedig, a "
    "rhoi’r rhybudd; daeth y chwarelwyr a’r pysgotwyr gwasgaredig yn rhedeg, a’u clerigwr yn eu plith, a chwythodd gwlân o’r "
    "llwyth i mewn gyda’r ewyn; nid oedd y bobl ddim cyfoethocach o’r llongddrylliad, gan ei bod yn dymor yr heigiau "
    "penwaig. Roedd y clerigwr, y Parch. Stephen Roose Hughes o Lanallgo, wedi cael pedwar ar ddeg a deugain o’r boddedigion "
    "yn ei eglwys fach ar un pryd, a gweithiodd ar ei ben ei hun yn eu plith am oriau, yn torri botymau, gwallt a nodau "
    "oddi ar liain i helpu eu hadnabod; deuai ei wraig a’i ddwy chwaer-yng-nghyfraith i blith y cyrff i helpu’r galarwyr; "
    "gorweddai cant pedwar deg a phump o gyrff yn y fynwent bryd hynny; claddwyd y rhai anhysbys bedwar i fedd, pob un wedi’i "
    "rifo mewn cofrestr â rhif cyfatebol ar arch a bedd; claddwyd y rhai a adnabuwyd ar eu pen eu hunain, a lle’r adnabuwyd "
    "cyrff o’r gofrestr a’u hailgladdu darllenodd y gwasanaeth claddu eilwaith; amheuai Dickens a wnaed gwasanaeth y Meistr "
    "erioed yn well nag yn y llecyn llwm hwn ar arfordir garw Cymru."),
   "https://archive.org/details/uncommercialtrav00dick_0")
_c("f28a-tupper", ("Tupper, History of Guernsey", "Tupper, History of Guernsey"),
   "The History of Guernsey and its Bailiwick: the invasion of 1372",
   ("Ferdinand Brock Tupper, The History of Guernsey and its Bailiwick (Guernsey, 1854), Internet Archive",
    "Ferdinand Brock Tupper, The History of Guernsey and its Bailiwick (Guernsey, 1854), Internet Archive"),
   ("In 1372 Sir Owen of Wales invaded Guernsey, and popular tradition named the invasion ‘La Descente des Aragousais’, "
    "from the men of Aragon who seem to have made up a large part of the force; they are supposed to have landed by night "
    "opposite the pond of the Grande Mare and, finding water in front, waited for daylight; the first encounter was near "
    "the Houguette in the Catel parish, where the islanders were defeated with severe loss and retreated towards Castle "
    "Cornet; a later stand was made on high ground in the upper town still called ‘La Bataille’, probably to gain time until "
    "the tide let the governor, Rose or Rous, reach the castle; Battle Lane lies between St John and Havilland streets, and "
    "the Rouge Rue on the hill west of St John’s church is said to take its name from the fighting. Froissart says the "
    "castle was strong and well provided, so not easily won; Tupper thinks the siege lasted several weeks and that "
    "Froissart’s ‘artillery’ meant missile weapons such as arrows rather than cannon. Holinshed wrote that the French king "
    "sent 4,000 men under ‘one Yvans, a banished Welsh gentleman’, who defeated Sir Edmund Rous, captain of the isle, and "
    "besieged him in Castle Cornet until the French king called him back.",
    "Yn 1372 ymosododd Syr Owain o Gymru ar Guernsey, a galwodd traddodiad poblogaidd y cyrch yn ‘La Descente des "
    "Aragousais’, ar ôl gwŷr Aragón a oedd, mae’n debyg, yn rhan fawr o’r llu; tybir iddynt lanio liw nos gyferbyn â llyn "
    "y Grande Mare ac, wedi cael dŵr o’u blaen, aros am y wawr; bu’r ymladd cyntaf ger yr Houguette ym mhlwyf y Catel, lle "
    "trechwyd yr ynyswyr â cholled drom ac enciliasant tua Castle Cornet; safwyd eto ar dir uchel yn y dref uchaf a elwir o "
    "hyd yn ‘La Bataille’, i ennill amser mae’n debyg nes i’r trai adael i’r llywodraethwr, Rose neu Rous, gyrraedd y "
    "castell; mae Battle Lane rhwng strydoedd St John a Havilland, a dywedir bod y Rouge Rue ar y bryn i’r gorllewin o "
    "eglwys St John yn cael ei henw o’r ymladd. Dywed Froissart fod y castell yn gryf ac wedi’i ddarparu’n dda, felly nid "
    "hawdd ei ennill; tybia Tupper i’r gwarchae bara rai wythnosau ac mai arfau taflu megis saethau, nid canonau, oedd "
    "‘artillery’ Froissart. Ysgrifennodd Holinshed i frenin Ffrainc anfon 4,000 o wŷr dan ‘un Yvans, bonheddwr alltud o "
    "Gymro’, a drechodd Syr Edmund Rous, capten yr ynys, a gwarchae arno yn Castle Cornet nes i frenin Ffrainc ei alw’n ôl."),
   "https://archive.org/details/historyofguernse00tupprich")
_c("f28a-lewis-amlwch", ("Lewis, 1849", "Lewis, 1849"), "Amlwch, in A Topographical Dictionary of Wales",
   ("Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), British History Online"),
   ("The mineral produce is shipped at Amlwch, a creek to the port of Beaumaris, whose harbour has been much enlarged by "
    "the proprietors of the mines; under an Act of 1793 a pier was erected in 1814 and a breakwater in 1822, making it one "
    "of the most secure and commodious harbours on the coast of North Wales, with a lighthouse with a steady light; it takes "
    "vessels of 300 tons, and thirty to forty vessels of 30 to 200 tons carry the produce and bring in supplies; exports "
    "are copper, ochre, salt and corn, imports coal, old iron for the precipitation of copper, and shop goods. Mine water "
    "charged with copper is raised into reservoirs at different levels and iron put into it, the copper settling as mud; a "
    "ton of such sediment will generally give about twelve hundredweight of pure copper, finer than that from the ore; the "
    "last of the water deposits yellow ochre, refined, dried and shipped for painters; all the ore is now smelted at "
    "Amlwch in reverberatory furnaces whose chimneys are more than forty feet high; in 1829 the works produced 16,400 tons "
    "of ore, employing more than 1,500 persons. The church of St Elaeth, spacious, with a lofty square embattled tower "
    "crowned with pinnacles, was erected in 1800 at a cost of £2,500 paid by the Earl of Uxbridge, the Rev. Edward Hughes "
    "and Mr Williams; a literary and scientific institution gives monthly lectures, mechanics being admitted for two "
    "shillings a year; a National school built in 1821 for £1,200, helped by subscriptions of the miners and inhabitants, "
    "teaches about 140 boys and 100 girls free.",
    "Caiff cynnyrch y mwynau ei allforio yn Amlwch, cilfach i borthladd Biwmares, a’r harbwr wedi’i helaethu’n fawr gan "
    "berchnogion y gweithfeydd; dan Ddeddf 1793 codwyd pier yn 1814 a morglawdd yn 1822, gan ei wneud yn un o harbwrs "
    "mwyaf diogel a chyfleus arfordir Gogledd Cymru, gyda goleudy â golau cyson; gall llongau 300 tunnell ei gyrraedd, ac "
    "mae deg ar hugain i ddeugain o longau 30 i 200 tunnell yn cario’r cynnyrch ac yn dwyn nwyddau i mewn; yr allforion yw "
    "copr, ocr, halen ac ŷd, a’r mewnforion glo, hen haearn i waddodi copr, a nwyddau siop. Codir dŵr y gwaith, sy’n llawn "
    "copr, i gronfeydd ar wahanol lefelau a rhoi haearn ynddo, a’r copr yn setlo’n llaid; bydd tunnell o’r gwaddod fel "
    "arfer yn rhoi tua deuddeg canpwys o gopr pur, mân na’r copr o’r mwyn; mae olaf y dŵr yn gadael ocr melyn, a gaiff ei "
    "buro, ei sychu a’i allforio i baentwyr; toddir yr holl fwyn yn awr yn Amlwch mewn ffwrneisi adlewyrchol â simneiau dros "
    "ddeugain troedfedd o uchder; yn 1829 cynhyrchodd y gweithfeydd 16,400 tunnell o fwyn, gan gyflogi dros 1,500 o bobl. "
    "Codwyd eglwys Sant Eleth, adeilad helaeth â thŵr sgwâr uchel bylchog a phinaclau arno, yn 1800 am £2,500 a dalwyd gan "
    "Iarll Uxbridge, y Parch. Edward Hughes a Mr Williams; rhoddai sefydliad llenyddol a gwyddonol ddarlithoedd misol, a "
    "derbynnid crefftwyr am ddau swllt y flwyddyn; dysgai ysgol Genedlaethol a godwyd yn 1821 am £1,200, gyda help "
    "tanysgrifiadau’r mwynwyr a’r trigolion, tua 140 o fechgyn a 100 o ferched yn rhad."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp25-52")
_c("f28a-elvet", ("Elvet Lewis, Sweet Singers of Wales", "Elfed, Sweet Singers of Wales"), "Sweet Singers of Wales: Edmund Prys",
   ("Howell Elvet Lewis, Sweet Singers of Wales; Christian Classics Ethereal Library",
    "Howell Elvet Lewis (Elfed), Sweet Singers of Wales; Christian Classics Ethereal Library"),
   ("Prys turned the whole of the Psalms into verse that could be sung; it is said his custom was to prepare a psalm for "
    "each Sunday, to be chanted in church; his knowledge of Hebrew sometimes gave a better rendering than even the Welsh "
    "Bible; published whole in 1621, the version, though lacking variety of metre, has been since its first appearance one "
    "of the chief treasures of Welsh hymnology; single verses did great service on ‘the field of Association’ (maes y "
    "Gymanfa), as when John Elias gave one out and the assembly took it up in unison, slowly at first and then swelling ‘like "
    "the splendid rush and roar of a mighty sea’; his favourites included Prys’s Psalm 57:11 and Psalm 141:3, which Lewis "
    "renders ‘Set on my mouth a seal, O Lord, / Lest witty word offendeth’. An eighteenth-century preacher who crossed to "
    "Anglesey was met at Penmynydd by a band gathered to stop him; he mounted a large stone beside the house, turned his face "
    "toward Carnarvon and gave out Psalm 121, ‘I lift mine eyes unto the hills / Whence willing help shall come’; supposing "
    "he expected armed men from the hills of Arfon, the band drew back, some crept along under the fence to listen, and one "
    "later called it the most wonderful day of his life.",
    "Trodd Prys y Salmau i gyd yn benillion y gellid eu canu; dywedir mai ei arfer oedd paratoi salm ar gyfer pob Sul, i’w "
    "chanu yn yr eglwys; rhoddai ei wybodaeth o’r Hebraeg weithiau well cyfieithiad na’r Beibl Cymraeg hyd yn oed; wedi ei "
    "chyhoeddi’n gyfan yn 1621, er bod diffyg amrywiaeth yn ei mesurau, bu’r fersiwn er ei hymddangosiad cyntaf yn un o "
    "brif drysorau emynyddiaeth Cymru; gwnaeth penillion unigol wasanaeth mawr ar faes y Gymanfa, fel pan ledai John Elias "
    "un a’r dyrfa’n ei godi’n unsain, yn araf i ddechrau ac yna’n chwyddo fel rhuthr a rhu môr mawr; ymhlith ei ffefrynnau "
    "roedd Salm 57:11 a Salm 141:3 yn fersiwn Prys. Cyfarfuwyd pregethwr o’r ddeunawfed ganrif a groesodd i Fôn gan fintai "
    "ym Mhenmynydd a ddaethai i’w rwystro; safodd ar garreg fawr wrth y tŷ, troi ei wyneb tua Chaernarfon a ledio Salm 121 yn fersiwn "
    "Prys; gan dybio ei fod yn disgwyl gwŷr arfog o fryniau Arfon, ciliodd y "
    "fintai, ymlusgodd rhai dan gysgod y clawdd i wrando, a galwodd un ef wedyn yn ddiwrnod mwyaf rhyfeddol ei fywyd."),
   "https://ccel.org/ccel/lewis_he/sswales.sswales.c02c.html")

# ---------------------------------------------------------------- Dictionary of Welsh Biography and web sources
_c("f28a-dwb-prichard", _DS, "PRICHARD, RHYS (‘Yr Hen Ficer’; 1579? – 1644), cleric and poet", _DWB,
   ("He was compelled by Laud to take his MA degree, and on the resignation of Richard Baylie of St John’s College, "
    "14 September 1626, was made chancellor of St Davids, and later canon, the living of Llawhaden being attached to the "
    "post; he died about December 1644 and was buried in the cathedral churchyard; his son Samuel’s daughter Elizabeth "
    "married Thomas, son of Roger Mainwaring, bishop of St Davids. His work was first printed by Stephen Hughes; Rice Rees "
    "edited it as Y Seren Foreu, neu Ganwyll y Cymry (Llandovery, 1841); editions include Shrewsbury c. 1740 and Y seren "
    "foreu (Llandovery, 1770); Sir John Ballinger wrote the bibliography of the poems in Y Cymmrodor xiii; D. Gwenallt "
    "Jones, Y Ficer Prichard a ‘Canwyll y Cymry’ (Caernarfon, 1946); Nesta Lloyd (ed.), Cerddi’r ficer (Swansea, 1994).",
    "Gorfodwyd ef gan Laud i gymryd ei radd MA, ac ar ymddiswyddiad Richard Baylie o Goleg Sant Ioan, 14 Medi 1626, fe’i "
    "gwnaed yn ganghellor Tyddewi, ac yn ddiweddarach yn ganon, a bywoliaeth Llanhuadain ynghlwm wrth y swydd; bu farw tua "
    "Rhagfyr 1644 a’i gladdu ym mynwent yr eglwys gadeiriol; priododd Elizabeth, merch ei fab Samuel, â Thomas, mab Roger "
    "Mainwaring, esgob Tyddewi. Argraffwyd ei waith gyntaf gan Stephen Hughes; golygodd Rice Rees ef fel Y Seren Foreu, neu "
    "Ganwyll y Cymry (Llanymddyfri, 1841); mae’r argraffiadau’n cynnwys Amwythig tua 1740 ac Y seren foreu (Llanymddyfri, "
    "1770); ysgrifennodd Syr John Ballinger lyfryddiaeth y cerddi yn Y Cymmrodor xiii; D. Gwenallt Jones, Y Ficer Prichard a "
    "‘Canwyll y Cymry’ (Caernarfon, 1946); Nesta Lloyd (gol.), Cerddi’r ficer (Abertawe, 1994)."),
   "https://biography.wales/article/s-PRIC-RHY-1579")
_c("f28a-dwb-shughes", _DS, "HUGHES, STEPHEN (1622 – 1688), early Nonconformist", _DWB,
   ("Son of John Hughes, mercer, Carmarthen; he received the living of Meidrym in 1654 and was a person of influence in the "
    "age of Cromwell; about 1658 he began the great work of his life, the publication of Welsh books for the peasantry, "
    "issuing the first part of Rhys Prichard’s work in 1659; the Restoration obliged him to leave Meidrym, but he is said to "
    "have continued to preach in Carmarthenshire and kept schools; he married Catherine, daughter of John Daniel, second "
    "mayor of Swansea, and made his home there; about 1670 he resumed publishing, with the support of Churchmen and "
    "Nonconformists, and in 1672 published the four parts of the Vicar’s work in one volume, with the Psalms and New "
    "Testament; in London he met Thomas Gouge and Charles Edwards and co-operated with them for over ten years; in 1677–8 "
    "he issued a cheap Welsh Bible; in 1681 he gave the Vicar’s work the title Canwyll y Cymru, by which it has ever since "
    "been known; with three others he translated Bunyan’s Pilgrim’s Progress, published in 1688 as Taith neu Siwrnai y "
    "Pererin; he died at Swansea in 1688; he was one of the men who began to convert the masses in Wales into conservers "
    "of the Welsh language.",
    "Mab John Hughes, masnachwr, Caerfyrddin; cafodd fywoliaeth Meidrim yn 1654 ac roedd yn ŵr dylanwadol yn oes Cromwell; "
    "tua 1658 dechreuodd waith mawr ei fywyd, cyhoeddi llyfrau Cymraeg i’r werin, gan gyhoeddi rhan gyntaf gwaith Rhys "
    "Prichard yn 1659; gorfododd yr Adferiad ef i adael Meidrim, ond dywedir iddo barhau i bregethu yn Sir Gaerfyrddin a "
    "chadw ysgolion; priododd Catherine, merch John Daniel, ail faer Abertawe, a gwneud ei gartref yno; tua 1670 ailddechreuodd "
    "gyhoeddi, gyda chefnogaeth Eglwyswyr ac Anghydffurfwyr, ac yn 1672 cyhoeddodd bedair rhan gwaith y Ficer mewn un "
    "gyfrol, gyda’r Salmau a’r Testament Newydd; yn Llundain cyfarfu â Thomas Gouge a Charles Edwards a chydweithio â hwy am "
    "dros ddeng mlynedd; yn 1677–8 cyhoeddodd Feibl Cymraeg rhad; yn 1681 rhoes i waith y Ficer y teitl Canwyll y Cymru, a "
    "adwaenir ef wrtho byth oddi ar hynny; gyda thri arall cyfieithodd Daith y Pererin Bunyan, a gyhoeddwyd yn 1688 fel "
    "Taith neu Siwrnai y Pererin; bu farw yn Abertawe yn 1688; roedd yn un o’r gwŷr a ddechreuodd droi gwerin Cymru yn "
    "geidwaid yr iaith Gymraeg."),
   "https://biography.wales/article/s-HUGH-STE-1622")
_c("f28a-dwb-lawgoch", _DS, "OWAIN ap THOMAS ap RHODRI (‘Owain Lawgoch’; died 1378)", _DWB,
   ("Born c. 1330, probably on his father Thomas’s estate of Tatsfield in Surrey; his visit to England in the summer of "
    "1365 was to claim his paternal inheritance, and having secured it he left for France again in March 1366; late in 1369, "
    "Anglo-French hostilities having been resumed in April 1369, he was deprived of his property in England and Wales for "
    "adhering to the king’s enemies; his claims were then exploited by French interests and plans laid for diverting "
    "English attention by an invasion of Wales under his leadership; the English authorities were prepared for an invasion "
    "of Wales as early as December 1369; the later vaticinatory poetry linked with a hero named Lawgoch (in one poem "
    "‘Lawgoch’ is identified with Owain ap Thomas ap Rhodri) shows that his fame left a deep impression on Wales.",
    "Ganed tua 1330, mae’n debyg ar ystad ei dad Thomas yn Tatsfield yn Surrey; diben ei ymweliad â Lloegr yn haf 1365 oedd "
    "hawlio etifeddiaeth ei dad, ac wedi ei sicrhau gadawodd am Ffrainc eto ym Mawrth 1366; yn hwyr yn 1369, wedi i’r "
    "rhyfel rhwng Lloegr a Ffrainc ailddechrau yn Ebrill 1369, fe’i hamddifadwyd o’i eiddo yn Lloegr a Chymru am lynu wrth "
    "elynion y brenin; yna manteisiodd buddiannau Ffrengig ar ei hawliau a gwnaed cynlluniau i dynnu sylw’r Saeson drwy "
    "oresgyn Cymru dan ei arweiniad; roedd awdurdodau Lloegr yn barod am oresgyniad ar Gymru mor gynnar â Rhagfyr 1369; mae’r "
    "canu darogan diweddarach a gysylltir ag arwr o’r enw Lawgoch (mewn un gerdd uniaethir ‘Lawgoch’ ag Owain ap Thomas ap "
    "Rhodri) yn dangos i’w enwogrwydd adael argraff ddofn ar Gymru."),
   "https://biography.wales/article/s-OWAI-APT-1378")
_c("f28a-dwb-llwyd-arc", _DS, "LLWYD (LHUYD), HUMPHREY (1527 – 1568), physician and antiquary (archived article)", _DWB,
   ("In the letter accompanying the manuscript Llwyd explained that the map of Wales gave the ‘Auncient names of rivers, "
    "townes, people, and places’ as well as the modern English names, and that the map of England and Wales included the "
    "ancient names mentioned by Ptolemy, Pliny, Antonine and others; they were therefore intended as historical as much as "
    "geographical documents; completed only a few months before his death, they were the first separate printed maps of "
    "the regions concerned; the problems of their preparation are discussed by F. J. North in Humphrey Lhuyd’s maps of "
    "England and Wales (National Museum of Wales, 1937).",
    "Yn y llythyr a aeth gyda’r llawysgrif esboniodd Llwyd fod map Cymru’n rhoi hen enwau afonydd, trefi, pobloedd a "
    "lleoedd yn ogystal â’r enwau Saesneg diweddar, a bod map Cymru a Lloegr yn cynnwys yr hen enwau a enwir gan Ptolemi, "
    "Plinius, Antoninus ac eraill; felly fe’u bwriadwyd yn ddogfennau hanesyddol cymaint â daearyddol; wedi eu cwblhau "
    "ychydig fisoedd cyn ei farw, hwy oedd y mapiau printiedig ar wahân cyntaf o’r gwledydd dan sylw; trafodir problemau eu "
    "paratoi gan F. J. North yn Humphrey Lhuyd’s maps of England and Wales (Amgueddfa Genedlaethol Cymru, 1937)."),
   "https://biography.wales/article/arc_s-LLWY-HUM-1527")
_c("f28a-dwb-llwyd", _DS, "LLWYD, HUMPHREY (c. 1527 – 1568), antiquary and map-maker", _DWB,
   ("With a covering letter of 3 August 1568 he sent Ortelius three works: Commentarioli Britannicae descriptionis "
    "fragmentum, a short historical and geographical description of Britain, published in Cologne in 1572 through the "
    "influence of Ortelius and in English by Thomas Twyne as The breviary of Britayne (1573), and two maps. His Cronica "
    "Walliae, a translation of Llanstephan MS 61 into English with additions, completed in 1559, survives in five later "
    "manuscripts and formed the basis of David Powel’s Historie of Cambria (1584), the standard work on Welsh history "
    "until the twentieth century; Llwyd’s own text was not published until 2002. Gruffudd Hiraethog’s eulogy of 1563–4 "
    "praises his mastery of the liberal arts, particularly astronomy and mathematics, and attests his help with the Bill "
    "for the Welsh Bible; William Salesbury dedicated the second edition of his Welsh proverbs to him and in a letter of "
    "1566 called him ‘the most famous antiquarius of all our country’; his memorial in St Marcella’s Church, Denbigh, calls "
    "him ‘A famus worthy wight’.",
    "Gyda llythyr ar 3 Awst 1568 anfonodd at Ortelius dri gwaith: Commentarioli Britannicae descriptionis fragmentum, "
    "disgrifiad hanesyddol a daearyddol byr o Brydain, a gyhoeddwyd yn Cwlen yn 1572 drwy ddylanwad Ortelius ac yn Saesneg "
    "gan Thomas Twyne fel The breviary of Britayne (1573), a dau fap. Mae ei Cronica Walliae, cyfieithiad o lawysgrif "
    "Llansteffan 61 i’r Saesneg gydag ychwanegiadau, a gwblhawyd yn 1559, wedi goroesi mewn pum llawysgrif ddiweddarach a "
    "bu’n sail i Historie of Cambria David Powel (1584), y gwaith safonol ar hanes Cymru hyd yr ugeinfed ganrif; ni "
    "chyhoeddwyd testun Llwyd ei hun tan 2002. Mae moliant Gruffudd Hiraethog yn 1563–4 yn canmol ei feistrolaeth ar y "
    "celfyddydau breiniol, yn enwedig seryddiaeth a mathemateg, ac yn tystio i’w gymorth gyda’r Mesur dros y Beibl Cymraeg; "
    "cyflwynodd William Salesbury ail argraffiad ei ddiarhebion Cymraeg iddo ac mewn llythyr yn 1566 galwodd ef yr hynafiaethydd "
    "enwocaf yn eu holl wlad; mae ei gofeb yn eglwys Sant Marchell, Dinbych, yn ei alw’n ‘A famus worthy wight’."),
   "https://biography.wales/article/s12-LLWY-HUM-1527")
_c("f28a-dwb-djones", _DS, "JONES, WALTER DAVID MICHAEL (1895 – 1974), painter and poet", _DWB,
   ("At Camberwell he was taught draughtsmanship by A. S. Hartrick, who introduced him to Walter Sickert, a crucial "
    "influence whom he came to know well, and opened his eyes to Post-Impressionist painting; rejected twice, he enlisted in "
    "January 1915; at the end of the war he was transferred to Limerick and was demobilised in January 1919, an "
    "ex-serviceman’s grant letting him resume his studies at Westminster School of Art; from 1928 to 1932 his friendships "
    "grew with Harman Grisewood, Jim Ede and Tom Burns, and he received help from the patroness Helen Sutherland. In "
    "Parenthesis, perhaps the major modernist treatment of a soldier’s actual experience of the First World War, tells of "
    "John Ball, an everyman soldier, and ‘the many men so beautiful’ who served beside him, with allusions to Hopkins, "
    "Lewis Carroll, Coleridge, Shakespeare, Malory and Y Gododdin; Dai Greatcoat ‘articulates his English with an alien "
    "care’, addressing the reader: ‘You ought to ask: Why, / what is this, / what’s the meaning of this.’; Jones saw the poem "
    "as an urgent message and sent a copy to Neville Chamberlain. In the Second World War he chose to stay in London, "
    "working as painter and writer, and by the war’s end was one of the leading figures of British art. In The Anathemata a "
    "central section, ‘Redriff’, features Eb Bradshaw, his maternal grandfather, a Rotherhithe ship-builder and mast-maker. "
    "Pennar Davies wrote ‘Wales is integral to David Jones’s thought’; Jones saw the campaign for Welsh cultural and political "
    "autonomy as part of ‘the Matter of Britain’, a living tradition of religious and artistic life in the old cultures of "
    "these islands. His papers are in the National Library of Wales.",
    "Yn Camberwell dysgwyd lluniadu iddo gan A. S. Hartrick, a’i cyflwynodd i Walter Sickert, dylanwad allweddol y daeth i’w "
    "adnabod yn dda, ac agor ei lygaid i beintio Ôl-Argraffiadol; wedi ei wrthod ddwywaith, ymunodd â’r fyddin yn Ionawr "
    "1915; ar ddiwedd y rhyfel symudwyd ef i Limerick a’i ryddhau yn Ionawr 1919, a grant i gyn-filwyr yn gadael iddo "
    "ailddechrau astudio yn Ysgol Gelf Westminster; rhwng 1928 a 1932 tyfodd ei gyfeillgarwch â Harman Grisewood, Jim Ede a "
    "Tom Burns, a chafodd gymorth y noddwraig Helen Sutherland. Mae In Parenthesis, efallai’r driniaeth fodernaidd bwysicaf "
    "o brofiad gwirioneddol milwr yn y Rhyfel Byd Cyntaf, yn adrodd am John Ball, milwr cyffredin, a’r gwŷr hardd lawer a "
    "wasanaethodd wrth ei ochr, gan gyfeirio at Hopkins, Lewis Carroll, Coleridge, Shakespeare, Malory a’r Gododdin; mae Dai "
    "Greatcoat, sy’n ynganu ei Saesneg â gofal estron, yn annerch y darllenydd i ofyn beth yw hyn a beth yw ei ystyr; gwelai "
    "Jones y gerdd yn neges frys ac anfonodd gopi at Neville Chamberlain. Yn yr Ail Ryfel Byd dewisodd aros yn Llundain, gan "
    "weithio’n beintiwr ac awdur, ac erbyn diwedd y rhyfel roedd yn un o ffigurau blaenllaw celf Prydain. Yn The Anathemata "
    "mae adran ganolog, ‘Redriff’, yn rhoi llais i Eb Bradshaw, ei daid ar ochr ei fam, adeiladwr llongau a gwneuthurwr "
    "hwylbrennau yn Rotherhithe. Ysgrifennodd Pennar Davies fod Cymru’n rhan annatod o feddwl David Jones; gwelai Jones yr "
    "ymgyrch dros ymreolaeth ddiwylliannol a gwleidyddol Cymru yn rhan o ‘the Matter of Britain’, traddodiad byw o fywyd "
    "crefyddol a chelfyddydol yn hen ddiwylliannau’r ynysoedd hyn. Cedwir ei bapurau yn Llyfrgell Genedlaethol Cymru."),
   "https://biography.wales/article/s10-JONE-MIC-1895")
_c("f28a-dwb-prys", _DS, "PRYS, EDMWND (1544 – 1623), archdeacon of Merioneth, and poet", _DWB,
   ("He was by no means the first to produce metrical psalms: Sternhold and Hopkins had already done so in England, and "
    "others in Wales; his achievement was a metre better adapted for setting to music, and his book included a number of "
    "tunes, the first Welsh book in which music was printed; the work was republished on very many occasions.",
    "Nid ef o bell ffordd oedd y cyntaf i lunio salmau mydryddol: roedd Sternhold a Hopkins eisoes wedi gwneud hynny yn "
    "Lloegr, ac eraill yng Nghymru; ei gamp oedd mesur mwy addas i’w osod ar gân, ac roedd ei lyfr yn cynnwys nifer o "
    "donau, y llyfr Cymraeg cyntaf i argraffu cerddoriaeth ynddo; ailgyhoeddwyd y gwaith droeon lawer."),
   "https://biography.wales/article/s-PRYS-EDM-1544")
_c("f28a-sky-sco19", ("Sky Sports, 2019", "Sky Sports, 2019"), "Scotland 11-18 Wales: Warren Gatland’s side win 13th straight game",
   ("Sky Sports, 9 March 2019", "Sky Sports, 9 Mawrth 2019"),
   ("At Murrayfield on Saturday 9 March 2019 Josh Adams and Jonathan Davies scored first-half tries for Wales, who led "
    "15–6 at half-time; Darcy Graham’s try in the 51st minute made it 15–11; Wales won 18–11, their 13th straight win; "
    "Hadleigh Parkes was man of the match.",
    "Yn Murrayfield ddydd Sadwrn 9 Mawrth 2019 sgoriodd Josh Adams a Jonathan Davies geisiau i Gymru yn yr hanner cyntaf, a "
    "Chymru 15–6 ar y blaen ar yr hanner; gwnaeth cais Darcy Graham yn y 51fed munud hi’n 15–11; enillodd Cymru 18–11, eu "
    "13eg buddugoliaeth yn olynol; Hadleigh Parkes oedd seren y gêm."),
   "https://www.skysports.com/rugby-union/news/12333/11659777/scotland-11-18-wales-warren-gatlands-side-win-13th-straight-game")
_c("f28a-sky-rwc19", ("Sky Sports, 2019", "Sky Sports, 2019"),
   "Wales 16-19 South Africa: Handre Pollard kicks Springboks into Rugby World Cup final place",
   ("Sky Sports, 27 October 2019", "Sky Sports, 27 Hydref 2019"),
   ("Rugby World Cup semi-final, Sunday 27 October 2019, International Stadium Yokohama: Dan Biggar kicked three penalties "
    "for Wales; Handré Pollard kicked four penalties and converted Damian de Allende’s try (57 minutes); Wales kicked for a "
    "scrum rather than a penalty, Tomos Williams got the ball wide and Josh Adams scored in the corner (65 minutes), Leigh "
    "Halfpenny’s conversion making it 16–16; it equalled Shane Williams’s record of six tries at a single World Cup for "
    "Wales; George North was lost to a hamstring problem in the first half; Pollard’s penalty in the 76th minute won it "
    "19–16; it was Warren Gatland’s penultimate game in charge, and South Africa went on to meet England in the final.",
    "Rownd gynderfynol Cwpan Rygbi’r Byd, dydd Sul 27 Hydref 2019, Stadiwm Rhyngwladol Yokohama: ciciodd Dan Biggar dair "
    "cic gosb i Gymru; ciciodd Handré Pollard bedair cic gosb a throsi cais Damian de Allende (57 munud); dewisodd Cymru "
    "sgrym yn lle cic gosb, aeth y bêl allan yn llydan gan Tomos Williams a sgoriodd Josh Adams yn y gornel (65 munud), a "
    "throsiad Leigh Halfpenny’n ei gwneud hi’n 16–16; cyfartalodd record Shane Williams o chwe chais mewn un Cwpan y Byd i "
    "Gymru; collwyd George North i anaf llinyn y gar yn yr hanner cyntaf; enillodd cic gosb Pollard yn y 76ain munud y gêm "
    "19–16; hon oedd gêm olaf ond un Warren Gatland wrth y llyw, ac aeth De Affrica ymlaen i wynebu Lloegr yn y rownd derfynol."),
   "https://www.skysports.com/rugby-union/wales-vs-south-africa/95436")
_c("f28a-senedd-hist", ("Senedd Cymru", "Senedd Cymru"), "History of devolution",
   ("Senedd Cymru, Welsh Parliament", "Senedd Cymru"),
   ("Cymru Fydd was founded in 1886 to promote Welsh home rule; in the 1950s the Parliament for Wales campaign, led by Lady "
    "Megan Lloyd George, presented a petition of 250,000 signatures for a Welsh parliament; after the 1964 election the "
    "Secretary of State for Wales was created and the Welsh Office established in 1965; in 1973 the Kilbrandon Commission "
    "recommended elected bodies for Wales and Scotland, but the referendum on St David’s Day 1979 rejected devolution by "
    "nearly 4 to 1; in the 1980s the Welsh Office’s powers grew and many functions went to quangos, prompting demands for "
    "accountability; the Welsh Language Act 1993 gave Welsh equal legal status with English; the Government of Wales Act "
    "1998 embedded equality, sustainable development, partnership working and parity between Welsh and English, and gave "
    "powers of secondary legislation in areas including agriculture, fisheries, education, housing and highways; in 2002 "
    "the Assembly resolved to separate executive and legislature; the Richard Commission’s recommendations were largely "
    "enacted in the Government of Wales Act 2006; the Senedd building was opened by the Queen on St David’s Day 2006; in "
    "2011 a third referendum granted full law-making powers in devolved areas.",
    "Sefydlwyd Cymru Fydd yn 1886 i hybu ymreolaeth i Gymru; yn y 1950au cyflwynodd ymgyrch Senedd i Gymru, dan arweiniad "
    "y Fonesig Megan Lloyd George, ddeiseb o 250,000 o lofnodion dros senedd i Gymru; wedi etholiad 1964 crëwyd swydd "
    "Ysgrifennydd Gwladol Cymru a sefydlwyd y Swyddfa Gymreig yn 1965; yn 1973 argymhellodd Comisiwn Kilbrandon gyrff "
    "etholedig i Gymru a’r Alban, ond gwrthododd refferendwm Dydd Gŵyl Dewi 1979 ddatganoli o bron 4 i 1; yn y 1980au "
    "tyfodd pwerau’r Swyddfa Gymreig ac aeth llawer o swyddogaethau i gwangos, gan ysgogi galw am atebolrwydd; rhoddodd "
    "Deddf yr Iaith Gymraeg 1993 statws cyfreithiol cyfartal i’r Gymraeg â’r Saesneg; ymgorfforodd Deddf Llywodraeth Cymru "
    "1998 gydraddoldeb, datblygu cynaliadwy, gweithio mewn partneriaeth a chydraddoldeb rhwng y Gymraeg a’r Saesneg, a rhoi "
    "pwerau is-ddeddfu mewn meysydd yn cynnwys amaeth, pysgodfeydd, addysg, tai a phriffyrdd; yn 2002 penderfynodd y "
    "Cynulliad wahanu’r weithrediaeth a’r ddeddfwrfa; deddfwyd argymhellion Comisiwn Richard i raddau helaeth yn Neddf "
    "Llywodraeth Cymru 2006; agorwyd adeilad y Senedd gan y Frenhines ar Ddydd Gŵyl Dewi 2006; yn 2011 rhoddodd trydydd "
    "refferendwm bwerau deddfu llawn mewn meysydd datganoledig."),
   "https://senedd.wales/how-we-work/history-of-devolution")
_c("f28a-senedd-1999", ("Senedd blog, 2016", "Blog y Senedd, 2016"),
   "Do you remember the summer of ’99? A look back from those who have worked at the National Assembly for Wales from the start",
   ("Senedd Cymru blog, 17 October 2016", "Blog Senedd Cymru, 17 Hydref 2016"),
   ("In May 1999, following the 1997 referendum and the Government of Wales Act 1998, the National Assembly for Wales held "
    "its first plenary meeting in what was then known as Crickhowell House in Cardiff Bay; at the official opening of the "
    "Fifth Assembly in 2016 nine Members who had served since 1999 were photographed together, among them David Melding, "
    "Carwyn Jones, Ann Jones, Dafydd Elis-Thomas, Jane Hutt, Kirsty Williams, Elin Jones, Lynne Neagle and John Griffiths.",
    "Ym Mai 1999, wedi refferendwm 1997 a Deddf Llywodraeth Cymru 1998, cynhaliodd Cynulliad Cenedlaethol Cymru ei gyfarfod "
    "llawn cyntaf yn yr adeilad a elwid bryd hynny yn Crickhowell House ym Mae Caerdydd; yn agoriad swyddogol y Pumed "
    "Cynulliad yn 2016 tynnwyd llun naw Aelod a fu’n gwasanaethu er 1999 gyda’i gilydd, yn eu plith David Melding, Carwyn "
    "Jones, Ann Jones, Dafydd Elis-Thomas, Jane Hutt, Kirsty Williams, Elin Jones, Lynne Neagle a John Griffiths."),
   "https://senedd.wales/senedd-now/senedd-blog/do-you-remember-the-summer-of-99-a-look-back-from-those-who-have-worked-at-the-national-assembly-for-wales-from-the-start/")

# ================================================================ pages
ADD["event:Roman gold at Dolaucothi"] = dict(
    en=[
        "## The Roads to the Gold",
        "The mines did not stand alone in the hills, for Roman roads tied them to the forts of the west. J. E. Lloyd followed one road up the Tywi from Carmarthen, past Llandeilo, where a milestone of the Emperor Tacitus (AD 275–276) has been found, to the hillock near Llandovery now crowned by the church of Llanfair-ar-y-bryn, where there is some evidence of a fort.[[cite:f28a-lloyd-roads]]",
        "There the road was joined by a branch from Llanio, which can be clearly traced as far as the ancient mines of Gogofau on the Cothi. From that point the road struck eastward across the watershed, and near the old Black Cock Inn a milestone bearing the name of the Emperor Postumus (AD 258–268) has been found; then it followed the valley of the Usk to the fort of Y Gaer, near Brecon.[[cite:f28a-lloyd-roads]]",
        "Llanio guarded the crossing of the Teifi on Sarn Helen, the road that ran south into Ceredigion. Four inscriptions dug from its ruins show that it was a military site, and one of them names the second cohort of Astures, auxiliary soldiers from Spain, so that men from the far side of the Roman world kept watch on the road to the gold.[[cite:f28a-lloyd-roads]]",
        "## The Stone of Paulinus",
        "When Rome had gone, the Cothi valley kept its memory in stone. A gravestone found at Maes Llanwrthwl, and kept in Lloyd’s day at the house of Dolau Cothi, is the most elaborate of three early inscriptions that bear the name Paulinus. Lloyd rendered its Latin: ‘Keeper of the faith and constant lover of his country, Paulinus lies here: he was a most devoted follower of the right.’[[cite:f28a-lloyd-paulinus]]",
        "When it was first described, the stone was serving as a footbridge at Pant y Polion, still the name of a field on Bron Deilo farm, opposite Maes Llanwrthwl. Lloyd thought its warm words of praise might record the virtues of the Paulinus of Welsh tradition, but the name was common at the time, and he would not count that as certain.[[cite:f28a-lloyd-paulinus]]",
        "## The Five Saints of Pumsaint",
        "The village beside the mines takes its name from five saints. The calendar of the saints of Dyfed, whose oldest known copy is in a sixteenth-century manuscript, says that the festival of the Five Saints, y Pumsaint, falls on All Saints’ Day. They were five brothers born at one birth, the sons of Cynyr Farfwyn of the parish of Cynwyl Gaeo, and their names were Gwyn, Gwyno, Gwynoro, Celynin and Ceitho.[[cite:f28a-lbs-pumsaint]]",
        "Ceitho had a festival of his own on 5 August, and the church of Llangeitho in Ceredigion is his. The church of Llanpumsaint in Carmarthenshire is dedicated to all five, and there was once a chapel called Pumpsaint in the parish of Cynwyl Gaeo.[[cite:f28a-lbs-pumsaint]]",
        "At the foot of the hill below the Ogofau, the old Roman gold mines, stands Carreg Pumpsaint, a block of sandstone shaped like a column, three and a half feet high, with large oval hollows in its sides. Tradition writes that the five saints laid their heads against it for shelter in a great storm, that they sleep in the caverns of the Ogofau, and that they will wake when King Arthur returns.[[cite:f28a-lbs-pumsaint]] So the gold of Rome, the faith of the saints and the hope of Arthur all meet on one hillside above the Cothi.",
    ],
    cy=[
        "## Y ffyrdd at yr aur",
        "Nid oedd y gweithfeydd ar eu pen eu hunain yn y bryniau, oherwydd roedd ffyrdd Rhufeinig yn eu clymu wrth gaerau’r gorllewin. Dilynodd J. E. Lloyd un ffordd i fyny dyffryn Tywi o Gaerfyrddin, heibio i Landeilo, lle cafwyd carreg filltir yr Ymerawdwr Tacitus (275–276 OC), hyd at y twmpath ger Llanymddyfri lle saif eglwys Llanfair-ar-y-bryn heddiw, ac mae peth tystiolaeth fod caer yno.[[cite:f28a-lloyd-roads]]",
        "Yno ymunai cangen o Lanio â’r ffordd, a gellir ei holrhain yn glir hyd at hen weithfeydd y Gogofau ar afon Cothi. O’r fan honno trôi’r ffordd tua’r dwyrain dros y blaenau, a ger hen dafarn y Black Cock cafwyd carreg filltir ag enw’r Ymerawdwr Postumus (258–268 OC) arni; yna dilynai ddyffryn Wysg at gaer Y Gaer, ger Aberhonddu.[[cite:f28a-lloyd-roads]]",
        "Gwarchodai Llanio y groesfan dros afon Teifi ar Sarn Helen, y ffordd a redai tua’r de i Geredigion. Mae pedwar arysgrif a gloddiwyd o’i hadfeilion yn dangos mai safle milwrol ydoedd, ac mae un ohonynt yn enwi ail fintai’r Astures, milwyr cynorthwyol o Sbaen, fel bod gwŷr o ben draw’r byd Rhufeinig yn gwylio’r ffordd at yr aur.[[cite:f28a-lloyd-roads]]",
        "## Carreg Paulinus",
        "Wedi i Rufain fynd, cadwodd dyffryn Cothi ei gof mewn carreg. Carreg fedd a gafwyd ym Maes Llanwrthwl, ac a gedwid yn nyddiau Lloyd ym mhlasty Dolau Cothi, yw’r mwyaf cywrain o dri arysgrif cynnar ag enw Paulinus arnynt. Yn ôl cyfieithiad Lloyd o’r Lladin, mae’n dweud mai yma y gorwedd Paulinus, ceidwad y ffydd a charwr cyson ei wlad, a fu’n ddilynwr ffyddlon iawn i’r iawn.[[cite:f28a-lloyd-paulinus]]",
        "Pan ddisgrifiwyd hi gyntaf, roedd y garreg yn bompren ym Mhant y Polion, sy’n dal yn enw ar gae ar fferm Bron Deilo gyferbyn â Maes Llanwrthwl. Credai Lloyd y gallai ei geiriau cynnes o fawl gofnodi rhinweddau Paulinus y traddodiad Cymreig, ond roedd yr enw’n gyffredin yr adeg honno, ac ni fynnai ei gyfrif yn sicr.[[cite:f28a-lloyd-paulinus]]",
        "## Pum sant Pumsaint",
        "Mae’r pentref ger y gweithfeydd yn cael ei enw gan bum sant. Dywed calendr saint Dyfed, y mae’r copi hynaf hysbys ohono mewn llawysgrif o’r unfed ganrif ar bymtheg, fod gŵyl y Pumsaint ar Ŵyl yr Holl Saint. Pum brawd oeddent, a aned ar yr un enedigaeth, meibion Cynyr Farfwyn o blwyf Cynwyl Gaeo, a’u henwau oedd Gwyn, Gwyno, Gwynoro, Celynin a Cheitho.[[cite:f28a-lbs-pumsaint]]",
        "Roedd gan Geitho ŵyl ei hun ar 5 Awst, ac ef biau eglwys Llangeitho yng Ngheredigion. Cysegrwyd eglwys Llanpumsaint yn Sir Gaerfyrddin i’r pump, a bu unwaith gapel o’r enw Pumpsaint ym mhlwyf Cynwyl Gaeo.[[cite:f28a-lbs-pumsaint]]",
        "Wrth droed y bryn islaw’r Ogofau, yr hen weithfeydd aur Rhufeinig, saif Carreg Pumpsaint, maen tywodfaen ar ffurf colofn, tair troedfedd a hanner o uchder, a phantiau hirgrwn mawr yn ei hochrau. Yn ôl y traddodiad, gosododd y pum sant eu pennau yn ei herbyn i gysgodi rhag storm fawr; maent yn cysgu yn ogofeydd yr Ogofau, a byddant yn deffro pan ddaw’r Brenin Arthur yn ôl.[[cite:f28a-lbs-pumsaint]] Felly mae aur Rhufain, ffydd y saint a gobaith Arthur yn cwrdd ar yr un llethr uwchben afon Cothi.",
    ],
)

ADD["event:Offa’s Dyke"] = dict(
    en=[
        "## The King Who Drew the Line",
        "Walkers on the path today follow a line laid down by one of the mightiest kings of his age. Offa, king of Mercia from AD 757 to AD 796, was formidable in Kent, Wessex and East Anglia, and Charles the Great, emperor of the Franks, dealt with him as an equal.[[cite:f28a-lloyd-offa]]",
        "His kingdom lay open to the Cymry from the Severn to the Dee, and it is in his reign that the struggle between the two peoples comes back into the light of history. A battle of Hereford between the Cymry and the English is recorded under the year AD 760, and the annals also note a devastation of Rheinwg, in Dyfed, by Offa.[[cite:f28a-lloyd-offa]]",
        "## Wat’s Dyke",
        "Offa’s was not the only great bank on the border. A few miles to the east runs Wat’s Dyke, parallel to Offa’s Dyke as far as the borders of Montgomeryshire.[[cite:f28a-lloyd-offa]] From the fourteenth century until the days of Thomas Pennant it was thought that Offa’s Dyke ended in the north at Basingwerk, near Holywell, but the earthworks there, though known locally as Clawdd Offa, were shown in the first edition of Pennant’s Tour, in 1773, to be part of Wat’s Dyke.[[cite:f28a-lloyd-offa]]",
        "Offa’s own dyke probably touched the sea not far from Prestatyn, though its course through most of Flintshire is quite uncertain. In the middle of its line there is a break of about five miles between Llandysilio and Buttington, and there, Lloyd thought, the Severn itself was treated as the boundary.[[cite:f28a-lloyd-offa]]",
        "## Rhuddlan and the Pillar of Eliseg",
        "The dyke fixed the border, but it did not end the fighting. In AD 796, the year Offa died, a battle was fought at Rhuddlan, where, Lloyd judged, the English were trying to hold their new frontier in Tegeingl.[[cite:f28a-lloyd-offa]] Under Offa’s successor Cenwulf the English harried Rhufoniog and Eryri itself in AD 816 and reached Dyfed in AD 818, and Cenwulf died in AD 821 at Basingwerk, perhaps on a new campaign against the Cymry.[[cite:f28a-lloyd-offa]]",
        "In AD 822 the fortress of Degannwy, once the stronghold of Maelgwn Gwynedd, was destroyed and Powys was overrun. Yet soon afterwards the leadership of Britain passed from Mercia to Wessex, and the Cymry were able, in Lloyd’s words, to breathe more freely.[[cite:f28a-lloyd-offa]]",
        "Powys remembered its own defenders. In the middle of the eighth century Elise, king of Powys, waged successful war against the English, so far as old readings of his worn inscription show, and his great-grandson Cyngen set up the stone cross known as the Pillar of Eliseg in his memory. Cyngen ended his long reign on pilgrimage to Rome, where he died in or about AD 854, the last king of Powys of the line of Cadell.[[cite:f28a-lloyd-eliseg]] The dyke is Mercia’s line in the earth; the pillar is the memory of Powys in stone, and both still stand on the border they once disputed.",
    ],
    cy=[
        "## Y brenin a dynnodd y llinell",
        "Mae cerddwyr y llwybr heddiw yn dilyn llinell a osodwyd gan un o frenhinoedd cryfaf ei oes. Roedd Offa, brenin Mersia o 757 OC hyd 796 OC, yn rym yng Nghaint, Wessex ac East Anglia, a deliai Siarlymaen, ymerawdwr y Ffranciaid, ag ef fel cydradd.[[cite:f28a-lloyd-offa]]",
        "Roedd ei deyrnas yn agored i’r Cymry o Hafren hyd Ddyfrdwy, ac yn ei deyrnasiad ef y daw’r frwydr rhwng y ddwy bobl yn ôl i olau hanes. Cofnodir brwydr Henffordd rhwng y Cymry a’r Saeson dan y flwyddyn 760 OC, ac mae’r annalau hefyd yn nodi i Offa ddifrodi Rheinwg, yn Nyfed.[[cite:f28a-lloyd-offa]]",
        "## Clawdd Wat",
        "Nid clawdd Offa oedd yr unig glawdd mawr ar y ffin. Ychydig filltiroedd i’r dwyrain rhed Clawdd Wat, yn gyfochrog â Chlawdd Offa hyd ffiniau Sir Drefaldwyn.[[cite:f28a-lloyd-offa]] O’r bedwaredd ganrif ar ddeg hyd ddyddiau Thomas Pennant credid bod Clawdd Offa yn gorffen yn y gogledd yn Ninas Basing, ger Treffynnon, ond dangoswyd yn argraffiad cyntaf Tour Pennant, yn 1773, mai rhan o Glawdd Wat oedd y gwrthgloddiau yno, er mai Clawdd Offa oedd eu henw lleol.[[cite:f28a-lloyd-offa]]",
        "Mae’n debyg i glawdd Offa ei hun gyrraedd y môr heb fod ymhell o Brestatyn, er bod ei gwrs drwy’r rhan fwyaf o Sir y Fflint yn ansicr iawn. Ar ganol ei linell mae bwlch o tua phum milltir rhwng Llandysilio a Thal-y-bont (Buttington), ac yno, tybiai Lloyd, Hafren ei hun oedd y ffin.[[cite:f28a-lloyd-offa]]",
        "## Rhuddlan a Cholofn Eliseg",
        "Gosododd y clawdd y ffin, ond ni roes ben ar yr ymladd. Yn 796 OC, y flwyddyn y bu farw Offa, ymladdwyd brwydr yn Rhuddlan, lle roedd y Saeson, ym marn Lloyd, yn ceisio dal eu ffin newydd yn Nhegeingl.[[cite:f28a-lloyd-offa]] Dan Cenwulf, olynydd Offa, anrheithiodd y Saeson Rufoniog ac Eryri ei hun yn 816 OC a chyrraedd Dyfed yn 818 OC, a bu farw Cenwulf yn 821 OC yn Ninas Basing, efallai ar ymgyrch newydd yn erbyn y Cymry.[[cite:f28a-lloyd-offa]]",
        "Yn 822 OC dinistriwyd caer Degannwy, hen gadarnle Maelgwn Gwynedd, a goresgynnwyd Powys. Ond yn fuan wedyn aeth arweiniad Prydain o Fersia i Wessex, a gallodd y Cymry, yng ngeiriau Lloyd, anadlu’n rhwyddach.[[cite:f28a-lloyd-offa]]",
        "Cofiodd Powys ei hamddiffynwyr ei hun. Yng nghanol yr wythfed ganrif bu Elise, brenin Powys, yn rhyfela’n llwyddiannus yn erbyn y Saeson, hyd y gellir barnu o hen ddarlleniadau o’r arysgrif dreuliedig, a chododd ei or-ŵyr Cyngen y groes garreg a elwir yn Golofn Eliseg er cof amdano. Gorffennodd Cyngen ei deyrnasiad hir ar bererindod i Rufain, lle bu farw yn 854 OC neu tua hynny, brenin olaf Powys o linach Cadell.[[cite:f28a-lloyd-eliseg]] Llinell Mersia yn y pridd yw’r clawdd; cof Powys mewn carreg yw’r golofn, ac mae’r ddau’n sefyll o hyd ar y ffin y buont yn ymryson drosti.",
    ],
)

ADD["event:Another Grand Slam"] = dict(
    en=[
        "## The Hard Road at Murrayfield",
        "Before that last day in Cardiff, Alun Wyn Jones and his side had first to come through a hard afternoon in Edinburgh, on Saturday 9 March. Josh Adams and Jonathan Davies scored tries in the first half, and Wales led 15–6 at half-time.[[cite:f28a-sky-sco19]]",
        "Scotland came back after the break, and Darcy Graham’s try in the 51st minute cut the lead to 15–11. Wales held on to win 18–11, their thirteenth win in a row, and Hadleigh Parkes was named man of the match.[[cite:f28a-sky-sco19]] It was an attritional match, Gareth Anscombe kicked the last points with the final kick of the game, and Warren Gatland praised the defence organised by Shaun Edwards.[[cite:g18-guardian-sco19]]",
        "## The Captain’s Year",
        "For the captain, 2019 was a year to remember. Swansea, his home city, gave Alun Wyn Jones its freedom after the Grand Slam, and at the World Cup in Japan, in the match against Australia, he became Wales’s most-capped player, passing the 129 caps of Gethin Jenkins.[[cite:g67-osp-awj]]",
        "He had learned his rugby at Bishop Gore School, Llandovery College and Bonymaen, first played for the Ospreys in September 2005, and captained them a record 115 times. In 2013 he had led the British and Irish Lions to a 41–16 win in the deciding Test in Sydney, their first series win for sixteen years.[[cite:g67-osp-awj]]",
        "## The World Cup in Japan",
        "The Grand Slam side went on that autumn to the semi-final of the World Cup. On Sunday 27 October 2019, at the International Stadium in Yokohama, they met South Africa. Dan Biggar kicked three penalties for Wales, but Handré Pollard kicked four, and Damian de Allende’s try in the 57th minute put the Springboks ahead.[[cite:f28a-sky-rwc19]]",
        "Wales answered with spirit. Offered a kick at goal, they chose a scrum instead, and from it Tomos Williams sent the ball wide for Josh Adams to score in the corner in the 65th minute. Leigh Halfpenny’s conversion made it 16–16, and the try was Adams’s sixth of the tournament, equalling Shane Williams’s Welsh record for a single World Cup.[[cite:f28a-sky-rwc19]]",
        "Wales had lost George North to a hamstring injury in the first half, and with four minutes left Pollard kicked the winning penalty, so that South Africa won 19–16 and went on to meet England in the final. It was Warren Gatland’s second-to-last match in charge.[[cite:f28a-sky-rwc19]] The World Cup slipped away by three points, but nothing could take from Wales the spring of 2019, when Gatland’s side won every match of the Six Nations.",
    ],
    cy=[
        "## Y ffordd galed yn Murrayfield",
        "Cyn y diwrnod olaf hwnnw yng Nghaerdydd, roedd rhaid i Alun Wyn Jones a’i dîm ddod drwy brynhawn caled yng Nghaeredin, ddydd Sadwrn 9 Mawrth. Sgoriodd Josh Adams a Jonathan Davies geisiau yn yr hanner cyntaf, ac roedd Cymru 15–6 ar y blaen ar yr egwyl.[[cite:f28a-sky-sco19]]",
        "Daeth Yr Alban yn ôl wedi’r egwyl, a thorrodd cais Darcy Graham yn y 51fed munud y bwlch i 15–11. Daliodd Cymru eu gafael i ennill 18–11, eu trydedd fuddugoliaeth ar ddeg yn olynol, ac enwyd Hadleigh Parkes yn seren y gêm.[[cite:f28a-sky-sco19]] Gêm galed oedd hi, ciciodd Gareth Anscombe y pwyntiau olaf â chic olaf y gêm, a chanmolodd Warren Gatland yr amddiffyn a drefnwyd gan Shaun Edwards.[[cite:g18-guardian-sco19]]",
        "## Blwyddyn y capten",
        "I’r capten, roedd 2019 yn flwyddyn i’w chofio. Rhoddodd Abertawe, ei ddinas ei hun, ei rhyddid i Alun Wyn Jones wedi’r Gamp Lawn, ac yng Nghwpan y Byd yn Japan, yn y gêm yn erbyn Awstralia, daeth yn chwaraewr â’r mwyaf o gapiau dros Gymru, gan basio 129 cap Gethin Jenkins.[[cite:g67-osp-awj]]",
        "Roedd wedi dysgu ei rygbi yn Ysgol yr Esgob Gore, Coleg Llanymddyfri a Bonymaen, chwaraeodd gyntaf i’r Gweilch ym Medi 2005, a bu’n gapten arnynt record o 115 o weithiau. Yn 2013 roedd wedi arwain Llewod Prydain ac Iwerddon i fuddugoliaeth o 41–16 yn y gêm brawf derfynol yn Sydney, eu buddugoliaeth gyntaf mewn cyfres ers un mlynedd ar bymtheg.[[cite:g67-osp-awj]]",
        "## Cwpan y Byd yn Japan",
        "Aeth tîm y Gamp Lawn ymlaen yr hydref hwnnw i rownd gynderfynol Cwpan y Byd. Ddydd Sul 27 Hydref 2019, yn y Stadiwm Rhyngwladol yn Yokohama, roeddent yn wynebu De Affrica. Ciciodd Dan Biggar dair cic gosb i Gymru, ond ciciodd Handré Pollard bedair, a rhoddodd cais Damian de Allende yn y 57fed munud y Springboks ar y blaen.[[cite:f28a-sky-rwc19]]",
        "Atebodd Cymru’n ddewr. Wedi cael cyfle i gicio at y pyst, dewisasant sgrym yn lle hynny, ac ohoni anfonodd Tomos Williams y bêl yn llydan i Josh Adams sgorio yn y gornel yn y 65ain munud. Gwnaeth trosiad Leigh Halfpenny hi’n 16–16, a hwn oedd chweched cais Adams yn y twrnamaint, gan gyfartalu record Gymreig Shane Williams am un Cwpan y Byd.[[cite:f28a-sky-rwc19]]",
        "Roedd Cymru wedi colli George North i anaf llinyn y gar yn yr hanner cyntaf, a chyda phedwar munud yn weddill ciciodd Pollard y gic gosb fuddugol, fel yr enillodd De Affrica 19–16 a mynd ymlaen i wynebu Lloegr yn y rownd derfynol. Hon oedd gêm olaf ond un Warren Gatland wrth y llyw.[[cite:f28a-sky-rwc19]] Llithrodd Cwpan y Byd o’u gafael o dri phwynt, ond ni allai dim ddwyn oddi ar Gymru wanwyn 2019, pan enillodd tîm Gatland bob gêm yn y Chwe Gwlad.",
    ],
)

ADD["person:blodeuwedd"] = dict(
    en=[
        "## The Riddle of Lleu’s Death",
        "Saunders Lewis took his play from the Fourth Branch itself, and at its heart lies a riddle. In Lady Charlotte Guest’s translation, Lleu tells Blodeuwedd that he cannot easily be slain: the spear that strikes him must be a year in the making, and nothing may be done towards it except during the sacrifice on Sundays; and he cannot be slain within a house nor outside it, nor on horseback nor on foot.[[cite:f28a-guest-lleu]]",
        "Only one way would serve. A bath must be made for him by the side of a river, with a roof over the cauldron thatched well and tightly, and a buck brought to stand beside it. If he stood with one foot on the buck’s back and the other on the edge of the cauldron, whoever struck him then could bring about his death.[[cite:f28a-guest-lleu]]",
        "## Bryn Cyfergyr on the Cynfal",
        "Gronw worked at the spear for a twelvemonth, and on the day it was ready Blodeuwedd asked Lleu to show her how he could stand at once on the cauldron and the buck. She had all the goats of the cantref gathered on the far side of the river Cynfal, opposite the hill now called Bryn Cyfergyr, where Gronw lay in wait.[[cite:f28a-guest-lleu]]",
        "Lleu went into the bath, and when one of the beasts was brought he stood just as he had said. Then Gronw rose up on the hill, rested on one knee and threw the spear, and it struck Lleu in the side. Lleu flew up in the form of an eagle with a fearful scream, and after that he was seen no more in that place.[[cite:f28a-guest-lleu]]",
        "## Llech Gronw",
        "The Fourth Branch closes the story on the same river. Gronw withdrew to Penllyn and sent messengers to offer Lleu land, or domain, or gold, or silver, for the wrong done to him, but Lleu would take nothing less than to stand where Gronw had stood and throw a spear at him in turn.[[cite:f28a-guest-lleu]]",
        "When none of Gronw’s men would take the blow in his place, they were called from then on the third disloyal tribe. On the bank of the Cynfal Gronw asked leave to set a slab of stone between himself and the blow, and Lleu granted it, but the spear went through the slab and through Gronw too.[[cite:f13a-guest-math]]",
        "‘There is still the slab on the bank of the river Cynvael, in Ardudwy, having the hole through it,’ the translation says, ‘and therefore is it even now called Llech Gronw.’ Lleu took his lands again, governed them well, and afterwards became lord over Gwynedd.[[cite:f13a-guest-math]] So Blodeuwedd’s story is written into the land of Ardudwy itself: the court of Mur Castell, the hill of Bryn Cyfergyr, the Lake of the Maidens, and the holed stone on the Cynfal.",
    ],
    cy=[
        "## Pos marwolaeth Lleu",
        "Cymerodd Saunders Lewis ei ddrama o’r Bedwaredd Gainc ei hun, ac wrth ei chalon y mae pos. Yng nghyfieithiad yr Arglwyddes Charlotte Guest, mae Lleu yn dweud wrth Flodeuwedd nad hawdd ei ladd: rhaid i’r waywffon a’i trawai fod flwyddyn yn cael ei gwneud, heb wneud dim ati ond yn ystod yr aberth ar y Suliau; ac ni ellir ei ladd mewn tŷ nac allan ohono, nac ar farch nac ar droed.[[cite:f28a-guest-lleu]]",
        "Dim ond un ffordd a wnâi’r tro. Rhaid gwneud baddon iddo ar lan afon, a tho dros y pair wedi’i doi’n dda ac yn dynn, a dwyn bwch i sefyll wrth ei ymyl. Pe safai ag un droed ar gefn y bwch a’r llall ar ymyl y pair, gallai pwy bynnag a’i trawai bryd hynny achosi ei farw.[[cite:f28a-guest-lleu]]",
        "## Bryn Cyfergyr ar y Gynfal",
        "Bu Gronw’n gweithio ar y waywffon am flwyddyn gron, ac ar y dydd yr oedd yn barod gofynnodd Blodeuwedd i Leu ddangos iddi sut y gallai sefyll ar y pair a’r bwch ar unwaith. Peraodd hi gasglu holl eifr y cantref ar ochr draw afon Cynfal, gyferbyn â’r bryn a elwir yn awr Bryn Cyfergyr, lle’r oedd Gronw’n llechu.[[cite:f28a-guest-lleu]]",
        "Aeth Lleu i’r baddon, a phan ddygwyd un o’r anifeiliaid safodd yn union fel y dywedasai. Yna cododd Gronw ar y bryn, gorffwys ar un ben-glin a thaflu’r waywffon, a thrawodd hi Leu yn ei ystlys. Ehedodd Lleu i fyny ar ffurf eryr gan roi sgrech ofnadwy, ac ni welwyd ef yn y fan honno mwyach.[[cite:f28a-guest-lleu]]",
        "## Llech Gronw",
        "Mae’r Bedwaredd Gainc yn cloi’r hanes ar yr un afon. Ciliodd Gronw i Benllyn ac anfon cenhadon i gynnig tir, neu ddaear, neu aur, neu arian i Leu am y cam a wnaed ag ef, ond ni fynnai Lleu ddim llai na sefyll lle safodd Gronw a thaflu gwaywffon ato yntau yn ei dro.[[cite:f28a-guest-lleu]]",
        "Pan wrthododd holl wŷr Gronw dderbyn yr ergyd yn ei le, fe’u galwyd o hynny ymlaen y drydedd osgordd anffyddlon. Ar lan y Gynfal gofynnodd Gronw am gael gosod llech o garreg rhyngddo a’r ergyd, a chaniataodd Lleu hynny, ond aeth y waywffon drwy’r llech a thrwy Ronw hefyd.[[cite:f13a-guest-math]]",
        "Mae’r llech ar lan afon Cynfal yn Ardudwy o hyd, medd y Gainc, a thwll drwyddi, ac am hynny y’i gelwir hyd heddiw yn Llech Gronw. Cymerodd Lleu ei diroedd yn ôl, eu llywodraethu’n dda, a dod wedyn yn arglwydd ar Wynedd.[[cite:f13a-guest-math]] Felly mae hanes Blodeuwedd wedi’i ysgrifennu ar dir Ardudwy ei hun: llys Mur Castell, bryn Bryn Cyfergyr, Llyn y Morwynion, a’r maen â’r twll ynddo ar lan y Gynfal.",
    ],
)

ADD["event:A fortress at Usk"] = dict(
    en=[
        "## Why Rome Held Back",
        "Behind the flowers of the town today lies a hard choice made by Roman governors. When Ostorius Scapula died, the Second Legion had suffered a grave reverse, and his successor, Aulus Didius Gallus, decided to give up the attempt to conquer the Silures. For the five years of his rule, from AD 52 to 57, the bounds of the province hardly moved.[[cite:f28a-lloyd-didius]]",
        "Tacitus says only that Didius held what his predecessors had won and pushed a very few forts further forward. After the total failure of Ostorius, Lloyd judged, this was not an unreasonable policy. With Quintus Veranius, governor in AD 58, Rome attacked the Silures again, but he died before the end of his first year, and his successor Suetonius Paulinus for a while left the Silures to themselves and turned north.[[cite:f28a-lloyd-didius]]",
        "## Burrium on the Roman Roads",
        "The Romans called the place Burrium. The name is found in the Antonine Itinerary, the old Roman road-book, and a town that Ptolemy gives to the Silures is reasonably, though not certainly, taken to be the same place.[[cite:f28a-lloyd-burrium]] Roads ran out from Isca, the fortress at Caerleon, in at least three directions: east to Venta, the town of Caerwent, north to Burrium, and west to the forts of Glamorgan.[[cite:f28a-lloyd-burrium]]",
        "Beyond Usk the road went on to Gobannium, the station on the Gafenni at Abergavenny. Writing in 1911, long before the excavations of the 1960s, Lloyd knew of a fort near the county gaol, where Roman tiles and pottery had been found, with broken inscriptions of what he called the ever-busy Second Legion.[[cite:f28a-lloyd-burrium]]",
        "## A Castle Fought Over",
        "The Roman fortress gave way in time to a Norman castle, and the castle of Usk was fought over again and again. In the rising that followed the death of Henry I, Morgan ab Owain of the lower Usk valley seized the castle of Usk and made himself lord of Caerleon.[[cite:f28a-lloyd-uskcastle]]",
        "In 1174 the castle was held by Hywel ab Iorwerth of Caerleon, until soon afterwards it was betrayed into the hands of the men of Earl Richard. In 1233 King Henry III himself laid siege to it on 6 September, when he was at odds with Richard Marshal, earl of Pembroke, and he failed to take it; his failure, Lloyd wrote, put him for a time into a wiser frame of mind, and a brief peace followed.[[cite:f28a-lloyd-uskcastle]]",
        "From legion to Welsh lord and Marcher earl, the place by the river has guarded the way into the hills of Gwent for nearly two thousand years, and the little town still keeps the line of the fortress beneath its streets.",
    ],
    cy=[
        "## Pam yr arhosodd Rhufain",
        "Y tu ôl i flodau’r dref heddiw mae dewis caled a wnaed gan lywodraethwyr Rhufeinig. Pan fu farw Ostorius Scapula, roedd yr Ail Leng wedi cael colled drom, a phenderfynodd ei olynydd, Aulus Didius Gallus, roi’r gorau i’r ymgais i orchfygu’r Silwriaid. Am bum mlynedd ei lywodraeth, o 52 hyd 57 OC, prin y symudodd ffiniau’r dalaith.[[cite:f28a-lloyd-didius]]",
        "Dim ond dweud a wna Tacitus i Didius ddal yr hyn a enillasai ei ragflaenwyr a gwthio ychydig iawn o gaerau ymhellach. Wedi methiant llwyr Ostorius, barnai Lloyd, nid oedd hwn yn bolisi afresymol. Gyda Quintus Veranius, llywodraethwr yn 58 OC, ymosododd Rhufain eto ar y Silwriaid, ond bu farw cyn diwedd ei flwyddyn gyntaf, a gadawodd ei olynydd Suetonius Paulinus y Silwriaid am dro a throi tua’r gogledd.[[cite:f28a-lloyd-didius]]",
        "## Burrium ar y ffyrdd Rhufeinig",
        "Burrium oedd enw’r Rhufeiniaid ar y lle. Mae’r enw yn Itinerariwm Antoninus, hen lyfr ffyrdd Rhufain, a chymerir yn rhesymol, er nad yn sicr, mai’r un lle yw tref a rydd Ptolemi i’r Silwriaid.[[cite:f28a-lloyd-burrium]] Arweiniai ffyrdd allan o Isca, y gaer yng Nghaerllion, i dri chyfeiriad o leiaf: i’r dwyrain i Venta, tref Caer-went, i’r gogledd i Burrium, ac i’r gorllewin i gaerau Morgannwg.[[cite:f28a-lloyd-burrium]]",
        "Y tu hwnt i Frynbuga âi’r ffordd ymlaen i Gobannium, yr orsaf ar afon Gafenni yn y Fenni. Wrth ysgrifennu yn 1911, ymhell cyn cloddio’r 1960au, gwyddai Lloyd am gaer ger carchar y sir, lle cafwyd teils a chrochenwaith Rhufeinig, gyda darnau o arysgrifau’r hyn a alwai’n Ail Leng brysur.[[cite:f28a-lloyd-burrium]]",
        "## Castell yr ymladdwyd drosto",
        "Ymhen amser daeth castell Normanaidd yn lle’r gaer Rufeinig, ac ymladdwyd dros gastell Brynbuga dro ar ôl tro. Yn y gwrthryfel a ddilynodd farw Harri I, cipiodd Morgan ab Owain o ddyffryn Wysg isaf gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion.[[cite:f28a-lloyd-uskcastle]]",
        "Yn 1174 daliai Hywel ab Iorwerth o Gaerllion y castell, nes iddo gael ei fradychu’n fuan wedyn i ddwylo gwŷr Iarll Richard. Yn 1233 gosododd y Brenin Harri III ei hun warchae arno ar 6 Medi, pan oedd yn groes i Richard Marshal, iarll Penfro, a methodd ei gipio; rhoddodd y methiant hwnnw ef, meddai Lloyd, am dro mewn meddwl doethach, a dilynodd heddwch byr.[[cite:f28a-lloyd-uskcastle]]",
        "O’r lleng i’r arglwydd Cymreig a’r iarll o’r Mers, mae’r lle ger yr afon wedi gwarchod y ffordd i fryniau Gwent ers bron i ddwy fil o flynyddoedd, ac mae’r dref fach yn dal i gadw llinell y gaer dan ei strydoedd.",
    ],
)

ADD["person:custennin-gorneu"] = dict(
    en=[
        "## The Line of Cynfor",
        "The pedigrees that made Custennin a forefather of saints also carry his line backwards. In one text of Bonedd y Saint his own ancestry is given for the first time, making Erbin the son of Custennin Gorneu, son of Cynfar, son of Tudwal.[[cite:f28a-wcd-custennin]] The much older pedigree of Erbin in the Jesus College manuscript makes Erbin the son of Cynfor son of Tudwal, where, P. C. Bartrum judged, the name Custennin has simply been left out by accident.[[cite:f28a-wcd-custennin]]",
        "That is the same pedigree as that of Custennin Fendigaid, Custennin the Blessed, the grandfather of Arthur in the genealogies, and so, Bartrum shows, the two were quietly taken to be one man. In the romance of Geraint and Enid, Erbin son of Custennin is Arthur’s uncle, and Geraint son of Erbin is Arthur’s first cousin.[[cite:f28a-wcd-custennin]]",
        "His byname shows that he was a man of Cornwall, and his descendants, Arthur among them, are people of Devon and Cornwall; a late pedigree even makes King March of Cornwall the son of Meirchion son of Custennin.[[cite:f28a-wcd-custennin]]",
        "## Custennin the Blessed",
        "Welsh tradition remembered Custennin the Blessed as a deliverer. In Brut y Brenhinedd, the Welsh version of Geoffrey of Monmouth, the Britons, left without the Roman armies, sent to Armorica for help, and Custennin came over with two thousand men, won the victory over their enemies and was made king; his sons were Constans, Emrys Wledig and Uthr Bendragon.[[cite:f28a-wcd-custennin]]",
        "The old Welsh list of the Twenty-four Mightiest Kings adds that he founded Caer Wimbyr, Caer Went and Caer Wrangon, that is Warwick, Chepstow and Worcester, and that he was called Custennin Waredwr, ‘the deliverer’, and Custennin Fendigaid, ‘the blessed’. Bartrum saw no good reason to doubt the pedigree, though he thought it more likely that Custennin or his near forebears came from Arfon than from Armorica.[[cite:f28a-wcd-custennin]]",
        "## Custennin Goronog",
        "Later writers sometimes gave him another byname, Goronog, ‘the crowned’, but Bartrum traced it as a corruption of Gorneu that crept in through a series of copies of Bonedd y Saint.[[cite:f28a-wcd-custennin]] Henry Rowlands, in his Mona Antiqua Restaurata, took this Cystennyn Goronawg to be Geoffrey’s Constantine son of Cadwr, the duke of Cornwall who succeeded King Arthur, and called Geraint son of Erbin the grandson of that Constantine.[[cite:f28a-wcd-custennin]]",
        "So, by one road or another, the king who laid down his crown at Mynyw has been joined to Arthur’s family in every age of Welsh learning, from the pedigrees of the saints to the antiquaries of the eighteenth century.",
    ],
    cy=[
        "## Llinach Cynfor",
        "Mae’r achau a wnaeth Gustennin yn un o hynafiaid y saint hefyd yn olrhain ei linach yn ôl. Mewn un testun o Fonedd y Saint rhoddir ei ach ei hun am y tro cyntaf, gan wneud Erbin yn fab Custennin Gorneu fab Cynfar fab Tudwal.[[cite:f28a-wcd-custennin]] Mae ach Erbin sy’n llawer hŷn, yn llawysgrif Coleg Iesu, yn gwneud Erbin yn fab Cynfor fab Tudwal, lle, ym marn P. C. Bartrum, y gadawyd yr enw Custennin allan yn ddamweiniol.[[cite:f28a-wcd-custennin]]",
        "Dyna’r un ach ag un Custennin Fendigaid, taid Arthur yn yr achau, ac felly, fel y dengys Bartrum, cymerwyd y ddau yn ddistaw yn un gŵr. Yn rhamant Geraint ac Enid, mae Erbin fab Custennin yn ewythr i Arthur, a Geraint fab Erbin yn gefnder iddo.[[cite:f28a-wcd-custennin]]",
        "Dengys ei gyfenw mai gŵr o Gernyw ydoedd, a phobl Dyfnaint a Chernyw yw ei ddisgynyddion, Arthur yn eu plith; mae ach ddiweddar hyd yn oed yn gwneud y Brenin March o Gernyw yn fab Meirchion fab Custennin.[[cite:f28a-wcd-custennin]]",
        "## Custennin Fendigaid",
        "Cofiai’r traddodiad Cymreig Gustennin Fendigaid fel gwaredwr. Ym Mrut y Brenhinedd, y fersiwn Gymraeg o Sieffre o Fynwy, anfonodd y Brythoniaid, wedi colli byddinoedd Rhufain, i Lydaw am gymorth, a daeth Custennin drosodd gyda dwy fil o wŷr, ennill y fuddugoliaeth ar eu gelynion a’i wneud yn frenin; ei feibion oedd Constans, Emrys Wledig ac Uthr Bendragon.[[cite:f28a-wcd-custennin]]",
        "Ychwanega’r hen restr Gymraeg o’r Pedwar Brenin ar Hugain Cryfaf iddo sefydlu Caer Wimbyr, Caer Went a Chaer Wrangon, sef Warwick, Cas-gwent a Chaerwrangon, a’i alw’n Gustennin Waredwr a Chustennin Fendigaid. Ni welai Bartrum reswm da dros amau’r ach, er y tybiai ei bod yn fwy tebygol i Gustennin neu ei hynafiaid agos ddod o Arfon nag o Lydaw.[[cite:f28a-wcd-custennin]]",
        "## Custennin Goronog",
        "Rhoddai awduron diweddarach gyfenw arall iddo weithiau, Goronog, ‘y coronog’, ond olrheiniodd Bartrum hwnnw fel llygriad o Gorneu a ymlusgodd i mewn drwy gyfres o gopïau o Fonedd y Saint.[[cite:f28a-wcd-custennin]] Credai Henry Rowlands, yn ei Mona Antiqua Restaurata, mai Cystennin Goronog oedd Cystennin fab Cadwr Sieffre, dug Cernyw a olynodd y Brenin Arthur, a galwodd Geraint fab Erbin yn ŵyr i’r Cystennin hwnnw.[[cite:f28a-wcd-custennin]]",
        "Felly, ar hyd un ffordd neu’r llall, mae’r brenin a roes ei goron i lawr ym Mynyw wedi’i gysylltu â theulu Arthur ym mhob oes o ddysg Gymraeg, o achau’r saint hyd hynafiaethwyr y ddeunawfed ganrif.",
    ],
)

ADD["event:The Royal Charter storm"] = dict(
    en=[
        "## Dickens on the Shore",
        "Long before the nugget of 2012, the gold of the wreck had drawn divers to Moelfre. When Charles Dickens came to the bay at the very end of 1859, he found it calm and orderly: a tug-steamer lying off the shore, a lighter nearer in, a boat alongside and a windlass turning, as a diver dropped heavily to the bottom.[[cite:f28a-dickens]] He had travelled two hundred miles to get there, and the slight obstruction in the sea a few yards from his feet was, he wrote, the uppermost fragment of the wreck of the Royal Charter.[[cite:f28a-dickens]]",
        "The divers were lifting that day the gold found the day before, some twenty-five thousand pounds’ worth. Of three hundred and fifty thousand pounds’ worth of gold, about three hundred thousand had by then been recovered. At first sovereigns had drifted in with the sand and lay scattered over the beach like sea-shells, and so great was the force of the sea that one great ingot of gold had been beaten deep into a heavy piece of the ship’s iron work.[[cite:f28a-dickens]]",
        "## Quarrymen and Fishermen",
        "Dickens heard how the wreck was first seen. At about daybreak a man living on the nearest hill-top, blown out of bed by the wind that had begun to strip his roof, climbed a ladder with his neighbour to save his house, and saw some dark troubled object close in with the land. The two went down, found the sea beating over a great broken ship, and climbed back up the stony ways of the village to give the alarm.[[cite:f28a-dickens]]",
        "Over the hill-slopes and down the gullies came the scattered quarrymen and fishermen of that part of Wales, their clergyman among them, leaning hard against the wind, while wool from the ship’s cargo blew ashore with the salt foam. The people were none the richer for the wreck, Dickens was told, for it was the season of the herring shoal.[[cite:f28a-dickens]]",
        "## The Rector of Llanallgo",
        "The man Dickens had come to see was the clergyman, Stephen Roose Hughes of Llanallgo. Forty-four of the drowned had lain in his little church at one time, awaiting burial, and he had worked alone among them for hours, cutting off buttons, hair and marks from linen, anything that might help a family to know their own, while his wife and his two sisters-in-law came among the dead to help the mourners.[[cite:f28a-dickens]]",
        "In the churchyard lay a hundred and forty-five bodies from the wreck. Those not known he buried four to a grave, numbering each in a register with a matching number on coffin and grave; those who were named he buried in graves of their own, and when a body was later known from the register and buried again, he read the funeral service a second time.[[cite:f28a-dickens]]",
        "Dickens left doubting whether their Master’s service had ever been done better than ‘in this bleak spot upon the rugged coast of Wales’.[[cite:f28a-dickens]] So the people of Moelfre and Llanallgo, who pulled the living from the sea, are remembered too for the care they gave to the dead.",
    ],
    cy=[
        "## Dickens ar y lan",
        "Ymhell cyn talp aur 2012, roedd aur y llongddrylliad wedi denu deifwyr i Foelfre. Pan ddaeth Charles Dickens i’r bae ar ddiwedd 1859, cafodd y lle’n dawel a threfnus: tynfad stêm yn gorwedd oddi ar y lan, ysgraff yn nes i mewn, cwch wrth ei hochr a chwimsi’n troi, wrth i ddeifiwr suddo’n drwm i’r gwaelod.[[cite:f28a-dickens]] Roedd wedi teithio dau gan milltir i gyrraedd, a’r rhwystr bach yn y môr ychydig lathenni o’i draed oedd, meddai, darn uchaf llongddrylliad y Royal Charter.[[cite:f28a-dickens]]",
        "Roedd y deifwyr yn codi’r diwrnod hwnnw yr aur a gafwyd y diwrnod cynt, gwerth rhyw bum mil ar hugain o bunnoedd. O werth tri chan mil a hanner can mil o bunnoedd o aur, roedd tua thri chan mil wedi’i adfer erbyn hynny. Ar y dechrau daeth sofrenni i mewn gyda’r tywod a gorwedd ar wasgar dros y traeth fel cregyn, ac mor nerthol oedd y môr nes curo un ingot mawr o aur yn ddwfn i ddarn trwm o haearn y llong.[[cite:f28a-dickens]]",
        "## Chwarelwyr a physgotwyr",
        "Clywodd Dickens sut y gwelwyd y llongddrylliad gyntaf. Tua’r wawr, chwythwyd dyn a oedd yn byw ar y copa agosaf o’i wely gan y gwynt a oedd yn dechrau rhwygo’i do; dringodd ysgol gyda’i gymydog i achub ei dŷ, a gwelodd wrthrych tywyll cythryblus yn agos at y tir. Aeth y ddau i lawr, cael y môr yn curo dros long fawr ddrylliedig, a dringo’n ôl i fyny llwybrau caregog y pentref i roi’r rhybudd.[[cite:f28a-dickens]]",
        "Dros lethrau’r bryniau ac i lawr y ceunentydd daeth chwarelwyr a physgotwyr gwasgaredig y rhan honno o Gymru, a’u clerigwr yn eu plith, gan bwyso’n galed yn erbyn y gwynt, tra chwythai gwlân o lwyth y llong i’r lan gyda’r ewyn hallt. Nid oedd y bobl ddim cyfoethocach o’r llongddrylliad, dywedwyd wrth Dickens, gan ei bod yn dymor yr heigiau penwaig.[[cite:f28a-dickens]]",
        "## Rheithor Llanallgo",
        "Y gŵr y daethai Dickens i’w weld oedd y clerigwr, Stephen Roose Hughes o Lanallgo. Roedd pedwar ar ddeg a deugain o’r boddedigion wedi gorwedd yn ei eglwys fach ar un pryd yn aros eu claddu, a bu ef yn gweithio ar ei ben ei hun yn eu plith am oriau, yn torri botymau, gwallt a nodau oddi ar liain, unrhyw beth a allai helpu teulu i adnabod eu heiddo, tra deuai ei wraig a’i ddwy chwaer-yng-nghyfraith i blith y meirw i helpu’r galarwyr.[[cite:f28a-dickens]]",
        "Yn y fynwent gorweddai cant pedwar deg a phump o gyrff o’r llongddrylliad. Claddodd y rhai anhysbys bedwar i fedd, gan rifo pob un mewn cofrestr â rhif cyfatebol ar yr arch a’r bedd; claddodd y rhai a enwyd mewn beddau eu hunain, a phan adnabuwyd corff wedyn o’r gofrestr a’i ailgladdu, darllenodd y gwasanaeth claddu eilwaith.[[cite:f28a-dickens]]",
        "Gadawodd Dickens gan amau a wnaed gwasanaeth eu Meistr erioed yn well nag yn y llecyn llwm hwn ar arfordir garw Cymru.[[cite:f28a-dickens]] Felly mae pobl Moelfre a Llanallgo, a dynnodd y byw o’r môr, yn cael eu cofio hefyd am y gofal a roesant i’r meirw.",
    ],
)

ADD["person:rhys-prichard"] = dict(
    en=[
        "## Chancellor of the Cathedral",
        "From Llanymddyfri the Old Vicar’s work reached out across the whole diocese. Archbishop Laud required him to take his master’s degree, and when Richard Baylie of St John’s College resigned on 14 September 1626, Rhys became chancellor of St Davids, with the living of Llawhaden joined to the post, and later a canon there.[[cite:f28a-dwb-prichard]]",
        "He died about December 1644 and was buried in the cathedral churchyard at St Davids. His son Samuel had a daughter, Elizabeth, who married Thomas, the son of Roger Mainwaring, bishop of St Davids.[[cite:f28a-dwb-prichard]]",
        "## Stephen Hughes of Meidrim",
        "The verses might have been lost without one devoted man. Stephen Hughes, son of John Hughes, a mercer of Carmarthen, received the living of Meidrim in 1654 and was a man of influence in the days of Cromwell. About 1658 he began the great work of his life, the publishing of Welsh books for the country people, and in 1659 he issued the first part of the Vicar’s work.[[cite:f28a-dwb-shughes]]",
        "At the Restoration he had to leave Meidrim, but he is said to have gone on preaching in Carmarthenshire and keeping schools. He married Catherine, daughter of John Daniel, the second mayor of Swansea, and made his home there. About 1670 he took up the printing of Welsh books again, with the support of Churchmen and Nonconformists alike, and in 1672 he published the four parts of the Vicar’s work in one volume, together with the Psalms and the New Testament.[[cite:f28a-dwb-shughes]]",
        "In London he worked for more than ten years with Thomas Gouge and Charles Edwards. In 1677–8 he made one of his dreams come true, a cheap Bible in Cymraeg, and in 1688, with three others, he gave the Cymry Bunyan’s Pilgrim’s Progress as Taith neu Siwrnai y Pererin; he died at Swansea that same year.[[cite:f28a-dwb-shughes]] It was in his edition of 1681 that the verses first bore the title Canwyll y Cymry, by which they have been known ever since, and Griffith John Williams counted Hughes among the men who began to make the ordinary people of Wales the keepers of their own language.[[cite:f28a-dwb-shughes]]",
        "## Edition After Edition",
        "The Candle kept burning long after both men had gone. An edition was printed at Shrewsbury about 1740, and another at Llandovery in 1770 under the title Y Seren Foreu, the Morning Star.[[cite:f28a-dwb-prichard]]",
        "In 1841 Rice Rees brought out a new edition at Llandovery, Y Seren Foreu, neu Ganwyll y Cymry, with an introduction on the Vicar’s life. Sir John Ballinger wrote the bibliography of the poems in Y Cymmrodor, Gwenallt published Y Ficer Prichard a ‘Canwyll y Cymry’ in 1946, and Nesta Lloyd edited Cerddi’r Ficer in 1994.[[cite:f28a-dwb-prichard]] Each age of Welsh readers has found the Old Vicar’s homely verses again, as the people of his own parish first heard them from his lips.",
    ],
    cy=[
        "## Canghellor yr eglwys gadeiriol",
        "O Lanymddyfri estynnodd gwaith yr Hen Ficer ar draws yr holl esgobaeth. Mynnodd yr Archesgob Laud iddo gymryd ei radd meistr, a phan ymddiswyddodd Richard Baylie o Goleg Sant Ioan ar 14 Medi 1626, daeth Rhys yn ganghellor Tyddewi, a bywoliaeth Llanhuadain ynghlwm wrth y swydd, ac yn ddiweddarach yn ganon yno.[[cite:f28a-dwb-prichard]]",
        "Bu farw tua Rhagfyr 1644 a’i gladdu ym mynwent yr eglwys gadeiriol yn Nhyddewi. Roedd gan ei fab Samuel ferch, Elizabeth, a briododd Thomas, mab Roger Mainwaring, esgob Tyddewi.[[cite:f28a-dwb-prichard]]",
        "## Stephen Hughes o Feidrim",
        "Gallai’r penillion fod wedi mynd ar goll heb un gŵr ymroddgar. Cafodd Stephen Hughes, mab John Hughes, masnachwr o Gaerfyrddin, fywoliaeth Meidrim yn 1654 ac roedd yn ŵr dylanwadol yn nyddiau Cromwell. Tua 1658 dechreuodd waith mawr ei fywyd, cyhoeddi llyfrau Cymraeg i bobl y wlad, ac yn 1659 cyhoeddodd ran gyntaf gwaith y Ficer.[[cite:f28a-dwb-shughes]]",
        "Adeg yr Adferiad bu rhaid iddo adael Meidrim, ond dywedir iddo ddal i bregethu yn Sir Gaerfyrddin a chadw ysgolion. Priododd Catherine, merch John Daniel, ail faer Abertawe, a gwneud ei gartref yno. Tua 1670 ailgydiodd mewn argraffu llyfrau Cymraeg, gyda chefnogaeth Eglwyswyr ac Anghydffurfwyr fel ei gilydd, ac yn 1672 cyhoeddodd bedair rhan gwaith y Ficer mewn un gyfrol, ynghyd â’r Salmau a’r Testament Newydd.[[cite:f28a-dwb-shughes]]",
        "Yn Llundain bu’n cydweithio am dros ddeng mlynedd â Thomas Gouge a Charles Edwards. Yn 1677–8 gwireddodd un o’i freuddwydion, Beibl Cymraeg rhad, ac yn 1688, gyda thri arall, rhoes i’r Cymry Daith y Pererin Bunyan fel Taith neu Siwrnai y Pererin; bu farw yn Abertawe yr un flwyddyn.[[cite:f28a-dwb-shughes]] Yn ei argraffiad ef yn 1681 y cafodd y penillion gyntaf y teitl Canwyll y Cymry, a adwaenir hwy wrtho byth oddi ar hynny, a chyfrifai Griffith John Williams Hughes ymhlith y gwŷr a ddechreuodd wneud gwerin Cymru yn geidwaid eu hiaith eu hunain.[[cite:f28a-dwb-shughes]]",
        "## Argraffiad ar ôl argraffiad",
        "Daliodd y Gannwyll i losgi ymhell wedi i’r ddau ŵr fynd. Argraffwyd argraffiad yn Amwythig tua 1740, ac un arall yn Llanymddyfri yn 1770 dan y teitl Y Seren Foreu.[[cite:f28a-dwb-prichard]]",
        "Yn 1841 cyhoeddodd Rice Rees argraffiad newydd yn Llanymddyfri, Y Seren Foreu, neu Ganwyll y Cymry, gyda rhagymadrodd ar fywyd y Ficer. Ysgrifennodd Syr John Ballinger lyfryddiaeth y cerddi yn Y Cymmrodor, cyhoeddodd Gwenallt Y Ficer Prichard a ‘Canwyll y Cymry’ yn 1946, a golygodd Nesta Lloyd Cerddi’r Ficer yn 1994.[[cite:f28a-dwb-prichard]] Mae pob oes o ddarllenwyr Cymraeg wedi darganfod penillion cartrefol yr Hen Ficer o’r newydd, fel y clywodd pobl ei blwyf ei hun hwy gyntaf o’i enau.",
    ],
)

ADD["battle:guernsey"] = dict(
    en=[
        "## The Road to the Claim",
        "The road that ended at Mortagne had begun long before Guernsey. Owain was born about 1330, probably on his father Thomas’s estate of Tatsfield in Surrey, and in the summer of 1365 he crossed to England to claim his father’s inheritance; once he had secured it, he left again for France in March 1366.[[cite:f28a-dwb-lawgoch]]",
        "When war between England and France broke out again in April 1369, he was stripped of his lands in England and Wales late that year for holding to the king’s enemies. From then on, the Dictionary of Welsh Biography says, his claims were taken up by French interests, and plans were laid to draw English strength away by an invasion of Wales under his leadership; the English were already preparing for such an invasion in December 1369.[[cite:f28a-dwb-lawgoch]]",
        "## La Descente des Aragousais",
        "On Guernsey the landing of 1372 is still remembered by a name of its own. Ferdinand Brock Tupper, the island’s historian, wrote in 1854 that popular tradition called it ‘La Descente des Aragousais’, the landing of the men of Aragon, who seem to have made up a large part of Owain’s force.[[cite:f28a-tupper]]",
        "They are thought to have landed by night opposite the pond of the Grande Mare, and, finding water in front of them, to have waited for daylight. The first fight took place near the Houguette, in the parish of the Catel, and the islanders were beaten with heavy loss and fell back towards Castle Cornet.[[cite:f28a-tupper]]",
        "Another stand was made on high ground that is now part of the upper town and still bears the name La Bataille, probably to win time until the falling tide let the governor and his men reach the castle. A lane between St John and Havilland streets is called Battle Lane, and the Rouge Rue, the red road, on the hill west of St John’s church, is said to take its name from the same fighting.[[cite:f28a-tupper]]",
        "## The Siege of Castle Cornet",
        "Froissart says the castle was strong and well supplied, so that it was not easily won. Tupper thought the siege lasted several weeks, since news between Guernsey, France and England travelled slowly in those days, and he believed that the castle’s artillery in Froissart meant arrows and other missiles rather than cannon.[[cite:f28a-tupper]]",
        "The English chronicler Holinshed told the story too: the French king, he wrote, sent four thousand men to sea under ‘one Yvans, a banished Welsh gentleman’, who beat Sir Edmund Rous, captain of the isle, and besieged him in Castle Cornet until the French king called him back.[[cite:f28a-tupper]] In Wales the name lived on in another way, for the later poets of prophecy sang of a hero called Lawgoch, and in one poem Lawgoch is named outright as Owain son of Thomas son of Rhodri.[[cite:f28a-dwb-lawgoch]]",
    ],
    cy=[
        "## Y ffordd at yr hawl",
        "Roedd y ffordd a ddaeth i ben ym Mortagne wedi dechrau ymhell cyn Guernsey. Ganed Owain tua 1330, mae’n debyg ar ystad ei dad Thomas yn Tatsfield yn Surrey, ac yn haf 1365 croesodd i Loegr i hawlio etifeddiaeth ei dad; wedi ei sicrhau, gadawodd am Ffrainc eto ym Mawrth 1366.[[cite:f28a-dwb-lawgoch]]",
        "Pan dorrodd rhyfel allan eto rhwng Lloegr a Ffrainc yn Ebrill 1369, fe’i hamddifadwyd o’i diroedd yn Lloegr a Chymru yn hwyr y flwyddyn honno am lynu wrth elynion y brenin. O hynny ymlaen, medd y Bywgraffiadur, cymerwyd ei hawliau i fyny gan fuddiannau Ffrengig, a gwnaed cynlluniau i dynnu nerth Lloegr ymaith drwy oresgyn Cymru dan ei arweiniad; roedd y Saeson eisoes yn paratoi ar gyfer y fath oresgyniad ym mis Rhagfyr 1369.[[cite:f28a-dwb-lawgoch]]",
        "## La Descente des Aragousais",
        "Yn Guernsey cofir glaniad 1372 o hyd wrth enw ei hun. Ysgrifennodd Ferdinand Brock Tupper, hanesydd yr ynys, yn 1854 fod traddodiad poblogaidd yn ei alw’n ‘La Descente des Aragousais’, glaniad gwŷr Aragón, a oedd, mae’n debyg, yn rhan fawr o lu Owain.[[cite:f28a-tupper]]",
        "Tybir iddynt lanio liw nos gyferbyn â llyn y Grande Mare, ac, wedi cael dŵr o’u blaen, aros am olau dydd. Bu’r ymladd cyntaf ger yr Houguette, ym mhlwyf y Catel, a threchwyd yr ynyswyr â cholled drom ac enciliasant tua Castle Cornet.[[cite:f28a-tupper]]",
        "Safwyd eto ar dir uchel sydd bellach yn rhan o’r dref uchaf ac sy’n dal i ddwyn yr enw La Bataille, i ennill amser mae’n debyg nes i’r trai adael i’r llywodraethwr a’i wŷr gyrraedd y castell. Gelwir lôn rhwng strydoedd St John a Havilland yn Battle Lane, a dywedir bod y Rouge Rue, y ffordd goch, ar y bryn i’r gorllewin o eglwys St John, yn cael ei henw o’r un ymladd.[[cite:f28a-tupper]]",
        "## Gwarchae Castle Cornet",
        "Dywed Froissart fod y castell yn gryf ac wedi’i ddarparu’n dda, fel nad hawdd ei ennill. Tybiai Tupper i’r gwarchae bara rai wythnosau, gan mai’n araf y teithiai newyddion rhwng Guernsey, Ffrainc a Lloegr yr adeg honno, a chredai mai saethau ac arfau taflu eraill, nid canonau, oedd magnelau’r castell yng ngeiriau Froissart.[[cite:f28a-tupper]]",
        "Adroddodd y croniclwr Saesneg Holinshed yr hanes hefyd: anfonodd brenin Ffrainc, meddai, bedair mil o wŷr i’r môr dan un Yvans, bonheddwr alltud o Gymro, a drechodd Syr Edmund Rous, capten yr ynys, a gwarchae arno yn Castle Cornet nes i frenin Ffrainc ei alw’n ôl.[[cite:f28a-tupper]] Yng Nghymru bu’r enw fyw mewn ffordd arall, oherwydd canai beirdd darogan diweddarach am arwr o’r enw Lawgoch, ac mewn un gerdd enwir Lawgoch yn blaen fel Owain ap Thomas ap Rhodri.[[cite:f28a-dwb-lawgoch]]",
    ],
)

ADD["event:The first map of Wales"] = dict(
    en=[
        "## Ancient Names on a New Map",
        "Llwyd’s fame among the scholars of his day rested on history as much as on mapping, and his maps were made to show both. In the letter that went with the manuscript to Ortelius he explained that his map of Wales gave the ‘Auncient names of rivers, townes, people, and places’ as well as the modern English names, and that his map of England and Wales included the old names found in Ptolemy, Pliny, the Antonine Itinerary and other writers.[[cite:f28a-dwb-llwyd-arc]]",
        "They were meant, the geologist and map historian F. J. North judged, to be historical documents as much as geographical ones, and, finished only a few months before Llwyd’s death, they were the first separate printed maps of the lands they showed.[[cite:f28a-dwb-llwyd-arc]] North himself wrote a study of how they were made, Humphrey Lhuyd’s Maps of England and Wales, published by the National Museum of Wales in 1937.[[cite:f28a-dwb-llwyd-arc]]",
        "## The Breviary of Britain",
        "With the two maps Llwyd sent Ortelius one written work, the Commentarioli Britannicae descriptionis fragmentum, a short historical and geographical description of Britain. Through the influence of Ortelius it was printed at Cologne in 1572, and the next year Thomas Twyne published it in English as The Breviary of Britayne.[[cite:f28a-dwb-llwyd]]",
        "His Cronica Walliae, finished in 1559, put the chronicle in Llanstephan MS 61 into English, with additions of his own. It survives in five later manuscript copies, and as the base of David Powel’s Historie of Cambria of 1584 it shaped the history of Wales until the twentieth century; Llwyd’s own text was not published until 2002.[[cite:f28a-dwb-llwyd]]",
        "## Praised in His Own Day",
        "Llwyd was honoured by the learned men of Wales while he lived. In a poem of praise written in 1563–4, Gruffudd Hiraethog praised his mastery of the liberal arts, above all astronomy and mathematics, and it is that poem which tells of his part in the Bill for the Bible in Cymraeg.[[cite:f28a-dwb-llwyd]]",
        "William Salesbury, the translator of the New Testament of 1567, dedicated the second edition of his collection of Welsh proverbs to him, and in a letter of 1566 called him the most famous antiquary in all their country.[[cite:f28a-dwb-llwyd]] His memorial in St Marcella’s church at Denbigh calls him ‘A famus worthy wight’, and his map, sent unfinished from his last illness, went on being printed until 1741, so that for generations the Wales of Humphrey Llwyd was the Wales that Europe saw.[[cite:f28a-dwb-llwyd]]",
    ],
    cy=[
        "## Hen enwau ar fap newydd",
        "Roedd bri Llwyd ymhlith ysgolheigion ei ddydd yn gorffwys ar hanes cymaint ag ar fapio, a gwnaed ei fapiau i ddangos y ddau. Yn y llythyr a aeth gyda’r llawysgrif at Ortelius esboniodd fod ei fap o Gymru’n rhoi hen enwau afonydd, trefi, pobloedd a lleoedd yn ogystal â’r enwau Saesneg diweddar, a bod ei fap o Gymru a Lloegr yn cynnwys yr hen enwau a geir yn Ptolemi, Plinius, Itinerariwm Antoninus ac awduron eraill.[[cite:f28a-dwb-llwyd-arc]]",
        "Fe’u bwriadwyd, barnai’r daearegwr a hanesydd mapiau F. J. North, yn ddogfennau hanesyddol cymaint â daearyddol, ac wedi eu gorffen ychydig fisoedd yn unig cyn marw Llwyd, hwy oedd y mapiau printiedig ar wahân cyntaf o’r gwledydd a ddangosent.[[cite:f28a-dwb-llwyd-arc]] Ysgrifennodd North ei hun astudiaeth o’r modd y’u gwnaed, Humphrey Lhuyd’s Maps of England and Wales, a gyhoeddwyd gan Amgueddfa Genedlaethol Cymru yn 1937.[[cite:f28a-dwb-llwyd-arc]]",
        "## Breviary of Britayne",
        "Gyda’r ddau fap anfonodd Llwyd un gwaith ysgrifenedig at Ortelius, y Commentarioli Britannicae descriptionis fragmentum, disgrifiad hanesyddol a daearyddol byr o Brydain. Drwy ddylanwad Ortelius fe’i hargraffwyd yn Cwlen yn 1572, a’r flwyddyn wedyn cyhoeddodd Thomas Twyne ef yn Saesneg fel The Breviary of Britayne.[[cite:f28a-dwb-llwyd]]",
        "Trodd ei Cronica Walliae, a orffennwyd yn 1559, y cronicl yn llawysgrif Llansteffan 61 i’r Saesneg, gydag ychwanegiadau ei hun. Mae wedi goroesi mewn pum copi llawysgrif diweddarach, ac fel sail Historie of Cambria David Powel yn 1584 bu’n llunio hanes Cymru hyd yr ugeinfed ganrif; ni chyhoeddwyd testun Llwyd ei hun tan 2002.[[cite:f28a-dwb-llwyd]]",
        "## Clod yn ei ddydd ei hun",
        "Cafodd Llwyd ei anrhydeddu gan wŷr dysgedig Cymru tra bu fyw. Mewn cerdd fawl a ganwyd yn 1563–4, canmolodd Gruffudd Hiraethog ei feistrolaeth ar y celfyddydau breiniol, yn anad dim seryddiaeth a mathemateg, a’r gerdd honno sy’n sôn am ei ran yn y Mesur dros y Beibl Cymraeg.[[cite:f28a-dwb-llwyd]]",
        "Cyflwynodd William Salesbury, cyfieithydd Testament Newydd 1567, ail argraffiad ei gasgliad o ddiarhebion Cymraeg iddo, ac mewn llythyr yn 1566 galwodd ef yr hynafiaethydd enwocaf yn eu holl wlad.[[cite:f28a-dwb-llwyd]] Mae ei gofeb yn eglwys Sant Marchell yn Ninbych yn ei alw’n ‘A famus worthy wight’, ac aeth ei fap, a anfonwyd heb ei orffen o’i salwch olaf, rhagddo i gael ei argraffu hyd 1741, fel mai Cymru Humphrey Llwyd oedd y Gymru a welai Ewrop am genedlaethau.[[cite:f28a-dwb-llwyd]]",
    ],
)

ADD["event:Yes to devolution"] = dict(
    en=[
        "## A Long Road to the Vote",
        "The narrow Yes of that night was the end of a road more than a century long. Cymru Fydd, Young Wales, was founded in 1886 to work for Welsh home rule, and in the 1950s the Parliament for Wales campaign, led by Lady Megan Lloyd George, presented a petition bearing nearly a quarter of a million signatures (240,652) to the House of Commons, calling for a Welsh parliament.[[cite:f28a-senedd-hist,au14e-hansard-petition]] After the general election of 1964 the post of Secretary of State for Wales was created, and the Welsh Office was set up in 1965.[[cite:f28a-senedd-hist]]",
        "In 1973 the Kilbrandon Commission recommended elected bodies for Wales and Scotland, but on St David’s Day 1979 the people of Wales turned devolution down by nearly four to one. In the 1980s, as the powers of the Welsh Office grew and many public tasks were handed to unelected bodies called quangos, the call for a Welsh democratic body rose again, and the Welsh Language Act 1993 gave Cymraeg equal legal status with English.[[cite:f28a-senedd-hist]]",
        "## The First Assembly",
        "The Government of Wales Act 1998 set up the new Assembly. It wrote in the values of equality, sustainable development, partnership and the parity of Cymraeg and English, and gave the Assembly powers to make secondary laws in fields such as agriculture, fisheries, education, housing and highways.[[cite:f28a-senedd-hist]]",
        "In May 1999 the National Assembly for Wales held its first plenary meeting in what was then called Crickhowell House, in Cardiff Bay. Seventeen years later, at the opening of the Fifth Assembly in 2016, nine Members who had served since that first year were photographed together, among them Carwyn Jones, Elin Jones, Dafydd Elis-Thomas, Jane Hutt and Kirsty Williams.[[cite:f28a-senedd-1999]]",
        "## From Assembly to Senedd",
        "The Assembly grew quickly. In 2002 it resolved to separate the government from the body that scrutinised it; the Richard Commission recommended law-making powers and more Members, and the Government of Wales Act 2006 put most of that into law.[[cite:f28a-senedd-hist]] On St David’s Day 2006 the Queen opened the Senedd building, and in 2011 a third referendum gave full law-making powers in the devolved fields.[[cite:f28a-senedd-hist]]",
        "On 6 May 2020 the Assembly became Senedd Cymru, the Welsh Parliament, its sixty Members became Members of the Senedd, and sixteen- and seventeen-year-olds were given the vote.[[cite:g18-senedd-names]] All of it grew from the 6,721 votes counted through the night of 18 September 1997.",
    ],
    cy=[
        "## Ffordd hir at y bleidlais",
        "Roedd Ie cul y noson honno yn ddiwedd ffordd dros ganrif o hyd. Sefydlwyd Cymru Fydd yn 1886 i weithio dros ymreolaeth i Gymru, ac yn y 1950au cyflwynodd ymgyrch Senedd i Gymru, dan arweiniad y Fonesig Megan Lloyd George, ddeiseb â bron i chwarter miliwn o lofnodion (240,652) i Dŷ’r Cyffredin, yn galw am senedd i Gymru.[[cite:f28a-senedd-hist,au14e-hansard-petition]] Wedi etholiad cyffredinol 1964 crëwyd swydd Ysgrifennydd Gwladol Cymru, a sefydlwyd y Swyddfa Gymreig yn 1965.[[cite:f28a-senedd-hist]]",
        "Yn 1973 argymhellodd Comisiwn Kilbrandon gyrff etholedig i Gymru a’r Alban, ond ar Ddydd Gŵyl Dewi 1979 gwrthododd pobl Cymru ddatganoli o bron bedwar i un. Yn y 1980au, wrth i bwerau’r Swyddfa Gymreig dyfu ac wrth i lawer o orchwylion cyhoeddus gael eu rhoi i gyrff anetholedig a elwid yn gwangos, cododd y galw am gorff democrataidd i Gymru eto, a rhoddodd Deddf yr Iaith Gymraeg 1993 statws cyfreithiol cyfartal i’r Gymraeg â’r Saesneg.[[cite:f28a-senedd-hist]]",
        "## Y Cynulliad cyntaf",
        "Sefydlodd Deddf Llywodraeth Cymru 1998 y Cynulliad newydd. Ysgrifennodd i mewn werthoedd cydraddoldeb, datblygu cynaliadwy, partneriaeth a chydraddoldeb y Gymraeg a’r Saesneg, a rhoi i’r Cynulliad bwerau i wneud is-ddeddfau mewn meysydd megis amaeth, pysgodfeydd, addysg, tai a phriffyrdd.[[cite:f28a-senedd-hist]]",
        "Ym Mai 1999 cynhaliodd Cynulliad Cenedlaethol Cymru ei gyfarfod llawn cyntaf yn yr adeilad a elwid bryd hynny yn Crickhowell House, ym Mae Caerdydd. Ddwy flynedd ar bymtheg yn ddiweddarach, yn agoriad y Pumed Cynulliad yn 2016, tynnwyd llun naw Aelod a fu’n gwasanaethu er y flwyddyn gyntaf honno gyda’i gilydd, yn eu plith Carwyn Jones, Elin Jones, Dafydd Elis-Thomas, Jane Hutt a Kirsty Williams.[[cite:f28a-senedd-1999]]",
        "## O Gynulliad i Senedd",
        "Tyfodd y Cynulliad yn gyflym. Yn 2002 penderfynodd wahanu’r llywodraeth oddi wrth y corff a oedd yn craffu arni; argymhellodd Comisiwn Richard bwerau deddfu a rhagor o Aelodau, a rhoddodd Deddf Llywodraeth Cymru 2006 y rhan fwyaf o hynny mewn cyfraith.[[cite:f28a-senedd-hist]] Ar Ddydd Gŵyl Dewi 2006 agorodd y Frenhines adeilad y Senedd, ac yn 2011 rhoddodd trydydd refferendwm bwerau deddfu llawn yn y meysydd datganoledig.[[cite:f28a-senedd-hist]]",
        "Ar 6 Mai 2020 daeth y Cynulliad yn Senedd Cymru, daeth ei drigain Aelod yn Aelodau o’r Senedd, a rhoddwyd y bleidlais i bobl un ar bymtheg a dwy ar bymtheg oed.[[cite:g18-senedd-names]] Tyfodd y cyfan o’r 6,721 o bleidleisiau a gyfrifwyd drwy noson 18 Medi 1997.",
    ],
)

ADD["event:The Vikings driven from Môn"] = dict(
    en=[
        "## Rhodri and the Black Gentiles",
        "Ingimund was neither the first nor the last of the men from the sea to try Môn. Half a century before, in AD 853 or AD 854, the island had been ravaged by the Dubhgaill, the ‘black’ Danes newly come into Irish waters, and in AD 856 Rhodri Mawr avenged it by killing their leader, Horm.[[cite:f28a-lloyd-norse]]",
        "Rhodri was still fighting the ‘black gentiles’ at the end of his life. The battle remembered as gwaith dyw Sul, Sunday’s fight, was fought in Anglesey in AD 877, and the Irish chronicles record that in that year Rhodri, king of the Cymry, sought safety in Ireland; the next year he was back.[[cite:f28a-lloyd-norse]]",
        "## The Sea-Kings Return",
        "In the later tenth century the raids came again, and now they fell above all on the great churches. Holyhead was plundered in AD 961, Tywyn in AD 963, Penmon in AD 971 and Clynnog in AD 978, and much of the plunder was taken in captives to be sold, for the Danes, Lloyd wrote, were traders as well as pirates.[[cite:f28a-lloyd-norse]]",
        "The sons of Abloec, of the house of Dublin, ravaged Holyhead and Llŷn in AD 961, but the Danish house of Limerick, which had become master of the Hebrides and the Isle of Man, struck harder. Magnus son of Harold came down on Penmon in AD 971, and his brother Godfrey, who followed him about AD 977, ravaged Anglesey in AD 972 and led his ships to Wales again and again in search of booty.[[cite:f28a-lloyd-norse]]",
        "## The Year AD 987",
        "In AD 987 Godfrey son of Harold and his Danish host broke into Anglesey for the third time and won a victory over the Cymry. A thousand of the men of Môn were left dead on the field and two thousand were carried off as captives, a disaster so great that its fame reached the annals of Ireland.[[cite:f28a-lloyd-norse]]",
        "Lloyd judged that the Cymry of the age of Maredudd ab Owain had no more persistent or pitiless foe than Godfrey Haroldson. He also tells how, when Dublin was cleared of its heathen in AD 902, many of them went under Ingimund to Môn, where they met a firm resistance.[[cite:f28a-lloyd-norse]] Set beside those years, the stand of AD 902, when the men of Môn rose against Ingimund and drove him and his followers from the island, shines all the brighter as a day when Môn kept its own.",
    ],
    cy=[
        "## Rhodri a’r paganiaid duon",
        "Nid Ingimund oedd y cyntaf na’r olaf o wŷr y môr i ymosod ar Fôn. Hanner canrif cynt, yn 853 OC neu 854 OC, anrheithiwyd yr ynys gan y Dubhgaill, y Daniaid ‘duon’ a oedd newydd ddod i foroedd Iwerddon, ac yn 856 OC dialodd Rhodri Mawr drwy ladd eu harweinydd, Horm.[[cite:f28a-lloyd-norse]]",
        "Roedd Rhodri’n dal i ymladd y ‘paganiaid duon’ ar ddiwedd ei oes. Ymladdwyd y frwydr a gofir fel gwaith dyw Sul ym Môn yn 877 OC, a chofnoda croniclau Iwerddon i Rodri, brenin y Cymry, geisio diogelwch yn Iwerddon y flwyddyn honno; y flwyddyn wedyn roedd yn ôl.[[cite:f28a-lloyd-norse]]",
        "## Brenhinoedd y môr yn dychwelyd",
        "Yn niwedd y ddegfed ganrif daeth y cyrchoedd eto, a’r tro hwn disgynnent yn anad dim ar yr eglwysi mawr. Ysbeiliwyd Caergybi yn 961 OC, Tywyn yn 963 OC, Penmon yn 971 OC a Chlynnog yn 978 OC, a chaethion i’w gwerthu oedd llawer o’r ysbail, oherwydd roedd y Daniaid, meddai Lloyd, yn fasnachwyr yn ogystal â môr-ladron.[[cite:f28a-lloyd-norse]]",
        "Anrheithiodd meibion Abloec, o dŷ Dulyn, Gaergybi a Llŷn yn 961 OC, ond trawodd tŷ Danaidd Limerick, a oedd wedi dod yn feistr ar Ynysoedd Heledd ac Ynys Manaw, yn galetach. Disgynnodd Magnus fab Harald ar Benmon yn 971 OC, ac anrheithiodd ei frawd Godfrey, a’i dilynodd tua 977 OC, Fôn yn 972 OC ac arwain ei longau i Gymru dro ar ôl tro i chwilio am ysbail.[[cite:f28a-lloyd-norse]]",
        "## Y flwyddyn 987 OC",
        "Yn 987 OC torrodd Godfrey fab Harald a’i lu Danaidd i mewn i Fôn am y drydedd waith ac ennill buddugoliaeth ar y Cymry. Gadawyd mil o wŷr Môn yn farw ar y maes a dygwyd dwy fil yn gaethion, trychineb mor fawr nes i’r sôn amdano gyrraedd annalau Iwerddon.[[cite:f28a-lloyd-norse]]",
        "Barnai Lloyd nad oedd gan Gymry oes Maredudd ab Owain elyn mwy dyfal na didostur na Godfrey fab Harald. Mae’n adrodd hefyd sut, pan gliriwyd Dulyn o’i phaganiaid yn 902 OC, yr aeth llawer ohonynt dan Ingimund i Fôn, lle cawsant eu gwrthsefyll yn gadarn.[[cite:f28a-lloyd-norse]] O’i osod wrth ochr y blynyddoedd hynny, mae safiad 902 OC, pan gododd gwŷr Môn yn erbyn Ingimund a’i yrru ef a’i ddilynwyr o’r ynys, yn disgleirio’n fwy fyth fel diwrnod pan gadwodd Môn ei thir ei hun.",
    ],
)

ADD["person:emrys-wledig"] = dict(
    en=[
        "## Embresguletic",
        "The History of the Britons, which gave Wales the story of the dragons, also tells what came of it. When Gwrtheyrn asked the boy his name, he answered, in J. A. Giles’s translation, ‘I am called Ambrose (in British Embresguletic)’, Emrys Wledig, and he told the king, ‘A Roman consul was my father.’[[cite:f28a-hb-emrys]]",
        "Then the king gave him that citadel, with all the western provinces of Britain, and went away with his wise men to the region called Gueneri, where he built a city named after himself, Cair Guorthegirn.[[cite:f28a-hb-emrys]]",
        "Later in the same History, Pascent son of Gwrtheyrn is said to have ruled the two provinces of Builth and Gwrtheyrnion after his father’s death, granted to him by Ambrosius, ‘who was the great king among the kings of Britain’.[[cite:f28a-hb-emrys]] Its reckoning of years also names a quarrel between Guitolinus and Ambrosius, twelve years after the reign of Gwrtheyrn, which it calls ‘Guolopum, that is Catgwaloph’.[[cite:f28a-hb-emrys]]",
        "## The Mount of Ambrius",
        "Geoffrey of Monmouth tells how Aurelius Ambrosius, once king, turned all his thought to restoring the realm and its churches, and to the renewal of peace and law. On the advice of Bishop Eldad he came to the monastery near Kaercaradoc, now called Salisbury, on the Mount of Ambrius, where the earls and princes lay buried whom Hengist had betrayed, and when he saw the place where they lay, he was moved to tears.[[cite:f28a-geof-emrys]]",
        "He wished to raise a monument that would stand for ever in memory of men who had died for their country. The great stones were fetched and set up again around the graves, and at Whitsuntide, with clergy and people summoned from every part of Britain to the Mount of Ambrius, Ambrosius wore his crown. At the same gathering he gave the see of York to Samson and Caerleon to Dubricius, Dyfrig.[[cite:f28a-geof-emrys]]",
        "## The Dragon Star",
        "Geoffrey ends his reign at Winchester. Eopa, a Saxon who had made a bargain with Gwrtheyrn’s son Pascentius, shaved his beard, took the habit of a monk and came to the king’s household as a physician, and the drink he gave the king was poisoned.[[cite:f28a-geof-emrys]]",
        "While this was done, a star of marvellous size and brightness appeared, stretching out a ray on which was a ball of fire in the likeness of a dragon. Ambrosius was buried by the bishops, as he had asked while he lived, within the Giants’ Dance near the convent of Ambrius, among the men he had honoured, and his brother Uthr was crowned in his place.[[cite:f28a-geof-emrys]] From the dragons beneath Dinas Emrys to the dragon star over Winchester, the story of Emrys is bound to the red dragon of Wales from beginning to end.",
    ],
    cy=[
        "## Embresguletic",
        "Mae Historia Brittonum, a roes i Gymru hanes y dreigiau, hefyd yn dweud beth a ddaeth ohono. Pan ofynnodd Gwrtheyrn i’r bachgen ei enw, atebodd, yn ôl y testun, mai Ambrosius y’i gelwid, ac yn y Frythoneg Embresguletic, sef Emrys Wledig, a dywedodd wrth y brenin mai conswl Rhufeinig oedd ei dad.[[cite:f28a-hb-emrys]]",
        "Yna rhoes y brenin iddo’r gaer honno, gyda holl daleithiau gorllewinol Prydain, ac aeth ymaith gyda’i ddoethion i’r ardal a elwid Gueneri, lle adeiladodd ddinas a enwyd ar ei ôl ei hun, Cair Guorthegirn.[[cite:f28a-hb-emrys]]",
        "Yn nes ymlaen yn yr un Historia, dywedir i Basgen fab Gwrtheyrn reoli dwy dalaith Buellt a Gwrtheyrnion wedi marw ei dad, a roddwyd iddo gan Ambrosius, y brenin mawr ymhlith brenhinoedd Prydain.[[cite:f28a-hb-emrys]] Mae ei chyfrif o’r blynyddoedd hefyd yn enwi ffrae rhwng Guitolinus ac Ambrosius, deuddeng mlynedd wedi teyrnasiad Gwrtheyrn, a eilw yn Guolopum, hynny yw Catgwaloph.[[cite:f28a-hb-emrys]]",
        "## Mynydd Ambrius",
        "Mae Sieffre o Fynwy yn adrodd sut y trodd Aurelius Ambrosius, wedi iddo ddod yn frenin, ei holl feddwl at adfer y deyrnas a’i heglwysi, ac at adnewyddu heddwch a chyfraith. Ar gyngor yr Esgob Eldad daeth i’r fynachlog ger Caer Garadog, a elwir yn awr Caersallog, ar Fynydd Ambrius, lle gorweddai’r ieirll a’r tywysogion a fradychwyd gan Hengist, a phan welodd y lle y gorweddent, daeth dagrau i’w lygaid.[[cite:f28a-geof-emrys]]",
        "Mynnai godi cofadail a safai am byth er cof am wŷr a fu farw dros eu gwlad. Cyrchwyd y meini mawr a’u gosod eto o gylch y beddau, ac ar y Sulgwyn, a’r clerigwyr a’r bobl wedi’u galw o bob rhan o Brydain i Fynydd Ambrius, gwisgodd Ambrosius ei goron. Yn yr un cynulliad rhoes esgobaeth Efrog i Samson a Chaerllion i Ddyfrig.[[cite:f28a-geof-emrys]]",
        "## Seren y ddraig",
        "Mae Sieffre yn cloi ei deyrnasiad yng Nghaerwynt. Eilliodd Eopa, Sais a oedd wedi taro bargen â Phasgen fab Gwrtheyrn, ei farf, gwisgodd abid mynach a dod i lys y brenin yn feddyg, ac roedd y ddiod a roes i’r brenin yn wenwynig.[[cite:f28a-geof-emrys]]",
        "Tra gwnaed hyn ymddangosodd seren ryfeddol o faint a disgleirdeb, yn estyn pelydryn a phelen o dân arno ar lun draig. Claddwyd Ambrosius gan yr esgobion, fel y gofynasai pan oedd fyw, o fewn Côr y Cewri ger cwfaint Ambrius, ymhlith y gwŷr a anrhydeddodd, a choronwyd ei frawd Uthr yn ei le.[[cite:f28a-geof-emrys]] O’r dreigiau dan Ddinas Emrys hyd seren y ddraig uwchben Caerwynt, mae hanes Emrys ynghlwm wrth y ddraig goch o’r dechrau i’r diwedd.",
    ],
)

ADD["person:david-jones-artist"] = dict(
    en=[
        "## Learning to See",
        "The slate in Poets’ Corner honours the poet, but David Jones learned first to see as a painter. At Camberwell he was taught draughtsmanship by A. S. Hartrick, who opened his eyes to the newest Post-Impressionist painting and introduced him to Walter Sickert, a crucial influence on him whom he came to know well in later years.[[cite:f28a-dwb-djones]]",
        "When war came he was turned down twice before he could join up in January 1915. At the end of the war he was sent to Limerick, and he was not demobilised until January 1919, when a grant for former servicemen let him go back to his studies at Westminster School of Art.[[cite:f28a-dwb-djones]] In the years after 1928 his circle of friends grew to include Harman Grisewood, Jim Ede and Tom Burns, and the patroness Helen Sutherland helped to support his work.[[cite:f28a-dwb-djones]]",
        "## John Ball and Dai Greatcoat",
        "In Parenthesis tells the story of John Ball, an everyman soldier, and of ‘the many men so beautiful’ who served beside him. Its pages are full of echoes of Hopkins, Lewis Carroll, Coleridge, Shakespeare, Malory and Y Gododdin, and the Dictionary of Welsh Biography calls it perhaps the major modernist account of a soldier’s own experience of the First World War.[[cite:f28a-dwb-djones]]",
        "At one point Dai Greatcoat, who ‘articulates his English with an alien care’, turns to the reader: ‘You ought to ask: Why, / what is this, / what’s the meaning of this.’ With another war drawing near, Jones saw the book as an urgent message to his own time, and he sent a copy to the prime minister, Neville Chamberlain.[[cite:f28a-dwb-djones]]",
        "## Redriff and the Matter of Britain",
        "During the Second World War Jones chose to stay in London, working on as painter and writer, and by the end of the war he had become one of the leading figures of British art.[[cite:f28a-dwb-djones]] In The Anathemata a central section, ‘Redriff’, gives a voice to Eb Bradshaw, his mother’s father, the ship-builder and mast-maker of Rotherhithe.[[cite:f28a-dwb-djones]]",
        "‘Wales,’ wrote Pennar Davies, ‘is integral to David Jones’s thought.’ Jones saw the cause of Welsh culture and self-government as part of what he called the Matter of Britain, a living tradition of faith and art reaching back through the old cultures of these islands, and his papers are kept today in the National Library of Wales.[[cite:f28a-dwb-djones]] The boy who heard Welsh hymns from his father in Brockley came home at last, in his work, to his father’s country.",
    ],
    cy=[
        "## Dysgu gweld",
        "Mae’r llechen yng Nghornel y Beirdd yn anrhydeddu’r bardd, ond fel peintiwr y dysgodd David Jones weld gyntaf. Yn Camberwell dysgwyd lluniadu iddo gan A. S. Hartrick, a agorodd ei lygaid i’r peintio Ôl-Argraffiadol newyddaf a’i gyflwyno i Walter Sickert, dylanwad allweddol arno y daeth i’w adnabod yn dda yn ddiweddarach.[[cite:f28a-dwb-djones]]",
        "Pan ddaeth y rhyfel fe’i gwrthodwyd ddwywaith cyn iddo allu ymuno yn Ionawr 1915. Ar ddiwedd y rhyfel anfonwyd ef i Limerick, ac ni chafodd ei ryddhau tan Ionawr 1919, pan adawodd grant i gyn-filwyr iddo ddychwelyd at ei astudiaethau yn Ysgol Gelf Westminster.[[cite:f28a-dwb-djones]] Yn y blynyddoedd wedi 1928 tyfodd ei gylch o gyfeillion i gynnwys Harman Grisewood, Jim Ede a Tom Burns, a helpodd y noddwraig Helen Sutherland i gynnal ei waith.[[cite:f28a-dwb-djones]]",
        "## John Ball a Dai Greatcoat",
        "Mae In Parenthesis yn adrodd hanes John Ball, milwr cyffredin, a’r gwŷr hardd lawer a wasanaethodd wrth ei ochr. Mae ei thudalennau’n llawn adleisiau o Hopkins, Lewis Carroll, Coleridge, Shakespeare, Malory a’r Gododdin, ac mae’r Bywgraffiadur yn ei galw efallai’r hanes modernaidd pwysicaf o brofiad milwr ei hun yn y Rhyfel Byd Cyntaf.[[cite:f28a-dwb-djones]]",
        "Ar un adeg mae Dai Greatcoat, sy’n ynganu ei Saesneg â gofal estron, yn troi at y darllenydd i ofyn beth yw hyn a beth yw ei ystyr. Gyda rhyfel arall yn nesáu, gwelai Jones y llyfr yn neges frys i’w oes ei hun, ac anfonodd gopi at y prif weinidog, Neville Chamberlain.[[cite:f28a-dwb-djones]]",
        "## Redriff a Mater Prydain",
        "Yn ystod yr Ail Ryfel Byd dewisodd Jones aros yn Llundain, gan ddal ati’n beintiwr ac awdur, ac erbyn diwedd y rhyfel roedd wedi dod yn un o ffigurau blaenllaw celf Prydain.[[cite:f28a-dwb-djones]] Yn The Anathemata mae adran ganolog, ‘Redriff’, yn rhoi llais i Eb Bradshaw, tad ei fam, adeiladwr llongau a gwneuthurwr hwylbrennau yn Rotherhithe.[[cite:f28a-dwb-djones]]",
        "Ysgrifennodd Pennar Davies fod Cymru’n rhan annatod o feddwl David Jones. Gwelai Jones achos diwylliant Cymru a’i hunanlywodraeth yn rhan o’r hyn a alwai’n Fater Prydain, traddodiad byw o ffydd a chelfyddyd yn ymestyn yn ôl drwy hen ddiwylliannau’r ynysoedd hyn, a chedwir ei bapurau heddiw yn Llyfrgell Genedlaethol Cymru.[[cite:f28a-dwb-djones]] Daeth y bachgen a glywai emynau Cymraeg gan ei dad yn Brockley adref o’r diwedd, yn ei waith, i wlad ei dad.",
    ],
)

ADD["place:amlwch-port"] = dict(
    en=[
        "## The Harbour in 1849",
        "The quays that are so quiet now were, in their busiest years, among the safest on the coast of North Wales. When Samuel Lewis described Anglesey in 1849, Amlwch was counted as a creek of the port of Beaumaris, but its harbour had been greatly enlarged by the owners of the mines. Under the Act of 1793 a pier was built in 1814 and a breakwater in 1822, and a lighthouse with a steady light marked the way in.[[cite:f28a-lewis-amlwch]]",
        "Vessels of up to 300 tons could enter, and a fleet of thirty to forty ships of between 30 and 200 tons carried away the produce of the mines and brought supplies back. Copper, ochre, salt and corn went out; coal, old iron and shop goods came in. The old iron was not sold in the town: it was bought to be laid in the water of the mine.[[cite:f28a-lewis-amlwch]]",
        "## Copper From the Water",
        "Water that ran through the workings of Mynydd Parys came out charged with copper. It was raised into reservoirs set at different levels and iron was put into it, so that the copper settled out as a kind of mud. A ton of that sediment, Lewis reported, would generally give about twelve hundredweight of pure copper, finer than the metal won from the ore itself.[[cite:f28a-lewis-amlwch]]",
        "Nothing was wasted. The last of the water left behind a yellow ochre, which was refined, dried and shipped to painters. By 1849 all the ore was smelted at Amlwch itself, in reverberatory furnaces whose chimneys rose more than forty feet, and in 1829 the works had produced 16,400 tons of ore and employed more than 1,500 people.[[cite:f28a-lewis-amlwch]]",
        "## A Town Built on Copper",
        "So many families living from the mines made a town, and the town built for itself. The church of St Eleth, a spacious building with a tall square embattled tower crowned with pinnacles, went up in 1800 at a cost of £2,500, paid by the Earl of Uxbridge, the Rev. Edward Hughes and Mr Williams.[[cite:f28a-lewis-amlwch]]",
        "Learning came too. A literary and scientific institution held lectures every month, and working mechanics were admitted for two shillings a year. A National school, built in 1821 for £1,200 with the help of subscriptions from the miners and the people of the place, taught about 140 boys and 100 girls free of charge.[[cite:f28a-lewis-amlwch]] The copper that sailed from the rock harbour went out to the world, and the people who dug it helped to build the school of the town above the quays.",
    ],
    cy=[
        "## Yr harbwr yn 1849",
        "Roedd y ceiau sydd mor dawel heddiw, yn eu blynyddoedd prysuraf, ymhlith y mwyaf diogel ar arfordir Gogledd Cymru. Pan ddisgrifiodd Samuel Lewis Fôn yn 1849, cyfrifid Amlwch yn gilfach i borthladd Biwmares, ond roedd perchnogion y gweithfeydd wedi helaethu’r harbwr yn fawr. Dan Ddeddf 1793 codwyd pier yn 1814 a morglawdd yn 1822, a dangosai goleudy â golau cyson y ffordd i mewn.[[cite:f28a-lewis-amlwch]]",
        "Gallai llongau hyd at 300 tunnell ddod i mewn, ac roedd llynges o ddeg ar hugain i ddeugain o longau rhwng 30 a 200 tunnell yn cario cynnyrch y gweithfeydd ymaith ac yn dwyn nwyddau’n ôl. Âi copr, ocr, halen ac ŷd allan; deuai glo, hen haearn a nwyddau siop i mewn. Nid i’w werthu yn y dref y prynid yr hen haearn: fe’i prynid i’w osod yn nŵr y gwaith.[[cite:f28a-lewis-amlwch]]",
        "## Copr o’r dŵr",
        "Deuai’r dŵr a redai drwy weithfeydd Mynydd Parys allan yn llawn copr. Fe’i codid i gronfeydd ar wahanol lefelau a rhoddid haearn ynddo, fel bod y copr yn setlo allan yn fath o laid. Byddai tunnell o’r gwaddod hwnnw, yn ôl Lewis, fel arfer yn rhoi tua deuddeg canpwys o gopr pur, mân na’r metel a gaed o’r mwyn ei hun.[[cite:f28a-lewis-amlwch]]",
        "Ni wastreffid dim. Gadawai olaf y dŵr ocr melyn ar ei ôl, a gâi ei buro, ei sychu a’i anfon i baentwyr. Erbyn 1849 toddid yr holl fwyn yn Amlwch ei hun, mewn ffwrneisi adlewyrchol â’u simneiau’n codi dros ddeugain troedfedd, ac yn 1829 roedd y gweithfeydd wedi cynhyrchu 16,400 tunnell o fwyn ac yn cyflogi dros 1,500 o bobl.[[cite:f28a-lewis-amlwch]]",
        "## Tref a godwyd ar gopr",
        "Gwnaeth cynifer o deuluoedd yn byw ar y gweithfeydd dref, ac adeiladodd y dref drosti ei hun. Codwyd eglwys Sant Eleth, adeilad helaeth â thŵr sgwâr uchel bylchog a phinaclau arno, yn 1800 am £2,500, a dalwyd gan Iarll Uxbridge, y Parch. Edward Hughes a Mr Williams.[[cite:f28a-lewis-amlwch]]",
        "Daeth dysg hefyd. Cynhaliai sefydliad llenyddol a gwyddonol ddarlithoedd bob mis, a derbynnid crefftwyr am ddau swllt y flwyddyn. Dysgai ysgol Genedlaethol, a godwyd yn 1821 am £1,200 gyda help tanysgrifiadau’r mwynwyr a phobl y lle, tua 140 o fechgyn a 100 o ferched yn rhad ac am ddim.[[cite:f28a-lewis-amlwch]] Aeth y copr a hwyliodd o’r harbwr yn y graig allan i’r byd, a helpodd y bobl a’i cloddiodd i adeiladu ysgol y dref uwchben y ceiau.",
    ],
)

ADD["battle:carmarthen1137"] = dict(
    en=[
        "## The Old City of Maridunum",
        "The town the host marched on was already old. Long before the Normans it had been Maridunum, a hill-fort of the Demetae at the head of the tidal Tywi, and under the Romans it became a fort and a centre of roads branching to the north, east and south-east.[[cite:f28a-lloyd-maridunum]]",
        "Its walls outlived Rome. In the days of Gerald of Wales they were still standing, and the space inside them was known as ‘the old city’. J. E. Lloyd could only suggest that Maridunum lay east of the medieval town, with St Peter’s church and the priory inside its bounds but not the castle, and with the Parade marking its river front.[[cite:f28a-lloyd-maridunum]]",
        "## Rhydygors and the King’s Castle",
        "The castle the princes came to take was not the first Norman post in the valley. After the fall of Rhys ap Tewdwr, William Rufus sent William fitz Baldwin, sheriff of Devon, to plant a stronghold there, and he set it at Rhydygors, a ford on the Tywi a mile south of the old Roman fort and the church of Llandeulyddog. Gruffudd, the elder son of Rhys, was carried by his friends to Ireland.[[cite:f28a-lloyd-rhydygors]]",
        "Rhydygors did not last. When the Cymry rose in 1094 it was one of only two Norman posts in the region to hold out, with Pembroke, but in 1096, on the death of William fitz Baldwin, its garrison abandoned it. The name disappears from the record in 1106, together with the claims of Richard fitz Baldwin, and by 1109 the fortress of the district was Carmarthen itself, where Walter, sheriff of Gloucester, was busy in the king’s interest.[[cite:f28a-lloyd-rhydygors]] That was the royal castle whose town the same Gruffudd, the boy carried to Ireland, would burn in 1116.",
        "## The Church of Teulyddog",
        "Older than either castle was the church of Llandeulyddog, the church of the saint Teulyddog. The king gave to Battle Abbey a church of St Peter at Carmarthen and this other ancient church as well, and under its new masters St John the Evangelist was set before Teulyddog and in the end took his place altogether, just as at Llandaf St Peter was set above the old patron of the place, St Teilo.[[cite:f28a-lloyd-rhydygors]]",
        "So the town the princes rode against after crossing the Teifi held, near the line of the old Roman walls, St Peter’s church and the old church of Teulyddog, already giving way to St John, beside a king’s castle. It was the oldest town of the Demetae, and the prize at the end of the third march.[[cite:f28a-lloyd-maridunum,f28a-lloyd-rhydygors]]",
    ],
    cy=[
        "## Hen ddinas Maridunum",
        "Roedd y dref y gorymdeithiodd y llu arni eisoes yn hen. Ymhell cyn y Normaniaid bu’n Maridunum, bryngaer y Demetae ym mhen llanw afon Tywi, a than y Rhufeiniaid daeth yn gaer ac yn ganolfan ffyrdd yn ymestyn i’r gogledd, y dwyrain a’r de-ddwyrain.[[cite:f28a-lloyd-maridunum]]",
        "Goroesodd ei muriau Rufain. Yn nyddiau Gerallt Gymro roeddent yn sefyll o hyd, a gelwid y lle o’u mewn yn ‘yr hen ddinas’. Ni allai J. E. Lloyd ond awgrymu bod Maridunum i’r dwyrain o dref yr Oesoedd Canol, gydag eglwys Sant Pedr a’r priordy o fewn ei therfynau ond nid y castell, a’r Parêd yn nodi ei glan afon.[[cite:f28a-lloyd-maridunum]]",
        "## Rhydygors a chastell y brenin",
        "Nid y castell y daeth y tywysogion i’w gipio oedd y safle Normanaidd cyntaf yn y dyffryn. Wedi cwymp Rhys ap Tewdwr, anfonodd William Rufus William fitz Baldwin, siryf Dyfnaint, i blannu amddiffynfa yno, a gosododd ef hi yn Rhydygors, rhyd ar afon Tywi filltir i’r de o’r hen gaer Rufeinig ac eglwys Llandeulyddog. Dygwyd Gruffudd, mab hynaf Rhys, gan ei gyfeillion i Iwerddon.[[cite:f28a-lloyd-rhydygors]]",
        "Ni pharhaodd Rhydygors. Pan gododd y Cymry yn 1094 roedd yn un o ddim ond dau safle Normanaidd yn y rhanbarth a ddaliodd, gyda Phenfro, ond yn 1096, wedi marw William fitz Baldwin, gadawodd ei garsiwn ef. Diflanna’r enw o’r cofnod yn 1106, ynghyd â hawliau Richard fitz Baldwin, ac erbyn 1109 Caerfyrddin ei hun oedd caer yr ardal, lle roedd Walter, siryf Caerloyw, yn brysur dros y brenin.[[cite:f28a-lloyd-rhydygors]] Dyna’r castell brenhinol y byddai’r un Gruffudd, y bachgen a ddygwyd i Iwerddon, yn llosgi ei dref yn 1116.",
        "## Eglwys Teulyddog",
        "Hŷn na’r naill gastell a’r llall oedd eglwys Llandeulyddog, eglwys y sant Teulyddog. Rhoddodd y brenin i Abaty Battle eglwys Sant Pedr yng Nghaerfyrddin a’r eglwys hynafol arall hon hefyd, a than ei meistri newydd gosodwyd Ioan yr Efengylwr o flaen Teulyddog, ac yn y diwedd yn ei le yn llwyr, yn union fel y gosodwyd Sant Pedr yn Llandaf uwchlaw hen nawddsant y lle, Teilo.[[cite:f28a-lloyd-rhydygors]]",
        "Felly roedd y dref y marchogodd y tywysogion yn ei herbyn wedi croesi’r Teifi yn cynnwys, ger llinell yr hen furiau Rhufeinig, eglwys Sant Pedr a hen eglwys Teulyddog, a oedd eisoes yn ildio i Sant Ioan, wrth ymyl castell brenin. Hon oedd hen dref y Demetae, a’r wobr ar ddiwedd y drydedd daith.[[cite:f28a-lloyd-maridunum,f28a-lloyd-rhydygors]]",
    ],
)

ADD["person:eleanor-de-montfort"] = dict(
    en=[
        "## The Friary at Llan-faes",
        "The friary where Eleanor was laid to rest already held the memory of another princess. It had been founded about 1237 by Llywelyn ab Iorwerth in memory of his wife Siwan, the daughter of King John, so that the wife of the last prince lay in the house that Llywelyn the Great had raised for his own.[[cite:g05-monwales-llanfaes]]",
        "Nothing of the friary stands today. A stone thought to be Siwan’s tomb now lies in the church of St Mary and St Nicholas at Beaumaris, and tiles of the fourteenth century found on the site, some marked with an oak leaf or an acorn, are among the few things left from it. Its church survived as a granary and a stable until the middle of the nineteenth century.[[cite:g05-monwales-llanfaes]]",
        "The friars kept the house long after Eleanor’s burial. It was said to be deserted in 1401, was restored in 1414, and was closed in 1538, when four friars still lived there.[[cite:g05-monwales-llanfaes]]",
        "## The Last Lament",
        "Eleanor did not live to see the end of the war, and before the year was out the prince was dead too. Their little daughter Gwenllian, their only child, soon fell into the hands of the king and spent her days as a nun of Sempringham, and so no heir carried on the traditions of the lost leader.[[cite:f28a-lloyd-eleanor]]",
        "The poets mourned him. J. E. Lloyd quotes the lament of Gruffudd ab yr Ynad Coch for Llywelyn: ‘O God! that the sea might engulf the land! Why are we left to long-drawn weariness?’ Yet Lloyd also wrote that a far distant generation would see that the last prince had not lived in vain, but by his life’s work had helped to build the enduring fabric of Welsh nationality.[[cite:f28a-lloyd-eleanor]]",
        "## The Match Earl Simon Made",
        "Looking back, Lloyd saw the marriage as a plan long in the making. Two chroniclers, Nicholas Trevet and the annalist of Winchester, say that Earl Simon himself had planned it a little before his fall; it was set aside, and then revived in 1275, perhaps because of the death that spring of Eleanor’s mother, the countess of Leicester.[[cite:f28a-lloyd-eleanor]]",
        "The countess was the king’s aunt, and she had been fully reconciled with him and given her dower lands before she died. Her daughter, Lloyd wrote, had a beauty that befitted the consort of a prince, and she sailed with her brother Amaury, who was a cleric. Already in 1276 Llywelyn was calling her his wife.[[cite:f28a-lloyd-eleanor]] Promised in her father’s day, married by proxy, seized at sea and wed at last at Worcester, she lies at Llan-faes with the memory of Siwan: two princesses in one house of friars.",
    ],
    cy=[
        "## Brodordy Llan-faes",
        "Roedd y brodordy lle rhoddwyd Elinor i orffwys eisoes yn cadw cof am dywysoges arall. Fe’i sefydlwyd tua 1237 gan Lywelyn ab Iorwerth er cof am ei wraig Siwan, merch y Brenin John, fel bod gwraig y tywysog olaf yn gorwedd yn y tŷ a gododd Llywelyn Fawr i’w wraig ei hun.[[cite:g05-monwales-llanfaes]]",
        "Nid oes dim o’r brodordy’n sefyll heddiw. Mae carreg y credir mai bedd Siwan ydyw bellach yn eglwys y Santes Fair a Sant Nicolas ym Miwmares, ac mae teils o’r bedwaredd ganrif ar ddeg a gafwyd ar y safle, rhai â deilen dderw neu fesen arnynt, ymhlith yr ychydig bethau sydd ar ôl ohono. Goroesodd ei eglwys yn ysgubor ac yn stabl hyd ganol y bedwaredd ganrif ar bymtheg.[[cite:g05-monwales-llanfaes]]",
        "Cadwodd y brodyr y tŷ ymhell wedi claddu Elinor. Dywedwyd ei fod yn wag yn 1401, fe’i hadferwyd yn 1414, ac fe’i caewyd yn 1538, pan oedd pedwar brawd yn dal i fyw yno.[[cite:g05-monwales-llanfaes]]",
        "## Yr alarnad olaf",
        "Ni fu Elinor fyw i weld diwedd y rhyfel, a chyn diwedd y flwyddyn roedd y tywysog yntau’n farw. Syrthiodd eu merch fach Gwenllian, eu hunig blentyn, yn fuan i ddwylo’r brenin, a threuliodd ei dyddiau’n lleian yn Sempringham, ac felly nid oedd etifedd i gynnal traddodiadau’r arweinydd coll.[[cite:f28a-lloyd-eleanor]]",
        "Galarodd y beirdd amdano. Mae J. E. Lloyd yn dyfynnu galarnad Gruffudd ab yr Ynad Coch am Lywelyn, sy’n galw ar Dduw i’r môr ddod dros y tir ac yn gofyn pam y gadawyd hwy i hir flinder. Ac eto ysgrifennodd Lloyd hefyd y gwelai cenhedlaeth bell nad yn ofer y bu’r tywysog olaf fyw, ond iddo drwy waith ei fywyd helpu i adeiladu gwead parhaol cenedligrwydd Cymru.[[cite:f28a-lloyd-eleanor]]",
        "## Y briodas a drefnodd Iarll Simon",
        "Wrth edrych yn ôl, gwelai Lloyd y briodas yn gynllun a fu’n hir ar y gweill. Dywed dau groniclydd, Nicholas Trevet ac annalydd Caerwynt, mai Iarll Simon ei hun a’i cynlluniodd ychydig cyn ei gwymp; rhoddwyd hi heibio, ac yna’i hadfywio yn 1275, efallai oherwydd marw mam Elinor, iarlles Caerlŷr, y gwanwyn hwnnw.[[cite:f28a-lloyd-eleanor]]",
        "Roedd yr iarlles yn fodryb i’r brenin, ac roedd wedi cymodi’n llwyr ag ef a chael ei thiroedd gweddw cyn marw. Roedd gan ei merch, yn ôl Lloyd, brydferthwch a weddai i wraig tywysog, a hwyliodd gyda’i brawd Amaury, a oedd yn glerigwr. Eisoes yn 1276 galwai Llywelyn hi’n wraig iddo.[[cite:f28a-lloyd-eleanor]] Wedi ei haddo yn nyddiau ei thad, ei phriodi drwy ddirprwy, ei chipio ar y môr a’i phriodi o’r diwedd yng Nghaerwrangon, mae’n gorwedd yn Llan-faes gyda chof Siwan: dwy dywysoges mewn un tŷ brodyr.",
    ],
)

ADD["event:The psalms in song"] = dict(
    en=[
        "## A Psalm for Each Sunday",
        "Every later psalter stood on ground that Prys had cleared. He was not the first to put the psalms into metre: Sternhold and Hopkins had done so in England, and others before him in Wales. His achievement was a metre better fitted for setting to music, and his work was printed again on very many occasions.[[cite:f28a-dwb-prys]]",
        "Howell Elvet Lewis, in Sweet Singers of Wales, writes that Prys’s custom was said to be to prepare a psalm for each Sunday, to be chanted in church, and that his knowledge of Hebrew sometimes gave him a better rendering of the original than even the Welsh Bible. Though the version lacked variety of metre, it had been since its first appearance one of the chief treasures of Welsh hymnology.[[cite:f28a-elvet]]",
        "## John Elias at the Cymanfa",
        "Those treasures were carried far beyond the parish church. Single verses did great service on the field of the Association, maes y Gymanfa, where the preacher John Elias would give one out and the great crowd took it up in unison, slowly and haltingly at first, then rising and swelling until, in Elvet Lewis’s words, it broke ‘like the splendid rush and roar of a mighty sea’.[[cite:f28a-elvet]]",
        "Among Elias’s favourites were Prys’s versions of Psalm 57:11, a prayer that God be exalted above the heavens, and of Psalm 141:3, a prayer for a guard upon the lips, fitting words before preaching to a great assembly. Elvet Lewis gives that verse in English as ‘Set on my mouth a seal, O Lord, / Lest witty word offendeth’.[[cite:f28a-elvet]]",
        "## The Hills of Arfon",
        "The psalms could turn a hostile crowd as well as lead a friendly one. Elvet Lewis tells of an evangelist of the eighteenth century who crossed to Anglesey and was met at Penmynydd by a band gathered to stop him. He mounted a large stone beside the house, turned his face toward Caernarfon and gave out Psalm 121 in Prys’s version, which Lewis puts in English as ‘I lift mine eyes unto the hills / Whence willing help shall come’.[[cite:f28a-elvet]]",
        "Thinking he expected armed men from the hills of Arfon, the band drew back. Some of them crept along under cover of the fence to hear what he would say, and one of them later remembered it as the most wonderful day of his life.[[cite:f28a-elvet]] Two lines of the archdeacon’s psalter, sung by a few followers by an Anglesey roadside, had turned a band of enemies into listeners: that is the gift Prys gave the Cymry when he set the psalms to song.",
    ],
    cy=[
        "## Salm ar gyfer pob Sul",
        "Safai pob sallwyr diweddarach ar dir a gliriwyd gan Prys. Nid ef oedd y cyntaf i roi’r salmau ar fydr: roedd Sternhold a Hopkins wedi gwneud hynny yn Lloegr, ac eraill o’i flaen yng Nghymru. Ei gamp oedd mesur mwy addas i’w osod ar gân, ac ailargraffwyd ei waith droeon lawer.[[cite:f28a-dwb-prys]]",
        "Mae Howell Elvet Lewis (Elfed), yn Sweet Singers of Wales, yn adrodd mai arfer Prys, yn ôl y sôn, oedd paratoi salm ar gyfer pob Sul, i’w chanu yn yr eglwys, a bod ei wybodaeth o’r Hebraeg weithiau’n rhoi iddo well cyfieithiad o’r gwreiddiol na’r Beibl Cymraeg hyd yn oed. Er bod diffyg amrywiaeth yn ei mesurau, bu’r fersiwn er ei hymddangosiad cyntaf yn un o brif drysorau emynyddiaeth Cymru.[[cite:f28a-elvet]]",
        "## John Elias yn y Gymanfa",
        "Cariwyd y trysorau hynny ymhell y tu hwnt i eglwys y plwyf. Gwnaeth penillion unigol wasanaeth mawr ar faes y Gymanfa, lle y lediai’r pregethwr John Elias un a’r dyrfa fawr yn ei godi’n unsain, yn araf ac yn herciog i ddechrau, yna’n codi ac yn chwyddo nes, yn ôl Elfed, iddo dorri fel rhuthr a rhu ysblennydd môr mawr.[[cite:f28a-elvet]]",
        "Ymhlith ffefrynnau Elias roedd fersiynau Prys o Salm 57:11, gweddi ar i Dduw gael ei ddyrchafu uwch y nefoedd, ac o Salm 141:3, gweddi am wyliadwriaeth ar y gwefusau, geiriau addas cyn pregethu i gynulleidfa fawr. Mae Elfed yn rhoi’r pennill hwnnw yn Saesneg, fel gweddi am sêl ar y genau rhag i air ffraeth dramgwyddo.[[cite:f28a-elvet]]",
        "## Bryniau Arfon",
        "Gallai’r salmau droi tyrfa elyniaethus yn ogystal ag arwain un gyfeillgar. Mae Elfed yn sôn am efengylwr o’r ddeunawfed ganrif a groesodd i Fôn ac a gyfarfuwyd ym Mhenmynydd gan fintai a ddaethai ynghyd i’w rwystro. Safodd ar garreg fawr wrth y tŷ, troi ei wyneb tua Chaernarfon a ledio Salm 121 yn fersiwn Prys, sy’n sôn am godi llygaid tua’r bryniau, o ble daw cymorth parod.[[cite:f28a-elvet]]",
        "Gan dybio ei fod yn disgwyl gwŷr arfog o fryniau Arfon, ciliodd y fintai. Ymlusgodd rhai ohonynt dan gysgod y clawdd i glywed beth a ddywedai, a chofiai un ohonynt yn ddiweddarach mai hwnnw oedd diwrnod mwyaf rhyfeddol ei fywyd.[[cite:f28a-elvet]] Roedd dwy linell o sallwyr yr archddiacon, wedi eu canu gan ychydig o ddilynwyr ar fin ffordd ym Môn, wedi troi mintai o elynion yn wrandawyr: dyna’r rhodd a roes Prys i’r Cymry pan osododd y salmau ar gân.",
    ],
)

ADD["place:senghennydd"] = dict(
    en=[
        "## The Hills of Ifor Bach",
        "The village took its name from a far older country. In the Middle Ages Senghennydd was the hill land between the Rhymni and the Taf, and in 1158 it was held as a barony under the lordship of Glamorgan by Ifor ap Meurig, whose wife Nest was a sister of the Lord Rhys. He was short of stature and so was called Ifor Bach, but, in J. E. Lloyd’s words, no man excelled him in daring and resource.[[cite:f28a-lloyd-ifor]]",
        "Quarrelling with his overlord, Earl William, over the bounds of his land, Ifor planned to seize the earl in Cardiff castle itself. The castle was strongly walled and watched and the town full of knights and soldiers, but with ladders, and probably friends within, Ifor and his companions reached the earl’s rooms, took him, Countess Hawise and their young son Robert, and were back in their own woods before a hand could be raised.[[cite:f28a-lloyd-ifor]]",
        "Ifor’s demands were granted. The deed showed, Lloyd wrote, that the Cymry of Glamorgan, ‘though conquered, were not yet crushed’.[[cite:f28a-lloyd-ifor]]",
        "## The Lords of Senghennydd",
        "Ifor’s house held the hills after him. At the council of Gloucester on 29 June 1175, when the Lord Rhys came at the head of the lesser princes of the South, among them was Gruffudd of Senghennydd, the son of Ifor Bach and Rhys’s nephew.[[cite:f28a-lloyd-ifor]]",
        "The last of the line to rule was Gruffudd ap Rhys. Perhaps for his support of the prince Llywelyn ap Gruffudd, he was taken prisoner at Cardiff at the beginning of 1267 and sent across the sea to be held at Kilkenny.[[cite:f28a-lloyd-caerph]]",
        "## Caerphilly and the Prince",
        "With Senghennydd in his hands, Gilbert de Clare began a fortress at Caerphilly early in 1268, to stand guard at the mouth of the Rhymni valley and keep the lowlands round Cardiff from the prince. That September the two agreed at Gwenddwr to put their claims before four Welsh and four English arbiters, and meanwhile Llywelyn kept Senghennydd north of the Caeach.[[cite:f28a-lloyd-caerph]]",
        "When war came again in October 1270, Llywelyn destroyed the castle whose rising towers he had watched so closely, and the next year Gilbert set to building it once more.[[cite:f28a-lloyd-caerph]] That is the castle Llywelyn Bren of Senghennydd would besiege in 1316, and the hills of Ifor Bach are the same hills where the miners of the Universal Colliery would one day live and work.",
    ],
    cy=[
        "## Bryniau Ifor Bach",
        "Cafodd y pentref ei enw o wlad lawer hŷn. Yn yr Oesoedd Canol Senghennydd oedd y tir bryniog rhwng Rhymni a Thaf, ac yn 1158 fe’i daliwyd yn farwniaeth dan arglwyddiaeth Morgannwg gan Ifor ap Meurig, yr oedd ei wraig Nest yn chwaer i’r Arglwydd Rhys. Roedd yn fyr o gorff ac felly fe’i gelwid yn Ifor Bach, ond, yng ngeiriau J. E. Lloyd, nid oedd neb yn rhagori arno mewn beiddgarwch a dyfeisgarwch.[[cite:f28a-lloyd-ifor]]",
        "Wedi ffrae â’i arglwydd, Iarll William, ynghylch terfynau ei dir, cynlluniodd Ifor i gipio’r iarll yng nghastell Caerdydd ei hun. Roedd y castell â muriau cryfion a gwylwyr, a’r dref yn llawn marchogion a milwyr, ond ag ysgolion, a chyfeillion y tu mewn mae’n debyg, cyrhaeddodd Ifor a’i gymdeithion ystafelloedd yr iarll, ei gipio ef, yr Iarlles Hawise a’u mab ifanc Robert, a bod yn ôl yn eu coedwigoedd eu hunain cyn y gellid codi llaw.[[cite:f28a-lloyd-ifor]]",
        "Caniatawyd gofynion Ifor. Dangosodd y weithred, meddai Lloyd, nad oedd Cymry Morgannwg, er eu gorchfygu, wedi eu llethu eto.[[cite:f28a-lloyd-ifor]]",
        "## Arglwyddi Senghennydd",
        "Daliodd tŷ Ifor y bryniau ar ei ôl. Yng nghyngor Caerloyw ar 29 Mehefin 1175, pan ddaeth yr Arglwydd Rhys ar ben mân dywysogion y De, yn eu plith roedd Gruffudd o Senghennydd, mab Ifor Bach a nai Rhys.[[cite:f28a-lloyd-ifor]]",
        "Olaf y llinach i lywodraethu oedd Gruffudd ap Rhys. Efallai am ei gefnogaeth i’r tywysog Llywelyn ap Gruffudd, fe’i cymerwyd yn garcharor yng Nghaerdydd ar ddechrau 1267 a’i anfon dros y môr i’w gadw yn Kilkenny.[[cite:f28a-lloyd-caerph]]",
        "## Caerffili a’r tywysog",
        "Gyda Senghennydd yn ei ddwylo, dechreuodd Gilbert de Clare gaer yng Nghaerffili yn gynnar yn 1268, i sefyll ar wyliadwriaeth wrth fynedfa dyffryn Rhymni a chadw’r tir isel o gwmpas Caerdydd rhag y tywysog. Y mis Medi hwnnw cytunodd y ddau yng Ngwenddwr i osod eu hawliau gerbron pedwar canolwr o Gymry a phedwar o Saeson, a Llywelyn yn y cyfamser yn cadw Senghennydd i’r gogledd o’r Caeach.[[cite:f28a-lloyd-caerph]]",
        "Pan ddaeth rhyfel eto ym mis Hydref 1270, dinistriodd Llywelyn y castell y gwyliasai ei dyrau’n codi mor fanwl, a’r flwyddyn wedyn aeth Gilbert ati i’w adeiladu unwaith eto.[[cite:f28a-lloyd-caerph]] Dyna’r castell y byddai Llywelyn Bren o Senghennydd yn gwarchae arno yn 1316, a bryniau Ifor Bach yw’r union fryniau lle byddai glowyr Glofa’r Universal un dydd yn byw ac yn gweithio.",
    ],
)

ADD["event:Llywelyn wins at Aberconwy"] = dict(
    en=[
        "## The Gaelic Summer",
        "The peace with King John crowned a rise that had begun long before. When Gerald of Wales passed through North Wales in 1188, the young Llywelyn was already pressing his uncles Dafydd and Rhodri, who between them held most of their father’s realm.[[cite:f28a-lloyd-1194]]",
        "Gwynedd was divided among many claimants. About 1190 the sons of Cynan drove Rhodri out of Anglesey. He turned for help to Reginald, king of Man, and married his daughter, and in 1193, with men from Man, he drove out his rivals and held Aberffraw again. That season was remembered as Haf y Gwyddyl, the Gaelic Summer, named no doubt from the Gaelic-speaking allies who came from Man; before the year was out the sons of Cynan had put Rhodri out once more.[[cite:f28a-lloyd-1194]]",
        "## The Poets’ Battle",
        "It was with those same sons of Cynan, Gruffudd and Maredudd, that Llywelyn fought at the mouth of the Conwy in 1194, in what Lloyd calls a fiercely contested battle against his uncle Dafydd, and the court poets sang the fight. Cynddelw said that many were the foes of his lord, but that there fell of them in the fight ‘seven times the number of the stars’. Prydydd y Moch hailed ‘the terrible Llywelyn’, who at ten had been the bold darling of fortune.[[cite:f28a-lloyd-1194]]",
        "After Aberconwy, Llywelyn won fresh victories at the crossing of the Menai at Porthaethwy, where the poet tells of riding the horses as they swam the sounding surge, and at Coedana in the heart of Anglesey. Lloyd warns that the story can only be told in the barest outline.[[cite:f28a-lloyd-1194]]",
        "## Sharing Gwynedd",
        "The victory did not yet make Llywelyn master of all Gwynedd. Rhodri died in 1195, and for the next five years Gruffudd ap Cynan ruled Anglesey, Arfon, Arllechwedd and Llŷn, while Maredudd no doubt held Meirionnydd. Llywelyn’s share lay east of the Conwy, in the lands where Dafydd had ruled, and for those five years Aberffraw itself was kept out of his hands.[[cite:f28a-lloyd-1194]]",
        "Gruffudd ap Cynan died in 1200 and was buried at Aberconwy.[[cite:f28a-lloyd-1194]] So the abbey by the river where the battle was fought came to hold the cousin who had fought beside Llywelyn that day, and in time it would hold Llywelyn himself, the prince whose rise the victory at the mouth of the Conwy had begun.",
    ],
    cy=[
        "## Haf y Gwyddyl",
        "Coronodd yr heddwch â’r Brenin John esgyniad a ddechreuasai ymhell cyn hynny. Pan aeth Gerallt Gymro drwy Ogledd Cymru yn 1188, roedd y Llywelyn ifanc eisoes yn pwyso ar ei ewythrod Dafydd a Rhodri, a ddaliai rhyngddynt y rhan fwyaf o deyrnas eu tad.[[cite:f28a-lloyd-1194]]",
        "Roedd Gwynedd wedi ei rhannu rhwng llawer o hawlwyr. Tua 1190 gyrrodd meibion Cynan Rodri allan o Fôn. Trodd ef am gymorth at Ragnall, brenin Manaw, a phriodi ei ferch, ac yn 1193, gyda gwŷr o Fanaw, gyrrodd ei wrthwynebwyr allan a dal Aberffraw eto. Cofiwyd y tymor hwnnw fel Haf y Gwyddyl, a elwid felly, mae’n siŵr, oherwydd y cynghreiriaid Gaeleg eu hiaith a ddaeth o Fanaw; cyn diwedd y flwyddyn roedd meibion Cynan wedi bwrw Rhodri allan unwaith eto.[[cite:f28a-lloyd-1194]]",
        "## Brwydr y beirdd",
        "Gyda’r un meibion Cynan, Gruffudd a Maredudd, yr ymladdodd Llywelyn yn aber Conwy yn 1194, mewn brwydr ffyrnig yn erbyn ei ewythr Dafydd, yn ôl Lloyd, a chanodd beirdd y llys yr ymladd. Canodd Cynddelw fod gelynion ei arglwydd yn niferus, ond i saith gwaith nifer y sêr ohonynt syrthio yn yr ymladd. Cyfarchodd Prydydd y Moch Lywelyn ofnadwy, a fu’n anwylyd beiddgar ffawd yn ddeg oed.[[cite:f28a-lloyd-1194]]",
        "Wedi Aberconwy, enillodd Llywelyn fuddugoliaethau newydd wrth groesfan y Fenai ym Mhorthaethwy, lle mae’r bardd yn sôn am farchogaeth y meirch wrth iddynt nofio’r ewyn soniarus, ac yng Nghoedana yng nghanol Môn. Rhybuddia Lloyd na ellir adrodd yr hanes ond yn ei amlinell foelaf.[[cite:f28a-lloyd-1194]]",
        "## Rhannu Gwynedd",
        "Ni wnaeth y fuddugoliaeth Lywelyn eto’n feistr ar Wynedd gyfan. Bu farw Rhodri yn 1195, ac am y pum mlynedd nesaf llywodraethodd Gruffudd ap Cynan Fôn, Arfon, Arllechwedd a Llŷn, a Maredudd, mae’n siŵr, yn dal Meirionnydd. I’r dwyrain o’r Conwy yr oedd cyfran Llywelyn, yn y tiroedd lle bu Dafydd yn llywodraethu, ac am y pum mlynedd hynny cadwyd Aberffraw ei hun o’i afael.[[cite:f28a-lloyd-1194]]",
        "Bu farw Gruffudd ap Cynan yn 1200 a’i gladdu yn Aberconwy.[[cite:f28a-lloyd-1194]] Felly daeth yr abaty ger yr afon lle ymladdwyd y frwydr i gadw’r cefnder a ymladdodd wrth ochr Llywelyn y diwrnod hwnnw, ac ymhen amser byddai’n cadw Llywelyn ei hun, y tywysog yr oedd ei esgyniad wedi dechrau gyda’r fuddugoliaeth yn aber Conwy.",
    ],
)
