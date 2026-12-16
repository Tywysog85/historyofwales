"""Five-minute top-ups, batch b26c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD1 = ("J. E. Lloyd, A History of Wales, vol. I (1911)", "J. E. Lloyd, A History of Wales, cyf. I (1911)")
_LLOYD2 = ("J. E. Lloyd, A History of Wales, vol. II (1911)", "J. E. Lloyd, A History of Wales, cyf. II (1911)")
_L1 = ("Lloyd", "Lloyd")
_L1URL = "https://archive.org/details/historyofwalesfr01lloyuoft"
_L2URL = "https://archive.org/details/historyofwalesfr02lloyuoft"
_LIB = "https://historyofwales.cymru/en/library/"
_LBS = ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. IV (1913)",
        "S. Baring-Gould a J. Fisher, The Lives of the British Saints, cyf. IV (1913)")
_LBSURL = "https://archive.org/details/livesofbritishsa04bariuoft"
_HW = "A History of Wales from the Earliest Times to the Edwardian Conquest, "

# ================================================================ sources: Lloyd, vol. I
_c("f26c-lloyd1-rhodri", _L1, _HW + "vol. I, chapter X, pp. 326–329", _LLOYD1,
   ("Rhodri left six sons and his realm was divided; Anarawd as the eldest took Anglesey and the nearby parts of Gwynedd; Asser, "
    "their contemporary, says the sons were a vigorous brood working strenuously together against the remaining dynasties of the "
    "south: in Dyfed Hyfaidd ap Bledri dreaded the new lords of Seisyllwg, in Brycheiniog Elise ap Tewdwr, of the line of Brychan, "
    "feared for his crown, and Hywel ap Rhys of Glywysing and Brochwel and Ffernfael ap Meurig of Gwent were chiefly troubled by "
    "the Mercians; after his victory over the Danes in 878 Alfred took control of English Mercia, entrusting its rule to the "
    "ealdorman Æthelred, and Hyfaidd, Elise, Hywel, Brochwel and Ffernfael all placed themselves under his patronage; Æthelred’s "
    "raid on Eryri in 881 was stopped by Anarawd at the mouth of the Conwy; Anarawd then allied with the Danish king of York, whose "
    "realm reached to the Mersey; the Danes proved indifferent allies and Anarawd made his peace with Alfred, paying him a "
    "ceremonious visit at his court, the first of the kind on record by a Welsh to an English king, and was received as befitted "
    "his rank and treated with marked generosity; Gwynedd under Anarawd stood in the same relation to Wessex as Mercia under "
    "Æthelred.",
    "Gadawodd Rhodri chwe mab a rhannwyd ei deyrnas; cymerodd Anarawd, yr hynaf, Fôn a’r rhannau o Wynedd gerllaw; dywed Asser, "
    "eu cyfoeswr, fod y meibion yn deulu egnïol a gydweithiai’n daer yn erbyn llinachau eraill y de: yn Nyfed ofnai Hyfaidd ap "
    "Bledri arglwyddi newydd Seisyllwg, ym Mrycheiniog ofnai Elise ap Tewdwr, o linach Brychan, am ei goron, ac fe’u blinid Hywel "
    "ap Rhys o Glywysing a Brochwel a Ffernfael ap Meurig o Went yn bennaf gan y Mersiaid; wedi ei fuddugoliaeth ar y Daniaid yn "
    "878 cymerodd Alffred y Mers Seisnig dan ei law, gan roi ei llywodraeth i’r iarll Æthelred, a rhoddodd Hyfaidd, Elise, Hywel, "
    "Brochwel a Ffernfael oll eu hunain dan ei nawdd; ataliwyd cyrch Æthelred ar Eryri yn 881 gan Anarawd yn aber Conwy; yna "
    "cynghreiriodd Anarawd â brenin Danaidd Efrog, a’i deyrnas yn cyrraedd at Ferswy; cynghreiriaid gwael fu’r Daniaid a "
    "chymododd Anarawd ag Alffred, gan ymweld ag ef yn ffurfiol yn ei lys, yr ymweliad cyntaf o’i fath a gofnodwyd gan frenin o "
    "Gymro at frenin o Sais, a’i dderbyn fel y gweddai i’w safle a’i drin yn hael iawn; safai Gwynedd dan Anarawd yn yr un "
    "berthynas â Wessex ag y safai Mersia dan Æthelred."),
   _L1URL)
_c("f26c-lloyd1-893", _L1, _HW + "vol. I, chapter X, pp. 329–330 and notes 31–35", _LLOYD1,
   ("As Asser wrote in 893, the Danish attacks were renewed on a great scale; the army led by Haesten, with Danes of Deira and "
    "East Anglia, swept southern Britain from 892 to 896, and Wales and the border have a large place in the record of its "
    "movements, some impulse, possibly the wish to get in touch with the Danish settlements in Ireland, constantly drawing it west; in 893 it was found at Buttington, close to the meeting of the Severn and the Wye, beset by a joint army of English "
    "and Welsh, Mercians and West Saxons on one side and, as Lloyd reads the Chronicle, men of Gwent and Glywysing on the other; "
    "after great slaughter it was driven back to Essex; it marched night and day to the ruined walls of Chester for the winter; "
    "the Mercians cleared the country of food, so early in 894 it raided North Wales; Lloyd thought Buttington by Chepstow fits the "
    "Chronicle better than Buttington by Welshpool, and called Green’s idea that Welshmen under Anarawd were allied with Haesten "
    "plainly inconsistent with the evidence; at the end of 895 the Danes wintered at Quatbridge, near Bridgnorth, and in spring "
    "896 raided Mercia and the Welsh lands of Brycheiniog, Gwent and Gwynllwg; in that summer the great confederacy broke up and the wandering pirates turned once more to the Seine.",
    "Fel yr ysgrifennai Asser yn 893, adnewyddwyd ymosodiadau’r Daniaid ar raddfa fawr; ysgubodd y fyddin dan Haesten, gyda "
    "Daniaid Deifr a Dwyrain Anglia, dde Prydain o 892 hyd 896, ac mae i Gymru a’r gororau le mawr yn hanes ei symudiadau, a rhyw ysgogiad, efallai’r awydd i gyrraedd gwladfeydd y Daniaid yn Iwerddon, yn ei thynnu’n gyson tua’r gorllewin; yn 893 "
    "fe’i cafwyd yn Buttington, yn agos at gymer Hafren a Gwy, dan warchae byddin o Saeson a Chymry ynghyd, Mersiaid a Sacsoniaid "
    "y Gorllewin ar y naill law ac, fel y darllen Lloyd y Cronicl, gwŷr Gwent a Glywysing ar y llall; wedi lladdfa fawr fe’i "
    "gyrrwyd yn ôl i Essex; gorymdeithiodd ddydd a nos at furiau adfeiliedig Caer dros y gaeaf; cliriodd y Mersiaid y wlad o "
    "fwyd, felly yn gynnar yn 894 ysbeiliodd Ogledd Cymru; tybiai Lloyd fod Buttington ger Cas-gwent yn gweddu’n well i’r Cronicl "
    "na Buttington ger y Trallwng, a galwai syniad Green fod Cymry dan Anarawd mewn cynghrair â Haesten yn gwbl groes i’r "
    "dystiolaeth; ar ddiwedd 895 gaeafodd y Daniaid yn Quatbridge, ger Bridgnorth, ac yng ngwanwyn 896 ysbeiliasant Fersia a "
    "thiroedd Cymreig Brycheiniog, Gwent a Gwynllŵg; yr haf hwnnw chwalodd y cynghrair mawr a throdd y môr-ladron crwydrol eto at afon Seine."),
   _L1URL)
_c("f26c-lloyd1-918", _L1, _HW + "vol. I, chapter X, pp. 331–333", _LLOYD1,
   ("Of the sons of Rhodri, Merfyn died in 904, Cadell in 909 (or 910) and Anarawd in 916; on Æthelflæd’s death the Welsh princes "
    "acknowledged the West Saxon king: ‘Hywel and Clydog and Idwal’, says the chronicle kept at Winchester, ‘with all the North "
    "Welsh race, sought him as their lord’ (918); Idwal the Bald, son of Anarawd, now ruled Gwynedd, and Hywel and Clydog, the "
    "sons of Cadell, the south; Hywel and Clydog were rulers of Seisyllwg, which they had divided between them in accordance with "
    "Welsh custom; Hywel had married Elen, daughter of Llywarch ap Hyfaidd, the last of the old line of Dyfed, who died in 904; "
    "Clydog died two years after 918, and Hywel’s Seisyllwg united to Dyfed formed Deheubarth, from the Dyfi to the Tawe; one "
    "prince only among the rulers of medieval Wales was honoured with the title ‘Good’.",
    "O feibion Rhodri, bu farw Merfyn yn 904, Cadell yn 909 (neu 910) ac Anarawd yn 916; wedi marw Æthelflæd cydnabu tywysogion "
    "Cymru frenin Wessex: ‘Hywel a Clydog ac Idwal’, medd y cronicl a gedwid yng Nghaerwynt, ‘gyda holl hil y Cymry, a’i "
    "ceisiasant yn arglwydd iddynt’ (918); Idwal Foel, mab Anarawd, a lywodraethai Wynedd bellach, a Hywel a Chlydog, meibion "
    "Cadell, y de; Hywel a Chlydog oedd llywodraethwyr Seisyllwg, a rannwyd rhyngddynt yn ôl arfer Cymru; priododd Hywel ag Elen, "
    "merch Llywarch ap Hyfaidd, olaf hen linach Dyfed, a fu farw yn 904; bu farw Clydog ddwy flynedd wedi 918, a ffurfiodd "
    "Seisyllwg Hywel ynghyd â Dyfed Ddeheubarth, o’r Ddyfi i’r Tawe; un tywysog yn unig ymhlith llywodraethwyr Cymru’r Oesoedd "
    "Canol a anrhydeddwyd â’r teitl ‘Da’."),
   _L1URL)
_c("f26c-lloyd1-cadwallon", _L1, _HW + "vol. I, chapter VI, pp. 181–189", _LLOYD1,
   ("Cadfan’s tombstone, long the lintel of the south door, is now inside the church of Llangadwaladr in Anglesey, inscribed "
    "‘Catamanus rex sapientisimus opinatisimus omnium regum’, which Lloyd reads as a claim to primacy among the rulers of the "
    "Cymry; the founding of the church is traditionally given to Cadfan’s grandson Cadwaladr; the form of the name and the "
    "letters point to the seventh century; Cadwallon, Cadfan’s son, holds a place in the forefront of those who have earned the "
    "grateful remembrance of the Welsh by vigorous championship of the national cause; the memory of his long duel with Edwin "
    "so impressed his countrymen that Edwin became the typical English antagonist and every bold defender of the freedom of "
    "Wales was hailed as a new Cadwallon; a twelfth-century bard says ‘Gwalchmai am I called, a foe to Edwin and every "
    "Englishman’; it was the last great struggle between Briton and Englishman for supremacy in the island; Oswald’s army "
    "surprised Cadwallon’s host at daybreak, camped some ten miles further south on the banks of a stream now called Rowley "
    "Water; in spite of the disparity of numbers the rout was complete.",
    "Mae carreg fedd Cadfan, a fu’n hir yn gapan drws y de, bellach y tu mewn i eglwys Llangadwaladr ym Môn, â’r arysgrif "
    "‘Catamanus rex sapientisimus opinatisimus omnium regum’, a ddarllen Lloyd yn hawl i flaenoriaeth ymhlith llywodraethwyr y "
    "Cymry; rhoddir sefydlu’r eglwys yn draddodiadol i Gadwaladr, ŵyr Cadfan; mae ffurf yr enw a’r llythrennau’n pwyntio at y "
    "seithfed ganrif; mae Cadwallon, mab Cadfan, ar flaen y rhai a enillodd ddiolchgarwch y Cymry drwy amddiffyn achos y genedl "
    "yn egnïol; gwnaeth cof ei ornest hir ag Edwin y fath argraff ar ei gydwladwyr nes i Edwin ddod yn elyn Seisnig nodweddiadol "
    "ac y cyfarchwyd pob amddiffynnwr glew i ryddid Cymru yn Gadwallon newydd; medd bardd o’r ddeuddegfed ganrif ‘Gwalchmai "
    "y’m gelwir, gal Edwin ac Eingl’; hon oedd yr ymdrech fawr olaf rhwng Brython a Sais am oruchafiaeth yn yr ynys; synnodd "
    "byddin Oswallt lu Cadwallon ar doriad dydd, yn gwersyllu tua deng milltir ymhellach i’r de ar lannau nant a elwir heddiw "
    "Rowley Water; er gwaethaf y gwahaniaeth niferoedd bu’r ymlid yn llwyr."),
   _L1URL)
_c("f26c-lloyd1-cadafael", _L1, _HW + "vol. I, chapter VI, pp. 189–190", _LLOYD1,
   ("Gwynedd was ruled at this time by Cadafael son of Cynfedw, not of the stock of Maelgwn; Cadwallon had left a son, "
    "Cadwaladr, probably of tender years at his father’s death, who seems to have waited a considerable time for his crown; "
    "most Welsh leaders were in the army that marched on Bernicia with Penda in 655; Oswy, shut up in the fortress of Iudeu near "
    "the Firth of Forth, was forced to give up the royal treasures and the spoils of many victories over the Britons, which Penda "
    "shared among his followers, and the delight of the Cymry at recovering their ancient possessions made memorable the "
    "‘Restoration of Iudeu’.",
    "Llywodraethid Gwynedd y pryd hwn gan Gadafael fab Cynfedw, nad oedd o hil Maelgwn; gadawsai Cadwallon fab, Cadwaladr, ifanc "
    "iawn yn ôl pob tebyg pan fu farw ei dad, a fu’n aros yn hir am ei goron; roedd y rhan fwyaf o arweinwyr Cymru yn y fyddin a "
    "orymdeithiodd ar Fernicia gyda Phenda yn 655; gorfodwyd Oswy, dan glo yng nghaer Iudeu ger Moryd Forth, i ildio trysorau’r "
    "brenin ac ysbail llawer buddugoliaeth ar y Brythoniaid, a rannodd Penda rhwng ei ddilynwyr, a gwnaeth llawenydd y Cymry o "
    "adennill eu hen eiddo ‘Atbret Iudeu’ yn gofiadwy."),
   _L1URL)
_c("f26c-lloyd1-aberffraw", _L1, _HW + "vol. I, chapter VIII, pp. 230–231", _LLOYD1,
   ("Cadwaladr is claimed as patron and founder by Eglwys Ael or Llangadwaladr in Anglesey; its site, some two miles from "
    "Aberffraw, and Cadfan’s tombstone in the same church suggest Aberffraw was already the chief dwelling of the family; "
    "henceforth Aberffraw, a cluster of dwellings on the little rise above the sand-flat at the mouth of the Ffraw, was the "
    "‘principal seat’ of Gwynedd (‘eisteddfa arbennig’ in the Dimetian Code), and its possession was held to confer a dignity and "
    "precedence no other title could supply; there were other royal courts in Anglesey, such as Cemais in Talybolion.",
    "Hawlir Cadwaladr yn nawddsant a sylfaenydd gan Eglwys Ael neu Langadwaladr ym Môn; mae ei safle, tua dwy filltir o "
    "Aberffraw, a charreg fedd Cadfan yn yr un eglwys yn awgrymu mai Aberffraw oedd prif drigfan y teulu eisoes; o hynny ymlaen "
    "Aberffraw, clwstwr o anheddau ar y codiad bach uwchben y traeth tywod yn aber Ffraw, oedd ‘eisteddfa arbennig’ Gwynedd (yng "
    "Nghyfraith Dyfed), a chredid bod ei meddiannu’n rhoi urddas a blaenoriaeth na allai unrhyw deitl arall eu rhoi; roedd llysoedd "
    "brenhinol eraill ym Môn, fel Cemais yn Nhalybolion."),
   _L1URL)
_c("f26c-lloyd1-arfon", _L1, _HW + "vol. I, chapter VIII, pp. 235–236 and note 35", _LLOYD1,
   ("The two chief sanctuaries of Arfon were Bangor and Clynnog; the clas of Celynnog Fawr was little inferior in importance to "
    "Bangor, with lands in Llŷn and Anglesey as well as near the church; St Beuno, its founder and protector, was reckoned among "
    "the mightiest of saints; not many years before 1911 the whole countryside brought their children to Beuno’s Well to be "
    "healed and paid a yearly tribute to Cyff Beuno for the prosperity of their flocks and herds; the clas of Beuno, with that of "
    "Bangor, was to protect the special rights of the men of Arfon in the laws; Clynnog is Celynnog, ‘the hamlet of holly "
    "trees’; Clynnog Fechan, near Llangeinwen in Anglesey, belonged to Clynnog Fawr; ‘Cyff Beuno’ is a Welsh account of the "
    "parish by Eben Fardd, schoolmaster and poet (Tremadog, 1863).",
    "Dwy brif noddfa Arfon oedd Bangor a Chlynnog; nid oedd clas Celynnog Fawr fawr llai ei bwysigrwydd na Bangor, â thiroedd yn "
    "Llŷn a Môn yn ogystal â ger yr eglwys; cyfrifid Sant Beuno, ei sylfaenydd a’i noddwr, ymhlith y cryfaf o’r saint; heb fod "
    "lawer o flynyddoedd cyn 1911 deuai’r holl fro â’u plant i Ffynnon Beuno i’w hiacháu, a thalent dreth flynyddol i Gyff Beuno "
    "er llwyddiant eu diadelloedd a’u gyrroedd; roedd clas Beuno, gyda chlas Bangor, i warchod breintiau arbennig gwŷr Arfon yn "
    "y cyfreithiau; Celynnog yw Clynnog, ‘pentref y celyn’; perthynai Clynnog Fechan, ger Llangeinwen ym Môn, i Glynnog Fawr; "
    "hanes Cymraeg o’r plwyf gan Eben Fardd, ysgolfeistr a bardd, yw ‘Cyff Beuno’ (Tremadog, 1863)."),
   _L1URL)
_c("f26c-lloyd1-ystrad", _L1, _HW + "vol. I, chapter VIII, pp. 267–269", _LLOYD1,
   ("Gerald called the Cantref Mawr, thick with forest, the safest refuge of the men of South Wales; it had seven commotes: "
    "Mabelfyw and Mabudryd along the Teifi, Widigada from the Gwili to the Cothi, Catheiniog, the land of St Cathen ap Cawrdaf, "
    "with the church of Llangathen, Maenor Deilo, the manor of St Teilo, along the Tywi from Dinefwr to Llanwrda, Mallaen to the "
    "north, and Caeo in the upper Cothi, the heart of the cantref and its inmost retreat, where nature gave the people her "
    "kindly, overshadowing protection; in Maenor Deilo was Dinefwr, the principal seat of Deheubarth; "
    "not far off was Llandeilo Fawr, a principal clas of Teilo, which contested with Llandaff and Penally the honour of his body; "
    "it was claimed in the twelfth century by Llandaff, but St David’s had a substantial hold over it, and the name Tir Esgob "
    "keeps the memory of the bishop’s manor of Llandeilo; St David’s held Abergwili too, later the bishop’s chief residence; the "
    "Cantref Bychan lined the southern bank of the Tywi for thirty miles, from Ystrad Ffin (the Border Strath) to near Carmarthen, in three "
    "commotes, Hirfryn, Perfedd and Is Cennen; in it were Llanarthne, a clas of St David which by his Life kept the mystic gifts "
    "given to his father before his birth, and Myddfai, a royal manor where in later times lived a remarkable race of hereditary "
    "physicians.",
    "Galwai Gerallt y Cantref Mawr, a’i fforestydd trwchus, yn noddfa ddiogelaf gwŷr y De; roedd iddo saith cwmwd: Mabelfyw a "
    "Mabudryd ar hyd y Teifi, Widigada o’r Gwili i’r Cothi, Catheiniog, tir Sant Cathen ap Cawrdaf, ag eglwys Llangathen, Maenor "
    "Deilo, maenor Sant Teilo, ar hyd y Tywi o Ddinefwr i Lanwrda, Mallaen i’r gogledd, a Chaeo yn nyffryn uchaf y Cothi, calon "
    "y cantref a’i encil pellaf, lle rhoddai natur ei chysgod caredig i’r bobl; ym Maenor Deilo roedd Dinefwr, eisteddfa arbennig Deheubarth; heb fod ymhell roedd Llandeilo Fawr, un o brif "
    "glasau Teilo, a ymrysonai â Llandaf a Phenalun am anrhydedd ei gorff; fe’i hawliwyd yn y ddeuddegfed ganrif gan Landaf, ond "
    "roedd gafael gadarn gan Dyddewi arno, a chadwa’r enw Tir Esgob gof maenor yr esgob yn Llandeilo; daliai Tyddewi Abergwili "
    "hefyd, prif gartref yr esgob yn ddiweddarach; ymestynnai’r Cantref Bychan ar hyd glan ddeheuol y Tywi am ddeng milltir ar "
    "hugain, o Ystrad Ffin hyd yn agos at Gaerfyrddin, mewn tri chwmwd, Hirfryn, Perfedd ac Is Cennen; ynddo roedd Llanarthne, "
    "clas Dewi a gadwai, yn ôl ei Fuchedd, y doniau cyfrin a roddwyd i’w dad cyn ei eni, a Myddfai, maenor frenhinol lle bu’n "
    "byw yn ddiweddarach hil hynod o feddygon etifeddol."),
   _L1URL)
_c("f26c-lloyd1-gwent", _L1, _HW + "vol. I, chapter VIII, pp. 278–279 and notes 280–283", _LLOYD1,
   ("The forest of Gwent parted the realm into Gwent Iscoed and Gwent Uchcoed; the seaboard part, though much the smaller, was "
    "the more important and was famed for its fertility: the renown of the wheat and the bees of Maes Gwenith, on the banks of "
    "the Troggy, passed for a proverb through the whole of Wales (the Triads; the place is a little north of Llanfair Discoed); "
    "here the princes of Gwent held court, and here was Caerwent, once the Silurian capital, but since the days of St Tathan the "
    "church and not the civil centre; Tathan was reputed a famous teacher, head of a college of the same monastic type as "
    "Illtud’s; he founded a clas of the first rank under an abbot; all the men of Gwent revered him as the father of their land, "
    "its guardian and the avenger of its wrongs; Caerwent church is now dedicated to St Stephen, but Tathan was the original "
    "patron, and the Book of Llandaff names ‘presbiteri tathiu’, clergy of Caerwent, an ‘abbas guentonie urbis’, abbot of "
    "the city of Gwent, and a ‘lector urbis guenti’, reader of the city of Gwent; the bishop of Llandaff drew much of his income from the plains of Gwent, from manors at Llangadwaladr (Bishton), "
    "Mathern, Llandogo and the Trothy valley.",
    "Rhannai fforest Gwent y deyrnas yn Went Is Coed a Gwent Uwch Coed; y rhan ar lan y môr, er ei bod yn llawer llai, oedd y "
    "bwysicaf, ac roedd yn enwog am ei ffrwythlondeb: aeth clod gwenith a gwenyn Maes Gwenith, ar lannau’r Troggy, yn ddihareb "
    "drwy Gymru gyfan (y Trioedd; mae’r lle ychydig i’r gogledd o Lanfair Isgoed); yma y cynhaliai tywysogion Gwent eu llys, ac "
    "yma roedd Caerwent, prifddinas y Silwriaid gynt, ond er dyddiau Sant Tathan yn ganolfan yr eglwys ac nid y llywodraeth; "
    "dywedid bod Tathan yn athro enwog, pennaeth coleg o’r un math mynachaidd ag un Illtud; sefydlodd glas o’r radd flaenaf dan "
    "abad; parchai holl wŷr Gwent ef yn dad eu gwlad, ei gwarchodwr a dialydd ei cham; cysegrwyd eglwys Caerwent bellach i Sant "
    "Steffan, ond Tathan oedd y nawddsant gwreiddiol, ac enwa Llyfr Llandaf ‘presbiteri tathiu’, clerigwyr Caerwent, ‘abbas "
    "guentonie urbis’, abad dinas Gwent, a ‘lector urbis guenti’, darllenydd dinas Gwent; cawsai esgob Llandaf lawer o’i incwm o wastadeddau Gwent, o faenorau yn "
    "Llangadwaladr (Bishton), Merthyr Tewdrig, Llandogo a dyffryn Troddi."),
   _L1URL)
_c("f26c-lloyd1-caerwent", _L1, _HW + "vol. I, chapter III, pp. 79–80", _LLOYD1,
   ("In the hill country of Wales Roman civil life was all but absent, and it was only necessary to travel a few miles "
    "eastward to enter a different atmosphere; Caerwent, it may be inferred from its name of Venta Silurum, was a tribal centre before it fell under Roman sway; its ruins "
    "had furnished no evidence of a garrison in the Roman period but suggest that it kept its importance as a place of peaceful "
    "resort and dwelling, where luxury was not unknown; it was girt with massive walls, but a fortress of 40 acres within 10 "
    "miles of Caerleon can hardly have been needed, and the defences were no doubt raised late in the Roman period, when each "
    "city had to make itself a camp of refuge; from Caerwent it was no long journey to Bath and Gloucester.",
    "Yn ucheldir Cymru roedd bywyd sifil Rhufeinig bron yn absennol, a dim ond teithio ychydig filltiroedd tua’r dwyrain "
    "oedd ei angen i ddod i awyrgylch wahanol; o’i henw Venta Silurum, gellir casglu mai canolfan llwyth oedd Caerwent cyn iddi ddod dan law Rhufain; ni roesai ei "
    "hadfeilion unrhyw dystiolaeth o garsiwn yn y cyfnod Rhufeinig ond awgrymant iddi gadw ei phwysigrwydd yn fan heddychlon i "
    "ymweld a byw ynddo, lle nad oedd moethusrwydd yn anhysbys; roedd muriau anferth o’i chwmpas, ond prin y bu angen caer 40 "
    "erw o fewn 10 milltir i Gaerllion, a diau y codwyd yr amddiffynfeydd yn hwyr yn y cyfnod Rhufeinig, pan fu raid i bob dinas "
    "droi’n wersyll noddfa; nid oedd yn daith hir o Gaerwent i Gaerfaddon a Chaerloyw."),
   _L1URL)
_c("f26c-lloyd1-germanus", _L1, _HW + "vol. I, chapter IV, pp. 101 and 107–108", _LLOYD1,
   ("Germanus of Auxerre, visiting Britain in 429, met a great man who wielded ‘tribunician power’; Constantius wrote a life "
    "of Germanus about forty or fifty years after; in it the bishops, arriving during a barbarian invasion, enter the British "
    "camp and give the soldiers new confidence, so that the invaders, drawn into a narrow valley hemmed in by lofty hills, are "
    "scattered by the mere noise of the shouts of ‘Alleluia’ sent ringing down from the overhanging rocks; the whole narrative "
    "suggests a Christian atmosphere, and the many British soldiers who sought baptism do not weaken this, for baptism was often "
    "put off in that age by Christians until late in life.",
    "Cyfarfu Garmon o Auxerre, wrth ymweld â Phrydain yn 429, â gŵr mawr a chanddo ‘awdurdod tribiwn’; ysgrifennodd Constantius "
    "fuchedd Garmon ryw ddeugain neu hanner can mlynedd wedyn; ynddi daw’r esgobion, gan gyrraedd yn ystod goresgyniad, i "
    "wersyll y Brythoniaid a rhoi hyder newydd i’r milwyr, fel y gwasgerir y goresgynwyr, wedi eu denu i gwm cul rhwng bryniau "
    "uchel, gan sŵn y bloeddiadau ‘Haleliwia’ yn unig yn atseinio o’r creigiau uwchben; awgryma’r holl hanes awyrgylch Gristnogol, "
    "ac nid yw’r milwyr niferus a geisiodd fedydd yn gwanhau hynny, oherwydd byddai Cristnogion yr oes yn aml yn gohirio bedydd "
    "hyd yn hwyr yn eu bywyd."),
   _L1URL)
_c("f26c-lloyd1-powys", _L1, _HW + "vol. I, chapter VIII, pp. 243–245 and notes 79–81, 88", _LLOYD1,
   ("The founder of the dynasty of Powys was Cadell Ddyrnllug, a contemporary of St Germanus; so the story ran, he was the "
    "swineherd of the tyrant King Benlli, and when the gates of the royal stronghold were shut against the saint he gave the men "
    "of God the shelter of his cottage and killed the calf of his only cow for their supper; fire from heaven consumed Benlli’s "
    "citadel, probably on Moel Fenlli in the Clwydian range, and Cadell and his nine sons became kings of Powys; their progeny "
    "still ruled when the Historia Brittonum was written; the family that governed Powys from about 600 to 850 traced its origin "
    "to Cadell; there is a Llanarmon, under St Germanus, not far from Moel Fenlli; in Iâl stood the ancient church of Llanarmon "
    "yn Iâl, which commemorated the services of St Germanus to the founder of the house of Powys, probably the Llanarmon to "
    "which Gruffudd ap Cynan made a death-bed gift of ten shillings; the five principal churches of Germanus are all within the "
    "old bounds of Powys; the saint was named in the inscription on Elise’s pillar, which in Iâl told of the valour of King Elise.",
    "Sylfaenydd llinach Powys oedd Cadell Ddyrnllug, cyfoeswr i Sant Garmon; yn ôl yr hanes, meichiad y brenin gormesol Benlli "
    "ydoedd, a phan gaewyd pyrth y gaer frenhinol yn erbyn y sant rhoddodd gysgod ei fwthyn i wŷr Duw a lladd llo ei unig fuwch i’w "
    "swper; difaodd tân o’r nef gaer Benlli, ar Foel Fenlli ym Mryniau Clwyd yn ôl pob tebyg, a daeth Cadell a’i naw mab yn "
    "frenhinoedd Powys; roedd eu hil yn dal i deyrnasu pan ysgrifennwyd yr Historia Brittonum; olrheiniai’r teulu a lywodraethai "
    "Bowys o tua 600 hyd 850 ei dras i Gadell; mae Llanarmon, dan Sant Garmon, heb fod ymhell o Foel Fenlli; yn Iâl safai hen "
    "eglwys Llanarmon-yn-Iâl, a goffâi wasanaeth Sant Garmon i sylfaenydd tŷ Powys, y Llanarmon, mae’n debyg, y rhoddodd Gruffudd "
    "ap Cynan ddeg swllt iddi ar ei wely angau; mae pum prif eglwys Garmon oll o fewn hen derfynau Powys; enwid y sant yn yr "
    "arysgrif ar Biler Elise, a adroddai yn Iâl am wrhydri’r Brenin Elise."),
   _L1URL)
_c("f26c-lloyd1-maredudd", _L1, _HW + "vol. I, chapter X, pp. 345–347 and notes 86–93", _LLOYD1,
   ("The thirteen years of Maredudd’s rule (986–999) saw him hold both North and South Wales and oppose a bold front "
    "to the English and the Norse; in his dealings with the sea-rovers he showed an alert and resourceful spirit, redeeming their "
    "captives by a large ransom; the Bruts call him the most famous king of the Britons; the chronology of his reign is tolerably certain, the true date being found by adding a year to the dates "
    "of Brenhinedd y Saeson, as shown by its notices of a murrain (986, the murrain of the Ulster annals and the English "
    "chronicle), the killing of Glúniairn son of Olaf Cuarán (988) and the burning of Armagh (995), each matching the Irish "
    "annals; on his death Gwynedd was regained by Cynan ap Hywel ab Ieuaf, of the line of Idwal, who ruled from 999 to 1005; "
    "Llywelyn ap Seisyll, whose mother Prawst was by the pedigrees a daughter of Elise ab Anarawd, strengthened his position by "
    "marrying Angharad, daughter of King Maredudd; by his overthrow of Aeddan ap Blegywryd (1018) and his defeat at Abergwili in "
    "1022 of the Irish pretender Rhain, who claimed to be a son of Maredudd, he won a commanding position in Wales, long "
    "remembered by his countrymen though he died in 1023, and it gave his son Gruffudd a great advantage in the struggle for "
    "supreme power.",
    "Yn y tair blynedd ar ddeg o deyrnasiad Maredudd (986–999) daliodd Ogledd a De Cymru a sefyll yn eofn yn erbyn y "
    "Saeson a’r Llychlynwyr; yn ei ymwneud â’r môr-ladron dangosodd ysbryd effro a dyfeisgar, gan brynu’u caethion yn ôl â phridwerth "
    "mawr; geilw’r Brutiau ef yn frenin enwocaf y Brytaniaid; mae amseryddiaeth ei deyrnasiad yn weddol sicr, a cheir y gwir ddyddiad drwy ychwanegu blwyddyn at "
    "ddyddiadau Brenhinedd y Saeson, fel y dengys ei gofnodion am haint ar yr anifeiliaid (986, haint annalau Ulster a’r cronicl "
    "Seisnig), lladd Glúniairn fab Olaf Cuarán (988) a llosgi Armagh (995), pob un yn cyfateb i annalau Iwerddon; wedi ei farw "
    "adenillwyd Gwynedd gan Gynan ap Hywel ab Ieuaf, o linach Idwal, a deyrnasodd o 999 hyd 1005; cryfhaodd Llywelyn ap Seisyll, "
    "yr oedd ei fam Prawst yn ôl yr achau’n ferch i Elise ab Anarawd, ei safle drwy briodi ag Angharad, merch y Brenin Maredudd; "
    "drwy ddymchwel Aeddan ap Blegywryd (1018) a threchu yn Abergwili yn 1022 yr hawliwr Gwyddelig Rhain, a honnai ei fod yn fab "
    "i Faredudd, enillodd safle blaenllaw yng Nghymru, a gofiwyd yn hir gan ei gydwladwyr er iddo farw yn 1023, a rhoes hynny "
    "fantais fawr i’w fab Gruffudd yn yr ymdrech am oruchafiaeth."),
   _L1URL)
_c("f26c-lloyd1-rovers", _L1, _HW + "vol. I, chapter X, pp. 349–350", _LLOYD1,
   ("Between 950 and 1000 it was unusual for more than five years to pass without a Danish attack on some part of Wales; "
    "Anglesey, Llŷn, Dyfed and the shores of the Severn suffered most; the raiders were chiefly drawn by the plunder of the "
    "monasteries, and the sack of Aberffraw, the royal seat of Gwynedd, in 968 stands alone; Holyhead was despoiled in 961, "
    "Tywyn in 963, Penmon in 971, Clynnog in 978, Mynyw (St David’s) in 982, 988 and 999, and in 988 a whole series of "
    "sanctuaries, among them Llanbadarn Fawr, Llandudoch (St Dogmaels), Llanilltud and Llancarfan; two thousand captives are "
    "said to have been carried off from Anglesey by Godfrey son of Harold in 987.",
    "Rhwng 950 a 1000 anarferol oedd i fwy na phum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar ryw ran o Gymru; Môn, "
    "Llŷn, Dyfed a glannau Hafren a ddioddefodd fwyaf; denid yr ysbeilwyr yn bennaf gan ysbail y mynachlogydd, ac mae anrheithio "
    "Aberffraw, eisteddfa frenhinol Gwynedd, yn 968 yn sefyll ar ei ben ei hun; ysbeiliwyd Caergybi yn 961, Tywyn yn 963, Penmon "
    "yn 971, Clynnog yn 978, Mynyw (Tyddewi) yn 982, 988 a 999, ac yn 988 gyfres gyfan o noddfeydd, yn eu plith Llanbadarn Fawr, "
    "Llandudoch, Llanilltud a Llancarfan; dywedir i Gothfrith fab Harald ddwyn dwy fil o gaethion o Fôn yn 987."),
   _L1URL)
# ================================================================ sources: Lloyd, vol. II
_c("f26c-lloyd2-1098", _L1, _HW + "vol. II, chapter XI, pp. 409–411", _LLOYD2,
   ("After Earl Hugh’s death the king of Norway took no advantage of his success; his fleet sailed away as suddenly as it came; "
    "yet the attempt to make Anglesey a Norman settlement was finally given up; the captives were carried off across the Conwy, "
    "and no large body of troops seems to have been left in Môn and Arfon; Gerald says truly that the power of the English in "
    "Anglesey ceased from the hour of Hugh’s death; Lloyd explains it by sea power: without control of the sea passage to "
    "Chester, Rhuddlan and Degannwy the Norman holder of Anglesey was helpless, at the mercy of foes who could bar every road for "
    "supplies and reinforcements; Magnus’s attack showed how a real peril might arise, and it was decided the risks of "
    "campaigning in Gwynedd were too great; the next year Gruffudd and Cadwgan returned, and Gruffudd recovered Môn, most "
    "probably with the consent of the Earl of Chester.",
    "Wedi marw Iarll Huw ni wnaeth brenin Norwy ddim o’i lwyddiant; hwyliodd ei lynges ymaith mor ddisymwth ag y daeth; eto "
    "rhoddwyd y gorau yn derfynol i’r ymgais i wneud Môn yn wladfa Normanaidd; dygwyd y caethion dros afon Conwy, ac ni "
    "adawyd, mae’n debyg, gorff mawr o filwyr ym Môn ac Arfon; gwir a ddywed Gerallt i rym y Saeson ym Môn ddarfod o awr marw "
    "Huw; esbonia Lloyd hynny drwy rym y môr: heb reoli’r ffordd fôr i Gaer, Rhuddlan a Degannwy roedd deiliad Normanaidd Môn yn "
    "ddiymadferth, ar drugaredd gelynion a allai gau pob ffordd i gyflenwadau a chymorth; dangosodd ymosodiad Magnus sut y gallai "
    "gwir berygl godi, a phenderfynwyd bod peryglon ymgyrchu yng Ngwynedd yn ormod; y flwyddyn ganlynol dychwelodd Gruffudd a "
    "Chadwgan, ac adenillodd Gruffudd Fôn, gyda chaniatâd Iarll Caer yn ôl pob tebyg."),
   _L2URL)
_c("f26c-lloyd2-1102", _L1, _HW + "vol. II, chapter XI, p. 414 and note 45", _LLOYD2,
   ("The reappearance in the Irish Sea of the great Magnus Barefoot troubled Murchertach of Dublin; the king of Norway spent the "
    "winter of 1102–3 in the Isle of Man, building castles for which the material was partly got from the forests of Anglesey "
    "(the Brut: ‘a gwedy torri llawer o wyd defnyd’); by the Chronicle of Man he had in 1098 likewise got timber from Galloway "
    "for his forts in Man; he fell in August 1103 in the course of a raid on Ulster, in a chance skirmish near Downpatrick.",
    "Poenai ailymddangosiad Magnus Droednoeth mawr ym Môr Iwerddon Murchertach o Ddulyn; treuliodd brenin Norwy aeaf 1102–3 yn "
    "Ynys Manaw, yn codi cestyll y cafwyd y defnydd ar eu cyfer yn rhannol o fforestydd Môn (y Brut: ‘a gwedy torri llawer o wyd "
    "defnyd’); yn ôl Cronicl Manaw roedd wedi cael coed yn yr un modd o Galloway yn 1098 i’w geyrydd ym Manaw; syrthiodd ym mis "
    "Awst 1103 ar gyrch i Wlster, mewn ysgarmes ddamweiniol ger Downpatrick."),
   _L2URL)
_c("f26c-lloyd2-madog", _L1, _HW + "vol. II, chapter XIII, pp. 493–494 and 497, notes", _LLOYD2,
   ("Although Madog gave Cyfeiliog in 1149 to his nephews Owain and Meurig, he was reckoned overlord of the whole of Powys, and "
    "his lands were said to reach from Pulford, near Chester, to the far point of Arwystli, or, as Gwalchmai put it, ‘From "
    "Plynlimmon’s top to the gates of Chester, From the lights of high-roofed Bangor To the edge of Meirionydd’s limit’ (Bangor "
    "Is-coed); Breuddwyd Rhonabwy begins ‘Madawc uab maredud a oed idaw powys yny theruyneu’, from Porfoed to Gwauan in the "
    "uplands of Arwystli; in 1149 Madog, descending from the hills of Cyrn y Bwch, seized Oswestry and repaired its castle for "
    "his own use; his son Owain Brogyntyn was brought up at Porkington (Brogyntyn), a little north of the town; the author of "
    "the Dream makes Madog undisputed lord of Dudleston and all the land between the Ceiriog and the Vyrnwy; Iorwerth Goch was "
    "the son of Maredudd of Powys, and according to the Dream had no territory in his brother Madog’s time and had to be content "
    "with the office of captain of the guard (penteulu).",
    "Er i Fadog roi Cyfeiliog yn 1149 i’w neiaint Owain a Meurig, fe’i cyfrifid yn arglwydd ar Bowys gyfan, a dywedid bod ei "
    "diroedd yn ymestyn o Pulford, ger Caer, hyd eithaf Arwystli, neu, yng ngeiriau Gwalchmai, o ben Pumlumon hyd byrth Caer, "
    "o oleuadau Bangor uchel ei thoeau hyd ymyl terfyn Meirionydd (Bangor Is-coed); dechreua Breuddwyd Rhonabwy ‘Madawc uab "
    "maredud a oed idaw powys yny theruyneu’, o Borfoed hyd Wauan yng ngwarthaf Arwystli; yn 1149 disgynnodd Madog o fryniau Cyrn "
    "y Bwch, cipio Croesoswallt a thrwsio’i chastell at ei ddefnydd ei hun; magwyd ei fab Owain Brogyntyn ym Mrogyntyn, ychydig "
    "i’r gogledd o’r dref; gwna awdur y Breuddwyd Fadog yn arglwydd diamheuol ar Dudleston a’r holl dir rhwng Ceiriog ac Efyrnwy; "
    "mab Maredudd o Bowys oedd Iorwerth Goch, ac yn ôl y Breuddwyd nid oedd ganddo dir yn amser ei frawd Madog a bu raid iddo "
    "fodloni ar swydd penteulu."),
   _L2URL)
_c("f26c-lloyd2-sulien", _L1, _HW + "vol. II, note to chapter XII § 4, pp. 459–461", _LLOYD2,
   ("Ieuan’s Latin poem was written between 1085 and 1091 on the fly-leaves of the copy of Augustine’s De Trinitate he was then "
    "making at his father’s request; the manuscript is now at Corpus Christi College, Cambridge (No. 199); it is of interest "
    "both for the range of studies in Sulien’s school and as a specimen of old Welsh handwriting just before it was deeply "
    "changed by Norman influence; the Psalter at Trinity College, Dublin, in the same hand and from the same school, holds "
    "Jerome’s translation from the Hebrew, written by Ithael and illuminated by Ieuan, with verses by Rhygyfarch; Rhygyfarch died "
    "in 1099 aged forty-two; his son Sulien, left an orphan young, was brought up by the clergy of Llanbadarn, became a "
    "peacemaker and judge, and died on 22 September 1147; Ieuan died on 30 March 1137, the ‘archpresbyter of Llanbadarn’ and "
    "‘wisest of the wise’; Henry ab Arthen, ‘foremost scholar in Wales in his time’, who died in 1163, was no doubt Arthen’s son; "
    "Daniel became archdeacon of Powys and died at the end of 1127, having been a go-between for Gwynedd and Powys; his son "
    "Cydifor ap Daniel died archdeacon of Cardigan in 1163.",
    "Ysgrifennwyd cerdd Ladin Ieuan rhwng 1085 a 1091 ar ddail rhydd y copi o De Trinitate Awstin a wnâi bryd hynny ar gais ei dad; "
    "mae’r llawysgrif bellach yng Ngholeg Corpus Christi, Caergrawnt (Rhif 199); mae o ddiddordeb am ehangder astudiaethau ysgol "
    "Sulien ac fel enghraifft o hen lawysgrifen Gymreig ychydig cyn i ddylanwad y Normaniaid ei newid yn fawr; mae’r Sallwyr yng "
    "Ngholeg y Drindod, Dulyn, yn yr un llaw ac o’r un ysgol, yn cynnwys cyfieithiad Jerôm o’r Hebraeg, a ysgrifennwyd gan Ithael "
    "a’i addurno gan Ieuan, gyda phenillion gan Rygyfarch; bu farw Rhygyfarch yn 1099 yn ddeugain a dwy oed; magwyd ei fab Sulien, "
    "a adawyd yn amddifad yn ifanc, gan glerigwyr Llanbadarn, a daeth yn heddychwr ac yn farnwr, a bu farw ar 22 Medi 1147; bu farw "
    "Ieuan ar 30 Mawrth 1137, ‘archoffeiriad Llanbadarn’ a ‘doethaf o’r doethion’; diau mai mab Arthen oedd Henri ab Arthen, "
    "‘prif ysgolhaig Cymru yn ei amser’, a fu farw yn 1163; daeth Daniel yn archddiacon Powys a bu farw ddiwedd 1127, wedi bod yn "
    "ganolwr rhwng Gwynedd a Phowys; bu farw ei fab Cydifor ap Daniel yn archddiacon Ceredigion yn 1163."),
   _L2URL)
_c("f26c-lloyd2-gruffudd", _L1, _HW + "vol. II, chapter XIII, p. 468", _LLOYD2,
   ("In Gruffudd ap Cynan’s later years many a ‘White Church’ arose, gleaming in limewash, until, as his biographer puts it, "
    "Gwynedd was bespangled with them as the sky with stars; Gruffudd built great churches in the principal royal manors, and "
    "though none survived the later rebuilding, the Norman doorway of Aberffraw may well be a relic of his work; perhaps his "
    "example stirred the religious houses to renew their sanctuaries, giving the Norman churches of Penmon, Aberdaron and "
    "Tywyn.",
    "Ym mlynyddoedd olaf Gruffudd ap Cynan cododd llawer ‘Eglwys Wen’, yn disgleirio yn ei gwyngalch, nes bod Gwynedd, yng ngeiriau "
    "ei gofiannydd, yn frith ohonynt fel y ffurfafen o sêr; adeiladodd Gruffudd eglwysi mawr yn y prif faenorau brenhinol, ac er na "
    "oroesodd yr un ohonynt yr ailgodi diweddarach, gall drws Normanaidd Aberffraw fod yn weddill o’i waith; efallai i’w esiampl "
    "gymell y tai crefydd i adnewyddu eu noddfeydd, gan roi eglwysi Normanaidd Penmon, Aberdaron a Thywyn."),
   _L2URL)
_c("f26c-lloyd2-aberffraw", _L1, _HW + "vol. II, chapter XVII, pp. 682–683 and notes 150–151", _LLOYD2,
   ("Wide as his authority was, from Cardigan to Mold and from Builth to Anglesey, Llywelyn never claimed the title of prince "
    "of Wales; he used ‘princeps Norwalliae’ until the spring of 1230, when he began to style himself ‘prince of Aberffraw and "
    "lord of Snowdon’, a title soon recognised by the English government; the earliest use Lloyd found is on 1 May 1230, and in "
    "English documents on 27 May 1231; Llywelyn wished to stress his primacy in Wales as holder of the ‘principal seat’ to which "
    "tradition gave pre-eminence: the prince of Aberffraw held himself the natural lord of the prince of Dinefwr; the "
    "Venedotian law says that ‘gold is not paid (as sarhad) to any other than the king of Aberffraw’.",
    "Er mor eang oedd ei awdurdod, o Aberteifi i’r Wyddgrug ac o Lanfair-ym-Muallt i Fôn, ni hawliodd Llywelyn erioed y teitl "
    "tywysog Cymru; defnyddiai ‘princeps Norwalliae’ hyd wanwyn 1230, pan ddechreuodd ei alw ei hun yn ‘dywysog Aberffraw ac "
    "arglwydd Eryri’, teitl a gydnabuwyd yn fuan gan lywodraeth Lloegr; ar 1 Mai 1230 y cafodd Lloyd yr enghraifft gynharaf, ac "
    "mewn dogfennau Seisnig ar 27 Mai 1231; dymunai Llywelyn bwysleisio ei flaenoriaeth yng Nghymru fel deiliad yr ‘eisteddfa "
    "arbennig’ y rhoddai traddodiad iddi’r blaen: daliai tywysog Aberffraw mai ef oedd arglwydd naturiol tywysog Dinefwr; dywed "
    "cyfraith Gwynedd ‘na thelir aur (yn sarhaed) i neb ond i frenin Aberffraw’."),
   _L2URL)

# ================================================================ sources: books in the site's library
_c("f26c-gc-life", ("History of Gruffudd ap Cynan", "Hanes Gruffudd ap Cynan"),
   "The History of Gruffydd ap Cynan, sections 10–12", ("Arthur Jones (ed. and trans., 1910)", "Arthur Jones (gol. a chyf., 1910)"),
   ("The earls bribed the sixteen ships from Ireland; Gruffudd and Cadwgan crossed to Ireland in a skiff; the king of Norway, "
    "told through an interpreter what island it was, who was its lord and what ravaging had been done, pitied the people and "
    "came to land with three ships; the king, rising in the prow, wounded Hugh earl of Shrewsbury in the eye with an arrow; "
    "Earl Hugh took the men of Gwynedd and their goods to the cantref of Rhos; when Gruffudd came back he made peace with the "
    "earl, and three holdings were given to him in that cantref; later Henry I, through the skill of Hervé bishop of Bangor, "
    "gave him Llŷn, Eifionydd, Ardudwy and Arllechwedd; the next year he went to Anglesey and settled it; Henry came against "
    "him and camped at Mur Castell, and they made peace; in his last years the people built churches everywhere and Gwynedd "
    "glittered with limewashed churches like the firmament with stars; on his death-bed he sent twenty shillings to Christ "
    "Church in Dublin, where he was born and reared, and gifts to St David’s, Chester, Shrewsbury and Bangor, and ten shillings "
    "each to Holyhead, Penmon, Clynnog, Enlli, Meifod, Llanarmon and Dineirth.",
    "Llwgrwobrwyodd yr ieirll yr un llong ar bymtheg o Iwerddon; croesodd Gruffudd a Chadwgan i Iwerddon mewn ysgraff; wedi i "
    "frenin Norwy glywed drwy gyfieithydd pa ynys oedd hi, pwy oedd ei harglwydd a pha anrhaith a fu, tosturiodd wrth y bobl a "
    "dod i dir â thair llong; clwyfodd y brenin, gan godi ym mhen blaen y llong, Huw iarll Amwythig yn ei lygad â saeth; aeth "
    "Iarll Huw â gwŷr Gwynedd a’u heiddo i gantref Rhos; pan ddaeth Gruffudd yn ôl gwnaeth heddwch â’r iarll, a rhoddwyd iddo dair "
    "tref yn y cantref hwnnw; yn ddiweddarach rhoddodd Harri I iddo, drwy fedr Hervé esgob Bangor, Lŷn, Eifionydd, Ardudwy ac "
    "Arllechwedd; y flwyddyn ganlynol aeth i Fôn a’i chyfanheddu; daeth Harri yn ei erbyn a gwersyllu ym Mur Castell, a gwnaethant "
    "heddwch; yn ei flynyddoedd olaf codai’r bobl eglwysi ym mhob man a disgleiriai Gwynedd o eglwysi gwyngalchog fel y ffurfafen "
    "o sêr; ar ei wely angau anfonodd ugain swllt i Eglwys Crist yn Nulyn, lle y’i ganed ac y’i magwyd, a rhoddion i Dyddewi, Caer, "
    "Amwythig a Bangor, a deg swllt yr un i Gaergybi, Penmon, Clynnog, Enlli, Meifod, Llanarmon a Dineirth."),
   _LIB + "hanes-gruffudd-ap-cynan-9-12")
_c("f26c-mab-rhonabwy", ("Mabinogion", "Mabinogion"), "The Dream of Rhonabwy",
   ("Lady Charlotte Guest, The Mabinogion (1849)", "Charlotte Guest, The Mabinogion (1849)"),
   ("Madog son of Maredudd held Powys from Porfoed to Gwauan in the uplands of Arwystli; his brother Iorwerth, not equal to him "
    "in rank, grieved at sharing none of his honour; Madog offered to make him Master of the Household (penteulu), with horses, "
    "arms and honour, but Iorwerth refused and went raiding into Lloegr; Madog and the men of Powys placed a hundred men in each "
    "of the three commots of Powys to seek him, in the plains from Aber Ceiriog, in Halictwn Ver and in Rhyd Wilure on the "
    "Vyrnwy, the three best commots of Powys, and spread them as far as Nillystwn Trevan; Rhonabwy was one of the seekers, and "
    "with Cynwrig Frychgoch, a man of Mawddwy, and Cadwgan Fras, a man of Moelfre in Cynllaith, he came to the house of Heilyn "
    "Goch son of Cadwgan son of Iddon.",
    "Madog fab Maredudd a feddai Bowys o Borfoed hyd Wauan yng ngwarthaf Arwystli; tristâi ei frawd Iorwerth, nad oedd gyfuwch "
    "ag ef, am na châi ddim o’i anrhydedd; cynigiodd Madog ei wneud yn benteulu, â meirch, arfau ac anrhydedd, ond gwrthododd "
    "Iorwerth a mynd ar herw i Loegr; gosododd Madog a gwŷr Powys gant o wŷr ym mhob un o dri chwmwd Powys i’w geisio, yn y "
    "gwastadeddau o Aber Ceiriog, yn Allictwn Ver ac yn Rhyd Wilure ar Efyrnwy, tri chwmwd gorau Powys, a’u lledu hyd Ddidlystwn "
    "Trefan; un o’r ceiswyr oedd Rhonabwy, a chyda Chynwrig Frychgoch, gŵr o Fawddwy, a Chadwgan Fras, gŵr o Foelfre yng "
    "Nghynllaith, daeth i dŷ Heilyn Goch fab Cadwgan fab Iddon."),
   _LIB + "mabinogion-rhonabwy")
_c("f26c-mab-math", ("Mabinogion", "Mabinogion"), "Math the son of Mathonwy",
   ("Lady Charlotte Guest, The Mabinogion (1849)", "Charlotte Guest, The Mabinogion (1849)"),
   ("Math was lord of Gwynedd and Pryderi of the twenty-one cantrefs of the south; Math dwelt always at Caer Dathyl in Arfon "
    "and could not go the circuit of the land, so his nephews Gilfaethwy and Eneyd went in his stead; Gwydion told Math of the "
    "pigs sent to Pryderi from Annwn by Arawn, went with eleven others in the guise of bards to Rhuddlan Teifi, and won them by "
    "an exchange of horses, hounds and shields made by his arts; the places where they rested with the swine are still called "
    "Mochdref, and Mochnant; they made a sty at Creuwyryon in Arllechwedd; Pryderi raised the twenty-one cantrefs; Math’s host "
    "set forward to Penardd in Arfon; they took their stand within the two maenors of Penardd and Coed Alun, where Pryderi "
    "attacked; the men of the south fled to Nant Call and then to Dol Pen Maen, and sought peace, giving Gwrgi Gwastra and "
    "twenty-three other sons of nobles as hostages; Math said he would never compel any to fight for him; Pryderi and Gwydion "
    "fought, and Pryderi was slain and buried at Maen Tyriawc above Melenryd; Gwydion asked that the hostages be released and "
    "Math set them free; after the brothers’ three years, Math gave them peace and friendship and asked what maiden he should "
    "seek, and Gwydion counselled Arianrhod, daughter of Dôn.",
    "Math oedd arglwydd Gwynedd a Phryderi arglwydd un cantref ar hugain y de; trigai Math bob amser yng Nghaer Dathyl yn Arfon ac "
    "ni allai gylchu’r wlad, felly âi ei neiaint Gilfaethwy ac Eneyd yn ei le; soniodd Gwydion wrth Fath am y moch a anfonwyd i "
    "Bryderi o Annwfn gan Arawn, aeth gydag un ar ddeg arall yn rhith beirdd i Ruddlan Teifi, a’u hennill drwy gyfnewid meirch, "
    "milgwn a tharianau a wnaeth drwy ei gelfyddyd; gelwir y mannau y gorffwysent â’r moch yn Mochdref o hyd, a Mochnant; gwnaethant "
    "gut yng Nghreuwyryon yn Arllechwedd; cododd Pryderi’r un cantref ar hugain; cychwynnodd llu Math i Benardd yn Arfon; safasant "
    "o fewn dwy faenor Penardd a Choed Alun, lle’r ymosododd Pryderi; ffodd gwŷr y de i Nant Call ac yna i Ddôl Pen Maen, a cheisio "
    "heddwch, gan roi Gwrgi Gwastra a thri ar hugain o feibion uchelwyr eraill yn wystlon; dywedodd Math na orfodai neb fyth i "
    "ymladd drosto; ymladdodd Pryderi a Gwydion, a lladdwyd Pryderi a’i gladdu ym Maen Tyfiawg uwchben y Felenrhyd; gofynnodd "
    "Gwydion am ryddhau’r gwystlon a rhyddhaodd Math hwy; wedi tair blynedd y brodyr, rhoddodd Math heddwch a chyfeillgarwch "
    "iddynt a gofyn pa forwyn a geisiai, a chynghorodd Gwydion Arianrhod ferch Dôn."),
   _LIB + "mabinogion-math")
_c("f26c-laws-foot", ("Laws of Hywel Dda", "Cyfraith Hywel"),
   "The Venedotian Code, book I, chapter XXXIII, and the Gwentian Code, book I, chapter XXIX: the foot-holder",
   ("Aneurin Owen, Ancient Laws and Institutes of Wales (1841)", "Aneurin Owen, Ancient Laws and Institutes of Wales (1841)"),
   ("The foot-holder is the second of the officers; he has his land free, his linen and woollen, and his horse in attendance; "
    "the office descends to him by privilege of land; he holds the king’s feet in his lap from when the king sits at the "
    "banquet until he goes to sleep, and rubs the king, and in that time guards him against every mischance; he eats from the "
    "same dish as the king, with his back to the fire; his sarhad is six kine and six score of silver; in the Gwentian Code he "
    "sits under the king’s feet, eats from the same dish, lights the candles before the king at meat, has his land free, a "
    "horse from the king, and a share of the gwestfa silver.",
    "Y troediog yw’r ail o’r swyddogion; caiff ei dir yn rhydd, ei liain a’i frethyn, a’i farch wrth law; disgyn y swydd iddo drwy "
    "fraint tir; deil draed y brenin yn ei arffed o’r pryd yr eistedd y brenin wrth y wledd hyd onid êl i gysgu, a rhwbia’r "
    "brenin, a’r pryd hwnnw ei warchod rhag pob anffawd; bwyty o’r un ddysgl â’r brenin, a’i gefn at y tân; ei sarhaed yw chwe "
    "buwch a chwe ugain o arian; yng Nghyfraith Gwent eistedd dan draed y brenin, bwyty o’r un ddysgl, cyneua’r canhwyllau o "
    "flaen y brenin wrth fwyd, caiff ei dir yn rhydd, march gan y brenin, a rhan o arian y westfa."),
   _LIB + "cyfraith-hywel-v1")
_c("f26c-llandaf-iddon", ("Book of Llandaf", "Llyfr Llandaf"),
   "The Book of Llandaf, chapters III and V: the grants of King Iddon son of Ynyr Gwent",
   ("W. J. Rees, The Liber Landavensis (1840)", "W. J. Rees, The Liber Landavensis (1840)"),
   ("Iddon son of Ynyr Gwent is named among the kings who gave churches and lands to Llandaf in Teilo’s lifetime; King Iddon, "
    "son of Ynyr Gwent, gave Lan Garth and all its territory to Archbishop Teilo, and going round the whole territory, carrying "
    "the Gospel on his back, with the clergy bearing crosses and sprinkling holy water, he walked its bounds; he also gave Lann "
    "Mawr, that is Llan Teilo Porth Halauc, where Bivan and his four companions lie; in his time the Saxons came to plunder, he "
    "pursued them and asked Teilo, then at Lanngarth, to pray for him and his army; Teilo prayed on a mountain in the middle of "
    "Cressinic, near the Trothy, a great victory was won and the plunder taken back, and the king gave three modii of land about "
    "that mount; in the time of Bishop Arwystl, King Iddon gave Lann Coit, with three uncias of land and a hawk.",
    "Enwir Iddon fab Ynyr Gwent ymhlith y brenhinoedd a roddodd eglwysi a thiroedd i Landaf yn oes Teilo; rhoddodd y Brenin Iddon, "
    "mab Ynyr Gwent, Lan Garth a’i holl dir i’r Archesgob Teilo, a chan fynd o amgylch yr holl dir, a’r Efengyl ar ei gefn, a’r "
    "clerigwyr yn dwyn croesau ac yn taenellu dŵr swyn, cerddodd ei derfynau; rhoddodd hefyd Lann Mawr, sef Llan Teilo Porth "
    "Halauc, lle gorwedd Bivan a’i bedwar cydymaith; yn ei amser ef daeth y Saeson i ysbeilio, ac ymlidiodd hwy a gofyn i Deilo, "
    "a oedd yn Llanngarth bryd hynny, weddïo drosto a’i fyddin; gweddïodd Teilo ar fynydd yng nghanol Cressinic, ger Troddi, "
    "enillwyd buddugoliaeth fawr a chymryd yr ysbail yn ôl, a rhoddodd y brenin dri modius o dir o amgylch y mynydd; yn amser yr "
    "Esgob Arwystl rhoddodd y Brenin Iddon Lann Coit, â thair uncia o dir a hebog."),
   _LIB + "liber-landavensis-3")
_c("f26c-tysilio-ursula", ("Brut Tysilio", "Brut Tysilio"),
   "Brut y Brenhinedd (the Brut of Tysilio), book III: Macsen, Cynan and the maidens",
   ("Peter Roberts, The Chronicle of the Kings of Britain (1811)", "Peter Roberts, The Chronicle of the Kings of Britain (1811)"),
   ("Maximus and Cynan went to Gaul and Maximus gave Cynan Armorica: ‘This was the first time the Britons went to settle there, "
    "and from this time it has been called Little Britain’; the Armorican Britons, wishing for wives, sent to the Earl of "
    "Cornwall, left to defend Britain, asking for eleven hundred daughters of men of rank and sixty daughters of foreigners and "
    "servants; an adverse wind scattered the ships and sank some; two were seized on the Gallic coast by Gwnwas and Melwas, at "
    "sea in support of Gratian, who learned from the maidens that Britain was drained of troops and made for its north; "
    "Gwnwas was a king of the Huns and Melwas a king of the Pictavians; Maximus sent two legions under Gratian Municeps, and "
    "after several battles Gwnwas and Melwas fled to Ireland.",
    "Aeth Macsen a Chynan i Gâl a rhoddodd Macsen Lydaw i Gynan: dyna’r tro cyntaf i’r Brythoniaid fynd i ymsefydlu yno, ac o’r "
    "amser hwnnw fe’i galwyd yn Llydaw, Prydain Fechan; anfonodd Brythoniaid Llydaw, a hwythau’n dymuno gwragedd, at Iarll "
    "Cernyw, a adawyd i amddiffyn Prydain, i ofyn am un cant ar ddeg o ferched gwŷr bonheddig a thrigain o ferched estroniaid a "
    "gweision; gwasgarodd gwynt croes y llongau a suddo rhai; daliwyd dwy ar arfordir Gâl gan Wnwas a Melwas, a oedd ar y môr o "
    "blaid Grasian, a gafodd wybod gan y morynion fod Prydain yn wag o filwyr a hwylio am ei gogledd; brenin yr Hyniaid oedd "
    "Gwnwas a brenin y Ffichtiaid oedd Melwas; anfonodd Macsen ddwy leng dan Grasian Municeps, ac wedi sawl brwydr ffodd Gwnwas a "
    "Melwas i Iwerddon."),
   _LIB + "brut-tysilio-3")
_c("f26c-nennius-benlli", ("Historia Brittonum", "Historia Brittonum"),
   "Nennius, The History of the Britons, § 32–35: Germanus and Benlli",
   ("J. A. Giles (trans.), Six Old English Chronicles (1848)", "J. A. Giles (cyf.), Six Old English Chronicles (1848)"),
   ("St Germanus came to preach in Britain; the tyrant king Benlli would not let him into his city; one of the king’s servants "
    "took him in, was baptized with his sons and all the people of that part of the country, and Germanus blessed him: ‘a king "
    "shall not be wanting of thy seed for ever’; his name was Catel Drunluc; ‘from a servant he became a king: all his sons were "
    "kings, and from their offspring the whole country of Powys has been governed to this day’.",
    "Daeth Sant Garmon i bregethu ym Mhrydain; ni adawai’r brenin gormesol Benlli ef i’w ddinas; derbyniodd un o weision y brenin "
    "ef, a’i fedyddio gyda’i feibion a holl bobl y rhan honno o’r wlad, a bendithiodd Garmon ef: ni bydd eisiau brenin o’th had "
    "fyth; Cadell Ddyrnllug oedd ei enw; o was daeth yn frenin, bu ei holl feibion yn frenhinoedd, ac o’u hil hwy y llywodraethwyd "
    "holl wlad Powys hyd heddiw."),
   _LIB + "giles-documents-nennius-1")
_c("f26c-brut-llanbadarn", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, 1100–1170: the years 1127, 1137, 1145 and 1163 (1122, 1136, 1145 and 1162 in the chronicle’s reckoning)",
   ("John Williams ab Ithel (trans., 1860)", "John Williams ab Ithel (cyf., 1860)"),
   ("Daniel son of Sulien died, the man who had been arbitrator between Gwynedd and Powys, in whom none could find blame, for "
    "he was peaceful and beloved by all, and archdeacon of Powys; Ieuan, high priest of Llanbadarn, died, ‘the man who was the "
    "wisest of the wise, after leading his life religiously … on the third day of the calends of April’; in the same year the sons of Gruffudd ap Cynan came a third time "
    "into Ceredigion and burned the castles of Ystrad Meurig, Llanstephan, Humfrey’s castle and Carmarthen; Sulien son of "
    "Rhygyfarch died, ‘adopted son of the church’ of St Padarn, an especial teacher, a speaker for his nation, a pleader among "
    "arbitrators, the peacemaker of several nations; Cedifor son of Daniel, archdeacon of Ceredigion, died, and Henry son of "
    "Arthen, ‘the supreme teacher in general of all the scholars’.",
    "Bu farw Daniel fab Sulien, y gŵr a fuasai’n ganolwr rhwng Gwynedd a Phowys, ac na allai neb gael bai arno, oherwydd "
    "heddychlon ydoedd a hoff gan bawb, ac archddiacon Powys; bu farw Ieuan, archoffeiriad Llanbadarn, y gŵr doethaf o’r doethion, "
    "wedi byw ei fywyd yn grefyddol, ar y trydydd dydd o galan Ebrill; yr un flwyddyn daeth meibion Gruffudd ap Cynan y drydedd waith i "
    "Geredigion a llosgi cestyll Ystrad Meurig, Llansteffan, castell Hwmffre a Chaerfyrddin; bu farw Sulien fab Rhygyfarch, mab maeth eglwys Badarn, "
    "athro arbennig, llefarydd dros ei genedl, dadleuwr ymhlith cymrodeddwyr, tangnefeddwr llawer cenedl; bu farw Cedifor fab "
    "Daniel, archddiacon Ceredigion, a Henri fab Arthen, prif athro’r holl ysgolheigion."),
   _LIB + "brut-tywysogion-1136-1170")

# ================================================================ sources: other books and bodies
_c("f26c-lbs-non", ("Lives of the British Saints", "Lives of the British Saints"), "S. Non, Widow, pp. 22–24", _LBS,
   ("Non, sometimes called Bendigaid, the Blessed, was the daughter of Cynyr of Caer Gawch in Menevia by Anna, daughter of "
    "Gwrthefyr Fendigaid; Cynyr is said to have ruled the district later called Pebidiog, or Dewisland; he was father also of "
    "Gwen, Banhadlen and Gwestlan, bishop of Old Menevia; a mystery play in Breton, Buhez Santez Nonn, was acted for many years "
    "on her festival at Dirinon; a manuscript of about 1400 was found there and published at Paris in 1837 by the Abbé Sionnet, "
    "and re-edited with a French translation by E. Ernault in 1887; it has three parts, her Life, the miracles at her tomb, and "
    "the life and death of St David; Fenton wrote of her well: ‘The fame this consecrated spring had obtained is incredible … In "
    "my infancy … I was often dipped in it, and offerings, however trifling, even of a farthing or a pin, were made after each "
    "ablution, and the bottom of the well shone with votive brass’, the spring being reported to ebb and flow and to be of "
    "wondrous efficacy for the eyes; Browne Willis (1717) says simple people still went to offer pins and pebbles; the Sayings of "
    "the Wise give ‘Hast thou heard the saying uttered by Non? The mother of Dewi Sant was she — There is no madness like "
    "contention (Nid ynfyd ond ymryson)’; Dafydd ap Gwilym and other bards often allude to her beauty, and Lewys Glyn Cothi "
    "notes her miracles after death.",
    "Merch Cynyr o Gaer Gawch ym Mynyw oedd Non, a elwir weithiau’n Fendigaid, o Anna ferch Gwrthefyr Fendigaid; dywedir i Gynyr "
    "lywodraethu’r ardal a elwid wedyn yn Bebidiog, neu Ddewisland; roedd hefyd yn dad i Wen, Banhadlen a Gwestlan, esgob Hen "
    "Fynyw; chwaraeid drama firagl yn Llydaweg, Buhez Santez Nonn, am flynyddoedd lawer ar ei gŵyl yn Dirinon; cafwyd yno "
    "lawysgrif o tua 1400, a’i chyhoeddi ym Mharis yn 1837 gan yr Abbé Sionnet, a’i hailolygu gyda chyfieithiad Ffrangeg gan E. "
    "Ernault yn 1887; mae iddi dair rhan, ei Buchedd, y gwyrthiau wrth ei bedd, a bywyd a marwolaeth Dewi Sant; ysgrifennodd "
    "Fenton am ei ffynnon fod ei bri yn anghredadwy, iddo yn blentyn gael ei drochi ynddi’n aml, ac y gwneid offrwm, ffyrling neu "
    "bin, wedi pob trochiad, nes bod gwaelod y ffynnon yn disgleirio o bres offrwm, a dywedid bod y ffynnon yn trai a llanw ac yn "
    "rhyfeddol at anhwylder y llygaid; dywed Browne Willis (1717) fod pobl syml yn dal i fynd i offrymu pinnau a cherrig mân; "
    "yng Ngeiriau’r Doethion ceir ‘A glywaist ti a ddywed Non, mam Dewi Sant: Nid ynfyd ond ymryson’; cyfeiria Dafydd ap Gwilym a "
    "beirdd eraill yn aml at ei phrydferthwch, a nododd Lewys Glyn Cothi ei gwyrthiau wedi ei marw."),
   _LBSURL)
_c("f26c-lbs-clematius", ("Lives of the British Saints", "Lives of the British Saints"),
   "S. Ursula and the Eleven Thousand Virgins: the inscription of Clematius at Cologne, pp. 312–314", _LBS,
   ("In the church of St Ursula at Cologne is a flat slab of limestone, 20 by 28 inches, with a Latin inscription: Clematius, a "
    "man of illustrious rank (vir clarissimus), ‘frequently admonished by flaming visions’, according to his vow and out of his "
    "own means rebuilt from the foundations, on its original site, the basilica ‘where the holy virgins shed their blood for "
    "Christ’, and forbade the burial there of any but the virgins; its genuineness was accepted by De Rossi, Le Blant, Ritschl, "
    "Krauss and other high authorities; it cannot be later than 406, when Cologne fell to the Ripuarian Franks, and its lettering "
    "is that of the Latin West before Attila; a preacher not later than 834 quotes half of it; it shows that there had been "
    "virgin martyrs at Cologne, that a martyrium had been raised over them, and that it was rebuilt by Clematius.",
    "Yn eglwys Santes Wrswla yn Köln mae llechen wastad o garreg galch, 20 wrth 28 modfedd, ag arysgrif Ladin: ailgododd "
    "Clematius, gŵr o radd uchel (vir clarissimus), wedi ei rybuddio’n fynych gan weledigaethau fflamllyd, yn ôl ei adduned ac "
    "o’i eiddo ei hun, o’i sylfeini ac ar ei safle gwreiddiol, y fasilica lle collodd y gwyryfon sanctaidd eu gwaed dros Grist, "
    "a gwaharddodd gladdu yno neb ond y gwyryfon; derbyniwyd ei bod yn ddilys gan De Rossi, Le Blant, Ritschl, Krauss ac "
    "awdurdodau uchel eraill; ni all fod yn ddiweddarach na 406, pan syrthiodd Köln i’r Ffranciaid Rhipwaraidd, ac mae ei "
    "llythrennau o’r Gorllewin Lladin cyn Attila; dyfynna pregethwr heb fod yn ddiweddarach na 834 hanner ohoni; dengys fod "
    "gwyryfon merthyr wedi bod yn Köln, i ferthyrfa gael ei chodi drostynt, ac i Clematius ei hailgodi."),
   _LBSURL)
_c("f26c-johnson", ("General History of the Pyrates", "General History of the Pyrates"),
   "A General History of the Pyrates (1724), chapter IX, ‘Of Captain Roberts’",
   ("Captain Charles Johnson", "Capten Charles Johnson"),
   ("Roberts’s articles, as the pirates themselves reported them: every man has a vote in affairs of moment and an equal title "
    "to fresh provisions and strong liquors; no person to game at cards or dice for money; lights and candles out at eight "
    "o’clock at night, any drinking after that on the open deck, which Roberts believed would give a check, for he was a sober "
    "man himself; arms to be kept clean and fit for service; no striking one another on board, quarrels to be ended on shore; "
    "a man losing a limb to have about £180 (800 dollars, pieces of eight) from the public stock; the captain and quartermaster two shares of a prize, the "
    "master, boatswain and gunner one and a half, other officers one and a quarter; the musicians to have rest on the Sabbath "
    "day; new comers swore to the articles on a Bible kept for that purpose only, and a jury settled any doubt about them; "
    "Roberts was a tall dark man near forty, born at ‘Newey-bagh, nigh Haverford-West, in Pembrokshire’, of good natural parts "
    "and personal bravery; he first came among them out of the Prince at Anamaboe, where he served as second mate; his motto "
    "was ‘A merry Life and a short one’; he is said to have had an aversion to forcing men into that service and to have got "
    "some their discharge; when he fell, a man of his crew ran to him, found him dead, burst into tears and wished the next shot "
    "might be his; they threw him overboard with his arms and ornaments, as he had often asked; when Roberts was gone, as though he had been the life and soul of the company, their "
    "spirits sank.",
    "Erthyglau Roberts, fel yr adroddodd y môr-ladron eu hunain hwy: mae gan bob dyn bleidlais mewn materion o bwys a hawl gyfartal "
    "i fwyd ffres a diodydd cryf; neb i hapchwarae â chardiau na disiau am arian; diffodd y goleuadau a’r canhwyllau am wyth o’r "
    "gloch y nos, ac unrhyw yfed wedi hynny ar y dec agored, a gredai Roberts a fyddai’n ffrwyn, gan ei fod ef ei hun yn ddyn "
    "sobr; cadw arfau’n lân ac yn barod; dim taro’i gilydd ar fwrdd y llong, a therfynu cwerylon ar y lan; dyn a gollai aelod i "
    "gael tua £180 (800 doler, darnau wyth) o’r gronfa gyffredin; y capten a’r cwartrfeistr i gael dwy gyfran o ysbail, y meistr, y bosn a’r gynnwr gyfran "
    "a hanner, a swyddogion eraill gyfran a chwarter; y cerddorion i gael gorffwys ar y Saboth; tyngai newydd-ddyfodiaid i’r "
    "erthyglau ar Feibl a gedwid i hynny’n unig, a setlai rheithgor unrhyw amheuaeth amdanynt; dyn tal, tywyll ydoedd Roberts, "
    "yn agos at ddeugain, wedi ei eni yn ‘Newey-bagh, nigh Haverford-West, in Pembrokshire’, o ddoniau naturiol da a dewrder "
    "personol; daeth yn eu plith gyntaf o’r Prince yn Anamaboe, lle’r oedd yn ail fêt; ei arwyddair oedd ‘A merry Life and a "
    "short one’; dywedir bod yn gas ganddo orfodi dynion i’r gwasanaeth hwnnw ac iddo gael rhyddhau rhai; pan syrthiodd, rhedodd un "
    "o’i griw ato, ei gael yn farw, torri i wylo a dymuno i’r ergyd nesaf fod iddo ef; taflasant ef dros yr ochr gyda’i arfau a’i "
    "addurniadau, fel y gofynasai’n fynych; wedi i Roberts fynd, fel pe bai ef wedi bod yn fywyd ac enaid y cwmni, suddodd eu "
    "hysbryd."),
   "https://archive.org/details/ageneralhistoryo40580gut")
_c("f26c-agor-ablett", ("Agor", "Agor"), "Noah Ablett",
   ("Agor, Cwm, the South Wales Coalfield", "Agor, Cwm, Maes Glo De Cymru"),
   ("Noah Ablett was born in Porth in the Rhondda in 1883 and worked as a miner; in 1907 he won a scholarship to Ruskin "
    "College, Oxford, and on his return set up classes in Marxist economics for miners; in 1911 he became checkweigher at "
    "Mardy colliery and helped set up the Unofficial Reform Committee, which in 1912 published The Miners’ Next Step, demanding "
    "a minimum wage and the miners’ control of the mines; from 1921 to 1926 he was on the executive of the Miners’ Federation of "
    "Great Britain; he died in 1935.",
    "Ganed Noah Ablett yn y Porth yn y Rhondda yn 1883 a gweithiodd yn löwr; yn 1907 enillodd ysgoloriaeth i Goleg Ruskin, "
    "Rhydychen, ac wedi dychwelyd sefydlodd ddosbarthiadau economeg Farcsaidd i lowyr; yn 1911 daeth yn bwyswr ym mhwll y Maerdy "
    "a helpu i sefydlu’r Pwyllgor Diwygio Answyddogol, a gyhoeddodd yn 1912 The Miners’ Next Step, yn mynnu isafswm cyflog a "
    "rheolaeth y glowyr ar y pyllau; o 1921 hyd 1926 bu ar bwyllgor gwaith Ffederasiwn Glowyr Prydain Fawr; bu farw yn 1935."),
   "https://agor.org.uk/cwm/themes/people/noah_ablett.asp")
_c("f26c-dwb-ablett", ("DWB", "Y Bywgraffiadur"), "Ablett, Noah (1883–1935), miner and trade union leader",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He was elected to the executive of the South Wales Miners’ Federation in January 1911, and later to the executive of the "
    "Miners’ Federation of Great Britain; he was one of the leaders of the opposition to the older miners’ leaders such as "
    "William Abraham (Mabon), and spread syndicalist and Marxist ideas; with others, among them A. J. Cook, he formed an "
    "unofficial committee which issued the pamphlet The Miners’ Next Step; in 1918 he was appointed miners’ agent at Merthyr "
    "Tydfil, a post he held until his death.",
    "Etholwyd ef i bwyllgor gwaith Ffederasiwn Glowyr De Cymru yn Ionawr 1911, ac wedyn i bwyllgor gwaith Ffederasiwn Glowyr "
    "Prydain Fawr; roedd yn un o arweinwyr y gwrthwynebiad i hen arweinwyr y glowyr fel William Abraham (Mabon), a lledaenodd "
    "syniadau syndicalaidd a Marcsaidd; gydag eraill, yn eu plith A. J. Cook, ffurfiodd bwyllgor answyddogol a gyhoeddodd y "
    "pamffled The Miners’ Next Step; yn 1918 fe’i penodwyd yn asiant y glowyr ym Merthyr Tudful, swydd a ddaliodd hyd ei farw."),
   "https://biography.wales/article/s1-ABLE-NOA-1883")

# ================================================================ pages
ADD["battle:rhodri878"] = dict(
    en=["## The Kings of the South Turn to Alfred",
        "That long rule of Rhodri’s line lay far ahead when he fell. In the years after 878 his sons had first to hold what their "
        "father had won, and the other kings of Wales watched them closely. Asser of St Davids, who knew them, wrote that the sons "
        "of Rhodri worked strenuously together, and Lloyd read his words to mean that they were pressing hard on the royal houses "
        "of the south that still stood apart.[[cite:f26c-lloyd1-rhodri]]",
        "In Dyfed, Hyfaidd ap Bledri feared the new lords of Seisyllwg. In Brycheiniog, Elise ap Tewdwr, of the old line of "
        "Brychan, feared for his crown. In Glywysing and Gwent, Hywel ap Rhys and the brothers Brochwel and Ffernfael, sons of "
        "Meurig, were troubled most by the Mercians.[[cite:f26c-lloyd1-rhodri]]",
        "Alfred of Wessex had won his great victory over the Danes in 878, the very year of Rhodri’s fall, and he had taken "
        "English Mercia into his own hands, giving its rule to the ealdorman Æthelred. So it came about, Lloyd wrote, that "
        "Hyfaidd, Elise, Hywel, Brochwel and Ffernfael all placed themselves under Alfred’s protection.[[cite:f26c-lloyd1-rhodri]]",
        "## Anarawd at the Court of Alfred",
        "With the kings of the south looking to Wessex, Anarawd too had to choose his friends. After his victory on the Conwy in "
        "881 he first made an alliance with the Danish king of York, whose realm reached as far as the Mersey, to guard Gwynedd "
        "against Mercia.[[cite:f26c-lloyd1-rhodri]]",
        "The Danes proved poor allies, and in time Anarawd made his peace with Alfred. He paid the king a formal visit at his "
        "court, the first visit of its kind on record by a Welsh king to an English one, and he was received as his rank deserved "
        "and treated with great generosity.[[cite:f26c-lloyd1-rhodri]]",
        "The Dictionary of Welsh Biography adds that Alfred stood as his godfather at his confirmation and gave him honour and "
        "gifts, and that Anarawd’s place beside the king of Wessex was the equal of that of Æthelred of Mercia, as Asser records "
        "in 893.[[cite:pk-anarawd-dwb]]",
        "## Rhodri’s Grandsons",
        "So the sons of Rhodri kept their father’s lands into a new century. Merfyn died in 904, Cadell in 909 and Anarawd, the "
        "eldest, in 916.[[cite:f26c-lloyd1-918]]",
        "By then a new generation ruled. Idwal Foel, the son of Anarawd, held Gwynedd, and Hywel and Clydog, the sons of Cadell, "
        "held the south. In 918 the chronicle kept at Winchester named the three together, ‘Hywel and Clydog and Idwal’, when "
        "they went with all the Cymry to Edward the Elder and took him as their lord.[[cite:f26c-lloyd1-918]]",
        "Hywel, the grandson of the king who fell in 878, went on to join Seisyllwg and Dyfed into the one kingdom of Deheubarth, "
        "from the Dyfi to the Tawe, and he alone among the rulers of medieval Wales was remembered as ‘the Good’. The union that "
        "Rhodri had built was broken at his death, but in his grandsons it was rising again.[[cite:f26c-lloyd1-918]]"],
    cy=["## Brenhinoedd y de yn troi at Alffred",
        "Roedd teyrnasiad hir llinach Rhodri ymhell yn y dyfodol pan syrthiodd. Yn y blynyddoedd wedi 878 roedd yn rhaid i’w feibion "
        "yn gyntaf ddal yr hyn a enillodd eu tad, a gwyliai brenhinoedd eraill Cymru hwy’n ofalus. Ysgrifennodd Asser o Dyddewi, a’u "
        "hadwaenai, fod meibion Rhodri’n cydweithio’n daer, a darllenodd Lloyd ei eiriau i olygu eu bod yn pwyso’n drwm ar dai "
        "brenhinol y de a safai ar wahân o hyd.[[cite:f26c-lloyd1-rhodri]]",
        "Yn Nyfed, ofnai Hyfaidd ap Bledri arglwyddi newydd Seisyllwg. Ym Mrycheiniog, ofnai Elise ap Tewdwr, o hen linach Brychan, "
        "am ei goron. Yng Nglywysing a Gwent, y Mersiaid a flinai fwyaf ar Hywel ap Rhys a’r brodyr Brochwel a Ffernfael, meibion "
        "Meurig.[[cite:f26c-lloyd1-rhodri]]",
        "Roedd Alffred o Wessex wedi ennill ei fuddugoliaeth fawr ar y Daniaid yn 878, union flwyddyn cwymp Rhodri, a chymerasai’r "
        "Mers Seisnig i’w law ei hun, gan roi ei llywodraeth i’r iarll Æthelred. Felly y bu, ysgrifennodd Lloyd, i Hyfaidd, Elise, "
        "Hywel, Brochwel a Ffernfael oll roi eu hunain dan nawdd Alffred.[[cite:f26c-lloyd1-rhodri]]",
        "## Anarawd yn llys Alffred",
        "A brenhinoedd y de yn edrych at Wessex, bu raid i Anarawd hefyd ddewis ei gyfeillion. Wedi ei fuddugoliaeth ar afon Conwy "
        "yn 881 gwnaeth gynghrair yn gyntaf â brenin Danaidd Efrog, a’i deyrnas yn cyrraedd cyn belled â Merswy, i warchod Gwynedd "
        "rhag Mersia.[[cite:f26c-lloyd1-rhodri]]",
        "Cynghreiriaid gwael fu’r Daniaid, ac ymhen amser cymododd Anarawd ag Alffred. Ymwelodd yn ffurfiol â’r brenin yn ei lys, yr "
        "ymweliad cyntaf o’i fath a gofnodwyd gan frenin o Gymro at frenin o Sais, a chafodd ei dderbyn fel y gweddai i’w safle a’i "
        "drin yn hael iawn.[[cite:f26c-lloyd1-rhodri]]",
        "Ychwanega’r Bywgraffiadur i Alffred sefyll yn dad bedydd iddo yn ei gonffyrmasiwn a rhoi anrhydedd a rhoddion iddo, a bod "
        "lle Anarawd wrth ochr brenin Wessex yn gyfartal â lle Æthelred o Fersia, fel y cofnoda Asser yn 893.[[cite:pk-anarawd-dwb]]",
        "## Wyrion Rhodri",
        "Felly cadwodd meibion Rhodri diroedd eu tad i ganrif newydd. Bu farw Merfyn yn 904, Cadell yn 909 ac Anarawd, yr hynaf, yn "
        "916.[[cite:f26c-lloyd1-918]]",
        "Erbyn hynny teyrnasai cenhedlaeth newydd. Daliai Idwal Foel, mab Anarawd, Wynedd, a daliai Hywel a Chlydog, meibion Cadell, "
        "y de. Yn 918 enwodd y cronicl a gedwid yng Nghaerwynt y tri ynghyd, ‘Hywel a Clydog ac Idwal’, pan aethant gyda’r holl "
        "Gymry at Edward yr Hynaf a’i gymryd yn arglwydd iddynt.[[cite:f26c-lloyd1-918]]",
        "Aeth Hywel, ŵyr y brenin a syrthiodd yn 878, ymlaen i uno Seisyllwg a Dyfed yn un deyrnas Deheubarth, o’r Ddyfi i’r Tawe, "
        "ac ef yn unig o lywodraethwyr Cymru’r Oesoedd Canol a gofiwyd fel ‘y Da’. Torrwyd yr undeb a adeiladodd Rhodri pan fu farw, "
        "ond yn ei wyrion roedd yn codi eto.[[cite:f26c-lloyd1-918]]"],
)

ADD["battle:anglesey1098"] = dict(
    en=["## Why the Island Was Saved",
        "The road to that wider realm began on the shore of Môn in 1098, and the historian J. E. Lloyd asked why one arrow had "
        "changed so much. King Magnus did not follow up his success. His fleet sailed away as suddenly as it had come, and for a "
        "moment the Normans were masters of the island again.[[cite:f26c-lloyd2-1098]]",
        "Yet the attempt to make Môn a Norman settlement was given up for good. The captives were carried off across the Conwy, "
        "and no large body of soldiers seems to have been left behind in Môn or Arfon.[[cite:f26c-lloyd2-1098]]",
        "Lloyd found the answer in the sea. Without command of the sea road to Chester, Rhuddlan and Degannwy, a Norman lord in Môn "
        "was helpless, at the mercy of enemies who could close every road for his supplies and his reinforcements. The fleet of "
        "Magnus had shown how quickly such a danger could rise, and the earls judged that the risks of war in Gwynedd were too "
        "great.[[cite:f26c-lloyd2-1098]]",
        "## The King with Three Ships",
        "Gruffudd’s own Life, the History of Gruffudd ap Cynan, tells the same summer from the side of the Cymry. It says that the "
        "earls bought over the sixteen ships that had come from Ireland to help him, and that Gruffudd and his son-in-law Cadwgan "
        "crossed to Ireland in a skiff.[[cite:f26c-gc-life]]",
        "When the king of Norway came, the Life says, he asked through an interpreter what island this was and who was its lord. "
        "When he heard of the ravaging he pitied the people, and he came in to land with three ships. Rising in the prow, he struck "
        "Hugh, earl of Shrewsbury, in the eye with an arrow.[[cite:f26c-gc-life]]",
        "After the fleet had gone, Earl Hugh of Chester led the men of Gwynedd and all their goods away to the cantref of Rhos. When "
        "Gruffudd came home he made peace with the earl, and three holdings in Rhos were given to him.[[cite:f26c-gc-life]]",
        "## Magnus Comes Again",
        "Magnus had not finished with the Irish Sea. He spent the winter of 1102 to 1103 in the Isle of Man, building castles there, "
        "and part of their timber was cut in the forests of Môn, as the Brut records.[[cite:f26c-lloyd2-1102]]",
        "In August 1103 he fell in a skirmish near Downpatrick, on a raid into Ulster, and the king who had saved Môn by chance "
        "never came back to it.[[cite:f26c-lloyd2-1102]]",
        "By then Gruffudd’s long climb had begun. Through the skill of Hervé, bishop of Bangor, Henry I gave him Llŷn, Eifionydd, "
        "Ardudwy and Arllechwedd, and the next year Gruffudd went over to Môn with his people and settled it. The island that the "
        "earls had ravaged in 1098 was the heart of Gwynedd once more, and in his last years, his Life says, Gwynedd glittered with "
        "limewashed churches like the sky with stars.[[cite:f26c-gc-life]]"],
    cy=["## Pam yr achubwyd yr ynys",
        "Dechreuodd y ffordd i’r deyrnas ehangach honno ar lan Môn yn 1098, a gofynnodd yr hanesydd J. E. Lloyd pam y newidiodd un "
        "saeth gymaint. Ni wnaeth y Brenin Magnus ddim o’i lwyddiant. Hwyliodd ei lynges ymaith mor ddisymwth ag y daeth, ac am "
        "ennyd roedd y Normaniaid yn feistri ar yr ynys eto.[[cite:f26c-lloyd2-1098]]",
        "Eto rhoddwyd y gorau am byth i’r ymgais i wneud Môn yn wladfa Normanaidd. Dygwyd y caethion dros afon Conwy, ac ni adawyd, "
        "mae’n debyg, gorff mawr o filwyr ar ôl ym Môn nac Arfon.[[cite:f26c-lloyd2-1098]]",
        "Yn y môr y cafodd Lloyd yr ateb. Heb reoli’r ffordd fôr i Gaer, Rhuddlan a Degannwy, roedd arglwydd Normanaidd ym Môn yn "
        "ddiymadferth, ar drugaredd gelynion a allai gau pob ffordd i’w gyflenwadau a’i atgyfnerthion. Dangosasai llynges Magnus "
        "mor sydyn y gallai’r fath berygl godi, a barnodd yr ieirll fod peryglon rhyfela yng Ngwynedd yn ormod.[[cite:f26c-lloyd2-1098]]",
        "## Y brenin â thair llong",
        "Mae Buchedd Gruffudd ei hun, Hanes Gruffudd ap Cynan, yn adrodd yr un haf o ochr y Cymry. Dywed i’r ieirll brynu’r un llong "
        "ar bymtheg a ddaethai o Iwerddon i’w helpu, ac i Ruffudd a’i fab-yng-nghyfraith Cadwgan groesi i Iwerddon mewn "
        "ysgraff.[[cite:f26c-gc-life]]",
        "Pan ddaeth brenin Norwy, medd y Fuchedd, gofynnodd drwy gyfieithydd pa ynys oedd hon a phwy oedd ei harglwydd. Pan glywodd am "
        "yr anrhaith tosturiodd wrth y bobl, a daeth i dir â thair llong. Gan godi ym mhen blaen y llong, trawodd Huw, iarll Amwythig, "
        "yn ei lygad â saeth.[[cite:f26c-gc-life]]",
        "Wedi i’r llynges fynd, arweiniodd Iarll Huw o Gaer wŷr Gwynedd a’u holl eiddo ymaith i gantref Rhos. Pan ddaeth Gruffudd adref "
        "gwnaeth heddwch â’r iarll, a rhoddwyd iddo dair tref yn Rhos.[[cite:f26c-gc-life]]",
        "## Magnus yn dod eto",
        "Nid oedd Magnus wedi gorffen â Môr Iwerddon. Treuliodd aeaf 1102 i 1103 yn Ynys Manaw, yn codi cestyll yno, a thorrwyd rhan "
        "o’u coed yn fforestydd Môn, fel y cofnoda’r Brut.[[cite:f26c-lloyd2-1102]]",
        "Ym mis Awst 1103 syrthiodd mewn ysgarmes ger Downpatrick, ar gyrch i Wlster, ac ni ddaeth y brenin a achubodd Fôn ar ddamwain "
        "fyth yn ôl ati.[[cite:f26c-lloyd2-1102]]",
        "Erbyn hynny roedd dringfa hir Gruffudd wedi dechrau. Drwy fedr Hervé, esgob Bangor, rhoddodd Harri I iddo Lŷn, Eifionydd, "
        "Ardudwy ac Arllechwedd, a’r flwyddyn ganlynol aeth Gruffudd drosodd i Fôn gyda’i bobl a’i chyfanheddu. Roedd yr ynys a "
        "anrheithiodd yr ieirll yn 1098 yn galon Gwynedd unwaith eto, ac yn ei flynyddoedd olaf, medd ei Fuchedd, disgleiriai Gwynedd "
        "o eglwysi gwyngalchog fel y ffurfafen o sêr.[[cite:f26c-gc-life]]"],
)

ADD["person:rhonabwy"] = dict(
    en=["## Madog’s Powys",
        "The Dream ends in the age of Arthur, but it begins in a real kingdom, in the days of a real king. Madog ap Maredudd was "
        "reckoned overlord of the whole of Powys, and his lands were said to reach from Pulford, near Chester, to the far end of "
        "Arwystli. The Dream itself opens with the same boundaries: Madog held Powys from Porfoed to Gwauan in the uplands of "
        "Arwystli.[[cite:f26c-lloyd2-madog]][[cite:f26c-mab-rhonabwy]]",
        "The poet Gwalchmai sang of that realm in Madog’s own lifetime, and Lloyd gave his lines in English: ‘From Plynlimmon’s top to "
        "the gates of Chester, From the lights of high-roofed Bangor To the edge of Meirionydd’s limit.’ The Bangor of the poem is "
        "Bangor Is-coed.[[cite:f26c-lloyd2-madog]]",
        "In 1149 Madog came down from the hills of Cyrn y Bwch, took Oswestry and repaired its castle for his own use, and his son "
        "Owain Brogyntyn was brought up at Brogyntyn, a little north of the town. Lloyd noted that the author of the Dream makes "
        "Madog the undisputed lord of Dudleston and of all the land between the Ceiriog and the Vyrnwy.[[cite:f26c-lloyd2-madog]]",
        "## The Search for Iorwerth",
        "It was out of Madog’s own family that Rhonabwy’s journey came. His brother Iorwerth, the Dream says, was not his equal in "
        "rank, and grieved that he had no share in Madog’s honour. Madog offered to make him penteulu, the captain of his household, "
        "with horses and arms and honour like his own, but Iorwerth refused and rode raiding into England.[[cite:f26c-mab-rhonabwy]]",
        "Lloyd saw history behind it. Iorwerth Goch was a true son of Maredudd of Powys, and the Dream shows him with no lands of his "
        "own in his brother’s time, left to be content with the office of penteulu.[[cite:f26c-lloyd2-madog]]",
        "So Madog and the men of Powys set a hundred men in each of the three best commots of Powys to seek him: in the plains from "
        "Aber Ceiriog, in Allictwn Ver and in Rhyd Wilure on the Vyrnwy, and they spread them out as far as Nillystwn Trevan.[[cite:f26c-mab-rhonabwy]]",
        "## Three Men of Powys",
        "One of the seekers was Rhonabwy. With him rode two companions whose homes the Dream names with care: Cynwrig Frychgoch, a "
        "man of Mawddwy, and Cadwgan Fras, a man of Moelfre in Cynllaith. Together they came to the house of Heilyn Goch, son of "
        "Cadwgan son of Iddon.[[cite:f26c-mab-rhonabwy]]",
        "The names belong to the Powys of Madog’s day: the Ceiriog and the Vyrnwy, Mawddwy and Cynllaith, the border lands "
        "near Oswestry that Madog had won. The writer set his dreamer on a plain road through a land his hearers knew, and only then, "
        "on the yellow calf-skin in Heilyn’s smoky hall, did he open the door into the island of Arthur.[[cite:f26c-lloyd2-madog]][[cite:f26c-mab-rhonabwy]]"],
    cy=["## Powys Madog",
        "Yn oes Arthur y diwedda’r Breuddwyd, ond mewn teyrnas go iawn y mae’n dechrau, yn nyddiau brenin go iawn. Cyfrifid Madog ap "
        "Maredudd yn arglwydd ar Bowys gyfan, a dywedid bod ei diroedd yn ymestyn o Pulford, ger Caer, hyd eithaf Arwystli. Mae’r "
        "Breuddwyd ei hun yn agor â’r un terfynau: daliai Madog Bowys o Borfoed hyd Wauan yng ngwarthaf "
        "Arwystli.[[cite:f26c-lloyd2-madog]][[cite:f26c-mab-rhonabwy]]",
        "Canodd y bardd Gwalchmai am y deyrnas honno yn oes Madog ei hun, a rhoddodd Lloyd ei linellau yn Saesneg: o ben Pumlumon hyd "
        "byrth Caer, o oleuadau Bangor uchel ei thoeau hyd ymyl terfyn Meirionydd. Bangor Is-coed yw Bangor y gerdd.[[cite:f26c-lloyd2-madog]]",
        "Yn 1149 daeth Madog i lawr o fryniau Cyrn y Bwch, cipio Croesoswallt a thrwsio’i chastell at ei ddefnydd ei hun, a magwyd ei "
        "fab Owain Brogyntyn ym Mrogyntyn, ychydig i’r gogledd o’r dref. Nododd Lloyd fod awdur y Breuddwyd yn gwneud Madog yn arglwydd "
        "diamheuol ar Dudleston a’r holl dir rhwng Ceiriog ac Efyrnwy.[[cite:f26c-lloyd2-madog]]",
        "## Chwilio am Iorwerth",
        "O deulu Madog ei hun y daeth taith Rhonabwy. Nid oedd ei frawd Iorwerth, medd y Breuddwyd, gyfuwch ag ef, a thristâi nad oedd "
        "ganddo ran yn anrhydedd Madog. Cynigiodd Madog ei wneud yn benteulu, capten ei osgordd, â meirch ac arfau ac anrhydedd fel "
        "ei eiddo ef ei hun, ond gwrthododd Iorwerth a mynd ar herw i Loegr.[[cite:f26c-mab-rhonabwy]]",
        "Gwelai Lloyd hanes y tu ôl i hyn. Roedd Iorwerth Goch yn fab go iawn i Faredudd o Bowys, a dengys y Breuddwyd ef heb diroedd "
        "o’i eiddo’i hun yn amser ei frawd, yn gorfod bodloni ar swydd penteulu.[[cite:f26c-lloyd2-madog]]",
        "Felly gosododd Madog a gwŷr Powys gant o wŷr ym mhob un o dri chwmwd gorau Powys i’w geisio: yn y gwastadeddau o Aber "
        "Ceiriog, yn Allictwn Ver ac yn Rhyd Wilure ar Efyrnwy, a’u lledu hyd Nillystwn Trevan.[[cite:f26c-mab-rhonabwy]]",
        "## Tri gŵr o Bowys",
        "Un o’r ceiswyr oedd Rhonabwy. Gydag ef marchogai dau gydymaith y mae’r Breuddwyd yn enwi eu cartrefi’n ofalus: Cynwrig "
        "Frychgoch, gŵr o Fawddwy, a Chadwgan Fras, gŵr o Foelfre yng Nghynllaith. Gyda’i gilydd daethant i dŷ Heilyn Goch, mab "
        "Cadwgan fab Iddon.[[cite:f26c-mab-rhonabwy]]",
        "Perthyn yr enwau i Bowys oes Madog: Ceiriog ac Efyrnwy, Mawddwy a Chynllaith, y gororau ger Croesoswallt a enillodd "
        "Madog. Gosododd yr awdur ei freuddwydiwr ar ffordd blaen drwy wlad a adwaenai ei wrandawyr, a dim ond wedyn, ar groen y llo "
        "melyn yn neuadd fyglyd Heilyn, yr agorodd y drws i ynys Arthur.[[cite:f26c-lloyd2-madog]][[cite:f26c-mab-rhonabwy]]"],
)

ADD["event:The Fed"] = dict(
    en=["## A New Generation",
        "Mabon’s way of moderation led the Fed through its first years, but by 1911 younger men with other ideas were rising in the "
        "union.[[cite:f26c-dwb-ablett]]",
        "One of them was Noah Ablett. He was born in Porth in the Rhondda in 1883 and worked as a miner, and in 1907 he won a "
        "scholarship to Ruskin College, Oxford. When he came home he set up classes in Marxist economics for the miners.[[cite:f26c-agor-ablett]]",
        "In January 1911 Ablett was elected to the executive of the Fed, and he became one of the leaders of those who stood against "
        "the older leaders such as Mabon.[[cite:f26c-dwb-ablett]] In the same year he became checkweigher at Mardy colliery and "
        "helped to set up the Unofficial Reform Committee.[[cite:f26c-agor-ablett]]",
        "## The Miners’ Next Step",
        "In 1912 that committee, with Ablett and A. J. Cook among its members, published a pamphlet called The Miners’ Next "
        "Step.[[cite:f26c-dwb-ablett]] It called for a minimum wage and for the miners themselves to control the "
        "mines.[[cite:f26c-agor-ablett]]",
        "Ablett later sat on the executive of the Miners’ Federation of Great Britain, from 1921 to 1926, and from 1918 until his "
        "death in 1935 he served as miners’ agent at Merthyr Tydfil.[[cite:f26c-agor-ablett]][[cite:f26c-dwb-ablett]]",
        "## Hard Years in the Valleys",
        "Those years tested the Fed as never before. In the Cambrian Combine dispute of 1910, on the night of 7 to 8 November, crowds "
        "gathered at the Glamorgan Colliery at Llwynypia, police were brought in from outside the valley, and a miner, Samuel Rhys, "
        "died from a blow to the head.[[cite:pg5-pc-tonypandy]]",
        "In 1913, the year the coalfield reached its peak, the Senghenydd disaster took the lives of 439 men and boys.[[cite:ic-agor-time]]",
        "## A President from the Anthracite",
        "A generation later the Fed was led by men who had grown up inside it. James Griffiths, born at Betws near Ammanford in "
        "1890, began work in a local anthracite colliery at thirteen, and by 1907 he was secretary of his local branch of the "
        "Fed.[[cite:pm-jgri-dwb]]",
        "He studied at the Central Labour College from 1919 to 1921, with Aneurin Bevan, then went back to the coalface and taught "
        "classes in economics and industrial history four nights a week. In 1926 he became a miners’ agent in the anthracite "
        "district, in 1932 vice-president of the Fed, and in 1934, at the young age of forty-four, its president.[[cite:pm-jgri-dwb]]",
        "In 1936 he was elected MP for Llanelli, and in 1945, as Minister of National Insurance, he helped lay the foundations of "
        "the welfare state. In 1964 he became the first Secretary of State for Wales. From Mabon at its founding to James Griffiths "
        "at the head of the new Welsh Office, the Fed sent its people from the coalface to the heart of public life in "
        "Wales.[[cite:pm-jgri-dwb]]"],
    cy=["## Cenhedlaeth newydd",
        "Arweiniodd ffordd gymedrol Mabon y Ffed drwy ei blynyddoedd cyntaf, ond erbyn 1911 roedd dynion iau â syniadau eraill yn codi "
        "yn yr undeb.[[cite:f26c-dwb-ablett]]",
        "Un ohonynt oedd Noah Ablett. Fe’i ganed yn y Porth yn y Rhondda yn 1883 a bu’n gweithio’n löwr, ac yn 1907 enillodd "
        "ysgoloriaeth i Goleg Ruskin, Rhydychen. Wedi iddo ddod adref sefydlodd ddosbarthiadau economeg Farcsaidd i’r "
        "glowyr.[[cite:f26c-agor-ablett]]",
        "Yn Ionawr 1911 etholwyd Ablett i bwyllgor gwaith y Ffed, a daeth yn un o arweinwyr y rhai a safai yn erbyn yr hen arweinwyr "
        "fel Mabon.[[cite:f26c-dwb-ablett]] Yr un flwyddyn daeth yn bwyswr ym mhwll y Maerdy a helpu i sefydlu’r Pwyllgor Diwygio "
        "Answyddogol.[[cite:f26c-agor-ablett]]",
        "## The Miners’ Next Step",
        "Yn 1912 cyhoeddodd y pwyllgor hwnnw, ac Ablett ac A. J. Cook yn aelodau ohono, bamffled o’r enw The Miners’ Next "
        "Step.[[cite:f26c-dwb-ablett]] Galwai am isafswm cyflog ac i’r glowyr eu hunain reoli’r pyllau.[[cite:f26c-agor-ablett]]",
        "Yn ddiweddarach eisteddodd Ablett ar bwyllgor gwaith Ffederasiwn Glowyr Prydain Fawr, o 1921 hyd 1926, ac o 1918 hyd ei farw "
        "yn 1935 bu’n asiant y glowyr ym Merthyr Tudful.[[cite:f26c-agor-ablett]][[cite:f26c-dwb-ablett]]",
        "## Blynyddoedd caled yn y cymoedd",
        "Profodd y blynyddoedd hynny’r Ffed fel erioed o’r blaen. Yn anghydfod y Cambrian Combine yn 1910, ar noson 7 i 8 Tachwedd, "
        "ymgasglodd tyrfaoedd wrth Lofa’r Glamorgan yn Llwynypia, dygwyd heddlu i mewn o’r tu allan i’r cwm, a bu farw glöwr, Samuel "
        "Rhys, o ergyd i’w ben.[[cite:pg5-pc-tonypandy]]",
        "Yn 1913, y flwyddyn y cyrhaeddodd y maes glo ei anterth, collodd 439 o ddynion a bechgyn eu bywydau yn nhrychineb "
        "Senghennydd.[[cite:ic-agor-time]]",
        "## Llywydd o’r glo carreg",
        "Genhedlaeth yn ddiweddarach arweinid y Ffed gan ddynion a fagwyd y tu mewn iddo. Dechreuodd James Griffiths, a aned yn y "
        "Betws ger Rhydaman yn 1890, weithio mewn glofa glo carreg leol yn dair ar ddeg oed, ac erbyn 1907 roedd yn ysgrifennydd ei "
        "gangen leol o’r Ffed.[[cite:pm-jgri-dwb]]",
        "Astudiodd yn y Coleg Llafur Canolog o 1919 hyd 1921, gydag Aneurin Bevan, ac yna aeth yn ôl i’r ffas a dysgu dosbarthiadau "
        "economeg a hanes diwydiannol bedair noson yr wythnos. Yn 1926 daeth yn asiant y glowyr yn ardal y glo carreg, yn 1932 yn "
        "is-lywydd y Ffed, ac yn 1934, yn ddim ond pedair a deugain oed, yn llywydd arno.[[cite:pm-jgri-dwb]]",
        "Yn 1936 etholwyd ef yn AS Llanelli, ac yn 1945, fel Gweinidog Yswiriant Gwladol, helpodd i osod sylfeini’r wladwriaeth les. "
        "Yn 1964 daeth yn Ysgrifennydd Gwladol cyntaf Cymru. O Fabon wrth ei sefydlu hyd James Griffiths ar ben y Swyddfa Gymreig "
        "newydd, anfonodd y Ffed ei bobl o’r ffas i galon bywyd cyhoeddus Cymru.[[cite:pm-jgri-dwb]]"],
)

ADD["person:ynyr-gwent"] = dict(
    en=["## Iddon’s Gifts to Teilo",
        "The kingdom that Ynyr left to his son Iddon was a land of churches, and the Book of Llandaf remembers Iddon among the kings "
        "who gave lands to the church of Llandaf in the lifetime of Teilo, naming him plainly as ‘Iddon son of Ynyr Gwent’.[[cite:f26c-llandaf-iddon]]",
        "Iddon gave Teilo his house of Llangarth with all its land, and the Book tells how the gift was made. The king went round the "
        "whole estate carrying the Gospel on his back, while the clergy walked with him bearing crosses and sprinkling holy water, "
        "and so they walked its bounds.[[cite:f26c-llandaf-iddon]]",
        "He gave too Lann Mawr, that is Llan Teilo Porth Halauc, and in the time of Bishop Arwystl he gave Lann Coit, with three "
        "uncias of land and a hawk.[[cite:f26c-llandaf-iddon]]",
        "## Teilo’s Prayer by the Trothy",
        "The same Book keeps a story of war. In Iddon’s time the Saxons came into his country to plunder, and the king rode out with "
        "his army after them. On the way he came to Teilo at Llangarth and begged him and his clergy to pray for him and all his "
        "men.[[cite:f26c-llandaf-iddon]]",
        "Teilo went with him to a hill in the middle of Cressinic, near the Trothy, and there he stood and prayed. His prayer was "
        "heard, the Book says: a great victory was won, the enemy fled, and the plunder was taken back. The king came home and gave "
        "Teilo three modii of land around that hill.[[cite:f26c-llandaf-iddon]]",
        "## Gwent Below the Wood",
        "Ynyr and Iddon ruled a fair country. The forest of Gwent divided it in two, Gwent Is Coed by the sea and Gwent Uwch Coed "
        "in the hills, and the lower land, though much the smaller, was the richer. The wheat and the bees of Maes Gwenith, on the "
        "banks of the Troggy a little north of Llanfair Isgoed, were spoken of in a proverb across the whole of "
        "Wales.[[cite:f26c-lloyd1-gwent]]",
        "Here the princes of Gwent held their court, and here stood Caerwent, once the chief town of the Silures, which since the "
        "days of Tathan had been the centre of the church in Gwent. Tathan’s clas there was of the first rank, ruled by an abbot, "
        "and all the men of Gwent honoured him as the father of their land, its guardian and the avenger of its wrongs.[[cite:f26c-lloyd1-gwent]]",
        "The church of Caerwent is now dedicated to Saint Stephen, but Tathan was its first patron. In the king who gave Tathan his "
        "church and became Beuno’s monk, and in the son who carried the Gospel round his gift to Teilo, Gwent remembered a royal "
        "house that put the saints first.[[cite:f26c-lloyd1-gwent]][[cite:f26c-llandaf-iddon]]"],
    cy=["## Rhoddion Iddon i Deilo",
        "Gwlad o eglwysi oedd y deyrnas a adawodd Ynyr i’w fab Iddon, a chofia Llyfr Llandaf Iddon ymhlith y brenhinoedd a roddodd "
        "diroedd i eglwys Llandaf yn oes Teilo, gan ei enwi’n blaen yn ‘Iddon fab Ynyr Gwent’.[[cite:f26c-llandaf-iddon]]",
        "Rhoddodd Iddon i Deilo ei dŷ yn Llangarth a’i holl dir, a dywed y Llyfr sut y gwnaed y rhodd. Aeth y brenin o amgylch yr holl "
        "stad a’r Efengyl ar ei gefn, a’r clerigwyr yn cerdded gydag ef yn dwyn croesau ac yn taenellu dŵr swyn, ac felly y "
        "cerddasant ei therfynau.[[cite:f26c-llandaf-iddon]]",
        "Rhoddodd hefyd Lann Mawr, sef Llan Teilo Porth Halauc, ac yn amser yr Esgob Arwystl rhoddodd Lann Coit, â thair uncia o dir "
        "a hebog.[[cite:f26c-llandaf-iddon]]",
        "## Gweddi Teilo ger Troddi",
        "Ceidw’r un Llyfr hanes rhyfel. Yn amser Iddon daeth y Saeson i’w wlad i ysbeilio, a marchogodd y brenin allan gyda’i fyddin "
        "ar eu hôl. Ar y ffordd daeth at Deilo yn Llangarth ac erfyn arno ef a’i glerigwyr weddïo drosto a’i holl "
        "wŷr.[[cite:f26c-llandaf-iddon]]",
        "Aeth Teilo gydag ef i fryn yng nghanol Cressinic, ger Troddi, ac yno y safodd a gweddïo. Clywyd ei weddi, medd y Llyfr: "
        "enillwyd buddugoliaeth fawr, ffodd y gelyn, a chymerwyd yr ysbail yn ôl. Daeth y brenin adref a rhoi i Deilo dri modius o "
        "dir o amgylch y bryn hwnnw.[[cite:f26c-llandaf-iddon]]",
        "## Gwent Is Coed",
        "Gwlad deg a lywodraethai Ynyr ac Iddon. Rhannai fforest Gwent hi’n ddwy, Gwent Is Coed ger y môr a Gwent Uwch Coed yn y "
        "bryniau, a’r tir isaf, er ei fod yn llawer llai, oedd y cyfoethocaf. Soniai dihareb drwy Gymru gyfan am wenith a gwenyn Maes "
        "Gwenith, ar lannau’r Troggy ychydig i’r gogledd o Lanfair Isgoed.[[cite:f26c-lloyd1-gwent]]",
        "Yma y cynhaliai tywysogion Gwent eu llys, ac yma safai Caerwent, prif dref y Silwriaid gynt, a fu er dyddiau Tathan yn "
        "ganolfan yr eglwys yng Ngwent. Roedd clas Tathan yno o’r radd flaenaf, dan abad, ac anrhydeddai holl wŷr Gwent ef yn dad eu "
        "gwlad, ei gwarchodwr a dialydd ei cham.[[cite:f26c-lloyd1-gwent]]",
        "Cysegrwyd eglwys Caerwent bellach i Sant Steffan, ond Tathan oedd ei nawddsant cyntaf. Yn y brenin a roddodd ei eglwys i "
        "Dathan a dod yn fynach i Feuno, ac yn y mab a gariodd yr Efengyl o amgylch ei rodd i Deilo, cofiai Gwent dŷ brenhinol a "
        "roddai’r saint yn gyntaf.[[cite:f26c-lloyd1-gwent]][[cite:f26c-llandaf-iddon]]"],
)

ADD["place:llanmelin"] = dict(
    en=["## The Town Below the Hill",
        "The people of Llanmelin came down from their hill to a town that kept their name. J. E. Lloyd thought that Venta Silurum, "
        "from its very name, had been a meeting place of the Silures before Rome came.[[cite:f26c-lloyd1-caerwent]]",
        "He set it against the hill country to the west, where Roman town life was all but unknown: it was only necessary, he wrote, "
        "to travel a few miles eastward to enter a different atmosphere.[[cite:f26c-lloyd1-caerwent]]",
        "Only two Roman towns are known in all Wales, Carmarthen, which the Romans called Moridunum, and Caerwent. At the heart of "
        "Caerwent stood the forum-basilica, the market square and town hall of the Silures.[[cite:rr-mw-twotowns]]",
        "Its ruins have shown no sign of a Roman garrison. Lloyd read them as the remains of a peaceful place to live, where comfort "
        "and even luxury were known.[[cite:f26c-lloyd1-caerwent]]",
        "## The Great Walls",
        "Yet Caerwent was girt with massive walls. A fortress of 40 acres within 10 miles of the legion at Caerleon can hardly have "
        "been needed for war, and Lloyd believed the walls were raised late in the Roman age, when the old army could no longer "
        "guard the province and every town had to make itself a refuge.[[cite:f26c-lloyd1-caerwent]]",
        "From Caerwent it was no long journey to Bath and to Gloucester, and the town at the foot of Llanmelin’s hill looked out on "
        "the wider Roman world across the water.[[cite:f26c-lloyd1-caerwent]]",
        "## Graves by the East Gate",
        "When the Roman age ended, the town lived on. Some 150 Christian graves have been found by the East Gate and near the church, "
        "laid east to west and some of them lined with stone, and they date from the 300s to the 800s.[[cite:dv-caerwent-graves]]",
        "By then Caerwent had become the centre of the church in Gwent. Saint Tathan founded a clas there of the first rank, ruled by "
        "an abbot, and all the men of Gwent honoured him as the father of their land, its guardian and the avenger of its "
        "wrongs.[[cite:f26c-lloyd1-gwent]]",
        "Long after Rome, the Book of Llandaf still knew Caerwent as a city. It names the priests of Tathan, who were the clergy of "
        "Caerwent, an abbot of the city of Gwent, and a reader of the city of Gwent, teaching in the old Roman town.[[cite:f26c-lloyd1-gwent]]",
        "Here too the princes of Gwent held court, in the rich lowland of Gwent Is Coed, whose wheat and bees were praised in a proverb "
        "across Wales. From the banks on Llanmelin’s hill to the walls of Venta and the graves by its East Gate, the story of this "
        "corner of the land of the Silures runs on unbroken for a thousand years.[[cite:f26c-lloyd1-gwent]][[cite:dv-caerwent-graves]]"],
    cy=["## Y dref islaw’r bryn",
        "Daeth pobl Llanmelin i lawr o’u bryn i dref a gadwai eu henw. Tybiai J. E. Lloyd fod Venta Silurum, o’i henw ei hun, wedi bod "
        "yn fan cyfarfod i’r Silwriaid cyn i Rufain ddod.[[cite:f26c-lloyd1-caerwent]]",
        "Gosododd hi yn erbyn yr ucheldir i’r gorllewin, lle’r oedd bywyd tref Rhufeinig bron yn anhysbys: dim ond teithio ychydig "
        "filltiroedd tua’r dwyrain, meddai, oedd ei angen i ddod i awyrgylch wahanol.[[cite:f26c-lloyd1-caerwent]]",
        "Dwy dref Rufeinig yn unig sy’n hysbys yng Nghymru gyfan, Caerfyrddin, a alwai’r Rhufeiniaid yn Moridunum, a Chaerwent. Yng "
        "nghanol Caerwent safai’r fforwm-basilica, sgwâr marchnad a neuadd dref y Silwriaid.[[cite:rr-mw-twotowns]]",
        "Ni ddangosodd ei hadfeilion ddim ôl o garsiwn Rhufeinig. Darllenai Lloyd hwy fel olion lle heddychlon i fyw ynddo, lle’r "
        "adwaenid cysur a hyd yn oed foethusrwydd.[[cite:f26c-lloyd1-caerwent]]",
        "## Y muriau mawr",
        "Eto roedd muriau anferth o amgylch Caerwent. Prin y bu angen caer 40 erw o fewn 10 milltir i’r lleng yng Nghaerllion at "
        "ryfel, a chredai Lloyd i’r muriau gael eu codi’n hwyr yn yr oes Rufeinig, pan na allai’r hen fyddin warchod y dalaith mwyach "
        "a bu raid i bob tref droi’n noddfa.[[cite:f26c-lloyd1-caerwent]]",
        "Nid oedd yn daith hir o Gaerwent i Gaerfaddon nac i Gaerloyw, ac edrychai’r dref wrth droed bryn Llanmelin allan ar y byd "
        "Rhufeinig ehangach dros y dŵr.[[cite:f26c-lloyd1-caerwent]]",
        "## Beddau wrth y Porth Dwyreiniol",
        "Pan ddaeth yr oes Rufeinig i ben, parhaodd y dref. Cafwyd tua 150 o feddau Cristnogol wrth y Porth Dwyreiniol a ger yr eglwys, "
        "wedi eu gosod o’r dwyrain i’r gorllewin a rhai wedi eu leinio â cherrig, ac maent yn dyddio o’r 300au hyd yr "
        "800au.[[cite:dv-caerwent-graves]]",
        "Erbyn hynny roedd Caerwent wedi dod yn ganolfan yr eglwys yng Ngwent. Sefydlodd Sant Tathan glas yno o’r radd flaenaf, dan "
        "abad, ac anrhydeddai holl wŷr Gwent ef yn dad eu gwlad, ei gwarchodwr a dialydd ei cham.[[cite:f26c-lloyd1-gwent]]",
        "Ymhell wedi Rhufain, adwaenai Llyfr Llandaf Gaerwent yn ddinas o hyd. Enwa offeiriaid Tathan, sef clerigwyr Caerwent, abad "
        "dinas Gwent, a darllenydd dinas Gwent, yn dysgu yn yr hen dref Rufeinig.[[cite:f26c-lloyd1-gwent]]",
        "Yma hefyd y cynhaliai tywysogion Gwent eu llys, yn iseldir cyfoethog Gwent Is Coed, y canmolid ei wenith a’i wenyn mewn "
        "dihareb drwy Gymru. O’r cloddiau ar fryn Llanmelin hyd furiau Venta a’r beddau wrth ei Phorth Dwyreiniol, mae hanes y gornel "
        "hon o wlad y Silwriaid yn rhedeg yn ddi-dor am fil o flynyddoedd.[[cite:f26c-lloyd1-gwent]][[cite:dv-caerwent-graves]]"],
)

ADD["person:ieuan-ap-sulien"] = dict(
    en=["## The Book at Cambridge",
        "The stone crosses have stood at Llanbadarn for a thousand years, and Ieuan’s own book has lasted almost as long. His copy of "
        "Saint Augustine’s On the Trinity, with his Latin poem on its fly-leaves, is now manuscript 199 at Corpus Christi College, "
        "Cambridge.[[cite:f26c-lloyd2-sulien]]",
        "He wrote the poem between 1085 and 1091, while he was copying the book at his father’s request. J. E. Lloyd valued the "
        "manuscript twice over: it shows the range of what was studied in Sulien’s school, and it is a fine example of the old Welsh "
        "hand just before Norman ways of writing changed it.[[cite:f26c-lloyd2-sulien]]",
        "In that same copy of Augustine, Ieuan wrote out all his verses, in Latin and in Cymraeg, in his own hand.[[cite:k3-gameson]]",
        "## The Wisest of the Wise",
        "Ieuan died on 30 March 1137. Brut y Tywysogion, the chronicle of the princes, gave him its own praise: Ieuan, high priest of "
        "Llanbadarn, was ‘the man who was the wisest of the wise, after leading his life religiously’.[[cite:f26c-brut-llanbadarn]]",
        "He died in troubled years for Ceredigion. In that same year, the Brut records, the sons of Gruffudd ap Cynan came into "
        "Ceredigion for the third time and burned the castles of Ystrad Meurig, Llanstephan, Humfrey’s castle and "
        "Carmarthen.[[cite:f26c-brut-llanbadarn]]",
        "The chronicle does not name his father, but Lloyd had no doubt that this archpriest of Llanbadarn was the son of "
        "Sulien.[[cite:f26c-lloyd2-sulien]]",
        "## The Learned House of Sulien",
        "Ieuan’s brothers and their sons carried the learning of Llanbadarn far into the twelfth century. Rhygyfarch, the eldest, died "
        "in 1099 at the age of forty-two.[[cite:f26c-lloyd2-sulien]]",
        "Daniel became archdeacon of Powys, and when he died the Brut remembered him as the arbitrator between Gwynedd and Powys, a man "
        "in whom no one could find blame, for he was peaceful and loved by all.[[cite:f26c-brut-llanbadarn]]",
        "Rhygyfarch’s son Sulien, named after his grandfather, was left an orphan young and raised by the clergy of Llanbadarn. He "
        "died in 1147, and the Brut called him the adopted son of the church of Padarn, a teacher, a speaker for his nation and the "
        "peacemaker of many peoples.[[cite:f26c-brut-llanbadarn]][[cite:f26c-lloyd2-sulien]]",
        "In 1163 there died Cydifor son of Daniel, archdeacon of Ceredigion, and Henry son of Arthen, whom the Brut called the supreme "
        "teacher of all the scholars.[[cite:f26c-brut-llanbadarn]]",
        "Lloyd counted Henry the third generation of the house that Sulien founded. For close on a hundred years that one family taught "
        "at Llanbadarn, wrote its books and made peace between the princes, and Ieuan, painter, poet and archpriest, stood at the heart "
        "of it.[[cite:f26c-lloyd2-sulien]]",
        "Ieuan’s two books met again in 2026. That November the psalter he painted came from Dublin and his own De Trinitate from Cambridge to the National Library of Wales in Aberystwyth, within sight of the church where he made them, for the exhibition ‘Normans: The Welsh Perspective’, which runs until 20 March 2027.[[cite:te2711t-tcd]]"],
    cy=["## Y llyfr yng Nghaergrawnt",
        "Mae’r croesau carreg wedi sefyll yn Llanbadarn ers mil o flynyddoedd, a pharhaodd llyfr Ieuan ei hun bron cyhyd. Mae ei gopi o "
        "Ar y Drindod gan Sant Awstin, a’i gerdd Ladin ar ei ddail rhydd, bellach yn llawysgrif 199 yng Ngholeg Corpus Christi, "
        "Caergrawnt.[[cite:f26c-lloyd2-sulien]]",
        "Ysgrifennodd y gerdd rhwng 1085 a 1091, pan oedd yn copïo’r llyfr ar gais ei dad. Gwerthfawrogai J. E. Lloyd y llawysgrif "
        "ddwywaith drosodd: dengys ehangder yr hyn a astudid yn ysgol Sulien, ac mae’n enghraifft wych o’r hen law Gymreig ychydig cyn "
        "i ddulliau ysgrifennu’r Normaniaid ei newid.[[cite:f26c-lloyd2-sulien]]",
        "Yn yr un copi o Awstin ysgrifennodd Ieuan ei holl benillion, yn Lladin ac yn Gymraeg, yn ei law ei hun.[[cite:k3-gameson]]",
        "## Doethaf o’r doethion",
        "Bu farw Ieuan ar 30 Mawrth 1137. Rhoddodd Brut y Tywysogion, cronicl y tywysogion, ei glod ei hun iddo: Ieuan, archoffeiriad "
        "Llanbadarn, oedd y gŵr doethaf o’r doethion, wedi byw ei fywyd yn grefyddol.[[cite:f26c-brut-llanbadarn]]",
        "Bu farw mewn blynyddoedd cythryblus i Geredigion. Yr un flwyddyn, medd y Brut, daeth meibion Gruffudd ap Cynan i Geredigion "
        "am y drydedd waith a llosgi cestyll Ystrad Meurig, Llansteffan, castell Hwmffre a Chaerfyrddin.[[cite:f26c-brut-llanbadarn]]",
        "Nid yw’r cronicl yn enwi ei dad, ond nid oedd gan Lloyd amheuaeth nad mab Sulien oedd yr archoffeiriad hwn o "
        "Lanbadarn.[[cite:f26c-lloyd2-sulien]]",
        "## Tŷ dysgedig Sulien",
        "Cariodd brodyr Ieuan a’u meibion ddysg Llanbadarn ymhell i’r ddeuddegfed ganrif. Bu farw Rhygyfarch, yr hynaf, yn 1099 yn "
        "ddeugain a dwy oed.[[cite:f26c-lloyd2-sulien]]",
        "Daeth Daniel yn archddiacon Powys, a phan fu farw cofiodd y Brut amdano fel y canolwr rhwng Gwynedd a Phowys, gŵr na allai neb "
        "gael bai arno, oherwydd heddychlon ydoedd a hoff gan bawb.[[cite:f26c-brut-llanbadarn]]",
        "Gadawyd Sulien fab Rhygyfarch, a enwyd ar ôl ei daid, yn amddifad yn ifanc a’i fagu gan glerigwyr Llanbadarn. Bu farw yn 1147, "
        "a galwodd y Brut ef yn fab maeth eglwys Badarn, yn athro, yn llefarydd dros ei genedl ac yn dangnefeddwr llawer "
        "cenedl.[[cite:f26c-brut-llanbadarn]][[cite:f26c-lloyd2-sulien]]",
        "Yn 1163 bu farw Cedifor fab Daniel, archddiacon Ceredigion, a Henri fab Arthen, a alwai’r Brut yn brif athro’r holl "
        "ysgolheigion.[[cite:f26c-brut-llanbadarn]]",
        "Cyfrifai Lloyd Henri’n drydedd genhedlaeth y tŷ a sefydlodd Sulien. Am agos i ganrif bu’r un teulu hwnnw’n dysgu yn Llanbadarn, "
        "yn ysgrifennu ei llyfrau ac yn gwneud heddwch rhwng y tywysogion, a safai Ieuan, arlunydd, bardd ac archoffeiriad, yn ei "
        "galon.[[cite:f26c-lloyd2-sulien]]",
        "Cyfarfu dau lyfr Ieuan eto yn 2026. Y Tachwedd hwnnw daeth y sallwyr a baentiodd o Ddulyn a’i De Trinitate ei hun o Gaergrawnt i Lyfrgell Genedlaethol Cymru yn Aberystwyth, o fewn golwg i’r eglwys lle y’u gwnaeth, ar gyfer yr arddangosfa ‘Normaniaid: Safbwynt y Cymry’, sydd ar agor hyd 20 Mawrth 2027.[[cite:te2711t-tcd]]"],
)

ADD["place:stnons"] = dict(
    en=["## The House of Cynyr",
        "The saint who rests at Dirinon came of a family rooted in the land around her chapel. Her father, Cynyr of Caer Gawch, is "
        "said to have ruled the district later called Pebidiog, or Dewisland, the corner of Pembrokeshire where Capel Non "
        "stands.[[cite:f26c-lbs-non]]",
        "Her mother was Anna, daughter of Gwrthefyr Fendigaid, and Non herself was sometimes called Non Fendigaid, Non the Blessed. "
        "Cynyr was father also of Gwen and Banhadlen, and of Gwestlan, bishop of Old Menevia, so that the family of Dewi’s mother was "
        "itself a family of saints.[[cite:f26c-lbs-non]]",
        "## The Saying of Non",
        "Welsh memory kept her words as well as her story. Among the Sayings of the Wise is a verse which, in the English of Baring-Gould "
        "and Fisher, runs: ‘Hast thou heard the saying uttered by Non? The mother of Dewi Sant was she — There is no madness like "
        "contention.’ The saying itself, in Cymraeg, is ‘Nid ynfyd ond ymryson’.[[cite:f26c-lbs-non]]",
        "The poets loved her too. Dafydd ap Gwilym in the fourteenth century and other medieval bards often spoke of her beauty, and "
        "Lewys Glyn Cothi wrote of the wonders done through her after her death.[[cite:f26c-lbs-non]]",
        "## Fenton at the Well",
        "Her holy well above the bay kept its fame long after the Middle Ages. Fenton, in his book on Pembrokeshire of 1811, remembered "
        "it from his own childhood: ‘The fame this consecrated spring had obtained is incredible … In my infancy … I was often dipped "
        "in it, and offerings, however trifling, even of a farthing or a pin, were made after each ablution, and the bottom of the "
        "well shone with votive brass.’[[cite:f26c-lbs-non]]",
        "The spring was said to ebb and flow and to be wonderfully good for the eyes, and in 1717 Browne Willis wrote that simple people "
        "still went there to offer pins and pebbles.[[cite:f26c-lbs-non]]",
        "## The Play at Dirinon",
        "In Brittany, where she rests, Non was honoured with a play of her own. Buhez Santez Nonn, the Life of Saint Non, written in "
        "Breton, was acted for many years on her feast at Dirinon. A manuscript of it of about 1400 was found there; it was published "
        "in Paris in 1837 by the Abbé Sionnet and edited again, with a French translation, by E. Ernault in 1887.[[cite:f26c-lbs-non]]",
        "The play has three parts: the life of Non, the miracles at her tomb, and the life and death of Dewi Sant. So the story that "
        "Rhygyfarch told of the storm on the cliff above this little bay crossed the sea, and was played out year after year beside "
        "the mother’s tomb in Brittany.[[cite:f26c-lbs-non]]"],
    cy=["## Tŷ Cynyr",
        "Deuai’r santes sy’n gorwedd yn Dirinon o deulu â’i wreiddiau yn y tir o amgylch ei chapel. Dywedir i’w thad, Cynyr o Gaer "
        "Gawch, lywodraethu’r ardal a elwid wedyn yn Bebidiog, neu Ddewisland, y gornel o Sir Benfro lle saif Capel "
        "Non.[[cite:f26c-lbs-non]]",
        "Ei mam oedd Anna, merch Gwrthefyr Fendigaid, a gelwid Non ei hun weithiau’n Non Fendigaid. Roedd Cynyr hefyd yn dad i Wen a "
        "Banhadlen, ac i Westlan, esgob Hen Fynyw, fel bod teulu mam Dewi ei hun yn deulu o saint.[[cite:f26c-lbs-non]]",
        "## Dywediad Non",
        "Cadwodd y cof Cymreig ei geiriau yn ogystal â’i hanes. Ymhlith Geiriau’r Doethion mae pennill sy’n rhedeg, yn Saesneg "
        "Baring-Gould a Fisher: ‘Hast thou heard the saying uttered by Non? The mother of Dewi Sant was she — There is no madness like "
        "contention.’ Y dywediad ei hun, yn Gymraeg, yw ‘Nid ynfyd ond ymryson’.[[cite:f26c-lbs-non]]",
        "Carai’r beirdd hi hefyd. Soniai Dafydd ap Gwilym yn y bedwaredd ganrif ar ddeg a beirdd eraill yr Oesoedd Canol yn aml am ei "
        "phrydferthwch, ac ysgrifennodd Lewys Glyn Cothi am y rhyfeddodau a wnaed drwyddi wedi ei marw.[[cite:f26c-lbs-non]]",
        "## Fenton wrth y ffynnon",
        "Cadwodd ei ffynnon sanctaidd uwchben y bae ei bri ymhell wedi’r Oesoedd Canol. Cofiai Fenton, yn ei lyfr ar Sir Benfro yn "
        "1811, amdani o’i blentyndod ei hun: ‘The fame this consecrated spring had obtained is incredible … In my infancy … I was "
        "often dipped in it, and offerings, however trifling, even of a farthing or a pin, were made after each ablution, and the "
        "bottom of the well shone with votive brass.’[[cite:f26c-lbs-non]]",
        "Dywedid bod y ffynnon yn trai a llanw ac yn rhyfeddol o dda at y llygaid, ac yn 1717 ysgrifennodd Browne Willis fod pobl syml "
        "yn dal i fynd yno i offrymu pinnau a cherrig mân.[[cite:f26c-lbs-non]]",
        "## Y ddrama yn Dirinon",
        "Yn Llydaw, lle mae’n gorwedd, anrhydeddwyd Non â drama ei hun. Chwaraeid Buhez Santez Nonn, Buchedd Santes Non, a ysgrifennwyd "
        "yn Llydaweg, am flynyddoedd lawer ar ei gŵyl yn Dirinon. Cafwyd yno lawysgrif ohoni o tua 1400; fe’i cyhoeddwyd ym Mharis yn "
        "1837 gan yr Abbé Sionnet a’i golygu eto, gyda chyfieithiad Ffrangeg, gan E. Ernault yn 1887.[[cite:f26c-lbs-non]]",
        "Mae tair rhan i’r ddrama: buchedd Non, y gwyrthiau wrth ei bedd, a bywyd a marwolaeth Dewi Sant. Felly croesodd yr hanes a "
        "adroddodd Rhygyfarch am y storm ar y clogwyn uwchben y bae bach hwn y môr, a’i chwarae flwyddyn ar ôl blwyddyn wrth fedd y "
        "fam yn Llydaw.[[cite:f26c-lbs-non]]"],
)

ADD["event:Copper bolts for the navy"] = dict(
    en=["## The Mills of Greenfield",
        "The bolts that held Nelson’s ships together were made in a narrow Flintshire valley. The water running down from the hills at "
        "Holywell to the Dee drove about twenty factories at one time, copper and cotton the chief of them, and by 1753 Thomas Patten "
        "of the Warrington Company already had copper and brass mills there.[[cite:cx-greenfield-cadw]]",
        "Thomas Williams built on what he found. At Greenfield a hammer mill was built in 1783, the year of the patent, a rolling mill "
        "in 1787, and in 1788 a mill for copper rollers to print cloth, the Meadow Mill. Forty-six men melted the ingots, cast plates, "
        "cut strips and rolled them into sheets.[[cite:cx-greenfield-mills]]",
        "The noise of the hammers gave the Battery Works its name. Its main products were copper sheets, and the copper bolts that "
        "fixed them, for covering the bottoms of wooden ships against weed and the boring molluscs.[[cite:cx-greenfield-cadw]][[cite:cx-battery]]",
        "## From Anglesey to Swansea",
        "The copper itself came a long way. Anglesey ore went by sea to the smelting works that Williams set up at Ravenhead in "
        "Lancashire and at Middle Bank and Upper Bank in Swansea, and then, as ingots, to Greenfield to be made into goods.[[cite:cu-graces]][[cite:cx-greenfield-mills]]",
        "In 1785 he became the active partner in the Mona mine as well, and the Cornish Metal Company agreed not to compete with him. "
        "From 1787 to 1792 Williams had virtual control of the whole copper industry of Britain.[[cite:cu-graces]][[cite:cx-greenfield-mills]]",
        "## Pennies and Tokens",
        "Beside the rolling mill the same copper was struck into money. Copper discs for coins and tokens were made at Greenfield, among "
        "them the first Druid coinage of the Parys Mine Company and the penny tokens of John Wilkinson, and the Meadow Mill, which had its "
        "own stamping machinery for the Druid tokens, made many copper coins for Holland as well.[[cite:cu-leeds]][[cite:cx-greenfield-cadw]]",
        "## Twm Chwarae Teg",
        "To the people of Anglesey the man behind it all was Twm Chwarae Teg, Tom Fairplay. Born in 1737, the son of Owen Williams of "
        "Cefn Coch in Llansadwrn, he won the ear of the Admiralty in the wars with France and was called before committees of the "
        "Commons as an expert. By 1800 half the resources of the industry were in his hands.[[cite:pv-twll-dwb]]",
        "He was elected MP for Great Marlow in 1790 and held the seat until he died on 30 November 1802. His son Owen carried on the "
        "business with Pascoe Grenfell, until the channels of the Dee silted up and Swansea grew in importance. The bolts of 1783 had "
        "made a Welsh lawyer the Copper King of Britain.[[cite:pv-twll-dwb]][[cite:cx-greenfield-mills]]"],
    cy=["## Melinau Maes-glas",
        "Mewn cwm cul yn Sir y Fflint y gwnaed y bolltau a ddaliai longau Nelson ynghyd. Gyrrai’r dŵr a redai o’r bryniau yn Nhreffynnon "
        "i lawr i’r Ddyfrdwy tua ugain o ffatrïoedd ar y tro, copr a chotwm yn bennaf, ac erbyn 1753 roedd gan Thomas Patten o Gwmni "
        "Warrington felinau copr a phres yno eisoes.[[cite:cx-greenfield-cadw]]",
        "Adeiladodd Thomas Williams ar yr hyn a gafodd. Ym Maes-glas codwyd melin forthwylio yn 1783, blwyddyn y patent, melin rolio yn "
        "1787, ac yn 1788 felin i wneud rholeri copr i argraffu brethyn, y Meadow Mill. Toddai chwe dyn a deugain yr ingotau, castio "
        "platiau, torri stribedi a’u rholio’n llenni.[[cite:cx-greenfield-mills]]",
        "Sŵn y morthwylion a roddodd ei enw i’r Battery Works. Ei brif gynnyrch oedd llenni copr, a’r bolltau copr a’u daliai, i "
        "orchuddio gwaelodion llongau pren rhag chwyn a’r molysgiaid tyllu.[[cite:cx-greenfield-cadw]][[cite:cx-battery]]",
        "## O Fôn i Abertawe",
        "Daethai’r copr ei hun ymhell. Âi mwyn Môn ar y môr i’r gweithfeydd toddi a sefydlodd Williams yn Ravenhead yn Swydd Gaerhirfryn "
        "ac yn Middle Bank ac Upper Bank yn Abertawe, ac yna, yn ingotau, i Faes-glas i’w wneud yn nwyddau.[[cite:cu-graces]][[cite:cx-greenfield-mills]]",
        "Yn 1785 daeth yn bartner gweithredol ym mwynfa Mona hefyd, a chytunodd y Cornish Metal Company i beidio â chystadlu ag ef. O "
        "1787 hyd 1792 roedd gan Williams reolaeth bron yn llwyr ar holl ddiwydiant copr Prydain.[[cite:cu-graces]][[cite:cx-greenfield-mills]]",
        "## Ceiniogau a thocynnau",
        "Wrth ymyl y felin rolio trawyd yr un copr yn arian. Gwnaed disgiau copr ar gyfer darnau arian a thocynnau ym Maes-glas, yn eu "
        "plith darnau Derwydd cyntaf Cwmni Mwynglawdd Parys a thocynnau ceiniog John Wilkinson, a gwnaeth y Meadow Mill, a chanddi "
        "ei pheiriannau bathu ei hun ar gyfer tocynnau’r Derwydd, lawer o ddarnau arian copr i’r Iseldiroedd hefyd.[[cite:cu-leeds]][[cite:cx-greenfield-cadw]]",
        "## Twm Chwarae Teg",
        "I bobl Môn, Twm Chwarae Teg oedd y gŵr y tu ôl i’r cyfan. Fe’i ganed yn 1737, yn fab i Owen Williams o Gefn Coch yn Llansadwrn, "
        "ac enillodd glust y Morlys yn y rhyfeloedd â Ffrainc a’i alw gerbron pwyllgorau Tŷ’r Cyffredin fel arbenigwr. Erbyn 1800 roedd "
        "hanner adnoddau’r diwydiant yn ei ddwylo.[[cite:pv-twll-dwb]]",
        "Etholwyd ef yn AS Great Marlow yn 1790 a daliodd y sedd hyd ei farw ar 30 Tachwedd 1802. Cariodd ei fab Owen y busnes ymlaen gyda "
        "Pascoe Grenfell, nes i sianeli’r Ddyfrdwy lenwi â llaid ac i Abertawe dyfu’n bwysicach. Roedd bolltau 1783 wedi gwneud cyfreithiwr "
        "o Gymro yn Frenin Copr Prydain.[[cite:pv-twll-dwb]][[cite:cx-greenfield-mills]]"],
)

ADD["battle:heavenfield"] = dict(
    en=["## A New Cadwallon",
        "That memory ran deep. The historian J. E. Lloyd placed Cadwallon in the forefront of those who have earned the grateful "
        "remembrance of the Cymry by their bold championship of the national cause.[[cite:f26c-lloyd1-cadwallon]]",
        "His long struggle with Edwin, Lloyd wrote, so impressed itself on his countrymen that Edwin became the very type of the "
        "English enemy, and every bold defender of the freedom of Wales was hailed as a new Cadwallon. In the twelfth century a poet of "
        "the princes could still boast, in Lloyd’s English, ‘Gwalchmai am I called, a foe to Edwin and every "
        "Englishman.’[[cite:f26c-lloyd1-cadwallon]]",
        "It was, Lloyd judged, the last great struggle between Briton and Englishman for the mastery of the island, and for a brief "
        "space the fall of Edwin had raised the hope that Britain might yet be won back.[[cite:f26c-lloyd1-cadwallon]]",
        "## The Stone of Cadfan",
        "Cadwallon’s own grave is not known, but his father’s stone survives. Cadfan’s tombstone, long used as the lintel of the south "
        "door, now stands inside the church of Llangadwaladr in Môn. Its Latin reads ‘Catamanus rex sapientisimus opinatisimus omnium "
        "regum’, Cadfan the king, wisest and most renowned of all kings.[[cite:f26c-lloyd1-cadwallon]]",
        "Lloyd read it as a claim to the first place among the rulers of the Cymry. The form of the name and the shape of the letters "
        "point to the seventh century, and the church is said by tradition to have been founded by Cadfan’s grandson Cadwaladr, the "
        "son of Cadwallon.[[cite:f26c-lloyd1-cadwallon]]",
        "## After Cantscaul",
        "Lloyd set the last fight on the banks of a stream now called Rowley Water, some ten miles south of the Wall, where Oswald’s men "
        "came on the camp of the Cymry at daybreak.[[cite:f26c-lloyd1-cadwallon]]",
        "After the battle Gwynedd was ruled for a time by Cadafael son of Cynfedw, a king not of the line of Maelgwn. Cadwallon’s son "
        "Cadwaladr was probably still a child when his father fell, and he seems to have waited a long time for his "
        "crown.[[cite:f26c-lloyd1-cadafael]]",
        "The war in the north was not over. In 655, Lloyd believed, most of the leaders of the Cymry marched with Penda on Bernicia, and "
        "they shut King Oswy up in the fortress of Iudeu, near the Firth of Forth. He was forced to give up the royal treasures and the "
        "spoils of many victories over the Britons.[[cite:f26c-lloyd1-cadafael]]",
        "The joy of the Cymry at winning back their old possessions made the ‘Restoration of Iudeu’ long remembered. Long after "
        "Cantscaul, the cause that Cadwallon had led was still alive in the hearts of his people.[[cite:f26c-lloyd1-cadafael]]"],
    cy=["## Cadwallon newydd",
        "Rhedai’r cof hwnnw’n ddwfn. Gosododd yr hanesydd J. E. Lloyd Gadwallon ar flaen y rhai a enillodd ddiolchgarwch y Cymry drwy "
        "amddiffyn achos y genedl yn eofn.[[cite:f26c-lloyd1-cadwallon]]",
        "Gwnaeth ei ymdrech hir ag Edwin, ysgrifennodd Lloyd, y fath argraff ar ei gydwladwyr nes i Edwin ddod yn ddelw o’r gelyn "
        "Seisnig, ac y cyfarchwyd pob amddiffynnwr glew i ryddid Cymru yn Gadwallon newydd. Yn y ddeuddegfed ganrif gallai un o "
        "feirdd y tywysogion ymffrostio o hyd: ‘Gwalchmai y’m gelwir, gal Edwin ac Eingl.’[[cite:f26c-lloyd1-cadwallon]]",
        "Hon, barnai Lloyd, oedd yr ymdrech fawr olaf rhwng Brython a Sais am feistrolaeth yr ynys, ac am ennyd roedd cwymp Edwin wedi "
        "codi’r gobaith y gellid ennill Prydain yn ôl eto.[[cite:f26c-lloyd1-cadwallon]]",
        "## Carreg Cadfan",
        "Nid yw bedd Cadwallon ei hun yn hysbys, ond goroesodd carreg ei dad. Mae carreg fedd Cadfan, a fu’n hir yn gapan drws y de, "
        "bellach y tu mewn i eglwys Llangadwaladr ym Môn. Darllen ei Lladin ‘Catamanus rex sapientisimus opinatisimus omnium regum’, "
        "Cadfan frenin, doethaf ac enwocaf o’r holl frenhinoedd.[[cite:f26c-lloyd1-cadwallon]]",
        "Darllenai Lloyd hi’n hawl i’r lle cyntaf ymhlith llywodraethwyr y Cymry. Mae ffurf yr enw a siâp y llythrennau’n pwyntio at y "
        "seithfed ganrif, a dywed traddodiad mai Cadwaladr, ŵyr Cadfan a mab Cadwallon, a sefydlodd yr eglwys.[[cite:f26c-lloyd1-cadwallon]]",
        "## Wedi Cantscaul",
        "Gosododd Lloyd yr ymladd olaf ar lannau nant a elwir heddiw Rowley Water, ryw ddeng milltir i’r de o’r Mur, lle daeth gwŷr "
        "Oswallt ar wersyll y Cymry ar doriad dydd.[[cite:f26c-lloyd1-cadwallon]]",
        "Wedi’r frwydr llywodraethwyd Gwynedd am gyfnod gan Gadafael fab Cynfedw, brenin nad oedd o linach Maelgwn. Roedd Cadwaladr, mab "
        "Cadwallon, yn blentyn o hyd yn ôl pob tebyg pan syrthiodd ei dad, ac ymddengys iddo aros yn hir am ei goron.[[cite:f26c-lloyd1-cadafael]]",
        "Nid oedd y rhyfel yn y gogledd ar ben. Yn 655, credai Lloyd, gorymdeithiodd y rhan fwyaf o arweinwyr y Cymry gyda Phenda ar "
        "Fernicia, a chau’r Brenin Oswy yng nghaer Iudeu, ger Moryd Forth. Gorfodwyd ef i ildio trysorau’r brenin ac ysbail llawer "
        "buddugoliaeth ar y Brythoniaid.[[cite:f26c-lloyd1-cadafael]]",
        "Gwnaeth llawenydd y Cymry o adennill eu hen eiddo ‘Atbret Iudeu’ yn gofiadwy am hir. Ymhell wedi Cantscaul, roedd yr achos "
        "a arweiniodd Cadwallon yn fyw o hyd yng nghalonnau ei bobl.[[cite:f26c-lloyd1-cadafael]]"],
)

ADD["saints:ystrad-tywi"] = dict(
    en=["## The Great Cantref",
        "Teilo’s fair and the Lord Rhys’s abbey both stood in a land that the saints had marked out long before. North of the Tywi lay "
        "the Cantref Mawr, the Great Cantref, so thick with forest that Gerald of Wales called it the safest refuge of the men of the "
        "south.[[cite:f26c-lloyd1-ystrad]]",
        "It held seven commotes, and the names of two of them belong to the saints. Catheiniog was the land of Saint Cathen son of "
        "Cawrdaf, with the church of Llangathen within it, and Maenor Deilo, the manor of Saint Teilo, ran along the rich banks of the "
        "Tywi from Dinefwr to Llanwrda.[[cite:f26c-lloyd1-ystrad]]",
        "The others were Mabelfyw and Mabudryd along the Teifi, Widigada between the Gwili and the Cothi, Mallaen to the "
        "north, and Caeo in the upper valley of the Cothi, the very heart of the cantref, where the forest gave its people shelter, and in Maenor Deilo stood Dinefwr, the "
        "principal seat of the kings of Deheubarth.[[cite:f26c-lloyd1-ystrad]]",
        "## Teilo’s Clas",
        "Close to the royal seat stood Llandeilo Fawr, a principal clas of Teilo. It was one of the three churches that claimed his "
        "body, with Llandaf and Penally.[[cite:f26c-lloyd1-ystrad]]",
        "In the twelfth century the bishops of Llandaf claimed it as a church of Teilo, but St Davids had a firm hold on it, and the name "
        "Tir Esgob, the Bishop’s Land, still keeps the memory of the bishop’s manor at Llandeilo. St Davids held Abergwili too, which "
        "after the Reformation became the bishop’s chief home.[[cite:f26c-lloyd1-ystrad]]",
        "## The Little Cantref",
        "South of the river lay the Cantref Bychan, the Little Cantref, little only beside its neighbour, for it lined the southern bank "
        "of the Tywi for thirty miles, from Ystrad Ffin, the Border Strath, to a point not far above Carmarthen. It was cut into three commotes, Hirfryn, "
        "Perfedd and Is Cennen.[[cite:f26c-lloyd1-ystrad]]",
        "Here was Llanarthne, a clas of Dewi, which by his Life kept the holy gifts given to his father before Dewi was born, and here "
        "too was Myddfai, a royal manor where in later times there lived a remarkable family of physicians who handed their skill "
        "down from father to son.[[cite:f26c-lloyd1-ystrad]]",
        "So the valley of the Tywi was shared between the saints and the kings: Teilo’s manor beside the royal seat of Dinefwr, Dewi’s "
        "clas across the river at Llanarthne, Cathen’s commote among the woods. When the Lord Rhys founded Talley near his court, he was adding one "
        "more house of prayer to a land the saints had held since the days of Teilo.[[cite:f26c-lloyd1-ystrad]]"],
    cy=["## Y Cantref Mawr",
        "Safai ffair Teilo ac abaty’r Arglwydd Rhys ill dau mewn gwlad a nodwyd gan y saint ymhell cyn hynny. I’r gogledd o’r Tywi "
        "gorweddai’r Cantref Mawr, mor drwchus ei fforestydd nes i Gerallt Gymro ei alw’n noddfa ddiogelaf gwŷr y de.[[cite:f26c-lloyd1-ystrad]]",
        "Roedd saith cwmwd ynddo, ac mae enwau dau ohonynt yn perthyn i’r saint. Catheiniog oedd tir Sant Cathen fab Cawrdaf, ag eglwys "
        "Llangathen o’i fewn, a rhedai Maenor Deilo, maenor Sant Teilo, ar hyd glannau breision y Tywi o Ddinefwr i "
        "Lanwrda.[[cite:f26c-lloyd1-ystrad]]",
        "Y lleill oedd Mabelfyw a Mabudryd ar hyd y Teifi, Widigada rhwng y Gwili a’r Cothi, Mallaen i’r gogledd, a Chaeo "
        "yn nyffryn uchaf y Cothi, union galon y cantref, lle rhoddai’r fforest gysgod i’w bobl, ac ym Maenor Deilo safai Dinefwr, eisteddfa arbennig "
        "brenhinoedd Deheubarth.[[cite:f26c-lloyd1-ystrad]]",
        "## Clas Teilo",
        "Yn agos at y llys brenhinol safai Llandeilo Fawr, un o brif glasau Teilo. Roedd yn un o’r tair eglwys a hawliai ei gorff, gyda "
        "Llandaf a Phenalun.[[cite:f26c-lloyd1-ystrad]]",
        "Yn y ddeuddegfed ganrif hawliodd esgobion Llandaf hi’n eglwys i Deilo, ond roedd gafael gadarn gan Dyddewi arni, ac mae’r enw "
        "Tir Esgob yn dal i gadw cof maenor yr esgob yn Llandeilo. Daliai Tyddewi Abergwili hefyd, a ddaeth wedi’r Diwygiad yn brif "
        "gartref yr esgob.[[cite:f26c-lloyd1-ystrad]]",
        "## Y Cantref Bychan",
        "I’r de o’r afon gorweddai’r Cantref Bychan, bychan yn unig wrth ochr ei gymydog, oherwydd ymestynnai ar hyd glan ddeheuol y "
        "Tywi am ddeng milltir ar hugain, o Ystrad Ffin, yr ystrad ar y ffin, hyd at fan heb fod ymhell uwchlaw Caerfyrddin. Fe’i rhannwyd yn dri chwmwd, "
        "Hirfryn, Perfedd ac Is Cennen.[[cite:f26c-lloyd1-ystrad]]",
        "Yma roedd Llanarthne, clas Dewi, a gadwai yn ôl ei Fuchedd y doniau sanctaidd a roddwyd i’w dad cyn geni Dewi, ac yma hefyd "
        "roedd Myddfai, maenor frenhinol lle bu’n byw yn ddiweddarach deulu hynod o feddygon a drosglwyddai eu medr o dad i "
        "fab.[[cite:f26c-lloyd1-ystrad]]",
        "Felly rhannwyd dyffryn Tywi rhwng y saint a’r brenhinoedd: maenor Teilo wrth ymyl llys brenhinol Dinefwr, clas Dewi dros yr afon yn Llanarthne, "
        "cwmwd Cathen ymhlith y coed. Pan sefydlodd yr Arglwydd Rhys Dalyllychau ger ei lys, roedd yn ychwanegu un tŷ gweddi arall at wlad "
        "a ddaliasai’r saint er dyddiau Teilo.[[cite:f26c-lloyd1-ystrad]]"],
)

ADD["person:goewin"] = dict(
    en=["## The Footholder in the Laws",
        "Whichever maiden the poets had in mind, the office itself was real, and the Laws of Hywel Dda describe it with care. In the "
        "Venedotian Code, the law of Gwynedd, the footholder is the second of the officers of the court. He has his land free, his "
        "linen and his woollen cloth, and a horse kept ready for him, and the office comes to him by right of his land.[[cite:f26c-laws-foot]]",
        "He holds the king’s feet in his lap from the time the king sits down to the feast until he goes to sleep, and all that time he "
        "guards him against every mishap. He eats from the same dish as the king, with his back to the fire, and an insult to him is "
        "paid for with six cows and six score of silver.[[cite:f26c-laws-foot]]",
        "The law of Gwent adds that he lights the candles before the king at meat. In the Fourth Branch the office belongs to a maiden, "
        "and it is Goewin who keeps her place at the king’s side in Caer Dathyl.[[cite:f26c-laws-foot]][[cite:f26c-mab-math]]",
        "## The War for the Swine",
        "The war that drew Math away from Goewin was a long march across Wales. Gwydion told Math of new beasts in the south, pigs sent "
        "to Pryderi from Annwn by Arawn, and he went with eleven others, in the guise of bards, to Pryderi’s court at Rhuddlan "
        "Teifi.[[cite:f26c-mab-math]]",
        "He won the swine by an exchange of horses, hounds and shields made by his arts, and drove them north. The places where they "
        "rested are still called Mochdref, and Mochnant in Powys, and at the highest town of Arllechwedd they made a sty, at "
        "Creuwyryon.[[cite:f26c-mab-math]]",
        "Pryderi raised the twenty-one cantrefs of the south. Math’s host took its stand within the two maenors of Penardd and Coed Alun "
        "in Arfon, and the men of the south were driven back to Nant Call and then to Dol Pen Maen, where they asked for peace and gave "
        "Gwrgi Gwastra and twenty-three other sons of nobles as hostages.[[cite:f26c-mab-math]]",
        "Math would not ask the men of Gwynedd to fight for his sake, and in the end Pryderi and Gwydion met alone. Pryderi was slain and "
        "was buried at Maen Tyriawc above Melenryd. Then Gwydion himself asked that the hostages be set free, and Math released "
        "them.[[cite:f26c-mab-math]]",
        "## A Queen at Caer Dathyl",
        "When the war and the wrong were both put right, Goewin was queen at Caer Dathyl in Arfon, the court where Math always dwelt, "
        "while his nephews went the circuit of the land in his stead.[[cite:f26c-mab-math]]",
        "In time Math made peace with Gwydion and Gilfaethwy and gave them his friendship, and he asked them what maiden he should seek "
        "to hold his feet. Gwydion named Arianrhod, daughter of Dôn. So the office that Goewin had held with such honour passed to "
        "another, and the Fourth Branch turns to the next part of its story.[[cite:f26c-mab-math]]"],
    cy=["## Y troediog yn y cyfreithiau",
        "Pa forwyn bynnag oedd ym meddwl y beirdd, roedd y swydd ei hun yn un go iawn, a disgrifia Cyfraith Hywel Dda hi’n ofalus. Yn "
        "Llyfr Iorwerth, cyfraith Gwynedd, y troediog yw’r ail o swyddogion y llys. Caiff ei dir yn rhydd, ei liain a’i frethyn, a "
        "march yn barod iddo, a daw’r swydd iddo drwy fraint ei dir.[[cite:f26c-laws-foot]]",
        "Deil draed y brenin yn ei arffed o’r pryd yr eistedd y brenin wrth y wledd hyd onid êl i gysgu, a’r holl amser hwnnw ei warchod "
        "rhag pob anffawd. Bwyty o’r un ddysgl â’r brenin, a’i gefn at y tân, a thelir am ei sarhaed chwe buwch a chwe ugain o "
        "arian.[[cite:f26c-laws-foot]]",
        "Ychwanega cyfraith Gwent ei fod yn cynnau’r canhwyllau o flaen y brenin wrth fwyd. Yn y Bedwaredd Gainc i forwyn y perthyn y "
        "swydd, a Goewin sy’n cadw’i lle wrth ochr y brenin yng Nghaer Dathyl.[[cite:f26c-laws-foot]][[cite:f26c-mab-math]]",
        "## Y rhyfel am y moch",
        "Taith hir ar draws Cymru oedd y rhyfel a dynnodd Fath oddi wrth Goewin. Soniodd Gwydion wrth Fath am anifeiliaid newydd yn y de, "
        "moch a anfonwyd i Bryderi o Annwfn gan Arawn, ac aeth gydag un ar ddeg arall, yn rhith beirdd, i lys Pryderi yn Rhuddlan "
        "Teifi.[[cite:f26c-mab-math]]",
        "Enillodd y moch drwy gyfnewid meirch, milgwn a tharianau a wnaeth drwy ei gelfyddyd, a’u gyrru tua’r gogledd. Gelwir y mannau y "
        "gorffwysent ynddynt yn Mochdref o hyd, a Mochnant ym Mhowys, ac yn nhref uchaf Arllechwedd gwnaethant gut, yng "
        "Nghreuwyryon.[[cite:f26c-mab-math]]",
        "Cododd Pryderi un cantref ar hugain y de. Safodd llu Math o fewn dwy faenor Penardd a Choed Alun yn Arfon, a gyrrwyd gwŷr y de "
        "yn ôl i Nant Call ac yna i Ddôl Pen Maen, lle gofynasant am heddwch a rhoi Gwrgi Gwastra a thri ar hugain o feibion uchelwyr "
        "eraill yn wystlon.[[cite:f26c-mab-math]]",
        "Ni ofynnai Math i wŷr Gwynedd ymladd er ei fwyn ef, ac yn y diwedd cyfarfu Pryderi a Gwydion ar eu pennau eu hunain. Lladdwyd "
        "Pryderi a’i gladdu ym Maen Tyfiawg uwchben y Felenrhyd. Yna gofynnodd Gwydion ei hun am ryddhau’r gwystlon, a rhyddhaodd Math "
        "hwy.[[cite:f26c-mab-math]]",
        "## Brenhines yng Nghaer Dathyl",
        "Pan unionwyd y rhyfel a’r cam ill dau, roedd Goewin yn frenhines yng Nghaer Dathyl yn Arfon, y llys lle trigai Math bob amser, "
        "tra âi ei neiaint ar gylch y wlad yn ei le.[[cite:f26c-mab-math]]",
        "Ymhen amser gwnaeth Math heddwch â Gwydion a Gilfaethwy a rhoi ei gyfeillgarwch iddynt, a gofynnodd iddynt pa forwyn a geisiai "
        "i ddal ei draed. Enwodd Gwydion Arianrhod ferch Dôn. Felly yr aeth y swydd a ddaliodd Goewin â’r fath anrhydedd i un arall, a "
        "try’r Bedwaredd Gainc at ran nesaf ei hanes.[[cite:f26c-mab-math]]"],
)

ADD["place:clynnog"] = dict(
    en=["## The Clas of Beuno",
        "The pilgrims on the road to Enlli came to a church that had been great long before its walls of the 1480s. J. E. Lloyd counted "
        "Bangor and Clynnog the two chief holy places of Arfon, and wrote that the clas of Clynnog Fawr was little below Bangor in "
        "importance.[[cite:f26c-lloyd1-arfon]]",
        "It held lands in Llŷn and in Môn as well as around the church itself. Clynnog Fechan, near Llangeinwen in Môn, belonged to "
        "Clynnog Fawr.[[cite:f26c-lloyd1-arfon]]",
        "Beuno, its founder and protector, was reckoned among the mightiest of saints, and in the old laws the clas of Beuno and the clas "
        "of Bangor were charged together with guarding the special rights of the men of Arfon.[[cite:f26c-lloyd1-arfon]]",
        "Even the name carries the land. Clynnog is Celynnog, Lloyd explained, the hamlet of the holly trees.[[cite:f26c-lloyd1-arfon]]",
        "Its wealth drew raiders as well as pilgrims. The Danes who fell on Clynnog in 978 were striking at the holy places all round "
        "the coast of Wales: Holyhead in 961, Tywyn in 963 and Penmon in 971, and in 988 Llanbadarn Fawr, Llandudoch, Llanilltud and "
        "Llancarfan.[[cite:f26c-lloyd1-rovers]]",
        "## A King’s Gift",
        "The kings of Gwynedd honoured Beuno’s church, and one of the greatest of them remembered it at the very end of his life. When Gruffudd ap Cynan lay on his death-bed, his Life tells, he divided his wealth "
        "among the churches he loved: twenty shillings to Christ Church in Dublin, where he was born and reared, gifts to St Davids, "
        "Chester, Shrewsbury and Bangor, and ten shillings each to Holyhead, Penmon, Clynnog, Enlli, Meifod, Llanarmon and "
        "Dineirth.[[cite:f26c-gc-life]]",
        "So Clynnog stood in the company of the oldest houses of Wales, on the same list as Enlli, the island of the saints at the end of "
        "the pilgrim road.[[cite:f26c-gc-life]]",
        "## Within Living Memory",
        "The old ways of Clynnog lasted almost to modern times. Not many years before Lloyd wrote in 1911, the whole countryside still "
        "brought their children to Beuno’s Well to be healed of their ailments, and still paid a yearly tribute to Cyff Beuno, Beuno’s "
        "Chest, for the good of their flocks and their herds.[[cite:f26c-lloyd1-arfon]]",
        "The parish found its own historian in Eben Fardd, schoolmaster and poet. His account of the place, written in "
        "Cymraeg and named after the saint’s chest, Cyff Beuno, was printed at Tremadog in 1863.[[cite:f26c-lloyd1-arfon]]",
        "From Beuno’s clas to Gruffudd’s gift and the schoolmaster’s book, Clynnog has kept faith with its saint down the centuries, "
        "and the great church on the pilgrim road still keeps the chapel where the grave of its founder was honoured.[[cite:f26c-lloyd1-arfon]][[cite:f26c-gc-life]]"],
    cy=["## Clas Beuno",
        "Deuai’r pererinion ar y ffordd i Enlli at eglwys a fuasai’n fawr ymhell cyn ei muriau o’r 1480au. Cyfrifai J. E. Lloyd Fangor a "
        "Chlynnog yn ddwy brif noddfa Arfon, ac ysgrifennodd nad oedd clas Clynnog Fawr fawr is na Bangor ei "
        "bwysigrwydd.[[cite:f26c-lloyd1-arfon]]",
        "Daliai diroedd yn Llŷn ac ym Môn yn ogystal ag o amgylch yr eglwys ei hun. Perthynai Clynnog Fechan, ger Llangeinwen ym Môn, i "
        "Glynnog Fawr.[[cite:f26c-lloyd1-arfon]]",
        "Cyfrifid Beuno, ei sylfaenydd a’i noddwr, ymhlith y cryfaf o’r saint, ac yn yr hen gyfreithiau gosodwyd ar glas Beuno a chlas "
        "Bangor ynghyd y gwaith o warchod breintiau arbennig gwŷr Arfon.[[cite:f26c-lloyd1-arfon]]",
        "Mae’r enw ei hun yn cario’r tir. Celynnog yw Clynnog, esboniodd Lloyd, pentref y celyn.[[cite:f26c-lloyd1-arfon]]",
        "Denai ei chyfoeth ysbeilwyr yn ogystal â phererinion. Roedd y Daniaid a ymosododd ar Glynnog yn 978 yn taro’r mannau sanctaidd "
        "o amgylch holl arfordir Cymru: Caergybi yn 961, Tywyn yn 963 a Phenmon yn 971, ac yn 988 Lanbadarn Fawr, Llandudoch, Llanilltud "
        "a Llancarfan.[[cite:f26c-lloyd1-rovers]]",
        "## Rhodd brenin",
        "Anrhydeddai brenhinoedd Gwynedd eglwys Beuno, a chofiodd un o’r mwyaf ohonynt amdani ar ddiwedd ei oes. Pan oedd Gruffudd ap Cynan ar ei wely angau, medd ei Fuchedd, rhannodd ei "
        "gyfoeth rhwng yr eglwysi a garai: ugain swllt i Eglwys Crist yn Nulyn, lle y’i ganed ac y’i magwyd, rhoddion i Dyddewi, Caer, "
        "Amwythig a Bangor, a deg swllt yr un i Gaergybi, Penmon, Clynnog, Enlli, Meifod, Llanarmon a Dineirth.[[cite:f26c-gc-life]]",
        "Felly safai Clynnog yng nghwmni hen dai hynaf Cymru, ar yr un rhestr ag Enlli, ynys y saint ar ben draw ffordd y "
        "pererinion.[[cite:f26c-gc-life]]",
        "## O fewn cof",
        "Parhaodd hen arferion Clynnog bron hyd yr oes fodern. Heb fod lawer o flynyddoedd cyn i Lloyd ysgrifennu yn 1911, deuai’r holl "
        "fro â’u plant i Ffynnon Beuno i’w hiacháu o’u hanhwylderau o hyd, a thalent dreth flynyddol i Gyff Beuno er lles eu "
        "diadelloedd a’u gyrroedd.[[cite:f26c-lloyd1-arfon]]",
        "Cafodd y plwyf ei hanesydd ei hun yn Eben Fardd, ysgolfeistr a bardd. Argraffwyd ei hanes o’r lle, a "
        "ysgrifennwyd yn Gymraeg ac a enwyd ar ôl cist y sant, Cyff Beuno, yn Nhremadog yn 1863.[[cite:f26c-lloyd1-arfon]]",
        "O glas Beuno i rodd Gruffudd a llyfr yr ysgolfeistr, cadwodd Clynnog ffydd â’i sant ar hyd y canrifoedd, ac mae’r eglwys "
        "fawr ar ffordd y pererinion yn dal i gadw’r capel lle’r anrhydeddid bedd ei sylfaenydd.[[cite:f26c-lloyd1-arfon]][[cite:f26c-gc-life]]"],
)

ADD["event:Barti Ddu"] = dict(
    en=["## The First History of Roberts",
        "The first of those writers was at work within a very few years of Cape Lopez. In 1724 a book called A General History of the "
        "Pyrates, by one Captain Charles Johnson, gave a long chapter to Captain Roberts, drawn in part, its author says, from the "
        "pirates’ own accounts.[[cite:f26c-johnson]]",
        "Johnson describes him as a tall dark man of near forty, born, in his spelling, at ‘Newey-bagh, nigh Haverford-West, in "
        "Pembrokshire’, a man of good natural parts and personal bravery. He came among the pirates, Johnson says, out of the ship "
        "Prince at Anamaboe, where he was serving as second mate.[[cite:f26c-johnson]]",
        "His motto, Johnson reports, was ‘A merry life and a short one’. Yet he is said to have disliked forcing men into that life, and "
        "to have won some of them their release.[[cite:f26c-johnson]]",
        "## The Articles of the Royal Fortune",
        "Johnson also set down the articles that Roberts’s crews swore to keep, as the pirates themselves reported them. Every man had a "
        "vote in affairs of moment, and an equal right to fresh food and strong drink. No one was to play at cards or dice for "
        "money.[[cite:f26c-johnson]]",
        "The lights and candles were to be put out at eight o’clock at night, and anyone who wished to drink after that had to do it on "
        "the open deck, for Roberts, Johnson says, was a sober man himself. Every man was to keep his pistols and cutlass clean and "
        "ready, and there was to be no fighting on board: quarrels had to be settled on shore.[[cite:f26c-johnson]]",
        "A man who lost a limb in the company’s service was to have about £180 from the common stock (800 Spanish silver dollars, the pieces of eight, at about 4s 6d each). The captain and quartermaster had "
        "two shares of a prize, the master, boatswain and gunner a share and a half, and the other officers a share and a quarter. And "
        "the musicians were to have rest on the Sabbath day.[[cite:f26c-johnson,money-newton]]",
        "New men swore to the articles on a Bible kept for that purpose only, and if there was any doubt about their meaning, a jury was "
        "chosen to decide it.[[cite:f26c-johnson]]",
        "## The Grief of His Crew",
        "The same history tells how his men took his death off Cape Lopez. One of his crew ran to him, and when he found that his "
        "captain was truly dead he burst into tears and wished that the next shot might be his.[[cite:f26c-johnson]]",
        "They put him over the side with his arms and ornaments upon him, as he had often asked in his lifetime. When Roberts was gone, "
        "Johnson wrote, it was as though the life and soul of the company had gone with him, and their spirits sank. The dark captain "
        "from Pembrokeshire had passed from the sea into the memory of his country.[[cite:f26c-johnson]]"],
    cy=["## Hanes cyntaf Roberts",
        "Roedd y cyntaf o’r awduron hynny wrth ei waith o fewn ychydig iawn o flynyddoedd wedi Cape Lopez. Yn 1724 rhoddodd llyfr o’r "
        "enw A General History of the Pyrates, gan un Capten Charles Johnson, bennod hir i Gapten Roberts, wedi ei seilio’n rhannol, medd "
        "yr awdur, ar adroddiadau’r môr-ladron eu hunain.[[cite:f26c-johnson]]",
        "Disgrifia Johnson ef fel dyn tal, tywyll, yn agos at ddeugain oed, wedi ei eni, yn ei sillafiad ef, yn ‘Newey-bagh, nigh "
        "Haverford-West, in Pembrokshire’, dyn o ddoniau naturiol da a dewrder personol. Daeth i blith y môr-ladron, medd Johnson, o’r "
        "llong Prince yn Anamaboe, lle’r oedd yn ail fêt.[[cite:f26c-johnson]]",
        "Ei arwyddair, medd Johnson, oedd ‘A merry life and a short one’. Eto dywedir bod yn gas ganddo orfodi dynion i’r bywyd hwnnw, ac "
        "iddo ennill eu rhyddid i rai ohonynt.[[cite:f26c-johnson]]",
        "## Erthyglau’r Royal Fortune",
        "Cofnododd Johnson hefyd yr erthyglau y tyngai criwiau Roberts i’w cadw, fel yr adroddodd y môr-ladron eu hunain hwy. Roedd gan "
        "bob dyn bleidlais mewn materion o bwys, a hawl gyfartal i fwyd ffres a diod gref. Nid oedd neb i chwarae cardiau na disiau am "
        "arian.[[cite:f26c-johnson]]",
        "Roedd y goleuadau a’r canhwyllau i’w diffodd am wyth o’r gloch y nos, a phwy bynnag a fynnai yfed wedi hynny, rhaid oedd gwneud "
        "hynny ar y dec agored, oherwydd roedd Roberts, medd Johnson, yn ddyn sobr ei hun. Roedd pob dyn i gadw’i bistolau a’i gleddyf "
        "yn lân ac yn barod, ac nid oedd ymladd i fod ar y llong: rhaid oedd setlo cwerylon ar y lan.[[cite:f26c-johnson]]",
        "Roedd dyn a gollai aelod yng ngwasanaeth y cwmni i gael tua £180 o’r gronfa gyffredin (800 o ddoleri arian Sbaen, y darnau wyth, ar tua 4s 6c yr un). Cawsai’r capten a’r cwartrfeistr ddwy "
        "gyfran o ysbail, y meistr, y bosn a’r gynnwr gyfran a hanner, a’r swyddogion eraill gyfran a chwarter. Ac roedd y cerddorion i "
        "gael gorffwys ar y Saboth.[[cite:f26c-johnson,money-newton]]",
        "Tyngai dynion newydd i’r erthyglau ar Feibl a gedwid at hynny’n unig, ac os oedd unrhyw amheuaeth am eu hystyr, dewisid "
        "rheithgor i’w setlo.[[cite:f26c-johnson]]",
        "## Galar ei griw",
        "Dywed yr un hanes sut y derbyniodd ei wŷr ei farwolaeth ger Cape Lopez. Rhedodd un o’i griw ato, a phan gafodd fod ei gapten yn "
        "farw yn wir torrodd i wylo a dymuno mai iddo ef y byddai’r ergyd nesaf.[[cite:f26c-johnson]]",
        "Rhoesant ef dros yr ochr a’i arfau a’i addurniadau amdano, fel y gofynasai’n fynych yn ei fywyd. Wedi i Roberts fynd, ysgrifennodd "
        "Johnson, roedd fel pe bai bywyd ac enaid y cwmni wedi mynd gydag ef, a suddodd eu hysbryd. Roedd y capten tywyll o Sir Benfro wedi "
        "mynd o’r môr i gof ei wlad.[[cite:f26c-johnson]]"],
)

ADD["battle:maredudd986"] = dict(
    en=["## Angharad and Llywelyn",
        "The first step on that road was taken by Angharad’s husband. Llywelyn ap Seisyll, whose mother Prawst was by the pedigrees a "
        "daughter of Elise ab Anarawd, made his place stronger by marrying the daughter of King Maredudd.[[cite:f26c-lloyd1-maredudd]]",
        "He overthrew Aeddan ap Blegywryd in 1018, and in 1022 at Abergwili he defeated Rhain, an Irish claimant who said he was a son of "
        "Maredudd. Llywelyn died in 1023, but the commanding place he had won in Wales was long remembered by his countrymen, and it gave "
        "his son Gruffudd a great start in the struggle for the mastery of the whole country.[[cite:f26c-lloyd1-maredudd]]",
        "In the north, meanwhile, the old line had come back. On Maredudd’s death in 999 Gwynedd was won again by Cynan ap Hywel ab "
        "Ieuaf, of the house of Idwal, who ruled it for six years, until 1005.[[cite:f26c-lloyd1-maredudd]]",
        "## The Years of the Sea-Rovers",
        "Maredudd had ruled in the hardest years of the Viking age in Wales. Between 950 and 1000, Lloyd wrote, it was unusual for more "
        "than five years to pass without a Danish attack on some part of the country, and Môn, Llŷn, Dyfed and the shores of the Severn "
        "suffered most.[[cite:f26c-lloyd1-rovers]]",
        "The raiders came chiefly for the riches of the churches. Mynyw, St Davids, was struck in 982, 988 and 999, and in 988 a whole run "
        "of holy places was plundered, among them Llanbadarn Fawr, Llandudoch, Llanilltud and Llancarfan.[[cite:f26c-lloyd1-rovers]]",
        "It was against such enemies that Maredudd ransomed his captive people from the Norsemen, and Lloyd praised the alert and "
        "resourceful spirit he showed in his dealings with the sea-rovers.[[cite:f26c-lloyd1-rovers]][[cite:f26c-lloyd1-maredudd]]",
        "## Setting the Dates Right",
        "The years of his reign are known with fair certainty, because the chronicles of Wales can be checked against those of Ireland and "
        "England. Lloyd showed that in these years the true date is found by adding one year to the dates of the chronicle called "
        "Brenhinedd y Saeson.[[cite:f26c-lloyd1-maredudd]]",
        "Three entries prove it. Its murrain among the cattle in 986, its killing of Glúniairn son of Olaf Cuarán in 988, and its burning of "
        "Armagh in 995 all fall a year early when they are set beside the annals of Ireland and the English chronicle.[[cite:f26c-lloyd1-maredudd]]",
        "So the years from 986 to 999 can be given to Maredudd with confidence: thirteen years in which a grandson of Hywel Dda held the "
        "north and the south together, and earned from the chronicle its proudest title, the most celebrated king of the "
        "Britons.[[cite:f26c-lloyd1-maredudd]]"],
    cy=["## Angharad a Llywelyn",
        "Gŵr Angharad a gymerodd y cam cyntaf ar y ffordd honno. Gwnaeth Llywelyn ap Seisyll, yr oedd ei fam Prawst yn ôl yr achau’n ferch "
        "i Elise ab Anarawd, ei safle’n gryfach drwy briodi merch y Brenin Maredudd.[[cite:f26c-lloyd1-maredudd]]",
        "Dymchwelodd Aeddan ap Blegywryd yn 1018, ac yn 1022 yn Abergwili trechodd Rhain, hawliwr Gwyddelig a ddywedai ei fod yn fab i "
        "Faredudd. Bu farw Llywelyn yn 1023, ond cofiodd ei gydwladwyr yn hir y safle blaenllaw a enillasai yng Nghymru, a rhoes hynny "
        "gychwyn mawr i’w fab Gruffudd yn yr ymdrech am feistrolaeth y wlad gyfan.[[cite:f26c-lloyd1-maredudd]]",
        "Yn y gogledd, yn y cyfamser, roedd yr hen linach wedi dychwelyd. Wedi marw Maredudd yn 999 enillwyd Gwynedd eto gan Gynan ap Hywel "
        "ab Ieuaf, o dŷ Idwal, a’i llywodraethodd am chwe blynedd, hyd 1005.[[cite:f26c-lloyd1-maredudd]]",
        "## Blynyddoedd y môr-ladron",
        "Teyrnasasai Maredudd ym mlynyddoedd caletaf oes y Llychlynwyr yng Nghymru. Rhwng 950 a 1000, ysgrifennodd Lloyd, anarferol oedd i "
        "fwy na phum mlynedd fynd heibio heb ymosodiad gan y Daniaid ar ryw ran o’r wlad, a Môn, Llŷn, Dyfed a glannau Hafren a ddioddefodd "
        "fwyaf.[[cite:f26c-lloyd1-rovers]]",
        "Er mwyn cyfoeth yr eglwysi y deuai’r ysbeilwyr yn bennaf. Trawyd Mynyw, Tyddewi, yn 982, 988 a 999, ac yn 988 ysbeiliwyd cyfres "
        "gyfan o fannau sanctaidd, yn eu plith Llanbadarn Fawr, Llandudoch, Llanilltud a Llancarfan.[[cite:f26c-lloyd1-rovers]]",
        "Yn erbyn y fath elynion y prynodd Maredudd ei bobl gaeth yn ôl gan y Llychlynwyr, a chanmolodd Lloyd yr ysbryd effro a dyfeisgar "
        "a ddangosodd yn ei ymwneud â’r môr-ladron.[[cite:f26c-lloyd1-rovers]][[cite:f26c-lloyd1-maredudd]]",
        "## Cael y dyddiadau’n gywir",
        "Mae blynyddoedd ei deyrnasiad yn weddol sicr, oherwydd gellir gwirio croniclau Cymru yn erbyn rhai Iwerddon a Lloegr. Dangosodd "
        "Lloyd mai yn y blynyddoedd hyn y ceir y gwir ddyddiad drwy ychwanegu blwyddyn at ddyddiadau’r cronicl a elwir Brenhinedd y "
        "Saeson.[[cite:f26c-lloyd1-maredudd]]",
        "Mae tri chofnod yn ei brofi. Mae ei haint ar y gwartheg yn 986, ei ladd Glúniairn fab Olaf Cuarán yn 988, a’i losgi Armagh yn 995 "
        "oll yn disgyn flwyddyn yn gynnar wrth eu gosod yn ymyl annalau Iwerddon a’r cronicl Seisnig.[[cite:f26c-lloyd1-maredudd]]",
        "Felly gellir rhoi’r blynyddoedd o 986 hyd 999 i Faredudd yn hyderus: tair blynedd ar ddeg pan ddaliai ŵyr i Hywel Dda y gogledd a’r "
        "de ynghyd, ac yr enillodd gan y cronicl ei deitl balchaf, y clodforusaf frenin y Brytaniaid.[[cite:f26c-lloyd1-maredudd]]"],
)

ADD["person:ursula"] = dict(
    en=["## The Telling in the Brut",
        "The Welsh Life was not the only telling in Cymraeg. Brut y Brenhinedd, the Chronicle of the Kings, in the copy known as the "
        "Brut of Tysilio, tells the story in its own way, and Peter Roberts put that copy into English in 1811.[[cite:f26c-tysilio-ursula]]",
        "It begins with Macsen and Cynan in Gaul. Macsen gave Cynan Armorica, and the chronicle says: ‘This was the first time the "
        "Britons went to settle there, and from this time it has been called Little Britain.’[[cite:f26c-tysilio-ursula]]",
        "The Britons of Llydaw, wishing for wives, sent to the Earl of Cornwall, who had been left to guard Britain. In this telling they "
        "asked for eleven hundred daughters of men of rank and sixty daughters of foreigners and servants, far fewer than the eleven "
        "thousand of Geoffrey’s Latin.[[cite:f26c-tysilio-ursula]][[cite:sp-ursula-lbs]]",
        "A contrary wind scattered the ships and sank some of them. Two were taken on the coast of Gaul by Gwnwas and Melwas, who learned "
        "from the maidens that Britain was empty of soldiers and sailed for its north. Macsen sent two legions under Gratian Municeps, "
        "and after several battles Gwnwas and Melwas fled to Ireland.[[cite:f26c-tysilio-ursula]]",
        "The chronicle names the two raiders plainly. Gwnwas was a king of the Huns and Melwas a king of the Pictavians, and when they "
        "seized the maidens’ ships they were at sea with their crews in support of Gratian.[[cite:f26c-tysilio-ursula]]",
        "## The Stone of Clematius",
        "At Cologne, where the virgin martyrs have their great church, the oldest witness to them is cut in stone. In the church of Saint "
        "Ursula is a flat slab of limestone, 20 inches by 28, with a Latin inscription.[[cite:f26c-lbs-clematius]]",
        "It tells, in the English of Baring-Gould and Fisher, how Clematius, a man of illustrious rank, ‘frequently admonished by flaming "
        "visions’, rebuilt from its foundations, at his own cost and on its original site, the basilica ‘where the holy virgins shed "
        "their blood for Christ’, and forbade any burial there but theirs.[[cite:f26c-lbs-clematius]]",
        "High authorities, among them De Rossi and Le Blant, held the stone to be genuine. It can be no later than 406, when Cologne fell "
        "to the Franks, its lettering is that of the Latin West before the age of Attila, and a preacher of no later than 834 quoted "
        "half of it.[[cite:f26c-lbs-clematius]]",
        "So the honour paid to the holy maidens at Cologne reaches back to the days of the Roman empire, and the feast of 21 October that "
        "Wales kept at Llangwyryfon and at Llanybydder joined the churches of Ceredigion to that ancient shrine on the "
        "Rhine.[[cite:f26c-lbs-clematius]][[cite:sp-ursula-lbs]]"],
    cy=["## Yr hanes yn y Brut",
        "Nid y Fuchedd Gymraeg oedd yr unig adroddiad yn Gymraeg. Mae Brut y Brenhinedd, yn y copi a elwir Brut Tysilio, yn adrodd yr "
        "hanes yn ei ffordd ei hun, a throdd Peter Roberts y copi hwnnw i’r Saesneg yn 1811.[[cite:f26c-tysilio-ursula]]",
        "Mae’n dechrau gyda Macsen a Chynan yng Ngâl. Rhoddodd Macsen Lydaw i Gynan, a dywed y cronicl mai dyna’r tro cyntaf i’r "
        "Brythoniaid fynd i ymsefydlu yno, ac mai o’r amser hwnnw y galwyd y wlad yn Brydain Fechan.[[cite:f26c-tysilio-ursula]]",
        "Anfonodd Brythoniaid Llydaw, a hwythau’n dymuno gwragedd, at Iarll Cernyw, a adawyd i warchod Prydain. Yn yr adroddiad hwn "
        "gofynasant am un cant ar ddeg o ferched gwŷr bonheddig a thrigain o ferched estroniaid a gweision, llawer llai na’r un fil ar ddeg "
        "yn Lladin Sieffre.[[cite:f26c-tysilio-ursula]][[cite:sp-ursula-lbs]]",
        "Gwasgarodd gwynt croes y llongau a suddo rhai ohonynt. Daliwyd dwy ar arfordir Gâl gan Wnwas a Melwas, a gafodd wybod gan y "
        "morynion fod Prydain yn wag o filwyr a hwylio am ei gogledd. Anfonodd Macsen ddwy leng dan Grasian Municeps, ac wedi sawl brwydr "
        "ffodd Gwnwas a Melwas i Iwerddon.[[cite:f26c-tysilio-ursula]]",
        "Mae’r cronicl yn enwi’r ddau ysbeiliwr yn blaen. Brenin yr Hyniaid oedd Gwnwas a brenin y Ffichtiaid oedd Melwas, a phan "
        "ddaliasant longau’r morynion roeddent ar y môr gyda’u criwiau o blaid Grasian.[[cite:f26c-tysilio-ursula]]",
        "## Carreg Clematius",
        "Yn Köln, lle mae eglwys fawr y gwyryfon merthyr, mewn carreg y mae’r dystiolaeth hynaf iddynt. Yn eglwys Santes Wrswla mae llechen "
        "wastad o garreg galch, 20 modfedd wrth 28, ag arysgrif Ladin.[[cite:f26c-lbs-clematius]]",
        "Dywed, yn Saesneg Baring-Gould a Fisher, sut yr ailgododd Clematius, gŵr o radd uchel, ‘frequently admonished by flaming "
        "visions’, o’i sylfeini, ar ei gost ei hun ac ar ei safle gwreiddiol, y fasilica ‘where the holy virgins shed their blood for "
        "Christ’, a gwahardd claddu neb yno ond hwy.[[cite:f26c-lbs-clematius]]",
        "Daliai awdurdodau uchel, yn eu plith De Rossi a Le Blant, fod y garreg yn ddilys. Ni all fod yn ddiweddarach na 406, pan syrthiodd "
        "Köln i’r Ffranciaid, mae ei llythrennau o’r Gorllewin Lladin cyn oes Attila, a dyfynnodd pregethwr heb fod yn ddiweddarach na 834 "
        "hanner ohoni.[[cite:f26c-lbs-clematius]]",
        "Felly mae’r anrhydedd a roddwyd i’r morynion sanctaidd yn Köln yn ymestyn yn ôl i ddyddiau’r ymerodraeth Rufeinig, ac unai gŵyl "
        "21 Hydref a gadwai Cymru yn Llangwyryfon ac yn Llanybydder eglwysi Ceredigion â’r hen gysegrfa honno ar lan Rhein.[[cite:f26c-lbs-clematius]][[cite:sp-ursula-lbs]]"],
)

ADD["event:The Alleluia victory"] = dict(
    en=["## Garmon and Benlli",
        "Saunders Lewis wrote for a Wales that had remembered Garmon since its earliest histories. The History of the Britons tells how "
        "Germanus came to the city of Benlli, a tyrant king, and found its gates shut against him.[[cite:f26c-nennius-benlli]]",
        "One of the king’s servants took the saint in. J. E. Lloyd tells the story as it ran: he was Benlli’s swineherd, and he gave the "
        "men of God the shelter of his cottage and killed the calf of his only cow for their supper.[[cite:f26c-lloyd1-powys]]",
        "Fire from heaven, the story says, destroyed the citadel of Benlli, which Lloyd thought stood on Moel Fenlli in the Clwydian "
        "hills. The servant was baptized with his sons and all the people of that country, and Germanus blessed him: ‘a king shall not "
        "be wanting of thy seed for ever’.[[cite:f26c-lloyd1-powys]][[cite:f26c-nennius-benlli]]",
        "His name was Cadell Ddyrnllug. ‘From a servant he became a king,’ the History says, ‘all his sons were kings, and from their "
        "offspring the whole country of Powys has been governed to this day.’[[cite:f26c-nennius-benlli]]",
        "## Garmon in Powys",
        "Whatever lies behind the story, Lloyd wrote, it is certain that the family which ruled Powys from about 600 to 850 traced its "
        "line to Cadell. Not far from Moel Fenlli stands a Llanarmon, a church of Garmon.[[cite:f26c-lloyd1-powys]]",
        "In Iâl stood the old church of Llanarmon-yn-Iâl, which kept the memory of all that Garmon had done for the founder of the house "
        "of Powys. It was probably the Llanarmon to which Gruffudd ap Cynan left ten shillings on his death-bed.[[cite:f26c-lloyd1-powys]][[cite:f26c-gc-life]]",
        "The five chief churches of Garmon all lie within the old bounds of Powys, and the saint was named in the inscription on the "
        "Pillar of Elise, which told of the valour of King Elise in that same country of Iâl.[[cite:f26c-lloyd1-powys]]",
        "## A Christian Army",
        "Lloyd read the Alleluia victory itself as a picture of a Christian Britain. In the Life of Germanus, written by Constantius some "
        "forty or fifty years later, the bishops arrive in the middle of an invasion and fill the British soldiers with new heart, so that "
        "the enemy, drawn into a narrow valley between high hills, are scattered by the mere sound of ‘Alleluia’ ringing down from the "
        "rocks above.[[cite:f26c-lloyd1-germanus]]",
        "The many soldiers who asked for baptism did not, he thought, mean that the army had been heathen, for in that age Christians "
        "often put off their baptism until late in life.[[cite:f26c-lloyd1-germanus]]",
        "So the victory without bloodshed was won by a Christian people of Britain, and in the churches of Garmon across Powys, and in "
        "the play that Saunders Lewis wrote in 1937, the Cymry have kept it as their own.[[cite:f26c-lloyd1-germanus]][[cite:f26c-lloyd1-powys]]"],
    cy=["## Garmon a Benlli",
        "Ysgrifennodd Saunders Lewis i Gymru a gofiasai Garmon er ei hanesion cynharaf. Dywed Hanes y Brythoniaid sut y daeth Garmon i "
        "ddinas Benlli, brenin gormesol, a chael ei phyrth wedi eu cau yn ei erbyn.[[cite:f26c-nennius-benlli]]",
        "Derbyniodd un o weision y brenin y sant. Adrodda J. E. Lloyd yr hanes fel yr âi: meichiad Benlli ydoedd, a rhoddodd gysgod ei "
        "fwthyn i wŷr Duw a lladd llo ei unig fuwch i’w swper.[[cite:f26c-lloyd1-powys]]",
        "Difaodd tân o’r nef, medd yr hanes, gaer Benlli, a safai, yn nhyb Lloyd, ar Foel Fenlli ym Mryniau Clwyd. Bedyddiwyd y gwas "
        "gyda’i feibion a holl bobl y wlad honno, a bendithiodd Garmon ef: ni bydd eisiau brenin o’th had fyth.[[cite:f26c-lloyd1-powys]][[cite:f26c-nennius-benlli]]",
        "Cadell Ddyrnllug oedd ei enw. O was daeth yn frenin, medd yr Hanes; bu ei holl feibion yn frenhinoedd, ac o’u hil hwy y "
        "llywodraethwyd holl wlad Powys hyd heddiw.[[cite:f26c-nennius-benlli]]",
        "## Garmon ym Mhowys",
        "Beth bynnag sydd y tu ôl i’r hanes, ysgrifennodd Lloyd, mae’n sicr i’r teulu a lywodraethai Bowys o tua 600 hyd 850 olrhain ei "
        "dras i Gadell. Heb fod ymhell o Foel Fenlli saif Llanarmon, eglwys Garmon.[[cite:f26c-lloyd1-powys]]",
        "Yn Iâl safai hen eglwys Llanarmon-yn-Iâl, a gadwai gof y cyfan a wnaeth Garmon dros sylfaenydd tŷ Powys. Hon, mae’n debyg, oedd "
        "y Llanarmon y gadawodd Gruffudd ap Cynan ddeg swllt iddi ar ei wely angau.[[cite:f26c-lloyd1-powys]][[cite:f26c-gc-life]]",
        "Mae pum prif eglwys Garmon oll o fewn hen derfynau Powys, ac enwid y sant yn yr arysgrif ar Biler Elise, a adroddai am wrhydri "
        "y Brenin Elise yn yr un wlad, Iâl.[[cite:f26c-lloyd1-powys]]",
        "## Byddin Gristnogol",
        "Darllenai Lloyd fuddugoliaeth yr Haleliwia ei hun fel darlun o Brydain Gristnogol. Ym Muchedd Garmon, a ysgrifennodd Constantius "
        "ryw ddeugain neu hanner can mlynedd wedyn, daw’r esgobion yng nghanol goresgyniad a llenwi milwyr y Brythoniaid â chalon newydd, "
        "fel y gwasgerir y gelyn, wedi ei ddenu i gwm cul rhwng bryniau uchel, gan sŵn ‘Haleliwia’ yn unig yn atseinio o’r creigiau "
        "uwchben.[[cite:f26c-lloyd1-germanus]]",
        "Nid oedd y milwyr niferus a ofynnodd am fedydd, yn ei dyb ef, yn golygu mai byddin baganaidd oedd hi, oherwydd yn yr oes honno "
        "byddai Cristnogion yn aml yn gohirio’u bedydd hyd yn hwyr yn eu bywyd.[[cite:f26c-lloyd1-germanus]]",
        "Felly pobl Gristnogol o Brydain a enillodd y fuddugoliaeth ddi-waed, ac yn eglwysi Garmon ar draws Powys, ac yn y ddrama a "
        "ysgrifennodd Saunders Lewis yn 1937, cadwodd y Cymry hi’n eiddo iddynt eu hunain.[[cite:f26c-lloyd1-germanus]][[cite:f26c-lloyd1-powys]]"],
)

ADD["person:cadell-ap-rhodri"] = dict(
    en=["## The Kings Who Feared the Sons of Rhodri",
        "The castle on Dinefwr’s hill is later work, but the power that Cadell founded there was won in hard years. Asser of St Davids, "
        "who lived in Cadell’s own time, wrote that the sons of Rhodri worked strenuously together, and J. E. Lloyd read his words to "
        "mean that they were pressing on the royal houses that still held out in the south.[[cite:f26c-lloyd1-rhodri]]",
        "In Dyfed, Hyfaidd ap Bledri feared the new lords of Seisyllwg, and in Brycheiniog, Elise ap Tewdwr feared for his crown. With "
        "the kings of Glywysing and Gwent they placed themselves under the protection of Alfred of Wessex.[[cite:f26c-lloyd1-rhodri]]",
        "Seisyllwg was the land from which Cadell faced them. In the end it was not war but marriage that joined Dyfed to his house: his "
        "son Hywel married Elen, daughter of Llywarch ap Hyfaidd, the last king of the old line of Dyfed, who died in 904.[[cite:f26c-lloyd1-918]]",
        "## The Great Army in the West",
        "Cadell’s years were also the years of the last great Danish war in southern Britain. The army led by Haesten swept the south "
        "from 892 to 896, and Wales and its border have a large place in the record of its movements.[[cite:f26c-lloyd1-893]]",
        "In 893 it was trapped at Buttington and driven back to Essex. It then marched night and day to Chester, and early in 894, when "
        "the Mercians had stripped the country round of food, it raided North Wales.[[cite:f26c-lloyd1-893]]",
        "In the spring of 896, from its winter camp at Quatbridge near Bridgnorth, it raided Brycheiniog, Gwent and Gwynllwg, before the "
        "great host broke up that summer and the wandering ships turned back to the Seine.[[cite:f26c-lloyd1-893]]",
        "## The Great Cantref",
        "The heart of the kingdom Cadell left was Ystrad Tywi, and the heart of Ystrad Tywi was the Cantref Mawr, north of the river. "
        "Gerald of Wales called it, for its thick forests, the safest refuge of the men of the south.[[cite:f26c-lloyd1-ystrad]]",
        "Its seven commotes lay along the Teifi, the Cothi and the Tywi. Among them Maenor Deilo, the manor of Saint Teilo, ran along the "
        "river from Dinefwr to Llanwrda, so that the royal seat of Cadell’s house and Teilo’s great church at Llandeilo Fawr stood side "
        "by side.[[cite:f26c-lloyd1-ystrad]]",
        "When Cadell died, Hywel and Clydog shared his kingdom between them by the custom of Wales. From that shared inheritance Hywel "
        "built Deheubarth, from the Dyfi to the Tawe, and the house that Cadell founded began its long rule of the south.[[cite:f26c-lloyd1-918]]"],
    cy=["## Y brenhinoedd a ofnai feibion Rhodri",
        "Gwaith diweddarach yw’r castell ar fryn Dinefwr, ond mewn blynyddoedd caled yr enillwyd y grym a sefydlodd Cadell yno. Ysgrifennodd "
        "Asser o Dyddewi, a oedd yn byw yn oes Cadell ei hun, fod meibion Rhodri’n cydweithio’n daer, a darllenodd J. E. Lloyd ei eiriau "
        "i olygu eu bod yn pwyso ar y tai brenhinol a ddaliai allan o hyd yn y de.[[cite:f26c-lloyd1-rhodri]]",
        "Yn Nyfed, ofnai Hyfaidd ap Bledri arglwyddi newydd Seisyllwg, ac ym Mrycheiniog ofnai Elise ap Tewdwr am ei goron. Gyda "
        "brenhinoedd Glywysing a Gwent rhoesant eu hunain dan nawdd Alffred o Wessex.[[cite:f26c-lloyd1-rhodri]]",
        "O Seisyllwg yr wynebai Cadell hwy. Yn y diwedd nid rhyfel ond priodas a unodd Ddyfed â’i dŷ: priododd ei fab Hywel ag Elen, merch "
        "Llywarch ap Hyfaidd, brenin olaf hen linach Dyfed, a fu farw yn 904.[[cite:f26c-lloyd1-918]]",
        "## Y fyddin fawr yn y gorllewin",
        "Blynyddoedd Cadell hefyd oedd blynyddoedd y rhyfel mawr olaf â’r Daniaid yn ne Prydain. Ysgubodd y fyddin dan Haesten y de o 892 "
        "hyd 896, ac mae i Gymru a’i gororau le mawr yn hanes ei symudiadau.[[cite:f26c-lloyd1-893]]",
        "Yn 893 caewyd hi i mewn yn Buttington a’i gyrru’n ôl i Essex. Yna gorymdeithiodd ddydd a nos i Gaer, ac yn gynnar yn 894, wedi i’r "
        "Mersiaid glirio’r wlad o’i chwmpas o fwyd, ysbeiliodd Ogledd Cymru.[[cite:f26c-lloyd1-893]]",
        "Yng ngwanwyn 896, o’i gwersyll gaeaf yn Quatbridge ger Bridgnorth, ysbeiliodd Frycheiniog, Gwent a Gwynllŵg, cyn i’r llu mawr "
        "chwalu’r haf hwnnw ac i’r llongau crwydrol droi’n ôl am afon Seine.[[cite:f26c-lloyd1-893]]",
        "## Y Cantref Mawr",
        "Calon y deyrnas a adawodd Cadell oedd Ystrad Tywi, a chalon Ystrad Tywi oedd y Cantref Mawr, i’r gogledd o’r afon. Galwodd Gerallt "
        "Gymro ef, am ei fforestydd trwchus, yn noddfa ddiogelaf gwŷr y de.[[cite:f26c-lloyd1-ystrad]]",
        "Gorweddai ei saith cwmwd ar hyd y Teifi, y Cothi a’r Tywi. Yn eu plith rhedai Maenor Deilo, maenor Sant Teilo, ar hyd yr afon o "
        "Ddinefwr i Lanwrda, fel bod llys brenhinol tŷ Cadell ac eglwys fawr Teilo yn Llandeilo Fawr yn sefyll ochr yn ochr.[[cite:f26c-lloyd1-ystrad]]",
        "Pan fu farw Cadell, rhannodd Hywel a Chlydog ei deyrnas rhyngddynt yn ôl arfer Cymru. O’r etifeddiaeth rannedig honno adeiladodd "
        "Hywel Ddeheubarth, o’r Ddyfi i’r Tawe, a dechreuodd y tŷ a sefydlodd Cadell ei deyrnasiad hir ar y de.[[cite:f26c-lloyd1-918]]"],
)

ADD["battle:buttington"] = dict(
    en=["## The Men of Gwent and Glywysing",
        "Who were the Cymry who stood at Buttington? The Chronicle says only ‘some part of North-Wales’. J. E. Lloyd, who placed the "
        "battle by Chepstow, read it to mean the men of Gwent and Glywysing, fighting beside the Mercians and the West Saxons.[[cite:f26c-lloyd1-893]]",
        "Their kings had good reason to be there. Hywel ap Rhys of Glywysing and the brothers Brochwel and Ffernfael, sons of Meurig, "
        "kings of Gwent, had long been troubled by the Mercians, and they had placed themselves under the protection of Alfred of "
        "Wessex.[[cite:f26c-lloyd1-rhodri]]",
        "Lloyd set aside the older idea of the historian Green that other Cymry, under Anarawd of Gwynedd, had been allied with "
        "Haesten. That view, he wrote, was plainly inconsistent with the evidence.[[cite:f26c-lloyd1-893]]",
        "In that same year Asser of St Davids was writing his life of Alfred, and he recorded that Anarawd now stood beside the king of "
        "Wessex on the same footing as Æthelred of Mercia, the leader of the English at Buttington.[[cite:pk-anarawd-dwb]]",
        "## From Chester into Wales",
        "The host that fled from Buttington did not leave Wales alone for long. After its march to the ruined walls of Chester, the "
        "Mercians cleared the country round of every supply of food, and early in 894 the Danes were forced to raid North Wales to fill "
        "their stores.[[cite:f26c-lloyd1-893]]",
        "At the end of 895 they came west once more and wintered at Quatbridge, not far from Bridgnorth. In the spring of 896 they "
        "raided Mercia and the Welsh lands of Brycheiniog, Gwent and Gwynllwg.[[cite:f26c-lloyd1-893]]",
        "In the summer of 896 the great host broke up at last, and the wandering pirates turned once more to the Seine.[[cite:f26c-lloyd1-893]]",
        "## Four Years of War",
        "Lloyd counted four years, from 892 to 896, in which the army led by Haesten, with Danes from Deira and East Anglia in its ranks, "
        "swept the south of Britain, and he noted how large a place Wales and its border fill in the record of its "
        "movements.[[cite:f26c-lloyd1-893]]",
        "Something kept drawing it west, perhaps the wish to reach the Danish settlements in Ireland. Each time it came, it found the "
        "Cymry and the English kingdoms facing the same enemy.[[cite:f26c-lloyd1-893]]",
        "At Buttington, after great slaughter, the host was broken and driven back to Essex. Whichever Buttington it was, by Welshpool or "
        "by Chepstow, the men of Wales had their share in that victory, and their kings stood among the leaders of the island against "
        "the great Viking army of Haesten.[[cite:f26c-lloyd1-893]][[cite:pk-anarawd-dwb]]"],
    cy=["## Gwŷr Gwent a Glywysing",
        "Pwy oedd y Cymry a safodd yn Buttington? Dywed y Cronicl yn unig ‘rhyw ran o Ogledd Cymru’. Darllenodd J. E. Lloyd, a osodai’r "
        "frwydr ger Cas-gwent, hynny i olygu gwŷr Gwent a Glywysing, yn ymladd ochr yn ochr â’r Mersiaid a Sacsoniaid y "
        "Gorllewin.[[cite:f26c-lloyd1-893]]",
        "Roedd gan eu brenhinoedd reswm da i fod yno. Bu’r Mersiaid yn hir yn blino Hywel ap Rhys o Glywysing a’r brodyr Brochwel a "
        "Ffernfael, meibion Meurig, brenhinoedd Gwent, a rhoesent eu hunain dan nawdd Alffred o Wessex.[[cite:f26c-lloyd1-rhodri]]",
        "Rhoddodd Lloyd o’r neilltu hen syniad yr hanesydd Green fod Cymry eraill, dan Anarawd o Wynedd, wedi bod mewn cynghrair â "
        "Haesten. Roedd y farn honno, meddai, yn gwbl groes i’r dystiolaeth.[[cite:f26c-lloyd1-893]]",
        "Yn yr un flwyddyn roedd Asser o Dyddewi yn ysgrifennu ei fuchedd Alffred, a chofnododd fod Anarawd bellach yn sefyll wrth ochr "
        "brenin Wessex ar yr un tir ag Æthelred o Fersia, arweinydd y Saeson yn Buttington.[[cite:pk-anarawd-dwb]]",
        "## O Gaer i Gymru",
        "Ni adawodd y llu a ffodd o Buttington lonydd i Gymru yn hir. Wedi ei orymdaith at furiau adfeiliedig Caer, cliriodd y Mersiaid y "
        "wlad o’i chwmpas o bob cyflenwad bwyd, ac yn gynnar yn 894 gorfodwyd y Daniaid i ysbeilio Gogledd Cymru i lenwi eu "
        "stordai.[[cite:f26c-lloyd1-893]]",
        "Ar ddiwedd 895 daethant i’r gorllewin unwaith eto a gaeafu yn Quatbridge, heb fod ymhell o Bridgnorth. Yng ngwanwyn 896 "
        "ysbeiliasant Fersia a thiroedd Cymreig Brycheiniog, Gwent a Gwynllŵg.[[cite:f26c-lloyd1-893]]",
        "Yn haf 896 chwalodd y llu mawr o’r diwedd, a throdd y môr-ladron crwydrol unwaith eto at afon Seine.[[cite:f26c-lloyd1-893]]",
        "## Pedair blynedd o ryfel",
        "Cyfrifodd Lloyd bedair blynedd, o 892 hyd 896, pan ysgubodd y fyddin dan Haesten, a Daniaid o Ddeifr a Dwyrain Anglia yn ei "
        "rhengoedd, dde Prydain, a nododd mor fawr yw lle Cymru a’i gororau yn hanes ei symudiadau.[[cite:f26c-lloyd1-893]]",
        "Roedd rhywbeth yn ei thynnu tua’r gorllewin o hyd, efallai’r awydd i gyrraedd gwladfeydd y Daniaid yn Iwerddon. Bob tro y deuai, "
        "câi’r Cymry a’r teyrnasoedd Seisnig yn wynebu’r un gelyn.[[cite:f26c-lloyd1-893]]",
        "Yn Buttington, wedi lladdfa fawr, torrwyd y llu a’i yrru’n ôl i Essex. Pa Buttington bynnag ydoedd, ger y Trallwng neu ger "
        "Cas-gwent, cafodd gwŷr Cymru eu rhan yn y fuddugoliaeth honno, a safai eu brenhinoedd ymhlith arweinwyr yr ynys yn erbyn byddin "
        "fawr y Llychlynwyr dan Haesten.[[cite:f26c-lloyd1-893]][[cite:pk-anarawd-dwb]]"],
)

ADD["battle:aberffraw968"] = dict(
    en=["## The Principal Seat",
        "That honour was old even in 968, and J. E. Lloyd traced it back to the seventh century. The church of Llangadwaladr, about two "
        "miles from Aberffraw, claims Cadwaladr as its founder, and the tombstone of his grandfather Cadfan stands in the same church, so "
        "that Aberffraw seems already to have been the chief home of the royal family in their day.[[cite:f26c-lloyd1-aberffraw]]",
        "From then on Aberffraw, a cluster of dwellings on a little rise above the sands at the mouth of the Ffraw, was the eisteddfa "
        "arbennig, the principal seat, of Gwynedd, as the laws call it, and to hold it was to hold a dignity that no other title could "
        "give.[[cite:f26c-lloyd1-aberffraw]]",
        "There were other royal courts on the island, such as Cemais in Talybolion, but the name of Aberffraw stood above them "
        "all.[[cite:f26c-lloyd1-aberffraw]]",
        "## Found in the Ground",
        "For a long time no one could say where the royal hall had stood. Digging in 1973 and 1974, in 1979 and again in 1987 and 1988 "
        "found part of a rectangular enclosure with at least one rounded corner, its ditch recut at least once and followed for 70 "
        "metres.[[cite:ct-coflein-aberffraw]]",
        "It was first thought to be a Roman fort, with a radiocarbon date of about AD 27 to 387, but almost nothing Roman was found. "
        "Coflein now takes it for the probable site of the medieval llys, which was partly taken down in 1317, and two carved heads, "
        "perhaps of the thirteenth century, have come from the village. The traditional site, about 650 metres to the west-south-west, gave only remains of the 1700s.[[cite:ct-coflein-aberffraw]]",
        "## Prince of Aberffraw",
        "Gruffudd ap Cynan, who built great churches in the royal manors of Gwynedd, may have left his own mark here: Lloyd thought the "
        "Norman doorway of Aberffraw might well be a relic of his work.[[cite:f26c-lloyd2-gruffudd]]",
        "In the thirteenth century the name was still the proudest in Wales. From the spring of 1230 Llywelyn ab Iorwerth styled himself "
        "‘prince of Aberffraw and lord of Snowdon’, and the English government soon came to use the title too.[[cite:f26c-lloyd2-aberffraw]]",
        "Lloyd explained why. As holder of the principal seat, the prince of Aberffraw held himself to be the natural lord of the prince "
        "of Dinefwr, and the law of Gwynedd said that gold was paid as sarhaed to no one but the king of Aberffraw.[[cite:f26c-lloyd2-aberffraw]]",
        "So the little court by the Ffraw, laid waste in 968, outlived the raiders by centuries and became the title of Llywelyn the "
        "Great himself.[[cite:f26c-lloyd2-aberffraw]]"],
    cy=["## Yr eisteddfa arbennig",
        "Roedd yr anrhydedd honno’n hen hyd yn oed yn 968, ac olrheiniodd J. E. Lloyd hi’n ôl i’r seithfed ganrif. Mae eglwys "
        "Llangadwaladr, tua dwy filltir o Aberffraw, yn hawlio Cadwaladr yn sylfaenydd iddi, ac mae carreg fedd ei daid Cadfan yn yr un "
        "eglwys, fel yr ymddengys mai Aberffraw oedd prif gartref y teulu brenhinol eisoes yn eu dyddiau hwy.[[cite:f26c-lloyd1-aberffraw]]",
        "O hynny ymlaen Aberffraw, clwstwr o anheddau ar godiad bach uwchben y tywod yn aber Ffraw, oedd eisteddfa arbennig Gwynedd, fel y "
        "geilw’r cyfreithiau hi, a’i dal oedd dal urddas na allai’r un teitl arall ei rhoi.[[cite:f26c-lloyd1-aberffraw]]",
        "Roedd llysoedd brenhinol eraill ar yr ynys, fel Cemais yn Nhalybolion, ond safai enw Aberffraw uwchlaw pob un.[[cite:f26c-lloyd1-aberffraw]]",
        "## O’r ddaear",
        "Am amser hir ni allai neb ddweud ble safai’r neuadd frenhinol. Cafodd cloddio yn 1973 a 1974, yn 1979 ac eto yn 1987 a 1988 ran o "
        "gaeadle petryal ag o leiaf un gornel gron, ei ffos wedi’i hailgloddio o leiaf unwaith a’i dilyn am 70 metr.[[cite:ct-coflein-aberffraw]]",
        "Tybiwyd gyntaf mai caer Rufeinig ydoedd, â dyddiad radiocarbon o tua 27 hyd 387 OC, ond ni chafwyd bron dim Rhufeinig. Fe’i "
        "cymer Coflein bellach yn safle tebygol y llys canoloesol, a ddatgymalwyd yn rhannol yn 1317, a daeth dau ben cerfiedig, o’r "
        "drydedd ganrif ar ddeg efallai, o’r pentref. Ni roddodd y safle traddodiadol, tua 650 metr i’r gorllewin-dde-orllewin, ddim ond olion o’r 1700au.[[cite:ct-coflein-aberffraw]]",
        "## Tywysog Aberffraw",
        "Efallai i Ruffudd ap Cynan, a adeiladodd eglwysi mawr ym maenorau brenhinol Gwynedd, adael ei ôl ei hun yma: tybiai Lloyd y "
        "gallai drws Normanaidd Aberffraw fod yn weddill o’i waith.[[cite:f26c-lloyd2-gruffudd]]",
        "Yn y drydedd ganrif ar ddeg yr enw hwn oedd y balchaf yng Nghymru o hyd. O wanwyn 1230 galwai Llywelyn ab Iorwerth ei hun yn "
        "‘dywysog Aberffraw ac arglwydd Eryri’, a buan y dechreuodd llywodraeth Lloegr hefyd arfer y teitl.[[cite:f26c-lloyd2-aberffraw]]",
        "Esboniodd Lloyd pam. Fel deiliad yr eisteddfa arbennig, daliai tywysog Aberffraw mai ef oedd arglwydd naturiol tywysog Dinefwr, a "
        "dywedai cyfraith Gwynedd na thelid aur yn sarhaed i neb ond i frenin Aberffraw.[[cite:f26c-lloyd2-aberffraw]]",
        "Felly goroesodd y llys bach ger afon Ffraw, a anrheithiwyd yn 968, yr ysbeilwyr o ganrifoedd a dod yn deitl i Lywelyn Fawr "
        "ei hun.[[cite:f26c-lloyd2-aberffraw]]"],
)
