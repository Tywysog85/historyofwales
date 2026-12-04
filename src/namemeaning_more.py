"""What the name means, for historic places, kingdoms and people (Ifan, 16 November 2026). The box and its rules are in
src/namemeaning.py: the meaning in words always comes first, and the word boxes under it must say the same thing.

PLACES[place id]   = (name, meaning EN, meaning CY)                place-<id>.html, under the photo
REALMS[realm id]   = (name, meaning EN, meaning CY, [names])        kings-<id>.html; [names] = which names get word boxes
PEOPLE[slug]       = (name, meaning EN, meaning CY, [words])       person-<slug>.html; [words] = the word boxes, by hand

Meanings follow Owen and Morgan, Dictionary of the Place-Names of Wales (2007), for places; Rachel Bromwich, Trioedd
Ynys Prydein, and the Dictionary of Welsh Biography for people's names and bynames. Where the meaning of a name is not
known, or is argued over, the page has no box (or the box says "probably"). Leave a name out rather than guess.
A place name that the decoder splits the wrong way gets its words written out in namemeaning.PARTS.
"""
from namemeaning import PARTS, W, _LLAN

# ---------- historic places ----------
PLACES = {
 "pontnewydd": ("Pontnewydd", "the new bridge", "y bont newydd"),
 "pentreifan": ("Pentre Ifan", "Ifan’s village (pentref + Ifan)", "pentref Ifan"),
 "stdavids": ("Tyddewi", "the house of Dewi (Saint David)", "tŷ Dewi"),
 "cardigan": ("Aberteifi", "the mouth of the river Teifi", "aber afon Teifi"),
 "caernarfon": ("Caernarfon", "the fort in Arfon, the land facing Môn", "y gaer yn Arfon, y tir gyferbyn â Môn"),
 "harlech": ("Harlech", "probably ‘fair rock’ (hardd + llech)", "‘llech hardd’ yn ôl pob tebyg (hardd + llech)"),
 "machynlleth": ("Machynlleth", "the plain of Cynllaith", "maes Cynllaith"),
 "llanrhaeadr": ("Llanrhaeadr-ym-Mochnant", "the church by the waterfall in Mochnant", "yr eglwys wrth y rhaeadr ym Mochnant"),
 "fishguard": ("Carreg Wastad", "the level rock (carreg + gwastad)", "y garreg wastad (carreg + gwastad)"),
 "pontcysyllte": ("Pontcysyllte", "the bridge at Cysyllte, the old township on the Dee", "y bont yng Nghysyllte, yr hen drefgordd ar lan Dyfrdwy"),
 "merthyr": ("Merthyr Tudful", "the martyrium (holy place) of Saint Tudful", "merthyr (lle sanctaidd) Santes Tudful"),
 "blaenavon": ("Blaenafon", "the source of the river (the Afon Lwyd)", "blaen yr afon (Afon Lwyd)"),
 "celyn": ("Capel Celyn", "the chapel of the holly", "capel y celyn"),
 "aberfan": ("Aberfan", "the mouth of the Fan brook", "aber nant Fan"),
 "senedd": ("Y Senedd", "the parliament (senedd, from the Latin senatus)", "y senedd (o’r Lladin senatus)"),
 "brynceliddu": ("Bryn Celli Ddu", "the mound in the dark grove", "y bryn yn y gelli dywyll"),
 "mold": ("Bryn yr Ellyllon", "the hill of the goblins (ellyllon), for the old stories of a figure in gold seen there",
          "bryn yr ellyllon, am yr hen hanesion am ffigur mewn aur a welwyd yno"),
 "cerrigbach": ("Llyn Cerrig Bach", "the lake of the little stones", "llyn y cerrig bach"),
 "caerleon": ("Caerllion", "the fort of the legions", "caer y llengoedd"),
 "dolaucothi": ("Dolaucothi", "the meadows on the river Cothi (dolau + Cothi)", "dolydd ar afon Cothi (dolau + Cothi)"),
 "chepstow": ("Cas-gwent", "the castle in Gwent", "y castell yng Ngwent"),
 "tintern": ("Tyndyrn", "the king’s fortress (din + teyrn)", "caer y teyrn (din + teyrn)"),
 "strataflorida": ("Ystrad Fflur", "the vale of flowers (ystrad + fflur); the Latin Strata Florida says the same", "dyffryn y blodau (ystrad + fflur); mae’r Lladin Strata Florida yn dweud yr un peth"),
 "conwy": ("Conwy", "named after the river Conwy", "wedi’i henwi ar ôl afon Conwy"),
 "beaumaris": ("Biwmares", "‘fair marsh’, from the Norman French beau marais", "‘cors deg’, o’r Ffrangeg Normanaidd beau marais"),
 "menai": ("Pont y Borth", "the bridge of the ferry (pont + y + porth): it took the place of the old ferry", "pont y porth (pont + y + porth): daeth yn lle’r hen fferi"),
 "stfagans": ("Sain Ffagan", "named after the early saint Ffagan", "wedi’i henwi ar ôl y sant cynnar Ffagan"),
 "epynt": ("Mynydd Epynt", "the mountain of the horse path (eb, horse + hynt, path)", "mynydd llwybr y meirch (eb, march + hynt, llwybr)"),
 "llangollen": ("Llangollen", "the church of Saint Collen", "eglwys Collen Sant"),
 "offasdyke": ("Clawdd Offa", "Offa’s dyke, after Offa, king of Mercia", "clawdd Offa, brenin Mersia"),
 "eliseg": ("Piler Eliseg", "Elisedd’s pillar (Eliseg is a misreading of Elisedd, the king it honours)", "piler Elisedd (camddarlleniad o Elisedd yw Eliseg, y brenin a goffeir arno)"),
 "trerceiri": ("Tre’r Ceiri", "the town of the giants (tref + y + cewri)", "tref y cewri"),
 "castellhenllys": ("Castell Henllys", "the castle of the old court (hen + llys)", "castell yr hen lys"),
 "caerwent": ("Caer-went", "the fort of Venta, the Roman town whose name became Gwent", "caer Venta, y dref Rufeinig a roes ei henw i Went"),
 "llanilltud": ("Llanilltud Fawr", "Illtud’s great church", "eglwys fawr Illtud"),
 "enlli": ("Ynys Enlli", "the island in the current (Enlli, from yn + lli, the tide that runs round it)", "yr ynys yn y lli (Enlli, o yn + lli, y llanw sy’n rhedeg o’i chwmpas)"),
 "treffynnon": ("Ffynnon Gwenffrewi", "the well of Saint Gwenffrewi (Winefride)", "ffynnon Santes Gwenffrewi"),
 "aberffraw": ("Aberffraw", "the mouth of the river Ffraw", "aber afon Ffraw"),
 "hendygwyn": ("Hendy-gwyn ar Daf", "the old white house on the Taf, Hywel Dda’s white house where the laws were made", "yr hen dŷ gwyn ar lan Taf, tŷ gwyn Hywel Dda lle lluniwyd y cyfreithiau"),
 "dolbadarn": ("Dolbadarn", "Padarn’s meadow (dôl + Padarn)", "dôl Padarn"),
 "rhuddlan": ("Rhuddlan", "the red bank (rhudd + glan)", "y lan rudd (rhudd + glan)"),
 "caerffili": ("Caerffili", "Ffili’s fort", "caer Ffili"),
 "penfro": ("Penfro", "land’s end (pen + bro)", "pen draw’r tir (pen + bro)"),
 "sycharth": ("Sycharth", "probably the dry enclosure or hill (sych + garth)", "y garth sych yn ôl pob tebyg (sych + garth)"),
 "rhaglan": ("Rhaglan", "the rampart or bank in front (rhag + glan)", "y glan o’r blaen (rhag + glan)"),
 "llanfaches": ("Llanfaches", "the church of Saint Maches", "eglwys Maches Sant"),
 "ybala": ("Y Bala", "the outlet of a lake, where the Dee leaves Llyn Tegid", "lle mae Dyfrdwy’n llifo o Lyn Tegid"),
 "parys": ("Mynydd Parys", "Parys’s mountain, after Robert Parys, who held the land in the 1400s", "mynydd Parys, ar ôl Robert Parys, a ddaliai’r tir yn y 1400au"),
 "hafod": ("Hafod", "the summer dwelling, the old farm name of the land by the Tawe", "yr hafod, hen enw fferm y tir ger afon Tawe"),
 "tonypandy": ("Tonypandy", "the lea of the fulling mill (ton + y + pandy)", "ton y pandy"),
 "penyberth": ("Penyberth", "the end of the thicket (pen + y + perth)", "pen y berth"),
 "trefflemin": ("Trefflemin", "the Fleming’s town", "tref y Ffleminiad"),
 "garthcelyn": ("Garth Celyn", "the holly hill; Abergwyngregyn below it is ‘the mouth of the river of white shells’ (aber + gwyn + cregyn)",
                "y garth celyn; Abergwyngregyn islaw yw ‘aber afon y cregyn gwyn’ (aber + gwyn + cregyn)"),
 "dolwyddelan": ("Dolwyddelan", "the meadow of Saint Gwyddelan", "dôl Gwyddelan Sant"),
 "dinasemrys": ("Dinas Emrys", "the fort of Emrys (Emrys Wledig, Ambrosius)", "caer Emrys (Emrys Wledig)"),
 "cricieth": ("Cricieth", "probably ‘the mound of the captives’ (crug + caith)", "‘crug y caethion’ yn ôl pob tebyg (crug + caith)"),
 "dolforwyn": ("Dolforwyn", "the maiden’s meadow (dôl + morwyn)", "dôl y forwyn (dôl + morwyn)"),
 "dryslwyn": ("Dryslwyn", "the grove of thorns (drys + llwyn)", "llwyn y drysi (drys + llwyn)"),
 "carregcennen": ("Carreg Cennen", "the rock on the river Cennen", "y garreg ar afon Cennen"),
 "deganwy": ("Degannwy", "the fort of the Decanti, an old people of this coast", "caer y Decanti, hen lwyth ar yr arfordir hwn"),
 "dinasbran": ("Dinas Brân", "the fort of Brân (or of the crow)", "caer Brân (neu’r frân)"),
 "cwmhir": ("Cwm-hir", "the long valley", "y cwm hir"),
 "powis": ("Powys", "probably from the Latin pagenses, the people of the open country", "o’r Lladin pagenses yn ôl pob tebyg, pobl y wlad agored"),
 "kidwelly": ("Cydweli", "Cadwal’s land, or the land of Cadwal’s people", "tir Cadwal, neu dir pobl Cadwal"),
 "llanymddyfri": ("Llanymddyfri", "the church among the waters", "yr eglwys ymhlith y dyfroedd"),
 "vallecrucis": ("Glyn y Groes", "the valley of the cross, after the Pillar of Eliseg nearby; the Latin Valle Crucis says the same", "glyn y groes, ar ôl Piler Eliseg gerllaw; mae’r Lladin Valle Crucis yn dweud yr un peth"),
 "penmon": ("Penmon", "the end of Môn (pen + Môn), at its eastern point", "pen Môn, ar ei phen dwyreiniol"),
 "talley": ("Talyllychau", "the head of the lakes (tal + y + llychau)", "tal y llychau"),
 "stnons": ("Capel Non", "the chapel of Saint Non, mother of Dewi", "capel Non Santes, mam Dewi"),
 "caergybi": ("Caergybi", "Cybi’s fort", "caer Cybi"),
 "neathabbey": ("Nedd", "named after the river Nedd", "wedi’i enwi ar ôl afon Nedd"),
 "llanthony": ("Llanddewi Nant Hodni", "the church of Dewi on the Hodni stream; Llanthony comes from the Welsh", "eglwys Dewi ar nant Hodni; o’r Gymraeg y daw Llanthony"),
 "cymer": ("Cymer", "the confluence, where the Mawddach and the Wnion meet", "y cymer, lle cyferfydd Mawddach ac Wnion"),
 "nanhyfer": ("Nanhyfer", "the valley of the river Nyfer (nant + Nyfer)", "nant afon Nyfer"),
 "clynnog": ("Clynnog Fawr", "the place of holly trees (celynnog), with fawr, great, for its great church", "lle’r celyn (celynnog), gyda fawr am ei heglwys fawr"),
 "pennantmelangell": ("Pennant Melangell", "the head of the valley of Saint Melangell (pen + nant + Melangell)", "pen nant Melangell Santes"),
 "llanddewibrefi": ("Llanddewi Brefi", "the church of Dewi on the river Brefi", "eglwys Dewi ar afon Brefi"),
 "llancarfan": ("Llancarfan", "the church on the Carfan stream", "yr eglwys ar nant Carfan"),
 "llanbadarn": ("Llanbadarn Fawr", "Padarn’s great church", "eglwys fawr Padarn"),
 "bangor": ("Bangor", "a wattled enclosure, the fence of Deiniol’s monastery", "clawdd plethedig, ffens mynachlog Deiniol"),
 "llandaf": ("Llandaf", "the church on the river Taf", "yr eglwys ar afon Taf"),
 "llanelwy": ("Llanelwy", "the church on the river Elwy", "yr eglwys ar afon Elwy"),
 "carewcross": ("Caeriw", "a fort, caer, with a second part that may be rhiw, a slope", "caer, gydag ail ran a all fod yn rhiw, llethr"),
 "ygaer": ("Y Gaer", "the fort", "y gaer"),
 "tomenymur": ("Tomen y Mur", "the mound of the wall, the Norman motte raised inside the walls of the Roman fort", "tomen y mur, y domen Normanaidd a godwyd o fewn muriau’r gaer Rufeinig"),
 "moridunum": ("Moridunum", "the sea fort (mori, sea + dunum, fort), the name behind Caerfyrddin", "caer y môr (mori, môr + dunum, caer), yr enw y tu ôl i Gaerfyrddin"),
 "dinlligwy": ("Din Lligwy", "the fort of Lligwy, the stream and old township here", "caer Lligwy, y nant a’r hen drefgordd yma"),
 "caerytwr": ("Caer y Twr", "the fort of the tower", "caer y tŵr"),
 "tymawr": ("Cytiau’r Gwyddelod", "the Irishmen’s huts, as the old name for these round houses has it; they are much older than any Irish settlers", "cytiau’r Gwyddelod, fel y geilw’r hen enw’r tai crwn hyn; maent yn llawer hŷn nag unrhyw Wyddelod"),
 "barclodiad": ("Barclodiad y Gawres", "the giantess’s apronful (barclodiad + y + cawres): the tale says she dropped the stones from her apron", "llond barclod y gawres: dywed y stori iddi ollwng y meini o’i barclod"),
 "carregsamson": ("Carreg Samson", "Samson’s stone, after Saint Samson", "carreg Samson, ar ôl Samson Sant"),
 "pilleth": ("Bryn Glas", "the green hill", "y bryn glas"),
 "pennal": ("Pennal", "pen, a head or end; what the ending means has not been settled", "pen; ni chytunwyd ar ystyr y diwedd"),
 "chirk": ("Castell y Waun", "the castle of the moor", "castell y waun"),
 "tretower": ("Tretŵr", "the township of the tower (tref + tŵr)", "tref y tŵr"),
 "plasmawr": ("Plas Mawr", "the great hall", "y plas mawr"),
 "penmynydd": ("Penmynydd", "the top of the mountain", "pen y mynydd"),
 "tymawrwybrnant": ("Tŷ Mawr Wybrnant", "the big house in Wybrnant, the valley of the Wybr stream", "y tŷ mawr yn Wybrnant, cwm nant Wybr"),
 "penrhyn": ("Penrhyn", "the headland (pen + rhyn, a point of land)", "y pentir (pen + rhyn)"),
 "bigpit": ("Pwll Mawr", "the big pit", "y pwll mawr"),
 "llanystumdwy": ("Llanystumdwy", "the church at the bend of the river Dwy (Dwyfor)", "yr eglwys ar ystum afon Dwy (Dwyfor)"),
 "llanfairpwll": ("Llanfairpwllgwyngyll", "St Mary’s church in the hollow of the white hazel", "eglwys Fair ym mhant y cyll gwyn"),
 "bethlehem": ("Bethlehem", "named after its chapel, from the Bible; in Hebrew, ‘house of bread’", "wedi’i enwi ar ôl ei gapel, o’r Beibl; yn Hebraeg, ‘tŷ bara’"),
 "llangeitho": ("Llangeitho", "the church of Ceitho, one of five brother saints", "eglwys Ceitho, un o bum sant o frodyr"),
 "llanddowror": ("Llanddowror", "the church of the watermen (dyfrwyr)", "llan y dyfrwyr"),
 "pantycelyn": ("Pantycelyn", "the hollow of the holly (pant + y + celyn)", "pant y celyn"),
}

