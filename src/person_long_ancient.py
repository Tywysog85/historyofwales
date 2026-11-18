"""The fuller person pages of the Stone Age (age "ancient"). See src/person_long.py for the format.
How we know (src/evidence.py): archaeology. Every source in CITES was read before it went in.
"""
from refs import P, B
from refs2 import PREHIST
from person_long_common import wp

CITES = {
    "pr-paviland": wp("Red Lady of Paviland", "Red_Lady_of_Paviland", "Found by William Buckland on 18 January 1823 in Goat’s Hole between Port Eynon and Rhossili, after the Talbot family of Penrice heard of bones found there; Buckland’s own account of the ochre, ‘two handfuls’ of periwinkle shells and ‘forty or fifty fragments of ivory rods’ and rings of mammoth ivory; Sollas showed in 1912 that he was a man of the Ice Age; dated in 2009 to about 33,000 and in 2010 to about 34,000 years ago; the cave then about 110 km inland, above a plain; a diet 15–20% fish; more than 4,000 flints, teeth, bones, needles and bracelets from later digs, shown in Swansea and Cardiff; the oldest known ceremonial burial in western Europe; lent to Cardiff in 2007; calls for his return to Wales.",
                     "Fe’i cafwyd gan William Buckland ar 18 Ionawr 1823 yn Twll yr Afr rhwng Porth Einon a Rhosili, wedi i deulu Talbot o Benrhys glywed am esgyrn a gafwyd yno; disgrifiad Buckland ei hun o’r ocr, ‘dau ddyrnaid’ o gregyn gwichiaid a ‘deugain neu hanner cant o ddarnau o rodenni ifori’ a modrwyau o ifori mamoth; dangosodd Sollas yn 1912 mai gŵr o Oes yr Iâ ydoedd; fe’i dyddiwyd yn 2009 i tua 33,000 ac yn 2010 i tua 34,000 o flynyddoedd yn ôl; roedd yr ogof bryd hynny tua 110 km o’r môr, uwchben gwastadedd; deiet o 15–20% pysgod; mwy na 4,000 o fflintiau, dannedd, esgyrn, nodwyddau a breichledau o gloddio diweddarach, i’w gweld yn Abertawe a Chaerdydd; y gladdedigaeth seremonïol hynaf y gwyddys amdani yng ngorllewin Ewrop; benthyciwyd i Gaerdydd yn 2007; galwadau am ei ddychwelyd i Gymru."),
}

LONG = {}

ALDHOUSE_GREEN = (B, "Stephen Aldhouse-Green", "Paviland Cave and the ‘Red Lady’: A Definitive Report", "Western Academic and Specialist Press, 2000",
                  "The full report of the cave, the burial and everything found with it.",
                  "Yr adroddiad llawn ar yr ogof, y gladdedigaeth a phopeth a gafwyd gyda hi.")

