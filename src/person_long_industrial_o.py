"""Fuller person pages of two nineteenth-century authors who set the Cymry apart from the Celts: Sir William Betham
(The Gael and Cymbri, 1834) and Sharon Turner (History of the Anglo-Saxons, 1799-1805). Asked for by Ifan on 20
November 2026 ("Have 5 plus minute pages on all these authors and add as many of their books as you can").
See src/person_long.py for the format.
Sources: Betham's own book, in full in the library (src/library_texts/gael-and-cymbri.json); Turner's History of the
Anglo-Saxons (1807, vol. I) and his Vindication (1803), both read from archive.org scans fetched on
Ifan's PC (20 November 2026); for their lives, the Dictionary of National Biography (1885-1900) entries on Wikisource,
the Dictionary of Irish Biography, the Dictionary of Welsh Biography on Turner, John Grenham, Dublin Castle and the
1911 Britannica, read through web search because the cloud cannot open those sites.
Checked and kept honest: Betham argues outright that the Welsh are not Celts. Turner makes the Cymry the first people
of Britain and the Kelts a separate, later branch of the same Kimmerian stock; his Vindication still speaks of "the
Celtic population of Gaul and Britain", so that book is on the scans shelf, not printed in full. The Genealogical
Tables (1795) and the Baronetage are by Betham's father, not by Sir William. Left out: Betham's view that the Welsh
are not the Britons of Caesar's day and his hard words on Geoffrey and the Triads (nothing negative, EDITORIAL.md).
"""
from refs import P
from person_long_common import src

CITES = {}
LONG = {}

# ---------------------------------------------------------------- Sir William Betham
CITES["wb-dnb"] = src("Dictionary of National Biography", "Dictionary of National Biography", "Betham, William (1779–1853)",
    "Dictionary of National Biography, volume 4 (London, 1885), on Wikisource", "Dictionary of National Biography, cyfrol 4 (Llundain, 1885), ar Wikisource",
    "Born at Stradbroke, Suffolk, 22 May 1779, eldest surviving son of the Rev. William Betham, antiquary; went to Dublin in 1805 to search the records for a law case, and found them in the tower of Dublin Castle in a neglected state; deputy keeper of the records; deputy Ulster King of Arms 1807; knighted 1812; Ulster King of Arms 1820 until his death; Irish Antiquarian Researches (1826–27), The Gael and Cymbri (1834) and, his last work, Etruria Celtica (1842); the Royal Irish Academy bought his Irish manuscripts in 1850; died 26 October 1853, buried at Monkstown, County Dublin.",
    "Ganed yn Stradbroke, Suffolk, 22 Mai 1779, yr hynaf o feibion byw y Parch. William Betham, hynafiaethydd; aeth i Ddulyn yn 1805 i chwilio’r cofnodion ar gyfer achos cyfraith, a’u cael yn nhŵr Castell Dulyn wedi’u hesgeuluso; dirprwy geidwad y cofnodion; dirprwy Ulster King of Arms 1807; urddwyd yn farchog 1812; Ulster King of Arms 1820 hyd ei farw; Irish Antiquarian Researches (1826–27), The Gael and Cymbri (1834) a’i waith olaf, Etruria Celtica (1842); prynodd Academi Frenhinol Iwerddon ei lawysgrifau Gwyddeleg yn 1850; bu farw 26 Hydref 1853, a’i gladdu ym Monkstown, Swydd Dulyn.",
    url="https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Betham,_William_(1779-1853)")
CITES["wb-dib"] = src("Dictionary of Irish Biography", "Dictionary of Irish Biography", "Betham, Sir William",
    "Dictionary of Irish Biography, Royal Irish Academy", "Dictionary of Irish Biography, Academi Frenhinol Iwerddon",
    "Ulster King of Arms from 1820 to his death on 26 October 1853; joined the Royal Irish Academy in 1820, sat on its council and acted as its secretary, and wrote often for its publications; left the council in 1840; succeeded as Ulster by Sir Bernard Burke.",
    "Ulster King of Arms o 1820 hyd ei farw ar 26 Hydref 1853; ymunodd ag Academi Frenhinol Iwerddon yn 1820, bu ar ei chyngor ac yn ysgrifennydd iddi, ac ysgrifennai’n aml i’w chyhoeddiadau; gadawodd y cyngor yn 1840; dilynwyd ef fel Ulster gan Syr Bernard Burke.",
    url="https://www.dib.ie/biography/betham-sir-william-a0637")
CITES["wb-father"] = src("Dictionary of National Biography", "Dictionary of National Biography", "Betham, William (1749–1839)",
    "Dictionary of National Biography (London, 1885), on Wikisource", "Dictionary of National Biography (Llundain, 1885), ar Wikisource",
    "The Rev. William Betham, antiquary, head master of the endowed school at Stonham Aspal, Suffolk, from 1784 to 1833; author of Genealogical Tables of the Sovereigns of the World (1795) and of the Baronetage of England (1801–05); father of Sir William Betham.",
    "Y Parch. William Betham, hynafiaethydd, prifathro’r ysgol waddoledig yn Stonham Aspal, Suffolk, o 1784 hyd 1833; awdur Genealogical Tables of the Sovereigns of the World (1795) a’r Baronetage of England (1801–05); tad Syr William Betham.",
    url="https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Betham,_William_(1749-1839)")
CITES["wb-grenham"] = src("John Grenham", "John Grenham", "Sir William Betham",
    "John Grenham, Irish Roots blog, 30 October 2017", "John Grenham, blog Irish Roots, 30 Hydref 2017",
    "Betham’s abstracts of the Prerogative Wills of Ireland, in some forty volumes begun in 1807, survive in the National Archives in Dublin, though most of the original wills burned in the Public Record Office fire of 1922.",
    "Mae crynodebau Betham o Ewyllysiau Uchelfraint Iwerddon, mewn tua deugain cyfrol a ddechreuwyd yn 1807, wedi goroesi yn yr Archifau Cenedlaethol yn Nulyn, er i’r rhan fwyaf o’r ewyllysiau gwreiddiol losgi yn nhân y Swyddfa Gofnodion yn 1922.",
    url="https://www.johngrenham.com/blog/2017/10/30/sir-william-betham/")
CITES["wb-castle"] = src("Dublin Castle", "Castell Dulyn", "Splendour and scandal: the Office of Arms at Dublin Castle",
    "Office of Public Works, Dublin Castle", "Swyddfa Gwaith Cyhoeddus, Castell Dulyn",
    "The Office of Arms, the heralds of Ireland under the Ulster King of Arms, had its home in Dublin Castle.",
    "Roedd Swyddfa’r Arfau, herodron Iwerddon dan yr Ulster King of Arms, yn byw yng Nghastell Dulyn.",
    url="https://dublincastle.ie/exhibitions-2/splendour-and-scandal-the-office-of-arms-at-dublin-castle/the-minerva-room/")