# names with nothing to break down: the meaning in words is the whole box
NO_WORDS = {"Conwy", "Biwmares", "Powys", "Cydweli", "Nedd", "Degannwy", "Pennal", "Bethlehem", "Y Senedd", "Moridunum", "Cymer", "Hafod"}

PARTS.update({
 "Pentre Ifan": [W(("Pentre", "village", "pentref")), W(("Ifan", "Ifan, a man’s name (John)", "Ifan, enw dyn"))],
 "Pontcysyllte": [W(("Pont", "bridge", "pont"), ("cysyllte", "Cysyllte, the township", "Cysyllte, y drefgordd"))],
 "Bryn yr Ellyllon": [W(("Bryn", "hill", "bryn")), W(("yr", "the", "y fannod")), W(("Ellyllon", "goblins, elves", "ellyllon"))],
 "Dolaucothi": [W(("Dolau", "meadows", "dolydd"), ("cothi", "the river Cothi", "afon Cothi"))],
 "Ystrad Fflur": [W(("Ystrad", "vale floor", "llawr dyffryn")), W(("Fflur", "flowers (from the Latin flores)", "blodau (o’r Lladin flores)"))],
 "Pont y Borth": [W(("Pont", "bridge", "pont")), W(("y", "the", "y fannod")), W(("Borth", "ferry, landing place", "porth, glanfa", "from porth (soft mutation: p → b)", "o porth (treiglad meddal: p → b)"))],
 "Mynydd Epynt": [W(("Mynydd", "mountain", "mynydd")), W(("Epynt", "horse path (eb, horse + hynt, path)", "llwybr meirch (eb + hynt)"))],
 "Clawdd Offa": [W(("Clawdd", "dyke, bank", "clawdd")), W(("Offa", "Offa, king of Mercia", "Offa, brenin Mersia"))],
 "Piler Eliseg": [W(("Piler", "pillar", "piler")), W(("Eliseg", "Elisedd, king of Powys", "Elisedd, brenin Powys"))],
 "Tre’r Ceiri": [W(("Tre", "town", "tref"), ("’r", "the", "y fannod")), W(("Ceiri", "giants (cewri)", "cewri"))],
 "Ynys Enlli": [W(("Ynys", "island", "ynys")), W(("En", "in (yn)", "yn"), ("lli", "the current, the tide", "y lli, y llanw"))],
 "Ffynnon Gwenffrewi": [W(("Ffynnon", "spring, well", "ffynnon")), W(("Gwenffrewi", "Saint Gwenffrewi (Winefride)", "Gwenffrewi Santes"))],
 "Hendy-gwyn ar Daf": [W(("Hen", "old", "hen"), ("dy", "house", "tŷ", "from tŷ (soft mutation: t → d)", "o tŷ (treiglad meddal: t → d)")), W(("gwyn", "white", "gwyn")),
                       W(("ar", "on", "ar")), W(("Daf", "the river Taf", "afon Taf", "from Taf (soft mutation: t → d)", "o Taf (treiglad meddal: t → d)"))],
 "Sycharth": [W(("Sych", "dry", "sych"), ("arth", "probably garth, an enclosure or hill", "garth yn ôl pob tebyg"))],
 "Mynydd Parys": [W(("Mynydd", "mountain", "mynydd")), W(("Parys", "Robert Parys, who held the land", "Robert Parys, a ddaliai’r tir"))],
 "Dinas Emrys": [W(("Dinas", "fort", "caer, dinas")), W(("Emrys", "Emrys Wledig (Ambrosius)", "Emrys Wledig"))],
 "Dolforwyn": [W(("Dol", "meadow (dôl)", "dôl"), ("forwyn", "maiden", "morwyn", "from morwyn (soft mutation: m → f)", "o morwyn (treiglad meddal: m → f)"))],
 "Dryslwyn": [W(("Drys", "thorns, briars", "drysi"), ("lwyn", "grove", "llwyn", "from llwyn (soft mutation: ll → l)", "o llwyn (treiglad meddal: ll → l)"))],
 "Dinas Brân": [W(("Dinas", "fort", "caer, dinas")), W(("Brân", "Brân, or the crow", "Brân, neu’r frân"))],
 "Penmon": [W(("Pen", "end, head", "pen"), ("mon", "Môn (Anglesey)", "Môn"))],
 "Glyn y Groes": [W(("Glyn", "glen, valley", "glyn")), W(("y", "the", "y fannod")), W(("Groes", "cross", "croes", "from croes (soft mutation: c → g)", "o croes (treiglad meddal: c → g)"))],
 "Pennant Melangell": [W(("Pen", "head", "pen"), ("nant", "stream, small valley", "nant")), W(("Melangell", "Saint Melangell", "Melangell Santes"))],
 "Tomen y Mur": [W(("Tomen", "mound", "tomen")), W(("y", "the", "y fannod")), W(("Mur", "wall", "mur"))],
 "Din Lligwy": [W(("Din", "fort", "caer")), W(("Lligwy", "the Lligwy stream and township", "nant a threfgordd Lligwy"))],
 "Caer y Twr": [W(("Caer", "fort", "caer")), W(("y", "the", "y fannod")), W(("Twr", "tower (tŵr)", "tŵr"))],
 "Cytiau’r Gwyddelod": [W(("Cytiau", "huts", "cytiau"), ("’r", "the", "y fannod")), W(("Gwyddelod", "Irishmen", "Gwyddelod"))],
 "Barclodiad y Gawres": [W(("Barclodiad", "apronful", "llond barclod")), W(("y", "the", "y fannod")), W(("Gawres", "giantess", "cawres", "from cawres (soft mutation: c → g)", "o cawres (treiglad meddal: c → g)"))],
 "Carreg Samson": [W(("Carreg", "stone", "carreg")), W(("Samson", "Saint Samson", "Samson Sant"))],
 "Tretŵr": [W(("Tre", "township", "tref"), ("tŵr", "tower", "tŵr"))],
 "Tŷ Mawr Wybrnant": [W(("Tŷ", "house", "tŷ")), W(("Mawr", "big", "mawr")), W(("Wybrnant", "the valley of the Wybr stream", "cwm nant Wybr"))],
 "Penrhyn": [W(("Pen", "head, end", "pen"), ("rhyn", "point of land, promontory", "trwyn, pentir"))],
 "Penfro": [W(("Pen", "end", "pen"), ("fro", "land, region", "bro, gwlad", "from bro (soft mutation: b → f)", "o bro (treiglad meddal: b → f)"))],
 "Harlech": [W(("Har", "fair, beautiful (hardd), probably", "hardd, yn ôl pob tebyg"), ("lech", "rock, slab (llech)", "llech", "from llech (soft mutation: ll → l)", "o llech (treiglad meddal: ll → l)"))],
})