LONG["red-lady-of-paviland"] = dict(
    en=[
        "The Red Lady of Paviland is not a lady at all, but a young man laid to rest with great care in a cave on the Gower coast some 33,000 years ago. His bones were coloured with red ochre and buried with ornaments of shell and ivory. He is the oldest known ceremonial burial in western Europe, and one of the first people of Wales whose story we can tell.[[cite:paviland-museum,paviland-oumnh,g13-buckland-1823]]",
        "|| When | About 33,000 to 34,000 years ago, in the last Ice Age",
        "|| Where | Goat’s Hole, Paviland, between Port Eynon and Rhossili on Gower",
        "|| Found | 1823, by William Buckland",
        "|| Buried with | Red ochre, periwinkle shells, rods and rings of mammoth ivory",
        "|| Today | Oxford University Museum of Natural History",
        "## The cave by the sea",
        "Goat’s Hole is a cave in the limestone sea cliffs of south Gower, fifteen miles west of Swansea, that can be reached only at low water. In the summer of 1822 the surgeon and the curate of Port Eynon, the nearest village, explored it and found two great teeth and part of a curved tusk, from a mammoth. At the end of December L. W. Dillwyn and Miss Talbot took the tusk, part of the skull and baskets of bones to Penrice Castle, and word was sent to Oxford.[[cite:g13-buckland-1823,pav-geolsoc]]",
        "## Buckland’s find",
        "William Buckland, professor of geology at Oxford, went at once from Derbyshire to Wales, and in 1823 he dug in the cave. He found a skeleton lying in red earth, and he described exactly what lay with it.[[cite:g13-buckland-1823,pav-geolsoc]]",
        "> I found the skeleton enveloped by a coating of a kind of ruddle, which stained the earth … Close to that part of the thigh bone where the pocket is usually worn, surrounded also by ruddle, were about two handfuls of the Nerita littoralis. | William Buckland, Reliquiae Diluvianae, 1823",
        "Against the ribs lay forty or fifty pieces of ivory rods and small rings of the same ivory, all stained red. Buckland took the body for a woman’s, and he believed it to be no older than Roman times. So the Red Lady got her name.[[cite:g13-buckland-1823,pav-geolsoc]]",
        "## A young man of the Ice Age",
        "In 1912 William Sollas, also professor of geology at Oxford, came back to the cave, found flint tools of the Ice Age, and showed that the skeleton was a man’s, from a far older time than Buckland had guessed. The ivory came from mammoth tusks. Dating has pushed the young man’s age back again and again, from about 18,000 years in the 1960s to 26,000 and then 29,000, and today the Oxford museum where he lies gives it as about 33,000 to 34,000 years.[[cite:g46-coflein-paviland,g46-ba61-paviland,g46-bbc-paviland-2007,paviland-oumnh,pav-geolsoc]]",
        "## His world",
        "The Gower cave is on the shore today, but when he was buried the sea was far away: the cave stood on a cliff above a wide grassy plain, with the coast some 100 kilometres off, and the plain teemed with mammoths, woolly rhinos, giant deer, bison and reindeer. The chemistry of his bones shows that he had a taste for seafood, which he may have gathered while living on that distant coast, or which came to him as salmon fished from the old river Severn.[[cite:g46-ba61-paviland,g46-conv-paviland]]",
        "## Why he matters",
        "The ochre, the shells and the ivory tell of people who honoured their dead with ceremony, long before farming, metal or writing: one of the earliest signs of spiritual thinking in western Europe. He is the oldest known ceremonial burial in western Europe, and later digs have made the cave perhaps the richest in Britain for finds of its age, some five thousand of them, flint tools, worked ivory and bone. Some of Buckland’s finds came back to Wales: hyena jaw bones are shown at Swansea Museum, and an ivory staff is kept at St Fagans National Museum of History.[[cite:paviland-museum,g46-coflein-paviland,g46-bbc-paviland-2023,g46-conv-paviland]]",
        "## Bring him home",
        "He was taken straight to Oxford in 1823, and he is still on display there. In December 2007 he came back to Wales for a new exhibition at the National Museum in Cardiff, and for two centuries there have been calls for him to come back to Wales, and to Swansea, for good.[[cite:g46-bbc-paviland-2023,g46-bbc-paviland-2007,paviland-museum,g46-conv-paviland]]",
    ],
    cy=[
        "Nid boneddiges o gwbl yw Dynes Goch Pafiland, ond gŵr ifanc a roddwyd i orffwys yn ofalus iawn mewn ogof ar arfordir Gŵyr tua 33,000 o flynyddoedd yn ôl. Lliwiwyd ei esgyrn ag ocr coch a’i gladdu gydag addurniadau o gregyn ac ifori. Ef yw’r gladdedigaeth seremonïol hynaf y gwyddys amdani yng ngorllewin Ewrop, ac un o bobl gyntaf Cymru y gallwn adrodd eu hanes.[[cite:paviland-museum,paviland-oumnh,g13-buckland-1823]]",
        "|| Pryd | Tua 33,000 i 34,000 o flynyddoedd yn ôl, yn Oes yr Iâ ddiwethaf",
        "|| Ble | Twll yr Afr, Pafiland, rhwng Porth Einon a Rhosili yng Ngŵyr",
        "|| Fe’i cafwyd | 1823, gan William Buckland",
        "|| Fe’i claddwyd gyda | Ocr coch, cregyn gwichiaid, rhodenni a modrwyau o ifori mamoth",
        "|| Heddiw | Amgueddfa Hanes Natur Prifysgol Rhydychen",
        "## Yr ogof wrth y môr",
        "Ogof yng nghlogwyni calchfaen de Gŵyr yw Twll yr Afr, bymtheng milltir i’r gorllewin o Abertawe, ac ni ellir ei chyrraedd ond pan fo’r llanw allan. Yn haf 1822 aeth meddyg a churad Porth Einon, y pentref agosaf, i’w harchwilio a chael dau ddant mawr a rhan o ysgithr crwm, o famoth. Ddiwedd mis Rhagfyr aeth L. W. Dillwyn a Miss Talbot â’r ysgithr, rhan o’r benglog a basgedeidiau o esgyrn i Gastell Penrhys, ac anfonwyd gair i Rydychen.[[cite:g13-buckland-1823,pav-geolsoc]]",
        "## Darganfyddiad Buckland",
        "Aeth William Buckland, athro daeareg yn Rhydychen, ar unwaith o Swydd Derby i Gymru, ac yn 1823 bu’n cloddio yn yr ogof. Cafodd ysgerbwd yn gorwedd mewn pridd coch, a disgrifiodd yn fanwl yr hyn a orweddai gydag ef.[[cite:g13-buckland-1823,pav-geolsoc]]",
        "> Cefais yr ysgerbwd wedi’i orchuddio â haen o fath o bridd coch, a staeniai’r ddaear … Yn agos at y rhan o asgwrn y glun lle gwisgir y boced fel arfer, a phridd coch o’u hamgylch hwythau, roedd tua dau ddyrnaid o gregyn gwichiaid. | William Buckland, Reliquiae Diluvianae, 1823",
        "Yn erbyn yr asennau gorweddai deugain neu hanner cant o ddarnau o rodenni ifori a modrwyau bychain o’r un ifori, i gyd wedi’u staenio’n goch. Credai Buckland mai corff gwraig ydoedd, a thybiai nad oedd yn hŷn na chyfnod y Rhufeiniaid. Felly y cafodd y Ddynes Goch ei henw.[[cite:g13-buckland-1823,pav-geolsoc]]",
        "## Gŵr ifanc o Oes yr Iâ",
        "Yn 1912 daeth William Sollas, yntau’n athro daeareg yn Rhydychen, yn ôl i’r ogof, cafodd offer fflint o Oes yr Iâ, a dangos mai ysgerbwd gŵr ydoedd, o gyfnod llawer hŷn nag a dybiodd Buckland. O ysgithrau mamoth y daeth yr ifori. Mae dyddio wedi gwthio oed y gŵr ifanc yn ôl dro ar ôl tro, o tua 18,000 o flynyddoedd yn y 1960au i 26,000 ac yna 29,000, a heddiw mae’r amgueddfa yn Rhydychen lle gorwedda yn ei roi’n tua 33,000 i 34,000 o flynyddoedd.[[cite:g46-coflein-paviland,g46-ba61-paviland,g46-bbc-paviland-2007,paviland-oumnh,pav-geolsoc]]",
        "## Ei fyd",
        "Mae’r ogof yng Ngŵyr ar lan y môr heddiw, ond pan gladdwyd ef roedd y môr ymhell: safai’r ogof ar glogwyn uwchben gwastadedd glaswelltog eang, a’r arfordir ryw 100 cilomedr i ffwrdd, ac roedd y gwastadedd yn llawn mamothiaid, rhinoserosod gwlanog, ceirw anferth, bual a cheirw Llychlyn. Dengys cemeg ei esgyrn fod ganddo flas ar fwyd y môr, y gallai fod wedi’i gasglu tra’n byw ar yr arfordir pell hwnnw, neu a ddaeth iddo’n eogiaid o’r hen afon Hafren.[[cite:g46-ba61-paviland,g46-conv-paviland]]",
        "## Pam y mae’n bwysig",
        "Mae’r ocr, y cregyn a’r ifori yn sôn am bobl a anrhydeddai eu meirw â seremoni, ymhell cyn ffermio, metel nac ysgrifen: un o’r arwyddion cynharaf o feddwl ysbrydol yng ngorllewin Ewrop. Ef yw’r gladdedigaeth seremonïol hynaf y gwyddys amdani yng ngorllewin Ewrop, ac mae cloddio diweddarach wedi gwneud yr ogof o bosibl y gyfoethocaf ym Mhrydain am ddarganfyddiadau o’i hoes, tua phum mil ohonynt, yn offer fflint, ifori ac asgwrn wedi’u gweithio. Daeth rhai o ddarganfyddiadau Buckland yn ôl i Gymru: mae genau udfilod i’w gweld yn Amgueddfa Abertawe, a ffon ifori yn Sain Ffagan Amgueddfa Werin Cymru.[[cite:paviland-museum,g46-coflein-paviland,g46-bbc-paviland-2023,g46-conv-paviland]]",
        "## Dewch ag ef adref",
        "Aed ag ef yn syth i Rydychen yn 1823, ac mae i’w weld yno o hyd. Ym mis Rhagfyr 2007 daeth yn ôl i Gymru ar gyfer arddangosfa newydd yn yr Amgueddfa Genedlaethol yng Nghaerdydd, ac ers dwy ganrif bu galwadau iddo ddod yn ôl i Gymru, ac i Abertawe, am byth.[[cite:g46-bbc-paviland-2023,g46-bbc-paviland-2007,paviland-museum,g46-conv-paviland]]",
    ],
    refs=[ALDHOUSE_GREEN, PREHIST],
)