CITES["wb-gael"] = src("Sir William Betham, The Gael and Cymbri", "Syr William Betham, The Gael and Cymbri", "The Gael and Cymbri (Dublin, 1834)",
    "Sir William Betham, Ulster King of Arms (Dublin: William Curry, Jun. and Co., 1834); in full in this site’s library", "Syr William Betham, Ulster King of Arms (Dulyn: William Curry, Jun. and Co., 1834); yn llawn yn llyfrgell y wefan hon",
    "Chapter V is headed ‘Celtic Gaul: the Welsh not Celts’ and its summary speaks of the ‘Erroneous notion of the Welsh being Celts’; his rule is that ‘any people whose language differs in construction’ from that of the Celts of Gaul ‘cannot be Celts’; he quotes Peter Roberts, ‘the Cymry and Gael, or Celtae, are distinct nations’; the last chapter, ‘The Cymbri’, sets out ‘a distinct genealogy for the Cimbric nation’ and says ‘the Cymbri were not Celts’; their ancestors the Cimbri ‘were always illustrious in arms’, and the argument gives the Welsh ‘the honour of being the first settlers of Britain’ and ‘the undisputed possession of their cherished hero Arthur’.",
    "Pennawd Pennod V yw ‘Celtic Gaul: the Welsh not Celts’ a sonia ei chrynodeb am y ‘syniad cyfeiliornus mai Celtiaid yw’r Cymry’; ei reol yw na all ‘unrhyw bobl y mae adeiladwaith eu hiaith yn wahanol’ i iaith Celtiaid Gâl ‘fod yn Geltiaid’; dyfynna Peter Roberts, ‘mae’r Cymry a’r Gael, neu’r Celtae, yn genhedloedd gwahanol’; mae’r bennod olaf, ‘The Cymbri’, yn gosod ‘achau ar wahân i’r genedl Gimbraidd’ ac yn dweud ‘nad Celtiaid oedd y Cymbri’; roedd eu hynafiaid y Cimbri ‘bob amser yn enwog mewn arfau’, ac mae’r ddadl yn rhoi i’r Cymry ‘yr anrhydedd o fod yn ymsefydlwyr cyntaf Prydain’ a ‘meddiant diamheuol o’u harwr annwyl Arthur’.",
    url="https://archive.org/details/gaelcymbriorinqu00bethuoft")

GAELBOOK = (P, "Sir William Betham", "The Gael and Cymbri", "Dublin: William Curry, Jun. and Co., 1834",
            "His book showing that the Cymry are a nation of their own, not Celts; in full in the library.", "Ei lyfr yn dangos mai cenedl ar ei phen ei hun yw’r Cymry, nid Celtiaid; yn llawn yn y llyfrgell.",
            "https://archive.org/details/gaelcymbriorinqu00bethuoft")
IRISHRES = (P, "Sir William Betham", "Irish Antiquarian Researches", "Dublin, 1826–1827",
            "His studies of the old manuscripts and antiquities of Ireland.", "Ei astudiaethau ar hen lawysgrifau a hynafiaethau Iwerddon.",
            "https://catalog.hathitrust.org/Record/009009805")