# ---------- kingdoms ----------
REALMS = {
 "powys": ("Powys", "probably from the Latin pagenses, the people of the open country", "o’r Lladin pagenses yn ôl pob tebyg, pobl y wlad agored", []),
 "deheubarth": ("Deheubarth", "the southern part (deheu + parth)", "y rhan ddeheuol (deheu + parth)", ["Deheubarth"]),
 "dyfed": ("Dyfed", "from the Demetae, the people who lived here in Roman times", "o’r Demetae, y bobl a drigai yma yng nghyfnod y Rhufeiniaid", []),
 "ceredigion": ("Ceredigion a Seisyllwg", "Ceredigion is ‘Ceredig’s land’, after Ceredig, son of Cunedda; Seisyllwg is ‘Seisyll’s land’, after Seisyll ap Clydog, who joined it to Ystrad Tywi",
                "Ceredigion yw ‘tir Ceredig’, ar ôl Ceredig fab Cunedda; Seisyllwg yw ‘tir Seisyll’, ar ôl Seisyll ap Clydog, a’i hunodd ag Ystrad Tywi", ["Ceredigion", "Seisyllwg"]),
 "gwent": ("Gwent", "from Venta, the Roman market town at Caerwent", "o Venta, y dref farchnad Rufeinig yng Nghaer-went", []),
 "glywysing": ("Glywysing a Morgannwg", "Glywysing is ‘the land of Glywys’, its first king; Morgannwg is ‘the land of Morgan’", "Glywysing yw ‘tir Glywys’, ei brenin cyntaf; Morgannwg yw ‘tir Morgan’", ["Glywysing", "Morgannwg"]),
 "brycheiniog": ("Brycheiniog", "Brychan’s land, after Brychan, its founder", "tir Brychan, ei sylfaenydd", ["Brycheiniog"]),
 "gwy-a-hafren": ("Rhwng Gwy a Hafren", "the land between the Wye and the Severn; Buellt is ‘cow pasture’ (bu + gwellt) and Gwrtheyrnion ‘the land of Gwrtheyrn’",
                  "y tir rhwng Gwy a Hafren; ‘porfa gwartheg’ yw Buellt (bu + gwellt) a ‘thir Gwrtheyrn’ yw Gwrtheyrnion", ["Rhwng Gwy a Hafren", "Buellt", "Gwrtheyrnion"]),
 "rhos": ("Rhos", "the moor, the heath", "y rhos", ["Rhos"]),
 "meirionnydd": ("Meirionnydd", "Meirion’s land, after Meirion, grandson of Cunedda", "tir Meirion, ŵyr Cunedda", ["Meirionnydd"]),
 "ergyng": ("Ergyng", "from Ariconium, the Roman town near Ross-on-Wye", "o Ariconium, y dref Rufeinig ger Rhosan ar Wy", []),
 "gododdin": ("Gododdin", "from the Votadini, the people of the Lothians in Roman times", "o’r Votadini, pobl Lothian yng nghyfnod y Rhufeiniaid", []),
 "ystrad-clud": ("Alclud ac Ystrad Clud", "Alclud is ‘the rock of the Clyde’, Dumbarton Rock; Ystrad Clud is ‘the vale of the Clyde’", "Alclud yw ‘craig Clud’, Craig Dumbarton; Ystrad Clud yw ‘dyffryn Clud’", ["Alclud", "Ystrad Clud"]),
 "efrog": ("Efrog", "from Eboracum, the Roman name of York, probably ‘the place of yews’", "o Eboracum, enw Rhufeinig Caerefrog, ‘lle’r ywen’ yn ôl pob tebyg", []),
}

