"""Gaer Fawr, Guilsfield, Powys: the great multivallate hill fort hidden in the oak woods of the Woodland Trust above the
Severn valley near Welshpool, where the bronze boar now in Amgueddfa Cymru was found. Place id "gaer-fawr-guilsfield",
so the page is place-gaer-fawr-guilsfield.html. Hillfort batch 3 (17 December 2026), writer c.

Sources read 17 Dec 2026 (prefix gfg-): Coflein (RCAHMW) records 306997 (the fort, L. Barker 2008), 407371 (the bronze
boar) and 405701 (the wood), read in the browser on Ifan's PC; Atlas of Hillforts record WA1347; Amgueddfa Cymru –
Museum Wales Collections Online, item 70.35H; Samuel Lewis, A Topographical Dictionary of Wales, vol. I, under Guilsfield;
Archaeologia Cambrensis 1856 (list of early British remains in Montgomeryshire), 1871 (E. L. Barnwell, Bronze Boar), 1879
(Welshpool meeting), 1921 (R. E. M. Wheeler, prehistoric chronology), 1965 (L. F. Chitty, the Guilsfield hoard);
Montgomeryshire Collections 39 (annual meeting 1918-1920), 41 (1930, the Bronze Age in Montgomeryshire), 42 (1932, a
sketch of Roman Powysland) and 54 (1955, lords of the manor); the Woodland Trust's page on Gaer Fawr Wood;
C. C. Babington, Archaeologia Cambrensis 1857 (Gaer Fawr and a supposed Roman road); J. E. Lloyd, A History of Wales
(1911), vol. I; Baring-Gould and Fisher, Lives of the British Saints, vol. I (1907), under Aelhaiarn.
The fort has never been excavated, and the page says so. Distances in miles; heights in metres and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/view/"
_COF = "https://coflein.gov.uk/en/site/"

CITES["gfg-coflein"] = src(
    "Coflein 306997", "Coflein 306997", "Gaer Fawr, Guilsfield (NPRN 306997)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW); Louise Barker, 25 June 2008",
    "Comisiwn Brenhinol Henebion Cymru (CBHC); Louise Barker, 25 Mehefin 2008",
    "A large multivallate Iron Age hillfort crowning the summit of a prominent hill overlooking the valley of the Severn, "
    "relatively unknown and hidden in woodland in the care of the Woodland Trust; roughly oval, some 5.8 ha in all, of "
    "which the main summit interior is 1.26 ha; ramparts up to 8 m high, mostly sculpted from the natural slopes, two "
    "lines deep on the east and up to five on the west; scattered stone on the slopes is all that remains of stonework "
    "that once topped them; two highly developed entrances at the north-east and south-west, with a smaller third on the "
    "west; an annexe on the south of about 0.37 ha; no internal structures visible, but a low bank runs north-west to "
    "south-east across the summit. At least two phases: an early summit fort of about 2.7 ha, then an extension to the "
    "west enclosing a terrace, when the gates were probably remodelled; the annexe added then or later, perhaps with the "
    "west gate; whether the dividing bank belongs to the fort or a later reuse remains to be seen. Detailed RCAHMW survey "
    "in 2007.",
    "Bryngaer fawr aml-glawdd o Oes yr Haearn yn coroni copa bryn amlwg uwchben dyffryn Hafren, gymharol anhysbys ac "
    "ynghudd mewn coedwig yng ngofal Coed Cadw; hirgrwn yn fras, rhyw 5.8 ha i gyd, a’r prif du mewn ar y copa’n 1.26 ha; "
    "rhagfuriau hyd at 8 m o uchder, wedi’u naddu gan mwyaf o’r llethrau naturiol, dwy linell ar y dwyrain a hyd at bump ar "
    "y gorllewin; cerrig gwasgaredig ar y llethrau yw’r cyfan sy’n weddill o’r gwaith cerrig a fu ar eu pen; dwy fynedfa "
    "ddatblygedig iawn yn y gogledd-ddwyrain a’r de-orllewin, a thrydedd lai ar y gorllewin; atodiad ar y de o tua 0.37 "
    "ha; dim adeiladau gweladwy y tu mewn, ond mae clawdd isel yn rhedeg o’r gogledd-orllewin i’r de-ddwyrain ar draws y "
    "copa. O leiaf ddau gyfnod: caer gynnar ar y copa o tua 2.7 ha, yna estyniad i’r gorllewin yn amgáu teras, pan "
    "ailwampiwyd y pyrth mae’n debyg; ychwanegwyd yr atodiad bryd hynny neu’n ddiweddarach, efallai gyda’r porth "
    "gorllewinol; mae’n aros i’w weld a yw’r clawdd rhannu’n perthyn i’r gaer neu i ailddefnydd diweddarach. Arolwg manwl "
    "gan CBHC yn 2007.",
    url=_COF + "306997")

CITES["gfg-babington"] = src(
    "Babington 1857", "Babington 1857", "On Gaer Fawr, and a supposed Roman road near Welshpool",
    "Charles C. Babington, Archaeologia Cambrensis, third series, vol. III (April 1857), pp. 149-151",
    "Charles C. Babington, Archaeologia Cambrensis, trydedd gyfres, cyf. III (Ebrill 1857), tt. 149-151",
    "Written after the Association's Welshpool meeting: Gaer Fawr 'a very fine example of the forts occupied by the early "
    "inhabitants of the country', enclosing the whole top of a lofty isolated hill; oblong; no bank on the south-east, "
    "only a slight terrace below a very precipitous slope; a broad ditch and bank below the rampart on the north-west, "
    "approaching the enclosure at the north-east to defend an entrance; the south-west entrance through two ranges of "
    "banks and ditches, its road traceable a short way curving south. The supposed Roman road: lanes from Waun-fach on "
    "the Vyrnwy by Street to Sarn Bridge near Guilsfield and by Trelidan Hall to Welshpool, wide and raised near "
    "Trelidan Cottage.",
    "Wedi cyfarfod y Gymdeithas yn y Trallwng: Gaer Fawr yn enghraifft wych iawn o gaerau trigolion cynnar y wlad, yn "
    "cwmpasu holl ben bryn uchel ar ei ben ei hun; hirsgwar; dim clawdd ar y de-ddwyrain, dim ond teras ysgafn islaw llethr "
    "serth iawn; ffos a chlawdd llydan islaw’r rhagfur ar y gogledd-orllewin, yn nesáu at y clostir yn y gogledd-ddwyrain "
    "i amddiffyn mynedfa; y fynedfa dde-orllewinol drwy ddwy res o gloddiau a ffosydd, a’i ffordd i’w holrhain am ychydig "
    "yn troi tua’r de. Y ffordd Rufeinig dybiedig: lonydd o’r Waun-fach ar Efyrnwy heibio i Street i Bont y Sarn ger "
    "Cegidfa a heibio i Neuadd Trelydan i’r Trallwng, yn llydan ac yn uchel ger Bwthyn Trelydan.",
    url="https://archive.org/details/sim_archaeologia-cambrensis_1857-04_3_10")

CITES["gfg-lloyd"] = src(
    "Lloyd 1911", "Lloyd 1911", "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I",
    "John Edward Lloyd (Longmans, Green and Co., 1911)", "John Edward Lloyd (Longmans, Green and Co., 1911)",
    "The commotes along the Severn: Ystrad Marchell lay around the church of Guilsfield, Welsh name Cegidfa (Hemlock "
    "Field); with Deuddwr and Llannerch Hudol its people fronted the Mercian villages on the western slopes of the Long "
    "Mountain and kept the fords of the Severn; Meifod, founded by Tysilio, held authority over daughter churches "
    "including Guilsfield; the Cistercian abbey of Ystrad Marchell.",
    "Y cymydau ar hyd Hafren: gorweddai Ystrad Marchell o amgylch eglwys Cegidfa; gyda Deuddwr a Llannerch Hudol roedd ei "
    "phobl yn wynebu pentrefi Mersia ar lethrau gorllewinol y Cefn Digoll ac yn cadw rhydau Hafren; roedd gan Feifod, a "
    "sefydlwyd gan Dysilio, awdurdod dros ferch-eglwysi gan gynnwys Cegidfa; abaty Sistersaidd Ystrad Marchell.",
    url="https://archive.org/details/historyofwalesfr01lloyuoft")

CITES["gfg-lloyd2"] = src(
    "Lloyd 1911, vol. II", "Lloyd 1911, cyf. II", "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II",
    "John Edward Lloyd (Longmans, Green and Co., 1911), p. 599", "John Edward Lloyd (Longmans, Green and Co., 1911), t. 599",
    "On 22 July 1170 a colony of Whitland was established in north Wales; the bounty of Owain Cyfeiliog provided a site in "
    "the commote of Ystrad Marchell, and the new abbey came to be known as that of Strata Marcella.",
    "Ar 22 Gorffennaf 1170 sefydlwyd cangen o Hendy-gwyn yng ngogledd Cymru; rhoddodd Owain Cyfeiliog safle yng nghwmwd "
    "Ystrad Marchell, a daeth yr abaty newydd i’w adnabod fel Strata Marcella.",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["gfg-lbs"] = src(
    "Baring-Gould and Fisher", "Baring-Gould a Fisher", "The Lives of the British Saints, vol. I",
    "Sabine Baring-Gould and John Fisher (Honourable Society of Cymmrodorion, 1907)",
    "Sabine Baring-Gould a John Fisher (Anrhydeddus Gymdeithas y Cymmrodorion, 1907)",
    "Under Aelhaiarn: his church in Cegidfa, 'the hemlock-field', in Powys, called Guilsfield in English, near "
    "Welshpool; a pupil of Saint Beuno; the calendar in Cotton Vespasian A. xiv gives the festival of 'Aelhaiarn of "
    "Cegidfa in Powys' as 2 November; at Guilsfield, a mile and a half from the church, a holy well in a secluded dell "
    "where a gathering still drank the water on Trinity Sunday.",
    "Dan Aelhaiarn: ei eglwys yng Nghegidfa ym Mhowys, ger y Trallwng; disgybl i Sant Beuno; mae’r calendr yn Cotton "
    "Vespasian A. xiv yn rhoi gŵyl ‘Aelhaiarn o Gegidfa ym Mhowys’ ar 2 Tachwedd; yng Nghegidfa, filltir a hanner o’r "
    "eglwys, ffynnon sanctaidd mewn pant diarffordd lle’r oedd pobl yn dal i yfed y dŵr ar Sul y Drindod.",
    url="https://archive.org/details/livesofbritishsa01bariuoft")

CITES["gfg-atlas"] = src(
    "Atlas of Hillforts WA1347", "Atlas of Hillforts WA1347", "Gaer Fawr, Guilsfield (record WA1347)",
    "Atlas of Hillforts of Britain and Ireland, University of Oxford",
    "Atlas Bryngaerau Prydain ac Iwerddon, Prifysgol Rhydychen",
    "Important contour hillfort at 219 m on the summit of a long hill overlooking the Guilsfield Brook where it meets the "
    "Severn; slopes moderate to strong on the north and west, steep on the south and east; possibly two phases, from "
    "1.25 ha to 2.7 ha; massive and complex defences with a high natural scarp along the whole interior, a rock-cut "
    "ditch and stony counterscarp on the north-west; an annexe on the north-east found by the RCAHMW survey of 2007; the "
    "south-west entrance a long inturned passage with an oblique approach, the north-east simpler with outworks; no "
    "dating evidence; a chance find of an Iron Age or Roman boar figurine from a helmet. Investigations: CPAT "
    "Montgomeryshire small enclosures project 1990-97; RCAHMW survey 2007; first shown on the Ordnance Survey map of "
    "1886; scheduled monument MG006.",
    "Bryngaer gyfuchlin bwysig ar 219 m ar gopa bryn hir uwchben nant Cegidfa lle mae’n cyrraedd Hafren; llethrau cymedrol "
    "i gryf ar y gogledd a’r gorllewin, serth ar y de a’r dwyrain; dau gyfnod efallai, o 1.25 ha i 2.7 ha; amddiffynfeydd "
    "anferth a chymhleth â llethr naturiol uchel ar hyd y tu mewn cyfan, ffos wedi’i thorri yn y graig a gwrthglawdd "
    "caregog ar y gogledd-orllewin; atodiad ar y gogledd-ddwyrain a gafwyd gan arolwg CBHC yn 2007; y fynedfa dde-orllewinol "
    "yn dramwyfa hir wedi’i throi i mewn â dynesiad ar osgo, yr un ogledd-ddwyreiniol yn symlach â gwaith allanol; dim "
    "tystiolaeth dyddio; darganfyddiad damweiniol o ffiguryn baedd o helmed, o Oes yr Haearn neu’r cyfnod Rhufeinig. "
    "Ymchwiliadau: prosiect clostiroedd bach Maldwyn CPAT 1990-97; arolwg CBHC 2007; ar fap yr Arolwg Ordnans gyntaf yn "
    "1886; heneb gofrestredig MG006.",
    url="https://hillforts.arch.ox.ac.uk/records/WA1347.html")

CITES["gfg-boar"] = src(
    "Coflein 407371; Museum Wales 70.35H", "Coflein 407371; Amgueddfa Cymru 70.35H",
    "Guilsfield Bronze Boar (NPRN 407371); Iron Age copper alloy helmet crest (item 70.35H)",
    "RCAHMW, Louise Barker, 3 February 2008; Amgueddfa Cymru – Museum Wales, Collections Online",
    "CBHC, Louise Barker, 3 Chwefror 2008; Amgueddfa Cymru, Casgliadau Ar-lein",
    "Coflein: a bronze boar figurine found near to or at Gaer Fawr hillfort at the beginning of the 19th century, of "
    "hollow bronze, 63 mm long; a deep incision along the full length of the belly suggests it was mounted, most likely "
    "as a helmet emblem; the style suggests an Iron Age date; sources Barnwell 1870 and 1871, Foster 1977 (BAR 39), RCAHMW "
    "Montgomeryshire Inventory 1911, no. 234. Museum Wales: ‘Figurine of a boar of a naturalistic style’, with a deep "
    "cast slot underneath from the legs to the jaw for mounting on a crest; site Gaer Fawr, Welshpool; found ‘some years "
    "before 1871’ according to the accession register; purchased 28 October 1970; length 63 mm, height 31 mm, weight "
    "57 g; copper alloy.",
    "Coflein: ffiguryn baedd efydd a gafwyd ger bryngaer Gaer Fawr neu arni ar ddechrau’r 19eg ganrif, o efydd gwag, 63 "
    "mm o hyd; mae hollt ddofn ar hyd y bol yn awgrymu iddo gael ei osod ar rywbeth, fel arwydd helmed yn fwyaf tebygol; "
    "mae’r arddull yn awgrymu Oes yr Haearn; ffynonellau Barnwell 1870 a 1871, Foster 1977 (BAR 39), Rhestr CBHC Sir "
    "Drefaldwyn 1911, rhif 234. Amgueddfa Cymru: ffiguryn baedd o arddull naturiolaidd, â slot dwfn wedi’i fwrw oddi tano "
    "o’r coesau i’r ên i’w osod ar grib; safle Gaer Fawr, y Trallwng; cafwyd ‘rai blynyddoedd cyn 1871’ yn ôl y gofrestr "
    "dderbyn; prynwyd 28 Hydref 1970; hyd 63 mm, uchder 31 mm, pwysau 57 g; aloi copr.",
    url="https://museum.wales/collections/online/object/3643ed5d-b09a-3bca-9e26-c839e04ff6dd/Iron-Age-copper-alloy-helmet-crest/")

CITES["gfg-barnwell"] = src(
    "Barnwell, Arch. Camb. 1871", "Barnwell, Arch. Camb. 1871", "Bronze Boar",
    "E. L. Barnwell, Archaeologia Cambrensis, Fourth Series, vol. II (1871), 163-167, Welsh Journals, National Library of Wales",
    "E. L. Barnwell, Archaeologia Cambrensis, Pedwaredd Gyfres, cyf. II (1871), 163-167, Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Whatever the character of the camp at Gaer-vawr, the little bronze ‘speaks too plainly for itself’, showing ‘a "
    "wonderful amount of fidelity and spirit’ like good Roman work, and the animal it shows would almost pass in a market "
    "of his own day; the Twentieth Legion left its boar emblem in stone on the Roman Wall; the boar was a badge of the "
    "Gauls long before the legion and appears on many Gaulish coins; because it is pierced lengthwise underneath, it "
    "seems to have surmounted a helmet rather than served as an ensign.",
    "Beth bynnag am natur y gwersyll yng Ngaer Fawr, mae’r efydd bach yn ‘siarad yn rhy blaen drosto’i hun’, gan ddangos "
    "ffyddlondeb ac ysbryd rhyfeddol fel gwaith Rhufeinig da, a byddai’r anifail a ddengys bron yn pasio mewn marchnad yn "
    "ei ddydd ef; gadawodd yr Ugeinfed Leng ei harwydd baedd mewn carreg ar y Mur Rhufeinig; roedd y baedd yn fathodyn i’r "
    "Galiaid ymhell cyn y lleng ac mae ar lawer o ddarnau arian Galaidd; gan ei fod wedi’i dyllu ar ei hyd oddi tano, "
    "ymddengys iddo fod ar ben helmed yn hytrach nag yn faner.",
    url=_WJ + "2919943/2999556/69")

CITES["gfg-wheeler"] = src(
    "Wheeler, Arch. Camb. 1921", "Wheeler, Arch. Camb. 1921", "Some problems of prehistoric chronology in Wales",
    "R. E. M. Wheeler, Archaeologia Cambrensis, Seventh Series, vol. I (1921), Welsh Journals, National Library of Wales",
    "R. E. M. Wheeler, Archaeologia Cambrensis, Seithfed Gyfres, cyf. I (1921), Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Among the few Early Iron Age objects then known from Wales: a bronze boar from the parish of Guilsfield, of the type "
    "used as amulets and helmet-crests throughout the Continental Early Iron Age (RCAHMW Montgomeryshire, no. 234).",
    "Ymhlith yr ychydig bethau o Oes yr Haearn Gynnar a wyddid o Gymru bryd hynny: baedd efydd o blwyf Cegidfa, o’r math a "
    "ddefnyddid yn swynoglau ac yn gribau helmed drwy Oes yr Haearn Gynnar y Cyfandir (CBHC Sir Drefaldwyn, rhif 234).",
    url=_WJ + "4718179/4729445/42")

CITES["gfg-lewis"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "A Topographical Dictionary of Wales, vol. I: Guilsfield",
    "Samuel Lewis (London, 1834), Internet Archive", "Samuel Lewis (Llundain, 1834), Internet Archive",
    "Guilsfield (Cegidva), 2¾ miles north of Welshpool, its Welsh name meaning ‘a place abounding with hemlock’; ‘On a "
    "high hill, called the Garva (Gaer Vawr), not far from the village, are vestiges of a Roman encampment; and beyond it "
    "a Roman road may be traced for nearly a mile, on the road to Pont-yscowryd. Several ornaments of gold, supposed to "
    "be relics of the Romans, have been found near this camp: one is in the shape of a wild boar, about two inches long "
    "and one high, which probably decorated a helmet, and is now in the possession of D. Mytton, Esq., M.D.’ The "
    "churchyard has twelve fine yews said to have been planted in the reign of William and Mary; the parish register "
    "begins in 1573.",
    "Cegidfa, 2¾ milltir i’r gogledd o’r Trallwng, a’i henw’n golygu ‘lle llawn cegid’; ar fryn uchel o’r enw Garva (Gaer "
    "Fawr), heb fod ymhell o’r pentref, mae olion gwersyll Rhufeinig, a thu hwnt iddo gellir olrhain ffordd Rufeinig am "
    "bron i filltir ar y ffordd i Bont-ysgawrhyd. Cafwyd sawl addurn aur, y tybid eu bod yn greiriau’r Rhufeiniaid, ger y "
    "gwersyll hwn: mae un ar ffurf baedd gwyllt, tua dwy fodfedd o hyd ac un o uchder, a addurnai helmed mae’n debyg, ac "
    "sydd ym meddiant D. Mytton, Ysw., M.D. Mae deuddeg ywen hardd yn y fynwent y dywedir eu plannu yn nheyrnasiad "
    "William a Mary; dechreua cofrestr y plwyf yn 1573.",
    url="https://archive.org/details/topographicaldic11lewi")

CITES["gfg-archcamb"] = src(
    "Arch. Camb. 1856, 1879", "Arch. Camb. 1856, 1879", "Early British remains in Wales (1856); Welshpool meeting report (1879)",
    "Archaeologia Cambrensis, Third Series no. VI (April 1856) and Fourth Series vol. X (October 1879), Welsh Journals",
    "Archaeologia Cambrensis, Trydedd Gyfres rhif VI (Ebrill 1856) a Phedwaredd Gyfres cyf. X (Hydref 1879), Cylchgronau Cymru",
    "1856: ‘Gaer fawr,—Strongly fortified station, on the hill, one mile north-north-east from Guilsfield.’ 1879: at the "
    "Association’s meeting at Welshpool ‘a small bronze boar, which had been found near Caerfawr, was also exhibited’, "
    "with the suggestion that it might be connected with the Twentieth Legion at Chester; Gaerfawr was named among the "
    "camps of the district.",
    "1856: ‘Gaer fawr,—Gorsaf gaerog gref, ar y bryn, filltir i’r gogledd-gogledd-ddwyrain o Gegidfa.’ 1879: yng nghyfarfod "
    "y Gymdeithas yn y Trallwng dangoswyd hefyd faedd efydd bach a gafwyd ger Gaer Fawr, gyda’r awgrym y gallai fod yn "
    "gysylltiedig â’r Ugeinfed Leng yng Nghaer; enwyd Gaer Fawr ymhlith gwersylloedd yr ardal.",
    url=_WJ + "2919943/3004022/107")

CITES["gfg-montcoll"] = src(
    "Montgomeryshire Collections", "Montgomeryshire Collections",
    "A sketch of Roman Powysland (vol. 42, 1932); Fifteenth and sixteenth century Lords of the Manor (vol. 54, 1955); "
    "The annual meeting, 1918-1920 (vol. 39)",
    "Powysland Club, Montgomeryshire Collections, Welsh Journals, National Library of Wales",
    "Clwb Powysland, Montgomeryshire Collections, Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
    "Vol. 42: among Roman objects found at native sites in Powys, ‘the bronze boar, probably of Roman date, from the "
    "Gaer-fawr, near Guilsfield’. Vol. 54: Edward Lloyd ap David Lloyd of the deeds of 1528 and 1536 lived at Gaerfawr in "
    "the township of Varchoel in Guilsfield; there were two properties named Gaerfawr in Varchoel, and the one north of "
    "the ancient camp from which the name comes belonged in the 18th century to the Pryce family; David Lloyd ap Griffith "
    "of Gaerfawr married Joyce, daughter of Edward, Lord Dudley. Vol. 39: at the annual meeting Mr Owen spoke of the "
    "danger of damage to ‘Gaerfawr, a very fine British Camp just outside the Borough at Guilsfield’ from timber felling, "
    "and wrote to the timber merchant asking for the greatest care.",
    "Cyf. 42: ymhlith pethau Rhufeinig a gafwyd ar safleoedd brodorol ym Mhowys, ‘y baedd efydd, o’r cyfnod Rhufeinig mae’n "
    "debyg, o Gaer Fawr ger Cegidfa’. Cyf. 54: roedd Edward Lloyd ap David Lloyd, o weithredoedd 1528 a 1536, yn byw yng "
    "Ngaer Fawr yn nhreflan Farchwel yng Nghegidfa; roedd dau eiddo o’r enw Gaer Fawr yn Farchwel, a’r un i’r gogledd o’r "
    "hen wersyll y daw’r enw ohono’n eiddo i deulu Pryce yn y 18fed ganrif; priododd David Lloyd ap Griffith o Gaer Fawr "
    "â Joyce, merch Edward, Arglwydd Dudley. Cyf. 39: yn y cyfarfod blynyddol soniodd Mr Owen am y perygl o ddifrod i Gaer "
    "Fawr, ‘gwersyll Prydeinig gwych iawn ychydig y tu allan i’r Fwrdeistref yng Nghegidfa’, gan dorri coed, ac "
    "ysgrifennodd at y masnachwr coed yn gofyn am y gofal mwyaf.",
    url=_WJ + "1264487/1265984/131")

CITES["gfg-hoard"] = src(
    "Chitty, Arch. Camb. 1965; Mont. Coll. 1930", "Chitty, Arch. Camb. 1965; Mont. Coll. 1930",
    "Irish bronze axes assigned to the Guilsfield hoard; The Bronze Age in Montgomeryshire",
    "Lily F. Chitty, Archaeologia Cambrensis 114 (1965); Montgomeryshire Collections 41 (1930); Welsh Journals",
    "Lily F. Chitty, Archaeologia Cambrensis 114 (1965); Montgomeryshire Collections 41 (1930); Cylchgronau Cymru",
    "The Guilsfield Hoard, ‘one of the most important discoveries of bronze implements ever made in the British Isles’, "
    "was found in October 1862 by labourers digging a trench for a drain in a field in the township of Tir y Mynach near "
    "Crowther’s Camp, Guilsfield; a Late Bronze Age hoard of axes, palstaves, spearheads, swords and scabbard fittings, "
    "described by E. L. Barnwell in 1864; the Earl of Powis gave seven pieces to Shrewsbury Museum in 1862 and later lent "
    "the hoard to the National Museum of Wales.",
    "Cafwyd Celc Cegidfa, ‘un o’r darganfyddiadau pwysicaf o offer efydd a wnaed erioed yn Ynysoedd Prydain’, ym mis Hydref "
    "1862 gan labrwyr yn cloddio ffos ar gyfer draen mewn cae yn nhreflan Tir y Mynach ger Crowther’s Camp, Cegidfa; celc "
    "o ddiwedd Oes yr Efydd o fwyeill, palstafau, pennau gwaywffyn, cleddyfau a darnau gwain, a ddisgrifiwyd gan E. L. "
    "Barnwell yn 1864; rhoddodd Iarll Powis saith darn i Amgueddfa Amwythig yn 1862 ac yn ddiweddarach rhoi benthyg y "
    "celc i Amgueddfa Genedlaethol Cymru.",
    url=_WJ + "4718179/4744556/127")

CITES["gfg-wood"] = src(
    "Coflein 405701; Woodland Trust", "Coflein 405701; Coed Cadw", "Gaer Fawr Wood, Guilsfield (NPRN 405701); Gaer Fawr Wood",
    "RCAHMW, D. K. Leighton, 26 January 2007; the Woodland Trust",
    "CBHC, D. K. Leighton, 26 Ionawr 2007; Coed Cadw",
    "Coflein: woodland on and around the fort, owned by the Woodland Trust, with widespread oak coppice stools from early "
    "management; once called in the plural ‘Gaer Fawr Woods’ and made up of at least four compartments; the two southern "
    "ones were planted with conifers by the first Ordnance Survey map of 1884, the northern half left unplanted; by the "
    "1953 map the conifers had been cleared to open deciduous woodland, while the northern half remains well-preserved "
    "coppice, mostly oak. Woodland Trust: 30.04 ha (74.23 acres) on a hill just north of Guilsfield (Cegidfa) near "
    "Welshpool, mostly oak, with bluebells in spring; a network of paths leads up to the Iron Age fort on the summit; an "
    "information board, seats (some by local artists) and a small car park; the views are best before the trees are in "
    "full leaf.",
    "Coflein: coedwig ar y gaer ac o’i chwmpas, yn eiddo i Goed Cadw, â bonion prysgoed derw niferus o reoli cynnar; a elwid "
    "gynt yn lluosog yn ‘Gaer Fawr Woods’ ac a oedd yn bedair rhan o leiaf; plannwyd y ddwy ddeheuol â chonwydd erbyn map "
    "cyntaf yr Arolwg Ordnans yn 1884, a gadawyd yr hanner gogleddol heb ei blannu; erbyn map 1953 roedd y conwydd wedi’u "
    "clirio’n goedwig gollddail agored, tra bo’r hanner gogleddol yn brysgoed wedi’i gadw’n dda, derw gan mwyaf. Coed "
    "Cadw: 30.04 ha (74.23 erw) ar fryn ychydig i’r gogledd o Gegidfa ger y Trallwng, derw gan mwyaf, â chlychau’r gog yn "
    "y gwanwyn; mae rhwydwaith o lwybrau’n arwain i fyny at gaer Oes yr Haearn ar y copa; bwrdd gwybodaeth, seddau (rhai "
    "gan artistiaid lleol) a maes parcio bach; mae’r golygfeydd orau cyn i’r coed ddeilio’n llawn.",
    url="https://www.woodlandtrust.org.uk/visiting-woods/woods/gaer-fawr-wood/")

LONG["gaer-fawr-guilsfield"] = dict(
    en=[
        "Gaer Fawr, the great fort, crowns a long wooded hill just north of Guilsfield, about three miles from Welshpool, "
        "looking out over the valley of the Severn. It is one of the great border hill forts of Powys, with ramparts up to 8 "
        "metres (26 feet) high and as many as five lines deep, yet it is among the least known, because the whole fort lies "
        "hidden in an oak wood now cared for by the Woodland Trust. From somewhere on or near this hill came one of the finest "
        "small treasures of early Wales: a bronze boar that once stood on the crest of a warrior’s helmet.[[cite:gfg-coflein,gfg-wood,gfg-boar]]",
        "|| Where | Guilsfield (Cegidfa), near Welshpool, Powys[[cite:gfg-coflein]]",
        "|| Height | 219 metres (about 720 feet) above the sea[[cite:gfg-atlas]]",
        "|| The fort | About 5.8 hectares (14 acres) in all; summit interior 1.26 hectares[[cite:gfg-coflein]]",
        "|| Ramparts | Up to 8 metres high, two lines on the east and up to five on the west[[cite:gfg-coflein]]",
        "|| Famous find | A bronze boar from a helmet crest, now in Amgueddfa Cymru – Museum Wales[[cite:gfg-boar]]",
        "|| Today | Gaer Fawr Wood, 74 acres of the Woodland Trust; scheduled ancient monument MG006[[cite:gfg-wood,gfg-atlas]]",
        "## A Hill Above the Severn",
        "Gaer Fawr stands on the summit of a long hill that runs from south-west to north-east. Below it the Guilsfield Brook "
        "winds down to join the Severn, and across the broad valley lie the hills of the English border. The slopes are "
        "moderate on the north and west and steep on the south and east, and the builders used them to the full. In 1856 the "
        "Cambrian Archaeological Association listed it simply as a ‘strongly fortified station, on the hill, one mile "
        "north-north-east from Guilsfield’.[[cite:gfg-atlas,gfg-coflein,gfg-archcamb]]",
        "The parish takes its Welsh name, Cegidfa, from cegid, the hemlock; Samuel Lewis wrote in 1834 that it meant ‘a "
        "place abounding with hemlock’. The village lies two and three-quarter miles north of Welshpool, in the old "
        "Montgomeryshire heartland of Powys, close to the court of the princes at Mathrafal and to the great fort on the "
        "Breiddin.[[cite:gfg-lewis]]",
        "-> place-mathrafal.html | Mathrafal, the court of the princes of Powys",
        "-> place-breiddin.html | The Breiddin",
        "## What Does the Fort Look Like?",
        "The fort is roughly oval and covers some 5.8 hectares, about fourteen acres, of which the main space on the summit "
        "is 1.26 hectares. Its defences are remarkably well kept. The ramparts were mostly carved out of the natural slopes "
        "of the hill, steepened and banked into great terraces up to 8 metres high. On the east, where the hill is steepest, "
        "there are two lines; on the west there are as many as five. Along the north-west a ditch was cut into the rock, "
        "with a stony counterscarp bank beyond it. Scattered stones on the slopes are all that is left of the walls that once "
        "stood on top of the ramparts.[[cite:gfg-coflein,gfg-atlas]]",
        "There are two main gates, one at each end of the hill, and both are elaborate. The south-western gate is approached "
        "at a slant and leads into a long passage between inturned ramparts, so that anyone coming in had to walk a long way "
        "under the walls. The north-eastern gate is simpler but guarded by outworks. A smaller third gate opens on the west. "
        "On the south an annexe, closed by a bank and ditch, takes in a triangle of ground of about 0.37 hectares, nearly an "
        "acre, and the Royal Commission’s survey found another annexe on the north-east.[[cite:gfg-coflein,gfg-atlas]]",
        "No houses show on the surface inside, but a low bank runs from north-west to south-east right across the summit, "
        "dividing it in two. It is quite unlike the other earthworks of the fort, and whether it was made while the fort was "
        "in use or belongs to a later reuse of the hilltop is still unknown.[[cite:gfg-coflein]]",
        "The inner fort on the summit is long and narrow, following the crest of the hill: about 260 yards from north-east "
        "to south-west and only some 70 yards across. A high natural scarp runs along its whole length, and the builders "
        "added to it a doubled scarp on the south-east. There is no spring inside the defences; the nearest water is the "
        "Guilsfield Brook, a little under half a mile below the fort. The Atlas of Hillforts warns that the archaeology is "
        "slowly being lost to the wood, and that the interior, once open, is now taken over by scrub and undergrowth.[[cite:gfg-atlas]]",
        "## A Fort That Grew",
        "In 2007 Louise Barker and the Royal Commission made a detailed survey of the fort. They found that "
        "Gaer Fawr was built in at least two stages. The first fort covered the summit, about 2.7 hectares inside its "
        "defences. Later it was enlarged to the west, taking in a terrace below the main summit, and its "
        "gateways were probably remodelled at that time. Then, or later still, the southern annexe was added, "
        "with changes to the defences around it and perhaps the making of the western gate.[[cite:gfg-coflein]]",
        "Gaer Fawr is typical of the large, developed hill forts of the border country, the forts of the Severn valley and "
        "the Marches that were enlarged and strengthened over many generations. It has never been excavated, so there is "
        "no dating evidence from the fort itself. The Clwyd-Powys Archaeological Trust studied it in its project on the "
        "smaller enclosures of Montgomeryshire between 1990 and 1997, and the Ordnance Survey first marked it on its map of "
        "1886.[[cite:gfg-coflein,gfg-atlas]]",
        "-> place-llanymynech-hill.html | Llanymynech Hill",
        "## The Bronze Boar",
        "Gaer Fawr’s most famous possession is a small bronze boar. Samuel Lewis described it in 1834. Near the camp, he "
        "wrote, ‘several ornaments of gold, supposed to be relics of the Romans, have been found’, and ‘one is in the shape "
        "of a wild boar, about two inches long and one high, which probably decorated a helmet’. It was then in the hands of "
        "Dr D. Mytton of Guilsfield. Lewis took it for gold; in truth it is bronze.[[cite:gfg-lewis,gfg-boar]]",
        "The boar is cast hollow in copper alloy, 63 millimetres (about two and a half inches) long, 31 millimetres high, and "
        "weighs 57 grams. It is modelled naturally and with great life: a bristling wild boar standing on its four legs. "
        "Underneath, from its legs to its jaw, runs a deep slot made when it was cast, so that it could be fitted onto a "
        "projecting crest. Amgueddfa Cymru – Museum Wales bought it in October 1970, and it is catalogued there as an Iron "
        "Age helmet crest from Gaer Fawr.[[cite:gfg-boar]]",
        "In 1871 the Reverend E. L. Barnwell wrote about the figure in Archaeologia Cambrensis. He found in it ‘a wonderful "
        "amount of fidelity and spirit’, and noted that the animal it showed would almost pass muster in a market of his own "
        "day. Because it was pierced along its underside, he judged that it had surmounted a helmet rather than served as a "
        "standard. He knew that the Twentieth Legion, based at Chester, used the boar as its emblem, and he also knew that "
        "the boar was a badge of the peoples of Gaul long before that legion existed, struck on many of their coins.[[cite:gfg-barnwell]]",
        "The boar was shown again in 1879, when the Cambrian Archaeological Association met at Welshpool, with the suggestion "
        "that it might belong to a soldier of that legion. Half a century later Mortimer Wheeler set it among the few Early "
        "Iron Age objects then known from Wales, of a type used for amulets and helmet crests across Iron Age Europe. Today "
        "the Royal Commission and the Museum both judge from its style that it is of the Iron Age, the crest of a helmet "
        "worn by one of the Britons of the Severn valley.[[cite:gfg-archcamb,gfg-wheeler,gfg-boar]]",
        "A piece of metalwork as fine as this, made to crown a warrior’s helmet, speaks of people of rank among those who "
        "held the fort and the valley below it.[[cite:gfg-boar]]",
        "## The Roman Road and the Roman Question",
        "To the antiquaries of the nineteenth century Gaer Fawr was a Roman camp. Lewis called the earthworks ‘vestiges of "
        "a Roman encampment’, and wrote that beyond them ‘a Roman road may be traced for nearly a mile, on the road to "
        "Pont-yscowryd’. In 1932 the Montgomeryshire Collections still counted the boar among the Roman objects found at "
        "native sites in Powys. The modern surveys read the fort as a hill fort of the Britons of the Iron Age, built long "
        "before the legions came to the Severn.[[cite:gfg-lewis,gfg-montcoll,gfg-coflein]]",
        "-> story-wales-against-rome.html | Wales against Rome",
        "## Charles Babington’s Visit",
        "The fullest early account of the fort was written after the Cambrian Archaeological Association met at Welshpool. "
        "Charles C. Babington went north from the town to look for a Roman road that he had heard of at the meeting, and to "
        "examine the hill fort. He called Gaer Fawr ‘a very fine example of the forts occupied by the early inhabitants of "
        "the country’, and his description appeared in Archaeologia Cambrensis in April 1857.[[cite:gfg-babington]]",
        "He found that the fort took in the whole top of a lofty, isolated hill, oblong in shape. The south-eastern side had "
        "no bank, only a slight terrace a little below the edge of a very steep slope. The north-western side was "
        "strengthened by a broad ditch and bank set below the main rampart. At the north-eastern end this outer line came in "
        "close to the main enclosure to help guard a gate that opened onto a steep slope, and which was probably reached by "
        "a road running close under the ramparts. The south-western gate passed through two ranges of banks and ditches, "
        "and he could trace its road for a short way, curving south, before it was lost in the thick woods of the "
        "hillside.[[cite:gfg-babington]]",
        "The supposed Roman road ran as a line of lanes far below the south-western end of the fort, straight from Waun-fach "
        "on the Vyrnwy, past a place named Street, to Sarn Bridge near Guilsfield, and on by Trelydan Hall to Welshpool. "
        "Babington weighed the evidence fairly: only the road’s straight course, its age and the two names Street and Sarn "
        "spoke for Rome, until near Trelydan Cottage, where the lane ran wide and raised along a hilltop in the manner of "
        "Roman roads. He ended by saying that every observer had a duty to add his notes to the common stock, so that a "
        "full picture of the country in early times could one day be drawn.[[cite:gfg-babington]]",
        "## Bronze Age Treasure Nearby",
        "The country around Guilsfield was rich long before the fort. In October 1862 labourers digging a trench for a drain "
        "in a field in the township of Tir y Mynach, near Crowther’s Camp, came upon a great hoard of bronze: axes, "
        "palstaves, spearheads, swords and fittings from scabbards, buried in the late Bronze Age. It was described in 1930 "
        "as one of the most important finds of bronze implements ever made in the British Isles. The Earl of Powis gave "
        "seven pieces to Shrewsbury Museum in the year it was found, and later lent the hoard to the National Museum of "
        "Wales. The Guilsfield Hoard shows that the Severn valley was a land of skilled smiths and well-armed men in the "
        "centuries before Gaer Fawr’s ramparts rose.[[cite:gfg-hoard]]",
        "## Cegidfa in the Age of the Saints and Princes",
        "After the hill forts, the land below Gaer Fawr became one of the small commotes that lined the Severn in the "
        "kingdom of Powys. Ystrad Marchell lay around the church of Guilsfield, and its people, with their neighbours of "
        "Deuddwr and Llannerch Hudol, faced the villages of Mercia on the western slopes of the Long Mountain. As keepers of "
        "the fords of the Severn, they lived on the front line of the border wars. The church of Guilsfield was one of the "
        "daughter churches of Meifod, the mother church of Powys founded by Tysilio.[[cite:gfg-lloyd]]",
        "The church at Cegidfa was founded by Saint Aelhaearn, a disciple of Saint Beuno, in the seventh century, and a "
        "medieval calendar keeps his feast as that of ‘Aelhaiarn of Cegidfa in Powys’. A holy well lies a mile and a half "
        "from the church, in a secluded dell, where people still gathered to drink the water on Trinity Sunday in the early "
        "twentieth century. The name of the commote lives on in the Cistercian abbey of Ystrad Marchell, Strata Marcella, "
        "founded in 1170 by Owain Cyfeiliog, prince of Powys, beside the Severn.[[cite:gfg-lbs,gfg-lloyd,gfg-lloyd2]]",
        "-> person-aelhaearn.html | Saint Aelhaearn",
        "-> person-tysilio.html | Saint Tysilio",
        "-> place-strata-marcella.html | Strata Marcella Abbey",
        "## The Lords of Gaerfawr",
        "The fort gave its name to the farms below it. In the fifteenth and sixteenth centuries Gaerfawr in the township of "
        "Varchoel was the home of a gentry family of Powys. Edward Lloyd ap David Lloyd, named in deeds of 1528 and 1536, "
        "lived there, and David Lloyd ap Griffith of Gaerfawr married Joyce, daughter of Edward, Lord Dudley. There came to "
        "be two houses called Gaerfawr in Varchoel, and the one north of the ancient camp belonged in the eighteenth century "
        "to the Pryce family.[[cite:gfg-montcoll]]",
        "## The Wood on the Fort",
        "For centuries the hill has been woodland. The Royal Commission found old oak coppice stools all over it, the mark of "
        "woods cut again and again for poles and fuel. The wood was once known in the plural as Gaer Fawr Woods and divided "
        "into at least four parts. By 1884 the two southern parts had been planted with conifers, and by 1953 these had been "
        "cleared to open broadleaved wood. The northern half is still well-kept oak coppice.[[cite:gfg-wood]]",
        "The wood has had its defenders. At the annual meeting of the Powysland Club in the years after the First World War, "
        "Mr Owen warned of the danger of damage to ‘Gaerfawr, a very fine British Camp just outside the Borough at "
        "Guilsfield’ from timber felling, and wrote to the timber merchant asking him to take the greatest care. Today the "
        "Woodland Trust owns 74 acres of the hill, mostly oak with a fine show of bluebells in spring, and a network of paths "
        "leads up to the fort on the summit, with an information board and seats, some made by local artists. The views "
        "from the top are best before the trees come into full leaf.[[cite:gfg-montcoll,gfg-wood]]",
        "-> place-powis.html | Powis Castle, Welshpool",
        "-> place-domen-castell-welshpool.html | Domen Castell, Welshpool",
        "Gaer Fawr keeps its secrets under the oaks. Its great terraced ramparts, its winding gates and its two building "
        "phases show a community of the Britons of the Severn valley that grew in numbers and strength over many "
        "generations, and its bronze boar shows the pride of the warriors who held it. The fort has never been dug, but its "
        "earthworks still stand over Guilsfield and the Severn, the great fort that gave its name to the hill, the farms and "
        "the wood.[[cite:gfg-coflein,gfg-boar,gfg-wood]]",
        "-> story-hillforts.html | The Hillforts of Wales",
    ],
    cy=[
        "Mae Gaer Fawr yn coroni bryn hir coediog ychydig i’r gogledd o Gegidfa, tua thair milltir o’r Trallwng, yn edrych "
        "allan dros ddyffryn Hafren. Mae’n un o fryngaerau mawr y gororau ym Mhowys, â rhagfuriau hyd at 8 metr (26 troedfedd) "
        "o uchder a hyd at bum llinell o ddyfnder, ac eto mae ymhlith y lleiaf adnabyddus, gan fod y gaer gyfan ynghudd mewn "
        "coedwig dderw yng ngofal Coed Cadw heddiw. O rywle ar y bryn hwn neu gerllaw y daeth un o drysorau bach gorau Cymru "
        "gynnar: baedd efydd a safai unwaith ar grib helmed rhyfelwr.[[cite:gfg-coflein,gfg-wood,gfg-boar]]",
        "|| Ble | Cegidfa, ger y Trallwng, Powys[[cite:gfg-coflein]]",
        "|| Uchder | 219 metr (tua 720 troedfedd) uwch y môr[[cite:gfg-atlas]]",
        "|| Y gaer | Tua 5.8 hectar (14 erw) i gyd; y tu mewn ar y copa 1.26 hectar[[cite:gfg-coflein]]",
        "|| Rhagfuriau | Hyd at 8 metr o uchder, dwy linell ar y dwyrain a hyd at bump ar y gorllewin[[cite:gfg-coflein]]",
        "|| Darganfyddiad enwog | Baedd efydd o grib helmed, yn Amgueddfa Cymru heddiw[[cite:gfg-boar]]",
        "|| Heddiw | Coedwig Gaer Fawr, 74 erw o eiddo Coed Cadw; heneb gofrestredig MG006[[cite:gfg-wood,gfg-atlas]]",
        "## Bryn Uwchben Hafren",
        "Saif Gaer Fawr ar gopa bryn hir sy’n rhedeg o’r de-orllewin i’r gogledd-ddwyrain. Islaw iddo mae nant Cegidfa’n "
        "ymdroelli i lawr i ymuno â Hafren, ac ar draws y dyffryn llydan mae bryniau’r ffin. Mae’r llethrau’n gymedrol ar y "
        "gogledd a’r gorllewin ac yn serth ar y de a’r dwyrain, a defnyddiodd yr adeiladwyr hwy i’r eithaf. Yn 1856 rhestrodd "
        "Cymdeithas Hynafiaethau Cymru hi’n syml fel ‘gorsaf gaerog gref, ar y bryn, filltir i’r gogledd-gogledd-ddwyrain o "
        "Gegidfa’.[[cite:gfg-atlas,gfg-coflein,gfg-archcamb]]",
        "Daw enw Cymraeg y plwyf, Cegidfa, o cegid, y planhigyn; ysgrifennodd Samuel Lewis yn 1834 ei fod yn golygu ‘lle llawn "
        "cegid’. Saif y pentref ddwy filltir a thri chwarter i’r gogledd o’r Trallwng, yng nghalon hen Sir Drefaldwyn ym "
        "Mhowys, yn agos at lys y tywysogion ym Mathrafal ac at y gaer fawr ar y Breiddin.[[cite:gfg-lewis]]",
        "-> place-mathrafal.html | Mathrafal, llys tywysogion Powys",
        "-> place-breiddin.html | Y Breiddin",
        "## Sut Olwg Sydd ar y Gaer?",
        "Mae’r gaer yn hirgrwn yn fras ac yn cwmpasu rhyw 5.8 hectar, tua phedair erw ar ddeg, a’r prif le ar y copa’n 1.26 "
        "hectar. Mae ei hamddiffynfeydd wedi’u cadw’n rhyfeddol. Naddwyd y rhagfuriau gan mwyaf o lethrau naturiol y bryn, "
        "wedi’u serthu a’u bancio’n derasau mawr hyd at 8 metr o uchder. Ar y dwyrain, lle mae’r bryn serthaf, mae dwy linell; "
        "ar y gorllewin mae cymaint â phump. Ar hyd y gogledd-orllewin torrwyd ffos yn y graig, â gwrthglawdd caregog y tu "
        "hwnt iddi. Cerrig gwasgaredig ar y llethrau yw’r cyfan sydd ar ôl o’r muriau a safai unwaith ar ben y rhagfuriau.[[cite:gfg-coflein,gfg-atlas]]",
        "Mae dau brif borth, un ym mhob pen i’r bryn, a’r ddau’n gywrain. Deuir at y porth de-orllewinol ar osgo ac mae’n "
        "arwain i dramwyfa hir rhwng rhagfuriau wedi’u troi i mewn, fel y bu’n rhaid i bawb a ddeuai i mewn gerdded ymhell dan "
        "y muriau. Mae’r porth gogledd-ddwyreiniol yn symlach ond wedi’i warchod gan waith allanol. Mae trydydd porth llai’n "
        "agor ar y gorllewin. Ar y de mae atodiad, wedi’i gau gan glawdd a ffos, yn cynnwys triongl o dir o tua 0.37 hectar, "
        "bron i erw, a chafodd arolwg y Comisiwn Brenhinol atodiad arall ar y gogledd-ddwyrain.[[cite:gfg-coflein,gfg-atlas]]",
        "Nid oes tai i’w gweld ar yr wyneb y tu mewn, ond mae clawdd isel yn rhedeg o’r gogledd-orllewin i’r de-ddwyrain yn "
        "syth ar draws y copa, gan ei rannu’n ddau. Mae’n dra gwahanol i waith pridd arall y gaer, ac ni wyddys eto ai tra oedd "
        "y gaer yn cael ei defnyddio y’i gwnaed neu a yw’n perthyn i ailddefnydd diweddarach o’r copa.[[cite:gfg-coflein]]",
        "Mae’r gaer fewnol ar y copa’n hir a chul, gan ddilyn crib y bryn: tua 260 llath o’r gogledd-ddwyrain i’r "
        "de-orllewin a dim ond rhyw 70 llath ar draws. Mae llethr naturiol uchel yn rhedeg ar ei hyd i gyd, ac ychwanegodd yr "
        "adeiladwyr ati lethr dwbl ar y de-ddwyrain. Nid oes ffynnon o fewn yr amddiffynfeydd; nant Cegidfa, ychydig dan hanner "
        "milltir islaw’r gaer, yw’r dŵr agosaf. Mae Atlas of Hillforts yn rhybuddio bod yr archaeoleg yn cael ei cholli’n araf "
        "i’r goedwig, a bod y tu mewn, a fu unwaith yn agored, bellach dan brysgwydd a thyfiant.[[cite:gfg-atlas]]",
        "## Caer a Dyfodd",
        "Yn 2007 gwnaeth Louise Barker a’r Comisiwn Brenhinol arolwg manwl o’r gaer. Cawsant i Gaer Fawr "
        "gael ei chodi mewn o leiaf ddau gam. Cwmpasai’r gaer gyntaf y copa, tua 2.7 hectar o fewn ei hamddiffynfeydd. Yn "
        "ddiweddarach fe’i helaethwyd i’r gorllewin, gan gynnwys teras islaw’r prif gopa, ac ailwampiwyd ei "
        "phyrth bryd hynny mae’n debyg. Yna, neu’n ddiweddarach fyth, ychwanegwyd yr atodiad "
        "deheuol, â newidiadau i’r amddiffynfeydd o’i amgylch ac efallai gwneud y porth gorllewinol.[[cite:gfg-coflein]]",
        "Mae Gaer Fawr yn nodweddiadol o fryngaerau mawr, datblygedig gwlad y gororau, caerau dyffryn Hafren a’r Mers a "
        "helaethwyd ac a gryfhawyd dros genedlaethau lawer. Ni chafodd ei chloddio erioed, felly nid oes tystiolaeth dyddio o’r "
        "gaer ei hun. Astudiodd Ymddiriedolaeth Archaeolegol Clwyd-Powys hi yn ei phrosiect ar glostiroedd llai Sir Drefaldwyn "
        "rhwng 1990 a 1997, a marciodd yr Arolwg Ordnans hi gyntaf ar ei fap yn 1886.[[cite:gfg-coflein,gfg-atlas]]",
        "-> place-llanymynech-hill.html | Bryn Llanymynech",
        "## Y Baedd Efydd",
        "Trysor enwocaf Gaer Fawr yw baedd efydd bach. Disgrifiodd Samuel Lewis ef yn 1834. Ger y gwersyll, meddai, cafwyd sawl "
        "addurn aur y tybid eu bod yn greiriau’r Rhufeiniaid, ac roedd un ar ffurf baedd gwyllt, tua dwy fodfedd o hyd ac un o "
        "uchder, a addurnai helmed mae’n debyg. Roedd bryd hynny yn nwylo’r Dr D. Mytton, Cegidfa. Credai Lewis "
        "mai aur ydoedd; efydd yw mewn gwirionedd.[[cite:gfg-lewis,gfg-boar]]",
        "Mae’r baedd wedi’i fwrw’n wag mewn aloi copr, 63 milimetr (tua dwy fodfedd a hanner) o hyd, 31 milimetr o uchder, ac "
        "yn pwyso 57 gram. Mae wedi’i lunio’n naturiol ac yn llawn bywyd: baedd gwyllt gwrychog yn sefyll ar ei bedair coes. "
        "Oddi tano, o’i goesau i’w ên, mae slot dwfn a wnaed wrth ei fwrw, fel y gellid ei osod ar grib. Prynodd Amgueddfa "
        "Cymru ef ym mis Hydref 1970, ac fe’i catalogir yno fel crib helmed o Oes yr Haearn o Gaer Fawr.[[cite:gfg-boar]]",
        "Yn 1871 ysgrifennodd y Parchedig E. L. Barnwell am y ffiguryn yn Archaeologia Cambrensis. Gwelodd ynddo ffyddlondeb "
        "ac ysbryd rhyfeddol, a nododd y byddai’r anifail a ddangosai bron yn pasio mewn marchnad yn ei ddydd ef. Gan ei fod "
        "wedi’i dyllu ar hyd ei waelod, barnodd iddo fod ar ben helmed yn hytrach nag yn faner. Gwyddai fod yr Ugeinfed Leng, "
        "a leolid yng Nghaer, yn defnyddio’r baedd yn arwydd, a gwyddai hefyd fod y baedd yn fathodyn i bobloedd Gâl ymhell "
        "cyn i’r lleng honno fodoli, wedi’i daro ar lawer o’u darnau arian.[[cite:gfg-barnwell]]",
        "Dangoswyd y baedd eto yn 1879, pan gyfarfu Cymdeithas Hynafiaethau Cymru yn y Trallwng, gyda’r awgrym y gallai "
        "berthyn i filwr o’r lleng honno. Hanner canrif yn ddiweddarach gosododd Mortimer Wheeler ef ymhlith yr ychydig bethau "
        "o Oes yr Haearn Gynnar a wyddid o Gymru bryd hynny, o fath a ddefnyddid yn swynoglau ac yn gribau helmed ar draws "
        "Ewrop Oes yr Haearn. Heddiw mae’r Comisiwn Brenhinol a’r Amgueddfa ill dau’n barnu o’i arddull ei fod o Oes yr "
        "Haearn, crib helmed a wisgid gan un o Frythoniaid dyffryn Hafren.[[cite:gfg-archcamb,gfg-wheeler,gfg-boar]]",
        "Mae darn o waith metel mor gain â hwn, a wnaed i goroni helmed rhyfelwr, yn sôn am bobl o statws ymhlith y rhai a "
        "ddaliai’r gaer a’r dyffryn islaw iddi.[[cite:gfg-boar]]",
        "## Y Ffordd Rufeinig a’r Cwestiwn Rhufeinig",
        "I hynafiaethwyr y bedwaredd ganrif ar bymtheg gwersyll Rhufeinig oedd Gaer Fawr. Galwodd Lewis y gwaith pridd yn "
        "olion gwersyll Rhufeinig, ac ysgrifennu y gellid olrhain ffordd Rufeinig y tu hwnt iddo am bron i filltir ar y ffordd "
        "i Bont-ysgawrhyd. Yn 1932 roedd Montgomeryshire Collections yn dal i gyfrif y baedd ymhlith y pethau Rhufeinig a "
        "gafwyd ar safleoedd brodorol ym Mhowys. Mae’r arolygon modern yn darllen y gaer fel bryngaer Brythoniaid Oes yr "
        "Haearn, a godwyd ymhell cyn i’r llengoedd ddod at Hafren.[[cite:gfg-lewis,gfg-montcoll,gfg-coflein]]",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain",
        "## Ymweliad Charles Babington",
        "Ysgrifennwyd yr hanes cynnar llawnaf am y gaer wedi i Gymdeithas Hynafiaethau Cymru gyfarfod yn y Trallwng. Aeth "
        "Charles C. Babington i’r gogledd o’r dref i chwilio am ffordd Rufeinig y clywsai amdani yn y cyfarfod, ac i archwilio’r "
        "fryngaer. Galwodd Gaer Fawr yn enghraifft wych iawn o’r caerau a ddelid gan drigolion cynnar y wlad, ac "
        "ymddangosodd ei ddisgrifiad yn Archaeologia Cambrensis ym mis Ebrill 1857.[[cite:gfg-babington]]",
        "Gwelodd fod y gaer yn cwmpasu holl ben bryn uchel ar ei ben ei hun, a’i ffurf yn hirsgwar. Nid oedd clawdd ar yr ochr "
        "dde-ddwyreiniol, dim ond teras ysgafn ychydig islaw ymyl llethr serth iawn. Cryfhawyd yr ochr ogledd-orllewinol gan "
        "ffos a chlawdd llydan islaw’r prif ragfur. Yn y pen gogledd-ddwyreiniol deuai’r llinell allanol hon yn agos at y prif "
        "glostir i helpu i warchod porth a agorai ar lethr serth, ac y cyrhaeddid ef mae’n debyg gan ffordd yn rhedeg yn agos "
        "dan y rhagfuriau. Âi’r porth de-orllewinol drwy ddwy res o gloddiau a ffosydd, a gallai olrhain ei ffordd am ychydig "
        "bellter, yn troi tua’r de, cyn ei cholli yng nghoed trwchus llethr y bryn.[[cite:gfg-babington]]",
        "Rhedai’r ffordd Rufeinig dybiedig fel cyfres o lonydd ymhell islaw pen de-orllewinol y gaer, yn syth o’r Waun-fach ar "
        "Efyrnwy, heibio i le o’r enw Street, i Bont y Sarn ger Cegidfa, ac ymlaen heibio i Neuadd Trelydan i’r Trallwng. "
        "Pwysodd Babington y dystiolaeth yn deg: dim ond cwrs syth y ffordd, ei hoed a’r ddau enw Street a Sarn a siaradai dros "
        "Rufain, nes dod yn agos at Fwthyn Trelydan, lle rhedai’r lôn yn llydan ac yn uchel ar hyd pen bryn yn null ffyrdd "
        "Rhufeinig. Gorffennodd drwy ddweud bod dyletswydd ar bob sylwedydd i ychwanegu ei nodiadau at y stôr gyffredin, fel y "
        "gellid un dydd dynnu darlun llawn o’r wlad yn yr hen amser.[[cite:gfg-babington]]",
        "## Trysor o Oes yr Efydd Gerllaw",
        "Roedd y wlad o amgylch Cegidfa’n gyfoethog ymhell cyn y gaer. Ym mis Hydref 1862 daeth labrwyr a gloddiai ffos ar "
        "gyfer draen mewn cae yn nhreflan Tir y Mynach, ger Crowther’s Camp, ar gelc mawr o efydd: bwyeill, palstafau, pennau "
        "gwaywffyn, cleddyfau a darnau o weiniau, a gladdwyd ar ddiwedd Oes yr Efydd. Fe’i disgrifiwyd yn 1930 fel un o’r "
        "darganfyddiadau pwysicaf o offer efydd a wnaed erioed yn Ynysoedd Prydain. Rhoddodd Iarll Powis saith darn i Amgueddfa "
        "Amwythig yn y flwyddyn y’i cafwyd, ac yn ddiweddarach rhoi benthyg y celc i Amgueddfa Genedlaethol Cymru. Mae Celc "
        "Cegidfa’n dangos bod dyffryn Hafren yn wlad gofaint medrus a dynion arfog yn y canrifoedd cyn i ragfuriau Gaer Fawr "
        "godi.[[cite:gfg-hoard]]",
        "## Cegidfa yn Oes y Saint a’r Tywysogion",
        "Ar ôl oes y bryngaerau daeth y tir islaw Gaer Fawr yn un o’r cymydau bach a oedd ar hyd Hafren yn nheyrnas Powys. "
        "Gorweddai Ystrad Marchell o amgylch eglwys Cegidfa, ac roedd ei phobl, gyda’u cymdogion yn Neuddwr a Llannerch Hudol, "
        "yn wynebu pentrefi Mersia ar lethrau gorllewinol y Cefn Digoll. Fel ceidwaid rhydau Hafren, roeddent yn byw ar reng "
        "flaen rhyfeloedd y ffin. Roedd eglwys Cegidfa’n un o ferch-eglwysi Meifod, mam-eglwys Powys a sefydlwyd gan "
        "Dysilio.[[cite:gfg-lloyd]]",
        "Sefydlwyd yr eglwys yng Nghegidfa gan Sant Aelhaearn, disgybl i Sant Beuno, yn y seithfed ganrif, ac mae calendr "
        "canoloesol yn cadw ei ŵyl fel gŵyl ‘Aelhaiarn o Gegidfa ym Mhowys’. Mae ffynnon sanctaidd filltir a hanner o’r eglwys, "
        "mewn pant diarffordd, lle’r oedd pobl yn dal i ymgasglu i yfed y dŵr ar Sul y Drindod yn nechrau’r ugeinfed ganrif. "
        "Mae enw’r cwmwd yn byw yn abaty Sistersaidd Ystrad Marchell, Strata Marcella, a sefydlwyd yn 1170 gan Owain Cyfeiliog, "
        "tywysog Powys, ar lan Hafren.[[cite:gfg-lbs,gfg-lloyd,gfg-lloyd2]]",
        "-> person-aelhaearn.html | Sant Aelhaearn",
        "-> person-tysilio.html | Sant Tysilio",
        "-> place-strata-marcella.html | Abaty Ystrad Marchell",
        "## Arglwyddi Gaer Fawr",
        "Rhoddodd y gaer ei henw i’r ffermydd islaw iddi. Yn y bymthegfed a’r unfed ganrif ar bymtheg Gaer Fawr yn nhreflan "
        "Farchwel oedd cartref teulu bonedd o Bowys. Roedd Edward Lloyd ap David Lloyd, a enwir mewn gweithredoedd o 1528 a "
        "1536, yn byw yno, a phriododd David Lloyd ap Griffith o Gaer Fawr â Joyce, merch Edward, Arglwydd Dudley. Daeth dau "
        "dŷ o’r enw Gaer Fawr i fod yn Farchwel, a’r un i’r gogledd o’r hen wersyll yn eiddo i deulu Pryce yn y ddeunawfed "
        "ganrif.[[cite:gfg-montcoll]]",
        "## Y Goedwig ar y Gaer",
        "Am ganrifoedd bu’r bryn yn goedwig. Cafodd y Comisiwn Brenhinol hen fonion prysgoed derw drosto i gyd, ôl coed a "
        "dorrwyd dro ar ôl tro am bolion a thanwydd. Gelwid y goedwig gynt yn lluosog yn Gaer Fawr Woods ac roedd yn bedair "
        "rhan o leiaf. Erbyn 1884 roedd y ddwy ran ddeheuol wedi’u plannu â chonwydd, ac erbyn 1953 roedd y rhain wedi’u "
        "clirio’n goedwig lydanddail agored. Mae’r hanner gogleddol yn brysgoed derw wedi’i gadw’n dda o hyd.[[cite:gfg-wood]]",
        "Bu gan y goedwig ei hamddiffynwyr. Yng nghyfarfod blynyddol Clwb Powysland yn y blynyddoedd wedi’r Rhyfel Byd Cyntaf, "
        "rhybuddiodd Mr Owen am y perygl o ddifrod i Gaer Fawr, ‘gwersyll Prydeinig gwych iawn ychydig y tu allan i’r "
        "Fwrdeistref yng Nghegidfa’, gan dorri coed, ac ysgrifennodd at y masnachwr coed yn gofyn iddo gymryd y gofal mwyaf. "
        "Heddiw mae Coed Cadw’n berchen ar 74 erw o’r bryn, derw gan mwyaf â sioe hardd o glychau’r gog yn y gwanwyn, ac mae "
        "rhwydwaith o lwybrau’n arwain i fyny at y gaer ar y copa, â bwrdd gwybodaeth a seddau, rhai wedi’u gwneud gan "
        "artistiaid lleol. Mae’r golygfeydd o’r copa orau cyn i’r coed ddeilio’n llawn.[[cite:gfg-montcoll,gfg-wood]]",
        "-> place-powis.html | Castell Powis, y Trallwng",
        "-> place-domen-castell-welshpool.html | Domen Castell, y Trallwng",
        "Mae Gaer Fawr yn cadw’i chyfrinachau dan y derw. Mae ei rhagfuriau terasog mawr, ei phyrth troellog a’i dau gyfnod "
        "adeiladu’n dangos cymuned o Frythoniaid dyffryn Hafren a dyfodd o ran nifer a nerth dros genedlaethau lawer, ac mae "
        "ei baedd efydd yn dangos balchder y rhyfelwyr a’i daliai. Ni chloddiwyd y gaer erioed, ond mae ei gwaith pridd yn dal "
        "i sefyll uwchben Cegidfa a Hafren, y gaer fawr a roddodd ei henw i’r bryn, y ffermydd a’r goedwig.[[cite:gfg-coflein,gfg-boar,gfg-wood]]",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
