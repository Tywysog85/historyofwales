"""A five-minute read for the kingdom of Gododdin (Ifan, 20 November 2026: Google sends readers to this page). Added
after realm_more_3min.py by src/realm_rich.py. Cite prefix: r5-."""
CITES = {}
ADD = {}

_SKENE = "https://historyofwales.cymru/en/library/four-ancient-books-3"
_SKENE_CY = "https://historyofwales.cymru/cy/llyfrgell/four-ancient-books-3"
_SKENE_BY = ("W. F. Skene, The Four Ancient Books of Wales (Edinburgh, 1868), in this site’s library",
             "W. F. Skene, The Four Ancient Books of Wales (Caeredin, 1868), yn llyfrgell y wefan hon")

CITES["r5-skene-catraeth"] = dict(short=("Y Gododdin, 1868", "Y Gododdin, 1868"),
    t="The Book of Aneirin: Y Gododin, Welsh text and translation",
    by=_SKENE_BY,
    note=("‘The men went to Catraeth, loquacious was their host; / Fresh mead was their feast’; ‘Three hundred were contending with weapons’; the Welsh lines ‘O osgord vynydawc … O drychant namen vn gwr ny dyuu’, of the retinue of Mynyddog, of three hundred but one man did not return.",
          "‘Gwyr a aeth gatraeth oed fraeth eu llu. Glasved eu hancwyn’; ‘O osgord vynydawc … O drychant namen vn gwr ny dyuu’, o osgordd Mynyddog, o dri chant ond un gŵr ni ddaeth yn ôl."),
    url=_SKENE, url_cy=_SKENE_CY)
CITES["r5-skene-arthur"] = dict(short=("Y Gododdin, 1868", "Y Gododdin, 1868"),
    t="The Book of Aneirin: Y Gododin, the stanza of Gwawrddur",
    by=_SKENE_BY,
    note=("Of a warrior who pierced upwards of three hundred of the foe and fed his horses on barley in winter: ‘Black ravens croaked on the wall / Of the beautiful Caer. He was an Arthur / In the midst of the exhausting conflict.’",
          "Am ryfelwr a drywanodd dros dri chant o’r gelyn ac a borthai ei feirch ar haidd yn y gaeaf: ‘Gochore brein du ar uur / Caer cein bei ef arthur’."),
    url=_SKENE, url_cy=_SKENE_CY, lang="en")
CITES["r5-skene-dyfnwal"] = dict(short=("Y Gododdin, 1868", "Y Gododdin, 1868"),
    t="The Book of Aneirin: Y Gododin, the stanza of Dyfnwal",
    by=_SKENE_BY,
    note=("The Welsh text keeps the lines ‘Gweleis gwyr dullyawr gan awr adevyn / A phenn dyvynwal a breych brein ae cnoyn’, I saw the men in array who came with the dawn, and the head of Dyfnwal, ravens gnawed it.",
          "Mae’r testun Cymraeg yn cadw’r llinellau ‘Gweleis gwyr dullyawr gan awr adevyn / A phenn dyvynwal a breych brein ae cnoyn’, gwelais y gwŷr mewn rhes a ddaeth gyda’r wawr, a phen Dyfnwal, brain a’i cnoai."),
    url=_SKENE, url_cy=_SKENE_CY)
CITES["r5-hb-cunedda"] = dict(short=("Historia Brittonum", "Historia Brittonum"),
    t="Historia Brittonum, chapters 62–63",
    by=("the Historia Brittonum (c. 829), Latin text in J. A. Giles, Historical Documents concerning the Ancient Britons, in this site’s library", "yr Historia Brittonum (tua 829), testun Lladin yn J. A. Giles, Historical Documents concerning the Ancient Britons, yn llyfrgell y wefan hon"),
    note=("Cunedag, with his eight sons, came from the north, from the country called Manau Guotodin, Manaw Gododdin, a hundred and forty-six years before Maelgwn reigned, and drove the Irish out of those lands with great slaughter, so that they never returned; in the same passage Talhaearn Tad Awen, Neirin, Taliesin, Bluchbard and Cian are named as famed together in British verse.",
          "Daeth Cunedda, gyda’i wyth mab, o’r gogledd, o’r wlad a elwir Manaw Gododdin, gant a phedwar deg a chwech o flynyddoedd cyn i Faelgwn deyrnasu, a gyrrodd y Gwyddyl allan o’r tiroedd hynny â lladdfa fawr, fel na ddaethant yn ôl byth; yn yr un darn enwir Talhaearn Tad Awen, Neirin, Taliesin, Bluchbard a Chian yn enwog gyda’i gilydd ym marddoniaeth y Brythoniaid."),
    url="https://historyofwales.cymru/en/library/giles-documents-nennius-2", url_cy="https://historyofwales.cymru/cy/llyfrgell/giles-documents-nennius-2", lang="en")