_LAND_EN, _LAND_CY = "land of (an old ending that names a land after its ruler)", "tir (hen derfyniad sy’n enwi gwlad ar ôl ei rheolwr)"
PARTS.update({
 "Deheubarth": [W(("Deheu", "south, southern", "de, deheuol"), ("barth", "part, region", "parth", "from parth (soft mutation: p → b)", "o parth (treiglad meddal: p → b)"))],
 "Ceredigion": [W(("Ceredig", "Ceredig, son of Cunedda", "Ceredig fab Cunedda"), ("ion", _LAND_EN, _LAND_CY))],
 "Seisyllwg": [W(("Seisyll", "Seisyll ap Clydog, king", "Seisyll ap Clydog, brenin"), ("wg", _LAND_EN, _LAND_CY))],
 "Glywysing": [W(("Glywys", "Glywys, its first king", "Glywys, ei brenin cyntaf"), ("ing", _LAND_EN, _LAND_CY))],
 "Morgannwg": [W(("Morgan", "Morgan, king", "Morgan, brenin"), ("nwg", _LAND_EN, _LAND_CY))],
 "Brycheiniog": [W(("Brychein", "Brychan", "Brychan"), ("iog", _LAND_EN, _LAND_CY))],
 "Rhwng Gwy a Hafren": [W(("Rhwng", "between", "rhwng")), W(("Gwy", "the river Wye", "afon Gwy")), W(("a", "and", "a")), W(("Hafren", "the river Severn", "afon Hafren"))],
 "Buellt": [W(("Bu", "cattle", "gwartheg"), ("ellt", "pasture, grass (gwellt)", "porfa (gwellt)", "from gwellt (soft mutation: g → –)", "o gwellt (treiglad meddal: g → –)"))],
 "Gwrtheyrnion": [W(("Gwrtheyrn", "Gwrtheyrn (Vortigern)", "Gwrtheyrn"), ("ion", _LAND_EN, _LAND_CY))],
 "Meirionnydd": [W(("Meirion", "Meirion, grandson of Cunedda", "Meirion, ŵyr Cunedda"), ("nydd", _LAND_EN, _LAND_CY))],
 "Alclud": [W(("Al", "rock, height (allt)", "craig, allt"), ("clud", "the river Clyde (Clud)", "afon Clud"))],
 "Ystrad Clud": [W(("Ystrad", "vale", "dyffryn")), W(("Clud", "the river Clyde", "afon Clud"))],
})

# ---------- people ----------
OWN = ("his own name", "ei enw ei hun")
OWN_F = ("her own name", "ei henw ei hun")


def _own(n, she=False):
    return (n,) + (OWN_F if she else OWN)


AP = ("ap", "son of (from mab, son)", "mab (ap, o mab)")
AB = ("ab", "son of (ap, written ab before a vowel)", "mab (ab o flaen llafariad)")
FAB = ("fab", "son of", "mab", "from mab (soft mutation: m → f)", "o mab (treiglad meddal: m → f)")
FERCH = ("ferch", "daughter of", "merch", "from merch (soft mutation: m → f)", "o merch (treiglad meddal: m → f)")
_SON = {"ap": AP, "ab": AB, "fab": FAB}


def _parent(n, she, mother):
    who = ("her" if she else "his") + (" mother’s name" if mother else " father’s name")
    cy = {(False, False): "enw ei dad", (True, False): "enw ei thad", (False, True): "enw ei fam", (True, True): "enw ei mam"}[(she, mother)]
    return (n, who, cy)


def child(name, mother=False, parent_en=None, parent_cy=None):
    """'Gruffudd ap Cynan' -> (name, 'Gruffudd, son of Cynan', 'Gruffudd, mab Cynan', words). parent_en/cy: the parent's byname in words."""
    w = name.split(" ")
    i = next(k for k, x in enumerate(w) if x in ("ap", "ab", "fab", "ferch"))
    own, link, par = " ".join(w[:i]), w[i], " ".join(w[i + 1:])
    she = link == "ferch"
    rel_en, rel_cy = ("daughter" if she else "son"), ("merch" if she else "mab")
    pe = f"{par} ({parent_en})" if parent_en else par
    pc = f"{par} ({parent_cy})" if parent_cy else par
    p = _parent(par, she, mother)
    if parent_en:
        p = (par, p[1] + ": " + parent_en, p[2] + ": " + parent_cy)
    words = [W(_own(own, she)), W(FERCH if she else _SON[link]), W(p)]
    return (name, f"{own}, {rel_en} of {pe}", f"{own}, {rel_cy} {pc}", words)


def by(name, mean_en, mean_cy, *words, she=False):
    """a name with a byname: by('Hywel Dda', 'Hywel the Good', 'Hywel y Da', ('Dda', 'good', 'da', note...))"""
    first = name.split(" ")[0]
    return (name, mean_en, mean_cy, [W(_own(first, she))] + [W(x) if isinstance(x, tuple) else x for x in words])


