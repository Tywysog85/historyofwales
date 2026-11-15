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
        "The Red Lady of Paviland is not a lady at all, but a young man laid to rest with great care in a cave on the Gower coast some 33,000 years ago. His bones were coloured with red ochre and buried with ornaments of shell and ivory. He is the oldest known ceremonial burial in western Europe, and one of the first people of Wales whose story we can tell.[[cite:pr-paviland,paviland-museum]]",
        "|| When | About 33,000 to 34,000 years ago, in the last Ice Age",
        "|| Where | Goat’s Hole, Paviland, between Port Eynon and Rhossili on Gower",
        "|| Found | 18 January 1823, by William Buckland",
        "|| Buried with | Red ochre, periwinkle shells, rods and rings of mammoth ivory",
        "|| Today | Oxford University Museum of Natural History",
        "## The cave by the sea",
        "Goat’s Hole is a limestone cave in the cliffs of south Gower, between Port Eynon and Rhossili, and people came to it again and again through the long ages of prehistory. In 1822 two local men, Daniel Davies and the Reverend John Davies, found animal bones there, among them the tusk of a mammoth. The Talbot family of Penrice Castle heard of it, and sent word to Oxford.[[cite:pr-paviland]]",
        "## Buckland’s find",
        "William Buckland, professor of geology at Oxford, came on 18 January 1823 and spent a week in the cave. He found a skeleton lying in red earth, and he described exactly what lay with it.[[cite:pr-paviland]]",
        "> I found the skeleton enveloped by a coating of a kind of ruddle, which stained the earth … Close to that part of the thigh bone where the pocket is usually worn, surrounded also by ruddle, were about two handfuls of the Nerita littoralis. | William Buckland, Reliquiae Diluvianae, 1823",
        "Against the ribs lay forty or fifty pieces of ivory rods and small rings of the same ivory, all stained red. Because of the ornaments Buckland thought the body was a woman’s, and he believed it could be no older than Roman times. So the Red Lady got her name.[[cite:pr-paviland]]",
        "## A young man of the Ice Age",
        "In 1912 William Sollas came back to the cave, found flint tools of the Ice Age, and showed that the skeleton was a man’s, from a far older time than Buckland had guessed. The ivory came from mammoth tusks. Modern dating has pushed his age back again and again, and today the Oxford museum where he lies gives it as about 33,000 to 34,000 years.[[cite:pr-paviland,paviland-oumnh]]",
        "## His world",
        "The Gower cave is on the shore today, but when he was buried the sea was far away: the cave looked out over a wide plain, some 110 kilometres from the coast. The chemistry of his bones shows that fish made up between a fifth and a sixth of what he ate, so his people may have moved between the coast and the hills with the seasons, or carried him from the coast to lie in this place.[[cite:pr-paviland]]",
        "## Why he matters",
        "The ochre, the shells and the ivory tell of people who honoured their dead with ceremony, long before farming, metal or writing. He is the oldest known ceremonial burial in western Europe, and later digs in the cave have found more than four thousand flints, teeth, bones, needles and bracelets, now shown at Swansea Museum and the National Museum in Cardiff.[[cite:pr-paviland,paviland-museum]]",
        "## Bring him home",
        "There was no museum in Wales to keep him in 1823, so he went to Oxford, where he is still on display. In 2007 he came home for a year, on loan to the National Museum in Cardiff, and for two centuries there have been calls for him to come back to Wales, and to Swansea, for good.[[cite:pr-paviland]]",
    ],
    cy=[
        "Nid boneddiges o gwbl yw Dynes Goch Pafiland, ond gŵr ifanc a roddwyd i orffwys yn ofalus iawn mewn ogof ar arfordir Gŵyr tua 33,000 o flynyddoedd yn ôl. Lliwiwyd ei esgyrn ag ocr coch a’i gladdu gydag addurniadau o gregyn ac ifori. Ef yw’r gladdedigaeth seremonïol hynaf y gwyddys amdani yng ngorllewin Ewrop, ac un o bobl gyntaf Cymru y gallwn adrodd eu hanes.[[cite:pr-paviland,paviland-museum]]",
        "|| Pryd | Tua 33,000 i 34,000 o flynyddoedd yn ôl, yn Oes yr Iâ ddiwethaf",
        "|| Ble | Twll yr Afr, Pafiland, rhwng Porth Einon a Rhosili yng Ngŵyr",
        "|| Fe’i cafwyd | 18 Ionawr 1823, gan William Buckland",
        "|| Fe’i claddwyd gyda | Ocr coch, cregyn gwichiaid, rhodenni a modrwyau o ifori mamoth",
        "|| Heddiw | Amgueddfa Hanes Natur Prifysgol Rhydychen",
        "## Yr ogof wrth y môr",
        "Ogof galchfaen yng nghlogwyni de Gŵyr yw Twll yr Afr, rhwng Porth Einon a Rhosili, a daeth pobl ati dro ar ôl tro drwy oesoedd hir cynhanes. Yn 1822 cafodd dau ddyn lleol, Daniel Davies a’r Parchedig John Davies, esgyrn anifeiliaid yno, yn eu plith ysgithr mamoth. Clywodd teulu Talbot o Gastell Penrhys am hyn, ac anfon gair i Rydychen.[[cite:pr-paviland]]",
        "## Darganfyddiad Buckland",
        "Daeth William Buckland, athro daeareg yn Rhydychen, ar 18 Ionawr 1823 a threulio wythnos yn yr ogof. Cafodd ysgerbwd yn gorwedd mewn pridd coch, a disgrifiodd yn fanwl yr hyn a orweddai gydag ef.[[cite:pr-paviland]]",
        "> Cefais yr ysgerbwd wedi’i orchuddio â haen o fath o bridd coch, a staeniai’r ddaear … Yn agos at y rhan o asgwrn y glun lle gwisgir y boced fel arfer, a phridd coch o’u hamgylch hwythau, roedd tua dau ddyrnaid o gregyn gwichiaid. | William Buckland, Reliquiae Diluvianae, 1823",
        "Yn erbyn yr asennau gorweddai deugain neu hanner cant o ddarnau o rodenni ifori a modrwyau bychain o’r un ifori, i gyd wedi’u staenio’n goch. Oherwydd yr addurniadau credai Buckland mai corff gwraig ydoedd, a thybiai na allai fod yn hŷn na chyfnod y Rhufeiniaid. Felly y cafodd y Ddynes Goch ei henw.[[cite:pr-paviland]]",
        "## Gŵr ifanc o Oes yr Iâ",
        "Yn 1912 daeth William Sollas yn ôl i’r ogof, cafodd offer fflint o Oes yr Iâ, a dangos mai ysgerbwd gŵr ydoedd, o gyfnod llawer hŷn nag a dybiodd Buckland. O ysgithrau mamoth y daeth yr ifori. Mae dyddio modern wedi gwthio ei oed yn ôl dro ar ôl tro, a heddiw mae’r amgueddfa yn Rhydychen lle gorwedda yn ei roi’n tua 33,000 i 34,000 o flynyddoedd.[[cite:pr-paviland,paviland-oumnh]]",
        "## Ei fyd",
        "Mae’r ogof yng Ngŵyr ar lan y môr heddiw, ond pan gladdwyd ef roedd y môr ymhell: edrychai’r ogof dros wastadedd eang, rhyw 110 cilomedr o’r arfordir. Dengys cemeg ei esgyrn mai pysgod oedd rhwng pumed a chweched ran o’i fwyd, felly efallai fod ei bobl yn symud rhwng yr arfordir a’r bryniau gyda’r tymhorau, neu iddynt ei gario o’r arfordir i orwedd yn y lle hwn.[[cite:pr-paviland]]",
        "## Pam y mae’n bwysig",
        "Mae’r ocr, y cregyn a’r ifori yn sôn am bobl a anrhydeddai eu meirw â seremoni, ymhell cyn ffermio, metel nac ysgrifen. Ef yw’r gladdedigaeth seremonïol hynaf y gwyddys amdani yng ngorllewin Ewrop, ac mae cloddio diweddarach yn yr ogof wedi cael mwy na phedair mil o fflintiau, dannedd, esgyrn, nodwyddau a breichledau, sydd i’w gweld heddiw yn Amgueddfa Abertawe ac yn yr Amgueddfa Genedlaethol yng Nghaerdydd.[[cite:pr-paviland,paviland-museum]]",
        "## Dewch ag ef adref",
        "Nid oedd amgueddfa yng Nghymru i’w gadw yn 1823, felly aeth i Rydychen, lle mae i’w weld o hyd. Yn 2007 daeth adref am flwyddyn, ar fenthyg i’r Amgueddfa Genedlaethol yng Nghaerdydd, ac ers dwy ganrif bu galwadau iddo ddod yn ôl i Gymru, ac i Abertawe, am byth.[[cite:pr-paviland]]",
    ],
    refs=[ALDHOUSE_GREEN, PREHIST],
)