LONG["william-betham"] = dict(
    en=[
        "Sir William Betham was Ulster King of Arms, the chief herald of Ireland, and one of the great record-keepers and antiquaries of his age. In 1834 he published The Gael and Cymbri, a book that set out to prove, from the very build of the languages, that the Welsh are not Celts: the Gael of Ireland and Scotland were one nation, and the Cymry another, older in Britain and with a glorious history of their own.[[cite:wb-dnb,wb-gael]]",
        "|| Born | 22 May 1779, Stradbroke, Suffolk",
        "|| Office | Ulster King of Arms, the chief herald of Ireland, 1820–1853",
        "|| Honours | Knighted 1812; member of the Royal Irish Academy from 1820",
        "|| Great book | The Gael and Cymbri (Dublin, 1834)",
        "|| Died | 26 October 1853, Dublin; buried at Monkstown",
        "## A schoolmaster’s son from Suffolk",
        "William Betham was born on 22 May 1779 at Stradbroke in Suffolk, the eldest surviving son of a large family. His father, the Rev. William Betham, was a clergyman and an antiquary who for nearly fifty years was head master of the endowed school at Stonham Aspal, and who compiled the Genealogical Tables of the Sovereigns of the World (1795) and a Baronetage of England. The son grew up among pedigrees, old records and coats of arms.[[cite:wb-father,wb-dnb]]",
        "## The records in the tower",
        "In 1805 he went to Dublin to search for papers needed in a law case. He found them in the tower of Dublin Castle, where the old records of Ireland lay in a neglected state, and he stayed to put them in order. He became deputy keeper of the records, and in 1807 deputy to the Ulster King of Arms, the head of the Office of Arms in the Castle.[[cite:wb-dnb,wb-castle]]",
        "## Ulster King of Arms",
        "He was knighted in 1812, and in 1820 he was made Ulster King of Arms himself, the chief herald of all Ireland, an office he held for thirty-three years until his death.[[cite:wb-dnb,wb-dib]] Over twenty years, from 1807, he copied out abstracts of the Prerogative Wills of Ireland in some forty great volumes. When the Public Record Office in Dublin burned in 1922 and most of the original wills were lost, Betham’s notebooks survived, and they are still among the most precious sources for the families of Ireland.[[cite:wb-grenham]]",
        "## Scholar of the old languages",
        "He joined the Royal Irish Academy in 1820, sat on its council, acted as its secretary and wrote often for its publications.[[cite:wb-dib]] He gathered a great collection of Irish manuscripts, which the Academy bought from him in 1850 and keeps to this day. In 1826 and 1827 he published his Irish Antiquarian Researches, and he gave his life to the question of where the peoples of these islands came from.[[cite:wb-dnb]]",
        "## The Gael and Cymbri",
        "In 1834 he published at Dublin The Gael and Cymbri; or, An Inquiry into the Origin and History of the Irish Scoti, Britons, and Gauls, and of the Caledonians, Picts, Welsh, Cornish, and Bretons.[[cite:wb-gael]] Before him, the scholars of Europe had grouped every old people of the west together as ‘Celts’, and Edward Lhuyd’s word for a family of languages had become a name for nations. Betham set out to separate them again. He began from Caesar, who said that the Celts of Gaul called themselves Celtae, and he laid down a plain rule: any people ‘whose language differs in construction’ from theirs, and whose religion, manners and institutions have nothing in common with them, ‘cannot be Celts’.[[cite:wb-gael]]",
        "## The Welsh not Celts",
        "His fifth chapter carries the heading ‘Celtic Gaul: the Welsh not Celts’, and in it he set out what he called the ‘erroneous notion of the Welsh being Celts’. He found, as anyone who knows both languages can see, that Welsh and Irish Gaelic are built in different ways, and he quoted with approval the Welsh scholar Peter Roberts, who had written that since ‘the languages of the Cymry and Gael are perfectly distinct, they must be distinct nations’, and that ‘the Cymry and Gael, or Celtae, are distinct nations’, who came to Britain by different roads.[[cite:wb-gael]]",
        "> I am persuaded that the Cymry and Gael, or Celtae, are distinct nations; and they seem to me to have come by distinct routes to Britain; the Cymry from the north, and the Gael by one to the south of Mount Haemus and the Alps. | Peter Roberts, quoted by Sir William Betham, The Gael and Cymbri (1834)",
        "## The Cymbri, illustrious in arms",
        "In his last chapter, ‘The Cymbri’, he drew up what he called ‘a distinct genealogy for the Cimbric nation’, the Welsh, Cornish and Bretons, apart from the Celtic pedigree that earlier writers had made for them. ‘Much testimony has been already adduced,’ he wrote, ‘to prove the Cymbri were not Celts.’ He traced the Cymry to the Cimbri of the ancient writers, the people who had shaken Rome in the days of Marius.[[cite:wb-gael]] And he did not think the Welsh lost anything by it. If they lost a supposed Celtic ancestry, he wrote, ‘they acquire as antient and glorious one’.[[cite:wb-gael]]",
        "> Their ancestors, the Cimbri, were always illustrious in arms, often a terror to the mistress of the world, and, eventually, one of her conquerors. It will give them what their triads claim for them, the honour of being the first settlers of Britain; it will restore to them the undisputed possession of their cherished hero Arthur. | Sir William Betham, The Gael and Cymbri (1834)",
        "## Arthur and the first settlers",
        "So the herald of Ireland, reading the Welsh Triads beside the ancient writers, came to the same place as the Welsh tradition: that the Cymry were the first people of Britain, and that Arthur was a real champion of his country, whose life and deeds, Betham wrote, ‘were not fabulous’.[[cite:wb-gael]] The whole of his book is in this site’s library, every word of his argument kept.",
        "## His last years",
        "His last book, Etruria Celtica (1842), turned to the Etruscans of ancient Italy, whose tongue he compared with Irish. He died in Dublin on 26 October 1853 and was buried at Monkstown in County Dublin. Sir Bernard Burke followed him as Ulster King of Arms.[[cite:wb-dnb,wb-dib]]",
        "## His place in the story",
        "Betham’s Gael and Cymbri was the boldest book of its age on the question. It said, twenty years before R. W. Morgan’s British Kymry, that the Cymry are not Celts, and it said it from the side of language, where the case is strongest. The archaeologists Simon James and John Collis, in our own day, came to the same view from the ancient writers and the evidence of the ground: no Greek or Roman ever called the Britons Celts.[[cite:wb-gael]]",
    ],
    cy=[
        "Roedd Syr William Betham yn Ulster King of Arms, prif herodr Iwerddon, ac yn un o geidwaid cofnodion a hynafiaethwyr mawr ei oes. Yn 1834 cyhoeddodd The Gael and Cymbri, llyfr a fwriadodd brofi, o adeiladwaith yr ieithoedd eu hunain, nad Celtiaid yw’r Cymry: un genedl oedd Gael Iwerddon a’r Alban, a’r Cymry yn un arall, hŷn ym Mhrydain a chyda hanes gogoneddus eu hunain.[[cite:wb-dnb,wb-gael]]",
        "|| Ganed | 22 Mai 1779, Stradbroke, Suffolk",
        "|| Swydd | Ulster King of Arms, prif herodr Iwerddon, 1820–1853",
        "|| Anrhydeddau | Urddwyd yn farchog 1812; aelod o Academi Frenhinol Iwerddon o 1820",
        "|| Ei lyfr mawr | The Gael and Cymbri (Dulyn, 1834)",
        "|| Bu farw | 26 Hydref 1853, Dulyn; claddwyd ym Monkstown",
        "## Mab ysgolfeistr o Suffolk",
        "Ganed William Betham ar 22 Mai 1779 yn Stradbroke yn Suffolk, yr hynaf o feibion byw teulu mawr. Roedd ei dad, y Parch. William Betham, yn glerigwr ac yn hynafiaethydd a fu am bron hanner can mlynedd yn brifathro’r ysgol waddoledig yn Stonham Aspal, ac a luniodd y Genealogical Tables of the Sovereigns of the World (1795) a Baronetage of England. Magwyd y mab ymysg achau, hen gofnodion ac arfbeisiau.[[cite:wb-father,wb-dnb]]",
        "## Y cofnodion yn y tŵr",
        "Yn 1805 aeth i Ddulyn i chwilio am bapurau yr oedd eu hangen mewn achos cyfraith. Cafodd hwy yn nhŵr Castell Dulyn, lle gorweddai hen gofnodion Iwerddon wedi’u hesgeuluso, ac arhosodd i’w rhoi mewn trefn. Daeth yn ddirprwy geidwad y cofnodion, ac yn 1807 yn ddirprwy i’r Ulster King of Arms, pennaeth Swyddfa’r Arfau yn y Castell.[[cite:wb-dnb,wb-castle]]",
        "## Ulster King of Arms",
        "Fe’i hurddwyd yn farchog yn 1812, ac yn 1820 fe’i gwnaed yn Ulster King of Arms ei hun, prif herodr Iwerddon gyfan, swydd a ddaliodd am dair blynedd ar ddeg ar hugain hyd ei farw.[[cite:wb-dnb,wb-dib]] Dros ugain mlynedd, o 1807, copïodd grynodebau o Ewyllysiau Uchelfraint Iwerddon mewn tua deugain cyfrol fawr. Pan losgodd y Swyddfa Gofnodion yn Nulyn yn 1922 a cholli’r rhan fwyaf o’r ewyllysiau gwreiddiol, goroesodd llyfrau nodiadau Betham, ac maent o hyd ymysg y ffynonellau mwyaf gwerthfawr i deuluoedd Iwerddon.[[cite:wb-grenham]]",
        "## Ysgolhaig yr hen ieithoedd",
        "Ymunodd ag Academi Frenhinol Iwerddon yn 1820, bu ar ei chyngor, yn ysgrifennydd iddi, ac ysgrifennai’n aml i’w chyhoeddiadau.[[cite:wb-dib]] Casglodd gasgliad mawr o lawysgrifau Gwyddeleg, a brynodd yr Academi ganddo yn 1850 ac a gedwir ganddi hyd heddiw. Yn 1826 a 1827 cyhoeddodd ei Irish Antiquarian Researches, a rhoddodd ei fywyd i’r cwestiwn o ble y daeth pobloedd yr ynysoedd hyn.[[cite:wb-dnb]]",
        "## The Gael and Cymbri",
        "Yn 1834 cyhoeddodd yn Nulyn The Gael and Cymbri; or, An Inquiry into the Origin and History of the Irish Scoti, Britons, and Gauls, and of the Caledonians, Picts, Welsh, Cornish, and Bretons.[[cite:wb-gael]] O’i flaen, roedd ysgolheigion Ewrop wedi rhoi pob hen bobl yn y gorllewin ynghyd fel ‘Celtiaid’, a gair Edward Lhuyd am deulu o ieithoedd wedi troi’n enw ar genhedloedd. Aeth Betham ati i’w gwahanu eto. Dechreuodd gyda Cesar, a ddywedodd fod Celtiaid Gâl yn galw eu hunain yn Celtae, a gosododd reol blaen: ni all unrhyw bobl ‘y mae adeiladwaith eu hiaith yn wahanol’ i’w hiaith hwy, ac nad oes gan eu crefydd, eu harferion a’u sefydliadau ddim yn gyffredin â hwy, ‘fod yn Geltiaid’.[[cite:wb-gael]]",
        "## Nid Celtiaid yw’r Cymry",
        "Pennawd ei bumed bennod yw ‘Celtic Gaul: the Welsh not Celts’, ac ynddi gosododd allan yr hyn a alwai’n ‘syniad cyfeiliornus mai Celtiaid yw’r Cymry’. Gwelodd, fel y gall unrhyw un sy’n gwybod y ddwy iaith weld, fod y Gymraeg a’r Wyddeleg wedi’u hadeiladu mewn ffyrdd gwahanol, a dyfynnodd gyda chymeradwyaeth yr ysgolhaig o Gymro Peter Roberts, a ysgrifenasai fod ‘ieithoedd y Cymry a’r Gael yn gwbl wahanol, ac felly’n rhaid eu bod yn genhedloedd gwahanol’, a bod ‘y Cymry a’r Gael, neu’r Celtae, yn genhedloedd gwahanol’, a ddaeth i Brydain ar hyd ffyrdd gwahanol.[[cite:wb-gael]]",
        "> Rwy’n argyhoeddedig fod y Cymry a’r Gael, neu’r Celtae, yn genhedloedd gwahanol; ac ymddengys i mi iddynt ddod i Brydain ar hyd ffyrdd gwahanol; y Cymry o’r gogledd, a’r Gael ar hyd un i’r de o Fynydd Haemus a’r Alpau. | Peter Roberts, a ddyfynnwyd gan Syr William Betham, The Gael and Cymbri (1834)",
        "## Y Cymbri, enwog mewn arfau",
        "Yn ei bennod olaf, ‘The Cymbri’, lluniodd yr hyn a alwai’n ‘achau ar wahân i’r genedl Gimbraidd’, y Cymry, y Cernywiaid a’r Llydawiaid, ar wahân i’r ach Geltaidd a wnaethai awduron cynharach iddynt. ‘Mae llawer o dystiolaeth eisoes wedi’i chynnig,’ ysgrifennodd, ‘i brofi nad Celtiaid oedd y Cymbri.’ Olrheiniodd y Cymry i Cimbri’r hen awduron, y bobl a ysgydwodd Rufain yn nyddiau Marius.[[cite:wb-gael]] Ac ni chredai fod y Cymry’n colli dim drwy hynny. Os collent dras Geltaidd dybiedig, ysgrifennodd, ‘maent yn ennill un yr un mor hynafol a gogoneddus’.[[cite:wb-gael]]",
        "> Roedd eu hynafiaid, y Cimbri, bob amser yn enwog mewn arfau, yn aml yn arswyd i feistres y byd, ac yn y diwedd yn un o’i gorchfygwyr. Rhydd iddynt yr hyn y mae eu trioedd yn ei hawlio iddynt, yr anrhydedd o fod yn ymsefydlwyr cyntaf Prydain; bydd yn adfer iddynt feddiant diamheuol o’u harwr annwyl Arthur. | Syr William Betham, The Gael and Cymbri (1834)",
        "## Arthur a’r ymsefydlwyr cyntaf",
        "Felly daeth herodr Iwerddon, wrth ddarllen Trioedd Cymru wrth ochr yr hen awduron, i’r un man â thraddodiad Cymru: mai’r Cymry oedd pobl gyntaf Prydain, a bod Arthur yn bencampwr go iawn dros ei wlad, nad oedd ei fywyd a’i weithredoedd, meddai Betham, ‘yn chwedl’.[[cite:wb-gael]] Mae ei lyfr cyfan yn llyfrgell y wefan hon, pob gair o’i ddadl wedi’i gadw.",
        "## Ei flynyddoedd olaf",
        "Trodd ei lyfr olaf, Etruria Celtica (1842), at Etrwsciaid yr Eidal hynafol, gan gymharu eu hiaith â’r Wyddeleg. Bu farw yn Nulyn ar 26 Hydref 1853 a’i gladdu ym Monkstown yn Swydd Dulyn. Dilynwyd ef fel Ulster King of Arms gan Syr Bernard Burke.[[cite:wb-dnb,wb-dib]]",
        "## Ei le yn yr hanes",
        "The Gael and Cymbri Betham oedd llyfr dewraf ei oes ar y cwestiwn. Dywedodd, ugain mlynedd cyn British Kymry R. W. Morgan, nad Celtiaid yw’r Cymry, a dywedodd hynny o ochr iaith, lle mae’r achos gryfaf. Daeth yr archaeolegwyr Simon James a John Collis, yn ein dydd ni, i’r un farn o’r hen awduron a thystiolaeth y ddaear: ni alwodd yr un Groegwr na Rhufeiniwr y Brythoniaid yn Geltiaid erioed.[[cite:wb-gael]]",
    ],
    refs=[GAELBOOK, IRISHRES],
)