def _m(word, base, kind="s"):
    """the note for a mutated word: _m('Fawr', 'mawr') -> ('from mawr (soft mutation: m → f)', 'o mawr (treiglad meddal: m → f)')"""
    base_l = base.lower()
    a, b = base_l[:2] if base_l[:2] in ("ll", "rh") else base_l[0], word[:2].lower() if word[:2].lower() in ("dd", "ff", "ll") else word[0].lower()
    if base_l[0] == "g" and kind == "s" and not word.lower().startswith("g"):
        b = "–"
    k = {"s": ("soft mutation", "treiglad meddal"), "a": ("aspirate mutation", "treiglad llaes")}[kind]
    return (f"from {base} ({k[0]}: {a} → {b})", f"o {base} ({k[1]}: {a} → {b})")


GREAT = ("Mawr", "the Great", "mawr")
OLD = ("Hen", "the Old", "hen")
GENEROUS = ("Hael", "the Generous", "hael")
GWLEDIG = ("Wledig", "ruler, overlord (gwledig)", "gwledig, arglwydd") + _m("Wledig", "gwledig")
WEALTHY = ("Mwynfawr", "the Wealthy (mwyn, riches + mawr, great)", "cyfoethog (mwyn + mawr)")

PEOPLE = {
 # bynames: what the second name says about the person
 "beli-mawr": by("Beli Mawr", "Beli the Great", "Beli ‘y Mawr’", GREAT),
 "coel-hen": by("Coel Hen", "Coel the Old", "Coel ‘yr Hen’", OLD),
 "dyfnwal-hen": by("Dyfnwal Hen", "Dyfnwal the Old", "Dyfnwal ‘yr Hen’", OLD),
 "llywarch-hen": by("Llywarch Hen", "Llywarch the Old", "Llywarch ‘yr Hen’", OLD),
 "morgan-hen": by("Morgan Hen", "Morgan the Old", "Morgan ‘yr Hen’", OLD),
 "macsen-wledig": by("Macsen Wledig", "Macsen (Maximus) the Overlord", "Macsen ‘y Gwledig’", GWLEDIG),
 "cunedda": by("Cunedda Wledig", "Cunedda the Overlord", "Cunedda ‘y Gwledig’", GWLEDIG),
 "emrys-wledig": by("Emrys Wledig", "Emrys (Ambrosius) the Overlord", "Emrys ‘y Gwledig’", GWLEDIG),
 "elen-luyddog": by("Elen Luyddog", "Elen of the Hosts", "Elen ‘y Lluyddog’", ("Luyddog", "of the hosts, the armies (from llu, a host)", "lluyddog (o llu)") + _m("Luyddog", "lluyddog"), she=True),
 "bran-fendigaid": ("Bendigeidfran", "Brân the Blessed", "Brân ‘y Bendigaid’",
                    [W(("Bendigeid", "blessed (bendigaid)", "bendigaid"), ("fran", "Brân, a name meaning raven", "Brân, enw sy’n golygu cigfran") + _m("fran", "brân"))]),
 "cadwallon-lawhir": by("Cadwallon Lawhir", "Cadwallon Long-Hand", "Cadwallon ‘Law Hir’", W(("Law", "hand", "llaw") + _m("Law", "llaw"), ("hir", "long", "hir"))),
 "pabo-post-prydain": by("Pabo Post Prydain", "Pabo, Pillar of Britain", "Pabo, ‘Post Prydain’", ("Post", "pillar, post", "post"), ("Prydain", "Britain", "Prydain")),
 "brochwel-ysgithrog": by("Brochwel Ysgithrog", "Brochwel of the Tusks", "Brochwel ‘Ysgithrog’", ("Ysgithrog", "tusked, with tusks like a boar (ysgithr, a tusk)", "ag ysgithrau fel baedd (ysgithr)")),
 "clydno-eidyn": by("Clydno Eidyn", "Clydno of Eidyn (Edinburgh)", "Clydno o Eidyn (Caeredin)", ("Eidyn", "Eidyn, Edinburgh", "Eidyn, Caeredin")),
 "gwyddno-garanhir": by("Gwyddno Garanhir", "Gwyddno Long-Shanks", "Gwyddno ‘Garanhir’", W(("Garan", "crane, a crane’s leg", "garan, coes crëyr"), ("hir", "long", "hir"))),
 "nudd-hael": by("Nudd Hael", "Nudd the Generous, one of the Three Generous Men of Britain", "Nudd ‘Hael’, un o Dri Hael Ynys Prydain", GENEROUS),
 "mordaf-hael": by("Mordaf Hael", "Mordaf the Generous, one of the Three Generous Men of Britain", "Mordaf ‘Hael’, un o Dri Hael Ynys Prydain", GENEROUS),
 "rhydderch-hael": by("Rhydderch Hael", "Rhydderch the Generous, one of the Three Generous Men of Britain", "Rhydderch ‘Hael’, un o Dri Hael Ynys Prydain", GENEROUS),
 "elidir-mwynfawr": by("Elidir Mwynfawr", "Elidir the Wealthy", "Elidir ‘Mwynfawr’", WEALTHY),
 "mynyddog-mwynfawr": by("Mynyddog Mwynfawr", "Mynyddog the Wealthy", "Mynyddog ‘Mwynfawr’", WEALTHY),
 "morgan-mwynfawr": by("Morgan Mwynfawr", "Morgan the Wealthy", "Morgan ‘Mwynfawr’", WEALTHY),
 "eliffer-gosgorddfawr": by("Eliffer Gosgorddfawr", "Eliffer of the Great Warband", "Eliffer ‘Gosgorddfawr’", W(("Gosgordd", "warband, retinue", "gosgordd"), ("fawr", "great", "mawr") + _m("fawr", "mawr"))),
 "talhaearn": by("Talhaearn Tad Awen", "Talhaearn, Father of the Muse", "Talhaearn, ‘Tad Awen’", ("Tad", "father", "tad"), ("Awen", "the muse, poetic gift", "awen")),
 "dunod-fawr": by("Dunod Fawr", "Dunod the Great", "Dunod ‘Fawr’", ("Fawr", "the Great", "mawr") + _m("Fawr", "mawr")),
 "cynan-garwyn": by("Cynan Garwyn", "Cynan of the White Chariot, as it is usually read (car + gwyn)", "Cynan ‘Garwyn’, y cerbyd gwyn yn ôl y darlleniad arferol (car + gwyn)",
                    W(("Gar", "chariot (car)", "car, cerbyd") + _m("Gar", "car"), ("wyn", "white", "gwyn") + _m("wyn", "gwyn"))),
 "uthr-bendragon": by("Uthr Bendragon", "Uthr, Chief of Warriors", "Uthr ‘Pendragon’", W(("Ben", "head, chief (pen)", "pen") + _m("Ben", "pen"), ("dragon", "dragon, the old word for a war leader", "draig, hen air am bennaeth rhyfel"))),
 "caradog-freichfras": by("Caradog Freichfras", "Caradog Strong-Arm", "Caradog ‘Freichfras’", W(("Freich", "arm", "braich") + _m("Freich", "braich"), ("fras", "strong, thick (bras)", "bras") + _m("fras", "bras"))),
 "tegau-eurfron": by("Tegau Eurfron", "Tegau Gold-Breast", "Tegau ‘Eurfron’", W(("Eur", "gold (aur)", "aur"), ("fron", "breast", "bron") + _m("fron", "bron")), she=True),
 "glewlwyd": by("Glewlwyd Gafaelfawr", "Glewlwyd Mighty-Grasp", "Glewlwyd ‘Gafaelfawr’", W(("Gafael", "grasp, grip", "gafael"), ("fawr", "mighty, great", "mawr") + _m("fawr", "mawr"))),
 "gwrhyr": by("Gwrhyr Gwalstawd Ieithoedd", "Gwrhyr, Interpreter of Languages", "Gwrhyr, ‘Gwalstawd Ieithoedd’", ("Gwalstawd", "interpreter", "cyfieithydd"), ("Ieithoedd", "languages", "ieithoedd")),
 "ysbaddaden": by("Ysbaddaden Bencawr", "Ysbaddaden, Chief of Giants", "Ysbaddaden ‘Pencawr’", W(("Ben", "head, chief (pen)", "pen") + _m("Ben", "pen"), ("cawr", "giant", "cawr"))),
 "lleu": ("Lleu Llaw Gyffes", "Lleu of the Skilful Hand", "Lleu ‘Llaw Gyffes’",
          [W(("Lleu", "light, the bright one", "goleuni, yr un disglair")), W(("Llaw", "hand", "llaw")), W(("Gyffes", "skilful, steady (cyffes)", "medrus, sicr (cyffes)") + _m("Gyffes", "cyffes"))]),
 "dylan-ail-don": by("Dylan Eil Ton", "Dylan, Son of the Wave", "Dylan ‘Eil Ton’", ("Eil", "son, heir (an old word)", "mab, etifedd (hen air)"), ("Ton", "wave", "ton")),
 "blodeuwedd": ("Blodeuwedd", "flower-face: she was made from flowers", "wyneb o flodau: fe’i gwnaed o flodau",
                [W(("Blodeu", "flowers (blodau)", "blodau"), ("wedd", "face, form (gwedd)", "gwedd") + _m("wedd", "gwedd"))]),
 "gronw-pebr": by("Gronw Pebr", "Gronw the Radiant", "Gronw ‘Pebr’", ("Pebr", "radiant, shining", "disglair")),
 "teyrnon": by("Teyrnon Twrf Liant", "Teyrnon of the Roaring Sea", "Teyrnon ‘Twrf Lliant’", ("Twrf", "roar, tumult", "twrf, twrw"), ("Liant", "flood, sea (lliant)", "lli, môr (lliant)") + _m("Liant", "lliant")),
 "cadwaladr": by("Cadwaladr Fendigaid", "Cadwaladr the Blessed", "Cadwaladr ‘Fendigaid’", ("Fendigaid", "blessed", "bendigaid") + _m("Fendigaid", "bendigaid")),
 "merfyn-frych": by("Merfyn Frych", "Merfyn the Freckled", "Merfyn ‘Frych’", ("Frych", "freckled", "brych") + _m("Frych", "brych")),
 "rhodri-mawr": by("Rhodri Mawr", "Rhodri the Great", "Rhodri ‘Mawr’", GREAT),
 "llywelyn-fawr": by("Llywelyn Fawr", "Llywelyn the Great", "Llywelyn ‘Fawr’", ("Fawr", "the Great", "mawr") + _m("Fawr", "mawr")),
 "hywel-dda": by("Hywel Dda", "Hywel the Good", "Hywel ‘Dda’", ("Dda", "the Good", "da") + _m("Dda", "da")),
 "idwal-foel": by("Idwal Foel", "Idwal the Bald", "Idwal ‘Foel’", ("Foel", "bald", "moel") + _m("Foel", "moel")),
 "owain-foel": by("Owain Foel", "Owain the Bald", "Owain ‘Foel’", ("Foel", "bald", "moel") + _m("Foel", "moel")),
 "meilyr-brydydd": by("Meilyr Brydydd", "Meilyr the Poet", "Meilyr ‘Brydydd’", ("Brydydd", "poet", "prydydd") + _m("Brydydd", "prydydd")),
 "cynddelw": by("Cynddelw Brydydd Mawr", "Cynddelw the Great Poet", "Cynddelw ‘Brydydd Mawr’", ("Brydydd", "poet", "prydydd") + _m("Brydydd", "prydydd"), ("Mawr", "great", "mawr")),
 "ednyfed-fychan": by("Ednyfed Fychan", "Ednyfed the Younger", "Ednyfed ‘Fychan’", ("Fychan", "the younger, the little (bychan)", "bychan, yr ieuengaf") + _m("Fychan", "bychan")),
 "iolo-goch": by("Iolo Goch", "Iolo the Red", "Iolo ‘Goch’", ("Goch", "red, red-haired", "coch") + _m("Goch", "coch")),
 "owain-lawgoch": by("Owain Lawgoch", "Owain of the Red Hand", "Owain ‘Lawgoch’", W(("Law", "hand", "llaw") + _m("Law", "llaw"), ("goch", "red", "coch") + _m("goch", "coch"))),
 "hywel-y-fwyall": ("Hywel y Fwyall", "Hywel of the Axe, for the battleaxe he wielded at Poitiers", "Hywel y Fwyall, am y fwyall a ddefnyddiodd yn Poitiers",
                    [W(_own("Hywel")), W(("y", "the", "y fannod")), W(("Fwyall", "axe", "bwyall") + _m("Fwyall", "bwyall"))]),
 "gerallt-gymro": by("Gerallt Gymro", "Gerald the Welshman", "Gerallt ‘Gymro’", ("Gymro", "Welshman", "Cymro") + _m("Gymro", "Cymro")),
 "maelgwn-gwynedd": by("Maelgwn Gwynedd", "Maelgwn of Gwynedd, its king", "Maelgwn o Wynedd, ei brenin", ("Gwynedd", "his kingdom", "ei deyrnas")),
 "owain-gwynedd": by("Owain Gwynedd", "Owain of Gwynedd, its king", "Owain o Wynedd, ei brenin", ("Gwynedd", "his kingdom", "ei deyrnas")),
 "owain-cyfeiliog": by("Owain Cyfeiliog", "Owain of Cyfeiliog, the commote he was given to rule", "Owain o Gyfeiliog, y cwmwd a roddwyd iddo", ("Cyfeiliog", "the commote he ruled", "y cwmwd a reolai")),
 "brychan": by("Brychan Brycheiniog", "Brychan of Brycheiniog, the kingdom named after him", "Brychan o Frycheiniog, y deyrnas a enwyd ar ei ôl", ("Brycheiniog", "his kingdom, ‘Brychan’s land’", "ei deyrnas, ‘tir Brychan’")),
 "urien-rheged": by("Urien Rheged", "Urien of Rheged, its king", "Urien o Reged, ei brenin", ("Rheged", "his kingdom in the Old North", "ei deyrnas yn yr Hen Ogledd")),
 "caw-o-brydyn": by("Caw o Brydyn", "Caw of Prydyn, the land of the Picts", "Caw o Brydyn, gwlad y Pictiaid", ("o", "of, from", "o"), ("Brydyn", "Prydyn, the land of the Picts", "Prydyn, gwlad y Pictiaid") + _m("Brydyn", "Prydyn")),
 "owain-glyndwr": by("Owain Glyndŵr", "Owain of Glyndyfrdwy, his lordship in the valley of the Dee", "Owain o Lyndyfrdwy, ei arglwyddiaeth yn nyffryn Dyfrdwy",
                     ("Glyndŵr", "Glyndyfrdwy, the glen of the Dee (glyn + Dyfrdwy)", "Glyndyfrdwy, glyn Dyfrdwy")),
 "catrin-glyndwr": by("Catrin Glyndŵr", "Catrin, daughter of Owain Glyndŵr", "Catrin, merch Owain Glyndŵr", ("Glyndŵr", "her father, Owain Glyndŵr", "ei thad, Owain Glyndŵr"), she=True),
 "lewys-glyn-cothi": by("Lewys Glyn Cothi", "Lewys of Glyn Cothi, the valley of the Cothi", "Lewys o Lyn Cothi", ("Glyn", "glen, valley", "glyn"), ("Cothi", "the river Cothi", "afon Cothi")),
 "gwerful-mechain": by("Gwerful Mechain", "Gwerful of Mechain, an old cantref of Powys", "Gwerful o Fechain, hen gantref ym Mhowys", ("Mechain", "her home, a cantref of Powys", "ei chartref, cantref ym Mhowys"), she=True),
 "guto-r-glyn": ("Guto’r Glyn", "Guto of the Glen (Guto is a pet form of Gruffudd)", "Guto o’r Glyn (ffurf anwes ar Gruffudd yw Guto)",
                 [W(("Guto", "his own name, a pet form of Gruffudd", "ei enw ei hun, ffurf anwes ar Gruffudd"), ("’r", "the", "y fannod")), W(("Glyn", "glen, valley", "glyn"))]),
 "twm-or-nant": ("Twm o’r Nant", "Tom of the Valley", "Twm o’r Nant",
                 [W(("Twm", "Tom, his own name", "Twm, ei enw ei hun")), W(("o", "of, from", "o"), ("’r", "the", "y fannod")), W(("Nant", "stream, small valley", "nant"))]),
 "iolo-morganwg": by("Iolo Morganwg", "Iolo of Glamorgan (Iolo is a pet form of Iorwerth, the Welsh for his name, Edward)", "Iolo o Forgannwg (ffurf anwes ar Iorwerth yw Iolo)",
                     ("Morganwg", "Morgannwg, Glamorgan, his home", "Morgannwg, ei fro")),
 "bardd-y-brenin": ("Bardd y Brenin", "the King’s Bard: Edward Jones was harpist to the Prince of Wales, later King George IV", "telynor Tywysog Cymru, Siôr IV wedyn, oedd Edward Jones",
                    [W(("Bardd", "bard, poet", "bardd")), W(("y", "the", "y fannod")), W(("Brenin", "king", "brenin"))]),
 "barti-ddu": by("Barti Ddu", "Black Bart (Barti, Bartholomew)", "Barti ‘Ddu’", ("Ddu", "black", "du") + _m("Ddu", "du")),
 "parri-ddall": by("Parri Ddall", "Blind Parry: the great harpist John Parry, who was blind from birth", "John Parry, y telynor mawr, a oedd yn ddall o’i eni", ("Ddall", "blind", "dall") + _m("Ddall", "dall")),
 "ieuan-fardd": by("Ieuan Fardd", "Ieuan the Poet (Ieuan is Evan)", "Ieuan ‘Fardd’", ("Fardd", "poet, bard", "bardd") + _m("Fardd", "bardd")),
 "owain-myfyr": by("Owain Myfyr", "Owain of Myfyr, from Llanfihangel Glyn Myfyr, where he was born", "Owain o Fyfyr, o Lanfihangel Glyn Myfyr, lle y’i ganed", ("Myfyr", "Glyn Myfyr, his home valley", "Glyn Myfyr, ei fro")),
 "lewsyn-yr-heliwr": ("Lewsyn yr Heliwr", "Lewis the Huntsman", "Lewsyn yr Heliwr",
                      [W(("Lewsyn", "Lewis, his own name", "Lewis, ei enw ei hun")), W(("yr", "the", "y fannod")), W(("Heliwr", "huntsman", "heliwr"))]),
 "dic-aberdaron": ("Dic Aberdaron", "Dick of Aberdaron, the place he came from", "Dic o Aberdaron, ei fro",
                   [W(("Dic", "Dick (Richard), his own name", "Dic (Richard), ei enw ei hun")), W(("Aber", "river mouth", "ceg afon"), ("daron", "the river Daron", "afon Daron"))]),
 "dic-penderyn": ("Dic Penderyn", "Dick of Penderyn, the cottage at Aberafan where he was born", "Dic o Benderyn, y bwthyn yn Aberafan lle y’i ganed", [W(("Dic", "Dick (Richard), his own name", "Dic (Richard), ei enw ei hun")), W(("Penderyn", "the cottage where he was born", "y bwthyn lle y’i ganed"))]),
 "twm-carnabwth": ("Twm Carnabwth", "Tom of Carnabwth, his cottage", "Twm o Garnabwth, ei fwthyn", [W(("Twm", "Tom, his own name", "Twm, ei enw ei hun")), W(("Carnabwth", "his cottage near Mynachlog-ddu", "ei fwthyn ger Mynachlog-ddu"))]),
 "hedd-wyn": ("Hedd Wyn", "blessed peace (hedd + gwyn), the bardic name of Ellis Humphrey Evans", "hedd gwyn, enw barddol Ellis Humphrey Evans",
              [W(("Hedd", "peace", "hedd")), W(("Wyn", "white, blessed", "gwyn") + _m("Wyn", "gwyn"))]),
 "gwenallt": ("Gwenallt", "his birthplace, Alltwen, turned round: the bardic name of David James Jones", "ei fan geni, Alltwen, wedi’i throi: enw barddol David James Jones",
              [W(("Gwen", "white", "gwen"), ("allt", "hillside", "allt"))]),
 "islwyn": ("Islwyn", "from Mynyddislwyn, the parish where William Thomas was born", "o Fynyddislwyn, y plwyf lle ganed William Thomas", []),
 "ceiriog": ("Ceiriog", "from the Ceiriog valley, home of John Ceiriog Hughes", "o Ddyffryn Ceiriog, bro John Ceiriog Hughes", []),
 "cranogwen": ("Cranogwen", "from Llangrannog, home of Sarah Jane Rees", "o Langrannog, bro Sarah Jane Rees", []),
 "tegid": ("Tegid", "from Llyn Tegid, the lake at Bala, home of John Jones", "o Lyn Tegid ger y Bala, bro John Jones", []),
 "caradog-griffith-rhys-jones": ("Caradog", "the bardic name of Griffith Rhys Jones, after Caradog (Caratacus), who stood against Rome", "enw barddol Griffith Rhys Jones, ar ôl Caradog a safodd yn erbyn Rhufain", []),
 "mered": ("Merêd", "a pet form of Meredydd, his own name", "ffurf anwes ar Meredydd, ei enw ei hun", []),
 # names that are words
 "taliesin": ("Taliesin", "shining brow (tâl + iesin)", "tâl disglair (tâl + iesin)", [W(("Tal", "brow, forehead (tâl)", "tâl"), ("iesin", "shining, radiant", "disglair"))]),
 "olwen": ("Olwen", "white track: four white clovers sprang up wherever she trod", "ôl gwyn: tyfai pedair meillionen wen lle bynnag y troediai",
           [W(("Ol", "track, footprint (ôl)", "ôl"), ("wen", "white", "gwen") + _m("wen", "gwen"))]),
 "pwyll": ("Pwyll", "wisdom, good sense", "doethineb, synnwyr", []),
 "pryderi": ("Pryderi", "care, worry: named from the first words of his mother Rhiannon when he was found", "pryder: fe’i henwyd o eiriau cyntaf ei fam Rhiannon pan gafwyd ef", []),
 "rhiannon": ("Rhiannon", "probably ‘great queen’, from the old Brittonic Rigantona", "‘brenhines fawr’ yn ôl pob tebyg, o’r Frythoneg Rigantona", []),
 "arianrhod": ("Arianrhod ferch Dôn", "Arianrhod, ‘silver wheel’, daughter of Dôn", "Arianrhod, ‘rhod arian’, merch Dôn",
               [W(("Arian", "silver", "arian"), ("rhod", "wheel", "rhod")), W(FERCH), W(_parent("Dôn", True, True))]),
 "mabon": ("Mabon fab Modron", "the Son, son of the Mother (from the old names Maponos and Matrona)", "y Mab, mab y Fam (o’r hen enwau Maponos a Matrona)",
           [W(("Mabon", "son, the young one (Maponos)", "mab, yr ieuanc (Maponos)")), W(FAB), W(("Modron", "mother (Matrona); his mother’s name", "mam (Matrona); enw ei fam"))]),
 "buddug": ("Buddug", "victory, the Welsh form of Boudica", "buddugoliaeth, ffurf Gymraeg Boudica", []),
 "culhwch": ("Culhwch", "pig-run: the tale says he was born in a pig run (cul + hwch)", "twlc hwch: dywed y chwedl iddo gael ei eni mewn twlc (cul + hwch)",
             [W(("Cul", "narrow place, run", "lle cul"), ("hwch", "sow, pig", "hwch"))]),
 "rhys-gwilym-ap-tudur": ("Rhys a Gwilym ap Tudur", "Rhys and Gwilym, sons of Tudur", "Rhys a Gwilym, meibion Tudur",
                          [W(("Rhys", "the elder brother’s name", "enw’r brawd hŷn")), W(("a", "and", "a")), W(("Gwilym", "the younger brother’s name", "enw’r brawd iau")), W(AP), W(("Tudur", "their father’s name", "enw eu tad"))]),
}

