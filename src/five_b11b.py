"""Five-minute top-ups, batch b11b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online",
          "Samuel Lewis, A Topographical Dictionary of Wales (1849), British History Online")
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"

_c("f11b-dwb-blanche", ("DWB", "Y Bywgraffiadur"),
   "Parry, Blanche (1507/8–1590), Chief Gentlewoman of Queen Elizabeth’s Privy Chamber", _DWB,
   ("Her grandparents Miles ap Harry and Joan Stradling, whose stained-glass windows with their nineteen children were "
    "moved from Bacton to Atcham in 1811, when a window to Blanche was put up there; her father Henry Myles, three times "
    "sheriff of Herefordshire and steward of Dore Abbey; the kinship of the Parrys with the Cecils of Allt-yr-ynys, near "
    "Bacton; the poems of Guto’r Glyn, Gwilym Tew, Howel Dafi, Huw Cae Llwyd and Lewys Morgannwg to her family; a painting "
    "at Kassel that probably shows her at the centre of the court; Sir Edward Stradling’s tract on the Norman conquest of "
    "Glamorgan, which she handed to David Powel, who printed it in his Historie and called her ‘a singular well willer and "
    "furtherer of the weale publike’ of Wales; the evidence that she may have helped pay for printing the Welsh Bible of "
    "1588; the Vaughans, Morgans of Gwent, Ewyas and Ystradyw, Powells of Penbeddel, Whitneys and Knollys who married into the family, and its links through the Devereux family with the Earl of Leicester and Sir James Croft, Comptroller of the Queen’s Household; her altar cloth at Bacton made from a court dress; her tomb effigy in St Margaret’s, Westminster.",
    "Ei thaid a’i nain Miles ap Harri a Joan Stradling, y symudwyd eu ffenestri lliw gyda’u pedwar ar bymtheg o blant o "
    "Bacton i Atcham yn 1811, pan godwyd ffenestr i Blanche yno; ei thad Henry Myles, siryf Henffordd dair gwaith a "
    "stiward Abaty Dore; perthynas y Parryaid â Cecilaid Allt-yr-ynys ger Bacton; cerddi Guto’r Glyn, Gwilym Tew, Howel "
    "Dafi, Huw Cae Llwyd a Lewys Morgannwg i’w theulu; llun yn Kassel sy’n ei dangos, fwy na thebyg, yng nghanol y llys; "
    "traethawd Syr Edward Stradling ar oresgyniad Normanaidd Morgannwg, a roddodd hi i David Powel, a’i hargraffodd yn ei "
    "Historie a’i galw’n ‘a singular well willer and furtherer of the weale publike’ Cymru; yr arwyddion iddi helpu i dalu "
    "am argraffu Beibl Cymraeg 1588; y Fychaniaid, Morganiaid Gwent, Euas ac Ystradyw, Poweliaid Penbedw, y Whitneys a’r Knollys a briododd i’r teulu, a’i gysylltiad drwy deulu Devereux ag Iarll Leicester a Syr James Croft, Rheolwr Teulu’r Frenhines; ei lliain allor yn Bacton o wisg llys; ei delw ar ei bedd yn St Margaret’s, "
    "Westminster."),
   "https://biography.wales/article/s7-PARR-BLA-1508")

_c("f11b-lewis-bettws", ("Lewis 1849", "Lewis 1849"), "Bettws (Bettws Cedewain), in A Topographical Dictionary of Wales",
   _LEWIS,
   ("Castell Dôl-y-Vorwyn stands on a lofty hill with a wide prospect of the Vale of Severn; the garrison, in want of water, "
    "surrendered to the Earl of Lincoln and Roger Mortimer, and in 1278 Mortimer had a grant of it from Edward I with the "
    "castles of Cedewain and Kerry; it was about fifty yards long and twenty-five wide, built of the small rag-stone of the neighbourhood, with deep trenches cut in the "
    "solid rock on its more open sides, and only part of the north wall and some of the inside remained, and a wooded dingle round its foot, where a small stream rises and runs nearly a "
    "mile to the Severn; a brass pot, an earthen jug and other relics dug from the ruins were kept at Gregynog; Pen-y-gaer, "
    "an old camp with a triple trench, lies half a mile north-west of the village; there was a mineral spring in the "
    "township of Dolforwyn.",
    "Saif Castell Dôl-y-Forwyn ar fryn uchel â golwg eang dros Ddyffryn Hafren; ildiodd y garsiwn, o eisiau dŵr, i Iarll "
    "Lincoln a Roger Mortimer, ac yn 1278 cafodd Mortimer ef gan Edward I gyda chestyll Cedewain a Cheri; roedd tua hanner can llath o hyd a phum llath ar hugain o led, wedi’i godi o "
    "gerrig mân y fro, gyda ffosydd wedi’u torri yn y graig ar ei ochrau mwyaf agored, a dim ond rhan o’r mur gogleddol a pheth o’r tu mewn ar ôl, a phant coediog o amgylch ei droed, "
    "lle mae nant fach yn tarddu ac yn rhedeg bron filltir i Hafren; cadwyd crochan pres, jwg pridd a chreiriau eraill a "
    "gloddiwyd o’r adfeilion yng Ngregynog; mae Pen-y-gaer, hen wersyll â thair ffos, hanner milltir i’r gogledd-orllewin "
    "o’r pentref; roedd ffynnon fwynol yn nhrefgordd Dolforwyn."),
   _BHO + "pp81-88")

_c("f11b-lewis-tenby", ("Lewis 1849", "Lewis 1849"), "Tenby (Dynbych-y-Pyscod), in A Topographical Dictionary of Wales",
   _LEWIS,
   ("Soon after the Flemings settled under Henry I the harbour was much improved, and for many years a large part of the "
    "people worked in the woollen trade those settlers brought; later Maelgwn and Hywel took the "
    "town when its garrison was weak; William Marshal repaired the castle, and the church was rebuilt in 1250 by Warren de "
    "Mountchensy; St Mary’s has a tower and spire 152 feet high and is richer in monuments than any church in south Wales "
    "but the two cathedrals, among them those of the merchants John and Thomas White, of whose family Griffith White was "
    "mayor when Henry, Earl of Richmond, sailed from Tenby and was later given a lease of the crown lands near the town; "
    "Elizabeth I had the walls restored against the Armada, and her initials and the date 1588 are still visible; in the "
    "Civil War the town was stormed in 1644 and besieged again for Parliament, when it held out for five days; the harbour, dry at low water and sheltered by the castle hill and an old curving pier, "
    "the daily fish market, poultry and fish sent to Bristol by steamer, the two miles of sands and the shells of the "
    "shore.",
    "Yn fuan wedi i’r Ffleminiaid ymsefydlu dan Harri I gwellhawyd yr harbwr yn fawr, ac am flynyddoedd lawer gweithiai "
    "rhan fawr o’r bobl yn y fasnach wlân a ddaeth gyda’r ymsefydlwyr hynny; wedi hynny cipiodd "
    "Maelgwn a Hywel y dref pan oedd ei garsiwn yn wan; atgyweiriodd William Marshal y castell, ac ailgodwyd yr eglwys yn "
    "1250 gan Warren de Mountchensy; mae gan y Santes Fair dŵr a meindwr 152 troedfedd o uchder, a mwy o gofebion nag "
    "unrhyw eglwys yn ne Cymru ond y ddwy eglwys gadeiriol, yn eu plith rai’r marsiandïwyr John a Thomas White, ac o’u "
    "teulu hwy roedd Griffith White yn faer pan hwyliodd Harri, Iarll Richmond, o’r dref, ac a gafodd wedyn brydles ar "
    "diroedd y goron gerllaw; adferodd Elisabeth I y muriau rhag yr Armada, ac mae ei llythrennau a’r dyddiad 1588 i’w "
    "gweld o hyd; yn y Rhyfel Cartref stormiwyd y dref yn 1644 a’i gwarchae eto dros y Senedd, pan ddaliodd am bum niwrnod; yr "
    "harbwr, yn sych ar drai ac yng nghysgod bryn y castell a hen bier crwm, y farchnad bysgod ddyddiol, dofednod a physgod i Fryste ar y stemar, y ddwy filltir o draeth a chregyn y lan."),
   _BHO + "pp384-396")

_c("f11b-mw-caradogcup", ("Amgueddfa Cymru", "Amgueddfa Cymru"), "Crystal Palace Challenge Trophy",
   ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
   ("The trophy was the first prize of an international choral contest at the Crystal Palace in 1872 and 1873; the South "
    "Wales Choral Union, the Côr Mawr of about 460 voices from industrial south Wales, won it both times under Caradog, "
    "and the contest was then given up; it is known as Caradog’s Cup, was a prize at the National Brass Bands Festival "
    "from 1900 to 1938, and marks the start of Wales’s fame as the Land of Song.",
    "Y tlws oedd prif wobr cystadleuaeth gorawl ryngwladol yn y Palas Grisial yn 1872 a 1873; enillodd Undeb Corawl De "
    "Cymru, y Côr Mawr o ryw 460 o leisiau o dde diwydiannol Cymru, ef y ddwy waith dan Garadog, ac yna rhoddwyd y gorau "
    "i’r gystadleuaeth; fe’i gelwir yn Gwpan Caradog, bu’n wobr yng Ngŵyl Genedlaethol y Bandiau Pres rhwng 1900 a 1938, "
    "ac mae’n nodi dechrau enw Cymru fel Gwlad y Gân."),
   "https://museum.wales/collections/online/object/38cd1cd6-fd7a-314d-9c92-4dbe3dc7ee45/Crystal-Palace-Challenge-Trophy")

_c("f11b-rct-victoria", ("RCT heritage trail", "Llwybr treftadaeth RhCT"), "Victoria Square, Aberdare",
   ("Rhondda Cynon Taf County Borough Council, heritage trail", "Cyngor Bwrdeistref Sirol Rhondda Cynon Taf, llwybr treftadaeth"),
   ("Caradog led the Côr Mawr to victory at the Crystal Palace in 1872 and 1873; his statue in Victoria Square, paid for "
    "by public subscription and made by Sir W. Goscombe John, was unveiled by Lord Aberdare on Saturday 10 July 1920 before "
    "crowds that brought the town to a standstill in poor weather; Madame Williams-Penn sang the Welsh national anthem, and "
    "the crowd went on to an overflowing Palladium for speeches by Lord Aberdare and Alderman Hopkin Morgan; the square was first called Commercial Place and was renamed for Queen Victoria’s jubilee; the Black Lion Hotel was the base of the Aberdare Union Friendly Society from at least 1811 and the town’s first post office.",
    "Arweiniodd Caradog y Côr Mawr i fuddugoliaeth yn y Palas Grisial yn 1872 a 1873; dadorchuddiwyd ei gerflun ar Sgwâr "
    "Victoria, a dalwyd amdano drwy danysgrifiad cyhoeddus ac a wnaed gan Syr W. Goscombe John, gan yr Arglwydd Aberdâr "
    "ddydd Sadwrn 10 Gorffennaf 1920 o flaen tyrfa a ddaeth â’r dref i stop er gwaethaf y tywydd gwael; canodd Madame "
    "Williams-Penn yr anthem genedlaethol, ac aeth y dorf ymlaen i’r Palladium gorlawn i wrando ar areithiau’r Arglwydd Aberdâr a’r Henadur Hopkin Morgan; Commercial Place oedd enw cyntaf y sgwâr, a newidiwyd ef ar gyfer jiwbilî’r Frenhines Victoria; bu Gwesty’r Llew Du yn gartref i Gymdeithas Gyfeillgar Undeb Aberdâr o 1811 o leiaf ac yn swyddfa bost gyntaf y dref."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/cynon/victoria_square.html")

_c("f11b-rct-plaque", ("RCT Council", "Cyngor RhCT"), "A Blue Plaque for Caradog (July 2023)",
   ("Rhondda Cynon Taf County Borough Council, press release", "Cyngor Bwrdeistref Sirol Rhondda Cynon Taf, datganiad i’r wasg"),
   ("A blue plaque to Caradog was unveiled on Courthouse Street, Pontypridd, where he spent his last years; he was one of "
    "the most successful choir conductors at the National Eisteddfodau of his day; primary schools are named after him, "
    "and his victories, the council said, gave Wales the name of the Land of Song.",
    "Dadorchuddiwyd plac glas i Garadog ar Stryd y Llys, Pontypridd, lle treuliodd ei flynyddoedd olaf; roedd ymhlith "
    "arweinyddion corau mwyaf llwyddiannus Eisteddfodau Cenedlaethol ei oes; mae ysgolion cynradd wedi’u henwi ar ei ôl, "
    "a’i fuddugoliaethau, meddai’r cyngor, a roddodd i Gymru’r enw Gwlad y Gân."),
   "https://www.rctcbc.gov.uk/EN/Newsroom/PressReleases/2023/July/ABluePlaqueforCaradog.aspx")

_c("f11b-dwb-gjones", ("DWB", "Y Bywgraffiadur"), "Jones, Griffith (1683–1761), cleric and educational reformer", _DWB,
   ("He was curate at Laugharne in 1709, where he was also master of an S.P.C.K. school founded by Sir John Philipps and John Pember, and rector of Llandeilo Abercywyn from 3 July 1711; in 1713 he was a candidate before the S.P.C.K. to go as schoolmaster and missionary to Tranquebar in India, but "
    "declined; in 1718 he toured Wales, England and Scotland preaching with Sir John Philipps, and in 1720 married "
    "Margaret Philipps; by 1731 the S.P.C.K. schools in Wales had stopped growing; in 1737 there were 37 circulating "
    "schools with 2,400 scholars, and the report Welch Piety for 1761 counted 3,495 schools and over 158,000 scholars in "
    "twenty-five years; the schoolmasters were trained by him at Llanddowror.",
    "Bu’n gurad yn Nhalacharn yn 1709, lle roedd hefyd yn athro ysgol S.P.C.K. a sefydlwyd gan Syr John Philipps a John Pember, ac yn rheithor Llandeilo Abercywyn o 3 Gorffennaf 1711; yn 1713 bu’n ymgeisydd gerbron yr S.P.C.K. i fynd yn athro ac yn genhadwr i Tranquebar yn India, ond gwrthododd; yn "
    "1718 teithiodd Gymru, Lloegr a’r Alban yn pregethu gyda Syr John Philipps, ac yn 1720 priododd Margaret Philipps; "
    "erbyn 1731 roedd ysgolion yr S.P.C.K. yng Nghymru wedi peidio â thyfu; yn 1737 roedd 37 o ysgolion cylchynol gyda "
    "2,400 o ddisgyblion, a chyfrifodd adroddiad Welch Piety am 1761 3,495 o ysgolion a thros 158,000 o ddisgyblion mewn "
    "pum mlynedd ar hugain; ef a hyfforddai’r athrawon yn Llanddowror."),
   "https://biography.wales/article/s-JONE-GRI-1683")

_c("f11b-lewis-llandowror", ("Lewis 1849", "Lewis 1849"), "Llandowror, in A Topographical Dictionary of Wales", _LEWIS,
   ("392 people; Lewis took the name to come from its place between two waters, the brook Hirwaun and the Taf; the Taf here full of salmon and trout and navigable for boats at high tide; one of the finest building-"
    "stone quarries in the county; a new road of 1830 avoided the steep Llandowror Hill; David Lloyd of Woodhouse left £40 "
    "in 1711 to teach four or five children in a day school; Griffith Jones was rector for forty-five years and was buried "
    "in the church, where Bridget Bevan put up a tablet to him, and at her own wish she was buried by his side in 1779; "
    "she left £10,000 for the schools, which after twenty years at law had grown to more than £30,000; in 1849 twenty-"
    "seven of the schools were circulating in south Wales and ten in north Wales.",
    "392 o drigolion; tybiai Lewis fod yr enw’n dod o’i safle rhwng dau ddŵr, nant Hirwaun ac afon Taf; afon Taf yma’n llawn eogiaid a brithyll ac yn fordwyol i gychod ar y penllanw; un o chwareli cerrig "
    "adeiladu gorau’r sir; ffordd newydd yn 1830 yn osgoi Rhiw serth Llanddowror; gadawodd David Lloyd o Woodhouse £40 yn "
    "1711 i ddysgu pedwar neu bump o blant mewn ysgol ddyddiol; bu Griffith Jones yn rheithor am bum mlynedd a deugain ac "
    "fe’i claddwyd yn yr eglwys, lle gosododd Bridget Bevan lechen iddo, ac yn ôl ei dymuniad ei hun fe’i claddwyd hithau "
    "wrth ei ochr yn 1779; gadawodd £10,000 i’r ysgolion, a dyfodd wedi ugain mlynedd o gyfraith i dros £30,000; yn 1849 "
    "roedd saith ar hugain o’r ysgolion yn cylchynu yn y de a deg yn y gogledd."),
   _BHO + "pp536-559")

_c("f11b-lewis-harmon", ("Lewis 1849", "Lewis 1849"), "Harmon (St.), in A Topographical Dictionary of Wales", _LEWIS,
   ("A parish three miles north-north-east of Rhayader with 920 people, named from St Garmon, or Germanus, to whom its "
    "church is dedicated; on the Wye, which parts it from Cwmteuddwr; about 10,000 acres in three townships, Kennarth, "
    "Clâs-Garmon and Bwnneiaid; the lands only partly enclosed and only a portion under the plough; slate quarried; crossed by the high road from Rhayader to Llanidloes.",
    "Plwyf dair milltir i’r gogledd-ogledd-ddwyrain o Raeadr â 920 o drigolion, a enwyd ar ôl Sant Garmon, neu Germanus, "
    "y cysegrwyd ei eglwys iddo; ar afon Gwy, sy’n ei wahanu oddi wrth Gwmteuddwr; tua 10,000 erw mewn tair trefgordd, "
    "Kennarth, Clâs-Garmon a Bwnneiaid; dim ond rhan o’r tir wedi’i gau a rhan yn unig dan yr aradr; cloddid llechi; croesir ef gan y ffordd fawr o Raeadr i Lanidloes."),
   _BHO + "pp396-411")

_c("f11b-lewis-llanelltyd", ("Lewis 1849", "Lewis 1849"), "Llanelltyd, in A Topographical Dictionary of Wales", _LEWIS,
   ("504 people; the parish stretches nearly five miles from the church, with fine meadow and arable land; on the east bank of the Mawddach near where the Wnion joins it; an Act of 1809 enclosed 4,164 acres of "
    "common; the remains of Cymmer Abbey stand nearly opposite the church across the river; the falls of Rhaiadr Ddu lie "
    "three and a half miles off near the road to Trawsfynydd; the chief houses are Hengwrt and Dôl-uwch-Eogrŷd, built by "
    "one of the Nanney family of Nannau, with the stone ‘Non Domus Dominum, sed Dominus Domum’ moved to its new front; "
    "the Mawddach is navigable for vessels of up to twenty tons as far as Maesygarnedd, a quarter of a mile from the "
    "village.",
    "504 o drigolion; ymestyn y plwyf bron bum milltir o’r eglwys, gyda thir gwair a thir âr da; ar lan ddwyreiniol y Fawddach ger y man lle mae’r Wnion yn ymuno â hi; caeodd Deddf 1809 4,164 erw o "
    "dir comin; saif olion Abaty Cymer bron gyferbyn â’r eglwys dros yr afon; mae Rhaeadr Ddu dair milltir a hanner i "
    "ffwrdd ger y ffordd i Drawsfynydd; y prif dai yw Hengwrt a Dôl-uwch-Eogrŷd, a godwyd gan un o deulu Nanney o Nannau, "
    "a symudwyd y garreg ‘Non Domus Dominum, sed Dominus Domum’ i’w ffrynt newydd; mae’r Fawddach yn fordwyol i longau hyd "
    "at ugain tunnell cyn belled â Maesygarnedd, chwarter milltir o’r pentref."),
   _BHO + "pp1-14")

_c("f11b-dwb-rvaughan", ("DWB", "Y Bywgraffiadur"), "Vaughan, Robert (1592?–1667), antiquary, collector of the Hengwrt library",
   _DWB,
   ("Born at Gwengraig, Dolgellau, about 1592; Rhys and Siôn Cain, he said, were his tutors in genealogy; the catalogue he made of his library survives as NLW MS 9095B; his mother Margaret was the daughter of Edward Owen of Hengwrt in the parish "
    "of Llanelltyd, and he settled at Hengwrt; he corresponded with Rhys and Siôn Cain, Dr John Davies of Mallwyd, John "
    "Jones of Gellilyfdy, whose manuscripts he gained in 1658, John Selden and Archbishop James Ussher; his library at "
    "Hengwrt is the finest collection of Welsh manuscripts ever gathered by one person; it passed to Peniarth in 1859, and "
    "Sir John Williams’s purchase of the Hengwrt-Peniarth library in 1905 helped decide that the National Library of Wales "
    "would stand at Aberystwyth; he translated Brut y Tywysogion into English and published British Antiquities Revived "
    "in 1662; his son Howell Vaughan was of Vanner.",
    "Ganwyd yng Ngwengraig, Dolgellau, tua 1592; Rhys a Siôn Cain, meddai, oedd ei athrawon mewn achau; mae’r catalog a wnaeth o’i lyfrgell wedi goroesi fel LlGC 9095B; ei fam Margaret oedd merch Edward Owen o Hengwrt ym mhlwyf Llanelltyd, ac "
    "ymsefydlodd ef yn Hengwrt; gohebai â Rhys a Siôn Cain, Dr John Davies o Fallwyd, John Jones o Gellilyfdy, y daeth ei "
    "lawysgrifau’n eiddo iddo yn 1658, John Selden a’r Archesgob James Ussher; ei lyfrgell yn Hengwrt yw’r casgliad gorau "
    "o lawysgrifau Cymraeg a gasglwyd erioed gan un person; aeth i Beniarth yn 1859, a phryniant Syr John Williams o "
    "lyfrgell Hengwrt-Peniarth yn 1905 a helpodd benderfynu y byddai Llyfrgell Genedlaethol Cymru yn Aberystwyth; "
    "cyfieithodd Frut y Tywysogion i’r Saesneg a chyhoeddodd British Antiquities Revived yn 1662; roedd ei fab Howell "
    "Vaughan o’r Faner."),
   "https://biography.wales/article/s-VAUG-ROB-1592")

_GGAT = ("Glamorgan-Gwent Archaeological Trust, Historic Landscape Characterisation of the Rhondda, for Cadw",
         "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, Nodweddu Tirwedd Hanesyddol y Rhondda, i Cadw")
_c("f11b-ggat-treherbert", ("GGAT", "YAMG"), "Historic Landscape Characterisation: The Rhondda, 013 Treherbert", _GGAT,
   ("The Bute estate built 50 to 60 houses in the 1850s after the shaft at Cwmsaerbren was sunk, a rare case of an estate "
    "building colliery housing; laid out on Cwmsaerbren and Tonllwyd farms, with wide straight roads in a grid, after the "
    "Public Health Act of 1848, and the estate’s inspectors watched over the building; terraces of local pennant "
    "sandstone, St Mary’s Almshouses in Tudor Gothic and the symmetrical block at the north end of Dumfries Street; at "
    "least four chapels, Libanus with a burial ground, St Mary’s church, a police station and public hall; the shops of "
    "Bute Street came from terraces converted later in the century; the Lady Margaret Colliery sunk in 1877; Ynysfeio "
    "Colliery at Penyrenglyn; Ynyswen grew after 1900 with the classical Ainon Welsh Baptist Chapel of 1899; Fernhill "
    "garden village of fourteen houses built in the First World War, and some of the first council housing in the Rhondda "
    "at Eileen Place; wooden huts, such as the Upper Bute Huts, built for the first shaft-sinkers, were still lived in as late as 1879.",
    "Cododd ystad Bute 50 i 60 o dai yn yr 1850au wedi suddo’r siafft yng Nghwmsaerbren, achos prin o ystad yn codi tai i "
    "lowyr; fe’u gosodwyd ar ffermydd Cwmsaerbren a Thonllwyd, gyda ffyrdd llydan syth ar batrwm grid, wedi Deddf Iechyd "
    "Cyhoeddus 1848, a’r ystad yn cadw golwg ar yr adeiladu drwy ei harolygwyr; terasau o dywodfaen pennant lleol, "
    "Elusendai’r Santes Fair yn null Gothig y Tuduriaid a’r bloc cymesur ym mhen gogleddol Stryd Dumfries; o leiaf bedwar "
    "capel, Libanus â mynwent, eglwys y Santes Fair, gorsaf heddlu a neuadd gyhoeddus; daeth siopau Stryd Bute o derasau a "
    "addaswyd yn ddiweddarach yn y ganrif; suddwyd Glofa Lady Margaret yn 1877; Glofa Ynysfeio ym Mhen-yr-englyn; tyfodd "
    "Ynys-wen wedi 1900 gyda chapel clasurol Ainon y Bedyddwyr Cymraeg o 1899; pentref gardd Fernhill o bedwar tŷ ar ddeg "
    "a godwyd yn y Rhyfel Byd Cyntaf, a pheth o dai cyngor cyntaf y Rhondda yn Eileen Place; roedd pobl yn dal i fyw yn 1879 mewn cytiau pren, fel Upper Bute Huts, a godwyd i’r suddwyr siafftiau cyntaf."),
   "https://www.ggat.org.uk/cadw/historic_landscape/Rhondda/English/Rhondda_013.htm")

_c("f11b-ggat-blaenrhondda", ("GGAT", "YAMG"), "Historic Landscape Characterisation: The Rhondda, 015 Blaenrhondda", _GGAT,
   ("A colliery village of the 1860s on Blaenrhondda and Ystradffernol farms of the Dunraven estate; Blaenrhondda Colliery, "
    "the North Dunraven Pit, sunk in 1859, and Fernhill Colliery, sunk from 1871, were joined in 1893 as Fernhill "
    "Collieries Limited, which closed in 1966; the village runs along Brook Street beside the Blaenrhondda branch of the "
    "Taff Vale Railway, which led to the collieries and the Blaenrhondda Brickworks; after the pits closed the site was reclaimed; by 1900 it had Capel Bethesda, Methodist and Baptist chapels, a hotel and a school, and by 1914 an "
    "Institute, the Tabernacle chapel and allotments on the slopes above.",
    "Pentref glofaol o’r 1860au ar ffermydd Blaenrhondda ac Ystradffernol ystad Dunraven; suddwyd Glofa Blaenrhondda, y "
    "North Dunraven Pit, yn 1859, a Glofa Fernhill o 1871 ymlaen, ac fe’u hunwyd yn 1893 yn Fernhill Collieries Limited, "
    "a gaeodd yn 1966; mae’r pentref yn rhedeg ar hyd Stryd y Nant wrth gangen Blaenrhondda o Reilffordd Dyffryn Taf, a arweiniai at y glofeydd a Gwaith Brics Blaenrhondda; wedi cau’r pyllau adferwyd y safle; "
    "erbyn 1900 roedd ganddo Gapel Bethesda, capeli’r Methodistiaid a’r Bedyddwyr, gwesty ac ysgol, ac erbyn 1914 "
    "Sefydliad, capel y Tabernacl a rhandiroedd ar y llethrau uwchben."),
   "https://www.ggat.org.uk/cadw/historic_landscape/Rhondda/English/Rhondda_015.htm")

_c("f11b-guy-vesp", ("Vitae Sanctorum Cambriae", "Vitae Sanctorum Cambriae"),
   "British Library, Cotton Vespasian A. xiv, part i (edition contents page, by Ben Guy)",
   ("Vitae Sanctorum Cambriae project, saints.wales", "Prosiect Vitae Sanctorum Cambriae, saints.wales"),
   ("Part i (folios 1–105) holds the earliest Welsh church calendar, the most substantial Old Cornish text, the "
    "Vocabularium Cornicum, and the largest collection of Latin saints’ Lives from medieval Wales; written in Anglo-Norman "
    "hands of the last third of the twelfth century, by scribes who, judging by their spellings of Welsh names and Old "
    "Welsh boundary clauses, may not have had a secure grasp of Welsh, and corrected at the time against its exemplars; "
    "Monmouth priory was founded by Wihenoc, lord of Monmouth, about 1080, and Silas Harris found the proof in the calendar "
    "in 1953: the feast of St Dochelinus of the mother house, Saint-Florent-de-Saumur, and the death of a man of Awre in "
    "the Forest of Dean, whose church belonged to the priory; of at least nine scribes, G wrote the second Life of Dyfrig, "
    "H the Lives of Brynach, Padarn, Clydog and Cybi, J the Life of Tathan, and E and F the Life of Dewi in turns; scribe "
    "A, the editor, perhaps a senior monk with an old-fashioned hand, wrote the first two quires with the calendar and the "
    "last four Lives, may have written a lost final quire since the Life of Brendan is unfinished, and filled a gap in the "
    "Life of Cadog with a cartulary of Llancarfan; the Life of Cadog fills five of the fourteen quires and was expanded "
    "from Caradog of Llancarfan’s revised Life, because the priory held St Cadog’s church in Monmouth, used by the monks "
    "while the priory was built, and Llangattock-Vibon-Avel; St Peter’s, Gloucester, which held churches of Cadog, "
    "Gwynllyw, Padarn and Tathan, also shaped the book, and the second Life of Dyfrig was written by Benedict, a monk of "
    "Gloucester; Kathleen Hughes argued that it was made for history, to record whatever Welsh traditions of the saints "
    "could be found; the calendar’s Ailwyn and Cynidr were patrons of churches held by St Peter’s, Gloucester; the book was annotated anonymously in the fifteenth century; in Sir Robert Cotton’s library it was bound with excerpts from Bede’s Ecclesiastical History, written in England in the mid twelfth century, and the letter book of Wulfstan (died 1023), bishop of Worcester and archbishop of York; Barry Lewis suggests the Cornish word list came through the priory’s links with St Kew in Cornwall.",
    "Mae rhan i (ffolios 1–105) yn cynnwys calendr eglwysig Cymreig cynharaf, y testun Hen Gernyweg helaethaf, y "
    "Vocabularium Cornicum, a’r casgliad mwyaf o fucheddau Lladin y saint o Gymru’r oesoedd canol; fe’i hysgrifennwyd mewn "
    "llawiau Eingl-Normanaidd o draean olaf y ddeuddegfed ganrif, gan ysgrifwyr nad oedd ganddynt efallai afael sicr ar y "
    "Gymraeg, a barnu wrth eu sillafu o enwau Cymraeg a chymalau ffin Hen Gymraeg, a’i gywiro ar y pryd yn erbyn ei "
    "gynseiliau; sefydlwyd priordy Trefynwy gan Wihenoc, arglwydd Trefynwy, tua 1080, a chafodd Silas Harris y prawf yn y "
    "calendr yn 1953: gŵyl Sant Dochelinus o’r fam-dŷ, Saint-Florent-de-Saumur, a marw gŵr o Awre yn Fforest y Ddena, yr "
    "oedd ei heglwys yn eiddo i’r priordy; o’r naw ysgrifydd o leiaf, ysgrifennodd G ail Fuchedd Dyfrig, H Fucheddau "
    "Brynach, Padarn, Clydog a Chybi, J Fuchedd Tathan, ac E ac F Fuchedd Dewi bob yn ail; ysgrifennodd A, y golygydd, "
    "mynach hŷn efallai â llaw henffasiwn, y ddau gwir cyntaf gyda’r calendr a’r pedair buchedd olaf, efallai gwir olaf a "
    "gollwyd gan fod Buchedd Brendan heb ei gorffen, a llenwodd fwlch ym Muchedd Cadog â chartwlari Llancarfan; mae Buchedd "
    "Cadog yn llenwi pump o’r pedwar cwir ar ddeg ac fe’i hehangwyd o fuchedd ddiwygiedig Caradog o Lancarfan, am fod y "
    "priordy’n berchen ar eglwys Sant Cadog yn Nhrefynwy, a ddefnyddiai’r mynachod tra codid y priordy, a Llangatwg Feibion "
    "Afel; llywiwyd y llyfr hefyd gan abaty Sant Pedr, Caerloyw, a ddaliai eglwysi Cadog, Gwynllyw, Padarn a Thathan, ac "
    "ysgrifennwyd ail Fuchedd Dyfrig gan Benedict, mynach o Gaerloyw; dadleuodd Kathleen Hughes i’r llyfr gael ei wneud er "
    "mwyn hanes, i gofnodi pa draddodiadau Cymreig am y saint bynnag y gellid eu cael; roedd Ailwyn a Chynidr yn y calendr yn noddsaint eglwysi a ddaliai abaty Sant Pedr, Caerloyw; anodwyd y llyfr gan law ddienw yn y bymthegfed ganrif; yn llyfrgell Syr Robert Cotton fe’i rhwymwyd gyda detholiadau o Hanes Eglwysig Beda, a ysgrifennwyd yn Lloegr yng nghanol y ddeuddegfed ganrif, a llyfr llythyrau Wulfstan (bu farw 1023), esgob Caerwrangon ac archesgob Efrog; awgryma Barry Lewis i’r rhestr eiriau "
    "Gernyweg ddod drwy gysylltiadau’r priordy ag eglwys St Kew yng Nghernyw."),
   "https://saints.wales/wp-content/uploads/VespasianAxiv.pdf")

_c("f11b-cadw-caldicot", ("Cadw", "Cadw"), "Caldicot Castle (listed building 2006, Grade I): full report",
   ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
   ("The castle is built almost wholly of local rubble faced with squared blocks of local gritstone; Bradney says it was "
    "bought from the Crown by Charles Lewis of St Pierre in 1857 and sold to Cobb in 1891; the plan runs round the bailey "
    "from the Great Gatehouse to the South West Tower, the de Bohun Gateway, the Keep, the Woodstock Tower, the South East "
    "Tower and the Great Hall; the de Bohun Gateway has an arched gateway to the outside like one at Pembroke; the keep is "
    "a great round tower of three storeys with a D-shaped tower on the outside that rises as a look-out.",
    "Mae’r castell wedi’i godi bron i gyd o rwbel lleol wedi’i wynebu â blociau sgwâr o dywodfaen grut lleol; dywed Bradney "
    "iddo gael ei brynu gan y Goron gan Charles Lewis o St Pierre yn 1857 a’i werthu i Cobb yn 1891; mae’r cynllun yn rhedeg "
    "o amgylch y beili o’r Porthdy Mawr i’r Tŵr De-orllewin, Porth de Bohun, y Gorthwr, Tŵr Woodstock, y Tŵr De-ddwyrain "
    "a’r Neuadd Fawr; mae gan Borth de Bohun borth bwaog tua’r tu allan fel un ym Mhenfro; tŵr crwn mawr tri llawr yw’r "
    "gorthwr, gyda thŵr siâp D ar y tu allan sy’n codi’n wylfa."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2006")

_c("f11b-swansea-jmt", ("Swansea University", "Prifysgol Abertawe"), "John Meurig Thomas (alumni obituary)",
   ("Swansea University alumni", "Cyn-fyfyrwyr Prifysgol Abertawe"),
   ("He graduated BSc in Chemistry at Swansea in 1954; at Bangor from 1958 he studied how dislocations affect the chemical, "
    "electronic and excitonic properties of solids, and was one of the first to use the electron microscope as a tool of "
    "chemistry, reading the reactivity of active sites from the surfaces of minerals and crystal hydrates; at Aberystwyth "
    "(1969–1978) he worked out the surface chemistry of diamond, clay minerals, metals and intercalates by pioneering UV "
    "and X-ray photoelectron spectroscopy, and began the crystal engineering of organic molecules; at Cambridge "
    "(1978–1986) he used magic-angle-spinning NMR and high-resolution electron microscopy on zeolites and other nanoporous "
    "catalysts; as Fullerian Professor and Director of the Royal Institution and of the Davy Faraday Research Laboratory "
    "he used synchrotron radiation to watch new catalysts for green chemistry at work.",
    "Graddiodd yn BSc mewn Cemeg yn Abertawe yn 1954; ym Mangor o 1958 astudiodd sut mae dadleoliadau’n effeithio ar "
    "briodweddau cemegol, electronig ac ecsitonig solidau, ac roedd ymhlith y cyntaf i ddefnyddio’r microsgop electron fel "
    "offeryn cemeg, gan ddarllen adweithedd safleoedd actif o arwynebau mwynau a hydradau crisial; yn Aberystwyth "
    "(1969–1978) datrysodd gemeg arwyneb diemwnt, mwynau clai, metelau a rhyngosodion drwy arloesi sbectrosgopeg "
    "ffotoelectron UV a phelydr X, a dechrau peirianneg grisial moleciwlau organig; yng Nghaergrawnt (1978–1986) "
    "defnyddiodd NMR troelli ongl hud a microsgopeg electron cydraniad uchel ar seolitau a chatalyddion nanomandyllog "
    "eraill; fel Athro Fuller a Chyfarwyddwr y Sefydliad Brenhinol a Labordy Ymchwil Davy Faraday defnyddiodd ymbelydredd "
    "synchrotron i wylio catalyddion newydd ar gyfer cemeg werdd wrth eu gwaith."),
   "https://www.swansea.ac.uk/alumni/alumni-profiles/alumni-obituaries/g-l/john-meurig-thomas/")

_c("f11b-lewis-dolwyddelan", ("Lewis 1849", "Lewis 1849"), "Dôlwyddelan, in A Topographical Dictionary of Wales", _LEWIS,
   ("754 people; Iorwerth, son of Owain Gwynedd, was lord of the castle and lived there about 1169, and here his son "
    "Llywelyn the Great was born, who was owned prince in 1184 and had a glorious reign of fifty-six years; in the time "
    "of Henry VII Maredudd ab Ieuan, ancestor of the Wynns of Gwydir, bought the castle and made it his chief home while "
    "he brought order to the district, keeping an armed force with him, and he built the strong house of Penamnaen a mile "
    "away; the castle had two square towers with the castle yard between, of the stone of the country, and had been "
    "repaired by Lord Willoughby de Eresby; the parish is crossed by the Lledr, its valleys fertile and well farmed; a few slate quarries employed about fifty; "
    "cattle fairs on 16 April, 15 August and 20 September; the parish, four miles by three, borders Merionethshire and reaches west to the mountains of Snowdon, and the Lledr, fed by streams from the hills, flows east to the Conwy near Capel Garmon; its surface is broken, rising into lofty heights, mostly mountain and barren apart from the valleys, with barley and oats the chief crops and oak and ash the chief timber; Lord Willoughby de Eresby owned the whole parish but three small freeholds; there were chapels of the Calvinistic Methodists and Independents, a Church school and four Sunday schools; Elinor Thomas left £60 for the poor in 1735 and Maurice Pritchard £12 in 1796; the church of St Gwyddelan, 48 feet by 24, was built by "
    "Maredudd so solidly that Lewis thought it would prove the most lasting monument of his deeds; Maredudd died on 18 March 1525 and was buried there, and a chapel was added on its south side by Robert Wynne, "
    "uncle of Sir John Wynn, author of the Memoirs; an engraved brass had lately come to light.",
    "754 o drigolion; Iorwerth, mab Owain Gwynedd, oedd arglwydd y castell a bu’n byw yno tua 1169, ac yma y ganwyd ei fab "
    "Llywelyn Fawr, a gydnabuwyd yn dywysog yn 1184 ac a gafodd deyrnasiad gogoneddus o 56 mlynedd; yn "
    "amser Harri VII prynodd Maredudd ab Ieuan, cyndad Wyniaid Gwydir, y castell a’i wneud yn brif gartref tra dôi â "
    "threfn i’r fro, gan gadw llu arfog gydag ef, a chododd dŷ cadarn Penamnaen filltir i ffwrdd; roedd gan y castell ddau "
    "dŵr sgwâr a’r beili rhyngddynt, o garreg y wlad, ac fe’i hatgyweiriwyd gan yr Arglwydd Willoughby de Eresby; croesir y "
    "plwyf gan afon Lledr, a’i ddyffrynnoedd yn ffrwythlon ac wedi’u trin yn dda; cyflogai ychydig o chwareli llechi tua hanner cant; ffeiriau gwartheg ar 16 Ebrill, 15 Awst ac "
    "20 Medi; mae’r plwyf, pedair milltir wrth dair, yn ffinio â sir Feirionnydd ac yn ymestyn i’r gorllewin hyd fynyddoedd yr Wyddfa, a rhed afon Lledr, a borthir gan nentydd o’r bryniau, i’r dwyrain i Gonwy ger Capel Garmon; mae’r tir yn arw, yn codi’n uchelfannau, yn fynydd a thir llwm gan mwyaf ond y dyffrynnoedd, gyda haidd a cheirch yn brif gnydau a derw ac onnen yn brif goed; yr Arglwydd Willoughby de Eresby oedd biau’r plwyf i gyd ond tri rhydd-ddaliad bach; roedd capeli’r Methodistiaid Calfinaidd a’r Annibynwyr, ysgol Eglwys a phedair ysgol Sul; gadawodd Elinor Thomas £60 i’r tlodion yn 1735 a Maurice Pritchard £12 yn 1796; codwyd eglwys Sant Gwyddelan, 48 troedfedd wrth 24, gan Faredudd mor gadarn nes tybio Lewis mai hi fyddai cofeb fwyaf parhaol ei weithredoedd; bu farw Maredudd ar 18 Mawrth 1525 ac fe’i claddwyd "
    "yno, ac ychwanegwyd capel ar ei hochr ddeheuol gan Robert Wynne, ewythr Syr John Wynn, awdur y Memoirs; roedd pres "
    "ysgythredig newydd ddod i’r golwg."),
   _BHO + "pp304-317")

_c("f11b-wynn-gwydir", ("Wynn of Gwydir", "Wynn o Wydir"), "The History of the Gwydir Family, by Sir John Wynn (ed. 1878)",
   ("Sir John Wynn of Gwydir, ed. 1878, Internet Archive", "Syr John Wynn o Wydir, gol. 1878, Internet Archive"),
   ("Maredudd ab Ieuan, rather than go back to his inheritance in Eifionydd, ‘where there was nothing but killing and "
    "fighting’, bought a lease of the castle and friths of Dolwyddelan from the executors of Sir Ralph Berkinnet, and moved "
    "his home to the castle, then partly habitable; all the country was then a forest, rough and wide, empty of people and "
    "overgrown with woods; Wybrnant was part of the township of Dolwyddelan; William Morgan, D.D., born in the commote of "
    "Nant Conwy, was brought up in learning at Gwydir and became Bishop of Llandaf and then of St Asaph.",
    "Yn hytrach na mynd yn ôl i’w etifeddiaeth yn Eifionydd, ‘lle nad oedd dim ond lladd ac ymladd’, prynodd Maredudd ab "
    "Ieuan brydles ar gastell a ffriddoedd Dolwyddelan gan ysgutorion Syr Ralph Berkinnet, a symud ei gartref i’r castell, "
    "a oedd yn rhannol gyfannedd bryd hynny; roedd yr holl wlad bryd hynny’n fforest, garw ac eang, yn wag o bobl ac yn "
    "llawn coed; roedd Wybrnant yn rhan o drefgordd Dolwyddelan; magwyd William Morgan, D.D., a aned yng nghwmwd Nant "
    "Conwy, mewn dysg yng Ngwydir, a daeth yn Esgob Llandaf ac yna Llanelwy."),
   "https://archive.org/details/historyofgwydirf00wynn")

_c("f11b-lewis-llanwddyn", ("Lewis 1849", "Lewis 1849"), "Llanwddyn, in A Topographical Dictionary of Wales", _LEWIS,
   ("593 people; once a chapelry of Llanrhaeadr-ym-Mochnant; Wddyn is better said to have been a hermit with a cell among "
    "the rocks, and his path over the mountain to St Melangell at Pennant, five miles off, is still pointed out; 19,400 "
    "acres, 13,600 of them common; the vale about five miles long and half a mile to a mile wide, often under water in "
    "winter; the village by the Afon Wddyn, a tributary of the Vyrnwy, sheltered by mountains; slate quarries at Gallt Forgan near Rhiwargor and at "
    "Lluestwen, opened in 1830, little worked for want of roads; attempts at lead; fairs on 8 May and 2 October for cattle "
    "and horses; the church of St John the Baptist belonged to the Knights Hospitallers, with fine yews in the churchyard; "
    "three Calvinistic Methodist chapels and one Wesleyan, each with a Sunday school; an unknown giver left £5 for the "
    "psalm-singers of the parish; it was said that great treasure lay hidden in the parish and that storms always drove off those who sought it; the vale, if drained, would be among the most picturesque and fertile in that part of Wales; the living, with a glebe-house, was in the gift of the Earl of Powis, and the tithes went to him and to the Dean and Chapter of St Asaph; David Humphreys left £30 to the poor in 1721, Ellis Davies the elder £15 in 1809 and Ellis Davies the younger £10.",
    "593 o drigolion; capelaeth o Lanrhaeadr-ym-Mochnant gynt; gwell dweud mai meudwy oedd Wddyn â chell ymhlith y creigiau, "
    "a dangosir o hyd ei lwybr dros y mynydd at Santes Melangell ym Mhennant, bum milltir i ffwrdd; 19,400 erw, 13,600 "
    "ohonynt yn gomin; y dyffryn tua phum milltir o hyd a rhwng hanner milltir a milltir o led, dan ddŵr yn aml yn y gaeaf; "
    "y pentref ger afon Wddyn, un o lednentydd Efyrnwy, yng nghysgod mynyddoedd; chwareli llechi yng Ngallt Forgan ger Rhiwargor ac yn Lluestwen, "
    "a agorwyd yn 1830, heb fawr o waith am nad oedd ffyrdd; ymdrechion am blwm; ffeiriau ar 8 Mai a 2 Hydref i wartheg a "
    "cheffylau; roedd eglwys Sant Ioan Fedyddiwr yn eiddo i Farchogion yr Ysbyty, gydag ywen braf yn y fynwent; tri chapel "
    "y Methodistiaid Calfinaidd ac un Wesle, pob un ag ysgol Sul; gadawodd rhoddwr anhysbys £5 i gantorion salmau’r plwyf; dywedid bod trysor mawr ynghudd yn y plwyf a bod stormydd bob amser yn gyrru ymaith y rhai a’i ceisiai; pe’i draenid, byddai’r dyffryn ymhlith y prydferthaf a’r mwyaf ffrwythlon yn y rhan honno o Gymru; roedd y fywoliaeth, gyda thŷ glebe, yn rhodd Iarll Powis, ac âi’r degwm iddo ef ac i Ddeon a Chabidwl Llanelwy; gadawodd David Humphreys £30 i’r tlodion yn 1721, Ellis Davies yr hynaf £15 yn 1809 ac Ellis Davies yr ieuengaf £10."),
   _BHO + "pp147-157")

_c("f11b-cam-jmt-2007", ("University of Cambridge", "Prifysgol Caergrawnt"), "Symposium honours Professor Sir John Meurig Thomas (2007)",
   ("University of Cambridge, news", "Prifysgol Caergrawnt, newyddion"),
   ("For his 75th birthday leading scientists from around the world gave more than 20 lectures at a symposium in his "
    "honour, opened by the Nobel laureate Ahmed Zewail, and a book, Turning Points in Solid-State, Materials and Surface "
    "Science, was launched; he had given over 100 named lectureships, among them those in honour of Rutherford in New "
    "Zealand, Pauling at Caltech, Stanford and Oregon, and Woodward at Harvard and Yale; he held visiting professorships "
    "at the Scuola Normale in Pisa, the Ecole Supérieure in Paris, Cornell, Northwestern, Berkeley, South Carolina, Yale, "
    "Osaka Prefecture and Jilin; he was a government adviser on the Council on Applied Research and Development and "
    "chairman of Chemical Research Applied to World Needs, part of IUPAC.",
    "Ar gyfer ei ben-blwydd yn 75 rhoddodd gwyddonwyr blaenllaw o bob rhan o’r byd dros 20 o ddarlithoedd mewn symposiwm "
    "er anrhydedd iddo, a agorwyd gan enillydd Nobel Ahmed Zewail, a lansiwyd llyfr, Turning Points in Solid-State, "
    "Materials and Surface Science; roedd wedi traddodi dros 100 o ddarlithoedd enwog, yn eu plith rai er anrhydedd i "
    "Rutherford yn Seland Newydd, Pauling yn Caltech, Stanford ac Oregon, a Woodward yn Harvard ac Iâl; bu’n athro gwadd "
    "yn y Scuola Normale yn Pisa, yr Ecole Supérieure ym Mharis, Cornell, Northwestern, Berkeley, De Carolina, Iâl, Osaka "
    "a Jilin; bu’n gynghorydd i’r llywodraeth ar y Cyngor Ymchwil a Datblygu Cymhwysol ac yn gadeirydd Chemical Research "
    "Applied to World Needs, rhan o IUPAC."),
   "https://www.cam.ac.uk/news/symposium-honours-professor-sir-john-meurig-thomas")

_c("f11b-standrews-jmt", ("University of St Andrews", "Prifysgol St Andrews"), "Laureation Address – Professor Sir John Meurig Thomas",
   ("University of St Andrews, news archive", "Prifysgol St Andrews, archif newyddion"),
   ("He won the Willard Gibbs Gold Medal of the American Chemical Society ‘for pioneering work in solid-state chemistry "
    "and materials science’, the first British winner since James Colquhoun Irvine in 1926; at Cambridge his coming "
    "transformed the teaching of physical chemistry; a major part of his legacy lay in the students, fellows and "
    "colleagues he taught and guided into academic and industrial careers; he gave a spellbinding 600th anniversary "
    "lecture at St Andrews on the genius of Michael Faraday.",
    "Enillodd Fedal Aur Willard Gibbs Cymdeithas Gemegol America ‘for pioneering work in solid-state chemistry and "
    "materials science’, yr enillydd Prydeinig cyntaf ers James Colquhoun Irvine yn 1926; yng Nghaergrawnt trawsnewidiodd "
    "ei ddyfodiad y dysgu ar gemeg ffisegol; rhan fawr o’i etifeddiaeth oedd y myfyrwyr, y cymrodyr a’r cydweithwyr a "
    "ddysgodd ac a dywysodd i yrfaoedd academaidd a diwydiannol; rhoddodd ddarlith 600 mlwyddiant gyfareddol yn St Andrews "
    "ar athrylith Michael Faraday."),
   "https://news.st-andrews.ac.uk/archive/laureation-address-professor-sir-john-meurig-thomas/")


ADD["person:blanche-parry"] = dict(
    en=[
        "## A House of Nineteen Children",
        "Blanche’s long life at court had its roots in the Golden Valley, and her family remembered those roots with pride. Her grandfather Miles ap Harry married Joan, a daughter of Sir Harry Stradling of St Donat’s in Glamorgan, and Joan’s mother was a sister of Sir William Herbert, Earl of Pembroke. Miles and Joan had nineteen children, and for centuries a window of stained glass in Bacton church showed them all together.[[cite:f11b-dwb-blanche]]",
        "In 1811 that window was taken from Bacton to Atcham church in Shropshire, and a window to Blanche herself was put up there at the same time. Her father, Henry Myles, was three times sheriff of Herefordshire and steward of the abbey of Dore, an office that ran in the family. Besides Guto’r Glyn, the poets Gwilym Tew, Howel Dafi, Huw Cae Llwyd and Lewys Morgannwg each sang to her people.[[cite:f11b-dwb-blanche]]",
        "## Kin of the Cecils",
        "The friendship with Lord Burghley that carried Blanche through the court also began close to home. Not far from Bacton stood Allt-yr-ynys, the house of the Cecils, and the two families had married into one another. William Cecil of Allt-yr-ynys, a cousin of the great minister, was married to Olive Parry of Poston, who came of the same stock as Blanche.[[cite:f11b-dwb-blanche]]",
        "The web of kin spread wider still. Four branches of the Vaughans married into the Parrys, as did the Morgans of Gwent, Ewyas and Ystradyw, the Powells of Penbeddel, the Whitneys and the Knollys. Through the Devereux family the Parrys were linked with the Earl of Leicester and with Sir James Croft, the Comptroller of the Queen’s Household, so that Blanche came to court with friends and cousins all about her.[[cite:f11b-dwb-blanche]]",
        "So when Burghley called her ‘my cousin’, and she called him ‘kinsman’ and ‘my friend’, they spoke of a real bond of blood between two families of the border. He wrote the notes for her first will in his own hand in November 1578, and he was the chief executor of her last will in 1589.[[cite:f11b-dwb-blanche]]",
        "## A Friend to the History of Wales",
        "Blanche always kept faith with the land her family came from, and she played a part in the writing of its history. Sir Edward Stradling, at Burghley’s suggestion, had written a tract on the Norman conquest of Glamorgan and sent it to him. Burghley passed it to Blanche, who kept the queen’s books, for the queen to see.[[cite:f11b-dwb-blanche]]",
        "When David Powel came to London, probably to see about printing his Historie of Cambria, Blanche handed Stradling’s work to him, and Powel printed it in full. He called her ‘the right worshipfull Mistres Blanch Parry’, ‘a singular well willer and furtherer of the weale publike’ of Wales. There are signs, too, that she may have helped to pay for the printing of the Welsh Bible of 1588.[[cite:f11b-dwb-blanche]]",
        "## At the Centre of the Court",
        "Her place beside Elizabeth can still be seen in paint. A picture of the queen’s presence chamber, now at Kassel in Germany, most likely shows Blanche at the very centre of the court, watching over the queen in the company of Burghley, Leicester, Hatton and Walsingham, the people thought to matter most.[[cite:f11b-dwb-blanche]]",
        "Those who knew her found her meticulous, utterly dependable, discreet and wholly devoted to Elizabeth. In a court that Sir Anthony Denny called ‘a place so slippery’, she kept the respect of all to the end, and even secret matters were spoken of freely in front of her.[[cite:f11b-dwb-blanche]]",
        "She lies in St Margaret’s, Westminster, where her effigy can still be seen, but Bacton keeps her memory closest. In the church there her monument still stands, and with it an altar cloth made from a dress of the Elizabethan court. The girl from the Golden Valley who rocked a royal cradle is remembered there still.[[cite:f11b-dwb-blanche]]",
    ],
    cy=[
        "## Tŷ’r pedwar ar bymtheg o blant",
        "Roedd gwreiddiau oes hir Blanche yn y llys yn y Dyffryn Aur, a chofiai ei theulu’r gwreiddiau hynny’n falch. Priododd ei thaid, Miles ap Harri, â Joan, merch Syr Harri Stradling o Sain Dunwyd ym Morgannwg, ac roedd mam Joan yn chwaer i Syr William Herbert, Iarll Penfro. Cafodd Miles a Joan bedwar ar bymtheg o blant, ac am ganrifoedd dangosai ffenestr liw yn eglwys Bacton bob un ohonynt gyda’i gilydd.[[cite:f11b-dwb-blanche]]",
        "Yn 1811 symudwyd y ffenestr honno o Bacton i eglwys Atcham yn swydd Amwythig, a chodwyd ffenestr i Blanche ei hun yno yr un pryd. Bu ei thad, Henry Myles, yn siryf swydd Henffordd dair gwaith ac yn stiward abaty Dore, swydd a redai yn y teulu. Heblaw Guto’r Glyn, canodd y beirdd Gwilym Tew, Howel Dafi, Huw Cae Llwyd a Lewys Morgannwg bob un i’w theulu.[[cite:f11b-dwb-blanche]]",
        "## Perthnasau’r Cecilaid",
        "Dechreuodd y cyfeillgarwch â’r Arglwydd Burghley a gariodd Blanche drwy’r llys yn agos i gartref hefyd. Heb fod ymhell o Bacton safai Allt-yr-ynys, cartref y Cecilaid, ac roedd y ddau deulu wedi priodi i’w gilydd. Roedd William Cecil o Allt-yr-ynys, cefnder i’r gweinidog mawr, yn briod ag Olive Parry o Poston, a ddeuai o’r un cyff â Blanche.[[cite:f11b-dwb-blanche]]",
        "Lledai’r rhwyd o berthnasau’n ehangach eto. Priododd pedair cangen o’r Fychaniaid i deulu’r Parryaid, fel y gwnaeth Morganiaid Gwent, Euas ac Ystradyw, Poweliaid Penbedw, y Whitneys a’r Knollys. Drwy deulu Devereux cysylltid y Parryaid ag Iarll Leicester ac â Syr James Croft, Rheolwr Teulu’r Frenhines, fel y daeth Blanche i’r llys â chyfeillion a chefndryd o’i chwmpas ym mhob man.[[cite:f11b-dwb-blanche]]",
        "Felly pan alwai Burghley hi’n ‘my cousin’, a hithau’n ei alw ef yn ‘kinsman’ ac yn ‘my friend’, sôn yr oeddent am gwlwm gwaed go iawn rhwng dau deulu o’r gororau. Ysgrifennodd ef nodiadau ei hewyllys gyntaf yn ei law ei hun ym mis Tachwedd 1578, a bu’n brif ysgutor ei hewyllys olaf yn 1589.[[cite:f11b-dwb-blanche]]",
        "## Cyfaill i hanes Cymru",
        "Cadwodd Blanche yn ffyddlon bob amser i’r wlad y daeth ei theulu ohoni, a chwaraeodd ran yn y gwaith o ysgrifennu ei hanes. Roedd Syr Edward Stradling, ar awgrym Burghley, wedi ysgrifennu traethawd ar oresgyniad Normanaidd Morgannwg a’i anfon ato. Rhoddodd Burghley ef i Blanche, a gadwai lyfrau’r frenhines, i’r frenhines ei weld.[[cite:f11b-dwb-blanche]]",
        "Pan ddaeth David Powel i Lundain, i drefnu argraffu ei Historie of Cambria fwy na thebyg, rhoddodd Blanche waith Stradling iddo, ac argraffodd Powel ef yn llawn. Galwodd hi’n ‘the right worshipfull Mistres Blanch Parry’, ‘a singular well willer and furtherer of the weale publike’ Cymru. Mae arwyddion hefyd iddi efallai helpu i dalu am argraffu Beibl Cymraeg 1588.[[cite:f11b-dwb-blanche]]",
        "## Yng nghanol y llys",
        "Gellir gweld ei lle wrth ochr Elisabeth mewn paent o hyd. Mae llun o siambr bresenoldeb y frenhines, sydd bellach yn Kassel yn yr Almaen, yn dangos Blanche, fwy na thebyg, yng nghanol y llys, yn gofalu am y frenhines yng nghwmni Burghley, Leicester, Hatton a Walsingham, y bobl a gyfrifid fwyaf eu pwys.[[cite:f11b-dwb-blanche]]",
        "Cafodd y rhai a’i hadwaenai hi’n fanwl, yn gwbl ddibynadwy, yn ddoeth ac yn gwbl ymroddedig i Elisabeth. Mewn llys a alwodd Syr Anthony Denny yn ‘a place so slippery’, cadwodd barch pawb hyd y diwedd, a siaradid hyd yn oed am faterion cyfrinachol yn rhydd o’i blaen.[[cite:f11b-dwb-blanche]]",
        "Mae’n gorwedd yn St Margaret’s, Westminster, lle gellir gweld ei delw o hyd, ond Bacton sy’n cadw ei choffa agosaf. Yn yr eglwys yno saif ei chofeb o hyd, a chyda hi liain allor a wnaed o wisg o lys Elisabeth. Cofir yno hyd heddiw am y ferch o’r Dyffryn Aur a siglodd grud brenhinol.[[cite:f11b-dwb-blanche]]",
    ],
)

ADD["town:town-abermule"] = dict(
    en=[
        "## The Prince at Dolforwyn",
        "For a few short years the ridge above Abermule was a seat of the prince himself. About Low Easter 1274 Llywelyn ap Gruffudd came to his new castle of Dolforwyn and summoned Gruffudd ap Gwenwynwyn, the lord of southern Powys, to meet him there.[[cite:b3g-brut-1277]]",
        "From the ridge the prince could look down the Severn towards Montgomery and across the valley into the heart of Cedewain. Samuel Lewis described the hill as lofty and steep, with a wide view over the Vale of Severn, its gentler sides cut with deep trenches in the solid rock.[[cite:f11b-lewis-bettws]]",
        "## The Siege of 1277",
        "The challenge Llywelyn had thrown down to Montgomery was answered when war came again. In 1276 the king planned three armies against Wales, and one of them, for Castell Baldwin, as the Cymry called Montgomery, was given to the Earl of Lincoln and Roger Mortimer.[[cite:b3g-brut-1277]]",
        "Llywelyn had not wanted the war. All through 1276, the chronicle says, he sent messenger after messenger to the king’s court to make peace, but he could not win it, and the armies gathered against him.[[cite:b3g-brut-1277]]",
        "Early in 1277 a paid force under the earl, with Mortimer’s men, 148 lances in all, pushed along the Severn to the rock above Abermule.[[cite:b3g-morris-1277]] The garrison held out for a fortnight. In the words of the Red Book of Hergest, ‘ympenn y pythewnos y kawssant ef o eisseu dyfwr’: at the end of the fortnight they won it, for want of water.[[cite:b3g-brut-1277]]",
        "It was the castle’s water, not its walls, that failed. With Dolforwyn fallen, the chronicle tells, all South Wales came under the king, and Rhys ap Maelgwn made his submission by the hand of Roger Mortimer.[[cite:b3g-brut-1277b]]",
        "## From Dolforwyn to Newtown",
        "The victors took their reward. In 1278 Mortimer had a grant of Dolforwyn from Edward I, together with the castles of Cedewain and Kerry.[[cite:f11b-lewis-bettws]] He did not keep Llywelyn’s little town on the ridge. Instead a new town with a motte and bailey was founded up the river to take its place, and in 1279 Edward I’s charter gave it a weekly market every Tuesday, a market still held today.[[cite:g02-coflein-newtown]]",
        "That new town is Newtown, Y Drenewydd, three miles up the Severn from Abermule. Its people still keep the market day granted two years after the prince’s castle fell, and in the nineteenth century the town grew into a great centre of handloom weaving. The first Chartist meeting in Wales was held there in 1838, and its firm of Pryce Jones was the first mail-order business in the world.[[cite:g02-coflein-newtown]] Its old name was Llanfair-yng-Nghedewain, the church of St Mary in Cedewain.[[cite:t3b-morgan-newtown]]",
        "## What the Ruins Kept",
        "Long before the diggers of 1981 came, the ruins had begun to give up their secrets. Lewis recorded that a brass pot, an earthen jug and other old things had been dug out of them and were kept at Gregynog, the great house nearby. He saw a castle about fifty yards long and twenty-five wide, built of the small rag-stone of the neighbourhood, with only part of the north wall and some of the inside still standing.[[cite:f11b-lewis-bettws]]",
        "Round the foot of the hill runs a wooded dingle, where a small stream rises and flows for nearly a mile to the Severn. Half a mile north-west of Betws village is Pen-y-gaer, an old camp with three lines of trenches, far older than any castle on the ridge.[[cite:f11b-lewis-bettws]]",
        "So the country around Abermule holds every age of the story: the old camps, the prince’s castle and its fall, and the market town that grew from its ruin. Today it is Llywelyn’s own walls, cleared and cared for, that draw people up the ridge above the meeting of the Mule and the Severn.[[cite:g05-cadw-dolforwyn]]",
    ],
    cy=[
        "## Y tywysog yn Nolforwyn",
        "Am ychydig flynyddoedd byr bu’r grib uwchben Abermiwl yn un o seddau’r tywysog ei hun. Tua’r Pasg Bach 1274 daeth Llywelyn ap Gruffudd i’w gastell newydd yn Nolforwyn a galw Gruffudd ap Gwenwynwyn, arglwydd de Powys, i’w gyfarfod yno.[[cite:b3g-brut-1277]]",
        "O’r grib gallai’r tywysog edrych i lawr Hafren tua Threfaldwyn a thros y dyffryn i galon Cedewain. Disgrifiodd Samuel Lewis y bryn yn uchel ac yn serth, â golwg eang dros Ddyffryn Hafren, a’i ochrau llai serth wedi’u torri â ffosydd dwfn yn y graig.[[cite:f11b-lewis-bettws]]",
        "## Gwarchae 1277",
        "Atebwyd yr her a daflodd Llywelyn at Drefaldwyn pan ddaeth rhyfel eto. Yn 1276 cynlluniodd y brenin dair byddin yn erbyn Cymru, a rhoddwyd un ohonynt, ar gyfer Castell Baldwin, fel y galwai’r Cymry Drefaldwyn, i Iarll Lincoln a Roger Mortimer.[[cite:b3g-brut-1277]]",
        "Nid oedd Llywelyn wedi dymuno’r rhyfel. Drwy gydol 1276, medd y cronicl, anfonodd negesydd ar ôl negesydd i lys y brenin i wneud heddwch, ond ni allai ei ennill, a chasglodd y byddinoedd yn ei erbyn.[[cite:b3g-brut-1277]]",
        "Yn gynnar yn 1277 gwthiodd llu cyflogedig dan yr iarll, gyda gwŷr Mortimer, 148 o waywffyn i gyd, ar hyd Hafren at y graig uwchben Abermiwl.[[cite:b3g-morris-1277]] Daliodd y garsiwn am bythefnos. Yng ngeiriau Llyfr Coch Hergest, ‘ympenn y pythewnos y kawssant ef o eisseu dyfwr’: ymhen y pythefnos y cawsant ef, o eisiau dŵr.[[cite:b3g-brut-1277]]",
        "Dŵr y castell, nid ei furiau, a fethodd. Wedi cwymp Dolforwyn, medd y cronicl, daeth holl Ddeheubarth dan y brenin, ac ymostyngodd Rhys ap Maelgwn drwy law Roger Mortimer.[[cite:b3g-brut-1277b]]",
        "## O Ddolforwyn i’r Drenewydd",
        "Cymerodd y buddugwyr eu gwobr. Yn 1278 cafodd Mortimer Ddolforwyn gan Edward I, ynghyd â chestyll Cedewain a Cheri.[[cite:f11b-lewis-bettws]] Ni chadwodd dref fach Llywelyn ar y grib. Yn hytrach sefydlwyd tref newydd â mwnt a beili i fyny’r afon yn ei lle, ac yn 1279 rhoddodd siarter Edward I farchnad wythnosol iddi bob dydd Mawrth, marchnad a gynhelir hyd heddiw.[[cite:g02-coflein-newtown]]",
        "Y dref newydd honno yw’r Drenewydd, dair milltir i fyny Hafren o Abermiwl. Mae ei phobl yn dal i gadw’r diwrnod marchnad a roddwyd ddwy flynedd wedi cwymp castell y tywysog, ac yn y bedwaredd ganrif ar bymtheg tyfodd y dref yn ganolfan fawr gwehyddu â llaw. Yno y cynhaliwyd y cyfarfod Siartaidd cyntaf yng Nghymru yn 1838, a’i chwmni Pryce Jones oedd y busnes archebu drwy’r post cyntaf yn y byd.[[cite:g02-coflein-newtown]] Llanfair-yng-Nghedewain oedd ei hen enw, eglwys y Santes Fair yng Nghedewain.[[cite:t3b-morgan-newtown]]",
        "## Yr hyn a gadwodd yr adfeilion",
        "Ymhell cyn i gloddwyr 1981 ddod, roedd yr adfeilion wedi dechrau datgelu eu cyfrinachau. Cofnododd Lewis fod crochan pres, jwg pridd a hen bethau eraill wedi’u codi ohonynt a’u cadw yng Ngregynog, y plasty mawr gerllaw. Gwelodd gastell tua hanner can llath o hyd a phum llath ar hugain o led, o gerrig mân y fro, a dim ond rhan o’r mur gogleddol a pheth o’r tu mewn yn sefyll.[[cite:f11b-lewis-bettws]]",
        "O amgylch troed y bryn rhed pant coediog, lle mae nant fach yn tarddu ac yn llifo bron filltir i Hafren. Hanner milltir i’r gogledd-orllewin o bentref Betws mae Pen-y-gaer, hen wersyll â thair llinell o ffosydd, yn llawer hŷn nag unrhyw gastell ar y grib.[[cite:f11b-lewis-bettws]]",
        "Felly mae’r wlad o amgylch Abermiwl yn dal pob oes o’r hanes: yr hen wersylloedd, castell y tywysog a’i gwymp, a’r dref farchnad a dyfodd o’i adfail. Heddiw muriau Llywelyn ei hun, wedi’u clirio a’u gwarchod, sy’n denu pobl i fyny’r grib uwchben cymer Miwl a Hafren.[[cite:g05-cadw-dolforwyn]]",
    ],
)

ADD["town:town-tenby"] = dict(
    en=[
        "## The Princes at the Gates",
        "Long before the Tudors rebuilt its walls, Tenby was fought over by the princes of Deheubarth. In 1151 Cadell ap Gruffudd was out hunting, probably in Coed Rhath, the great forest that then ran along Saundersfoot Bay, when knights and longbowmen from Tenby set upon him and left him for dead. He lived, and was cured of his wounds.[[cite:b3f-lloyd-1153]]",
        "In 1153 his young brothers Maredudd and Rhys, now the leaders of the men of the south, struck back. In a night surprise they seized the gates and took the town, a deed of daring that alarmed all Penfro. Gerald of Wales, then a boy at Manorbier five miles away, remembered all his life the sudden alarm in the night and the rush to arms.[[cite:f3b-lloyd2-tenby]]",
        "Later, when the young Countess Isabel held the earldom of Pembroke and its castles were neglected, Maelgwn and Hywel came against Tenby with a great force, broke down the castle and burned the town. William Marshal, who married Isabel and became earl, repaired the castle, and in 1250 Warren de Mountchensy built the church anew.[[cite:f11b-lewis-tenby]]",
        "## St Mary’s Church",
        "That church, St Mary’s, still stands at the heart of the old town. Its square tower carries a spire 152 feet high, seen from far out at sea, and in Lewis’s day it was richer in monuments than any church in south Wales except the two cathedrals.[[cite:f11b-lewis-tenby]]",
        "The finest are the tombs of John and Thomas White, brothers and merchants of Tenby, carved with their figures and with others of their family. One of that family, Griffith White, was mayor when the young Henry Tudor took ship from Tenby for Brittany, and when Henry became king he gave White a lease of all the crown lands around the town for his service.[[cite:f11b-lewis-tenby]]",
        "## Walls Against the Armada",
        "The walls that had sheltered Henry were made ready for a new danger a century later. In the reign of Elizabeth I the Bishop of St Davids and the leading men of the county asked for the defences of Tenby to be inspected against the threatened Armada of Spain. The walls were restored on the queen’s order, and her initials with the date 1588 can still be seen on them.[[cite:f11b-lewis-tenby]]",
        "In the Civil War the town was held for King Charles. In 1644 Colonel Laugharne besieged it for Parliament; after three days a breach was made, the town was stormed, and the governor, the high sheriff and three hundred men were taken. Later Tenby declared for the king once more, and held out for five days against the force that Cromwell sent against it before the garrison gave in.[[cite:f11b-lewis-tenby]]",
        "## Harbour, Fish and Sands",
        "The sea had made Tenby’s fortune once before. Soon after the Flemings were settled in this part of Wales under Henry I, the small harbour was much improved for shipping, trade grew, and for many years a large part of the townspeople lived by the woollen trade that the settlers brought with them.[[cite:f11b-lewis-tenby]]",
        "Peace brought Tenby back to the sea that had always fed it. Its little harbour, dry at low water and sheltered by the castle hill and an old curving pier, served the fishing smacks of the town, and Carmarthen Bay was full of almost every kind of fish. The fish market opened every day, and poultry worth £100 a week, with great loads of fish, went to Bristol by steamer.[[cite:f11b-lewis-tenby]]",
        "The two miles of firm sands to the south and one mile to the north drew the visitors who made the resort, and collectors found on that shore half of all the six hundred kinds of shell then known in Britain. Dinbych-y-pysgod, the little fort of the fish, had found a new living without ever losing its old one.[[cite:f11b-lewis-tenby]]",
    ],
    cy=[
        "## Y tywysogion wrth y pyrth",
        "Ymhell cyn i’r Tuduriaid ailgodi ei muriau, bu tywysogion Deheubarth yn ymladd dros Ddinbych-y-pysgod. Yn 1151 roedd Cadell ap Gruffudd yn hela, yng Nghoed Rhath fwy na thebyg, y fforest fawr a redai bryd hynny ar hyd Bae Saundersfoot, pan ymosododd marchogion a saethwyr bwa hir o Ddinbych-y-pysgod arno a’i adael yn farw. Bu fyw, a gwellhawyd ei glwyfau.[[cite:b3f-lloyd-1153]]",
        "Yn 1153 trawodd ei frodyr ifanc Maredudd a Rhys, arweinwyr gwŷr y de erbyn hynny, yn ôl. Mewn rhuthr nos cipiasant y pyrth a chymryd y dref, gwrhydri a ddychrynodd Benfro gyfan. Cofiai Gerallt Gymro, bachgen ym Maenorbŷr bum milltir i ffwrdd bryd hynny, ar hyd ei oes y braw sydyn yn y nos a’r rhuthr i’r arfau.[[cite:f3b-lloyd2-tenby]]",
        "Yn ddiweddarach, pan ddaliai’r Iarlles ifanc Isabel iarllaeth Penfro a’i chestyll wedi’u hesgeuluso, daeth Maelgwn a Hywel yn erbyn Dinbych-y-pysgod â llu mawr, dymchwel y castell a llosgi’r dref. Atgyweiriodd William Marshal, a briododd Isabel a dod yn iarll, y castell, ac yn 1250 ailgododd Warren de Mountchensy yr eglwys.[[cite:f11b-lewis-tenby]]",
        "## Eglwys y Santes Fair",
        "Saif yr eglwys honno, y Santes Fair, yng nghalon yr hen dref o hyd. Ar ei thŵr sgwâr mae meindwr 152 troedfedd o uchder, i’w weld o bell allan ar y môr, ac yn nyddiau Lewis roedd yn gyfoethocach mewn cofebion nag unrhyw eglwys yn ne Cymru ond y ddwy eglwys gadeiriol.[[cite:f11b-lewis-tenby]]",
        "Y rhai gorau yw beddau John a Thomas White, brodyr a marsiandïwyr o Ddinbych-y-pysgod, wedi’u cerfio â’u delwau hwy ac eraill o’u teulu. Un o’r teulu hwnnw, Griffith White, oedd y maer pan hwyliodd yr Harri Tudur ifanc o Ddinbych-y-pysgod am Lydaw, a phan ddaeth Harri’n frenin rhoddodd i White brydles ar holl diroedd y goron o amgylch y dref am ei wasanaeth.[[cite:f11b-lewis-tenby]]",
        "## Muriau rhag yr Armada",
        "Paratowyd y muriau a gysgododd Harri rhag perygl newydd ganrif yn ddiweddarach. Yn nheyrnasiad Elisabeth I gofynnodd Esgob Tyddewi a gwŷr blaenaf y sir i amddiffynfeydd Dinbych-y-pysgod gael eu harchwilio rhag bygythiad Armada Sbaen. Adferwyd y muriau ar orchymyn y frenhines, a gellir gweld ei llythrennau a’r dyddiad 1588 arnynt o hyd.[[cite:f11b-lewis-tenby]]",
        "Yn y Rhyfel Cartref daliwyd y dref dros y Brenin Siarl. Yn 1644 gwarchaeodd y Cyrnol Laugharne arni dros y Senedd; wedi tri diwrnod torrwyd bwlch, stormiwyd y dref, a chymerwyd y llywodraethwr, yr uchel siryf a thri chant o wŷr. Yn ddiweddarach datganodd Dinbych-y-pysgod dros y brenin unwaith eto, a daliodd am bum niwrnod yn erbyn y llu a anfonodd Cromwell yn ei herbyn cyn i’r garsiwn ildio.[[cite:f11b-lewis-tenby]]",
        "## Harbwr, pysgod a thraethau",
        "Roedd y môr wedi gwneud ffortiwn Dinbych-y-pysgod unwaith o’r blaen. Yn fuan wedi i’r Ffleminiaid gael eu gosod yn y rhan hon o Gymru dan Harri I, gwellhawyd yr harbwr bach yn fawr ar gyfer llongau, tyfodd y fasnach, ac am flynyddoedd lawer bu rhan fawr o drigolion y dref yn byw ar y fasnach wlân a ddaeth yr ymsefydlwyr gyda hwy.[[cite:f11b-lewis-tenby]]",
        "Daeth heddwch â Dinbych-y-pysgod yn ôl at y môr a’i bwydodd erioed. Gwasanaethai ei harbwr bach, yn sych ar drai ac yng nghysgod bryn y castell a hen bier crwm, gychod pysgota’r dref, ac roedd Bae Caerfyrddin yn llawn bron pob math o bysgod. Agorai’r farchnad bysgod bob dydd, ac âi dofednod gwerth £100 yr wythnos, gyda llwythi mawr o bysgod, i Fryste ar y stemar.[[cite:f11b-lewis-tenby]]",
        "Denodd y ddwy filltir o draeth cadarn i’r de a’r filltir i’r gogledd yr ymwelwyr a wnaeth y dref yn gyrchfan, a chafodd casglwyr ar y lan honno hanner y chwe chant o fathau o gregyn a oedd yn hysbys ym Mhrydain bryd hynny. Roedd Dinbych-y-pysgod, y gaer fach a’i physgod, wedi cael bywoliaeth newydd heb golli’r hen erioed.[[cite:f11b-lewis-tenby]]",
    ],
)

ADD["person:caradog-griffith-rhys-jones"] = dict(
    en=[
        "## Aberdare in Caradog’s Youth",
        "The singing classes at the Hen Dŷ Cwrdd were held in a valley that was changing fast. In 1841, when Caradog was six, the parish of Aberdare had 6,471 people, 1,322 of them in the village itself. By early 1847 eight blast furnaces were at work there, and that spring Crawshay Bailey began great ironworks at Aberaman, so that Aberdare promised to become ‘a second Merthyr’.[[cite:t10-lewis-aberdare]]",
        "The Aberdare Canal, seven miles long, ran down to join the Glamorganshire Canal, and the Aberdare Railway opened in August 1846. Baptists, Independents, Calvinistic Methodists, Welsh and English Wesleyans and Unitarians all had their chapels in the parish.[[cite:t10-lewis-aberdare]] It was in this busy place of works and chapels that the engineer’s son learnt the smith’s trade, and gave his spare hours to music.[[cite:pi-carad-dwb]]",
        "## The Second Victory",
        "From that valley came the Côr Mawr, and it did not win at the Crystal Palace only once. The great trophy was offered in 1872 and again in 1873 as the prize of an international contest for choirs, and both times the South Wales Choral Union, as the choir was properly called, carried it off under Caradog.[[cite:f11b-mw-caradogcup]]",
        "Its singers, about 460 voices, came from the industrial valleys of south Wales, and when Caradog returned with them in 1873 they won the contest a second time.[[cite:f11b-mw-caradogcup,f11b-rct-victoria]] After two victories in a row the competition was given up, and the trophy is now kept in the collections of Amgueddfa Cymru.[[cite:f11b-mw-caradogcup]]",
        "## Caradog’s Cup",
        "In Wales the trophy has a name of its own: Caradog’s Cup. It had a long second life, for between 1900 and 1938 it was given as a prize at the National Brass Bands Festival, so that the cup won by singers in the 1870s went on to crown the bandsmen of a new century.[[cite:f11b-mw-caradogcup]]",
        "The museum calls it the mark of the beginning of Wales’s fame for choral singing. The choir’s conductor, it says, became a hero, and Caradog’s Cup played a crucial part in making the picture of Wales as the Land of Song.[[cite:f11b-mw-caradogcup]]",
        "## The Statue on Victoria Square",
        "Aberdare held the smith of Trecynon in honour. The money for his statue was raised by public subscription, and the work was given to Sir William Goscombe John, the greatest Welsh sculptor of his day.[[cite:f11b-rct-victoria]]",
        "It was unveiled on Saturday 10 July 1920, forty-eight years after the Côr Mawr’s first victory at the Crystal Palace.[[cite:f11b-rct-victoria,pi-carad-dwb]] The weather was poor, but the day brought the whole of Aberdare to a standstill.[[cite:f11b-rct-victoria]]",
        "Lord Aberdare unveiled the statue, and Madame Williams-Penn sang the national anthem of Wales. Then the crowd went on to the Palladium, which was full to overflowing, to hear speeches by Lord Aberdare and Alderman Hopkin Morgan.[[cite:f11b-rct-victoria]]",
        "The square itself was once called Commercial Place, and took the name of Victoria Square for the queen’s jubilee. Its old inn, the Black Lion, had been the home of the Aberdare Union Friendly Society since at least 1811, and the first post office of the town.[[cite:f11b-rct-victoria]]",
        "## A Plaque in Pontypridd",
        "More than a century after his death, Caradog was honoured again in the town where he spent his last years. In July 2023 a blue plaque was unveiled to him on Courthouse Street in Pontypridd, where he lived until he died in 1897.[[cite:f11b-rct-plaque,pi-carad-dwb]]",
        "The council called him one of the most successful choir conductors at the National Eisteddfodau of his day. Primary schools are named after him, and his statue still stands proudly in Victoria Square.[[cite:f11b-rct-plaque]]",
        "Above all, the council said, his victories showed the music of Wales to the world and gave the nation its name of the Land of Song. Every week the choirs that practise and sing across Rhondda Cynon Taf carry on the work that a young smith began when he took his first choir to Aberafan.[[cite:f11b-rct-plaque]]",
    ],
    cy=[
        "## Aberdâr yn ieuenctid Caradog",
        "Cynhelid y dosbarthiadau canu yn yr Hen Dŷ Cwrdd mewn cwm a oedd yn newid yn gyflym. Yn 1841, pan oedd Caradog yn chwech oed, roedd 6,471 o bobl ym mhlwyf Aberdâr, 1,322 ohonynt yn y pentref ei hun. Erbyn dechrau 1847 roedd wyth ffwrnais chwyth wrth eu gwaith yno, a’r gwanwyn hwnnw dechreuodd Crawshay Bailey weithfeydd haearn mawr yn Aberaman, fel yr addawai Aberdâr ddod yn ‘ail Ferthyr’.[[cite:t10-lewis-aberdare]]",
        "Rhedai Camlas Aberdâr, saith milltir o hyd, i lawr i ymuno â Chamlas Morgannwg, ac agorwyd Rheilffordd Aberdâr ym mis Awst 1846. Roedd gan y Bedyddwyr, yr Annibynwyr, y Methodistiaid Calfinaidd, Wesleaid Cymraeg a Saesneg a’r Undodiaid eu capeli yn y plwyf.[[cite:t10-lewis-aberdare]] Yn y lle prysur hwn o weithfeydd a chapeli y dysgodd mab y peiriannydd grefft y gof, a rhoi ei oriau hamdden i gerddoriaeth.[[cite:pi-carad-dwb]]",
        "## Yr ail fuddugoliaeth",
        "O’r cwm hwnnw y daeth y Côr Mawr, ac nid unwaith yn unig yr enillodd yn y Palas Grisial. Cynigiwyd y tlws mawr yn 1872 ac eto yn 1873 yn wobr cystadleuaeth ryngwladol i gorau, a’r ddwy waith Undeb Corawl De Cymru, fel y gelwid y côr yn iawn, a’i henillodd dan Garadog.[[cite:f11b-mw-caradogcup]]",
        "Daeth ei gantorion, tua 460 o leisiau, o gymoedd diwydiannol de Cymru, a phan ddychwelodd Caradog gyda hwy yn 1873 enillasant y gystadleuaeth am yr ail dro.[[cite:f11b-mw-caradogcup,f11b-rct-victoria]] Wedi dwy fuddugoliaeth yn olynol rhoddwyd y gorau i’r gystadleuaeth, a chedwir y tlws heddiw yng nghasgliadau Amgueddfa Cymru.[[cite:f11b-mw-caradogcup]]",
        "## Cwpan Caradog",
        "Yng Nghymru mae gan y tlws ei enw ei hun: Cwpan Caradog. Cafodd ail fywyd hir, oherwydd rhwng 1900 a 1938 fe’i rhoddwyd yn wobr yng Ngŵyl Genedlaethol y Bandiau Pres, fel yr aeth y cwpan a enillwyd gan gantorion yn yr 1870au ymlaen i goroni bandiau pres canrif newydd.[[cite:f11b-mw-caradogcup]]",
        "Geilw’r amgueddfa ef yn nod dechrau enw Cymru am ganu corawl. Daeth arweinydd y côr, meddai, yn arwr, a chwaraeodd Cwpan Caradog ran allweddol yn creu’r darlun o Gymru fel Gwlad y Gân.[[cite:f11b-mw-caradogcup]]",
        "## Y cerflun ar Sgwâr Victoria",
        "Daliodd Aberdâr y gof o Drecynon mewn anrhydedd. Codwyd yr arian i’w gerflun drwy danysgrifiad cyhoeddus, a rhoddwyd y gwaith i Syr William Goscombe John, cerflunydd Cymreig mwyaf ei oes.[[cite:f11b-rct-victoria]]",
        "Fe’i dadorchuddiwyd ddydd Sadwrn 10 Gorffennaf 1920, wyth mlynedd a deugain wedi buddugoliaeth gyntaf y Côr Mawr yn y Palas Grisial.[[cite:f11b-rct-victoria,pi-carad-dwb]] Roedd y tywydd yn wael, ond daeth y diwrnod â’r holl dref i stop.[[cite:f11b-rct-victoria]]",
        "Dadorchuddiodd yr Arglwydd Aberdâr y cerflun, a chanodd Madame Williams-Penn anthem genedlaethol Cymru. Yna aeth y dorf ymlaen i’r Palladium, a oedd yn orlawn, i wrando ar areithiau’r Arglwydd Aberdâr a’r Henadur Hopkin Morgan.[[cite:f11b-rct-victoria]]",
        "Commercial Place oedd enw’r sgwâr ei hun ar un adeg, a chafodd yr enw Sgwâr Victoria ar gyfer jiwbilî’r frenhines. Bu ei hen dafarn, y Llew Du, yn gartref i Gymdeithas Gyfeillgar Undeb Aberdâr ers 1811 o leiaf, ac yn swyddfa bost gyntaf y dref.[[cite:f11b-rct-victoria]]",
        "## Plac ym Mhontypridd",
        "Fwy na chanrif wedi ei farw, anrhydeddwyd Caradog eto yn y dref lle treuliodd ei flynyddoedd olaf. Ym mis Gorffennaf 2023 dadorchuddiwyd plac glas iddo ar Stryd y Llys ym Mhontypridd, lle bu’n byw nes iddo farw yn 1897.[[cite:f11b-rct-plaque,pi-carad-dwb]]",
        "Galwodd y cyngor ef yn un o arweinyddion corau mwyaf llwyddiannus Eisteddfodau Cenedlaethol ei oes. Mae ysgolion cynradd wedi’u henwi ar ei ôl, a saif ei gerflun yn falch ar Sgwâr Victoria o hyd.[[cite:f11b-rct-plaque]]",
        "Yn anad dim, meddai’r cyngor, dangosodd ei fuddugoliaethau gerddoriaeth Cymru i’r byd a rhoi i’r genedl ei henw, Gwlad y Gân. Bob wythnos mae’r corau sy’n ymarfer ac yn canu ar draws Rhondda Cynon Taf yn parhau’r gwaith a ddechreuodd gof ifanc pan aeth â’i gôr cyntaf i Aberafan.[[cite:f11b-rct-plaque]]",
    ],
)

ADD["town:town-llanddowror"] = dict(
    en=[
        "## Before the Schools",
        "Griffith Jones came to Llanddowror already a man with a mission. In 1713 the Society for Promoting Christian Knowledge had considered him for the post of schoolmaster and missionary at Tranquebar in India, but he turned it down and stayed in Wales. He was already rector of Llandeilo Abercywyn, and at Laugharne he had been master of a school founded by Sir John Philipps and John Pember.[[cite:f11b-dwb-gjones]]",
        "In 1718 he toured Wales, England and Scotland with his patron Sir John Philipps, preaching as he went, and in 1720 he married Sir John’s sister, Margaret. By 1731 the Society’s own schools in Wales had stopped growing, and the work of teaching the poor to read was waiting for a new way.[[cite:f11b-dwb-gjones]]",
        "## How the Schools Grew",
        "The way he found spread fast. By 1737 there were already thirty-seven circulating schools with 2,400 scholars, and when he died in 1761 the yearly report, Welch Piety, counted 3,495 schools set up in twenty-five years, with more than 158,000 scholars.[[cite:f11b-dwb-gjones]]",
        "The schools taught people of every age. They moved round the country parishes, mostly in winter when farm work was slack, staying about three months in each place, and men, women and children flocked to them, with the Bible as their reading book. Evening classes were held for those who worked by day, and it has been said that Griffith Jones, more perhaps than anyone else, helped to make Wales a literate and literary nation.[[cite:g12-bbc-circulating]]",
        "Every master was trained by him at Llanddowror, so that from this small parish by the Taf a stream of teachers went out across Wales.[[cite:f11b-dwb-gjones]] Bridget Bevan, his chief patron and adviser, carried on the work after him, and 1773, with 242 schools and 13,205 pupils, was the most flourishing year of all.[[cite:g12-dwb-bevan]]",
        "## Llanddowror in 1849",
        "Samuel Lewis saw the village some ninety years after Griffith Jones’s death. It had 392 people. The Taf ran full of salmon and fine trout, and boats could come up it at high tide. Lewis took the name to come from the village’s place between two waters, the brook Hirwaun and the Taf.[[cite:f11b-lewis-llandowror]]",
        "The parish held one of the finest building-stone quarries in the county, which gave work to those not busy on the land, and a new road, finished in 1830, spared travellers the steep climb of Llanddowror Hill on the way into Pembrokeshire.[[cite:f11b-lewis-llandowror]]",
        "Schooling had deep roots here even before the circulating schools. In 1711 David Lloyd of Woodhouse, in the parish of Laugharne, left £40 to pay for four or five children to be taught in a day school in the village.[[cite:f11b-lewis-llandowror]]",
        "## The Church of St Teilo",
        "The church where the rector preached keeps its late medieval west tower, though the rest was rebuilt in 1865 by Thomas David of Laugharne, and its font is of the fifteenth century.[[cite:ag-ciw-llanddowror]]",
        "Bridget Bevan had learnt the work of schools at home. She was the youngest daughter of John Vaughan of Derllys Court, who had run the schools of the Society in Carmarthenshire from 1700 to 1722, and in 1721 she married Arthur Bevan of Laugharne. When the circulating schools began, she became their chief patron.[[cite:g12-dwb-bevan]]",
        "Griffith Jones lies inside, and Bridget Bevan, who had long sat under his preaching, put up a tablet to his memory. When she died in 1779 she was laid beside him, as she had earnestly asked.[[cite:f11b-lewis-llandowror]]",
        "She left £10,000 to keep the schools going. After twenty years at law the sum had grown to more than £30,000, and in 1849 twenty-seven circulating schools were still moving from parish to parish in south Wales and ten in the north. The work begun at Llanddowror was still going on, almost ninety years after its founder had been laid to rest in his own church.[[cite:f11b-lewis-llandowror]]",
    ],
    cy=[
        "## Cyn yr ysgolion",
        "Daeth Griffith Jones i Landdowror eisoes yn ddyn â chenhadaeth. Yn 1713 roedd y Gymdeithas er Taenu Gwybodaeth Gristnogol wedi’i ystyried ar gyfer swydd athro a chenhadwr yn Tranquebar yn India, ond gwrthododd hi ac aros yng Nghymru. Roedd eisoes yn rheithor Llandeilo Abercywyn, ac yn Nhalacharn bu’n athro ysgol a sefydlwyd gan Syr John Philipps a John Pember.[[cite:f11b-dwb-gjones]]",
        "Yn 1718 teithiodd Gymru, Lloegr a’r Alban gyda’i noddwr Syr John Philipps, gan bregethu ar y daith, ac yn 1720 priododd chwaer Syr John, Margaret. Erbyn 1731 roedd ysgolion y Gymdeithas ei hun yng Nghymru wedi peidio â thyfu, ac roedd y gwaith o ddysgu’r tlodion i ddarllen yn aros am ffordd newydd.[[cite:f11b-dwb-gjones]]",
        "## Sut y tyfodd yr ysgolion",
        "Lledodd y ffordd a gafodd ef yn gyflym. Erbyn 1737 roedd eisoes 37 o ysgolion cylchynol gyda 2,400 o ddisgyblion, a phan fu farw yn 1761 cyfrifodd yr adroddiad blynyddol, Welch Piety, 3,495 o ysgolion a sefydlwyd mewn pum mlynedd ar hugain, gyda thros 158,000 o ddisgyblion.[[cite:f11b-dwb-gjones]]",
        "Dysgai’r ysgolion bobl o bob oed. Symudent o amgylch plwyfi’r wlad, yn y gaeaf gan mwyaf pan oedd gwaith fferm yn llac, gan aros tua thri mis ym mhob lle, a heidiai dynion, merched a phlant iddynt, gyda’r Beibl yn llyfr darllen. Cynhelid dosbarthiadau nos i’r rhai a weithiai yn ystod y dydd, a dywedwyd i Griffith Jones, yn fwy efallai na neb arall, helpu i wneud Cymru’n genedl lythrennog a llengar.[[cite:g12-bbc-circulating]]",
        "Hyfforddai ef bob athro yn Llanddowror, fel yr aeth ffrwd o athrawon o’r plwyf bach hwn ar lan Taf ar draws Cymru.[[cite:f11b-dwb-gjones]] Parhaodd Bridget Bevan, ei brif noddwr a’i chynghorydd, y gwaith ar ei ôl, a 1773, gyda 242 o ysgolion a 13,205 o ddisgyblion, oedd y flwyddyn fwyaf llewyrchus oll.[[cite:g12-dwb-bevan]]",
        "## Llanddowror yn 1849",
        "Gwelodd Samuel Lewis y pentref ryw naw deg mlynedd wedi marw Griffith Jones. Roedd ynddo 392 o bobl. Rhedai afon Taf yn llawn eogiaid a brithyll braf, a gallai cychod ddod i fyny arni ar y penllanw. Tybiai Lewis fod yr enw’n dod o safle’r pentref rhwng dau ddŵr, nant Hirwaun ac afon Taf.[[cite:f11b-lewis-llandowror]]",
        "Yn y plwyf roedd un o chwareli cerrig adeiladu gorau’r sir, a roddai waith i’r rhai nad oeddent yn brysur ar y tir, ac arbedodd ffordd newydd, a orffennwyd yn 1830, ddringfa serth Rhiw Llanddowror i deithwyr ar y ffordd i sir Benfro.[[cite:f11b-lewis-llandowror]]",
        "Roedd gwreiddiau dwfn i addysg yma hyd yn oed cyn yr ysgolion cylchynol. Yn 1711 gadawodd David Lloyd o Woodhouse, ym mhlwyf Talacharn, £40 i dalu am ddysgu pedwar neu bump o blant mewn ysgol ddyddiol yn y pentref.[[cite:f11b-lewis-llandowror]]",
        "## Eglwys Sant Teilo",
        "Mae’r eglwys lle pregethai’r rheithor yn cadw ei thŵr gorllewinol o ddiwedd yr oesoedd canol, er i’r gweddill gael ei ailgodi yn 1865 gan Thomas David o Dalacharn, ac mae ei bedyddfaen o’r bymthegfed ganrif.[[cite:ag-ciw-llanddowror]]",
        "Roedd Bridget Bevan wedi dysgu gwaith ysgolion gartref. Hi oedd merch ieuengaf John Vaughan o Dderllys, a fu’n trefnu ysgolion y Gymdeithas yn sir Gaerfyrddin rhwng 1700 a 1722, ac yn 1721 priododd Arthur Bevan o Dalacharn. Pan ddechreuodd yr ysgolion cylchynol, daeth yn brif noddwr iddynt.[[cite:g12-dwb-bevan]]",
        "Mae Griffith Jones yn gorwedd ynddi, a gosododd Bridget Bevan, a fu’n gwrando ar ei bregethu am flynyddoedd, lechen er cof amdano. Pan fu farw yn 1779 fe’i rhoddwyd i orwedd wrth ei ochr, fel y gofynasai’n daer.[[cite:f11b-lewis-llandowror]]",
        "Gadawodd £10,000 i gynnal yr ysgolion. Wedi ugain mlynedd o gyfraith roedd y swm wedi tyfu i dros £30,000, ac yn 1849 roedd saith ar hugain o ysgolion cylchynol yn dal i symud o blwyf i blwyf yn y de a deg yn y gogledd. Roedd y gwaith a ddechreuwyd yn Llanddowror yn dal i fynd rhagddo, bron naw deg mlynedd wedi rhoi ei sylfaenydd i orffwys yn ei eglwys ei hun.[[cite:f11b-lewis-llandowror]]",
    ],
)

ADD["town:town-tongwynlais"] = dict(
    en=[
        "## Ifor Bach’s Night at Cardiff",
        "The Ifor Bach of the old directory was a real lord of these hills. In 1158 the uplands of Senghenydd, between the Rhymni and the Taff, were held by Ifor ap Meurig, Ifor Bach, whose wife Nest was a sister of the Lord Rhys, and J. E. Lloyd wrote that ‘no man excelled him in daring and resource’.[[cite:cp-lloyd-ifor]]",
        "Gerald of Wales tells what he did. Earl William of Gloucester, lord of Glamorgan, tried to take from Ifor part of the mountain and woodland that he held. Cardiff Castle was ringed with high walls and guarded by 120 men-at-arms, a strong body of longbowmen and a careful watch, yet Ifor scaled its walls in the dead of night, seized the earl, the countess and their only son, and carried them off into the woods.[[cite:cf-gerald-ivor]]",
        "He did not let them go until he had won back everything taken from him, and more land besides. Gerald, who called him a man ‘of short stature, but of great courage’, ended the story with a warning from the Roman poet Juvenal: beware of doing great wrong to the brave, for even when robbed of their gold and silver they still have their arms.[[cite:cf-gerald-ivor]]",
        "## Lords of the Hills",
        "Ifor’s line held Senghenydd for generations. His son Gruffudd, the nephew of the Lord Rhys, was one of the lords who came with Rhys to Henry II in 1175. In 1211 Cadwallon ab Ifor Bach rose and swept through the lowlands of Glamorgan, and Gruffudd’s son Rhys and then his grandson Gruffudd were lords of Senghenydd after him.[[cite:cp-lloyd-ifor]]",
        "The heights above Tongwynlais were part of their country. G. T. Clark found lines of defence hewn out of the rock above Castell Coch, which showed ‘the value attached to the place, as a fortress, by the Cymry’, and he noted the tradition that the Welsh, ‘who certainly were not wanting in courage’, took the castle more than once.[[cite:cb01-clark-coch]]",
        "## The Red Castle and the Blue",
        "The castle itself was the work of the de Clares, lords of Glamorgan, who first cased an old motte in stone and then added a hall and round towers. It was probably partly destroyed in the Welsh rising in Glamorgan of 1316, and when John Leland passed in the 1530s he found it ‘all in ruin’, but still high.[[cite:cb01-cadw-coch]]",
        "Clark called it the Red Castle, from the colour of its stone, as against Caerphilly, the ‘Blue Castle’, over the mountain. As the key of the upper country, he wrote, it must have seen many an inrush of the Welsh, down to the days of Owain Glyndŵr, and two of its towers had been blown apart by mines.[[cite:cb01-clark-coch]]",
        "Burges built on this evidence. After Clark’s survey and his own partial dig of 1872 he drew on medieval manuscripts and the work of antiquaries to raise the castle again, with statues of the Virgin by Ceccardo Fucigna and of St Lucius by Thomas Nicholls, and the Three Fates above the drawing-room fireplace.[[cite:cb01-cadw-coch]]",
        "## Works by the Taff",
        "Down in the valley the people lived by industry as well as by the castle. In Lewis’s day the Melingriffith iron and tinplate works, just down the valley at Whitchurch, employed about five hundred people, and its goods went down to Cardiff by the Glamorganshire Canal and the Taff Vale Railway.[[cite:cb01-lewis-whitchurch]]",
        "And a man of Tongwynlais made a small piece of railway history. When the Severn Tunnel opened on 1 December 1886, William George Frost of the village travelled through it on a Great Western return ticket between Bristol and Cardiff, the first passenger from Wales to do so. His ticket is kept today by Amgueddfa Cymru, a small treasure from the village below the red castle.[[cite:g84-mw-severnticket]]",
    ],
    cy=[
        "## Noson Ifor Bach yng Nghaerdydd",
        "Roedd Ifor Bach yr hen gyfeirlyfr yn arglwydd go iawn ar y bryniau hyn. Yn 1158 daliwyd ucheldir Senghennydd, rhwng Rhymni a Thaf, gan Ifor ap Meurig, Ifor Bach, yr oedd ei wraig Nest yn chwaer i’r Arglwydd Rhys, ac ysgrifennodd J. E. Lloyd nad oedd neb a ragorai arno mewn beiddgarwch a dyfeisgarwch.[[cite:cp-lloyd-ifor]]",
        "Mae Gerallt Gymro yn adrodd yr hyn a wnaeth. Ceisiodd yr Iarll William o Gaerloyw, arglwydd Morgannwg, ddwyn oddi ar Ifor ran o’r mynydd a’r coetir a ddaliai. Roedd Castell Caerdydd wedi’i amgylchynu â muriau uchel a’i warchod gan 120 o wŷr arfog, mintai gref o saethwyr bwa hir a gwyliadwriaeth ofalus, ac eto dringodd Ifor ei furiau yn nyfnder nos, cipio’r iarll, yr iarlles a’u hunig fab, a’u cario ymaith i’r coed.[[cite:cf-gerald-ivor]]",
        "Ni ollyngodd hwy’n rhydd nes iddo adennill popeth a gymerwyd oddi arno, a rhagor o dir hefyd. Gorffennodd Gerallt, a’i galwodd yn ddyn ‘byr o gorff, ond mawr ei wroldeb’, yr hanes â rhybudd gan y bardd Rhufeinig Juvenal: gochelwch wneud cam mawr â’r dewr, oherwydd hyd yn oed wedi dwyn eu haur a’u harian mae eu harfau ganddynt o hyd.[[cite:cf-gerald-ivor]]",
        "## Arglwyddi’r bryniau",
        "Daliodd llinach Ifor Senghennydd am genedlaethau. Roedd ei fab Gruffudd, nai’r Arglwydd Rhys, ymhlith yr arglwyddi a ddaeth gyda Rhys at Harri II yn 1175. Yn 1211 cododd Cadwallon ab Ifor Bach ac ysgubo drwy fro Morgannwg, a bu mab Gruffudd, Rhys, ac yna ei ŵyr Gruffudd, yn arglwyddi Senghennydd ar ei ôl.[[cite:cp-lloyd-ifor]]",
        "Roedd y bryniau uwchben Tongwynlais yn rhan o’u gwlad. Cafodd G. T. Clark linellau amddiffyn wedi’u naddu o’r graig uwchben Castell Coch, a ddangosai ‘the value attached to the place, as a fortress, by the Cymry’, a nododd y traddodiad i’r Cymry, ‘who certainly were not wanting in courage’, gipio’r castell fwy nag unwaith.[[cite:cb01-clark-coch]]",
        "## Y castell coch a’r castell glas",
        "Gwaith teulu de Clare, arglwyddi Morgannwg, oedd y castell ei hun; yn gyntaf gorchuddiwyd hen fwnt â cherrig ganddynt, ac yna ychwanegwyd neuadd a thyrau crwn. Mae’n debyg iddo gael ei ddinistrio’n rhannol yng ngwrthryfel Cymreig Morgannwg yn 1316, a phan aeth John Leland heibio yn yr 1530au cafodd ef ‘all in ruin’, ond yn uchel o hyd.[[cite:cb01-cadw-coch]]",
        "Galwodd Clark ef y Castell Coch, o liw ei gerrig, yn wahanol i Gaerffili, y ‘Castell Glas’, dros y mynydd. Fel allwedd y wlad uchaf, meddai, rhaid ei fod wedi gweld llawer rhuthr gan y Cymry, hyd ddyddiau Owain Glyndŵr, ac roedd dau o’i dyrau wedi’u chwythu’n ddarnau gan fwyngloddiau.[[cite:cb01-clark-coch]]",
        "Adeiladodd Burges ar y dystiolaeth hon. Wedi arolwg Clark a’i gloddio rhannol ef ei hun yn 1872 tynnodd ar lawysgrifau canoloesol a gwaith hynafiaethwyr i godi’r castell eto, gyda cherfluniau o’r Forwyn gan Ceccardo Fucigna ac o Sant Lles gan Thomas Nicholls, a’r Tair Tynged uwchben lle tân yr ystafell groeso.[[cite:cb01-cadw-coch]]",
        "## Gweithfeydd ar lan Taf",
        "I lawr yn y dyffryn roedd y bobl yn byw ar ddiwydiant yn ogystal ag ar y castell. Yn nyddiau Lewis cyflogai gwaith haearn a thunplat Melingruffydd, ychydig i lawr y dyffryn yn yr Eglwys Newydd, tua phum cant o bobl, ac âi ei nwyddau i lawr i Gaerdydd ar Gamlas Morgannwg a Rheilffordd Dyffryn Taf.[[cite:cb01-lewis-whitchurch]]",
        "A gwnaeth gŵr o Dongwynlais ddarn bach o hanes y rheilffordd. Pan agorwyd Twnnel Hafren ar 1 Rhagfyr 1886, teithiodd William George Frost o’r pentref drwyddo ar docyn dwyffordd y Great Western rhwng Bryste a Chaerdydd, y teithiwr cyntaf o Gymru i wneud hynny. Cedwir ei docyn heddiw gan Amgueddfa Cymru, trysor bach o’r pentref islaw’r castell coch.[[cite:g84-mw-severnticket]]",
    ],
)

ADD["battle:gwerthrynion1202"] = dict(
    en=[
        "## The Land of Gwrtheyrn",
        "The fight of 1202 was for a land with a very old name. Gwerthrynion, Gwrtheyrnion in Cymraeg, keeps the name of Gwrtheyrn, Vortigern. The Historia Brittonum says that his third son, Pascent, reigned in the two provinces of Builth and Gwrtheyrnion after his father’s death, by grant of Ambrosius, ‘the great king among the kings of Britain’.[[cite:t3b-hb-pascent]]",
        "The same book traces the line of those kings back from Ffernfael, ‘who now reigns’ in the two lands, and J. E. Lloyd dated Ffernfael to about AD 800.[[cite:t3b-hb-pascent]] Lloyd showed that Gwrtheyrnion was one of the lands of Rhwng Gwy a Hafren, the country between Wye and Severn that was once the southern part of Powys, alongside Buellt, Elfael and Maelienydd.[[cite:g81-lloyd1-gwyhafren]]",
        "About AD 800, he added, Buellt was joined with Gwrtheyrnion under the rule of Ffernfael, so that the two lands that Pascent had held were still one realm under a king of their own.[[cite:g81-lloyd1-gwyhafren]]",
        "## The Church of St Garmon",
        "At the heart of Gwrtheyrnion stood a church known across Wales. Gerald of Wales wrote that in the church of St Germanus here was the staff of St Curig, covered on every side with gold and silver and shaped like a cross at the top, and that it healed the sick who came to it with an offering of a penny.[[cite:r3b-gerald-gwrtheyrnion]]",
        "That church is St Harmon, three miles north-north-east of Rhaeadr, which still bears the name of Garmon, or Germanus. In 1849 the parish held 920 people in about 10,000 acres beside the Wye, in the three townships of Kennarth, Clâs-Garmon and Bwnneiaid, and slate was quarried there.[[cite:f11b-lewis-harmon]]",
        "Its fields lay along the high road from Rhaeadr to Llanidloes, the way that still climbs from the Wye towards the Severn through the heart of the old commote, though in those days much of the land was still open and only part of it ploughed.[[cite:f11b-lewis-harmon]]",
        "## A Prince’s Son-in-Law",
        "Before the Mortimers came, Gwrtheyrnion was held by Welsh lords close to the house of Dinefwr. Sir Richard Colt Hoare, in his notes on Gerald, recorded that in 1174 it was held by Einion ap Rhys, son-in-law of the Lord Rhys, the prince who built his castle at Rhaeadr close by.[[cite:t3b-gerald-gwrthrynion]]",
        "Gerald himself named the castle of Rhaeadr Gwy beside Gwrtheyrnion, ‘which Rhys, son of Gruffydd, had lately built’. Hoare saw only its site, strongly placed on a natural rock above the Wye, where the river below the bridge falls in a cataract.[[cite:g02-gerald-rhayader]]",
        "## Was It the Castle at Rhaeadr?",
        "The castle of 1202 may not be lost after all. Coflein, the national record, suggests that it may have been the castle at Rhaeadr itself. The Lord Rhys built a castle at Rhaeadr Gwy in 1177.[[cite:r3b-brut-1176]] The town takes its name from the rhaeadr, the waterfall, beside it, and the Cymry call it Rhaeadr Gwy from its place on the Wye.[[cite:t3b-morgan-rhayader]] That castle was destroyed in 1190, rebuilt in 1194 and destroyed again, and about 1200 the Mortimers rebuilt it or founded it anew, and it was captured in 1202.[[cite:g02-coflein-rhayadercastle]]",
        "It rose once more, and in 1231 it was stormed and destroyed by Llywelyn ab Iorwerth. By 1304 it was no more than ‘the site of the ancient castle’. What is left is a platform about 50 metres by 40 on the crags above the river, cut off by a great ditch in the rock up to 10 metres wide.[[cite:g02-coflein-rhayadercastle]]",
        "So the men who burned Mortimer’s castle in 1202 were winning back a land that had been Welsh time out of mind, from the line of Gwrtheyrn to the kin of the Lord Rhys. Their victory looked forward too, for in 1256 Llywelyn ap Gruffudd took Gwerthrynion from another Roger Mortimer and kept it for himself.[[cite:g05-lloyd-1256]]",
    ],
    cy=[
        "## Gwlad Gwrtheyrn",
        "Brwydr dros wlad â hen hen enw oedd brwydr 1202. Mae Gwrtheyrnion yn cadw enw Gwrtheyrn. Dywed yr Historia Brittonum i’w drydydd mab, Pasgen, deyrnasu yn nwy dalaith Buellt a Gwrtheyrnion wedi marw ei dad, drwy rodd Emrys, ‘y brenin mawr ymhlith brenhinoedd Prydain’.[[cite:t3b-hb-pascent]]",
        "Mae’r un llyfr yn olrhain llinach y brenhinoedd hynny yn ôl o Ffernfael, ‘sydd yn teyrnasu yn awr’ yn y ddwy wlad, a dyddiodd J. E. Lloyd Ffernfael i tua 800 OC.[[cite:t3b-hb-pascent]] Dangosodd Lloyd fod Gwrtheyrnion yn un o diroedd Rhwng Gwy a Hafren, y wlad rhwng Gwy a Hafren a fu unwaith yn rhan ddeheuol Powys, ochr yn ochr â Buellt, Elfael a Maelienydd.[[cite:g81-lloyd1-gwyhafren]]",
        "Tua 800 OC, ychwanegodd, roedd Buellt wedi’i uno â Gwrtheyrnion dan lywodraeth Ffernfael, fel bod y ddwy wlad a ddaliasai Pasgen yn un deyrnas o hyd dan frenin ei hun.[[cite:g81-lloyd1-gwyhafren]]",
        "## Eglwys Sant Garmon",
        "Yng nghalon Gwrtheyrnion safai eglwys a oedd yn adnabyddus drwy Gymru. Ysgrifennodd Gerallt Gymro fod ffon Sant Curig yn eglwys Sant Garmon yma, wedi’i gorchuddio ar bob ochr ag aur ac arian ac ar ffurf croes ar ei phen, a’i bod yn iacháu’r cleifion a ddeuai ati ag offrwm o geiniog.[[cite:r3b-gerald-gwrtheyrnion]]",
        "Yr eglwys honno yw Llanarmon, St Harmon, dair milltir i’r gogledd-ogledd-ddwyrain o Raeadr, sy’n dwyn enw Garmon, neu Germanus, o hyd. Yn 1849 roedd 920 o bobl yn y plwyf, mewn tua 10,000 erw ar lan Gwy, yn y tair trefgordd Kennarth, Clâs-Garmon a Bwnneiaid, a chloddid llechi yno.[[cite:f11b-lewis-harmon]]",
        "Gorweddai ei gaeau ar hyd y ffordd fawr o Raeadr i Lanidloes, y ffordd sy’n dal i ddringo o Wy tua Hafren drwy galon yr hen gwmwd, er bod llawer o’r tir bryd hynny’n dal yn agored a dim ond rhan ohono wedi’i aredig.[[cite:f11b-lewis-harmon]]",
        "## Mab-yng-nghyfraith tywysog",
        "Cyn i’r Mortimeriaid ddod, daliwyd Gwrtheyrnion gan arglwyddi Cymreig yn agos at dŷ Dinefwr. Cofnododd Syr Richard Colt Hoare, yn ei nodiadau ar Gerallt, mai Einion ap Rhys, mab-yng-nghyfraith yr Arglwydd Rhys, a’i daliai yn 1174, a Rhys oedd y tywysog a gododd ei gastell yn Rhaeadr gerllaw.[[cite:t3b-gerald-gwrthrynion]]",
        "Enwodd Gerallt ei hun gastell Rhaeadr Gwy ger Gwrtheyrnion, ‘a godasai Rhys fab Gruffudd yn ddiweddar’. Dim ond ei safle a welodd Hoare, mewn lle cadarn ar graig naturiol uwchben Gwy, lle mae’r afon islaw’r bont yn disgyn yn rhaeadr.[[cite:g02-gerald-rhayader]]",
        "## Ai castell Rhaeadr ydoedd?",
        "Efallai nad yw castell 1202 ar goll wedi’r cyfan. Mae Coflein, y cofnod cenedlaethol, yn awgrymu mai castell Rhaeadr ei hun ydoedd o bosibl. Cododd yr Arglwydd Rhys gastell yn Rhaeadr Gwy yn 1177.[[cite:r3b-brut-1176]] Mae’r dref yn cael ei henw o’r rhaeadr wrth ei hymyl, a geilw’r Cymry hi’n Rhaeadr Gwy o’i safle ar afon Gwy.[[cite:t3b-morgan-rhayader]] Dinistriwyd y castell hwnnw yn 1190, fe’i hailgodwyd yn 1194 a’i ddinistrio eto, a thua 1200 ailgododd y Mortimeriaid ef neu ei sefydlu o’r newydd, ac fe’i cipiwyd yn 1202.[[cite:g02-coflein-rhayadercastle]]",
        "Cododd unwaith eto, ac yn 1231 fe’i stormiwyd a’i ddinistrio gan Lywelyn ab Iorwerth. Erbyn 1304 nid oedd ond ‘safle’r hen gastell’. Yr hyn sydd ar ôl yw llwyfan tua 50 metr wrth 40 ar y clogwyni uwchben yr afon, wedi’i dorri i ffwrdd gan ffos fawr yn y graig hyd at 10 metr o led.[[cite:g02-coflein-rhayadercastle]]",
        "Felly roedd y gwŷr a losgodd gastell Mortimer yn 1202 yn ennill yn ôl wlad a fu’n Gymreig er cyn cof, o linach Gwrtheyrn hyd dylwyth yr Arglwydd Rhys. Edrychai eu buddugoliaeth ymlaen hefyd, oherwydd yn 1256 cipiodd Llywelyn ap Gruffudd Wrtheyrnion oddi ar Roger Mortimer arall a’i chadw iddo’i hun.[[cite:g05-lloyd-1256]]",
    ],
)

ADD["place:cymer"] = dict(
    en=[
        "## Across the River from the Abbey",
        "The monks’ world did not end at the abbey walls. Across the Mawddach, nearly opposite the ruins, stands the church of Llanelltyd, and in 1849 its parish had 504 people. It stretched for nearly five miles from the church, with fine meadow and arable land, and an Act of 1809 had enclosed 4,164 acres of its common.[[cite:f11b-lewis-llanelltyd]]",
        "The river was a road as well as a boundary. Vessels of up to twenty tons could come up the Mawddach as far as Maesygarnedd, a quarter of a mile from the village, and three and a half miles away, near the road to Trawsfynydd, the falls of Rhaeadr Ddu drew travellers into the hills.[[cite:f11b-lewis-llanelltyd]]",
        "Old families had their houses here. Dôl-uwch-Eogrŷd was built by one of the Nanney family of Nannau, and when it was rebuilt a stone from the old house was set in its new front, carved with the words ‘Non Domus Dominum, sed Dominus Domum’: not the house the master, but the master the house.[[cite:f11b-lewis-llanelltyd]]",
        "## The Library of Hengwrt",
        "Among the houses of the parish Lewis named Hengwrt first, and Hengwrt holds one of the proudest stories in the history of Welsh learning.[[cite:f11b-lewis-llanelltyd]] Robert Vaughan, born at Gwengraig near Dolgellau about 1592, was the grandson of Edward Owen of Hengwrt, and he made his home there.[[cite:f11b-dwb-rvaughan]]",
        "At Hengwrt he gathered the finest collection of Welsh manuscripts ever brought together by one person. He wrote to the scholars of his age, from Dr John Davies of Mallwyd to John Selden and Archbishop James Ussher, and in 1658 the manuscripts of John Jones of Gellilyfdy came into his hands. The poets Rhys and Siôn Cain, whom he owned as his teachers in the lore of pedigrees, were among his friends, and the catalogue he made of his own library still survives in the National Library as NLW MS 9095B.[[cite:f11b-dwb-rvaughan]]",
        "He copied old texts, studied the early history of Wales and turned Brut y Tywysogion, the Chronicle of the Princes, into English. In 1662 he published at Oxford a small book, British Antiquities Revived, with a tract on the Five Royal Tribes of Wales.[[cite:f11b-dwb-rvaughan]]",
        "## The Books of Hengwrt",
        "The treasures of Hengwrt are the oldest books of the Cymry. The Black Book of Carmarthen, written by one scribe before and about 1250, lay at Hengwrt before it passed to Peniarth, and in 1904 Sir John Williams bought it for £5,500.[[cite:nlw-black]] The Book of Taliesin, copied by a single scribe in the first half of the fourteenth century, was at Hengwrt by 1655.[[cite:nlw-taliesin]]",
        "The White Book of Rhydderch, written in the middle of the fourteenth century by five scribes, probably at Strata Florida, came to Hengwrt by way of John Jones of Gellilyfdy.[[cite:nlw-white]] The Book of Aneirin, which holds Y Gododdin, was there too.[[cite:nlw-aneirin]] So was a copy of the History of Gruffudd ap Cynan written in the second half of the thirteenth century, once Hengwrt MS 406 and now Peniarth MS 17.[[cite:nlw-pen17]]",
        "## From Hengwrt to Aberystwyth",
        "The library stayed at Hengwrt, in the abbey’s own parish, until 1859, when it passed by will to W. W. E. Wynne of Peniarth. In 1905 Sir John Williams bought the Hengwrt-Peniarth library for Aberystwyth, and that purchase helped to decide that the National Library of Wales would be built there.[[cite:f11b-dwb-rvaughan]]",
        "Vaughan’s son Howell lived at Vanner, a house that carries the old name of the abbey itself, Mynachlog Faner, and was sheriff of Meirionnydd in 1671.[[cite:f11b-dwb-rvaughan]]",
        "So the valley where the monks of Cymer prayed, farmed their granges and hid their silver became, four centuries after them, the home of the greatest library of Welsh manuscripts, the treasure that now lies in the National Library of Wales.[[cite:f11b-dwb-rvaughan]]",
    ],
    cy=[
        "## Dros yr afon o’r abaty",
        "Nid oedd byd y mynachod yn gorffen wrth furiau’r abaty. Dros y Fawddach, bron gyferbyn â’r adfeilion, saif eglwys Llanelltyd, ac yn 1849 roedd 504 o bobl yn y plwyf. Ymestynnai bron bum milltir o’r eglwys, gyda thir gwair a thir âr da, ac roedd Deddf 1809 wedi cau 4,164 erw o’i dir comin.[[cite:f11b-lewis-llanelltyd]]",
        "Roedd yr afon yn ffordd yn ogystal â ffin. Gallai llongau hyd at ugain tunnell ddod i fyny’r Fawddach cyn belled â Maesygarnedd, chwarter milltir o’r pentref, a thair milltir a hanner i ffwrdd, ger y ffordd i Drawsfynydd, denai Rhaeadr Ddu deithwyr i’r bryniau.[[cite:f11b-lewis-llanelltyd]]",
        "Roedd gan hen deuluoedd eu tai yma. Codwyd Dôl-uwch-Eogrŷd gan un o deulu Nanney o Nannau, a phan ailgodwyd ef gosodwyd carreg o’r hen dŷ yn ei ffrynt newydd, wedi’i cherfio â’r geiriau ‘Non Domus Dominum, sed Dominus Domum’: nid y tŷ sy’n gwneud y meistr, ond y meistr y tŷ.[[cite:f11b-lewis-llanelltyd]]",
        "## Llyfrgell Hengwrt",
        "Ymhlith tai’r plwyf Hengwrt a enwodd Lewis gyntaf, ac yn Hengwrt mae un o’r hanesion balchaf yn hanes dysg Cymru.[[cite:f11b-lewis-llanelltyd]] Roedd Robert Vaughan, a aned yng Ngwengraig ger Dolgellau tua 1592, yn ŵyr i Edward Owen o Hengwrt, a gwnaeth ei gartref yno.[[cite:f11b-dwb-rvaughan]]",
        "Yn Hengwrt casglodd y casgliad gorau o lawysgrifau Cymraeg a ddygwyd ynghyd erioed gan un person. Gohebai ag ysgolheigion ei oes, o Dr John Davies o Fallwyd hyd John Selden a’r Archesgob James Ussher, ac yn 1658 daeth llawysgrifau John Jones o Gellilyfdy i’w ddwylo. Roedd y beirdd Rhys a Siôn Cain, a gydnabu’n athrawon iddo yn nysg yr achau, ymhlith ei gyfeillion, ac mae’r catalog a wnaeth o’i lyfrgell ei hun wedi goroesi yn y Llyfrgell Genedlaethol fel LlGC 9095B.[[cite:f11b-dwb-rvaughan]]",
        "Copïodd hen destunau, astudiodd hanes cynnar Cymru a throi Brut y Tywysogion i’r Saesneg. Yn 1662 cyhoeddodd yn Rhydychen lyfr bach, British Antiquities Revived, gyda thraethawd ar Bum Llwyth Brenhinol Cymru.[[cite:f11b-dwb-rvaughan]]",
        "## Llyfrau Hengwrt",
        "Trysorau Hengwrt yw llyfrau hynaf y Cymry. Bu Llyfr Du Caerfyrddin, a ysgrifennwyd gan un ysgrifydd cyn tua 1250 ac oddeutu hynny, yn Hengwrt cyn iddo fynd i Beniarth, ac yn 1904 prynodd Syr John Williams ef am £5,500.[[cite:nlw-black]] Roedd Llyfr Taliesin, a gopïwyd gan un ysgrifydd yn hanner cyntaf y bedwaredd ganrif ar ddeg, yn Hengwrt erbyn 1655.[[cite:nlw-taliesin]]",
        "Daeth Llyfr Gwyn Rhydderch, a ysgrifennwyd yng nghanol y bedwaredd ganrif ar ddeg gan bum ysgrifydd, yn Ystrad Fflur fwy na thebyg, i Hengwrt drwy John Jones o Gellilyfdy.[[cite:nlw-white]] Roedd Llyfr Aneirin, sy’n cynnwys Y Gododdin, yno hefyd.[[cite:nlw-aneirin]] Felly hefyd gopi o Hanes Gruffudd ap Cynan a ysgrifennwyd yn ail hanner y drydedd ganrif ar ddeg, Llawysgrif Hengwrt 406 gynt a Llawysgrif Peniarth 17 heddiw.[[cite:nlw-pen17]]",
        "## O Hengwrt i Aberystwyth",
        "Arhosodd y llyfrgell yn Hengwrt, ym mhlwyf yr abaty ei hun, hyd 1859, pan aeth drwy ewyllys i W. W. E. Wynne o Beniarth. Yn 1905 prynodd Syr John Williams lyfrgell Hengwrt-Peniarth i Aberystwyth, a helpodd y pryniant hwnnw benderfynu mai yno y codid Llyfrgell Genedlaethol Cymru.[[cite:f11b-dwb-rvaughan]]",
        "Roedd mab Vaughan, Howell, yn byw yn y Faner, tŷ sy’n cadw hen enw’r abaty ei hun, Mynachlog Faner, ac roedd yn siryf Meirionnydd yn 1671.[[cite:f11b-dwb-rvaughan]]",
        "Felly daeth y dyffryn lle bu mynachod Cymer yn gweddïo, yn ffermio’u maenorau ac yn cuddio’u harian, bedair canrif ar eu hôl, yn gartref i’r llyfrgell fwyaf o lawysgrifau Cymraeg, y trysor sydd heddiw yn Llyfrgell Genedlaethol Cymru.[[cite:f11b-dwb-rvaughan]]",
    ],
)

ADD["town:town-treherbert"] = dict(
    en=[
        "## A Planned Town",
        "The town that Idris Davies knew had been laid out with care. After the shaft at Cwmsaerbren was sunk, the Bute estate itself built fifty or sixty houses in the 1850s, a rare thing in the coalfield, where estates seldom built homes for colliers.[[cite:f11b-ggat-treherbert]]",
        "The houses were set out on the farms of Cwmsaerbren and Tonllwyd, and later on Ty-newydd and Ynysfeio. Their wide, straight roads in a grid show the estate’s care for planning after the Public Health Act of 1848, and its inspectors watched over the laying out of the building land and the houses.[[cite:f11b-ggat-treherbert]]",
        "Most of the houses are two-storey terraces of the local pennant sandstone, often with an inn or hotel at the end of the row. About 1871 Bute Street and Dumfries Street were the heart of a mostly residential town, and the shops along the west side of Bute Street came later in the century, when the terraced houses were turned into businesses.[[cite:f11b-ggat-treherbert]]",
        "## Chapels, Almshouses and Pits",
        "A town of colliers soon gave itself places to pray and to meet. Treherbert had at least four chapels, one of them, Libanus, with its own burial ground, as well as St Mary’s church, a police station and a public hall, and it was served by its station on the Taff Vale Railway.[[cite:f11b-ggat-treherbert]]",
        "Two buildings still stand out: St Mary’s Almshouses on Bute Street, with their Tudor Gothic details, and the block at the north end of Dumfries Street, built to a balanced design with a central part standing forward between two wings.[[cite:f11b-ggat-treherbert]]",
        "Around the town the pits multiplied: the Bute or Rhondda Merthyr Colliery of 1855, the Lady Margaret Colliery sunk in 1877, and nearby Ty-newydd, which later joined the Rhondda Merthyr. By the end of the century a National School, allotment gardens at the west end of Dumfries Street and a football ground had been added.[[cite:f11b-ggat-treherbert]]",
        "## Blaenrhondda at the Valley’s Head",
        "Above Treherbert, at the very head of the valley, a second village grew up in the 1860s on the Blaenrhondda and Ystradffernol farms of the Dunraven estate. Its first pit, Blaenrhondda Colliery, the North Dunraven Pit, was sunk in 1859, and the Fernhill pits followed from 1871.[[cite:f11b-ggat-blaenrhondda]]",
        "The two were joined in 1893 as Fernhill Collieries Limited, and they worked until 1966. The village runs along Brook Street beside the Blaenrhondda branch of the Taff Vale Railway. By 1900 it had Capel Bethesda, Methodist and Baptist chapels, a hotel and a school, and by 1914 it had added an Institute, the Tabernacle chapel and allotments on the slopes above.[[cite:f11b-ggat-blaenrhondda]]",
        "## Penyrenglyn, Ynyswen and the New Century",
        "Down the valley, Penyrenglyn and Ynyswen grew more slowly, on land shared between four estates. At Penyrenglyn the great Ynysfeio Colliery was sunk after 1854, and in the years around 1900 Ynyswen grew along its road and gained the fine classical Ainon Welsh Baptist Chapel of 1899, an infant school, a hall and gasworks.[[cite:f11b-ggat-treherbert]]",
        "In the First World War a society set up by the colliery company built a small garden village of fourteen houses at Fernhill, and at Eileen Place some of the first council housing in the Rhondda went up. The town that the Bute estate had planned with such care went on growing, row by row, up the sides of the valley.[[cite:f11b-ggat-treherbert]]",
        "Not every early home was of stone. The first shaft-sinkers had lived in wooden huts, put up by the colliery owners while the pits were sunk, and at the Upper Bute Huts people were still living in them as late as 1879.[[cite:f11b-ggat-treherbert]] At Blaenrhondda the branch railway led on to the collieries and to the Blaenrhondda Brickworks, and after the pits closed their site was reclaimed and the green came back to the head of the valley.[[cite:f11b-ggat-blaenrhondda]]",
    ],
    cy=[
        "## Tref wedi’i chynllunio",
        "Roedd y dref a adwaenai Idris Davies wedi’i gosod allan yn ofalus. Wedi suddo’r siafft yng Nghwmsaerbren, cododd ystad Bute ei hun hanner cant neu drigain o dai yn yr 1850au, peth prin yn y maes glo, lle anaml y codai’r ystadau gartrefi i lowyr.[[cite:f11b-ggat-treherbert]]",
        "Gosodwyd y tai ar ffermydd Cwmsaerbren a Thonllwyd, ac yn ddiweddarach ar Dŷ-newydd ac Ynysfeio. Mae eu ffyrdd llydan, syth ar batrwm grid yn dangos gofal yr ystad am gynllunio wedi Deddf Iechyd Cyhoeddus 1848, a chadwai ei harolygwyr olwg ar osod y tir adeiladu a’r tai.[[cite:f11b-ggat-treherbert]]",
        "Terasau deulawr o dywodfaen pennant lleol yw’r rhan fwyaf o’r tai, yn aml â thafarn neu westy ym mhen y rhes. Tua 1871 Stryd Bute a Stryd Dumfries oedd calon tref a oedd yn gartrefi gan mwyaf, a daeth y siopau ar ochr orllewinol Stryd Bute yn ddiweddarach yn y ganrif, pan droswyd y tai teras yn fusnesau.[[cite:f11b-ggat-treherbert]]",
        "## Capeli, elusendai a phyllau",
        "Cyn hir rhoddodd tref o lowyr leoedd iddi’i hun i addoli ac i gyfarfod. Roedd gan Dreherbert o leiaf bedwar capel, ac un ohonynt, Libanus, â’i fynwent ei hun, yn ogystal ag eglwys y Santes Fair, gorsaf heddlu a neuadd gyhoeddus, ac roedd ei gorsaf ar Reilffordd Dyffryn Taf yn ei gwasanaethu.[[cite:f11b-ggat-treherbert]]",
        "Mae dau adeilad yn sefyll allan o hyd: Elusendai’r Santes Fair ar Stryd Bute, â’u manylion Gothig y Tuduriaid, a’r bloc ym mhen gogleddol Stryd Dumfries, a godwyd i gynllun cytbwys â rhan ganol yn sefyll ymlaen rhwng dwy adain.[[cite:f11b-ggat-treherbert]]",
        "O amgylch y dref amlhaodd y pyllau: Glofa Bute neu Rondda Merthyr o 1855, Glofa Lady Margaret a suddwyd yn 1877, a Thŷ-newydd gerllaw, a unodd wedyn â’r Rhondda Merthyr. Erbyn diwedd y ganrif ychwanegwyd Ysgol Genedlaethol, rhandiroedd ym mhen gorllewinol Stryd Dumfries a chae pêl-droed.[[cite:f11b-ggat-treherbert]]",
        "## Blaenrhondda ym mhen y cwm",
        "Uwchben Treherbert, ym mhen eithaf y cwm, tyfodd ail bentref yn yr 1860au ar ffermydd Blaenrhondda ac Ystradffernol ystad Dunraven. Suddwyd ei bwll cyntaf, Glofa Blaenrhondda, y North Dunraven Pit, yn 1859, a dilynodd pyllau Fernhill o 1871 ymlaen.[[cite:f11b-ggat-blaenrhondda]]",
        "Fe’u hunwyd yn 1893 yn Fernhill Collieries Limited, a buont yn gweithio hyd 1966. Mae’r pentref yn rhedeg ar hyd Stryd y Nant wrth gangen Blaenrhondda o Reilffordd Dyffryn Taf. Erbyn 1900 roedd ganddo Gapel Bethesda, capeli’r Methodistiaid a’r Bedyddwyr, gwesty ac ysgol, ac erbyn 1914 roedd wedi ychwanegu Sefydliad, capel y Tabernacl a rhandiroedd ar y llethrau uwchben.[[cite:f11b-ggat-blaenrhondda]]",
        "## Pen-yr-englyn, Ynys-wen a’r ganrif newydd",
        "I lawr y cwm tyfodd Pen-yr-englyn ac Ynys-wen yn arafach, ar dir a rennid rhwng pedair ystad. Ym Mhen-yr-englyn suddwyd Glofa fawr Ynysfeio wedi 1854, ac yn y blynyddoedd o gwmpas 1900 tyfodd Ynys-wen ar hyd ei ffordd a chael capel clasurol braf Ainon y Bedyddwyr Cymraeg o 1899, ysgol fabanod, neuadd a gwaith nwy.[[cite:f11b-ggat-treherbert]]",
        "Yn y Rhyfel Byd Cyntaf cododd cymdeithas a sefydlwyd gan gwmni’r lofa bentref gardd bach o bedwar tŷ ar ddeg yn Fernhill, ac yn Eileen Place codwyd peth o dai cyngor cyntaf y Rhondda. Daliodd y dref a gynlluniodd ystad Bute mor ofalus i dyfu, rhes wrth res, i fyny llethrau’r cwm.[[cite:f11b-ggat-treherbert]]",
        "Nid o gerrig yr oedd pob cartref cynnar. Bu’r suddwyr siafftiau cyntaf yn byw mewn cytiau pren, a godwyd gan berchnogion y glofeydd tra suddid y pyllau, ac yn Upper Bute Huts roedd pobl yn dal i fyw ynddynt mor ddiweddar ag 1879.[[cite:f11b-ggat-treherbert]] Ym Mlaenrhondda arweiniai’r gangen reilffordd ymlaen at y glofeydd ac at Waith Brics Blaenrhondda, ac wedi cau’r pyllau adferwyd eu safle a daeth y glesni’n ôl i ben y cwm.[[cite:f11b-ggat-blaenrhondda]]",
    ],
)

ADD["person:david-emanuel"] = dict(
    en=[
        "## Pen-y-bont ar Ogwr",
        "Before Porthcawl, there was Bridgend, and David Emanuel’s home town takes its name from its bridge. Pen-y-bont ar Ogwr grew up in the fifteenth century at an early ford over the Ogmore, between the ancient hamlets of Newcastle and Oldcastle, and its Old Bridge is still a scheduled ancient monument.[[cite:t5-bcbc-conservation]]",
        "In 1849 Samuel Lewis found a thriving market town, partly in the parish of Coity and partly in Newcastle, with the Ogmore running through it, Oldcastle on the east bank and Newcastle on the west, and two stone bridges between them.[[cite:t10-lewis-bridgend]]",
        "Its Saturday market was known for corn, and its fairs, on Ascension Day and 17 November, for cattle and cheese. Freestone like the stone of Portland was quarried close to the town, and the county came here to elect its members of Parliament. Early in the century gentlemen of the county had set up a woollen factory in the town, which later became a brewery. Petty sessions were held in the town, and a station of the new South Wales Railway was soon to be built close by.[[cite:t10-lewis-bridgend]]",
        "## The Castle on the Hill",
        "Above the river stands an older story. Newcastle was set up by 1106, though what stands now dates from the 1180s, and it seems to have been lived in until late in the sixteenth century. It passed through the Turberville, Berkerolle and Gamage families, was bought in 1718 by Samuel Edwin of Llanmihangel Place, and later became part of the Dunraven estate.[[cite:g08-coflein-newcastle]]",
        "The castle is a roughly round enclosure about 42.5 metres by 38, walled in stone with square towers standing out from it.[[cite:t3c-coflein-newcastle]] Its gateway is the pride of the site: a round outer arch with roll mouldings and carved capitals, framing an inner arch decorated with panels of pellets, a finely finished gate of the late Romanesque age, built entirely of dressed stone.[[cite:t3c-coflein-newcastle]]",
        "Bridgend had its thinkers too. Its Unitarian chapel was endowed largely by the forebears of Dr Richard Price, and Price’s nephew George Cadogan Morgan, born in the town, wrote Lectures on Electricity.[[cite:t10-lewis-bridgend]]",
        "## A Town at War",
        "In the years before David was born, Bridgend played a great part in the Second World War. In 1938 a Royal Ordnance Factory opened at Waterton as an overflow of the Woolwich Arsenal, filling shells for the navy, which were stored underground at Brackla.[[cite:ww-coflein-rofbridgend]]",
        "At its height some 40,000 people worked at Bridgend and Brackla, the largest number at any single place of work in the United Kingdom. The workers came in by train to Tremains halt, and a camp of huts was built for the women workers at Island Farm, though they preferred to go home each evening.[[cite:ww-coflein-rofbridgend,t5-coflein-islandfarm]]",
        "So the empty camp found another use. It became Camp 198 for prisoners of war, and from November 1944 most of those held there were German officers. On the night of 10–11 March 1945 sixty-six of them escaped through a tunnel dug from Hut 9, and every one of them was caught again.[[cite:t5-coflein-islandfarm]]",
        "## A Market Town Today",
        "Bridgend has been a market town since the sixteenth century. St John’s House is the oldest building in the town still lived in, the Indoor Market, home for generations to family businesses, closed in September 2023 when RAAC concrete was found in its roof, and from Newcastle on its hill there are fine views over the streets where David Emanuel grew up.[[cite:g08-visitbridgend,g08-bcbc-raac]]",
        "The river is still at the heart of the town. In the 2000s the council built a new walkway along the east bank of the Ogmore, from the Old Stone Bridge to Water Street Bridge, as part of the renewal of the town centre, so that the bridge that gave Bridgend its name, in Cymraeg and in English, is a place to walk again.[[cite:g08-bcbc-walkway]]",
    ],
    cy=[
        "## Pen-y-bont ar Ogwr",
        "Cyn Porthcawl roedd Pen-y-bont, ac mae tref enedigol David Emanuel yn cael ei henw o’i phont. Tyfodd Pen-y-bont ar Ogwr yn y bymthegfed ganrif wrth hen ryd dros afon Ogwr, rhwng hen bentrefannau Castellnewydd a’r Hen Gastell, ac mae’r Hen Bont yn heneb gofrestredig o hyd.[[cite:t5-bcbc-conservation]]",
        "Yn 1849 cafodd Samuel Lewis dref farchnad lewyrchus, rhan ohoni ym mhlwyf Coety a rhan yng Nghastellnewydd, ac afon Ogwr yn rhedeg drwyddi, yr Hen Gastell ar y lan ddwyreiniol a Chastellnewydd ar y lan orllewinol, a dwy bont garreg rhyngddynt.[[cite:t10-lewis-bridgend]]",
        "Roedd ei marchnad ddydd Sadwrn yn enwog am ŷd, a’i ffeiriau, ar Ddydd Iau Dyrchafael ac ar 17 Tachwedd, am wartheg a chaws. Cloddid carreg nadd debyg i garreg Portland yn agos i’r dref, a deuai’r sir yma i ethol ei haelodau seneddol. Yn gynnar yn y ganrif roedd boneddigion y sir wedi sefydlu ffatri wlân yn y dref, a ddaeth yn fragdy wedyn. Cynhelid y llys ynadon yn y dref, ac roedd gorsaf ar Reilffordd newydd De Cymru i’w chodi gerllaw cyn hir.[[cite:t10-lewis-bridgend]]",
        "## Y castell ar y bryn",
        "Uwchben yr afon saif hanes hŷn. Sefydlwyd Castellnewydd erbyn 1106, er bod yr hyn sy’n sefyll heddiw yn dyddio o’r 1180au, ac mae’n ymddangos i bobl fyw ynddo hyd yn hwyr yn yr unfed ganrif ar bymtheg. Aeth drwy ddwylo teuluoedd Turberville, Berkerolle a Gamage, fe’i prynwyd yn 1718 gan Samuel Edwin o Blas Llanmihangel, a daeth wedyn yn rhan o ystad Dunraven.[[cite:g08-coflein-newcastle]]",
        "Clostir bras gron yw’r castell, tua 42.5 metr wrth 38, wedi’i amgylchynu â mur carreg a thyrau sgwâr yn sefyll allan ohono.[[cite:t3c-coflein-newcastle]] Ei borth yw balchder y safle: bwa allanol crwn â mowldinau rhôl a phennau colofnau cerfiedig, yn fframio bwa mewnol wedi’i addurno â phaneli o belenni, porth wedi’i orffen yn gain o oes Romanésg ddiweddar, wedi’i godi’n gyfan o garreg nadd.[[cite:t3c-coflein-newcastle]]",
        "Roedd gan Ben-y-bont ei meddylwyr hefyd. Gwaddolwyd ei chapel Undodaidd yn bennaf gan hynafiaid Dr Richard Price, ac ysgrifennodd nai Price, George Cadogan Morgan, a aned yn y dref, Lectures on Electricity.[[cite:t10-lewis-bridgend]]",
        "## Tref mewn rhyfel",
        "Yn y blynyddoedd cyn geni David, chwaraeodd Pen-y-bont ran fawr yn yr Ail Ryfel Byd. Yn 1938 agorodd Ffatri Arfau Brenhinol yn Waterton yn atodiad i Arsenal Woolwich, yn llenwi sieliau i’r llynges, a gedwid dan ddaear ym Mrackla.[[cite:ww-coflein-rofbridgend]]",
        "Ar ei hanterth gweithiai tua 40,000 o bobl ym Mhen-y-bont a Brackla, y nifer mwyaf mewn unrhyw un gweithle yn y Deyrnas Unedig. Deuai’r gweithwyr i mewn ar y trên i arhosfa Tremains, a chodwyd gwersyll o gytiau i’r gweithwyr benywaidd yn Island Farm, er mai mynd adref bob nos oedd orau ganddynt.[[cite:ww-coflein-rofbridgend,t5-coflein-islandfarm]]",
        "Felly cafodd y gwersyll gwag ddefnydd arall. Daeth yn Wersyll 198 i garcharorion rhyfel, ac o fis Tachwedd 1944 swyddogion Almaenig oedd y rhan fwyaf o’r rhai a gedwid yno. Ar noson 10–11 Mawrth 1945 dihangodd chwech a thrigain ohonynt drwy dwnnel a gloddiwyd o Gwt 9, a daliwyd pob un ohonynt eto.[[cite:t5-coflein-islandfarm]]",
        "## Tref farchnad heddiw",
        "Bu Pen-y-bont yn dref farchnad ers yr unfed ganrif ar bymtheg. Tŷ Sant Ioan yw’r adeilad hynaf yn y dref y mae pobl yn byw ynddo o hyd, caeodd y Farchnad Dan Do, cartref hen fusnesau teuluol ers cenedlaethau, ym mis Medi 2023 pan gafwyd concrit RAAC yn ei tho, ac o Gastellnewydd ar ei fryn ceir golygfeydd braf dros y strydoedd lle magwyd David Emanuel.[[cite:g08-visitbridgend,g08-bcbc-raac]]",
        "Mae’r afon yng nghalon y dref o hyd. Yn y 2000au cododd y cyngor lwybr newydd ar hyd glan ddwyreiniol afon Ogwr, o’r Hen Bont Garreg i Bont Water Street, yn rhan o adfywio canol y dref, fel bod y bont a roddodd ei henw i Ben-y-bont, yn Gymraeg ac yn Saesneg, yn lle i gerdded unwaith eto.[[cite:g08-bcbc-walkway]]",
    ],
)

ADD["book:vespasian"] = dict(
    en=[
        "## Made at Monmouth",
        "The book’s own pages tell where it was made. Monmouth priory had been founded by Wihenoc, lord of Monmouth, about 1080, and in 1953 Silas Harris found the proof in the calendar: the feast of St Dochelinus, a rare saint honoured at the priory’s mother house of Saint-Florent at Saumur, and a note of the death of a man of Awre, in the Forest of Dean, whose church belonged to the priory.[[cite:f11b-guy-vesp]]",
        "The writing is in the Anglo-Norman hands of the last third of the twelfth century. Judging by the way they spelt Welsh names and the Old Welsh boundary clauses, the scribes may not have had a very secure grasp of Cymraeg, but a corrector checked their work at the time against the older books they were copying.[[cite:f11b-guy-vesp]]",
        "## The Scribes and Their Editor",
        "At least nine scribes worked on it, and some of them each wrote whole Lives on their own: one wrote the second Life of Dyfrig, another the Lives of Brynach, Padarn, Clydog and Cybi, and another the Life of Tathan of Caerwent. Two more took turns, stint by stint, to write the Life of Dewi.[[cite:f11b-guy-vesp]]",
        "Only one scribe, known as A, appears in many places, and he seems to have been the editor of the whole collection, perhaps a senior monk, for his hand looks a little old-fashioned beside the others. He wrote the first two quires with the calendar and the last four Lives, and he may have written a final quire that is now lost, for the Life of Brendan stops before its end.[[cite:f11b-guy-vesp]]",
        "The book has passed through many hands. Someone whose name is lost wrote notes in it in the fifteenth century, before Sir John Price read it in the sixteenth, and in Sir Robert Cotton’s library it was bound together with two other books: excerpts from Bede’s Ecclesiastical History, written in England in the middle of the twelfth century, and the letter book of Wulfstan, bishop of Worcester and archbishop of York, who died in 1023.[[cite:f11b-guy-vesp]]",
        "## Why Cadog Fills the Book",
        "One saint fills more of the book than any other. The Life of Cadog of Llancarfan runs across five of its fourteen quires, and the makers made it longer still, adding passages from Caradog of Llancarfan’s revised Life and a whole cartulary of documents from Llancarfan, which scribe A wrote into a gap left for it.[[cite:f11b-guy-vesp]]",
        "The reason lay close to home. Monmouth priory owned the church of St Cadog in Monmouth, where the monks worshipped while their priory was being built, and the nearby church of Llangattock-Vibon-Avel. St Peter’s Abbey at Gloucester, which held churches of Cadog, Gwynllyw, Padarn and Tathan, shaped the book too, and the second Life of Dyfrig was written by a Gloucester monk named Benedict. Even the calendar shows the hand of Gloucester, for its saints Ailwyn and Cynidr were patrons of churches that St Peter’s held.[[cite:f11b-guy-vesp]]",
        "Kathleen Hughes argued that the book was not made for the services of the church but for history: to record whatever traditions of the Welsh saints its makers could find. That is why it reaches so widely, from Dewi and Teilo to Brendan the voyager.[[cite:f11b-guy-vesp]]",
        "## A Cornish Word List",
        "The book holds one more treasure. Beside the calendar is the Vocabularium Cornicum, a word list that is the most substantial text in Old Cornish to survive, and Barry Lewis has suggested that it came to Monmouth through the priory’s links with the church of St Kew in Cornwall.[[cite:f11b-guy-vesp]]",
        "So a book made at Monmouth for the saints of Wales keeps, as well, the fullest record of Old Cornish, the speech of the Britons across the Severn Sea, bound into the same covers as Dewi, Cadog and Teilo.[[cite:f11b-guy-vesp]]",
    ],
    cy=[
        "## Fe’i gwnaed yn Nhrefynwy",
        "Mae tudalennau’r llyfr ei hun yn dweud ble y’i gwnaed. Sefydlwyd priordy Trefynwy gan Wihenoc, arglwydd Trefynwy, tua 1080, ac yn 1953 cafodd Silas Harris y prawf yn y calendr: gŵyl Sant Dochelinus, sant prin a anrhydeddid yn fam-dŷ’r priordy, Saint-Florent yn Saumur, a nodyn am farw gŵr o Awre, yn Fforest y Ddena, yr oedd ei heglwys yn eiddo i’r priordy.[[cite:f11b-guy-vesp]]",
        "Mae’r ysgrifen mewn llawiau Eingl-Normanaidd o draean olaf y ddeuddegfed ganrif. A barnu wrth y ffordd y sillafent enwau Cymraeg a chymalau ffin Hen Gymraeg, efallai nad oedd gan yr ysgrifwyr afael sicr iawn ar y Gymraeg, ond gwiriodd cywirydd eu gwaith ar y pryd yn erbyn yr hen lyfrau yr oeddent yn eu copïo.[[cite:f11b-guy-vesp]]",
        "## Yr ysgrifwyr a’u golygydd",
        "Bu o leiaf naw ysgrifydd wrthi, ac ysgrifennodd rhai ohonynt fucheddau cyfan ar eu pen eu hunain: un ail Fuchedd Dyfrig, un arall Fucheddau Brynach, Padarn, Clydog a Chybi, ac un arall Fuchedd Tathan o Gaer-went. Cymerodd dau arall eu tro, ran wrth ran, i ysgrifennu Buchedd Dewi.[[cite:f11b-guy-vesp]]",
        "Dim ond un ysgrifydd, a elwir yn A, sy’n ymddangos mewn llawer man, ac mae’n debyg mai ef oedd golygydd yr holl gasgliad, mynach hŷn efallai, oherwydd mae ei law braidd yn henffasiwn wrth ochr y lleill. Ysgrifennodd y ddau gwir cyntaf gyda’r calendr a’r pedair buchedd olaf, ac efallai iddo ysgrifennu cwir olaf a gollwyd, oherwydd mae Buchedd Brendan yn peidio cyn ei diwedd.[[cite:f11b-guy-vesp]]",
        "Bu’r llyfr drwy lawer llaw. Ysgrifennodd rhywun y collwyd ei enw nodiadau ynddo yn y bymthegfed ganrif, cyn i Syr John Prys ei ddarllen yn yr unfed ganrif ar bymtheg, ac yn llyfrgell Syr Robert Cotton fe’i rhwymwyd ynghyd â dau lyfr arall: detholiadau o Hanes Eglwysig Beda, a ysgrifennwyd yn Lloegr yng nghanol y ddeuddegfed ganrif, a llyfr llythyrau Wulfstan, esgob Caerwrangon ac archesgob Efrog, a fu farw yn 1023.[[cite:f11b-guy-vesp]]",
        "## Pam mae Cadog yn llenwi’r llyfr",
        "Mae un sant yn llenwi mwy o’r llyfr na neb arall. Mae Buchedd Cadog o Lancarfan yn ymestyn dros bump o’i bedwar cwir ar ddeg, a gwnaeth y gwneuthurwyr hi’n hwy fyth, gan ychwanegu darnau o fuchedd ddiwygiedig Caradog o Lancarfan a chartwlari cyfan o ddogfennau Llancarfan, a ysgrifennodd ysgrifydd A i fwlch a adawyd ar ei gyfer.[[cite:f11b-guy-vesp]]",
        "Roedd y rheswm yn agos i gartref. Roedd priordy Trefynwy yn berchen ar eglwys Sant Cadog yn Nhrefynwy, lle addolai’r mynachod tra codid eu priordy, ac ar eglwys Llangatwg Feibion Afel gerllaw. Llywiwyd y llyfr hefyd gan Abaty Sant Pedr yng Nghaerloyw, a ddaliai eglwysi Cadog, Gwynllyw, Padarn a Thathan, ac ysgrifennwyd ail Fuchedd Dyfrig gan fynach o Gaerloyw o’r enw Benedict. Mae hyd yn oed y calendr yn dangos llaw Caerloyw, oherwydd roedd ei saint Ailwyn a Chynidr yn noddsaint eglwysi a ddaliai abaty Sant Pedr.[[cite:f11b-guy-vesp]]",
        "Dadleuodd Kathleen Hughes na wnaed y llyfr ar gyfer gwasanaethau’r eglwys ond er mwyn hanes: i gofnodi pa draddodiadau am saint Cymru bynnag y gallai ei wneuthurwyr eu cael. Dyna pam y mae’n cyrraedd mor eang, o Ddewi a Theilo hyd Frendan y mordeithiwr.[[cite:f11b-guy-vesp]]",
        "## Rhestr eiriau Gernyweg",
        "Mae un trysor arall yn y llyfr. Wrth ochr y calendr mae’r Vocabularium Cornicum, rhestr eiriau sef y testun helaethaf mewn Hen Gernyweg sydd wedi goroesi, ac awgrymodd Barry Lewis iddi ddod i Drefynwy drwy gysylltiadau’r priordy ag eglwys St Kew yng Nghernyw.[[cite:f11b-guy-vesp]]",
        "Felly mae llyfr a wnaed yn Nhrefynwy i saint Cymru yn cadw hefyd y cofnod llawnaf o Hen Gernyweg, iaith y Brythoniaid dros Fôr Hafren, wedi’i rwymo yn yr un cloriau â Dewi, Cadog a Theilo.[[cite:f11b-guy-vesp]]",
    ],
)

ADD["town:town-caldicot"] = dict(
    en=[
        "## Reading the Walls",
        "Walk round the walls and the castle’s long story can be read in its stone. It is built almost wholly of local rubble faced with squared blocks of local gritstone, and the round goes from the Great Gatehouse to the South West Tower, the de Bohun Gateway, the keep, the Woodstock Tower, the South East Tower and the Great Hall.[[cite:f11b-cadw-caldicot]]",
        "The keep is a great round tower of three storeys, with a D-shaped tower on its outer side that rises as a look-out. The de Bohun Gateway has the rare feature of an arched gateway opening to the outside, like one at Pembroke.[[cite:f11b-cadw-caldicot]]",
        "Not every writer agrees how the castle came to the Cobbs. The historian Bradney wrote that the Crown sold it to Charles Lewis of St Pierre in 1857, and that Lewis sold it to J. R. Cobb in 1891.[[cite:f11b-cadw-caldicot]]",
        "## The Market of the Silures",
        "Caldicot’s neighbour has a far older story. Close by lies Caerwent, Venta Silurum, founded about AD 75–80 as a town of the Silures, the people of this land, who took up Roman ways after the conquest. It was a busy market town with public baths, laid out on a Roman grid, and its walls still stand up to 5 metres high.[[cite:g09-cadw-caerwent]]",
        "Venta Silurum, the ‘Market of the Silures’, was the capital of their canton and the seat of its local government. The hillfort of Llanmelin, 1 mile north of Caerwent, may have been their centre before Rome, and digs in the 1930s and in 2012 showed that it was lived in during the second half of the first century.[[cite:g43-guest-caerwent]]",
        "The Silures left their own words in stone. A pedestal of Bath stone found on the village green at Caerwent in 1903, and now in the church, was set up shortly before AD 220 ‘by decree of the council, the canton of the Silures’, in honour of Tiberius Claudius Paulinus, once legate of the Second Augustan Legion and later governor in Gaul.[[cite:f7c-rib-311]]",
        "## Tathan’s School",
        "When the Romans had gone, Caerwent became a place of learning. The Life of Tathan, one of the Lives of the saints of Wales, records that Caradog, king of the two Gwents, came to Tathan with twenty-four soldiers and asked him to come to Gwent and govern a school there.[[cite:sp-ynyr-gwent-tathan]]",
        "Scholars came to him from every part to learn the seven sciences, and the king gave him a field to preach in. By the gift of Ynyr, the king’s son, Tathan founded a church there in honour of the Holy Trinity, with twelve canons, and the church of Caerwent today bears the names of St Stephen and St Tathan.[[cite:sp-ynyr-gwent-tathan,g71-cadw-caerwent-church]] A church is recorded there before the Normans, and perhaps a Christian congregation in Roman times; its font is a Norman tub font, re-cut, and its oak pulpit of 1632 was the gift of Sir Charles Williams of Llangibby.[[cite:g71-cadw-caerwent-church]]",
        "## The Tunnel Under the Severn",
        "In the nineteenth century the estuary below Caldicot became the scene of a great work of engineering. The Severn Tunnel, four miles long and twin-tracked, carried the Great Western main line under the water, and for more than a hundred years it was the longest main-line railway tunnel in Britain.[[cite:g84-nr-severn]]",
        "It opened to goods trains on 1 September 1886 and to passengers on 1 December 1886, and on that first passenger day William George Frost of Tongwynlais became the first passenger from Wales to travel through it.[[cite:g84-mw-severnticket]] At Sudbrook, along the shore from Caldicot, the pumping station still lifts more than ten million gallons of spring water out of the tunnel every day.[[cite:g84-nr-severn]]",
        "So the low country by the Nedern holds every age, from the boat of about 1,800 BC found across the brook from the castle, through the market of the Silures and the saint’s school, to the castle of the de Bohuns and the railway beneath the sea.[[cite:g09-coflein-caldicotlake,i-intarch-plankboats]]",
    ],
    cy=[
        "## Darllen y muriau",
        "Cerddwch o amgylch y muriau a gellir darllen hanes hir y castell yn ei gerrig. Mae wedi’i godi bron i gyd o rwbel lleol wedi’i wynebu â blociau sgwâr o dywodfaen grut lleol, ac mae’r daith yn mynd o’r Porthdy Mawr i’r Tŵr De-orllewin, Porth de Bohun, y gorthwr, Tŵr Woodstock, y Tŵr De-ddwyrain a’r Neuadd Fawr.[[cite:f11b-cadw-caldicot]]",
        "Tŵr crwn mawr tri llawr yw’r gorthwr, gyda thŵr siâp D ar ei ochr allanol sy’n codi’n wylfa. Mae gan Borth de Bohun nodwedd brin, porth bwaog yn agor tua’r tu allan, fel un ym Mhenfro.[[cite:f11b-cadw-caldicot]]",
        "Nid yw pob awdur yn cytuno sut y daeth y castell i deulu Cobb. Ysgrifennodd yr hanesydd Bradney i’r Goron ei werthu i Charles Lewis o St Pierre yn 1857, ac i Lewis ei werthu i J. R. Cobb yn 1891.[[cite:f11b-cadw-caldicot]]",
        "## Marchnad y Silwriaid",
        "Mae gan gymydog Cil-y-coed hanes llawer hŷn. Gerllaw mae Caer-went, Venta Silurum, a sefydlwyd tua 75–80 OC yn dref i’r Silwriaid, pobl y wlad hon, a fabwysiadodd ffyrdd Rhufain wedi’r goresgyniad. Roedd yn dref farchnad brysur â baddonau cyhoeddus, wedi’i gosod ar grid Rhufeinig, ac mae ei muriau’n sefyll hyd at 5 metr o uchder o hyd.[[cite:g09-cadw-caerwent]]",
        "Venta Silurum, ‘Marchnad y Silwriaid’, oedd prifddinas eu canton a sedd ei llywodraeth leol. Efallai mai bryngaer Llanmelin, 1 filltir i’r gogledd o Gaer-went, oedd eu canolfan cyn Rhufain, a dangosodd cloddiadau yn yr 1930au ac yn 2012 fod pobl yn byw yno yn ail hanner y ganrif gyntaf.[[cite:g43-guest-caerwent]]",
        "Gadawodd y Silwriaid eu geiriau eu hunain mewn carreg. Codwyd pedestal o garreg Caerfaddon a gafwyd ar lawnt y pentref yng Nghaer-went yn 1903, ac sydd bellach yn yr eglwys, ychydig cyn 220 OC ‘drwy ddyfarniad y cyngor, canton y Silwriaid’, er anrhydedd i Tiberius Claudius Paulinus, a fu’n llengad yr Ail Leng Awgwstaidd ac wedyn yn llywodraethwr yng Ngâl.[[cite:f7c-rib-311]]",
        "## Ysgol Tathan",
        "Wedi i’r Rhufeiniaid fynd, daeth Caer-went yn ganolfan dysg. Mae Buchedd Tathan, un o fucheddau saint Cymru, yn adrodd i Garadog, brenin y ddwy Went, ddod at Dathan gyda phedwar ar hugain o filwyr a gofyn iddo ddod i Went i lywodraethu ysgol yno.[[cite:sp-ynyr-gwent-tathan]]",
        "Deuai ysgolheigion ato o bob cwr i ddysgu’r saith gwyddor, a rhoddodd y brenin gae iddo i bregethu ynddo. Drwy rodd Ynyr, mab y brenin, sefydlodd Tathan eglwys yno er anrhydedd i’r Drindod Sanctaidd, gyda deuddeg canon, ac mae eglwys Caer-went heddiw yn dwyn enwau Sant Steffan a Sant Tathan.[[cite:sp-ynyr-gwent-tathan,g71-cadw-caerwent-church]] Cofnodir eglwys yno cyn y Normaniaid, a chynulleidfa Gristnogol efallai yn oes Rhufain; bedyddfaen twba Normanaidd wedi’i ail-naddu sydd ganddi, a rhodd Syr Charles Williams o Langybi oedd ei phulpud derw o 1632.[[cite:g71-cadw-caerwent-church]]",
        "## Y twnnel dan Hafren",
        "Yn y bedwaredd ganrif ar bymtheg daeth yr aber islaw Cil-y-coed yn llwyfan i gamp beirianyddol fawr. Cariai Twnnel Hafren, pedair milltir o hyd â dau drac, brif lein y Great Western dan y dŵr, ac am fwy na chanrif ef oedd y twnnel rheilffordd prif lein hiraf ym Mhrydain.[[cite:g84-nr-severn]]",
        "Agorodd i drenau nwyddau ar 1 Medi 1886 ac i deithwyr ar 1 Rhagfyr 1886, ac ar ddiwrnod cyntaf y teithwyr daeth William George Frost o Dongwynlais yn deithiwr cyntaf o Gymru i deithio drwyddo.[[cite:g84-mw-severnticket]] Yn Sudbrook, ar hyd y lan o Gil-y-coed, mae’r orsaf bwmpio yn dal i godi mwy na deg miliwn galwyn o ddŵr ffynnon o’r twnnel bob dydd.[[cite:g84-nr-severn]]",
        "Felly mae’r tir isel wrth y Nedern yn dal pob oes, o’r cwch o tua 1,800 CC a gafwyd dros y nant o’r castell, drwy farchnad y Silwriaid ac ysgol y sant, hyd gastell teulu de Bohun a’r rheilffordd dan y môr.[[cite:g09-coflein-caldicotlake,i-intarch-plankboats]]",
    ],
)

ADD["person:john-meurig-thomas"] = dict(
    en=[
        "## From Swansea to Bangor",
        "Behind the honours lay a lifetime of patient work at the bench, and it began in Wales. The miner’s son took his first degree in chemistry at Swansea in 1954. At Bangor, from 1958, he studied how dislocations, tiny faults in the order of a crystal, change the chemical, electronic and excitonic properties of solids.[[cite:f11b-swansea-jmt]]",
        "He was one of the first to use the electron microscope as a tool of chemistry, reading from the surfaces of minerals and crystal hydrates where their reactions took place. This work made him one of the founders of solid-state chemistry.[[cite:f11b-swansea-jmt]]",
        "## Diamond, Clay and Crystal",
        "At Aberystwyth, between 1969 and 1978, he worked out the surface chemistry of diamond, of clay minerals, of metals and of the layered solids called intercalates. To do it he pioneered the use of ultraviolet and X-ray photoelectron spectroscopy, which reads the atoms at a surface by the electrons that light drives out of them.[[cite:f11b-swansea-jmt]]",
        "There too he began the field of crystal engineering of organic molecules, the building of crystals by design. It was the Aberystwyth years that made his name across the world.[[cite:f11b-swansea-jmt,g56-standrews-jmt]]",
        "## Zeolites at Cambridge",
        "As head of physical chemistry at Cambridge from 1978 to 1986 he turned to the zeolites and other nanoporous catalysts, solids threaded with tiny pores in which reactions take place. Using magic-angle-spinning NMR and high-resolution electron microscopy, he worked out their structures.[[cite:f11b-swansea-jmt]]",
        "The Learned Society of Wales, of which he was a founding fellow, wrote that he used electron microscopy and neutron diffraction to see how tiny features of a surface change a reaction, and that he led the way to green catalysts that make chemical processes less polluting and more efficient.[[cite:g56-lsw-jmt]]",
        "## A Teacher to the World",
        "His fame took him far beyond Wales and Cambridge. He gave more than a hundred named lectures across the world, among them those in honour of Rutherford in New Zealand, of Pauling at Caltech, Stanford and Oregon, and of Woodward at Harvard and Yale, and he held visiting chairs from Pisa and Paris to Cornell, Berkeley, Osaka and Jilin.[[cite:f11b-cam-jmt-2007]]",
        "He served the wider world of science too, as a government adviser on the Council on Applied Research and Development and as chairman of Chemical Research Applied to World Needs, part of the International Union of Pure and Applied Chemistry.[[cite:f11b-cam-jmt-2007]]",
        "At Cambridge, it was said, his coming transformed the teaching of physical chemistry, and a great part of his legacy lay in the students, fellows and colleagues he taught and guided into careers in universities and industry. In his last years he was still lecturing, and at St Andrews he held a packed hall spellbound with a lecture on the genius of Michael Faraday.[[cite:f11b-standrews-jmt]]",
        "## Light From the Synchrotron",
        "At the Royal Institution he was Fullerian Professor and Director of the Davy Faraday Research Laboratory as well as of the Institution itself, and there he used the brilliant light of the synchrotron to watch new catalysts for green chemistry and clean technology at work.[[cite:f11b-swansea-jmt]]",
        "His fellow scientists honoured him for it. By his seventy-fifth birthday in 2007 he was the most cited physical chemist in the United Kingdom and one of the world’s leading authorities on heterogeneous catalysis, and among his awards were the Willard Gibbs, Davy and Faraday medals.[[cite:g56-cam-jmt-2007]] The Willard Gibbs Gold Medal of the American Chemical Society came to him ‘for pioneering work in solid-state chemistry and materials science’; the last British scientist to win it before him had been James Colquhoun Irvine in 1926.[[cite:f11b-standrews-jmt]]",
        "He held more than forty honorary fellowships, and he was the first graduate of Swansea to receive the Royal Society’s Royal Medal.[[cite:g56-cam-jmt-2007,g56-lsw-jmt]] From the pit villages of the Gwendraeth to the laboratory of Davy and Faraday, the boy who did not have to go down the mine carried the name of Wales into the front rank of the science of his age.[[cite:g56-chemworld-jmt]]",
    ],
    cy=[
        "## O Abertawe i Fangor",
        "Y tu ôl i’r anrhydeddau roedd oes o waith amyneddgar yn y labordy, ac yng Nghymru y dechreuodd. Graddiodd mab y glöwr mewn cemeg yn Abertawe yn 1954. Ym Mangor, o 1958, astudiodd sut mae dadleoliadau, namau bach yn nhrefn crisial, yn newid priodweddau cemegol, electronig ac ecsitonig solidau.[[cite:f11b-swansea-jmt]]",
        "Roedd ymhlith y cyntaf i ddefnyddio’r microsgop electron fel offeryn cemeg, gan ddarllen o arwynebau mwynau a hydradau crisial ble roedd eu hadweithiau’n digwydd. Gwnaeth y gwaith hwn ef yn un o sylfaenwyr cemeg cyflwr solid.[[cite:f11b-swansea-jmt]]",
        "## Diemwnt, clai a chrisial",
        "Yn Aberystwyth, rhwng 1969 a 1978, datrysodd gemeg arwyneb diemwnt, mwynau clai, metelau a’r solidau haenog a elwir yn rhyngosodion. I wneud hynny arloesodd ddefnyddio sbectrosgopeg ffotoelectron uwchfioled a phelydr X, sy’n darllen yr atomau ar arwyneb drwy’r electronau y mae golau’n eu gyrru allan ohonynt.[[cite:f11b-swansea-jmt]]",
        "Yno hefyd y dechreuodd faes peirianneg grisial moleciwlau organig, codi crisialau wrth gynllun. Blynyddoedd Aberystwyth a wnaeth ei enw ar draws y byd.[[cite:f11b-swansea-jmt,g56-standrews-jmt]]",
        "## Seolitau yng Nghaergrawnt",
        "Fel pennaeth cemeg ffisegol yng Nghaergrawnt rhwng 1978 a 1986 trodd at y seolitau a chatalyddion nanomandyllog eraill, solidau yn llawn mandyllau bach lle mae adweithiau’n digwydd. Gan ddefnyddio NMR troelli ongl hud a microsgopeg electron cydraniad uchel, datrysodd eu hadeiledd.[[cite:f11b-swansea-jmt]]",
        "Ysgrifennodd Cymdeithas Ddysgedig Cymru, yr oedd yn un o’i chymrodyr sefydlu, iddo ddefnyddio microsgopeg electron a diffreithiant niwtronau i weld sut mae nodweddion bach ar arwyneb yn newid adwaith, ac iddo arwain y ffordd at gatalyddion gwyrdd sy’n gwneud prosesau cemegol yn llai llygrol ac yn fwy effeithlon.[[cite:g56-lsw-jmt]]",
        "## Athro i’r byd",
        "Aeth ei enw ag ef ymhell y tu hwnt i Gymru a Chaergrawnt. Traddododd fwy na chant o ddarlithoedd enwog ar draws y byd, yn eu plith rai er anrhydedd i Rutherford yn Seland Newydd, i Pauling yn Caltech, Stanford ac Oregon, ac i Woodward yn Harvard ac Iâl, a bu’n athro gwadd o Pisa a Pharis i Cornell, Berkeley, Osaka a Jilin.[[cite:f11b-cam-jmt-2007]]",
        "Gwasanaethodd fyd ehangach gwyddoniaeth hefyd, fel cynghorydd i’r llywodraeth ar y Cyngor Ymchwil a Datblygu Cymhwysol ac fel cadeirydd Chemical Research Applied to World Needs, rhan o’r Undeb Rhyngwladol Cemeg Bur a Chymhwysol.[[cite:f11b-cam-jmt-2007]]",
        "Yng Nghaergrawnt, meddid, trawsnewidiodd ei ddyfodiad y dysgu ar gemeg ffisegol, a rhan fawr o’i etifeddiaeth oedd y myfyrwyr, y cymrodyr a’r cydweithwyr a ddysgodd ac a dywysodd i yrfaoedd mewn prifysgolion a diwydiant. Yn ei flynyddoedd olaf roedd yn dal i ddarlithio, ac yn St Andrews cyfareddodd neuadd lawn â darlith ar athrylith Michael Faraday.[[cite:f11b-standrews-jmt]]",
        "## Golau o’r synchrotron",
        "Yn y Sefydliad Brenhinol roedd yn Athro Fuller ac yn Gyfarwyddwr Labordy Ymchwil Davy Faraday yn ogystal â’r Sefydliad ei hun, ac yno defnyddiodd olau llachar y synchrotron i wylio catalyddion newydd ar gyfer cemeg werdd a thechnoleg lân wrth eu gwaith.[[cite:f11b-swansea-jmt]]",
        "Anrhydeddodd ei gyd-wyddonwyr ef am hynny. Erbyn ei ben-blwydd yn saith deg pump yn 2007 ef oedd y cemegydd ffisegol a ddyfynnid amlaf yn y Deyrnas Unedig ac un o awdurdodau blaenaf y byd ar gatalysis heterogenaidd, ac ymhlith ei wobrau roedd medalau Willard Gibbs, Davy a Faraday.[[cite:g56-cam-jmt-2007]] Daeth Medal Aur Willard Gibbs Cymdeithas Gemegol America iddo ‘for pioneering work in solid-state chemistry and materials science’; yr olaf o wyddonwyr Prydain i’w hennill o’i flaen oedd James Colquhoun Irvine yn 1926.[[cite:f11b-standrews-jmt]]",
        "Daliai fwy na deugain o gymrodoriaethau er anrhydedd, ac ef oedd y graddedig cyntaf o Abertawe i dderbyn Medal Frenhinol y Gymdeithas Frenhinol.[[cite:g56-cam-jmt-2007,g56-lsw-jmt]] O bentrefi glofaol y Gwendraeth i labordy Davy a Faraday, cariodd y bachgen na fu raid iddo fynd i lawr y pwll enw Cymru i reng flaen gwyddoniaeth ei oes.[[cite:g56-chemworld-jmt]]",
    ],
)

ADD["town:town-dolwyddelan"] = dict(
    en=[
        "## The Castle in the Records",
        "After Edward’s men came the antiquaries, and they too set down what they found. Samuel Lewis, writing in 1849, recorded that Iorwerth, son of Owain Gwynedd, was lord of Dolwyddelan and lived there about 1169, and that here his son Llywelyn the Great was born, who was owned as prince in 1184 and reigned gloriously for fifty-six years.[[cite:f11b-lewis-dolwyddelan]]",
        "The castle Lewis saw had two square towers with the castle yard between them, built of the stone of the country on a steep rock. Its keep, of local grit and slate rubble on a sloping base, held two great chambers, one on each floor, over a basement reached by a trapdoor, and the west tower beyond it stood much ruined.[[cite:f11b-lewis-dolwyddelan,ct-gatehouse-dolwyddelan]]",
        "## Maredudd ab Ieuan Comes to the Castle",
        "Two centuries after the princes, the castle found a new master. In the time of Henry VII, Maredudd ab Ieuan, forefather of the Wynns of Gwydir, bought the lease of the castle and the friths of Dolwyddelan from the executors of Sir Ralph Berkinnet, and moved his home into the castle, which was then partly fit to live in.[[cite:f11b-wynn-gwydir]]",
        "Sir John Wynn of Gwydir, writing the history of his family, told why he came. Maredudd might have gone home to his inheritance in Eifionydd, but there, Wynn wrote, was ‘nothing but killing and fighting’. Nant Conwy was then all forest, rough and wide, empty of people and overgrown with woods.[[cite:f11b-wynn-gwydir]]",
        "Lewis wrote that Maredudd kept an armed force with him and brought order and peace to the district, and that he built the strong house of Penamnaen a mile from the castle. So the castle where Llywelyn the Great was born became for a time the chief home of the forefather of the Wynns of Gwydir.[[cite:f11b-lewis-dolwyddelan]]",
        "## The Church and the Brass",
        "Maredudd built the church of St Gwyddelan, forty-eight feet by twenty-four, so solidly that Lewis thought it would prove the most lasting monument of his deeds. He died on 18 March 1525 and was buried there, and later Robert Wynne, uncle of Sir John Wynn, added a small chapel on its south side. In Lewis’s day an engraved brass had lately come to light.[[cite:f11b-lewis-dolwyddelan]]",
        "## Slate, Fairs and the Bible",
        "In 1849 the parish had 754 people. The Lledr ran through it, its valleys were fertile and well farmed, a few slate quarries gave work to about fifty, and cattle fairs were held on 16 April, 15 August and 20 September.[[cite:f11b-lewis-dolwyddelan]]",
        "The parish ran four miles by three, bordering Meirionnydd on the south and reaching west to the mountains of Snowdon. The Lledr, fed by streams from the hills, flowed east through it to join the Conwy near Capel Garmon. Its land rose into lofty heights, mostly mountain apart from the valleys, where barley and oats were grown, and oak and ash were the trees of its woods.[[cite:f11b-lewis-dolwyddelan]]",
        "By then the whole parish but three small freeholds belonged to Lord Willoughby de Eresby, the owner who had repaired the castle. The people had chapels of the Calvinistic Methodists and the Independents, a Church school and four Sunday schools, and old gifts still helped the poor: £60 left by Elinor Thomas in 1735 and £12 by Maurice Pritchard in 1796.[[cite:f11b-lewis-dolwyddelan]]",
        "Over the hill lies Wybrnant, which Sir John Wynn counted part of the township of Dolwyddelan.[[cite:f11b-wynn-gwydir]] At Tŷ Mawr, Wybrnant, in the parish of Penmachno, William Morgan was born, the son of a tenant on the Gwydir estates, and in 1588 he gave Wales its Bible in Cymraeg.[[cite:pt-morgan-dwb,lt-dwb-morgan]]",
        "So the valley that cradled Llywelyn the Great also bred the scholar who, Wynn wrote, was brought up in learning at Gwydir and became Bishop of Llandaf and then of St Asaph.[[cite:f11b-wynn-gwydir]]",
    ],
    cy=[
        "## Y castell yn y cofnodion",
        "Wedi gwŷr Edward daeth yr hynafiaethwyr, a chofnodasant hwythau’r hyn a gawsant. Cofnododd Samuel Lewis, yn ysgrifennu yn 1849, mai Iorwerth, mab Owain Gwynedd, oedd arglwydd Dolwyddelan a’i fod yn byw yno tua 1169, ac mai yma y ganwyd ei fab Llywelyn Fawr, a gydnabuwyd yn dywysog yn 1184 ac a deyrnasodd yn ogoneddus am 56 mlynedd.[[cite:f11b-lewis-dolwyddelan]]",
        "Roedd gan y castell a welodd Lewis ddau dŵr sgwâr a’r beili rhyngddynt, wedi’u codi o garreg y wlad ar graig serth. Yn ei orthwr, o rwbel grut a llechfaen lleol ar sylfaen ar oledd, roedd dwy siambr fawr, un ar bob llawr, uwchben seler y deuid iddi drwy ddrws trap, ac roedd y tŵr gorllewinol y tu hwnt iddo yn adfail mawr.[[cite:f11b-lewis-dolwyddelan,ct-gatehouse-dolwyddelan]]",
        "## Maredudd ab Ieuan yn dod i’r castell",
        "Ddwy ganrif wedi’r tywysogion, cafodd y castell feistr newydd. Yn amser Harri VII prynodd Maredudd ab Ieuan, cyndad Wyniaid Gwydir, brydles y castell a ffriddoedd Dolwyddelan gan ysgutorion Syr Ralph Berkinnet, a symud ei gartref i’r castell, a oedd yn rhannol gyfannedd bryd hynny.[[cite:f11b-wynn-gwydir]]",
        "Adroddodd Syr John Wynn o Wydir, wrth ysgrifennu hanes ei deulu, pam y daeth. Gallai Maredudd fod wedi mynd adref i’w etifeddiaeth yn Eifionydd, ond yno, meddai Wynn, nid oedd ‘dim ond lladd ac ymladd’. Fforest oedd Nant Conwy i gyd bryd hynny, garw ac eang, yn wag o bobl ac yn llawn coed.[[cite:f11b-wynn-gwydir]]",
        "Ysgrifennodd Lewis i Faredudd gadw llu arfog gydag ef a dod â threfn a heddwch i’r fro, ac iddo godi tŷ cadarn Penamnaen filltir o’r castell. Felly daeth y castell lle ganwyd Llywelyn Fawr am gyfnod yn brif gartref i gyndad Wyniaid Gwydir.[[cite:f11b-lewis-dolwyddelan]]",
        "## Yr eglwys a’r pres",
        "Cododd Maredudd eglwys Sant Gwyddelan, wyth troedfedd a deugain wrth bedair ar hugain, mor gadarn nes tybio Lewis mai hi fyddai cofeb fwyaf parhaol ei weithredoedd. Bu farw ar 18 Mawrth 1525 ac fe’i claddwyd yno, ac yn ddiweddarach ychwanegodd Robert Wynne, ewythr Syr John Wynn, gapel bach ar ei hochr ddeheuol. Yn nyddiau Lewis roedd pres ysgythredig newydd ddod i’r golwg.[[cite:f11b-lewis-dolwyddelan]]",
        "## Llechi, ffeiriau a’r Beibl",
        "Yn 1849 roedd 754 o bobl yn y plwyf. Rhedai afon Lledr drwyddo, roedd ei ddyffrynnoedd yn ffrwythlon ac wedi’u trin yn dda, rhoddai ychydig o chwareli llechi waith i tua hanner cant, a chynhelid ffeiriau gwartheg ar 16 Ebrill, 15 Awst ac 20 Medi.[[cite:f11b-lewis-dolwyddelan]]",
        "Roedd y plwyf yn bedair milltir wrth dair, yn ffinio â Meirionnydd i’r de ac yn ymestyn i’r gorllewin hyd fynyddoedd yr Wyddfa. Llifai afon Lledr, a borthid gan nentydd o’r bryniau, i’r dwyrain drwyddo i ymuno â Chonwy ger Capel Garmon. Codai ei dir yn uchelfannau, yn fynydd gan mwyaf ond y dyffrynnoedd, lle tyfid haidd a cheirch, a derw ac onnen oedd coed ei goedwigoedd.[[cite:f11b-lewis-dolwyddelan]]",
        "Erbyn hynny roedd y plwyf i gyd ond tri rhydd-ddaliad bach yn eiddo i’r Arglwydd Willoughby de Eresby, y perchennog a atgyweiriodd y castell. Roedd gan y bobl gapeli’r Methodistiaid Calfinaidd a’r Annibynwyr, ysgol Eglwys a phedair ysgol Sul, ac roedd hen roddion yn dal i helpu’r tlodion: £60 a adawodd Elinor Thomas yn 1735 a £12 gan Maurice Pritchard yn 1796.[[cite:f11b-lewis-dolwyddelan]]",
        "Dros y bryn mae Wybrnant, a gyfrifai Syr John Wynn yn rhan o drefgordd Dolwyddelan.[[cite:f11b-wynn-gwydir]] Yn Nhŷ Mawr, Wybrnant, ym mhlwyf Penmachno, y ganwyd William Morgan, mab i ddeiliad ar ystadau Gwydir, ac yn 1588 rhoddodd i Gymru ei Beibl Cymraeg.[[cite:pt-morgan-dwb,lt-dwb-morgan]]",
        "Felly magodd y dyffryn a fu’n grud i Lywelyn Fawr hefyd yr ysgolhaig a fagwyd mewn dysg yng Ngwydir, meddai Wynn, ac a ddaeth yn Esgob Llandaf ac yna Llanelwy.[[cite:f11b-wynn-gwydir]]",
    ],
)

ADD["town:town-llanwddyn"] = dict(
    en=[
        "## The Parish Before the Lake",
        "Before the engineers came, Llanwddyn was a quiet parish of the hills. In 1849 it had 593 people in 19,400 acres, 13,600 of them common or waste, and it had once been a chapelry of Llanrhaeadr-ym-Mochnant.[[cite:f11b-lewis-llanwddyn]]",
        "Its vale ran about five miles long and between half a mile and a mile wide, and in winter it was often under water, as if the valley already knew what was coming. The village stood by the Afon Wddyn, a small river running into the Efyrnwy, sheltered by mountains on both sides.[[cite:f11b-lewis-llanwddyn]]",
        "Men worked two slate quarries, at Gallt Forgan near Rhiwargor and at Lluestwen, opened in 1830, though for want of good roads little slate was raised, and there were attempts to find lead. Fairs for cattle and horses were held on 8 May and 2 October.[[cite:f11b-lewis-llanwddyn]]",
        "Chapel life was strong: there were three Calvinistic Methodist chapels and one Wesleyan, each with its Sunday school, and an unknown giver had left £5 to be shared among the psalm-singers of the parish. The old church of St John, once a church of the Knights Hospitallers, stood among remarkably fine yew trees.[[cite:f11b-lewis-llanwddyn]]",
        "People said, too, that great treasure lay hidden somewhere in the parish, and that storms always rose to drive away anyone who went looking for it. Lewis thought the vale, if only it were drained, would be one of the most picturesque and fertile in that part of Wales.[[cite:f11b-lewis-llanwddyn]]",
        "The church living, with its glebe-house, was in the gift of the Earl of Powis, who shared its tithes with the Dean and Chapter of St Asaph. Old gifts helped the poor: David Humphreys left £30 in 1721, Ellis Davies the elder £15 in 1809 and Ellis Davies the younger £10, the interest shared out every year.[[cite:f11b-lewis-llanwddyn]]",
        "## The Day the Water Rose",
        "All this lay in the path of the Liverpool Corporation Waterworks Act of 1880. The new church of St Wddyn was consecrated on 27 November 1888, and the very next day the valves at the foot of the dam were closed and the lake began to fill.[[cite:dv-lakevyrnwy]]",
        "The water rose for a year. By November 1889 the lake was already overflowing the dam, and the old village lay deep beneath it.[[cite:dv-shropstar-vyrnwy]] Below the dam a new village was built for the people, and the new church of St Wddyn, paid for by Liverpool Corporation, was given a turret to hold the bell of old St John’s, carried down from the drowned village.[[cite:dv-coflein-llanwddyn]]",
        "## The Graves of the Old Village",
        "The living were not the only ones moved. The dead of the old graveyard, estimated at more than 2,330, were taken up when the dam was built. The local historian Carol Pearce found that only six were reburied one by one elsewhere, and that some two thousand others lie together in the new cemetery.[[cite:dv-mywelshpool-graves]]",
        "In recent years a memorial was unveiled at Llanwddyn to those unnamed dead, so that the people who lived, farmed and sang their psalms in the drowned valley are remembered where they lie.[[cite:dv-mywelshpool-graves]]",
        "## The Village Seen Again",
        "Sometimes the lake gives back a glimpse of what it hides. In the dry summer of 2022 the water fell so low that the old village of Llanwddyn could be seen again, more than 130 years after it was drowned.[[cite:dv-shropstar-vyrnwy]]",
        "For a while the people of the new village below the dam could look on the place their families had left, before the rains returned and the lake closed over it once more. The old village, with its forty houses, its three public houses, its corn mill and the church of St John, lies there still, under the water that has gone to Liverpool ever since.[[cite:dv-coflein-llanwddyn]]",
    ],
    cy=[
        "## Y plwyf cyn y llyn",
        "Cyn i’r peirianwyr ddod, plwyf tawel yn y bryniau oedd Llanwddyn. Yn 1849 roedd ynddo 593 o bobl mewn 19,400 erw, 13,600 ohonynt yn dir comin neu’n dir diffaith, a bu unwaith yn gapelaeth o Lanrhaeadr-ym-Mochnant.[[cite:f11b-lewis-llanwddyn]]",
        "Roedd ei ddyffryn tua phum milltir o hyd a rhwng hanner milltir a milltir o led, ac yn y gaeaf byddai’n aml dan ddŵr, fel petai’r cwm eisoes yn gwybod beth oedd i ddod. Safai’r pentref ger afon Wddyn, afon fach a redai i Efyrnwy, yng nghysgod mynyddoedd ar y ddwy ochr.[[cite:f11b-lewis-llanwddyn]]",
        "Gweithiai dynion ddwy chwarel lechi, yng Ngallt Forgan ger Rhiwargor ac yn Lluestwen, a agorwyd yn 1830, er na chodid fawr o lechi am nad oedd ffyrdd da, a bu ymdrechion i gael plwm. Cynhelid ffeiriau gwartheg a cheffylau ar 8 Mai a 2 Hydref.[[cite:f11b-lewis-llanwddyn]]",
        "Roedd bywyd y capel yn gryf: roedd tri chapel y Methodistiaid Calfinaidd ac un Wesle, pob un â’i ysgol Sul, ac roedd rhoddwr anhysbys wedi gadael £5 i’w rannu rhwng cantorion salmau’r plwyf. Safai hen eglwys Sant Ioan, a fu’n eglwys i Farchogion yr Ysbyty, ymhlith coed yw arbennig o braf.[[cite:f11b-lewis-llanwddyn]]",
        "Dywedai pobl hefyd fod trysor mawr ynghudd rywle yn y plwyf, a bod stormydd bob amser yn codi i yrru ymaith unrhyw un a âi i chwilio amdano. Tybiai Lewis, pe bai’r dyffryn ond yn cael ei ddraenio, y byddai ymhlith y prydferthaf a’r mwyaf ffrwythlon yn y rhan honno o Gymru.[[cite:f11b-lewis-llanwddyn]]",
        "Roedd bywoliaeth yr eglwys, gyda’i thŷ glebe, yn rhodd Iarll Powis, a rannai ei degwm â Deon a Chabidwl Llanelwy. Helpai hen roddion y tlodion: gadawodd David Humphreys £30 yn 1721, Ellis Davies yr hynaf £15 yn 1809 ac Ellis Davies yr ieuengaf £10, a rhennid y llog bob blwyddyn.[[cite:f11b-lewis-llanwddyn]]",
        "## Y diwrnod y cododd y dŵr",
        "Roedd hyn i gyd yn llwybr Deddf Gweithfeydd Dŵr Corfforaeth Lerpwl 1880. Cysegrwyd eglwys newydd Sant Wddyn ar 27 Tachwedd 1888, a’r diwrnod wedyn caewyd y falfiau wrth droed yr argae a dechreuodd y llyn lenwi.[[cite:dv-lakevyrnwy]]",
        "Cododd y dŵr am flwyddyn. Erbyn Tachwedd 1889 roedd y llyn eisoes yn gorlifo dros yr argae, a’r hen bentref yn gorwedd yn ddwfn odano.[[cite:dv-shropstar-vyrnwy]] Islaw’r argae codwyd pentref newydd i’r bobl, a rhoddwyd i eglwys newydd Sant Wddyn, ar draul Corfforaeth Lerpwl, glochdy bach i ddal cloch hen eglwys Sant Ioan, a ddaeth i lawr o’r pentref a foddwyd.[[cite:dv-coflein-llanwddyn]]",
        "## Beddau’r hen bentref",
        "Nid y byw yn unig a symudwyd. Codwyd meirw’r hen fynwent, dros 2,330 yn ôl amcangyfrif, pan godwyd yr argae. Cafodd yr hanesydd lleol Carol Pearce mai dim ond chwech a ailgladdwyd un wrth un mewn mannau eraill, a bod rhyw ddwy fil o’r lleill yn gorwedd gyda’i gilydd yn y fynwent newydd.[[cite:dv-mywelshpool-graves]]",
        "Yn ddiweddar dadorchuddiwyd cofeb yn Llanwddyn i’r meirw dienw hynny, fel bod y bobl a fu’n byw, yn ffermio ac yn canu eu salmau yn y cwm a foddwyd yn cael eu cofio lle maent yn gorwedd.[[cite:dv-mywelshpool-graves]]",
        "## Gweld y pentref eto",
        "Weithiau mae’r llyn yn rhoi cip yn ôl ar yr hyn y mae’n ei guddio. Yn haf sych 2022 gostyngodd y dŵr mor isel nes bod modd gweld hen bentref Llanwddyn eto, fwy na 130 o flynyddoedd wedi ei foddi.[[cite:dv-shropstar-vyrnwy]]",
        "Am ychydig gallai pobl y pentref newydd islaw’r argae edrych ar y lle a adawodd eu teuluoedd, cyn i’r glaw ddychwelyd a’r llyn gau drosto unwaith eto. Mae’r hen bentref, gyda’i ddeugain tŷ, ei dair tafarn, ei felin ŷd ac eglwys Sant Ioan, yno o hyd, dan y dŵr sydd wedi mynd i Lerpwl byth oddi ar hynny.[[cite:dv-coflein-llanwddyn]]",
    ],
)