# ---------------------------------------------------------------- Sharon Turner
CITES["st-dnb"] = src("Dictionary of National Biography", "Dictionary of National Biography", "Turner, Sharon (1768–1847)",
    "Dictionary of National Biography (London, 1899), on Wikisource", "Dictionary of National Biography (Llundain, 1899), ar Wikisource",
    "Born at Pentonville, London, 24 September 1768, of Yorkshire parents; educated at Dr James Davis’s academy at Pentonville; articled in 1783 to an attorney in the Temple, whose practice he took over on his master’s death in 1789; a translation of the Death Song of Ragnar Lodbrog drew him to the old northern literature, and he learned Icelandic and Anglo-Saxon from the manuscripts in the British Museum; the History of the Anglo-Saxons appeared in four parts, 1799–1805; retired in 1829 because hard work had impaired his health; died 13 February 1847 at his son’s house in Red Lion Square.",
    "Ganed ym Mhentonville, Llundain, 24 Medi 1768, i rieni o Swydd Efrog; addysgwyd yn academi Dr James Davis ym Mhentonville; yn 1783 fe’i rhwymwyd yn brentis i gyfreithiwr yn y Temple, a chymerodd ei bractis drosodd ar farw ei feistr yn 1789; tynnodd cyfieithiad o Gân Angau Ragnar Lodbrog ef at hen lenyddiaeth y gogledd, a dysgodd Islandeg a Hen Saesneg o’r llawysgrifau yn yr Amgueddfa Brydeinig; ymddangosodd History of the Anglo-Saxons mewn pedair rhan, 1799–1805; ymddeolodd yn 1829 am fod gwaith caled wedi niweidio’i iechyd; bu farw 13 Chwefror 1847 yn nhŷ ei fab yn Red Lion Square.",
    url="https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Turner,_Sharon")