# sons and daughters: "X ap Y" says whose child X was
_KIDS = {
 "caswallon": ("Caswallon fab Beli", 0, "Beli the Great", "Beli Mawr"), "lludd": ("Lludd fab Beli",), "llefelys": ("Llefelys fab Beli",),
 "branwen": ("Branwen ferch Llŷr",), "manawydan": ("Manawydan fab Llŷr",), "math": ("Math fab Mathonwy",),
 "gwydion": ("Gwydion fab Dôn", 1), "gilfaethwy": ("Gilfaethwy fab Dôn", 1), "goewin": ("Goewin ferch Pebin",), "llwyd-fab-cil-coed": ("Llwyd fab Cil Coed",),
 "rhun-ap-maelgwn": ("Rhun ap Maelgwn", 0, "Maelgwn Gwynedd", "Maelgwn Gwynedd"), "gwenddolau": ("Gwenddolau ap Ceidio",), "geraint-fab-erbin": ("Geraint fab Erbin",),
 "elffin": ("Elffin ap Gwyddno", 0, "Gwyddno Garanhir", "Gwyddno Garanhir"), "cynon-ap-clydno": ("Cynon fab Clydno", 0, "Clydno Eidyn", "Clydno Eidyn"),
 "tewdrig": ("Tewdrig ap Llywarch",), "ceredig-ap-gwallog": ("Ceredig ap Gwallog",), "owain-ab-urien": ("Owain ab Urien", 0, "Urien Rheged", "Urien Rheged"),
 "gwallog": ("Gwallog ap Lleënog",), "cadwallon": ("Cadwallon ap Cadfan",), "owain-ap-beli": ("Owain ap Beli",), "meurig-ap-tewdrig": ("Meurig ap Tewdrig",),
 "rhun-ab-urien": ("Rhun ab Urien", 0, "Urien Rheged", "Urien Rheged"), "madog-ap-uthr": ("Madog ab Uthr", 0, "Uthr Bendragon", "Uthr Bendragon"),
 "eliwlod": ("Eliwlod ap Madog",), "llacheu": ("Llacheu fab Arthur",), "amr": ("Amr fab Arthur",), "gwydre": ("Gwydre fab Arthur",),
 "gwalchmai": ("Gwalchmai fab Gwyar", 1), "cai": ("Cai fab Cynyr",), "bedwyr": ("Bedwyr fab Pedrog",), "menw": ("Menw fab Teirgwaedd",),
 "peredur": ("Peredur fab Efrog",), "enid": ("Enid ferch Ynywl",), "gwyn-ap-nudd": ("Gwyn ap Nudd",), "elisedd": ("Elisedd ap Gwylog",),
 "cyngen": ("Cyngen ap Cadell",), "arthgal": ("Arthgal ap Dyfnwal",), "cadell-ap-rhodri": ("Cadell ap Rhodri", 0, "Rhodri the Great", "Rhodri Mawr"),
 "anarawd": ("Anarawd ap Rhodri", 0, "Rhodri the Great", "Rhodri Mawr"), "owain-ap-hywel": ("Owain ap Hywel Dda", 0, "Hywel the Good", "Hywel y Da"),
 "maredudd-ab-owain": ("Maredudd ab Owain",), "llywelyn-ap-seisyll": ("Llywelyn ap Seisyll",), "gruffudd-ap-llywelyn": ("Gruffudd ap Llywelyn",),
 "bleddyn-ap-cynfyn": ("Bleddyn ap Cynfyn",), "rhys-ap-tewdwr": ("Rhys ap Tewdwr",), "iestyn-ap-gwrgant": ("Iestyn ap Gwrgant",),
 "gruffudd-ap-cynan": ("Gruffudd ap Cynan",), "ieuan-ap-sulien": ("Ieuan ap Sulien",), "nest": ("Nest ferch Rhys",), "gruffudd-ap-rhys": ("Gruffudd ap Rhys",),
 "gwenllian": ("Gwenllian ferch Gruffydd",), "madog-ap-maredudd": ("Madog ap Maredudd",),
 "hywel-ab-owain": ("Hywel ab Owain Gwynedd", 0, "Owain of Gwynedd", "Owain o Wynedd"), "madog": ("Madog ab Owain Gwynedd", 0, "Owain of Gwynedd", "Owain o Wynedd"),
 "maelgwn-ap-rhys": ("Maelgwn ap Rhys", 0, "the Lord Rhys", "yr Arglwydd Rhys"), "gwenwynwyn": ("Gwenwynwyn ab Owain", 0, "Owain Cyfeiliog", "Owain Cyfeiliog"),
 "madog-ap-gruffudd-maelor": ("Madog ap Gruffudd Maelor", 0, "Gruffudd of Maelor", "Gruffudd o Faelor"),
 "gruffudd-ap-llywelyn-fawr": ("Gruffudd ap Llywelyn Fawr", 0, "Llywelyn the Great", "Llywelyn Fawr"),
 "dafydd-ap-llywelyn": ("Dafydd ap Llywelyn", 0, "Llywelyn the Great", "Llywelyn Fawr"), "llywelyn-ap-gruffudd": ("Llywelyn ap Gruffudd",),
 "dafydd-ap-gruffudd": ("Dafydd ap Gruffudd",), "gwenllian-ferch-llywelyn": ("Gwenllian ferch Llywelyn", 0, "Llywelyn ap Gruffudd, the last prince", "Llywelyn ap Gruffudd, y tywysog olaf"),
 "madog-ap-llywelyn": ("Madog ap Llywelyn",), "dafydd-ap-gwilym": ("Dafydd ap Gwilym",), "hopcyn-ap-tomos": ("Hopcyn ap Tomos",),
 "rhydderch-ab-ieuan-llwyd": ("Rhydderch ab Ieuan Llwyd", 0, "Ieuan the Grey", "Ieuan Llwyd"),
 "llywelyn-ap-gruffudd-fychan": ("Llywelyn ap Gruffudd Fychan", 0, "Gruffudd the Younger", "Gruffudd Fychan"), "dafydd-ab-edmwnd": ("Dafydd ab Edmwnd",),
 "richard-amerike": ("Richard ap Meurig",), "rhys-ap-thomas": ("Rhys ap Thomas",), "john-ap-john": ("John ap John",), "marged-ferch-ifan": ("Marged ferch Ifan",),
 "ifan-ab-owen-edwards": ("Ifan ab Owen Edwards", 0, "O. M. Edwards", "O. M. Edwards"),
}
for _slug, _x in _KIDS.items():
    PEOPLE[_slug] = child(_x[0], bool(_x[1]) if len(_x) > 1 else False, *(_x[2:4] if len(_x) > 2 else ()))

PEOPLE["gruffudd-ab-yr-ynad-coch"] = ("Gruffudd ab yr Ynad Coch", "Gruffudd, son of the Red Judge", "Gruffudd, mab yr Ynad Coch",
                                       [W(_own("Gruffudd")), W(AB), W(("yr", "the", "y fannod")), W(("Ynad", "judge (a judge of the Welsh law)", "barnwr (yng nghyfraith Hywel)")), W(("Coch", "red", "coch"))])
PEOPLE["hywel-fychan"] = ("Hywel Fychan ap Hywel Goch", "Hywel the Younger, son of Hywel the Red", "Hywel Fychan, mab Hywel Goch",
                          [W(_own("Hywel")), W(("Fychan", "the younger (bychan)", "bychan, yr ieuengaf") + _m("Fychan", "bychan")), W(AP),
                           W(("Hywel", "his father’s name", "enw ei dad")), W(("Goch", "the red", "coch") + _m("Goch", "coch"))])