CITES["r5-lloyd-cunedda"] = dict(short=("J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales"),
    t="A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter IV",
    by=("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive"),
    note=("The coming of Cunedda from Manaw Gododdin, and the tradition that his sons and grandson gave their names to Ceredigion, Meirionnydd, Edeirnion, Dunoding and other districts of Wales.",
          "Dyfodiad Cunedda o Fanaw Gododdin, a’r traddodiad i’w feibion a’i ŵyr roi eu henwau i Geredigion, Meirionnydd, Edeirnion, Dunoding a rhanbarthau eraill yng Nghymru."),
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt", lang="en")
CITES["r5-nlw-aneirin"] = dict(short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
    t="The Book of Aneirin (Cardiff MS 2.81)",
    by=("National Library of Wales, digital gallery", "Llyfrgell Genedlaethol Cymru, oriel ddigidol"),
    note=("Thirty-eight pages, written about 1250–1300 by two scribes; owned by the poets Dafydd Nanmor and Gwilym Tew; later at Hengwrt; bought by Cardiff Free Library in 1896.",
          "Tri deg wyth tudalen, a ysgrifennwyd tua 1250–1300 gan ddau gopïydd; bu’n eiddo i’r beirdd Dafydd Nanmor a Gwilym Tew; yn ddiweddarach yn yr Hengwrt; prynwyd gan Lyfrgell Rydd Caerdydd yn 1896."),
    url="https://www.library.wales/discover/digital-gallery/manuscripts/the-middle-ages/book-of-aneirin", lang="en")

ADD["gododdin"] = dict(en=[
    "## The men who went to Catraeth",
    "The poem is the kingdom’s great memorial. Its best-known lines are a lament and a boast at once: ‘The men went to Catraeth, loquacious was their host; fresh mead was their feast.’ Three hundred, the poem says, were contending with weapons, and its Welsh text tells that of the retinue of Mynyddog, of three hundred, but one man returned.[[cite:r5-skene-catraeth]]",
    "Each stanza gives one warrior his due: his horse, his shield, his courage, the debt of mead he paid in the battle. In this way the war-band of a northern British kingdom has kept its names for fourteen hundred years, and their honour was carried down by the Welsh, who copied and treasured the poem.",
    "## He was an Arthur",
    "Y Gododdin holds one of the oldest mentions of Arthur anywhere. Of the warrior Gwawrddur, who struck down more than three hundred of the foe and fed his horses on barley in winter, the poet says that black ravens croaked on the wall of the fortress, and that in the midst of the struggle ‘he was an Arthur’.[[cite:r5-skene-arthur]] The poet could name no greater hero to measure him against. To the men of Gododdin, Arthur was already the standard of courage.",
    "## The head of Dyfnwal",
    "The poem grew as it was sung. One stanza tells: ‘I saw the men in array who came with the dawn, and the head of Dyfnwal, ravens gnawed it.’[[cite:r5-skene-dyfnwal]] This is Domnall Brecc, king of Dál Riata, who fell at Strathcarron in 642 fighting Owain, king of the Britons of Strathclyde. So the song of Gododdin also kept the victory of a fellow British kingdom of the North.",
    "## Cunedda and his sons",
    "The Historia Brittonum tells that Cunedda came with his eight sons from the north, from the country called Manaw Gododdin, a hundred and forty-six years before Maelgwn reigned, and drove the Irish out of the lands of Wales with great slaughter, so that they never came back.[[cite:r5-hb-cunedda]] Welsh tradition names his sons and grandsons as the founders of Ceredigion, Meirionnydd, Edeirnion, Dunoding and other lands of the north and west.[[cite:r5-lloyd-cunedda]] Gwynedd, the greatest of the Welsh kingdoms, traced its royal line to Gododdin.",
    "## Aneirin among the poets",
    "The Historia Brittonum remembers the poet too. In the days of Ida of Bernicia, it says, when Outigirn fought bravely against the English, Talhaearn Tad Awen was famed in poetry, and Neirin, Aneirin, and Taliesin, Bluchbard and Cian, called Gwenith Gwawd, all at one time were famed in British verse.[[cite:r5-hb-cunedda]] So Aneirin of the Gododdin stands beside Taliesin as one of the first poets of the Welsh, the Cynfeirdd, whose words are still read in the language they sang in.",
    "## How the poem came to Wales",
    "When Din Eidyn fell, the memory of the Gododdin went south with the Britons who carried it, and it was in Wales that the poem was kept. It survives in one book, Llyfr Aneirin, the Book of Aneirin, written by two scribes about 1250–1300. Two Welsh poets, Dafydd Nanmor and Gwilym Tew, owned it in the fifteenth century; it later lay in the great library at Hengwrt, and in 1896 Cardiff Free Library bought it.[[cite:r5-nlw-aneirin]] In 1868 W. F. Skene printed its Welsh text with a translation in The Four Ancient Books of Wales.[[cite:r5-skene-catraeth]]",
    "The Gododdin were Britons, men of the same speech and the same island as the people of Wales. Their kingdom in the North was lost, but their names live on in the oldest poem of the Welsh language.",
], cy=[
    "## Y gwŷr a aeth Gatraeth",
    "Y gerdd yw cofeb fawr y deyrnas. Mae ei llinellau mwyaf adnabyddus yn alarnad ac yn ymffrost ar yr un pryd: ‘Gwyr a aeth gatraeth oed fraeth eu llu. Glasved eu hancwyn.’ Roedd tri chant, medd y gerdd, yn ymladd ag arfau, ac mae ei thestun Cymraeg yn dweud mai o osgordd Mynyddog, o dri chant, dim ond un gŵr a ddaeth yn ôl.[[cite:r5-skene-catraeth]]",
    "Mae pob pennill yn rhoi i un rhyfelwr ei haeddiant: ei farch, ei darian, ei ddewrder, y ddyled o fedd a dalodd yn y frwydr. Yn y modd hwn mae gosgordd teyrnas Frythonig yn y Gogledd wedi cadw’i henwau am bedair canrif ar ddeg, a chariwyd eu clod gan y Cymry, a gopïodd ac a drysorodd y gerdd.",
    "## Roedd ef yn Arthur",
    "Mae’r Gododdin yn cynnwys un o’r cyfeiriadau hynaf at Arthur yn unman. Am y rhyfelwr Gwawrddur, a drawodd i lawr dros dri chant o’r gelyn ac a borthai ei feirch ar haidd yn y gaeaf, dywed y bardd i frain du grawcian ar fur y gaer, ac mai Arthur oedd ef yng nghanol y frwydr.[[cite:r5-skene-arthur]] Ni allai’r bardd enwi arwr mwy i’w fesur yn ei erbyn. I wŷr Gododdin, Arthur oedd mesur dewrder eisoes.",
    "## Pen Dyfnwal",
    "Tyfodd y gerdd wrth ei chanu. Dywed un pennill: ‘Gweleis gwyr dullyawr gan awr adevyn / A phenn dyvynwal a breych brein ae cnoyn’, gwelais y gwŷr mewn rhes a ddaeth gyda’r wawr, a phen Dyfnwal, brain a’i cnoai.[[cite:r5-skene-dyfnwal]] Domnall Brecc, brenin Dál Riata, yw hwn, a syrthiodd yn Strathcarron yn 642 yn ymladd ag Owain, brenin Brythoniaid Ystrad Clud. Felly cadwodd cân y Gododdin hefyd fuddugoliaeth un o deyrnasoedd Brythonig eraill y Gogledd.",
    "## Cunedda a’i feibion",
    "Dywed yr Historia Brittonum i Gunedda ddod gyda’i wyth mab o’r gogledd, o’r wlad a elwir Manaw Gododdin, gant a phedwar deg a chwech o flynyddoedd cyn i Faelgwn deyrnasu, a gyrru’r Gwyddyl allan o diroedd Cymru â lladdfa fawr, fel na ddaethant yn ôl byth.[[cite:r5-hb-cunedda]] Mae traddodiad Cymru yn enwi ei feibion a’i wyrion yn sylfaenwyr Ceredigion, Meirionnydd, Edeirnion, Dunoding a thiroedd eraill y gogledd a’r gorllewin.[[cite:r5-lloyd-cunedda]] Olrheiniai Gwynedd, y fwyaf o deyrnasoedd Cymru, ei llinach frenhinol i Ododdin.",
    "## Aneirin ymhlith y beirdd",
    "Mae’r Historia Brittonum yn cofio’r bardd hefyd. Yn nyddiau Ida o Frynaich, meddai, pan ymladdai Outigirn yn ddewr yn erbyn y Saeson, roedd Talhaearn Tad Awen yn enwog mewn barddoniaeth, a Neirin, sef Aneirin, a Thaliesin, Bluchbard a Chian, a elwid Gwenith Gwawd, oll ar yr un pryd yn enwog ym marddoniaeth y Brythoniaid.[[cite:r5-hb-cunedda]] Felly saif Aneirin y Gododdin gyda Thaliesin yn un o feirdd cyntaf y Cymry, y Cynfeirdd, y darllenir eu geiriau o hyd yn yr iaith y canent ynddi.",
    "## Sut y daeth y gerdd i Gymru",
    "Pan syrthiodd Din Eidyn, aeth cof y Gododdin tua’r de gyda’r Brythoniaid a’i cariodd, ac yng Nghymru y cadwyd y gerdd. Mae wedi goroesi mewn un llyfr, Llyfr Aneirin, a ysgrifennwyd gan ddau gopïydd tua 1250–1300. Bu’n eiddo i ddau fardd o Gymro, Dafydd Nanmor a Gwilym Tew, yn y bymthegfed ganrif; yn ddiweddarach bu yn llyfrgell fawr yr Hengwrt, ac yn 1896 fe’i prynwyd gan Lyfrgell Rydd Caerdydd.[[cite:r5-nlw-aneirin]] Yn 1868 argraffodd W. F. Skene ei thestun Cymraeg gyda chyfieithiad yn The Four Ancient Books of Wales.[[cite:r5-skene-catraeth]]",
    "Brythoniaid oedd y Gododdin, gwŷr o’r un iaith a’r un ynys â phobl Cymru. Collwyd eu teyrnas yn y Gogledd, ond mae eu henwau’n fyw o hyd yn y gerdd hynaf yn yr iaith Gymraeg.",
])
