"""Ten-minute top-ups, batch n0212a (2 December 2026): Rhodri Mawr (with his wife Angharad ferch Meurig and how
Seisyllwg came to his line), Maredudd ransoms his people (AD 989), Dewi Sant, and the Book of Taliesin. Read from
J. E. Lloyd's History of Wales vol. I (1911), A. W. Wade-Evans's Life of St David (1923), W. F. Skene's Four Ancient
Books of Wales vol. I (1868), the Dictionary of Welsh Biography, Amgueddfa Cymru and Current Archaeology."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLOYDT = "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I"
_LLOYDBY = ("Sir John Edward Lloyd, Longmans, Green and Co., 1911", "Syr John Edward Lloyd, Longmans, Green and Co., 1911")
_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_SKENE1 = "https://archive.org/details/fourancientbooks01skenuoft"
_SKENEBY = ("W. F. Skene, Edmonston and Douglas, Edinburgh, 1868", "W. F. Skene, Edmonston and Douglas, Caeredin, 1868")
_WADE = "https://archive.org/details/MN5136ucmf_5"
_WADEBY = ("A. W. Wade-Evans (trans.), SPCK, London, 1923", "A. W. Wade-Evans (cyf.), SPCK, Llundain, 1923")

# ---------------------------------------------------------------- Rhodri Mawr
_c("n0212a-lloyd-ceredigion", ("Lloyd, 1911", "Lloyd, 1911"), _LLOYDT + ", chapter VII, pp. 256–257 (Ceredigion)", _LLOYDBY,
   ("Ieuan ap Sulien of Llanbadarn, about 1090, gives the bounds of Ceredigion: lofty mountains to the east, the ocean "
    "to the west, broad rivers north and south; for some 400 years, if the royal pedigree is trusted, it was ruled by "
    "the descendants of Ceredig; Seisyll, king about 730, added the three cantrefs of Ystrad Tywi, the whole being known "
    "from its founder as Seisyllwg; the death of his son Arthen is chronicled in 807 (‘Arthgen rex cereticiaun "
    "moritur’); the last of the line was Gwgon ap Meurig, a great-grandson of Arthen, drowned about 871; his sister "
    "Angharad was married to Rhodri the Great, ‘and it was thus, no doubt, that Seisyllwg became incorporated with "
    "Gwynedd and Powys in one realm’; Ceredigion is always spoken of as a land of four cantrefs and ten commotes; "
    "Penweddig, bounded by the Ystwyth, held three commotes, Geneu’r Glyn lying north of the Clarach.",
    "Mae Ieuan ap Sulien o Lanbadarn, tua 1090, yn rhoi ffiniau Ceredigion: mynyddoedd uchel i’r dwyrain, y cefnfor i’r "
    "gorllewin, afonydd llydan i’r gogledd a’r de; am ryw 400 mlynedd, os gellir ymddiried yn yr ach frenhinol, fe’i "
    "rheolwyd gan ddisgynyddion Ceredig; ychwanegodd Seisyll, brenin tua 730, dri chantref Ystrad Tywi, a galwyd y cyfan "
    "ar enw ei sylfaenydd yn Seisyllwg; cofnodir marwolaeth ei fab Arthen yn 807 (‘Arthgen rex cereticiaun moritur’); "
    "olaf y llinach oedd Gwgon ap Meurig, gor-ŵyr i Arthen, a foddwyd tua 871; roedd ei chwaer Angharad yn briod â Rhodri "
    "Fawr, ac felly, heb os, yr unwyd Seisyllwg â Gwynedd a Phowys yn un deyrnas; soniwyd erioed am Geredigion fel gwlad "
    "pedwar cantref a deg cwmwd; roedd tri chwmwd ym Mhenweddig, a ffiniai â’r Ystwyth, a Genau’r Glyn i’r gogledd o’r "
    "Clarach."),
   _LLOYD1)

_c("n0212a-lloyd-rhodri", ("Lloyd, 1911", "Lloyd, 1911"), _LLOYDT + ", chapter X, ‘The Age of the Sea-Rovers’, pp. 323–326", _LLOYDBY,
   ("On the death of Hywel ap Rhodri Molwynog in 825 the direct male line of Maelgwn Gwynedd appears to have ended; Merfyn "
    "Frych, descended from Llywarch Hen, whose father Gwriad had married a daughter of Cynan ap Rhodri, took the throne; "
    "bardic tradition says he came ‘o dir manaw’; the discovery in 1896 on the Isle of Man of a ninth-century inscription "
    "‘Crux Guriat’ ‘undoubtedly strengthens the case for the insular origin of Merfyn’; he married Nest, daughter of "
    "Cadell ap Brochwel, and held power nineteen years; in 830 Egbert and in 853 Æthelwulf led armies against the Welsh, "
    "chiefly at the expense of Powys; three sons of Cyngen are named in Harl. MS. 3859 but do not appear as kings; "
    "Seisyllwg was added soon after Gwgon was drowned (Harl. MS. 3859, s.a. 871); ‘Rhodri’s marriage to Angharad, the dead "
    "king’s sister, while it gave him no sort of legal claim to the province, made it easy for him to intervene and "
    "invested his sons with rights there which would be more generally recognised’; at his death Rhodri held the whole of "
    "North Wales and such of the South as lay outside Dyfed, Brycheiniog, Gwent and Glywysing.",
    "Ar farwolaeth Hywel ap Rhodri Molwynog yn 825 ymddengys i linach wrywaidd uniongyrchol Maelgwn Gwynedd ddod i ben; "
    "cymerodd Merfyn Frych yr orsedd, disgynnydd i Lywarch Hen y priododd ei dad Gwriad ferch i Gynan ap Rhodri; dywed "
    "traddodiad y beirdd iddo ddod ‘o dir manaw’; mae darganfod yn 1896 ar Ynys Manaw arysgrif o’r nawfed ganrif, ‘Crux "
    "Guriat’, yn ddi-os yn cryfhau’r achos mai o’r ynys y daeth Merfyn; priododd Nest, merch Cadell ap Brochwel, a daliodd "
    "rym am bedair blynedd ar bymtheg; yn 830 arweiniodd Egbert ac yn 853 Æthelwulf fyddinoedd yn erbyn y Cymry, yn bennaf "
    "ar draul Powys; enwir tri mab i Gyngen yn Harl. MS. 3859 ond nid ymddangosant fel brenhinoedd; ychwanegwyd Seisyllwg yn "
    "fuan wedi boddi Gwgon (Harl. MS. 3859, dan 871); er na roddodd priodas Rhodri ag Angharad, chwaer y brenin marw, "
    "unrhyw hawl gyfreithiol iddo ar y dalaith, fe’i gwnaeth yn hawdd iddo ymyrryd a rhoi hawliau yno i’w feibion a "
    "fyddai’n cael eu cydnabod yn fwy cyffredinol; ar ei farwolaeth daliai Rhodri holl Ogledd Cymru a chymaint o’r De ag a "
    "oedd y tu allan i Ddyfed, Brycheiniog, Gwent a Glywysing."),
   _LLOYD1)

_c("n0212a-lloyd-sons", ("Lloyd, 1911", "Lloyd, 1911"), _LLOYDT + ", chapter X, pp. 326–334 (the sons of Rhodri; Hywel Dda)", _LLOYDBY,
   ("Six sons were left by Rhodri; only Anarawd, Cadell and Merfyn are named in contemporary records, and Jesus Coll. MS. "
    "20 gives the other three as ‘Aidan, Meuruc, Morgant’; Anarawd as eldest held Anglesey and the adjacent parts of "
    "Gwynedd, and an editor of Nennius writing in 912 calls him king of Môn ‘qui regit modo regnum Wenedotiae’; Cadell most "
    "probably had a substantial domain in South Wales, where his descendants ruled for many generations; nothing is "
    "recorded of Merfyn but his death; Asser, their contemporary, shows them working strenuously together; in Dyfed "
    "Hyfaidd ap Bledri dreaded the new lords of Seisyllwg, in Brycheiniog Elise ap Tewdwr feared for his crown, and the "
    "kings of Glywysing and Gwent placed themselves under Alfred; Asser, c. 80, written in 893, is ‘a most valuable "
    "account of Welsh politics’; Hywel son of Cadell married Elen, daughter of Llywarch ap Hyfaidd (died 904), the last "
    "of the old line of Dyfed; when Clydog died two years after 918 Hywel obtained the whole of Seisyllwg, ‘united to "
    "Dyfed, it formed the kingdom of Deheubarth’, from the Dovey to the Tawe.",
    "Gadawodd Rhodri chwe mab; dim ond Anarawd, Cadell a Merfyn a enwir mewn cofnodion cyfoes, ac mae llawysgrif Coleg "
    "Iesu 20 yn rhoi’r tri arall fel ‘Aidan, Meuruc, Morgant’; fel yr hynaf daliai Anarawd Fôn a’r rhannau cyfagos o "
    "Wynedd, ac mae golygydd i Nennius yn ysgrifennu yn 912 yn ei alw’n frenin Môn ‘qui regit modo regnum Wenedotiae’; yn "
    "ôl pob tebyg roedd gan Gadell diriogaeth sylweddol yn y De, lle bu ei ddisgynyddion yn rheoli am genedlaethau lawer; "
    "ni chofnodir dim am Ferfyn ond ei farwolaeth; mae Asser, eu cyfoeswr, yn eu dangos yn cydweithio’n egnïol; yn Nyfed "
    "ofnai Hyfaidd ap Bledri arglwyddi newydd Seisyllwg, ym Mrycheiniog ofnai Elise ap Tewdwr am ei goron, ac aeth "
    "brenhinoedd Glywysing a Gwent dan nawdd Alfred; mae Asser, pen. 80, a ysgrifennwyd yn 893, yn ‘hanes gwerthfawr "
    "iawn o wleidyddiaeth Cymru’; priododd Hywel fab Cadell ag Elen, merch Llywarch ap Hyfaidd (bu farw 904), olaf hen "
    "linach Dyfed; pan fu farw Clydog ddwy flynedd wedi 918 cafodd Hywel y cyfan o Seisyllwg, ac wedi’i huno â Dyfed "
    "ffurfiodd deyrnas Deheubarth, o’r Ddyfi i’r Tawe."),
   _LLOYD1)

ADD["person:rhodri-mawr"] = dict(
    en=[
        "## Angharad Ferch Meurig and the House of Ceredig",
        "The marriage that made Rhodri master of the south-west began with a royal house older than his own. Ceredigion, the land between the mountains and the sea, with the Dyfi to the north and the Teifi to the south, had been ruled by the descendants of Ceredig for some four hundred years, if the old royal pedigree is to be trusted. Ieuan ap Sulien of Llanbadarn, writing in about 1090, described its borders in just that way: lofty mountains to the east, the ocean to the west, and broad rivers to the north and the south.[[cite:n0212a-lloyd-ceredigion]]",
        "!! holy-llanbadarn",
        "In about AD 730 a king of that line named Seisyll set out to win more land, and he added to Ceredigion the three cantrefs of Ystrad Tywi, the valley of the Tywi. From then on the whole realm was known by its founder’s name, Seisyllwg. The Annals of Wales record the death of his son Arthen, ‘Arthgen king of Ceredigion’, under the year AD 807. The last king of that house was Gwgon ap Meurig, a great-grandson of Arthen, and his sister was Angharad, the daughter of Meurig. It was Angharad ferch Meurig whom Rhodri took as his wife.[[cite:n0212a-lloyd-ceredigion]]",
        "So the queen of Gwynedd was herself the child of an ancient royal line of the south. When Rhodri’s sons and grandsons later ruled in the lands of the Teifi and the Tywi, they were not strangers there: through their mother and grandmother they were of the blood of Ceredig and Seisyll as well as of Merfyn and Rhodri.",
        "## How Ceredigion Came to the Line of Rhodri",
        "The turning point came in AD 871. The Annals of Wales, in their Latin, give it in four words: ‘Guoccaun mersus est rex cetericiaun’, Gwgon king of Ceredigion was drowned. He left no son to follow him, and his kingdom was left without a king of its own line.[[cite:n0212a-lloyd-rhodri]]",
        "Sir John Edward Lloyd, the great historian of medieval Wales, was careful about what the marriage did and did not do. By itself, he wrote, it gave Rhodri no legal claim to the province. But it made it easy for him to step in when the throne stood empty, and it gave his sons rights in the land which would be more generally recognised. The addition to his realm, Lloyd judged, must have been made soon after Gwgon’s death. By the end of his life Rhodri held the whole of North Wales, and as much of the south as lay outside the kingdoms of Dyfed, Brycheiniog, Gwent and Glywysing.[[cite:n0212a-lloyd-rhodri]]",
        "The land that came to Rhodri’s house was a rich one. Ceredigion was always spoken of as a land of four cantrefs, though people knew it better by its ten commotes. The northernmost cantref, Penweddig, stretched from the Dyfi to the Ystwyth and held three commotes, among them Geneu’r Glyn to the north of the river Clarach. South of it lay the fertile coast and valleys down to the Teifi, and beyond the hills lay Ystrad Tywi.[[cite:n0212a-lloyd-ceredigion]]",
        "It was in these lands that Angharad’s son Cadell had his share of his father’s realm, and from Cadell came Hywel Dda. The kingdom of the Lord Rhys, and all the princes of the south after him, rested in the end on the marriage of Rhodri and Angharad ferch Meurig.[[cite:n0212a-lloyd-sons]]",
        "## Merfyn of Manaw and the Cross of Gwriad",
        "Rhodri’s own house was new to the throne of Gwynedd. When Hywel ap Rhodri Molwynog died in AD 825, the direct male line of Maelgwn Gwynedd seems to have come to an end, and Merfyn Frych, Merfyn the Freckled, took Aberffraw. He was not without a claim of his own, for his father Gwriad had married a daughter of Cynan ap Rhodri, and through Gwriad his line went back to Llywarch Hen. But Lloyd thought that what gave the claim its force was Merfyn’s own strength and distinction.[[cite:n0212a-lloyd-rhodri]]",
        "An old poem says that Merfyn came ‘o dir Manaw’, from the land of Manaw. For a long time scholars could not agree whether this meant the Isle of Man or the other Manaw, Manaw Gododdin on the Firth of Forth. Then in 1896 a stone was found on the Isle of Man, carved in about the ninth century with the words ‘Crux Guriat’, the Cross of Gwriad. Lloyd, who had first favoured the northern Manaw, judged that the find undoubtedly strengthened the case for the Isle of Man. Merfyn married Nest, the daughter of Cadell ap Brochwel of Powys, and held Gwynedd for nineteen years against every rival and against the Danish raids, before he handed it on to Rhodri in AD 844.[[cite:n0212a-lloyd-rhodri]]",
        "## Powys and the Kings of Wessex",
        "Rhodri’s first great gain, Powys, came to him at a hard time for that kingdom. Mercia was no longer the power it had been under Offa, but its kings had begun to call on their overlords in Wessex for help against the Welsh. In AD 830 Egbert of Wessex, and in AD 853 his son Æthelwulf, led armies against the Welsh, and Lloyd believed that the weight of those wars fell mostly on Powys, the kingdom on the border. When King Cyngen died a pilgrim in Rome two years later, the men of Powys may well have been ready to welcome a strong king from the mountains of Eryri. The Harleian pedigrees name three sons of Cyngen, but none of them is ever called king, and Lloyd thought they probably did not outlive their father.[[cite:n0212a-lloyd-rhodri]]",
        "## Six Sons and a Divided Realm",
        "Rhodri left six sons to carry on his line. Only three of them, Anarawd, Cadell and Merfyn, are named in the records of their own day; an old pedigree in Jesus College MS 20 gives the names of the other three as Aidan, Meurig and Morgant. Anarawd, as the eldest, held Anglesey and the lands of Gwynedd around it, and a copyist of the Historia Brittonum writing in AD 912 calls him king of Môn, ‘who now rules the kingdom of Gwynedd’. Cadell almost certainly had his share in the south, and there his descendants ruled for many generations. Of Merfyn, nothing is known for certain but the bare fact of his death.[[cite:n0212a-lloyd-sons]]",
        "Asser of St Davids, who lived in their time, shows the brothers working hard together, and the kings of the south felt their strength. In Dyfed, Hyfaidd ap Bledri feared the new lords of Seisyllwg; in Brycheiniog, Elise ap Tewdwr feared for his crown; and the kings of Glywysing and Gwent watched them too. One after another they turned to Alfred of Wessex for protection, and Asser’s account of those years, written in AD 893, is one of the most valuable accounts of Welsh politics that survive from the time after Rhodri.[[cite:n0212a-lloyd-sons]]",
        "## Two Marriages, One Kingdom",
        "Angharad’s marriage had a sequel a generation later. Her grandson Hywel, the son of Cadell, married Elen, the daughter of Llywarch ap Hyfaidd, the last king of the old line of Dyfed, who died in AD 904. When Hywel’s brother Clydog died in AD 920, Hywel held the whole of Seisyllwg, and he joined it to Dyfed to make the kingdom of Deheubarth, which stretched across the south-west from the Dyfi to the Tawe.[[cite:n0212a-lloyd-sons]]",
        "What Rhodri began by marrying Angharad ferch Meurig, Hywel Dda finished by marrying Elen. Two royal marriages, two generations apart, drew the old kingdoms of the south-west into the house of Rhodri, and the kingdom they made lasted, under his descendants, until the age of the princes.",
    ],
    cy=[
        "## Angharad ferch Meurig a Thŷ Ceredig",
        "Dechreuodd y briodas a wnaeth Rhodri yn feistr ar y de-orllewin gyda thŷ brenhinol hŷn na’i dŷ ef ei hun. Roedd Ceredigion, y wlad rhwng y mynyddoedd a’r môr, a’r Ddyfi i’r gogledd a’r Teifi i’r de, wedi’i rheoli gan ddisgynyddion Ceredig am ryw bedwar can mlynedd, os gellir ymddiried yn yr hen ach frenhinol. Disgrifiodd Ieuan ap Sulien o Lanbadarn, wrth ysgrifennu tua 1090, ei ffiniau yn union felly: mynyddoedd uchel i’r dwyrain, y cefnfor i’r gorllewin, ac afonydd llydan i’r gogledd ac i’r de.[[cite:n0212a-lloyd-ceredigion]]",
        "!! holy-llanbadarn",
        "Tua 730 OC aeth brenin o’r llinach honno o’r enw Seisyll ati i ennill rhagor o dir, ac ychwanegodd at Geredigion dri chantref Ystrad Tywi, dyffryn afon Tywi. O hynny ymlaen galwyd y deyrnas gyfan ar enw ei sylfaenydd, Seisyllwg. Mae Annales Cambriae yn cofnodi marwolaeth ei fab Arthen, ‘Arthgen brenin Ceredigion’, dan y flwyddyn 807 OC. Brenin olaf y tŷ hwnnw oedd Gwgon ap Meurig, gor-ŵyr i Arthen, a’i chwaer ef oedd Angharad, merch Meurig. Angharad ferch Meurig a gymerodd Rhodri yn wraig iddo.[[cite:n0212a-lloyd-ceredigion]]",
        "Felly roedd brenhines Gwynedd ei hun yn blentyn i hen linach frenhinol o’r de. Pan fu meibion ac wyrion Rhodri yn rheoli yn ddiweddarach yn nhiroedd Teifi a Thywi, nid dieithriaid oeddent yno: drwy eu mam a’u nain roeddent o waed Ceredig a Seisyll yn ogystal ag o waed Merfyn a Rhodri.",
        "## Sut y Daeth Ceredigion i Linach Rhodri",
        "Daeth y trobwynt yn 871 OC. Mae Annales Cambriae, yn eu Lladin, yn ei roi mewn pedwar gair: ‘Guoccaun mersus est rex cetericiaun’, boddwyd Gwgon brenin Ceredigion. Ni adawodd fab i’w ddilyn, a gadawyd ei deyrnas heb frenin o’i llinach ei hun.[[cite:n0212a-lloyd-rhodri]]",
        "Roedd Syr John Edward Lloyd, hanesydd mawr Cymru’r Oesoedd Canol, yn ofalus ynghylch yr hyn a wnaeth y briodas a’r hyn na wnaeth. Ynddi’i hun, meddai, ni roddodd i Rodri unrhyw hawl gyfreithiol ar y dalaith. Ond fe’i gwnaeth yn hawdd iddo ymyrryd pan oedd yr orsedd yn wag, a rhoddodd i’w feibion hawliau yn y wlad a fyddai’n cael eu cydnabod yn fwy cyffredinol. Barnodd Lloyd fod yr ychwanegiad hwn at ei deyrnas wedi’i wneud yn fuan wedi marwolaeth Gwgon. Erbyn diwedd ei oes daliai Rhodri y cyfan o Ogledd Cymru, a chymaint o’r de ag a oedd y tu allan i deyrnasoedd Dyfed, Brycheiniog, Gwent a Glywysing.[[cite:n0212a-lloyd-rhodri]]",
        "Roedd y wlad a ddaeth i dŷ Rhodri yn un gyfoethog. Soniwyd erioed am Geredigion fel gwlad pedwar cantref, er bod pobl yn ei hadnabod yn well wrth ei deg cwmwd. Ymestynnai’r cantref mwyaf gogleddol, Penweddig, o’r Ddyfi i’r Ystwyth, ac roedd ynddo dri chwmwd, yn eu plith Genau’r Glyn i’r gogledd o afon Clarach. I’r de ohono gorweddai’r arfordir ffrwythlon a’r dyffrynnoedd hyd at y Teifi, a thu hwnt i’r bryniau gorweddai Ystrad Tywi.[[cite:n0212a-lloyd-ceredigion]]",
        "Yn y tiroedd hyn y cafodd Cadell, mab Angharad, ei gyfran o deyrnas ei dad, ac o Gadell y daeth Hywel Dda. Roedd teyrnas yr Arglwydd Rhys, a holl dywysogion y de ar ei ôl, yn gorffwys yn y pen draw ar briodas Rhodri ac Angharad ferch Meurig.[[cite:n0212a-lloyd-sons]]",
        "## Merfyn o Fanaw a Chroes Gwriad",
        "Roedd tŷ Rhodri ei hun yn newydd ar orsedd Gwynedd. Pan fu farw Hywel ap Rhodri Molwynog yn 825 OC, ymddengys fod llinach wrywaidd uniongyrchol Maelgwn Gwynedd wedi dod i ben, a chymerodd Merfyn Frych Aberffraw. Nid oedd heb hawl ei hun, oherwydd roedd ei dad Gwriad wedi priodi merch i Gynan ap Rhodri, a thrwy Wriad âi ei linach yn ôl at Lywarch Hen. Ond barnai Lloyd mai’r hyn a roddodd rym i’r hawl honno oedd nerth a bri Merfyn ei hun.[[cite:n0212a-lloyd-rhodri]]",
        "Dywed hen gerdd fod Merfyn wedi dod ‘o dir Manaw’. Am amser hir ni allai ysgolheigion gytuno ai Ynys Manaw a olygid, ynteu’r Manaw arall, Manaw Gododdin ar lan Moryd Forth. Yna yn 1896 cafwyd carreg ar Ynys Manaw, wedi’i cherfio tua’r nawfed ganrif â’r geiriau ‘Crux Guriat’, Croes Gwriad. Barnai Lloyd, a oedd wedi ffafrio’r Manaw ogleddol ar y dechrau, fod y darganfyddiad yn ddi-os yn cryfhau’r achos dros Ynys Manaw. Priododd Merfyn â Nest, merch Cadell ap Brochwel o Bowys, a daliodd Wynedd am bedair blynedd ar bymtheg yn erbyn pob cystadleuydd ac yn erbyn rhuthradau’r Daniaid, cyn ei throsglwyddo i Rodri yn 844 OC.[[cite:n0212a-lloyd-rhodri]]",
        "## Powys a Brenhinoedd Wessex",
        "Daeth enilliad mawr cyntaf Rhodri, Powys, iddo ar adeg galed i’r deyrnas honno. Nid Mersia oedd y grym a fu dan Offa mwyach, ond roedd ei brenhinoedd wedi dechrau galw ar eu penarglwyddi yn Wessex am gymorth yn erbyn y Cymry. Yn 830 OC arweiniodd Egbert o Wessex, ac yn 853 OC ei fab Æthelwulf, fyddinoedd yn erbyn y Cymry, a chredai Lloyd mai ar Bowys, y deyrnas ar y ffin, y syrthiodd pwysau’r rhyfeloedd hynny fwyaf. Pan fu farw’r Brenin Cyngen yn bererin yn Rhufain ddwy flynedd yn ddiweddarach, mae’n ddigon tebyg fod gwŷr Powys yn barod i groesawu brenin cryf o fynyddoedd Eryri. Mae achau Harley yn enwi tri mab i Gyngen, ond ni elwir yr un ohonynt yn frenin, a thybiai Lloyd nad oeddent, yn ôl pob tebyg, wedi goroesi eu tad.[[cite:n0212a-lloyd-rhodri]]",
        "## Chwe Mab a Theyrnas wedi’i Rhannu",
        "Gadawodd Rhodri chwe mab i barhau ei linach. Dim ond tri ohonynt, Anarawd, Cadell a Merfyn, a enwir yng nghofnodion eu hoes eu hunain; mae hen ach yn llawysgrif Coleg Iesu 20 yn rhoi enwau’r tri arall fel Aidan, Meurig a Morgant. Daliai Anarawd, yr hynaf, Ynys Môn a thiroedd Gwynedd o’i chwmpas, ac mae copïydd o’r Historia Brittonum a ysgrifennai yn 912 OC yn ei alw’n frenin Môn, ‘sydd yn awr yn rheoli teyrnas Gwynedd’. Bron yn sicr cafodd Cadell ei gyfran yn y de, ac yno y bu ei ddisgynyddion yn rheoli am genedlaethau lawer. Am Ferfyn, ni wyddys dim i sicrwydd ond y ffaith foel am ei farwolaeth.[[cite:n0212a-lloyd-sons]]",
        "Mae Asser o Dyddewi, a oedd yn byw yn eu hamser, yn dangos y brodyr yn cydweithio’n egnïol, a theimlai brenhinoedd y de eu nerth. Yn Nyfed ofnai Hyfaidd ap Bledri arglwyddi newydd Seisyllwg; ym Mrycheiniog ofnai Elise ap Tewdwr am ei goron; a gwyliai brenhinoedd Glywysing a Gwent hwythau. Fesul un troesant at Alfred o Wessex am nawdd, ac mae hanes Asser am y blynyddoedd hynny, a ysgrifennwyd yn 893 OC, yn un o’r hanesion mwyaf gwerthfawr sydd wedi goroesi am wleidyddiaeth Cymru yn yr amser wedi Rhodri.[[cite:n0212a-lloyd-sons]]",
        "## Dwy Briodas, Un Deyrnas",
        "Cafodd priodas Angharad ei dilyniant genhedlaeth yn ddiweddarach. Priododd ei hŵyr Hywel, mab Cadell, ag Elen, merch Llywarch ap Hyfaidd, brenin olaf hen linach Dyfed, a fu farw yn 904 OC. Pan fu farw Clydog, brawd Hywel, yn 920 OC, daliai Hywel y cyfan o Seisyllwg, ac fe’i hunodd â Dyfed i greu teyrnas Deheubarth, a ymestynnai ar draws y de-orllewin o’r Ddyfi i’r Tawe.[[cite:n0212a-lloyd-sons]]",
        "Yr hyn a ddechreuodd Rhodri wrth briodi Angharad ferch Meurig, fe’i gorffennodd Hywel Dda wrth briodi Elen. Tynnodd dwy briodas frenhinol, ddwy genhedlaeth ar wahân, hen deyrnasoedd y de-orllewin i dŷ Rhodri, a pharhaodd y deyrnas a wnaethant, dan ei ddisgynyddion, hyd oes y tywysogion.",
    ],
)

# ---------------------------------------------------------------- Maredudd ransoms his people
_c("n0212a-lloyd-owain", ("Lloyd, 1911", "Lloyd, 1911"), _LLOYDT + ", chapter X, pp. 344–346 (Owain ap Hywel and Maredudd)", _LLOYDBY,
   ("Owain ap Hywel held Deheubarth until his death in 988; his brothers left no heirs, so he was sole representative of "
    "Cadell ap Rhodri and, through his mother Elen, of the native line of Dyfed; the chronicle and genealogies in "
    "Harleian MS. 3859 were ‘unmistakably compiled in the reign of Owain ap Hywel Dda’, the chronicle based on the annals "
    "kept at St David’s; the first pedigree is Owain’s, from Cunedda, Maelgwn and Rhodri the Great, the second his "
    "mother’s, back to Voteporix of Dyfed; in 984 the ‘uchelwyr’ of Gwent slew his son Einon; Owain grew too old, and "
    "Maredudd ‘proved his mettle at the outset of his career by his conquest of Gwynedd from Cadwallon ab Ieuaf’; the "
    "thirteen years of his rule (986–999) form a contrast to the confusion before, for he held North and South and "
    "‘opposed a bold front both to the English and to the Norse buccaneers’; his reign was disturbed by movements in "
    "favour of his nephew Edwin ab Einon and the sons of Meurig ab Idwal; after his death Cynan ap Hywel ab Ieuaf ruled "
    "Gwynedd six years (999–1005), while ‘a veil falls over the history of Deheubarth’.",
    "Daliodd Owain ap Hywel Ddeheubarth hyd ei farwolaeth yn 988; ni adawodd ei frodyr etifeddion, felly ef yn unig a "
    "gynrychiolai Gadell ap Rhodri a, thrwy ei fam Elen, hen linach Dyfed; lluniwyd y cronicl a’r achau yn llawysgrif "
    "Harley 3859 yn ddiamau yn nheyrnasiad Owain ap Hywel Dda, a’r cronicl yn seiliedig ar yr annalau a gedwid yn "
    "Nhyddewi; ach Owain yw’r gyntaf, o Gunedda, Maelgwn a Rhodri Mawr, a’r ail yw ach ei fam, yn ôl at Voteporix o "
    "Ddyfed; yn 984 lladdodd uchelwyr Gwent ei fab Einion; aeth Owain yn rhy hen, a dangosodd Maredudd ei ddewrder ar "
    "ddechrau ei yrfa drwy oresgyn Gwynedd oddi ar Gadwallon ab Ieuaf; mae tair blynedd ar ddeg ei deyrnasiad (986–999) "
    "yn wahanol i’r dryswch cynt, oherwydd daliodd y Gogledd a’r De a wynebu’r Saeson a môr-ladron y Llychlynwyr yn "
    "eofn; aflonyddwyd ar ei deyrnasiad gan ymdrechion o blaid ei nai Edwin ab Einion a meibion Meurig ab Idwal; wedi ei "
    "farwolaeth rheolodd Cynan ap Hywel ab Ieuaf Wynedd am chwe blynedd (999–1005), tra disgynnodd llen dros hanes "
    "Deheubarth."),
   _LLOYD1)

_c("n0212a-lloyd-godfrey", ("Lloyd, 1911", "Lloyd, 1911"), _LLOYDT + ", chapter X, pp. 351–352 (the sea-rovers)", _LLOYDBY,
   ("Between 950 and 1000 it was unusual for more than five years to pass without a Danish attack on some part of Wales; "
    "the raiders were chiefly drawn by the monasteries; the sack of Aberffraw in 968 stands alone, the other places being "
    "sites of important churches (Holyhead 961, Towyn 963, Penmon 971, Clynnog 978, Mynyw 982, 988 and 999); ‘much of the "
    "plunder took the form of saleable captives, for the Danes were traders as well as pirates and the slave trade was one "
    "of the most flourishing branches of their commerce’; two thousand captives were carried off by Godfrey son of Harold "
    "from Anglesey in 987, and in 989 Maredudd ‘redeemed very many of his subjects from thraldom at a cost of one penny "
    "a-head’; Dublin was the centre of Danish power, under Anlaf Cuaran from about 945 to 980 and then his sons "
    "Gluniarainn and Sitric of the Silken Beard; the house of Harold was of the Danish dynasty of Limerick, which became "
    "master of the Hebrides and the Isle of Man; Maccus son of Harold raided Penmon in 971; his brother Godfrey, who "
    "succeeded him about 977, ravaged Anglesey in 972, helped Cystennin ab Iago against Hywel ab Ieuaf in 980, invaded "
    "Dyfed in 982, and in 987 won a victory in Anglesey with a thousand slain and two thousand captives, recorded in "
    "Ireland as the ‘Cath Manand’ won by ‘mac Aralt’ and the Danes; ‘The Welsh of the age of Maredudd ab Owain had no "
    "more persistent or pitiless foe than Godfrey Haroldson.’",
    "Rhwng 950 a 1000 anarferol oedd i fwy na phum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar ryw ran o Gymru; "
    "y mynachlogydd a ddenai’r ymosodwyr yn bennaf; saif anrheithio Aberffraw yn 968 ar ei ben ei hun, gan mai safleoedd "
    "eglwysi pwysig oedd y lleill (Caergybi 961, Tywyn 963, Penmon 971, Clynnog 978, Mynyw 982, 988 a 999); cymerodd "
    "llawer o’r ysbail ffurf caethion y gellid eu gwerthu, oherwydd roedd y Daniaid yn fasnachwyr yn ogystal â môr-ladron "
    "a’r fasnach gaethweision yn un o ganghennau mwyaf llewyrchus eu masnach; cariwyd dwy fil o gaethion o Fôn gan "
    "Gothrig fab Harald yn 987, ac yn 989 prynodd Maredudd ryddid llawer iawn o’i ddeiliaid am geiniog y pen; Dulyn oedd "
    "canolfan grym y Daniaid, dan Anlaf Cuaran o tua 945 hyd 980 ac yna ei feibion Gluniarainn a Sitric Farf Sidan; "
    "roedd tŷ Harald o linach Ddanaidd Limerick, a ddaeth yn feistr ar Ynysoedd Heledd ac Ynys Manaw; ymosododd Maccus "
    "fab Harald ar Benmon yn 971; anrheithiodd ei frawd Gothrig, a’i olynodd tua 977, Fôn yn 972, cynorthwyodd Gystennin "
    "ab Iago yn erbyn Hywel ab Ieuaf yn 980, goresgynnodd Ddyfed yn 982, ac yn 987 enillodd fuddugoliaeth ym Môn gyda mil "
    "wedi’u lladd a dwy fil yn gaethion, a gofnodwyd yn Iwerddon fel y ‘Cath Manand’ a enillwyd gan ‘mac Aralt’ a’r "
    "Daniaid; nid oedd gan Gymry oes Maredudd ab Owain elyn mwy dyfal na didostur na Gothrig fab Harald."),
   _LLOYD1)

_c("n0212a-museum", ("Amgueddfa Cymru", "Amgueddfa Cymru"),
   "Science brings to life the witnesses to the Viking-age in North Wales (2007)",
   ("Amgueddfa Cymru – National Museum Wales, blog", "Amgueddfa Cymru, blog"),
   ("Excavations by the National Museum on the early medieval settlement at Llanbedrgoch, Anglesey; in 1998 five human "
    "skeletons were found in the upper level of a filled-in ditch immediately outside the defensive wall, aligned north or "
    "south rather than east, casually buried in shallow graves; in a double burial an adult male (about 23–35) was thrown "
    "on top of a child (about 10–15), his arms perhaps tied behind his back; an older male (35–45) lay face down, perhaps "
    "with his wrists fastened; they date to the second half of the 10th century, ‘a period when Vikings on the Isle of Man "
    "effectively controlled Gwynedd, and may have had bases on Anglesey’; they may have been victims of Viking military "
    "activity, ‘perhaps in the form of hostages or slaves’; four faces were recreated from the skulls and cast in brass.",
    "Cloddiadau’r Amgueddfa Genedlaethol ar anheddiad o’r Oesoedd Canol cynnar yn Llanbedr-goch, Ynys Môn; yn 1998 cafwyd "
    "pum ysgerbwd dynol yn haen uchaf ffos wedi’i llenwi yn union y tu allan i’r mur amddiffynnol, yn gorwedd i’r gogledd "
    "neu’r de yn hytrach nag i’r dwyrain, wedi’u claddu’n ddiofal mewn beddau bas; mewn claddiad dwbl taflwyd gŵr (tua "
    "23–35) ar ben plentyn (tua 10–15), a’i freichiau efallai wedi’u clymu y tu ôl i’w gefn; gorweddai gŵr hŷn (35–45) â’i "
    "wyneb i lawr, a’i arddyrnau efallai wedi’u rhwymo; maent yn perthyn i ail hanner y ddegfed ganrif, cyfnod pan oedd "
    "Llychlynwyr Ynys Manaw i bob pwrpas yn rheoli Gwynedd ac efallai â chanolfannau ar Ynys Môn; efallai mai dioddefwyr "
    "ymosodiadau’r Llychlynwyr oeddent, ‘efallai fel gwystlon neu gaethion’; ail-grëwyd pedwar wyneb o’r penglogau a’u "
    "castio mewn pres."),
   "https://museum.wales/blog/1346/Science-brings-to-life-the-witnesses-to-the-Viking-age-in-North-Wales/")

_c("n0212a-heritagedaily", ("HeritageDaily, 2012", "HeritageDaily, 2012"),
   "New skeleton discovery at Llanbedrgoch, Anglesey sheds further light on the Vikings in Wales",
   ("HeritageDaily, October 2012, from Amgueddfa Cymru – National Museum Wales", "HeritageDaily, Hydref 2012, gan Amgueddfa Cymru"),
   ("The five burials of 1998–99 were ‘originally thought to be victims of Viking raiding … this interpretation is now "
    "being revised’: stable isotope analysis by Dr Katie Hemer of Sheffield University indicates that the males were not "
    "local to Anglesey but may have spent their early years in North West Scotland or Scandinavia; the site was found in "
    "1994 after metal-detector finds including a penny of Cynethryth (struck AD 787–792), a penny of Wulfred of Canterbury "
    "(about AD 810), 9th-century deniers of Louis the Pious and Charles the Bald, and three lead weights of Viking type; ten "
    "summer seasons of fieldwork; a 2.2m wide stone rampart built in the ninth century.",
    "Credid ar y dechrau mai dioddefwyr ymosodiadau’r Llychlynwyr oedd pum claddiad 1998–99, ond mae’r dehongliad hwnnw’n "
    "cael ei adolygu: dengys dadansoddiad isotopau sefydlog gan Dr Katie Hemer o Brifysgol Sheffield nad oedd y gwŷr yn "
    "frodorion o Fôn ond efallai iddynt dreulio’u blynyddoedd cynnar yng ngogledd-orllewin yr Alban neu Sgandinafia; cafwyd "
    "y safle yn 1994 wedi darganfyddiadau datgelwyr metel gan gynnwys ceiniog Cynethryth (787–792 OC), ceiniog Wulfred o "
    "Gaergaint (tua 810 OC), deniers o’r nawfed ganrif gan Louis Dduwiol a Siarl Foel, a thri phwysyn plwm o fath "
    "Llychlynnaidd; deg tymor o waith maes; rhagfur carreg 2.2m o led a godwyd yn y nawfed ganrif."),
   "https://www.heritagedaily.com/2012/10/new-skeleton-discovery-at-llanbedrgoch-anglesey-sheds-further-light-on-the-vikings-in-wales-2/61198")

_c("n0212a-currentarch", ("Current Archaeology, 2026", "Current Archaeology, 2026"),
   "Llanbedrgoch: exploring a unique early medieval trading centre on Anglesey (issue 435)",
   ("Chris Catling, Current Archaeology, May 2026", "Chris Catling, Current Archaeology, Mai 2026"),
   ("Between 1994 and 2012 Mark Redknap led ten seasons of fieldwork, revealing a trading settlement ‘with a form "
    "unparalleled in Wales’; the Thor’s Hammer pendant from the site was probably worn as a protective amulet, but the "
    "removal of the shaft and suspension ring suggests it was reduced to hacksilver, silver cut up and used as currency "
    "by weight; the first enclosure ditch was filled in by the early 7th century, when a much larger ditch was dug with an "
    "imposing rampart 2–2.2m wide faced with clay-bonded stone walls, encircling some 2 acres of well-drained land and "
    "securing a natural spring, used since prehistoric times and still providing fresh water today, modified with a "
    "stone-lined cistern 13ft square with steps on one side.",
    "Rhwng 1994 a 2012 arweiniodd Mark Redknap ddeg tymor o waith maes, gan ddatgelu anheddiad masnach ‘ar ffurf nas "
    "gwelwyd mo’i thebyg yng Nghymru’; mae’n debyg y gwisgid y crogdlws morthwyl Thor o’r safle fel swyn, ond mae tynnu’r "
    "goes a’r fodrwy grog yn awgrymu iddo gael ei droi’n arian darn, arian wedi’i dorri a’i ddefnyddio fel arian wrth ei "
    "bwysau; llanwyd ffos y lloc cyntaf erbyn dechrau’r seithfed ganrif, pan gloddiwyd ffos lawer mwy gyda rhagfur "
    "2–2.2m o led wedi’i wynebu â muriau carreg a chlai, yn amgylchynu tua dwy erw o dir wedi’i ddraenio’n dda ac yn "
    "diogelu ffynnon naturiol, a ddefnyddid ers y cyfnod cynhanesyddol ac sy’n dal i roi dŵr croyw heddiw, gyda chronfa "
    "wedi’i leinio â cherrig 13 troedfedd yn sgwâr a grisiau ar un ochr."),
   "https://the-past.com/feature/llanbedrgoch-exploring-a-unique-early-medieval-trading-centre-on-anglesey/")

ADD["event:Maredudd ransoms his people"] = dict(
    en=[
        "## The Father Who Kept the Records",
        "Maredudd came to power as the son of a long-lived king. His father, Owain ap Hywel Dda, ruled Deheubarth until his death in AD 988, and his place was a strong one: his brothers left no heirs, so he alone carried on the line of Cadell ap Rhodri, and through his mother Elen he was heir to the old kings of Dyfed as well.[[cite:n0212a-lloyd-owain]]",
        "Owain took special care to set his claims down in writing. The chronicle and the royal pedigrees kept in the Harleian manuscript 3859 were put together in his reign, the chronicle drawing on the annals kept year by year at St Davids. The first pedigree is Owain’s own, traced back through Rhodri Mawr and Maelgwn to Cunedda; the second is his mother’s, going back to Voteporix of Dyfed. The Annals of Wales quoted on this page have survived, in large part, because Maredudd’s father wanted the story of his house remembered.[[cite:n0212a-lloyd-owain]]",
        "By the 980s Owain was growing old. His son Einion, who had led his armies in Gower, was killed in AD 984, and the burden fell on Maredudd. He proved his mettle at once: he marched north, overthrew Cadwallon ab Ieuaf, and joined Gwynedd to his father’s lands in the south.[[cite:n0212a-lloyd-owain]]",
        "## Godfrey and the Kings of the Isles",
        "The man who took two thousand of Maredudd’s people belonged to the most dangerous family on the Irish Sea. The greatest Norse power in the western seas was Dublin, where Olaf Cuaran ruled from about AD 945 until AD 980, followed by his sons Gluniarainn, ‘Iron-knee’, and Sitric Silkbeard. But the house of Harold, Lloyd explains, came of the Danish line of Limerick, which had made itself master of the Hebrides and the Isle of Man.[[cite:n0212a-lloyd-godfrey]]",
        "!! holy-penmon",
        "Lloyd adds a year to many of the Welsh chronicle’s dates to bring them into line with the true reckoning, and by his dates Godfrey’s brother Maccus, or Magnus, son of Harold, fell on Penmon in AD 971. Godfrey took his place as leader in about AD 977, and four times he led a fleet to Wales in search of plunder: in AD 972 he laid waste Anglesey, in AD 980 he joined Cystennin ab Iago in an attack on the island against King Hywel ab Ieuaf, in AD 982 he fell on Dyfed, and in AD 987 came his third and worst raid on Anglesey.[[cite:n0212a-lloyd-godfrey]]",
        "That battle was so great that the news of it reached Ireland. The Annals of Ulster record a ‘battle of Man’, won by the son of Harold and the Danes, with a thousand men slain, and Lloyd was sure that it was the same fight the Welsh chronicles remember on Anglesey: a thousand of the islanders left dead on the field, and two thousand carried off into captivity. ‘The Welsh of the age of Maredudd ab Owain,’ Lloyd wrote, ‘had no more persistent or pitiless foe than Godfrey Haroldson.’[[cite:n0212a-lloyd-godfrey]]",
        "## Captives for Sale",
        "Why carry off people at all? Lloyd’s answer was plain. The Danes were traders as well as raiders, and the slave trade was one of the most flourishing branches of their business, so much of their plunder took the form of captives who could be sold. That is why their targets were nearly always the great churches, where people, treasure and food were gathered together. Of all the places they struck in Wales in the second half of the tenth century, only one, the royal seat of Aberffraw, sacked in AD 968, was not a church; the rest were the homes of the saints, Holyhead, Tywyn, Penmon, Clynnog and St Davids among them. Between AD 950 and AD 1000, Lloyd found, it was rare for five years to pass without a Danish attack on some part of Wales.[[cite:n0212a-lloyd-godfrey]]",
        "Seen in that light, Maredudd’s penny a head was the price of bringing his people home before they could be shipped away and sold across the sea. Lloyd’s own words are that he ‘redeemed very many of his subjects from thraldom’, and for each one of them it was the difference between a life on Anglesey and a life of bondage in a foreign land.[[cite:n0212a-lloyd-godfrey]]",
        "## The Graves at Llanbedrgoch",
        "Archaeology has given those years a human face. On the east side of Anglesey, at Llanbedrgoch, the National Museum of Wales has dug a settlement of the ninth and tenth centuries over ten seasons of fieldwork between 1994 and 2012. The site was found after metal detectorists brought in their finds: an English penny of Queen Cynethryth, struck between AD 787 and 792, a penny of Archbishop Wulfred of Canterbury, silver deniers of the Frankish kings Louis the Pious and Charles the Bald, and three lead weights of Viking type. The excavations revealed a busy trading place behind a stone rampart 2.2 metres wide, built in the ninth century.[[cite:n0212a-heritagedaily]]",
        "The place had a long past even then. Early in the seventh century a great ditch was dug around it, with a rampart faced with clay-bonded stone walls, enclosing some two acres of well-drained land. Inside lay a natural spring that had served people there since prehistoric times, and it was given a stone-lined cistern about thirteen feet square, with steps down one side to the water. A spring still flows there today, and it was around this water that the island people traded, worked and lived in the years when Godfrey’s ships came.[[cite:n0212a-currentarch]]",
        "Among the finds was a small silver Thor’s hammer. It had probably been worn as a charm, but its shaft and its ring had been cut away, and it had ended its life as hack-silver, metal to be weighed out as payment.[[cite:n0212a-currentarch]]",
        "In 1998 the diggers made a more sombre discovery. In the upper fill of the ditch just outside the settlement’s defensive wall lay five skeletons, buried in shallow graves, with their heads not to the west in the Christian way but to the north or the south. One young man seemed to have had his arms tied behind his back and had been laid on top of a child; an older man had been placed face down, perhaps with his wrists bound. They date from the second half of the tenth century, the very years of Godfrey’s raids, when, as the Museum puts it, the Vikings of the Isle of Man effectively controlled Gwynedd and may have had bases on Anglesey. The Museum suggested that they might have been victims of raiding, taken perhaps as hostages or slaves.[[cite:n0212a-museum]]",
        "Later work has made the story less simple. Isotope study by Dr Katie Hemer of the University of Sheffield showed that the men had not grown up on Anglesey, and may have spent their early childhood in north-west Scotland or Scandinavia, so the old explanation is now being looked at again.[[cite:n0212a-heritagedaily]] Whoever they were, four of their faces have been rebuilt from their skulls and cast in brass, and they look out from the very world that Maredudd’s people knew, an island where silver, captives and long ships came and went with the tide.[[cite:n0212a-museum]]",
        "## After Maredudd",
        "Maredudd’s reign was never a quiet one. Besides the attacks from overseas, Lloyd notes, he had to face movements in favour of his nephew Edwin ab Einion, and of the sons of Meurig ab Idwal, who wanted Gwynedd back for the old line of Idwal Foel. When Maredudd died, Gwynedd passed to Cynan ap Hywel ab Ieuaf, who ruled it for six years, from AD 999 to 1005, and over Deheubarth the chronicles fall almost silent.[[cite:n0212a-lloyd-owain]]",
        "Yet the thirteen years of his rule, Lloyd wrote, stand out against the confusion before them, because Maredudd held north and south together and faced both the English and the Norse with a bold front.[[cite:n0212a-lloyd-owain]] His daughter Angharad carried his blood on to Gruffudd ap Llywelyn, the next king to rule all Wales, and the people of Anglesey whom he ransomed went home to their own island. A penny a head is a small sum for a king to be remembered by, but it is the measure of what he would do for his people.",
    ],
    cy=[
        "## Y Tad a Gadwodd y Cofnodion",
        "Daeth Maredudd i rym yn fab i frenin a fu fyw yn hir. Bu ei dad, Owain ap Hywel Dda, yn rheoli Deheubarth hyd ei farwolaeth yn 988 OC, ac roedd ei safle’n un cryf: ni adawodd ei frodyr etifeddion, felly ef yn unig a barhâi linach Cadell ap Rhodri, a thrwy ei fam Elen roedd yn etifedd hen frenhinoedd Dyfed hefyd.[[cite:n0212a-lloyd-owain]]",
        "Cymerodd Owain ofal arbennig i osod ei hawliau ar glawr. Lluniwyd y cronicl a’r achau brenhinol a gedwir yn llawysgrif Harley 3859 yn ei deyrnasiad ef, a’r cronicl yn tynnu ar yr annalau a gedwid flwyddyn wrth flwyddyn yn Nhyddewi. Ach Owain ei hun yw’r gyntaf, a olrheinir yn ôl drwy Rodri Mawr a Maelgwn at Gunedda; ach ei fam yw’r ail, yn mynd yn ôl at Voteporix o Ddyfed. Mae Annales Cambriae a ddyfynnir ar y dudalen hon wedi goroesi, i raddau helaeth, am fod tad Maredudd am i hanes ei dŷ gael ei gofio.[[cite:n0212a-lloyd-owain]]",
        "Erbyn y 980au roedd Owain yn heneiddio. Lladdwyd ei fab Einion, a fu’n arwain ei fyddinoedd yng Ngŵyr, yn 984 OC, a syrthiodd y baich ar Faredudd. Dangosodd ei ddewrder ar unwaith: gorymdeithiodd tua’r gogledd, trechodd Gadwallon ab Ieuaf, ac unodd Wynedd â thiroedd ei dad yn y de.[[cite:n0212a-lloyd-owain]]",
        "## Gothrig a Brenhinoedd yr Ynysoedd",
        "Perthynai’r gŵr a gymerodd ddwy fil o bobl Maredudd i’r teulu mwyaf peryglus ar Fôr Iwerddon. Y grym Llychlynnaidd mwyaf ym moroedd y gorllewin oedd Dulyn, lle bu Anlaf Cuaran yn rheoli o tua 945 OC hyd 980 OC, a’i feibion ar ei ôl, Gluniarainn, ‘Glin Haearn’, a Sitric Farf Sidan. Ond deuai tŷ Harald, eglura Lloyd, o linach Ddanaidd Limerick, a oedd wedi’i gwneud ei hun yn feistr ar Ynysoedd Heledd ac Ynys Manaw.[[cite:n0212a-lloyd-godfrey]]",
        "!! holy-penmon",
        "Mae Lloyd yn ychwanegu blwyddyn at lawer o ddyddiadau’r cronicl Cymreig er mwyn eu cysoni â’r gwir gyfrif, ac yn ôl ei ddyddiadau ef ymosododd Maccus, neu Fagnus, fab Harald, brawd Gothrig, ar Benmon yn 971 OC. Cymerodd Gothrig ei le yn arweinydd tua 977 OC, a phedair gwaith arweiniodd lynges i Gymru i chwilio am ysbail: yn 972 OC anrheithiodd Ynys Môn, yn 980 OC ymunodd â Chystennin ab Iago mewn ymosodiad ar yr ynys yn erbyn y Brenin Hywel ab Ieuaf, yn 982 OC syrthiodd ar Ddyfed, ac yn 987 OC daeth ei drydydd cyrch, a’r gwaethaf, ar Ynys Môn.[[cite:n0212a-lloyd-godfrey]]",
        "Roedd y frwydr honno mor fawr nes i’r newyddion amdani gyrraedd Iwerddon. Mae Annalau Ulster yn cofnodi ‘brwydr Manaw’, a enillwyd gan fab Harald a’r Daniaid, gyda mil o wŷr wedi’u lladd, ac roedd Lloyd yn sicr mai’r un frwydr oedd hi ag a gofia’r croniclau Cymreig ar Ynys Môn: mil o’r ynyswyr yn farw ar y maes, a dwy fil wedi’u cario ymaith yn gaethion. ‘Nid oedd gan Gymry oes Maredudd ab Owain,’ ysgrifennodd Lloyd, ‘elyn mwy dyfal na didostur na Gothrig fab Harald.’[[cite:n0212a-lloyd-godfrey]]",
        "## Caethion ar Werth",
        "Pam cario pobl ymaith o gwbl? Roedd ateb Lloyd yn blaen. Roedd y Daniaid yn fasnachwyr yn ogystal ag ysbeilwyr, a’r fasnach gaethweision yn un o ganghennau mwyaf llewyrchus eu busnes, felly cymerai llawer o’u hysbail ffurf caethion y gellid eu gwerthu. Dyna pam mai’r eglwysi mawr oedd eu targed bron bob amser, lle’r oedd pobl, trysor a bwyd wedi’u casglu ynghyd. O’r holl leoedd y trawsant arnynt yng Nghymru yn ail hanner y ddegfed ganrif, dim ond un, llys brenhinol Aberffraw, a anrheithiwyd yn 968 OC, nad oedd yn eglwys; cartrefi’r saint oedd y gweddill, Caergybi, Tywyn, Penmon, Clynnog a Thyddewi yn eu plith. Rhwng 950 OC a 1000 OC, canfu Lloyd, prin y byddai pum mlynedd yn mynd heibio heb ymosodiad gan y Daniaid ar ryw ran o Gymru.[[cite:n0212a-lloyd-godfrey]]",
        "Yng ngoleuni hynny, ceiniog y pen Maredudd oedd y pris am ddod â’i bobl adref cyn y gellid eu cludo ymaith a’u gwerthu dros y môr. Geiriau Lloyd ei hun yw iddo ryddhau ‘llawer iawn o’i ddeiliaid o gaethiwed’, ac i bob un ohonynt dyna’r gwahaniaeth rhwng bywyd ar Ynys Môn a bywyd o gaethiwed mewn gwlad estron.[[cite:n0212a-lloyd-godfrey]]",
        "## Y Beddau yn Llanbedr-goch",
        "Mae archaeoleg wedi rhoi wyneb dynol i’r blynyddoedd hynny. Ar ochr ddwyreiniol Ynys Môn, yn Llanbedr-goch, mae Amgueddfa Genedlaethol Cymru wedi cloddio anheddiad o’r nawfed a’r ddegfed ganrif dros ddeg tymor o waith maes rhwng 1994 a 2012. Cafwyd y safle wedi i ddatgelwyr metel ddod â’u darganfyddiadau i mewn: ceiniog Seisnig y Frenhines Cynethryth, a fathwyd rhwng 787 a 792 OC, ceiniog yr Archesgob Wulfred o Gaergaint, deniers arian y brenhinoedd Ffrancaidd Louis Dduwiol a Siarl Foel, a thri phwysyn plwm o fath Llychlynnaidd. Datgelodd y cloddiadau fan masnach prysur y tu ôl i ragfur carreg 2.2 metr o led, a godwyd yn y nawfed ganrif.[[cite:n0212a-heritagedaily]]",
        "Roedd gan y lle orffennol hir hyd yn oed bryd hynny. Yn gynnar yn y seithfed ganrif cloddiwyd ffos fawr o’i amgylch, gyda rhagfur wedi’i wynebu â muriau carreg wedi’u rhwymo â chlai, yn amgáu tua dwy erw o dir wedi’i ddraenio’n dda. Y tu mewn roedd ffynnon naturiol a fu’n gwasanaethu pobl yno ers y cyfnod cynhanesyddol, a rhoddwyd iddi gronfa wedi’i leinio â cherrig tua thair troedfedd ar ddeg yn sgwâr, gyda grisiau i lawr un ochr at y dŵr. Mae ffynnon yn llifo yno o hyd, ac o gwmpas y dŵr hwn y bu pobl yr ynys yn masnachu, yn gweithio ac yn byw yn y blynyddoedd pan ddeuai llongau Gothrig.[[cite:n0212a-currentarch]]",
        "Ymhlith y darganfyddiadau roedd morthwyl Thor bach o arian. Mae’n debyg iddo gael ei wisgo fel swyn, ond roedd ei goes a’i fodrwy wedi’u torri ymaith, a daeth ei oes i ben fel arian darn, metel i’w bwyso’n dâl.[[cite:n0212a-currentarch]]",
        "Yn 1998 gwnaeth y cloddwyr ddarganfyddiad mwy dwys. Yn llenwad uchaf y ffos yn union y tu allan i fur amddiffynnol yr anheddiad gorweddai pum ysgerbwd, wedi’u claddu mewn beddau bas, a’u pennau nid tua’r gorllewin yn y dull Cristnogol ond tua’r gogledd neu’r de. Ymddengys fod breichiau un gŵr ifanc wedi’u clymu y tu ôl i’w gefn a’i fod wedi’i osod ar ben plentyn; roedd gŵr hŷn wedi’i roi â’i wyneb i lawr, a’i arddyrnau efallai wedi’u rhwymo. Maent yn perthyn i ail hanner y ddegfed ganrif, union flynyddoedd cyrchoedd Gothrig, pan oedd Llychlynwyr Ynys Manaw, fel y dywed yr Amgueddfa, i bob pwrpas yn rheoli Gwynedd ac efallai â chanolfannau ar Ynys Môn. Awgrymodd yr Amgueddfa y gallent fod yn ddioddefwyr cyrchoedd, wedi’u cymryd efallai yn wystlon neu’n gaethion.[[cite:n0212a-museum]]",
        "Mae gwaith diweddarach wedi gwneud y stori’n llai syml. Dangosodd astudiaeth isotopau gan Dr Katie Hemer o Brifysgol Sheffield nad ar Ynys Môn y magwyd y gwŷr, ac efallai iddynt dreulio’u plentyndod cynnar yng ngogledd-orllewin yr Alban neu yn Sgandinafia, felly mae’r hen esboniad yn cael ei ailystyried yn awr.[[cite:n0212a-heritagedaily]] Pwy bynnag oeddent, mae pedwar o’u hwynebau wedi’u hail-greu o’u penglogau a’u castio mewn pres, ac maent yn edrych allan o’r union fyd a adwaenai pobl Maredudd, ynys lle deuai arian, caethion a llongau hirion ac yr âi ymaith gyda’r llanw.[[cite:n0212a-museum]]",
        "## Wedi Maredudd",
        "Ni fu teyrnasiad Maredudd erioed yn un tawel. Yn ogystal â’r ymosodiadau o’r tu hwnt i’r môr, noda Lloyd, bu’n rhaid iddo wynebu ymdrechion o blaid ei nai Edwin ab Einion, ac o blaid meibion Meurig ab Idwal, a fynnai gael Gwynedd yn ôl i hen linach Idwal Foel. Pan fu farw Maredudd, aeth Gwynedd i Gynan ap Hywel ab Ieuaf, a’i rheolodd am chwe blynedd, o 999 OC hyd 1005, a thros Ddeheubarth mae’r croniclau bron yn tewi.[[cite:n0212a-lloyd-owain]]",
        "Eto, ysgrifennodd Lloyd, saif tair blynedd ar ddeg ei deyrnasiad allan yn erbyn y dryswch a fu o’u blaen, am i Faredudd ddal y gogledd a’r de ynghyd ac wynebu’r Saeson a’r Llychlynwyr yn eofn.[[cite:n0212a-lloyd-owain]] Cariodd ei ferch Angharad ei waed ymlaen at Ruffudd ap Llywelyn, y brenin nesaf i reoli Cymru gyfan, ac aeth pobl Môn a brynodd yn rhydd adref i’w hynys eu hunain. Swm bach yw ceiniog y pen i frenin gael ei gofio amdano, ond dyna fesur yr hyn a wnâi dros ei bobl.",
    ],
)

# ---------------------------------------------------------------- Dewi Sant
_c("n0212a-wade-life", ("Wade-Evans, 1923", "Wade-Evans, 1923"),
   "Life of St David (Rhygyfarch’s Life, translated), §§ 15–16, 36, 41–43", _WADEBY,
   ("§ 15: David with his disciples Aeddan, Eiludd and Ysvael came to Vallis Rosina, ‘which the Britons commonly call "
    "Hodnant’; when the first hearth was kindled the smoke ‘filled, as it seemed, the whole of the island and Ireland "
    "besides’; § 16: a chieftain and druid called Bwya, an Irishman, grieved that the kindler of that fire ‘shall excel all "
    "in power and renown’; a fever took his men on the way; their cattle died; they begged mercy and Bwya gave David ‘the "
    "whole of Vallis Rosina for a perpetual possession’; David answered kindly that their cattle would be restored; § 36: "
    "Aeddan made for Ireland and built a monastery called Guernin, Ferns; § 42: ‘almost a third part or fourth of Ireland "
    "is subject to David the Waterman’, where Maeddog, also Aeddan, was, to whom David gave a little bell called "
    "‘Cruedin’, carried across the sea by an angel; § 43: Modomnoc kept the bees; the swarm followed his ship three times; "
    "David blessed them, and Ireland, ‘wherein never could bees exist till that time, is enriched with abundance of honey’.",
    "§ 15: daeth Dewi gyda’i ddisgyblion Aeddan, Eiludd ac Ysfael i Vallis Rosina, ‘a eilw’r Brythoniaid yn gyffredin yn "
    "Hodnant’; pan gyneuwyd yr aelwyd gyntaf llanwodd y mwg, fel yr ymddangosai, yr ynys gyfan ac Iwerddon hefyd; § 16: "
    "gofidiai pennaeth a derwydd o’r enw Bwya, Gwyddel, y byddai cynheuwr y tân hwnnw’n rhagori ar bawb mewn grym a bri; "
    "daeth twymyn ar ei wŷr ar y ffordd; bu farw eu gwartheg; erfyniasant am drugaredd a rhoddodd Bwya i Ddewi holl Vallis "
    "Rosina yn feddiant tragwyddol; atebodd Dewi’n garedig y câi eu gwartheg eu hadfer; § 36: aeth Aeddan i Iwerddon a "
    "chododd fynachlog o’r enw Guernin, Ferns; § 42: mae bron traean neu bedwaredd ran o Iwerddon yn ddarostyngedig i Ddewi "
    "Ddyfrwr, lle’r oedd Maeddog, sydd hefyd yn Aeddan, y rhoddodd Dewi iddo gloch fach o’r enw ‘Cruedin’, a gariwyd dros "
    "y môr gan angel; § 43: Modomnoc a gadwai’r gwenyn; dilynodd yr haid ei long deirgwaith; bendithiodd Dewi hwy, ac "
    "mae Iwerddon, lle na allai gwenyn fyw cyn hynny, wedi’i chyfoethogi â digonedd o fêl."),
   _WADE)

_c("n0212a-wade-notes", ("Wade-Evans, 1923", "Wade-Evans, 1923"),
   "Life of St David, notes to §§ 16–17 (Bwya, Clegyr Vwya, Caerboias)", _WADEBY,
   ("The Latin text has Baia; Gwynfardd and Gerald call him Boia, the Welsh Life Boya; the name survives in Castell Clegyr "
    "Vwya, ‘the castle at Bwya’s Rock’, which lies ‘not a mile to the S.W. of Vallis Rosina’, a prong of igneous rock "
    "commanding the Alun valley; Leland wrote of ‘tokins of Caerboias Castel standing by Alen ryveret about a quarter of a "
    "myle lower then S. David’, which Wade-Evans places at Castell Penlan, formerly Castell Caer Vwya; Aeddan’s name "
    "survives at St Davids.",
    "Mae gan y testun Lladin Baia; geilw Gwynfardd a Gerallt ef yn Boia, a’r Fuchedd Gymraeg yn Boya; mae’r enw wedi "
    "goroesi yng Nghastell Clegyr Fwya, ‘y castell wrth Graig Bwya’, sydd lai na milltir i’r de-orllewin o Vallis Rosina, "
    "pigyn o graig igneaidd uwchben dyffryn Alun; ysgrifennodd Leland am olion ‘Caerboias Castel’ ger afonig Alun, chwarter "
    "milltir islaw Tyddewi, a leolir gan Wade-Evans yng Nghastell Penlan, gynt Castell Caer Fwya; mae enw Aeddan wedi "
    "goroesi yn Nhyddewi."),
   _WADE)

_c("n0212a-dwb-dewi", ("DWB", "Y Bywgraffiadur"), "DAVID (DEWI), Saint, founder and abbot-bishop of S. Davids, and patron saint of Wales",
   ("Thomas Jones, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Thomas Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("Annales Cambriae record his death s.a. 601, Chronicum Scotorum 588, and if Rhygyfarch’s Tuesday is right the date may "
    "be 589, the date in the Annals of Inisfallen; ‘the Waterman’ (Dyfrwr, Aquaticus) suggests the ascetic monks called "
    "‘aquatici’; named with Cadog and Gildas in the Catalogue of the Saints of Ireland (c. 730); 1 March his festival in "
    "the Martyrology of Oengus (c. 800); none of his churches in Wales lies north of a line from the mouth of the Wyre to "
    "Glasbury, suggesting ‘a more extreme and reformatory monastic movement’ beyond the areas of Illtud, Cadog and Gildas; "
    "Gerald’s Life and John of Tynemouth’s are based on Rhygyfarch, and the Welsh Life (1346) is a translation and "
    "adaptation; an awdl by Gwynfardd Brycheiniog holds traditions not in Rhygyfarch, and odes by Iolo Goch, Lewis Glyn "
    "Cothi and others; in 1398 Archbishop Arundel ordered his festival kept through the province, and in 1415 Chichele "
    "with the choir and nine lessons; after the Reformation it was no longer a religious festival, but revived in the "
    "18th century by patriotic societies it became the national festival of the Welsh.",
    "Mae Annales Cambriae yn cofnodi ei farwolaeth dan 601, Chronicum Scotorum dan 588, ac os yw dydd Mawrth Rhygyfarch yn "
    "gywir gall mai 589 yw’r dyddiad, sef dyddiad Annalau Inisfallen; awgryma ‘y Dyfrwr’ (Aquaticus) y mynaich asgetig a "
    "elwid yn ‘aquatici’; fe’i henwir gyda Chadog a Gildas yng Nghatalog Saint Iwerddon (tua 730); 1 Mawrth yw ei ŵyl ym "
    "Merthyrdraeth Oengus (tua 800); nid oes yr un o’i eglwysi yng Nghymru i’r gogledd o linell o aber afon Wyre i’r Clas-ar-"
    "Wy, sy’n awgrymu mudiad mynachaidd mwy eithafol a diwygiadol y tu hwnt i diriogaeth Illtud, Cadog a Gildas; seiliwyd "
    "Bucheddau Gerallt a John o Tynemouth ar Rygyfarch, ac mae’r Fuchedd Gymraeg (1346) yn gyfieithiad ac addasiad; mae "
    "awdl gan Wynfardd Brycheiniog yn cadw traddodiadau nad ydynt yn Rhygyfarch, a cheir awdlau gan Iolo Goch, Lewys Glyn "
    "Cothi ac eraill; yn 1398 gorchmynnodd yr Archesgob Arundel gadw ei ŵyl drwy’r dalaith, ac yn 1415 Chichele gyda’r côr "
    "a naw llith; wedi’r Diwygiad Protestannaidd peidiodd â bod yn ŵyl grefyddol, ond wedi’i hadfywio yn y ddeunawfed ganrif "
    "gan gymdeithasau gwladgarol daeth yn ŵyl genedlaethol y Cymry."),
   "https://biography.wales/article/s-DEWI-SAN-0600")

ADD["person:dewi-sant"] = dict(
    en=[
        "## The Fire in Glyn Rhosyn",
        "Rhygyfarch’s Life tells how Dewi first took possession of Glyn Rhosyn. He came there with three of his most faithful disciples, Aeddan, Eiludd and Ysfael, and a great company of others, to the place an angel had shown him, which the Britons called Hodnant. When they lit their first fire there, the smoke rose and circled until it seemed to cover the whole of the island, and Ireland too.[[cite:n0212a-wade-life]]",
        "Nearby lived an Irish chieftain and druid named Boia. Seeing the smoke from his fort, he was so troubled that he forgot his meal, for he knew, he told his wife, that whoever had lit that fire would surpass all in power and fame wherever its smoke had reached. He set out with his men to drive the newcomers away, but a fever came over them on the road and they could do no harm. When they returned home they found their cattle dead, and Boia and all his household came back to Dewi to beg for mercy, and gave him the whole of Glyn Rhosyn for ever. Dewi answered kindly that their cattle would live again, and when Boia reached home he found them alive and well.[[cite:n0212a-wade-life]]",
        "The story has left its mark on the map. A crag of rock less than a mile south-west of Glyn Rhosyn, looking over the valley of the Alun, is still called Clegyr Boia, Boia’s Rock, and the antiquary John Leland, in the reign of Henry VIII, saw the remains of ‘Caerboias Castel’ beside the little river, a quarter of a mile below St Davids.[[cite:n0212a-wade-notes]]",
        "## Aeddan, the Bell and the Bees",
        "The Life remembers Dewi’s pupils as well as his wonders, and through them it reaches across the sea. Aeddan, once he was fully taught, sailed to Ireland and built a monastery at Ferns, and he is the saint whom the Irish know as Maedóc. Dewi had given him a little bell called Cruedin, and when Aeddan sailed without it, the Life says, an angel carried it over the sea to him before his messenger could return. So close were the ties that Rhygyfarch could claim that a third or a fourth part of Ireland was ‘subject to David the Waterman’.[[cite:n0212a-wade-life]]",
        "Another disciple, Modomnoc, kept the monastery’s bees, tending the hives so that those in need might have something sweeter to eat. When at last he set sail for Ireland, the whole swarm followed his boat and settled on its prow. Three times he brought them home, unwilling to rob his brothers, and three times they followed him again, until Dewi blessed them and sent them with him, praying that the land they went to would be full of their offspring. And so, the Life says, Ireland, where no bees could live before, came to be rich in honey.[[cite:n0212a-wade-life]]",
        "## What the Annals Say",
        "Behind the stories stands a real man of the sixth century, and the annals of more than one nation remember him. The Annals of Wales put his death under the year AD 601; the Irish Chronicum Scotorum gives AD 588; and the Annals of Inisfallen give AD 589, the year that best fits Rhygyfarch’s tradition that he died on a Tuesday. In the Catalogue of the Saints of Ireland, of about AD 730, he is named with Cadog and Gildas, and in the Martyrology of Oengus, of about AD 800, the first of March is already kept as his feast.[[cite:n0212a-dwb-dewi]]",
        "Professor Thomas Jones, writing in the Dictionary of Welsh Biography, drew a careful picture from this evidence. Dewi’s name, the Waterman, Dyfrwr in Cymraeg and Aquaticus in Latin, suggests that he belonged to a group of monks known as the ‘aquatici’, who rejoiced in the hardness of their life. Not one of the churches named after him in Wales lies north of a line from the mouth of the river Wyre to Glasbury, and Jones thought that their spread shows where he and his followers worked: a stricter, reforming movement that carried the faith into country beyond the reach of Illtud, Cadog and Gildas.[[cite:n0212a-dwb-dewi]]",
        "## A Feast Kept Through the Ages",
        "Rhygyfarch’s Life became the root of all that followed. Gerald of Wales wrote his own Life of David from it, John of Tynemouth used it in the fourteenth century, and the Welsh Life of 1346 is a translation and adaptation of it. The poet Gwynfardd Brycheiniog, in the age of the princes, sang an awdl to Dewi that keeps traditions not found in Rhygyfarch, and later poets, Iolo Goch and Lewis Glyn Cothi among them, sang his praise in their turn.[[cite:n0212a-dwb-dewi]]",
        "His feast spread far beyond Wales. In 1398 Archbishop Arundel of Canterbury commanded that it be kept throughout his whole province, and in 1415 Archbishop Chichele ordered it to be celebrated with the full choir and nine lessons. After the Reformation it was no longer kept as a church festival, but the Cymry never stopped honouring the memory of their saint, and when patriotic societies took it up again in the eighteenth century, the first of March became the national festival that Wales keeps today.[[cite:n0212a-dwb-dewi]]",
    ],
    cy=[
        "## Y Tân yng Nglyn Rhosyn",
        "Mae Buchedd Rhygyfarch yn adrodd sut y cymerodd Dewi feddiant o Lyn Rhosyn gyntaf. Daeth yno gyda thri o’i ddisgyblion ffyddlonaf, Aeddan, Eiludd ac Ysfael, a chwmni mawr o rai eraill, i’r lle a ddangosodd angel iddo, a alwai’r Brythoniaid yn Hodnant. Pan gyneuasant eu tân cyntaf yno, cododd y mwg a chylchu nes yr ymddangosai ei fod yn gorchuddio’r ynys gyfan, ac Iwerddon hefyd.[[cite:n0212a-wade-life]]",
        "Gerllaw trigai pennaeth a derwydd o Wyddel o’r enw Boia. Pan welodd y mwg o’i gaer, fe’i cythryblwyd gymaint nes iddo anghofio’i bryd bwyd, oherwydd gwyddai, meddai wrth ei wraig, y byddai pwy bynnag a gyneuodd y tân hwnnw’n rhagori ar bawb mewn grym a bri ym mhob man y cyrhaeddodd ei fwg. Aeth allan gyda’i wŷr i yrru’r newydd-ddyfodiaid ymaith, ond daeth twymyn drostynt ar y ffordd ac ni allent wneud dim niwed. Pan ddychwelasant adref cawsant eu gwartheg yn farw, a daeth Boia a’i holl dylwyth yn ôl at Ddewi i erfyn am drugaredd, a rhoesant iddo holl Lyn Rhosyn am byth. Atebodd Dewi’n garedig y byddai eu gwartheg yn byw eto, a phan gyrhaeddodd Boia adref cafodd hwy’n fyw ac yn iach.[[cite:n0212a-wade-life]]",
        "Mae’r stori wedi gadael ei hôl ar y map. Gelwir clogwyn o graig lai na milltir i’r de-orllewin o Lyn Rhosyn, uwchben dyffryn Alun, yn Glegyr Boia hyd heddiw, a gwelodd yr hynafiaethydd John Leland, yn nheyrnasiad Harri VIII, olion ‘Caerboias Castel’ ar lan yr afonig, chwarter milltir islaw Tyddewi.[[cite:n0212a-wade-notes]]",
        "## Aeddan, y Gloch a’r Gwenyn",
        "Mae’r Fuchedd yn cofio disgyblion Dewi yn ogystal â’i wyrthiau, a thrwyddynt mae’n estyn dros y môr. Wedi iddo gael ei ddysgu’n llawn, hwyliodd Aeddan i Iwerddon a chododd fynachlog yn Ferns, ac ef yw’r sant a adwaen y Gwyddelod fel Maedóc. Roedd Dewi wedi rhoi iddo gloch fach o’r enw Cruedin, a phan hwyliodd Aeddan hebddi, medd y Fuchedd, cariodd angel hi dros y môr ato cyn y gallai ei negesydd ddychwelyd. Mor glòs oedd y cysylltiad nes y gallai Rhygyfarch honni bod traean neu bedwaredd ran o Iwerddon ‘yn ddarostyngedig i Ddewi Ddyfrwr’.[[cite:n0212a-wade-life]]",
        "Disgybl arall, Modomnoc, a gadwai wenyn y fynachlog, gan ofalu am y cychod fel y câi’r anghenus rywbeth melysach i’w fwyta. Pan hwyliodd o’r diwedd am Iwerddon, dilynodd yr haid gyfan ei gwch ac ymgartrefu ar ei flaen. Deirgwaith daeth â hwy adref, heb fod yn fodlon ysbeilio’i frodyr, a theirgwaith dilynasant ef eto, nes i Ddewi eu bendithio a’u hanfon gydag ef, gan weddïo y byddai’r wlad yr aent iddi’n llawn o’u hepil. Ac felly, medd y Fuchedd, daeth Iwerddon, lle na allai gwenyn fyw cynt, yn gyfoethog o fêl.[[cite:n0212a-wade-life]]",
        "## Yr Hyn a Ddywed yr Annalau",
        "Y tu ôl i’r straeon saif gŵr go iawn o’r chweched ganrif, ac mae annalau mwy nag un genedl yn ei gofio. Mae Annales Cambriae yn gosod ei farwolaeth dan y flwyddyn 601 OC; rhydd y Chronicum Scotorum Gwyddelig 588 OC; ac mae Annalau Inisfallen yn rhoi 589 OC, y flwyddyn sy’n gweddu orau i draddodiad Rhygyfarch iddo farw ar ddydd Mawrth. Yng Nghatalog Saint Iwerddon, o tua 730 OC, fe’i henwir gyda Chadog a Gildas, ac ym Merthyrdraeth Oengus, o tua 800 OC, cedwir y cyntaf o Fawrth eisoes yn ŵyl iddo.[[cite:n0212a-dwb-dewi]]",
        "Lluniodd yr Athro Thomas Jones, yn ysgrifennu yn y Bywgraffiadur Cymreig, ddarlun gofalus o’r dystiolaeth hon. Awgryma enw Dewi, y Dyfrwr, Aquaticus yn Lladin, ei fod yn perthyn i garfan o fynaich a elwid yr ‘aquatici’, a ymhyfrydai yng nghaledi eu bywyd. Nid oes yr un o’r eglwysi a enwir ar ei ôl yng Nghymru i’r gogledd o linell o aber afon Wyre i’r Clas-ar-Wy, a thybiai Jones fod eu lledaeniad yn dangos lle bu ef a’i ddilynwyr yn gweithio: mudiad llymach, diwygiadol, a gariodd y ffydd i wlad y tu hwnt i gyrraedd Illtud, Cadog a Gildas.[[cite:n0212a-dwb-dewi]]",
        "## Gŵyl a Gadwyd ar Hyd yr Oesoedd",
        "Daeth Buchedd Rhygyfarch yn wreiddyn i’r cyfan a ddilynodd. Ysgrifennodd Gerallt Gymro ei Fuchedd Dewi ei hun ohoni, defnyddiodd John o Tynemouth hi yn y bedwaredd ganrif ar ddeg, ac mae Buchedd Gymraeg 1346 yn gyfieithiad ac addasiad ohoni. Canodd y bardd Gwynfardd Brycheiniog, yn oes y tywysogion, awdl i Ddewi sy’n cadw traddodiadau nas ceir yn Rhygyfarch, a chanodd beirdd diweddarach, Iolo Goch a Lewys Glyn Cothi yn eu plith, ei glod yn eu tro.[[cite:n0212a-dwb-dewi]]",
        "Ymledodd ei ŵyl ymhell y tu hwnt i Gymru. Yn 1398 gorchmynnodd yr Archesgob Arundel o Gaergaint ei chadw drwy ei holl dalaith, ac yn 1415 gorchmynnodd yr Archesgob Chichele ei dathlu gyda’r côr llawn a naw llith. Wedi’r Diwygiad Protestannaidd ni chedwid hi mwyach yn ŵyl eglwysig, ond ni pheidiodd y Cymry erioed ag anrhydeddu coffadwriaeth eu sant, a phan ailgydiodd cymdeithasau gwladgarol ynddi yn y ddeunawfed ganrif, daeth y cyntaf o Fawrth yn ŵyl genedlaethol a gedwir gan Gymru heddiw.[[cite:n0212a-dwb-dewi]]",
    ],
)

# ---------------------------------------------------------------- The Book of Taliesin
_c("n0212a-skene-argoed", ("Skene 1868", "Skene 1868"),
   "The Four Ancient Books of Wales, vol. I, pp. 365–366: ‘The Affair of Argoed Llwyfain’ (Book of Taliesin XXXV)", _SKENEBY,
   ("‘In the morning of Saturday there was a great battle, From when the sun rose until it gained its height, Flamdwyn "
    "hastened in four hosts Godeu and Reged to overwhelm. They extended from Argoed to Arvynyd … Flamdwyn called out again, "
    "of great impetuosity, Will they give hostages? are they ready? Owain answered, Let the gashing appear, They will not "
    "give, they are not, they are not ready. And Ceneu, son of Coel, would be an irritated lion Before he would give a "
    "hostage to any one. Urien called out again, the lord of the cultivated region … Let us raise a banner above the "
    "mountain … And let us raise our spears over the heads of men, And rush upon Flamdwyn in his army … There was many a "
    "corpse. The ravens were red from the warring of men … And until I fail in old age, In the sore necessity of death, May "
    "I not be smiling, If I praise not Urien.’",
    "Cyfieithiad Saesneg Skene o ‘Gwaith Argoed Llwyfain’: brwydr fawr fore Sadwrn, o godiad haul hyd ganol dydd; "
    "Fflamddwyn yn brysio mewn pedwar llu i oresgyn Goddeu a Rheged, o Argoed hyd Arfynydd; Fflamddwyn yn galw a roddent "
    "wystlon, a oeddent yn barod; Owain yn ateb na roddent, nad oeddent, nad oeddent yn barod; Ceneu fab Coel yn llew "
    "cynddeiriog cyn rhoi gwystl i neb; Urien, arglwydd y wlad drin, yn galw i godi baner uwch y mynydd, codi gwaywffyn "
    "uwch pennau gwŷr a rhuthro ar Fflamddwyn a’i lu; llawer celain, a’r brain yn goch gan ryfel gwŷr; a’r addewid i "
    "foli Urien hyd henaint."),
   _SKENE1)

_c("n0212a-skene-gwenystrad", ("Skene 1868", "Skene 1868"),
   "The Four Ancient Books of Wales, vol. I, pp. 343–344: the Battle of Gwenystrad (Book of Taliesin XXXI)", _SKENEBY,
   ("‘The men of Catraeth arose with the dawn … At Gwenystrad, continuously offerers of battle … like the wave loud roaring "
    "over the beach, I saw valiant men in battle array … I saw a brow covered with rage on Urien, When he furiously "
    "attacked his foes at the white stone Of Galystem … And until I fail in old age, In the sore necessity of death, May "
    "I not be smiling, If I praise not Urien.’ The same closing lines follow the next poem, Book of Taliesin XXXII.",
    "Cyfieithiad Saesneg Skene o ‘Gwaith Gwen Ystrad’: gwŷr Catraeth yn codi gyda’r wawr; yng Ngwen Ystrad, yn cynnig "
    "brwydr yn ddi-baid; fel y don yn rhuo’n uchel dros y traeth, gwelodd y bardd wŷr dewr yn eu rhengoedd; gwelodd ael "
    "Urien dan gynddaredd pan ymosododd ar ei elynion wrth y maen gwyn; a’r cau, ‘Ac yny vallwyf i hen’, nad oes llawenydd "
    "iddo oni fola Urien. Daw’r un llinellau ar ddiwedd y gerdd nesaf, Llyfr Taliesin XXXII."),
   _SKENE1)

_c("n0212a-skene-owain", ("Skene 1868", "Skene 1868"),
   "The Four Ancient Books of Wales, vol. I, pp. 366–367: ‘The Death-song of Owain’ (Book of Taliesin XLIV)", _SKENEBY,
   ("‘The soul of Owain son of Urien. May its Lord consider its need. The chief of Reged, the heavy sward conceals him … A "
    "low cell (contains) the renowned protector of bards … The reaper of the tenacious foes. The offspring of his father "
    "and grandfather. When Flamdwyn killed Owain, there was not one greater than he sleeping … A worthy man, upon his "
    "many-coloured trappings, he would give horses to those that asked … The soul of Owain, son of Urien.’",
    "Cyfieithiad Saesneg Skene o ‘Farwnad Owain’: enaid Owain fab Urien, boed i’w Arglwydd ystyried ei angen; pennaeth "
    "Rheged dan y dywarchen drom; amddiffynnydd enwog y beirdd mewn cell isel; medelwr y gelynion cyndyn; pan laddodd "
    "Fflamddwyn Owain nid oedd un mwy nag ef yn cysgu; gŵr teilwng a roddai feirch i’r sawl a ofynnai; ac yn cloi, enaid "
    "Owain fab Urien."),
   _SKENE1)

_c("n0212a-dwb-taliesin", ("DWB", "Y Bywgraffiadur"), "TALIESIN, a bard who sang in the second half of the 6th century",
   ("Sir Ifor Williams, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Syr Ifor Williams, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959"),
   ("The ancient poems ‘number about a dozen, but the manuscript contains many poems which cannot be dated before the 9th "
    "and the 10th centuries’; poems were wrongly attributed to Taliesin which formed part of a tale put together later, "
    "possibly in the 9th century, whose chief character is Gwion Bach, who swallowed the three drops from the cauldron of "
    "Ceridwen and was reborn ‘iesin ei dalcen’, knowing past, present and future; this Taliesin sang to Elphin ap Gwyddno, "
    "his exploits told in ‘Hanes Taliesin’; he became much more popular than the historical Taliesin, as the Gogynfeirdd "
    "show; it is easy to apportion the book between the two (except the religious poems); the Gwion Taliesin is located in "
    "the Bala Lake district, at Maelgwn’s court at Degannwy and at Elphin’s court; the historical Taliesin by his own words "
    "was not one of Urien’s subjects but journeyed to the chieftains of the North; a eulogy to Cynan ap Brochfael suggests "
    "he was a native of Powys, ‘the part of Wales that was nearest to Strathclyde’, convenient for a journey to Elfed "
    "(‘Elmet,’ near Leeds), Gwallawg, Rheged and Urien; by a note in Nennius’s Historia Brittonum he sang at the time of "
    "the fighting against Ida and his sons, a contemporary of Neirin; the chief leader of the Britons was Urbgen, Urien "
    "Rheged ap Cynfarch, with Rhydderch Hen, Gwallawg and Morgant against Hussa son of Ida, while Urien and his sons "
    "fought Deodric son of Ida; Lloyd gives Theodoric 572–9 and Hussa 585–92; Cynan Garwyn was father of the Selyf killed "
    "at the battle of Chester (613 or 615).",
    "Mae’r hen gerddi tua dwsin o ran nifer, ond mae yn y llawysgrif lawer o gerddi na ellir eu dyddio cyn y nawfed a’r "
    "ddegfed ganrif; priodolwyd i Daliesin ar gam gerddi a oedd yn rhan o chwedl a luniwyd yn ddiweddarach, efallai yn y "
    "nawfed ganrif, a’i phrif gymeriad yw Gwion Bach, a lyncodd y tri diferyn o bair Ceridwen ac a aileni ‘iesin ei "
    "dalcen’, yn gwybod y gorffennol, y presennol a’r dyfodol; canodd y Taliesin hwn i Elffin ap Gwyddno, a’i anturiaethau "
    "yn ‘Hanes Taliesin’; daeth yn llawer mwy poblogaidd na’r Taliesin hanesyddol, fel y dengys y Gogynfeirdd; mae’n hawdd "
    "rhannu’r llyfr rhwng y ddau (ac eithrio’r cerddi crefyddol); lleolir Taliesin Gwion yn ardal Llyn Tegid, yn llys "
    "Maelgwn yn Negannwy ac yn llys Elffin; yn ôl ei eiriau ei hun nid oedd y Taliesin hanesyddol yn ddeiliad i Urien "
    "ond teithiodd at benaethiaid y Gogledd; mae moliant i Gynan ap Brochfael yn awgrymu mai brodor o Bowys ydoedd, y rhan "
    "o Gymru agosaf at Ystrad Clud, yn gyfleus i daith i Elfed (ger Leeds), at Wallawg, Rheged ac Urien; yn ôl nodyn yn "
    "Historia Brittonum Nennius canodd adeg yr ymladd yn erbyn Ida a’i feibion, yn gyfoeswr i Neirin; prif arweinydd y "
    "Brythoniaid oedd Urbgen, Urien Rheged ap Cynfarch, gyda Rhydderch Hen, Gwallawg a Morgant yn erbyn Hussa fab Ida, ac "
    "Urien a’i feibion yn erbyn Deodric fab Ida; rhydd Lloyd 572–9 i Theodoric a 585–92 i Hussa; Cynan Garwyn oedd tad y "
    "Selyf a laddwyd ym mrwydr Caer (613 neu 615)."),
   "https://biography.wales/article/s-TALI-ESI-0575")

_c("n0212a-dwb-ifor", ("DWB", "Y Bywgraffiadur"), "WILLIAMS, Sir IFOR (1881–1965), Welsh scholar",
   ("Thomas Parry, Dictionary of Welsh Biography, National Library of Wales",
    "Thomas Parry, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born at Pendinas, Tre-garth, Caernarfonshire, 16 April 1881, son of John Williams, slate-quarryman; an accident at "
    "Friars School left him bedridden for some years; University College of North Wales, Bangor, honours in Greek 1905 and "
    "Welsh 1906; personal chair as Professor of Welsh Literature 1920; the central topic of his research was the Hengerdd, "
    "the poetry associated with Aneirin, Taliesin and Llywarch Hen; he studied the glosses in old Latin manuscripts and the "
    "inscribed stones of the seventh and eighth centuries; ‘Ifor Williams showed that a poet of that name sang the praises "
    "of the kings of Powys and of the North in the sixth century, and that about a dozen of his poems have survived’, and "
    "that a folk tale about Taliesin developed early and was current until the 16th century at least; he interpreted poems "
    "in the ‘gap’, among them one in praise of the lord of Tenby and ‘Armes Prydain’; knighted in 1947.",
    "Ganed ym Mhendinas, Tregarth, sir Gaernarfon, 16 Ebrill 1881, mab John Williams, chwarelwr; gadawodd damwain yn Ysgol "
    "Friars ef yn orweiddiog am rai blynyddoedd; Coleg Prifysgol Gogledd Cymru, Bangor, anrhydedd mewn Groeg 1905 a "
    "Chymraeg 1906; cadair bersonol yn Athro Llenyddiaeth Gymraeg 1920; pwnc canolog ei ymchwil oedd yr Hengerdd, y "
    "farddoniaeth a gysylltir ag Aneirin, Taliesin a Llywarch Hen; astudiodd y glosau mewn hen lawysgrifau Lladin a’r "
    "meini arysgrifedig o’r seithfed a’r wythfed ganrif; dangosodd fod bardd o’r enw hwnnw wedi canu clodydd brenhinoedd "
    "Powys a’r Gogledd yn y chweched ganrif, a bod tua dwsin o’i gerddi wedi goroesi, a bod chwedl werin am Daliesin wedi "
    "datblygu’n gynnar ac yn fyw hyd yr unfed ganrif ar bymtheg o leiaf; dehonglodd gerddi’r ‘bwlch’, yn eu plith un i "
    "arglwydd Dinbych-y-pysgod ac ‘Armes Prydain’; urddwyd yn farchog yn 1947."),
   "https://biography.wales/article/s2-WILL-IFO-1881")

ADD["event:The Book of Taliesin"] = dict(
    en=[
        "## A Saturday Morning at Argoed Llwyfain",
        "Of all the poems in the book, the one that brings the sixth century closest is the song of the battle of Argoed Llwyfain. It opens on a Saturday morning, with a great battle that lasted ‘from when the sun rose until it gained its height’. Fflamddwyn, the Flame-bearer, the poet’s name for the enemy leader, came on in four hosts to overwhelm Goddeu and Rheged, and his men stretched from Argoed to Arfynydd.[[cite:n0212a-skene-argoed]]",
        "Then comes the demand, and the answer. Fflamddwyn called out: would they give hostages, were they ready? Owain, Urien’s son, answered for them all: they would not give, they were not, they were not ready. And Ceneu son of Coel, the poem adds, would be like an angry lion before he gave a hostage to anyone.[[cite:n0212a-skene-argoed]]",
        "Urien himself spoke next, ‘the lord of the cultivated region’, calling his kin to raise a banner above the mountain, to lift their spears over the heads of men, and to rush on Fflamddwyn and his army. The poem ends with the cost of that day: many a corpse, and ravens red from the warring of men.[[cite:n0212a-skene-argoed]] It is a short poem, but it holds a whole moment of history: the pride of a northern king of the Britons who would not bow, and the voice of a poet who stood near enough to hear it.",
        "## Until I Fail in Old Age",
        "The poems to Urien share a closing promise, a refrain that the poet set at the end of one song after another. In Skene’s English it runs: ‘And until I fail in old age, in the sore necessity of death, may I not be smiling, if I praise not Urien.’[[cite:n0212a-skene-gwenystrad]]",
        "The same words close the song of Gwen Ystrad, where the poet saw the men of Prydain in their battle array ‘like the wave loud roaring over the beach’, and Urien with ‘a brow covered with rage’ as he fell on his foes by the white stone. They close the song of Argoed Llwyfain too. In them the poet binds his whole life to his lord: as long as he lives, his joy will be in praising Urien.[[cite:n0212a-skene-gwenystrad]][[cite:n0212a-skene-argoed]]",
        "## The Death-Song of Owain",
        "When Owain fell, the poet sang his elegy, and the Book of Taliesin keeps it. It begins and ends with a prayer: ‘The soul of Owain son of Urien, may its Lord consider its need.’ The chief of Rheged now lies under the heavy turf, the renowned protector of bards in a low cell, and the poet remembers him as the reaper of stubborn foes, a man who would give horses to all who asked.[[cite:n0212a-skene-owain]]",
        "‘When Fflamddwyn killed Owain,’ the poem says, ‘there was not one greater than he sleeping.’ So the enemy who demanded hostages at Argoed Llwyfain returns at the end of the story, and the son who answered him so proudly is mourned by the same voice that praised him. Read together, the poems give the outline of a life: the young prince beside his father in battle, and the chief of Rheged laid in the earth.[[cite:n0212a-skene-owain]]",
        "## The Kings Who Fought Beside Urien",
        "The world of these poems is not only the poet’s. The Historia Brittonum, written in the ninth century, sets Taliesin in the time of the wars against Ida, king of the Northumbrians, and his sons, and names him as a poet of the same age as Aneirin, who sang the Gododdin. Sir Ifor Williams drew the history together from that note.[[cite:n0212a-dwb-taliesin]]",
        "The chief leader of the Britons in those wars, the Historia says, was Urbgen, that is Urien Rheged son of Cynfarch. Beside him it names three more kings, Rhydderch Hen, Gwallawg and Morgant, who fought with him against Hussa son of Ida, and it tells that Urien and his sons fought against Deodric son of Ida. Sir John Edward Lloyd, the historian of Wales, gave the years of Deodric’s reign as AD 572 to 579 and those of Hussa as AD 585 to 592, and so the battles of the poems can be set within a few years of real time.[[cite:n0212a-dwb-taliesin]]",
        "Gwallawg ap Lleenawg, one of those kings, has his own praise poem in the Book of Taliesin, and so does Cynan Garwyn son of Brochfael, king of Powys, whose son Selyf fell at the battle of Chester in AD 613 or 615. The old poems of the book and the oldest history of the Britons tell of the same men, the kings of the North and of Powys in the last years of the sixth century.[[cite:n0212a-dwb-taliesin]]",
        "## Two Taliesins",
        "The book holds poems of two very different kinds, and Sir Ifor Williams explained why. Besides the dozen or so old poems to Urien, Owain, Gwallawg and Cynan Garwyn, it holds many that cannot be older than the ninth or tenth centuries. Some of these, he showed, belonged to a story put together in a later age, perhaps in the ninth century, whose hero was Gwion Bach, the boy who swallowed the three drops from the cauldron of Ceridwen and was born again as Taliesin, who knew all things past, present and to come.[[cite:n0212a-dwb-taliesin]]",
        "That Taliesin of the story sang to Elffin ap Gwyddno, and his adventures are told in prose and verse in Hanes Taliesin. The story places him in the district of Bala Lake, at the court of Maelgwn Gwynedd at Deganwy, and at Elffin’s court. He became, Sir Ifor wrote, far more popular than the poet of history, as the poets of the princes show, and apart from the religious poems it is easy to divide the contents of the book between the two.[[cite:n0212a-dwb-taliesin]]",
        "Of the poet of history there is less certainty. By his own words he was not one of Urien’s people, but travelled to the chieftains of the North and stayed there to praise them. Because a praise poem to Cynan Garwyn of Powys is his, Sir Ifor thought he may have been a man of Powys, the part of Wales nearest to Strathclyde and the most convenient starting place for a journey to Elfed, near Leeds, to Gwallawg, and to Urien in Rheged.[[cite:n0212a-dwb-taliesin]]",
        "## Sir Ifor Williams and the Old Poems",
        "That understanding was the life’s work of one scholar. Ifor Williams was born at Pendinas, Tregarth, in Caernarfonshire, on 16 April 1881, the son of a slate quarryman. An accident at school left him bedridden for years, but he went on to the college at Bangor, took honours in Greek and then in Welsh, and in 1920 was made Professor of Welsh Literature there.[[cite:n0212a-dwb-ifor]]",
        "The heart of his research was the Hengerdd, the old poetry linked with Aneirin, Taliesin and Llywarch Hen. Before he could explain it, he had to learn how the language was written in the centuries between, from the glosses in old Latin manuscripts and from the inscribed stones of the seventh and eighth centuries. With that knowledge he showed that a poet named Taliesin sang the praises of the kings of Powys and of the North in the sixth century, that about a dozen of his poems have survived, and that a folk story about Taliesin grew up early and was still alive in Wales in the sixteenth century. He also explained poems that fall in the gap between the old poets and the poets of the princes, among them Armes Prydein and the poem in praise of the lord of Tenby, both kept in this book.[[cite:n0212a-dwb-ifor]]",
        "!! place-library",
        "He was knighted in 1947. Thanks to him, the book that one scribe copied in the fourteenth century, now kept in the National Library of Wales at Aberystwyth, can be read not as a jumble of riddles but as a record of more than one age of Welsh poetry, with the voice of a poet of the sixth century at its heart.[[cite:n0212a-dwb-ifor]]",
    ],
    cy=[
        "## Bore Sadwrn yn Argoed Llwyfain",
        "O’r holl gerddi yn y llyfr, yr un sy’n dod â’r chweched ganrif agosaf yw cân brwydr Argoed Llwyfain. Mae’n agor ar fore Sadwrn, gyda brwydr fawr a barhaodd ‘o pan gododd yr haul hyd pan gyrhaeddodd ei anterth’. Daeth Fflamddwyn, y Cludwr Fflam, enw’r bardd ar arweinydd y gelyn, mewn pedwar llu i oresgyn Goddeu a Rheged, ac ymestynnai ei wŷr o Argoed hyd Arfynydd.[[cite:n0212a-skene-argoed]]",
        "Yna daw’r galw, a’r ateb. Galwodd Fflamddwyn: a roddent wystlon, a oeddent yn barod? Atebodd Owain, mab Urien, drostynt i gyd: ni roddent, nid oeddent, nid oeddent yn barod. A byddai Ceneu fab Coel, ychwanega’r gerdd, fel llew dig cyn y rhoddai wystl i neb.[[cite:n0212a-skene-argoed]]",
        "Llefarodd Urien ei hun nesaf, ‘arglwydd y wlad drin’, gan alw ar ei geraint i godi baner uwch y mynydd, i godi eu gwaywffyn uwch pennau gwŷr, ac i ruthro ar Fflamddwyn a’i fyddin. Mae’r gerdd yn cloi gyda chost y dydd hwnnw: llawer celain, a brain yn goch gan ryfel gwŷr.[[cite:n0212a-skene-argoed]] Cerdd fer yw hi, ond mae’n dal eiliad gyfan o hanes: balchder un o frenhinoedd gogleddol y Brythoniaid na fynnai blygu, a llais bardd a safai’n ddigon agos i’w glywed.",
        "## Ac yny Vallwyf i Hen",
        "Mae’r cerddi i Urien yn rhannu addewid i gloi, cytgan a osododd y bardd ar ddiwedd un gân ar ôl y llall. Yn Saesneg Skene mae’n rhedeg: hyd nes y methaf mewn henaint, yn angen dygn angau, na fydded i mi wenu oni folaf Urien.[[cite:n0212a-skene-gwenystrad]]",
        "Mae’r un geiriau’n cloi cân Gwen Ystrad, lle gwelodd y bardd wŷr Prydain yn eu rhengoedd ‘fel y don yn rhuo’n uchel dros y traeth’, ac Urien ag ‘ael dan gynddaredd’ wrth iddo ruthro ar ei elynion ger y maen gwyn. Maent yn cloi cân Argoed Llwyfain hefyd. Ynddynt mae’r bardd yn rhwymo’i fywyd cyfan wrth ei arglwydd: cyhyd ag y bydd byw, yn moli Urien y bydd ei lawenydd.[[cite:n0212a-skene-gwenystrad]][[cite:n0212a-skene-argoed]]",
        "## Marwnad Owain",
        "Pan syrthiodd Owain, canodd y bardd ei farwnad, ac mae Llyfr Taliesin yn ei chadw. Mae’n dechrau ac yn diweddu â gweddi: ‘Enaid Owain fab Urien, boed i’w Arglwydd ystyried ei angen.’ Mae pennaeth Rheged yn awr yn gorwedd dan y dywarchen drom, amddiffynnydd enwog y beirdd mewn cell isel, ac mae’r bardd yn ei gofio fel medelwr gelynion cyndyn, gŵr a roddai feirch i bawb a ofynnai.[[cite:n0212a-skene-owain]]",
        "‘Pan laddodd Fflamddwyn Owain,’ medd y gerdd, ‘nid oedd un mwy nag ef yn cysgu.’ Felly mae’r gelyn a fynnodd wystlon yn Argoed Llwyfain yn dychwelyd ar ddiwedd y stori, a galerir am y mab a’i hatebodd mor falch gan yr un llais a’i molodd. O’u darllen gyda’i gilydd, mae’r cerddi’n rhoi amlinell bywyd: y tywysog ifanc wrth ochr ei dad mewn brwydr, a phennaeth Rheged wedi’i osod yn y pridd.[[cite:n0212a-skene-owain]]",
        "## Y Brenhinoedd a Ymladdodd wrth Ochr Urien",
        "Nid i’r bardd yn unig y perthyn byd y cerddi hyn. Mae’r Historia Brittonum, a ysgrifennwyd yn y nawfed ganrif, yn gosod Taliesin yn amser y rhyfeloedd yn erbyn Ida, brenin y Northumbriaid, a’i feibion, ac yn ei enwi’n fardd o’r un oes ag Aneirin, a ganodd y Gododdin. Tynnodd Syr Ifor Williams yr hanes ynghyd o’r nodyn hwnnw.[[cite:n0212a-dwb-taliesin]]",
        "Prif arweinydd y Brythoniaid yn y rhyfeloedd hynny, medd yr Historia, oedd Urbgen, sef Urien Rheged fab Cynfarch. Wrth ei ochr mae’n enwi tri brenin arall, Rhydderch Hen, Gwallawg a Morgant, a ymladdodd gydag ef yn erbyn Hussa fab Ida, ac mae’n adrodd i Urien a’i feibion ymladd yn erbyn Deodric fab Ida. Rhoddodd Syr John Edward Lloyd, hanesydd Cymru, flynyddoedd teyrnasiad Deodric fel 572 hyd 579 OC a rhai Hussa fel 585 hyd 592 OC, ac felly gellir gosod brwydrau’r cerddi o fewn ychydig flynyddoedd i’w hamser go iawn.[[cite:n0212a-dwb-taliesin]]",
        "Mae gan Wallawg ap Lleenawg, un o’r brenhinoedd hynny, ei gerdd foliant ei hun yn Llyfr Taliesin, ac felly hefyd Gynan Garwyn fab Brochfael, brenin Powys, y syrthiodd ei fab Selyf ym mrwydr Caer yn 613 neu 615 OC. Mae hen gerddi’r llyfr a hanes hynaf y Brythoniaid yn sôn am yr un gwŷr, brenhinoedd y Gogledd a Phowys ym mlynyddoedd olaf y chweched ganrif.[[cite:n0212a-dwb-taliesin]]",
        "## Dau Daliesin",
        "Mae’r llyfr yn dal cerddi o ddau fath gwahanol iawn, ac esboniodd Syr Ifor Williams pam. Heblaw’r dwsin neu fwy o hen gerddi i Urien, Owain, Gwallawg a Chynan Garwyn, mae’n dal llawer na allant fod yn hŷn na’r nawfed neu’r ddegfed ganrif. Perthynai rhai o’r rhain, dangosodd, i stori a luniwyd mewn oes ddiweddarach, efallai yn y nawfed ganrif, a’i harwr oedd Gwion Bach, y bachgen a lyncodd y tri diferyn o bair Ceridwen ac a aned eilwaith yn Daliesin, a wyddai bob peth a fu, sydd ac a fydd.[[cite:n0212a-dwb-taliesin]]",
        "Canodd Taliesin y stori i Elffin ap Gwyddno, ac adroddir ei anturiaethau mewn rhyddiaith a mydr yn Hanes Taliesin. Mae’r stori yn ei osod yn ardal Llyn Tegid, yn llys Maelgwn Gwynedd yn Negannwy, ac yn llys Elffin. Daeth, ysgrifennodd Syr Ifor, yn llawer mwy poblogaidd na bardd yr hanes, fel y dengys beirdd y tywysogion, ac ar wahân i’r cerddi crefyddol mae’n hawdd rhannu cynnwys y llyfr rhwng y ddau.[[cite:n0212a-dwb-taliesin]]",
        "Am fardd yr hanes mae llai o sicrwydd. Yn ôl ei eiriau ei hun nid oedd yn un o bobl Urien, ond teithiodd at benaethiaid y Gogledd ac aros yno i’w moli. Am mai ef biau cerdd foliant i Gynan Garwyn o Bowys, tybiai Syr Ifor y gallai fod yn ŵr o Bowys, y rhan o Gymru agosaf at Ystrad Clud a’r man cychwyn mwyaf cyfleus i daith i Elfed, ger Leeds, at Wallawg, ac at Urien yn Rheged.[[cite:n0212a-dwb-taliesin]]",
        "## Syr Ifor Williams a’r Hen Gerddi",
        "Gwaith oes un ysgolhaig oedd y ddealltwriaeth honno. Ganed Ifor Williams ym Mhendinas, Tregarth, yn sir Gaernarfon, ar 16 Ebrill 1881, yn fab i chwarelwr llechi. Gadawodd damwain yn yr ysgol ef yn orweiddiog am flynyddoedd, ond aeth ymlaen i’r coleg ym Mangor, cymerodd anrhydedd mewn Groeg ac yna yn y Gymraeg, ac yn 1920 fe’i gwnaed yn Athro Llenyddiaeth Gymraeg yno.[[cite:n0212a-dwb-ifor]]",
        "Calon ei ymchwil oedd yr Hengerdd, yr hen farddoniaeth a gysylltir ag Aneirin, Taliesin a Llywarch Hen. Cyn y gallai ei hesbonio, bu’n rhaid iddo ddysgu sut yr ysgrifennid yr iaith yn y canrifoedd rhwng, o’r glosau mewn hen lawysgrifau Lladin ac o feini arysgrifedig y seithfed a’r wythfed ganrif. Gyda’r wybodaeth honno dangosodd fod bardd o’r enw Taliesin wedi canu clodydd brenhinoedd Powys a’r Gogledd yn y chweched ganrif, fod tua dwsin o’i gerddi wedi goroesi, a bod stori werin am Daliesin wedi tyfu’n gynnar a’i bod yn dal yn fyw yng Nghymru yn yr unfed ganrif ar bymtheg. Esboniodd hefyd gerddi sy’n syrthio yn y bwlch rhwng yr hen feirdd a beirdd y tywysogion, yn eu plith Armes Prydein a’r gerdd i foli arglwydd Dinbych-y-pysgod, y ddwy yn y llyfr hwn.[[cite:n0212a-dwb-ifor]]",
        "!! place-library",
        "Fe’i hurddwyd yn farchog yn 1947. Diolch iddo ef, gellir darllen y llyfr a gopïodd un ysgrifydd yn y bedwaredd ganrif ar ddeg, a gedwir yn awr yn Llyfrgell Genedlaethol Cymru yn Aberystwyth, nid fel cybolfa o bosau ond fel cofnod o fwy nag un oes ym marddoniaeth Gymraeg, gyda llais bardd o’r chweched ganrif yn ei chalon.[[cite:n0212a-dwb-ifor]]",
    ],
)
