"""More for the kingdom pages still under a three-minute read (Ifan, 18 November 2026), second set. See src/realm_rich.py."""
CITES = {}
ADD = {}

LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
GERALD = "https://archive.org/stream/itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt"
WCD = "https://archive.org/download/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000/A%20Welsh%20Classical%20Dictionary%3B%20People%20in%20History%20and%20Legend%20up%20to%20about%20A.D.%201000_djvu.txt"
BRUT = "https://maryjones.us/ctexts/brut_y_tywysogion.html"

CITES["r3b-lloyd-ceredigion"] = dict(
    short=("Lloyd, History of Wales, 1911", "Lloyd, History of Wales, 1911"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter VIII (pp. 257–259)",
    by=("J. E. Lloyd, Longmans, Green and Co., 1911", "J. E. Lloyd, Longmans, Green and Co., 1911"),
    note=("Ceredigion was a land of four cantrefi and ten commotes; Penweddig (Geneu’r Glyn, Perfedd, Creuddyn) with Pendinas or Dinas Maelor and the clas of Llanbadarn Fawr; Mefenydd, Anhuniog and Pennardd with Llanddewi Brefi; below Aeron, Caerwedros, Mabwnion and two commotes on the Teifi, a river of salmon and coracles, where beavers still built in Gerald’s day.",
          "Gwlad o bedwar cantref a deg cwmwd oedd Ceredigion; Penweddig (Geneu’r Glyn, Perfedd, Creuddyn) gyda Phendinas neu Ddinas Maelor a chlas Llanbadarn Fawr; Mefenydd, Anhuniog a Phennardd gyda Llanddewi Brefi; is Aeron, Caerwedros, Mabwnion a dau gwmwd ar y Teifi, afon eogiaid a chyryglau, lle’r oedd afancod yn dal i adeiladu yn nyddiau Gerallt."),
    url=LLOYD1, lang="en")

CITES["r3b-brut-1176"] = dict(
    short=("Brut y Tywysogion, 1176–1177", "Brut y Tywysogion, 1176–1177"),
    t="Brut y Tywysogion, or the Chronicle of the Princes, years 1176 and 1177",
    by=("ed. and trans. John Williams ab Ithel, Rolls Series, 1860", "gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, 1860"),
    note=("In 1176 the Lord Rhys held a grand festival at the castle of Aberteifi, proclaimed a year before, with two chairs, one for bards and poets and one for harpers, fiddlers and pipers; the son of Cibon the fiddler won the music, the men of Gwynedd the poetry. In 1177 Rhys built the castle of Rhaeadr Gwy.",
          "Yn 1176 cynhaliodd yr Arglwydd Rhys ŵyl fawr yng nghastell Aberteifi, a gyhoeddwyd flwyddyn ymlaen llaw, gyda dwy gadair, un i’r beirdd a’r prydyddion ac un i’r telynorion, y crythorion a’r pibyddion; mab Cibon y crythor a enillodd y gerdd, a gwŷr Gwynedd y farddoniaeth. Yn 1177 adeiladodd Rhys gastell Rhaeadr Gwy."),
    url=BRUT, lang="en")

CITES["r3b-gerald-lake"] = dict(
    short=("Gerald, Itinerary, I.2", "Gerallt, Hanes y Daith, I.2"),
    t="The Itinerary through Wales, book I, chapter 2 (Everyman edition, pp. 31–32)",
    by=("Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman’s Library, J. M. Dent, 1908", "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, J. M. Dent, 1908"),
    note=("In the reign of Henry I, Gruffudd ap Rhys ap Tewdwr passed the lake of Brycheiniog with Milo, earl of Hereford, and Payn FitzJohn; by an old Welsh saying the birds would sing at the command of the natural prince; the Normans commanded in vain, Gruffudd prayed and commanded, and the birds beat the water with their wings and cried aloud; the king said the Welsh were the rightful inheritors of the land.",
          "Yn nheyrnasiad Harri I aeth Gruffudd ap Rhys ap Tewdwr heibio i lyn Brycheiniog gyda Milo, iarll Henffordd, a Payn FitzJohn; yn ôl hen ddywediad Cymreig byddai’r adar yn canu ar orchymyn y tywysog naturiol; gorchmynnodd y Normaniaid yn ofer, gweddïodd Gruffudd a gorchymyn, a churodd yr adar y dŵr â’u hadenydd a gweiddi’n uchel; dywedodd y brenin mai’r Cymry oedd gwir etifeddion y wlad."),
    url=GERALD, lang="en")

CITES["r3b-gerald-gwrtheyrnion"] = dict(
    short=("Gerald, Itinerary, I.1", "Gerallt, Hanes y Daith, I.1"),
    t="The Itinerary through Wales, book I, chapter 1 (Everyman edition, pp. 15–16, with the editor’s notes)",
    by=("Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman’s Library, J. M. Dent, 1908", "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, J. M. Dent, 1908"),
    note=("In Gwrtheyrnion, in the church of Saint Germanus (now St Harmon, near Rhaeadr), was a staff of Saint Curig covered with gold and silver, shaped like a cross at the top, which healed the sick who came to it with an offering of a penny.",
          "Yng Ngwrtheyrnion, yn eglwys Sant Garmon (St Harmon heddiw, ger Rhaeadr), roedd ffon Sant Curig wedi’i gorchuddio ag aur ac arian, ar ffurf croes ar ei phen, a iachâi’r cleifion a ddeuai ati gydag offrwm o geiniog."),
    url=GERALD, lang="en")

CITES["r3b-gerald-demetia"] = dict(
    short=("Gerald, Itinerary, I.12", "Gerallt, Hanes y Daith, I.12"),
    t="The Itinerary through Wales, book I, chapter 12, ‘Of Penbroch’, and the introduction (Everyman edition)",
    by=("Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman’s Library, J. M. Dent, 1908", "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, J. M. Dent, 1908"),
    note=("Gerald describes Manorbier, his boyhood home, and says Dyfed (Demetia) with its seven cantrefi is the most beautiful and most powerful district of Wales, Penfro the finest part of it; the country is well supplied with corn, sea-fish and wines, and has a healthy air from its nearness to Ireland.",
          "Mae Gerallt yn disgrifio Maenorbŷr, cartref ei blentyndod, ac yn dweud mai Dyfed gyda’i saith cantref yw’r rhan harddaf a chryfaf o Gymru, a Phenfro y rhan orau ohoni; mae digon o ŷd, pysgod môr a gwin yno, ac awyr iach am ei bod yn agos at Iwerddon."),
    url=GERALD, lang="en")

CITES["r3b-wcd-elystan"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, ‘Elystan Glodrydd’",
    by=("Peter C. Bartrum, National Library of Wales, 1993", "Peter C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
    note=("Elystan Glodrydd, ‘the Renowned’, born about 975, ancestor of many families between Wye and Severn; his tribe is one of the Five Royal Tribes of Wales; the name comes from Æthelstan; his descendants first appear in 1075, when Gronwy and Llywelyn, sons of Cadwgon ab Elystan, are named in Brut y Tywysogion.",
          "Elystan Glodrydd, a anwyd tua 975, cyndad llawer o deuluoedd rhwng Gwy a Hafren; mae ei lwyth yn un o Bum Brenhinllwyth Cymru; daw’r enw o Æthelstan; mae ei ddisgynyddion yn ymddangos gyntaf yn 1075, pan enwir Gronwy a Llywelyn, meibion Cadwgon ab Elystan, ym Mrut y Tywysogion."),
    url=WCD, lang="en")

CITES["r3b-wcd-owainurien"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, ‘Owain ab Urien Rheged’",
    by=("Peter C. Bartrum, National Library of Wales, 1993", "Peter C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
    note=("Owain fought in his father’s wars; Ifor Williams held ‘Gwaith Argoed Llwyfain’ and ‘Marwnad Owain’ to be genuine poems of Taliesin; the battle was between Fflamddwyn and the army of Goddeu and Rheged; the death-song lines are quoted in Ifor Williams’s translation; Cynddelw recalls Owain at Argoed Llwyfain; the triads name him one of the Three Fair Princes.",
          "Ymladdodd Owain yn rhyfeloedd ei dad; credai Ifor Williams fod ‘Gwaith Argoed Llwyfain’ a ‘Marwnad Owain’ yn gerddi dilys gan Daliesin; roedd y frwydr rhwng Fflamddwyn a byddin Goddeu a Rheged; dyfynnir llinellau’r farwnad; mae Cynddelw yn cofio Owain yn Argoed Llwyfain; mae’r trioedd yn ei enwi’n un o Dri Theg Deyrn."),
    url=WCD, lang="en")

CITES["r3b-wcd-owainbeli"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, ‘Owain ap Beli’",
    by=("Peter C. Bartrum, National Library of Wales, 1993", "Peter C. Bartrum, Llyfrgell Genedlaethol Cymru, 1993"),
    note=("Owain ap Beli, king of Strathclyde, son of Beli ap Neithon, born about 600; the Annals of Tigernach (642) call him Ohan, king of the Britons, who slew Domnall Brecc at Strathcarron; Canu Aneirin names the slayer of Dyfnwal Frych as a grandson of Nwython; sons Elffin and Dyfnwal; seemingly succeeded by Gwriad.",
          "Owain ap Beli, brenin Ystrad Clud, mab Beli ap Neithon, a anwyd tua 600; mae Annalau Tigernach (642) yn ei alw’n Ohan, brenin y Brythoniaid, a laddodd Domnall Brecc yn Strathcarron; mae Canu Aneirin yn enwi lladdwr Dyfnwal Frych yn ŵyr i Nwython; meibion Elffin a Dyfnwal; Gwriad, mae’n debyg, a’i dilynodd."),
    url=WCD, lang="en")


ADD["ceredigion"] = dict(en=[
    "## Four cantrefi and ten commotes",
    "Ceredigion was always called a land of four cantrefi, but its people knew it best by its ten commotes. In the north lay Penweddig, ‘the uppermost cantref’, bounded on the south by the Ystwyth, with the three commotes of Geneu’r Glyn, Perfedd and Creuddyn. Here stood the hill fort of Pendinas, known of old as Dinas Maelor, and the great clas of Llanbadarn Fawr, mother church of the whole cantref. South of the Ystwyth lay Mefenydd, Anhuniog and Pennardd, which took in Tregaron, the site of Strata Florida, and Llanddewi Brefi, where the hill rose beneath Saint David’s feet as he spoke to the synod.[[cite:r3b-lloyd-ceredigion]]",
    "Below the Aeron lay four more commotes. Caerwedros ran along the coast to Llangrannog, and Mabwnion took in part of the rich Aeron valley, which Gwynfardd Brycheiniog, the White Bard, praised for its meadows of clover and its woods full of acorns. The last two lay along the Teifi, a river of salmon where the coracle men took great catches, and where beavers still built in the days of Gerald of Wales, when they were found in no other river of southern Britain.[[cite:r3b-lloyd-ceredigion]]",
    "## The festival at Aberteifi",
    "In 1176 the Lord Rhys held a grand festival in his castle at Aberteifi, Cardigan, proclaimed a year before throughout Wales, England, Prydyn and Ireland. He set two chairs as prizes, one for the bards and poets and one for the harpers, fiddlers and pipers. A young man of Rhys’s own court, son of Cibon the fiddler, won the chair for music, and the men of Gwynedd won the chair for poetry.[[cite:r3b-brut-1176]]",
], cy=[
    "## Pedwar cantref a deg cwmwd",
    "Gwlad o bedwar cantref oedd Ceredigion erioed, ond wrth ei deg cwmwd yr adwaenai ei phobl hi orau. Yn y gogledd roedd Penweddig, ‘y cantref gwarthaf’, a’r Ystwyth yn ffin iddo ar y de, gyda thri chwmwd Geneu’r Glyn, Perfedd a Chreuddyn. Yma safai bryngaer Pendinas, a elwid gynt yn Ddinas Maelor, a chlas mawr Llanbadarn Fawr, mam eglwys y cantref cyfan. I’r de o’r Ystwyth roedd Mefenydd, Anhuniog a Phennardd, a gynhwysai Dregaron, safle Ystrad Fflur, a Llanddewi Brefi, lle cododd y bryn dan draed Dewi Sant wrth iddo annerch y synod.[[cite:r3b-lloyd-ceredigion]]",
    "Is Aeron roedd pedwar cwmwd arall. Rhedai Caerwedros ar hyd yr arfordir i Langrannog, ac roedd Mabwnion yn cynnwys rhan o ddyffryn cyfoethog Aeron, a ganmolwyd gan Wynfardd Brycheiniog am ei ddolydd meillion a’i goedydd llawn mes. Gorweddai’r ddau olaf ar lan y Teifi, afon eogiaid lle câi’r cwryglwyr helfeydd mawr, a lle’r oedd afancod yn dal i adeiladu yn nyddiau Gerallt Gymro, pan nad oedd rhai mewn unrhyw afon arall yn ne Prydain.[[cite:r3b-lloyd-ceredigion]]",
    "## Yr ŵyl yn Aberteifi",
    "Yn 1176 cynhaliodd yr Arglwydd Rhys ŵyl fawr yn ei gastell yn Aberteifi, a gyhoeddwyd flwyddyn ymlaen llaw drwy Gymru, Lloegr, Prydyn ac Iwerddon. Gosododd ddwy gadair yn wobrau, un i’r beirdd a’r prydyddion ac un i’r telynorion, y crythorion a’r pibyddion. Gŵr ifanc o lys Rhys ei hun, mab Cibon y crythor, a enillodd gadair y gerdd dant, a gwŷr Gwynedd a enillodd gadair y farddoniaeth.[[cite:r3b-brut-1176]]",
])

ADD["brycheiniog"] = dict(en=[
    "## The birds of Llyn Syfaddan",
    "Gerald of Wales tells a story of the famous lake of Brycheiniog. In the reign of Henry I, Gruffudd ap Rhys ap Tewdwr passed by Llyn Syfaddan in winter, when it was covered with water-fowl of every kind. With him rode Milo, earl of Hereford and lord of Brycheiniog, and Payn FitzJohn, lord of Ewyas. Half in jest, Milo told him of an old saying in Wales: if the natural prince of the country came to the lake and ordered the birds to sing, they would obey him at once.[[cite:r3b-gerald-lake]]",
    "The two Normans gave the command first, and nothing happened. Then Gruffudd got down from his horse, knelt towards the east and prayed. Rising, he made the sign of the cross and spoke: ‘If thou hast caused me to descend lineally from the natural princes of Wales, I command these birds in thy name to declare it.’ At once the birds beat the water with their wings and cried aloud to proclaim him. When the king heard of it, Gerald says, he answered that the Welsh ‘are known to be the rightful inheritors of this land’.[[cite:r3b-gerald-lake]]",
], cy=[
    "## Adar Llyn Syfaddan",
    "Mae Gerallt Gymro yn adrodd hanes am lyn enwog Brycheiniog. Yn nheyrnasiad Harri I aeth Gruffudd ap Rhys ap Tewdwr heibio i Lyn Syfaddan yn y gaeaf, pan oedd yn llawn adar dŵr o bob math. Gydag ef marchogai Milo, iarll Henffordd ac arglwydd Brycheiniog, a Payn FitzJohn, arglwydd Ewias. Hanner o ddifrif, dywedodd Milo wrtho am hen ddywediad yng Nghymru: pe deuai tywysog naturiol y wlad at y llyn a gorchymyn i’r adar ganu, byddent yn ufuddhau iddo ar unwaith.[[cite:r3b-gerald-lake]]",
    "Y ddau Norman a orchmynnodd gyntaf, ac ni ddigwyddodd dim. Yna disgynnodd Gruffudd oddi ar ei geffyl, penliniodd tua’r dwyrain a gweddïo. Wrth godi, gwnaeth arwydd y groes a llefaru: ‘Os gwnaethost fi’n ddisgynnydd o dywysogion naturiol Cymru, rwy’n gorchymyn i’r adar hyn yn dy enw di ei gyhoeddi.’ Ar unwaith curodd yr adar y dŵr â’u hadenydd a gweiddi’n uchel i’w gyhoeddi. Pan glywodd y brenin, medd Gerallt, atebodd fod y Cymry ‘yn wir etifeddion y wlad hon’.[[cite:r3b-gerald-lake]]",
])

ADD["rheged"] = dict(en=[
    "## Owain ab Urien and Argoed Llwyfain",
    "Taliesin sang of Owain, son of Urien, as well as of his father, and Owain fought beside him in his wars against the English. In ‘Gwaith Argoed Llwyfain’, the Battle of Argoed Llwyfain, the army of Goddeu and Rheged stands against Fflamddwyn, with Urien and Owain both named, and the poet promises: ‘For a year will I sing a song to their victory!’ Sir Ifor Williams counted this poem and Owain’s death-song among the true work of Taliesin. Centuries later Cynddelw, in his death-song for Owain Gwynedd, still remembered Owain at Argoed Llwyfain.[[cite:r3b-wcd-owainurien]]",
    "In ‘Marwnad Owain’ Taliesin mourns the prince of Rheged who lies ‘under the heavy green sod’, and praises him as ‘reaper of enemies, strong of grip, like his father and grandfather’. When Owain killed Fflamddwyn, the poet says, ‘it was no more to him than falling asleep’; and the generous king ‘used to give horses to minstrels’. The Welsh triads count him among the Three Fair Princes of the Island of Britain.[[cite:r3b-wcd-owainurien]]",
], cy=[
    "## Owain ab Urien ac Argoed Llwyfain",
    "Canodd Taliesin i Owain fab Urien yn ogystal ag i’w dad, ac ymladdodd Owain wrth ei ochr yn ei ryfeloedd yn erbyn y Saeson. Yn ‘Gwaith Argoed Llwyfain’ mae byddin Goddeu a Rheged yn sefyll yn erbyn Fflamddwyn, gydag Urien ac Owain ill dau wedi’u henwi, ac mae’r bardd yn addo: ‘Am flwyddyn y canaf gân i’w buddugoliaeth!’ Roedd Syr Ifor Williams yn cyfrif y gerdd hon a marwnad Owain ymhlith gwir waith Taliesin. Ganrifoedd yn ddiweddarach roedd Cynddelw, yn ei farwnad i Owain Gwynedd, yn dal i gofio Owain yn Argoed Llwyfain.[[cite:r3b-wcd-owainurien]]",
    "Ym ‘Marwnad Owain’ mae Taliesin yn galaru am dywysog Rheged sy’n gorwedd ‘dan dywarchen drom werdd’, ac yn ei ganmol yn ‘fedelwr gelynion, cadarn ei afael, fel ei dad a’i daid’. Pan laddodd Owain Fflamddwyn, medd y bardd, ‘nid oedd fwy iddo na chysgu’; ac roedd y brenin hael ‘yn arfer rhoi meirch i’r beirdd’. Mae’r Trioedd yn ei gyfrif ymhlith Tri Theg Deyrn Ynys Prydain.[[cite:r3b-wcd-owainurien]]",
])

ADD["gwy-a-hafren"] = dict(en=[
    "## Elystan Glodrydd and the staff of Saint Curig",
    "Elystan Glodrydd, ‘the Renowned’, was born about 975, and many families of the land between Wye and Severn traced their line to him; his is counted one of the Five Royal Tribes of Wales. His name comes from the English Æthelstan. His family steps into the chronicle in 1075, when Brut y Tywysogion names Gronwy and Llywelyn, sons of his son Cadwgon.[[cite:r3b-wcd-elystan]]",
    "Gerald of Wales tells that in Gwrtheyrnion, in the church of Saint Germanus, known today as St Harmon, near Rhaeadr, there was a staff of Saint Curig, covered all over with gold and silver and shaped at the top like a cross. The sick who came to it with the offering of a penny, he says, were made well. In 1177 the Lord Rhys built a castle at Rhaeadr Gwy, in the same country.[[cite:r3b-gerald-gwrtheyrnion,r3b-brut-1176]]",
], cy=[
    "## Elystan Glodrydd a ffon Sant Curig",
    "Ganed Elystan Glodrydd tua 975, ac roedd llawer o deuluoedd y wlad rhwng Gwy a Hafren yn olrhain eu llinach iddo; cyfrifir ei lwyth yn un o Bum Brenhinllwyth Cymru. Daw ei enw o’r enw Saesneg Æthelstan. Mae ei deulu’n camu i’r cronicl yn 1075, pan enwir Gronwy a Llywelyn, meibion ei fab Cadwgon, ym Mrut y Tywysogion.[[cite:r3b-wcd-elystan]]",
    "Mae Gerallt Gymro yn adrodd bod ffon Sant Curig yng Ngwrtheyrnion, yn eglwys Sant Garmon, a elwir heddiw yn St Harmon, ger Rhaeadr, wedi’i gorchuddio drosti ag aur ac arian, ac ar ffurf croes ar ei phen. Byddai’r cleifion a ddeuai ati gydag offrwm o geiniog, medd ef, yn cael eu hiacháu. Yn 1177 adeiladodd yr Arglwydd Rhys gastell yn Rhaeadr Gwy, yn yr un wlad.[[cite:r3b-gerald-gwrtheyrnion,r3b-brut-1176]]",
])

ADD["dyfed"] = dict(en=[
    "## The fairest land in Wales",
    "Gerald of Wales grew up at Manorbier, a castle by the sea in Penfro, and no place in the world was so dear to him. He praised its corn, its sea-fish and the wines brought in by ship, and its healthy air, from its nearness to Ireland, and he wrote:[[cite:r3b-gerald-demetia]]",
    "> Demetia, therefore, with its seven cantreds, is the most beautiful, as well as the most powerful district of Wales; Penbroch, the finest part of the province of Demetia; and the place I have just described, the most delightful part of Penbroch. | Gerald of Wales, The Itinerary through Wales",
], cy=[
    "## Y wlad decaf yng Nghymru",
    "Cafodd Gerallt Gymro ei fagu ym Maenorbŷr, castell ar lan y môr ym Mhenfro, ac nid oedd unman yn y byd mor annwyl iddo. Canmolodd ei hŷd, ei physgod môr a’r gwin a ddeuai mewn llongau, a’i hawyr iach am ei bod yn agos at Iwerddon, ac ysgrifennodd:[[cite:r3b-gerald-demetia]]",
    "> Dyfed, felly, gyda’i saith cantref, yw’r ardal harddaf, a’r gryfaf hefyd, yng Nghymru; Penfro yw rhan orau talaith Dyfed; a’r lle a ddisgrifiais newydd, rhan hyfrytaf Penfro. | Gerallt Gymro, Hanes y Daith trwy Gymru",
])

ADD["ystrad-clud"] = dict(en=[
    "## Owain son of Beli in the old poems",
    "Owain was the son of Beli ap Neithon, as the Harleian genealogy has it, and was born about 600. The Irish Annals of Tigernach call him ‘Ohan, king of the Britons’, under the year 642. The poems of Aneirin remember his victory too: they name the man who slew Dyfnwal Frych, Domnall Brecc of the Scots, as a grandson of Nwython, and that grandson was Owain. His sons Elffin and Dyfnwal are recorded, and after him, it seems, the Rock of the Clyde passed to a king named Gwriad.[[cite:r3b-wcd-owainbeli]]",
], cy=[
    "## Owain fab Beli yn yr hen gerddi",
    "Mab Beli ap Neithon oedd Owain, yn ôl yr ach Harleaidd, a chafodd ei eni tua 600. Mae Annalau Gwyddelig Tigernach yn ei alw’n ‘Ohan, brenin y Brythoniaid’, dan y flwyddyn 642. Mae cerddi Aneirin yn cofio ei fuddugoliaeth hefyd: maent yn enwi’r gŵr a laddodd Dyfnwal Frych, Domnall Brecc o’r Albanwyr, yn ŵyr i Nwython, ac Owain oedd yr ŵyr hwnnw. Cofnodir ei feibion Elffin a Dyfnwal, ac ar ei ôl, mae’n debyg, aeth Craig Clud i frenin o’r enw Gwriad.[[cite:r3b-wcd-owainbeli]]",
])