CITES["st-eehe"] = src("Turner, Sharon", "Turner, Sharon", "Turner, Sharon, historian",
    "Enfield and East Hertfordshire Encyclopaedia (eehe.org.uk)", "Enfield and East Hertfordshire Encyclopaedia (eehe.org.uk)",
    "Retired to Winchmore Hill in 1829; Fellow of the Society of Antiquaries and Associate of the Royal Society of Literature; a Civil List pension of £300 a year in 1835; died at his son’s house in Red Lion Square, 13 February 1847.",
    "Ymddeolodd i Winchmore Hill yn 1829; Cymrawd o Gymdeithas yr Hynafiaethwyr a Chydymaith o’r Gymdeithas Lenyddiaeth Frenhinol; pensiwn y Rhestr Sifil o £300 y flwyddyn yn 1835; bu farw yn nhŷ ei fab yn Red Lion Square, 13 Chwefror 1847.",
    url="https://eehe.org.uk/69982/turner-sharon-historian/")
CITES["st-dwb"] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", "Turner, Sharon (1768–1847), historian",
    "Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "Born and died in London; author of the History of the Anglo-Saxons (1799–1805) and of A Vindication of the Genuineness of the Ancient British Poems (1803), written to answer those who doubted the old poems he had used; his letters to William Owen Pughe are in the National Library of Wales.",
    "Ganed a bu farw yn Llundain; awdur History of the Anglo-Saxons (1799–1805) ac A Vindication of the Genuineness of the Ancient British Poems (1803), a ysgrifennwyd i ateb y rhai a amheuai’r hen gerddi a ddefnyddiasai; mae ei lythyrau at William Owen Pughe yn Llyfrgell Genedlaethol Cymru.",
    url="https://biography.wales/article/s3-TURN-SHA-1768")
CITES["st-eb"] = src("Encyclopaedia Britannica, 1911", "Encyclopaedia Britannica, 1911", "Turner, Sharon",
    "Encyclopaedia Britannica, eleventh edition (1911)", "Encyclopaedia Britannica, unfed argraffiad ar ddeg (1911)",
    "English historian; his History of the Anglo-Saxons opened the study of the Anglo-Saxon manuscripts; his History of England from the earliest times to the death of Elizabeth was later issued in twelve volumes (1839).",
    "Hanesydd o Sais; agorodd ei History of the Anglo-Saxons astudiaeth y llawysgrifau Hen Saesneg; cyhoeddwyd ei History of England o’r cychwyn hyd farw Elisabeth wedyn mewn deuddeg cyfrol (1839).",
    url="https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Turner,_Sharon")
CITES["st-as"] = src("Sharon Turner, History of the Anglo-Saxons", "Sharon Turner, History of the Anglo-Saxons", "The History of the Anglo-Saxons, volume I (London, 1807)",
    "Sharon Turner, F.A.S. (London: Longman, Hurst, Rees and Orme), scan on the Internet Archive", "Sharon Turner, F.A.S. (Llundain: Longman, Hurst, Rees and Orme), sgan ar yr Internet Archive",
    "Book I: ‘The earliest tribes who reached the north-west and western coasts of Europe, were the Kimmerians and the Kelts’; ‘The Kimmerians were in Europe before the Scythian tribes’, learned from Herodotus; Tacitus says of the Aestii on the Baltic that their language resembled the British; ‘It is agreed by the British antiquaries, that the most ancient inhabitants of our island, were called Cymry, (pronounced Kumri): the Welsh, who are their descendants, have always called themselves Cymry’; ‘It is therefore a safe and reasonable inference, that the Cymry of Britain have sprung from the continental Kimmerians’; ‘The historical triads of the Welsh seem to confirm this supposition. They state that the Cymry were the first inhabitants of Britain’; the Keltoi ‘appear to have been one of the branches of the Kimmerian stock’; the Kimmerians went across the north of Europe and the Kelts ‘more to the South and West’.",
    "Llyfr I: ‘Y llwythau cynharaf a gyrhaeddodd arfordiroedd gogledd-orllewin a gorllewin Ewrop oedd y Cimeriaid a’r Celtiaid’; ‘Roedd y Cimeriaid yn Ewrop cyn llwythau’r Sgythiaid’, o Herodotus; dywed Tacitus am yr Aestii ar y Baltig fod eu hiaith yn debyg i’r Frythoneg; ‘Cytuna hynafiaethwyr Prydain mai Cymry y gelwid trigolion hynaf ein hynys: mae’r Cymry, sy’n ddisgynyddion iddynt, wedi galw eu hunain yn Gymry erioed’; ‘Casgliad diogel a rhesymol, felly, yw bod Cymry Prydain wedi tarddu o Gimeriaid y cyfandir’; ‘Ymddengys fod trioedd hanes y Cymry yn cadarnhau’r dybiaeth hon. Dywedant mai’r Cymry oedd trigolion cyntaf Prydain’; ymddengys mai’r Keltoi oedd ‘un o ganghennau’r cyff Cimeraidd’; aeth y Cimeriaid ar draws gogledd Ewrop a’r Celtiaid ‘yn fwy i’r De a’r Gorllewin’.",
    url="https://archive.org/details/10225735bsb")
CITES["st-vind"] = src("Sharon Turner, A Vindication", "Sharon Turner, A Vindication", "A Vindication of the Genuineness of the Ancient British Poems of Aneurin, Taliesin, Llywarch Hen, and Merdhin, with Specimens of the Poems (London, 1803)",
    "Sharon Turner, F.A.S. (London: E. Williams; Longman and Rees, 1803), scan on the Internet Archive", "Sharon Turner, F.A.S. (Llundain: E. Williams; Longman and Rees, 1803), sgan ar yr Internet Archive",
    "Preface: the genuineness of the poems had been ‘publickly impeached by Mr. Pinkerton in his preface to Barbour, and in a Review … of my Anglo-Saxon History, published in the Critical Review for January, 1800’; ‘Mr. Malcolm Laing has also attacked them in a note to his Dissertation on Ossian’s Poems’; ‘As I am an Englishman, I have no patriotic prejudice in their favour; but as an amateur of literature, I think them deserving of attention, and for the reasons which I shall proceed to state, I believe them to be genuine’; the book weighs the evidence of the laws of Hywel Dda, Giraldus and the classical writers on the bards, and gives specimens of the poems in Welsh and English.",
    "Rhagair: roedd dilysrwydd y cerddi wedi’i ‘herio’n gyhoeddus gan Mr. Pinkerton yn ei ragair i Barbour, ac mewn Adolygiad … o’m Hanes Eingl-Sacsonaidd, a gyhoeddwyd yn y Critical Review am Ionawr 1800’; ‘mae Mr. Malcolm Laing hefyd wedi ymosod arnynt mewn nodyn i’w Draethawd ar Gerddi Ossian’; ‘Gan mai Sais wyf, nid oes gennyf ragfarn wladgarol o’u plaid; ond fel caredig llenyddiaeth, credaf eu bod yn haeddu sylw, ac am y rhesymau a nodaf, credaf eu bod yn ddilys’; mae’r llyfr yn pwyso tystiolaeth cyfreithiau Hywel Dda, Gerallt a’r awduron clasurol am y beirdd, ac yn rhoi enghreifftiau o’r cerddi yn Gymraeg ac yn Saesneg.",
    url="https://archive.org/details/bib_fict_995662")

VINDBOOK = (P, "Sharon Turner", "A Vindication of the Genuineness of the Ancient British Poems of Aneurin, Taliesin, Llywarch Hen, and Merdhin", "London, 1803",
            "His defence of the Cynfeirdd, with specimens of the poems; on the scans shelf of the library.", "Ei amddiffyniad o’r Cynfeirdd, gydag enghreifftiau o’r cerddi; ar silff sganiau’r llyfrgell.",
            "https://archive.org/details/bib_fict_995662")
ASBOOK = (P, "Sharon Turner", "The History of the Anglo-Saxons, volume I", "London, 1807",
          "Book I tells of the Cymry, the first people of Britain; on the scans shelf of the library.", "Mae Llyfr I yn sôn am y Cymry, pobl gyntaf Prydain; ar silff sganiau’r llyfrgell.",
          "https://archive.org/details/10225735bsb")

LONG["sharon-turner"] = dict(
    en=[
        "Sharon Turner was a London solicitor who became one of the great historians of early Britain. In his History of the Anglo-Saxons he wrote that the Cymry were the first people of Britain, sprung from the Kimmerians of the ancient world, and that the Kelts were a separate and later branch; and in 1803, ‘as an Englishman’ with ‘no patriotic prejudice’, he wrote a whole book to defend the old poems of Aneirin, Taliesin, Llywarch Hen and Myrddin as the true work of the sixth century.[[cite:st-as,st-vind]]",
        "|| Born | 24 September 1768, Pentonville, London",
        "|| Calling | Solicitor, of the Temple and Red Lion Square",
        "|| Great works | History of the Anglo-Saxons (1799–1805); A Vindication of the Ancient British Poems (1803)",
        "|| Honours | Fellow of the Society of Antiquaries; Associate of the Royal Society of Literature",
        "|| Died | 13 February 1847, Red Lion Square, London",
        "## A Londoner of Yorkshire stock",
        "Sharon Turner was born at Pentonville, on the northern edge of London, on 24 September 1768, the son of parents from Yorkshire. He was schooled at Dr James Davis’s academy in Pentonville, and in 1783, at fourteen, he was articled to an attorney in the Temple. When his master died in 1789 he took over the practice himself, and for forty years he earned his living as a solicitor.[[cite:st-dnb]]",
        "## The song of Ragnar",
        "What turned the young lawyer into a historian was a poem. A translation of the Death Song of Ragnar Lodbrog, the Viking hero, drew him to the old literature of the north, and he set himself to learn Icelandic and Anglo-Saxon, reading the old manuscripts in the British Museum in the hours his work left free.[[cite:st-dnb]] No one before him had gone so deeply into the manuscripts themselves to tell the history of England before the Normans.",
        "## The History of the Anglo-Saxons",
        "His History of the Anglo-Saxons came out in four parts between 1799 and 1805, and it opened the study of the Anglo-Saxon manuscripts to every historian who came after.[[cite:st-dnb,st-eb]] Later he carried the story forward, and his History of England, from the earliest times to the death of Queen Elizabeth, was issued in twelve volumes in 1839.[[cite:st-eb]]",
        "## The Cymry, first people of Britain",
        "But before he came to the Saxons, Turner began with the Britons, and it is here that he speaks for the Cymry. The earliest peoples to reach the western coasts of Europe, he wrote, were the Kimmerians and the Kelts, two names and two peoples. The Kimmerians held the lands north of the Black Sea, and spread across the north of Europe to the shores of the German Ocean; from there a part of them crossed into Britain.[[cite:st-as]]",
        "He built this on the oldest writers he could find. Herodotus, he wrote, learned from the Scythians themselves that the Kimmerians had held those lands before them, so the Kimmerians were in Europe before the Scythian tribes. And he noted that Tacitus, describing the Aestii on the shores of the Baltic, said that their speech was nearer to the British tongue than to any other, a sign, Turner thought, that a Kimmerian people had once lived there too, on the road that led the Cymry west.[[cite:st-as]]",
        "> It is agreed by the British antiquaries, that the most ancient inhabitants of our island, were called Cymry, (pronounced Kumri): the Welsh, who are their descendants, have always called themselves Cymry, and have given the same appellation to the earliest colonists of our island. | Sharon Turner, History of the Anglo-Saxons, volume I (1807)",
        "‘It is therefore a safe and reasonable inference,’ he went on, ‘that the Cymry of Britain have sprung from the continental Kimmerians.’ And he turned to the Welsh for proof. ‘The historical triads of the Welsh seem to confirm this supposition. They state that the Cymry were the first inhabitants of Britain’, before whose coming the island held only bears, wolves, beavers and wild oxen.[[cite:st-as]]",
        "## The Kelts, another branch",
        "The Kelts Turner treated as a different people. Caesar said that the people of Gaul called themselves Celtae, and Turner held that these Keltoi ‘appear to have been one of the branches of the Kimmerian stock’, kin to the Cymry from far back, but a separate branch, who went ‘more to the South and West’ while the Kimmerians crossed the north.[[cite:st-as]] So in Turner’s history the Cymry come first, as the first people of Britain, and the Kelts are their younger kin, not the other way round.[[cite:st-as]]",
        "## Defending the Cynfeirdd",
        "Turner had used the old Welsh poems as sources in his History, and for that he was attacked. The Scottish writer John Pinkerton denied that the poems were genuine, in his preface to Barbour and in a review of Turner’s book in the Critical Review of January 1800, and Malcolm Laing, the critic of Ossian, attacked them too.[[cite:st-vind]] Turner answered them in 1803 with A Vindication of the Genuineness of the Ancient British Poems of Aneurin, Taliesin, Llywarch Hen, and Merdhin.[[cite:st-vind,st-dwb]]",
        "> As I am an Englishman, I have no patriotic prejudice in their favour; but as an amateur of literature, I think them deserving of attention, and for the reasons which I shall proceed to state, I believe them to be genuine. | Sharon Turner, A Vindication of the Genuineness of the Ancient British Poems (1803)",
        "He weighed the evidence calmly, from the laws of Hywel Dda and Gerald of Wales to the Greek and Roman writers who described the bards of the Britons singing the praises and the pedigrees of their chiefs, and he printed specimens of the poems in Welsh with English beside them.[[cite:st-vind]] His book helped to settle, for the scholars of his day, that the Gododdin and the poems of Taliesin and Llywarch Hen are the true voice of the Britons of the sixth century.",
        "## A friend of the London Welsh",
        "In London, Turner knew the Welsh scholars who were then bringing the old literature to print. His letters to William Owen Pughe, the great dictionary-maker and editor of the Myvyrian Archaiology, are kept in the National Library of Wales.[[cite:st-dwb]]",
        "## His last years",
        "Hard work wore down his health, and in 1829 he gave up his practice and retired to Winchmore Hill. He was a Fellow of the Society of Antiquaries and an Associate of the Royal Society of Literature, and in 1835 he was granted a Civil List pension of £300 a year for his services to history. He died at his son’s house in Red Lion Square on 13 February 1847.[[cite:st-eehe,st-dnb]]",
        "## His books in the library",
        "Both of his great books are on the scans shelf of this site’s library, to read page by page: the first volume of the History of the Anglo-Saxons, which tells of the Cymry and the Kimmerians, and the Vindication of the old British poems. They are kept as scans, not printed in full, because in places Turner still uses the word ‘Celtic’ of the Britons, as most writers of his day did.",
    ],
    cy=[
        "Cyfreithiwr o Lundain oedd Sharon Turner a ddaeth yn un o haneswyr mawr Prydain gynnar. Yn ei History of the Anglo-Saxons ysgrifennodd mai’r Cymry oedd pobl gyntaf Prydain, wedi tarddu o Gimeriaid yr hen fyd, ac mai cangen ar wahân a diweddarach oedd y Celtiaid; ac yn 1803, ‘fel Sais’ heb ‘ragfarn wladgarol’, ysgrifennodd lyfr cyfan i amddiffyn hen gerddi Aneirin, Taliesin, Llywarch Hen a Myrddin fel gwaith dilys y chweched ganrif.[[cite:st-as,st-vind]]",
        "|| Ganed | 24 Medi 1768, Pentonville, Llundain",
        "|| Galwedigaeth | Cyfreithiwr, y Temple a Red Lion Square",
        "|| Ei weithiau mawr | History of the Anglo-Saxons (1799–1805); A Vindication of the Ancient British Poems (1803)",
        "|| Anrhydeddau | Cymrawd o Gymdeithas yr Hynafiaethwyr; Cydymaith o’r Gymdeithas Lenyddiaeth Frenhinol",
        "|| Bu farw | 13 Chwefror 1847, Red Lion Square, Llundain",
        "## Llundeiniwr o dras Swydd Efrog",
        "Ganed Sharon Turner ym Mhentonville, ar gwr gogleddol Llundain, ar 24 Medi 1768, yn fab i rieni o Swydd Efrog. Cafodd ei ysgol yn academi Dr James Davis ym Mhentonville, ac yn 1783, yn bedair ar ddeg oed, fe’i rhwymwyd yn brentis i gyfreithiwr yn y Temple. Pan fu farw ei feistr yn 1789 cymerodd y practis drosodd ei hun, ac am ddeugain mlynedd enillodd ei fywoliaeth fel cyfreithiwr.[[cite:st-dnb]]",
        "## Cân Ragnar",
        "Cerdd a drodd y cyfreithiwr ifanc yn hanesydd. Tynnodd cyfieithiad o Gân Angau Ragnar Lodbrog, yr arwr Llychlynnaidd, ef at hen lenyddiaeth y gogledd, ac aeth ati i ddysgu Islandeg a Hen Saesneg, gan ddarllen yr hen lawysgrifau yn yr Amgueddfa Brydeinig yn yr oriau a adawai ei waith yn rhydd.[[cite:st-dnb]] Nid aeth neb o’i flaen mor ddwfn i’r llawysgrifau eu hunain i adrodd hanes Lloegr cyn y Normaniaid.",
        "## History of the Anglo-Saxons",
        "Daeth ei History of the Anglo-Saxons allan mewn pedair rhan rhwng 1799 a 1805, ac agorodd astudiaeth y llawysgrifau Hen Saesneg i bob hanesydd a ddaeth ar ei ôl.[[cite:st-dnb,st-eb]] Yn ddiweddarach dygodd yr hanes ymlaen, a chyhoeddwyd ei History of England, o’r cychwyn hyd farw’r Frenhines Elisabeth, mewn deuddeg cyfrol yn 1839.[[cite:st-eb]]",
        "## Y Cymry, pobl gyntaf Prydain",
        "Ond cyn dod at y Saeson, dechreuodd Turner gyda’r Brythoniaid, ac yma y mae’n siarad dros y Cymry. Y bobloedd cynharaf i gyrraedd arfordiroedd gorllewin Ewrop, ysgrifennodd, oedd y Cimeriaid a’r Celtiaid, dau enw a dwy bobl. Daliai’r Cimeriaid y tiroedd i’r gogledd o’r Môr Du, a lledu ar draws gogledd Ewrop hyd lannau Môr y Gogledd; oddi yno croesodd rhan ohonynt i Brydain.[[cite:st-as]]",
        "Adeiladodd hyn ar yr awduron hynaf y gallai eu cael. Dysgodd Herodotus, ysgrifennodd, gan y Sgythiaid eu hunain fod y Cimeriaid wedi dal y tiroedd hynny o’u blaen, felly roedd y Cimeriaid yn Ewrop cyn llwythau’r Sgythiaid. A nododd fod Tacitus, wrth ddisgrifio’r Aestii ar lannau’r Baltig, wedi dweud bod eu hiaith yn nes at yr iaith Frythoneg nag at unrhyw un arall, arwydd, tybiai Turner, fod pobl Gimeraidd wedi byw yno hefyd unwaith, ar y ffordd a arweiniodd y Cymry tua’r gorllewin.[[cite:st-as]]",
        "> Cytuna hynafiaethwyr Prydain mai Cymry (a ynganir Kumri) y gelwid trigolion hynaf ein hynys: mae’r Cymry, sy’n ddisgynyddion iddynt, wedi galw eu hunain yn Gymry erioed, ac wedi rhoi’r un enw i wladychwyr cynharaf ein hynys. | Sharon Turner, History of the Anglo-Saxons, cyfrol I (1807)",
        "‘Casgliad diogel a rhesymol, felly,’ aeth yn ei flaen, ‘yw bod Cymry Prydain wedi tarddu o Gimeriaid y cyfandir.’ A throdd at y Cymry am brawf. ‘Ymddengys fod trioedd hanes y Cymry yn cadarnhau’r dybiaeth hon. Dywedant mai’r Cymry oedd trigolion cyntaf Prydain’, a chyn eu dyfod nid oedd yn yr ynys ond eirth, bleiddiaid, afancod ac ychen gwyllt.[[cite:st-as]]",
        "## Y Celtiaid, cangen arall",
        "Trafodai Turner y Celtiaid fel pobl wahanol. Dywedodd Cesar fod pobl Gâl yn galw eu hunain yn Celtae, a daliai Turner fod y Keltoi hyn ‘yn ymddangos yn un o ganghennau’r cyff Cimeraidd’, yn perthyn i’r Cymry o bell yn ôl, ond yn gangen ar wahân, a aeth ‘yn fwy i’r De a’r Gorllewin’ tra croesai’r Cimeriaid y gogledd.[[cite:st-as]] Felly yn hanes Turner daw’r Cymry yn gyntaf, fel pobl gyntaf Prydain, a’r Celtiaid yw eu perthnasau iau, nid fel arall.[[cite:st-as]]",
        "## Amddiffyn y Cynfeirdd",
        "Roedd Turner wedi defnyddio’r hen gerddi Cymraeg fel ffynonellau yn ei Hanes, ac am hynny ymosodwyd arno. Gwadodd yr awdur Albanaidd John Pinkerton fod y cerddi’n ddilys, yn ei ragair i Barbour ac mewn adolygiad o lyfr Turner yn y Critical Review am Ionawr 1800, ac ymosododd Malcolm Laing, beirniad Ossian, arnynt hefyd.[[cite:st-vind]] Atebodd Turner hwy yn 1803 gydag A Vindication of the Genuineness of the Ancient British Poems of Aneurin, Taliesin, Llywarch Hen, and Merdhin.[[cite:st-vind,st-dwb]]",
        "> Gan mai Sais wyf, nid oes gennyf ragfarn wladgarol o’u plaid; ond fel caredig llenyddiaeth, credaf eu bod yn haeddu sylw, ac am y rhesymau a nodaf, credaf eu bod yn ddilys. | Sharon Turner, A Vindication of the Genuineness of the Ancient British Poems (1803)",
        "Pwysodd y dystiolaeth yn bwyllog, o gyfreithiau Hywel Dda a Gerallt Gymro hyd yr awduron Groeg a Rhufeinig a ddisgrifiodd feirdd y Brythoniaid yn canu clodydd ac achau eu penaethiaid, ac argraffodd enghreifftiau o’r cerddi yn Gymraeg gyda Saesneg wrth eu hochr.[[cite:st-vind]] Helpodd ei lyfr i sefydlu, i ysgolheigion ei ddydd, mai’r Gododdin a cherddi Taliesin a Llywarch Hen yw gwir lais Brythoniaid y chweched ganrif.",
        "## Cyfaill i Gymry Llundain",
        "Yn Llundain adwaenai Turner yr ysgolheigion Cymreig a oedd ar y pryd yn dwyn yr hen lenyddiaeth i brint. Cedwir ei lythyrau at William Owen Pughe, y geiriadurwr mawr a golygydd y Myvyrian Archaiology, yn Llyfrgell Genedlaethol Cymru.[[cite:st-dwb]]",
        "## Ei flynyddoedd olaf",
        "Treuliodd gwaith caled ei iechyd, ac yn 1829 rhoddodd y gorau i’w bractis ac ymddeol i Winchmore Hill. Roedd yn Gymrawd o Gymdeithas yr Hynafiaethwyr ac yn Gydymaith o’r Gymdeithas Lenyddiaeth Frenhinol, ac yn 1835 cafodd bensiwn y Rhestr Sifil o £300 y flwyddyn am ei wasanaeth i hanes. Bu farw yn nhŷ ei fab yn Red Lion Square ar 13 Chwefror 1847.[[cite:st-eehe,st-dnb]]",
        "## Ei lyfrau yn y llyfrgell",
        "Mae ei ddau lyfr mawr ar silff sganiau llyfrgell y wefan hon, i’w darllen fesul tudalen: cyfrol gyntaf History of the Anglo-Saxons, sy’n sôn am y Cymry a’r Cimeriaid, a’r Vindication o’r hen gerddi Brythonig. Fe’u cedwir fel sganiau, nid wedi’u hargraffu’n llawn, am fod Turner mewn mannau yn dal i ddefnyddio’r gair ‘Celtaidd’ am y Brythoniaid, fel y gwnâi’r rhan fwyaf o awduron ei ddydd.",
    ],
    refs=[ASBOOK, VINDBOOK],
)
