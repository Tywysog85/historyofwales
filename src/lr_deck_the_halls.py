"""The Welsh tune of Deck the Halls, ‘Nos Galan’: a long read
(story-deck-the-halls-nos-galan.html, /en/long-reads/deck-the-halls-nos-galan, /cy/erthyglau/nos-galan-yr-alaw).

Read for this page (no Wikipedia): Handy Finch, Deck the Hall: A Comprehensive History, parts 1 to 4 (every known printing, with pictures and transcripts
of the pages); Edward Jones, Musical and Poetical Relicks of the Welsh Bards, 1784 (Internet Archive), read for the penillion and the verse ‘O mor gynnes’;
Dictionary of Welsh Biography (John Parry, Evan Williams, Edward Jones, John Thomas, Talhaiarn); Scottish Nation entry on Thomas Oliphant at Electric Scotland;
this site’s own cites for the New Year customs, the penillion and Parri Ddall.
Refused or not open, so left alone: National Library of Wales catalogue, Museum Wales, the Bangor thesis on the fiddler’s book (CORE), Tune Archive, LancasterHistory.
The tune is NOT in a Parry manuscript of the 1740s nor in Antient British Music (1742): the first writing of it is the fiddler John Thomas’s book, about 1752.
Mozart: no work of his with the tune has been found, and the page says so. Haydn: Thomson’s Welsh collection, volume 2, about 1813.
"""
from lrkit import CC0, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("dth-")
_H1 = "https://handyfinch.com/create/deck-the-hall-a-comprehensive-history"
_H2 = "https://handyfinch.com/create/deck-the-hall-part-2"
_H3 = "https://handyfinch.com/create/deck-the-hall-part-3"
_H4 = "https://handyfinch.com/create/deck-the-hall-part-4"
_R84 = "https://archive.org/details/musicalpoeticalr00jone"
_JP = "https://biography.wales/article/s-PARR-JOH-1710"
_EW = "https://biography.wales/article/s-WILL-EVA-1706"
_EJ = "https://biography.wales/article/s-JONE-EDW-1752"
_JT = "https://biography.wales/article/s-THOM-JOH-1826"
_TA = "https://biography.wales/article/s-JONE-JOH-1810"
_OL = "https://electricscotland.com/webclans/ntor/oliphants6.htm"
_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig")

FIGS = {
    "dth-parry": fig("John_Parry,_harpist.jpeg", "William Parry", PD,
        "John Parry, Parri Ddall, at his harp, painted by his son William Parry. He was the first to print the tune",
        "John Parry, Parri Ddall, wrth ei delyn, gan ei fab William Parry. Ef oedd y cyntaf i argraffu’r alaw", 385, 448),
    "dth-harp": fig("Welsh Triple Harp MET DT267636.jpg", "John Richards of Llanrwst; Metropolitan Museum of Art, New York", CC0,
        "A Welsh triple harp made by John Richards of Llanrwst, now in the Metropolitan Museum of Art, New York",
        "Telyn deires Gymreig o waith John Richards o Lanrwst, sydd bellach yn Amgueddfa Gelf Metropolitan, Efrog Newydd", 647, 1000),
    "dth-talhaiarn": fig("Portrait of Talhaiarn (4674491).jpg", "William Roos", PD,
        "Talhaiarn, painted by William Roos. His are the Cymraeg words that stood beside ‘Deck the hall’ in 1862",
        "Talhaiarn, gan William Roos. Ei eiriau Cymraeg ef a safai wrth ochr ‘Deck the hall’ yn 1862", 806, 1000),
}

CITES = dict([
    _src("h1", "Handy Finch, part 1", "Handy Finch, rhan 1", "Deck the Hall: A Comprehensive History, Part 1", "Handy Finch, 2020–22", "Handy Finch, 2020–22",
         "The fiddler’s book, Parry, Edward Jones, Jane Austen and the London stage, with pictures of the pages.", "Llyfr y ffidler, Parry, Edward Jones, Jane Austen a llwyfan Llundain, gyda lluniau o’r tudalennau.", _H1),
    _src("h2", "Handy Finch, part 2", "Handy Finch, rhan 2", "Deck the Hall: A Comprehensive History, Part 2", "Handy Finch, 2020–22", "Handy Finch, 2020–22",
         "The printings of 1800 to 1850, among them Thomson’s with Haydn’s music.", "Argraffiadau 1800 hyd 1850, yn eu plith un Thomson gyda cherddoriaeth Haydn.", _H2),
    _src("h3", "Handy Finch, part 3", "Handy Finch, rhan 3", "Deck the Hall: A Comprehensive History, Part 3", "Handy Finch, 2020–22", "Handy Finch, 2020–22",
         "The words and the preface of 1862, Hullah, Ceiriog and the Pennsylvania School Journal.", "Geiriau a rhagair 1862, Hullah, Ceiriog a’r Pennsylvania School Journal.", _H3),
    _src("h4", "Handy Finch, part 4", "Handy Finch, rhan 4", "Deck the Hall: A Comprehensive History, Part 4", "Handy Finch, 2020–22", "Handy Finch, 2020–22",
         "J. Lloyd Williams, the Barmouth stonemason’s song, Father Finn and the penillion of 1920.", "J. Lloyd Williams, cân y saer maen o’r Bermo, y Tad Finn a phenillion 1920.", _H4),
    _src("r84", "Edward Jones, 1784", "Edward Jones, 1784", "Musical and Poetical Relicks of the Welsh Bards", "Edward Jones, London, 1784 (Internet Archive)", "Edward Jones, Llundain, 1784 (Internet Archive)",
         "The verse ‘O mor gynnes’, and how penillion were sung to the harp.", "Y pennill ‘O mor gynnes’, a’r modd y cenid penillion gyda’r delyn.", _R84),
    _src("jp", "DWB, John Parry", "Y Bywgraffiadur, John Parry", "PARRY, JOHN (‘The Blind Harpist’; 1710? – 1782)", *_DWB,
         "His three books, of 1742, 1761 and 1781.", "Ei dri llyfr, 1742, 1761 ac 1781.", _JP),
    _src("ew", "DWB, Evan Williams", "Y Bywgraffiadur, Evan Williams", "WILLIAMS, EVAN (1706 – ?), harpist", *_DWB,
         "Parry’s helper in the book of 1742.", "Cynorthwywr Parry gyda llyfr 1742.", _EW),
    _src("ej", "DWB, Edward Jones", "Y Bywgraffiadur, Edward Jones", "JONES, EDWARD (‘Bardd y Brenin’; 1752 – 1824)", *_DWB,
         "The harper of Llandderfel, his books and his post at court.", "Telynor Llandderfel, ei lyfrau a’i swydd yn y llys.", _EJ),
    _src("jt", "DWB, John Thomas", "Y Bywgraffiadur, John Thomas", "THOMAS, JOHN (‘Pencerdd Gwalia’; 1826 – 1913)", *_DWB,
         "The harpist from Bridgend, his training and his concerts.", "Y telynor o Ben-y-bont ar Ogwr, ei hyfforddiant a’i gyngherddau.", _JT),
    _src("ta", "DWB, Talhaiarn", "Y Bywgraffiadur, Talhaiarn", "JONES, JOHN (‘Talhaiarn’; 1810 – 1869)", *_DWB,
         "The poet born at the Harp, and his songs.", "Y bardd a aned yn yr Harp, a’i ganeuon.", _TA),
    _src("ol", "The Scottish Nation, Oliphant", "The Scottish Nation, Oliphant", "OLIPHANT, Thomas, writer and musical composer", "Electric Scotland", "Electric Scotland",
         "His birth on Christmas Day, his madrigals and his other English words.", "Ei eni ar Ddydd Nadolig, ei fadrigalau a’i eiriau Saesneg eraill.", _OL),
])

TITLE = "Deck the Halls Is Welsh: The Story of the Tune Nos Galan"
TITLE_CY = "Nos Galan: yr alaw Gymreig a ddaeth yn Deck the Halls"

P_EN = _own([
    "Every December, in shops and schools and churches on both sides of the Atlantic, people sing Deck the Halls. They sing about holly, and they come in all together on the fa la la. The tune is Welsh. Its name is Nos Galan, which is the Cymraeg (Welsh) for New Year’s Eve, and it was a harper’s tune, and a fiddler’s, for more than a hundred years before anybody put holly to it. The English words were not written until 1862. They came out in a book made by a harpist from Bridgend, with Cymraeg verses beside them on the same tune, and those were about the last night of the year.[[h1,h3]]",
    "|| The tune | Nos Galan, ‘New Year’s Eve’",
    "|| First written down | About 1752, by the Welsh fiddler John Thomas",
    "|| First printed | 1761, by John Parry, the blind harper of Ruabon",
    "|| First words in print | 1784, by Edward Jones, Bardd y Brenin",
    "|| ‘Deck the hall’ | 1862, by Thomas Oliphant, in John Thomas’s Welsh Melodies",
    "|| ‘Gay apparel’ | 1877, in the Pennsylvania School Journal",
    "## The Fiddler’s Notebook",
    "About the year 1752 a fiddler named John Thomas kept a book of tunes. It was his own working book, written out by hand. There are 526 tunes in it, and for some of them he used a shorthand that he seems to have made up himself, with small note-heads and lines to show how the music rose and fell. It was enough to jog his memory about a tune that he already had by heart. The name Nos Galan is in the book twice, in his lists, and the tune itself is there once, in the shorthand. That is the oldest writing of it that has been found. The book is now in the National Library of Wales at Aberystwyth.[[h1]]",
    "He was a different man from the John Thomas who comes into the story a century later. What his notebook shows is that the tune was common property by then, the sort of thing that a working fiddler had to know. It is often called a dance tune of the sixteenth century, played while the merrymakers danced round the harper, and it has been claimed for Nantgarw as well as for the north.[[cite:fin1-dp-nosgalan]] Set the fiddler’s marks beside the tune as it was printed thirty years later, and the two rise and fall together. Only the fa la la is missing. A man playing for company could leave that to the company.[[h1]]",
    "## The Blind Harper of Ruabon",
    "The first man to print it could not see the page. John Parry, Parri Ddall, was born near Nefyn about 1710 and became the harper of the Williams Wynn family at Wynnstay, by Ruabon. He was one of the best in the kingdom, and played in London, Cambridge, Oxford and Dublin.[[jp]] In 1742 he and another harper, Evan Williams of Llangybi, brought out a book called Antient British Music. Nos Galan has often been said to be in that one, but it is not. It came in his second book, in 1761, among some little pieces for the guitar, and he gave it no name at all. It is simply ‘Air 7th’.[[jp,ew,h1]]",
    "!! dth-parry",
    "Twenty years after that he gave it its name. In British Harmony, in 1781, it is ‘Nôs Calan’, and by now it opens with the falling notes that everyone knows. Parry set four variations after it, each with more notes than the one before, for a harper who wanted to show what his fingers could do.[[h1]] He died the next year. His book had put the old airs of Wales on paper, where they could travel without a harper to carry them, and this one was about to go a very long way.[[jp]]",
    "-> person-parri-ddall.html | Parri Ddall, the blind harper of Ruabon",
    "## O Mor Gynnes",
    "The words arrived in 1784. Edward Jones came from Llandderfel in Merioneth, out of a family where the father made harps and played them. He went to London about 1775, taught the harp to people of rank, became harper to the Prince of Wales, and was known as Bardd y Brenin, the King’s Bard, when the Prince became King.[[ej]] His great book was called Musical and Poetical Relicks of the Welsh Bards, and in it Nos Galan has a verse to be sung. ‘O mor gynnes mynwes meinwen’, it begins: oh, how warm is my fair one’s breast. How sweet is the clover grove, it goes on, and how sweet are the kisses.[[r84,h1]]",
    "It is a love song, then, and there is no New Year in it anywhere. But it was never thought of as the one set of words that belonged to the tune. It was a pennill, a loose verse, one of hundreds that people had in their heads. ‘One set of words is not, like an English song, confined to one tune, but commonly sung to several’, Jones explained.[[r84]] When he printed the book again in 1794 he put an English title over the tune, ‘New year’s Night’, and a note underneath to say that ‘feasting and mirth are universal in Wales, to this day, on the Eve of the New year’.[[h1]]",
    "-> person-bardd-y-brenin.html | Edward Jones, Bardd y Brenin",
    "## Where the Fa La La Came From",
    "Why should a tune have a gap in it after every line? Because it was made for company. Jones tells how it was done in the mountain counties of Merioneth and Caernarfon. Men and women sat round the harp and sang penillion in turn, one answering another. Some of them carried hundreds of verses in their memory, or thousands, and if the memory failed they made one up. Nobody could sing a verse that had been sung already. They danced until they were tired, and then they sang, and it went on through the night, parish against parish.[[r84]]",
    "!! dth-harp",
    "One person sang the line, and the rest came in on the refrain. J. Lloyd Williams, the editor of the Journal of the Welsh Folk Song Society, named Nos Galan as the pattern of that way of singing, a solo and a chorus by turns, and said that it was common both in the north and in the south.[[h4]] The harp had a turn too. In the book of 1784 the voices have their fal lal after the first, second and last lines, but after the third there are no words. The harper runs through it alone. Ten years later Jones gave the singers something for that place as well, ‘dadlea dadlea lal lal la’. So the fa la la is what is left of a roomful of people answering the singer.[[h1]]",
    "-> story-penillion-and-cerdd-dant.html | Penillion singing and cerdd dant",
    "## The Night It Was For",
    "The night itself was well worth a tune. For the Cymry (the Welsh) in the old days the turn of the year was a bigger feast than Christmas. Debts were paid before the old year was out, and nothing at all was lent on the first day of the new one. People watched to see who would be first over the doorstep, because that visitor brought the luck of the whole year, good or bad.[[cite:lr-cal-owen]] In south Pembrokeshire some danced the old year out, and some drank it out, and many walked it out. In Glamorgan the Mari Lwyd went round the doors in the dark, the grey mare with her ribbons and her white sheet, and a noisy party of singers behind her. By the morning the children were at the door for their calennig, the New Year’s gift.[[cite:lr-galan-jcd]]",
    "-> story-calennig.html | Calennig, the Welsh New Year’s gift",
    "-> story-mari-lwyd.html | The Mari Lwyd, the grey mare at the door",
    "## Jane Austen’s Copy",
    "Once it was in print the English took to it. In 1794 it was on the London stage. A Mrs Bland sang it in an opera called The Cherokee, with new words about a shepherd, and as ‘Fal Lal La, the Favorite Welch Air’ it sold in sheet after sheet. The next year she was singing it again, in another piece, and in 1798 it was turned into a march for Blue Beard.[[h1]] At about the same time a young woman copied it into her music book by hand, under the name Nos Galen, with ten variations for the keyboard. The handwriting is Jane Austen’s. It comes fourth of about thirty tunes that she copied into that album, which was meant for young beginners.[[h1]]",
    "Great names have gathered round it since. Joseph Haydn’s is there by right. George Thomson of Edinburgh published three volumes of Welsh airs with accompaniments by some of the foremost composers of Europe, and in the second, of about 1813, is Nos Galan with music by Haydn. A Mrs Grant wrote the words, all snow and north wind, with a castle lit up for the feast, and she kept the fal la.[[h2]] Mozart’s name is another matter. Books of the 1930s say that he used the tune in a piece for violin and piano. A researcher who listened to every one of his violin sonatas, and to his variations as well, did not find it in any of them.[[h1]]",
    "## St David’s Day, 1862",
    "John Thomas was born in Bridgend on St David’s Day 1826. He won a triple harp at the Abergavenny eisteddfod when he was twelve, and Ada, Countess of Lovelace, the daughter of Lord Byron, helped to send him to the Royal Academy of Music. He played all over Europe. The eisteddfod at Aberdare gave him the name Pencerdd Gwalia in 1861, the chief musician of Wales, and in 1862 he gave his first London concert of the music of his own country.[[jt]] In the same year he brought out his Welsh Melodies. The preface is dated St David’s Day. Wales had so much music of its own, he wrote, and still so few of the tunes were known outside it, or else they were known in ‘a mutilated form’. He called the book ‘a labour of love’.[[h3]]",
    "He wanted words in both languages, and he asked two men for them. For the Cymraeg he went to Talhaiarn, who was John Jones, an architect, one of the superintendents of the building of the Crystal Palace. Talhaiarn had been born at an inn called the Harp, in Llanfair Talhaiarn.[[ta]] As a young man he had learned to sing penillion from a tailor, Sam of Efenechtyd, who could not read but had any number of verses by heart.[[cite:bk-penillion-ccd2]] ‘Goreu pleser ar nos Galan, Tŷ a thân a theulu diddan’, he wrote: the best pleasure on New Year’s Eve is a house and a fire and a contented family. A clean heart comes next, and yellow beer, and a gentle verse to the sound of the harp. He ends with a good new year to the household, and to Wales.[[h3]]",
    "!! dth-talhaiarn",
    "-> person-talhaiarn.html | Talhaiarn, the poet of the Harp",
    "-> person-john-thomas-pencerdd-gwalia.html | John Thomas, Pencerdd Gwalia",
    "## Boughs of Holly",
    "For the English words he went to Thomas Oliphant, a Scotsman from Perthshire, who had been born on Christmas Day 1799. He had been honorary secretary of the Madrigal Society in London, and he had made English words for a great many Italian madrigals, sometimes translating them and sometimes writing something new.[[ol,h3]] This time he wrote something new. ‘Deck the hall with boughs of holly’, he began, and there was the most famous line that a Welsh tune ever had. He kept the feast, and the harp too: ‘Strike the harp, and join in chorus’. It was a merrier song than the one that is sung now. ‘Fill the mead-cup, drain the barrel’, says the third line, and they went on ‘laughing, quaffing all together’ to the end.[[h3]]",
    "John Thomas’s own preface explains how the two of them had worked. Each was given the old name of the tune, and from the name he made his own poem.[[h3]] The two songs stand side by side on the page like two guests at one party. But in 1866 John Hullah put the English one into his Song Book, under the title Deck the Hall, and added that the words had been translated from Talhaiarn. They had not been. People have gone on repeating it ever since. Still, Hullah did say plainly that it came from ‘Thomas’s Welsh Melodies’, and that the tune was New Year’s Eve.[[h3]]",
    "## The School Song from Pennsylvania",
    "The words that most people sing were mended in America, for the use of schools. In December 1877 the song was printed in the Pennsylvania School Journal. J. P. McCaskey of Lancaster was one of its two editors, and he sold supplements of music to teachers. The barrel had gone. Instead of filling the mead-cup, the children were to sing ‘Don we now our gay apparel’, and the flowing bowl had turned into the blazing Yule. The tune was altered as well. The harper’s turn after the third line was cut out altogether, and the last fa la la began on one note struck four times over.[[h3]]",
    "McCaskey put that version into one songbook after another, and at times the words ‘Welsh Air’ were left off it. In 1917 Father Finn gave back the missing bars in his own carol book, and he printed ‘Old Welsh Air’ at the head of it. He sang of Yuletide in place of Christmas, and in his first line it is ‘halls’ and not ‘hall’, although the title still has only one.[[h3,h4]] That is the carol as it is known today: a Welsh tune, a Scotsman’s holly, and some new clothes from Pennsylvania.",
    "## The Tune at Home",
    "In Wales the poets went on giving it verses of its own. Ceiriog thought it a pity that so many Welsh tunes had been given English words, with nothing as good in Cymraeg, and he set out to mend that. He printed one set of words for Nos Galan in his Cant o Ganeuon in 1863, and in 1873 there was another in Brinley Richards’s Songs of Wales. ‘Oer yw’r gŵr sy’n methu caru’, they begin: cold is the man who cannot love the dear old mountains of Wales. There is snow on Eryri, although she has a flannel blanket on, and colder than that are the people who do not trouble to meet one another on Nos Galan.[[h3]] Even the temperance movement had its turn. In 1865 it was printed with verses in praise of sobriety, and there was no yellow beer in those.[[h3]]",
    "It had cousins as well. In July 1910 Mrs Mary Davies took down a song from David Jones, a stonemason of Barmouth, and the next spring she got him to sing it into a phonograph. It tells of a journey to Tywyn with a friend named Deio, by way of Tal-y-llyn, and after every line there is a la la la. It belongs to the same family as Nos Galan. In 1920 the old tune was set for the schools of Wales as a piece of penillion singing, with the harp or the piano playing the air and the children fitting other notes to it, as Edward Jones had heard it done.[[h4]]",
    "So when the fa la la comes round next December, it is worth knowing what it is. It is the answer that a company of neighbours gave to one singer beside the harp, before the next one took up the verse. A fiddler noted it down so that he should not forget it. A blind man put it in print. It has been to the opera and to school in Pennsylvania since then, and it has picked up some holly on the way, but it has kept its shape, and it has kept the gaps where everyone comes in. In Wales it still has its own name, and its own night.[[h1,h3,h4]]",
])

P_CY = _own([
    "Bob mis Rhagfyr, mewn siopau ac ysgolion ac eglwysi ar ddwy lan yr Iwerydd, bydd pobl yn canu Deck the Halls. Am gelyn y canant, ac mae pawb yn dod i mewn gyda’i gilydd ar y ffa la la. Alaw Gymreig yw hi. Nos Galan yw ei henw, ac alaw telynor oedd hi, ac alaw ffidler, am fwy na chan mlynedd cyn i neb roi celyn wrthi. Nid ysgrifennwyd y geiriau Saesneg tan 1862. Mewn llyfr o waith telynor o Ben-y-bont ar Ogwr y daethant allan, a phenillion Cymraeg wrth eu hochr ar yr un alaw, a sôn am noson olaf y flwyddyn yr oedd y rheini.[[h1,h3]]",
    "|| Yr alaw | Nos Galan",
    "|| Ei hysgrifennu gyntaf | Tua 1752, gan y ffidler o Gymro John Thomas",
    "|| Ei hargraffu gyntaf | 1761, gan John Parry, telynor dall Rhiwabon",
    "|| Y geiriau cyntaf mewn print | 1784, gan Edward Jones, Bardd y Brenin",
    "|| ‘Deck the hall’ | 1862, gan Thomas Oliphant, yn Welsh Melodies John Thomas",
    "|| ‘Gay apparel’ | 1877, yn y Pennsylvania School Journal",
    "## Llyfr nodiadau’r ffidler",
    "Tua’r flwyddyn 1752 cadwai ffidler o’r enw John Thomas lyfr alawon. Ei lyfr gwaith ei hun oedd, wedi’i ysgrifennu â llaw. Mae 526 o alawon ynddo, ac i rai ohonynt defnyddiodd law-fer yr ymddengys iddo’i dyfeisio ei hun, â phennau nodau bychain a llinellau i ddangos sut y codai ac y disgynnai’r miwsig. Roedd hynny’n ddigon i brocio’i gof am alaw a wyddai eisoes. Mae’r enw Nos Galan yn y llyfr ddwywaith, yn ei restrau, ac mae’r alaw ei hun yno unwaith, yn y llaw-fer. Dyna’r cofnod hynaf ohoni y cafwyd hyd iddo. Yn Llyfrgell Genedlaethol Cymru yn Aberystwyth y mae’r llyfr bellach.[[h1]]",
    "Dyn gwahanol oedd hwn i’r John Thomas a ddaw i’r stori ganrif yn ddiweddarach. Yr hyn a ddengys ei lyfr yw bod yr alaw’n eiddo i bawb erbyn hynny, y math o beth yr oedd yn rhaid i ffidler wrth ei waith ei wybod. Fe’i gelwir yn aml yn alaw ddawns o’r unfed ganrif ar bymtheg, a genid tra dawnsiai’r cwmni o amgylch y telynor, a hawliwyd hi i Nantgarw yn ogystal ag i’r gogledd.[[cite:fin1-dp-nosgalan]] Rhowch farciau’r ffidler wrth ochr yr alaw fel yr argraffwyd hi ddeng mlynedd ar hugain wedyn, ac mae’r ddwy’n codi ac yn disgyn gyda’i gilydd. Dim ond y ffa la la sydd ar goll. Gallai dyn a ganai i gwmni adael hwnnw i’r cwmni.[[h1]]",
    "## Telynor dall Rhiwabon",
    "Ni allai’r dyn cyntaf i’w hargraffu weld y tudalen. Ganed John Parry, Parri Ddall, ger Nefyn tua 1710, a daeth yn delynor i deulu Williams Wynn yn Wynnstay, ger Rhiwabon. Roedd yn un o’r goreuon yn y deyrnas, a chanodd yn Llundain, Caergrawnt, Rhydychen a Dulyn.[[jp]] Yn 1742 cyhoeddodd ef a thelynor arall, Evan Williams o Langybi, lyfr o’r enw Antient British Music. Dywedwyd yn aml fod Nos Galan yn hwnnw, ond nid yw hi yno. Yn ei ail lyfr y daeth, yn 1761, ymhlith darnau bach i’r gitâr, ac ni roddodd enw arni o gwbl. ‘Air 7th’ yw hi, a dim mwy.[[jp,ew,h1]]",
    "!! dth-parry",
    "Ugain mlynedd wedi hynny y rhoddodd ei henw iddi. Yn British Harmony, yn 1781, ‘Nôs Calan’ yw hi, ac erbyn hyn mae’n agor â’r nodau disgynnol y mae pawb yn eu hadnabod. Gosododd Parry bedwar amrywiad ar ei hôl, pob un â mwy o nodau na’r un o’i flaen, i delynor a oedd am ddangos beth a allai ei fysedd ei wneud.[[h1]] Bu farw’r flwyddyn wedyn. Roedd ei lyfr wedi rhoi hen alawon Cymru ar bapur, lle gallent deithio heb delynor i’w cario, ac roedd hon ar fin mynd ymhell iawn.[[jp]]",
    "-> person-parri-ddall.html | Parri Ddall, telynor dall Rhiwabon",
    "## O mor gynnes",
    "Yn 1784 y daeth y geiriau. O Landderfel ym Meirionnydd yr hanai Edward Jones, o deulu lle’r oedd y tad yn gwneud telynau ac yn eu canu. Aeth i Lundain tua 1775, dysgodd y delyn i bobl fawr, daeth yn delynor i Dywysog Cymru, ac fel Bardd y Brenin yr adwaenid ef wedi i’r Tywysog ddod yn Frenin.[[ej]] Musical and Poetical Relicks of the Welsh Bards oedd ei lyfr mawr, ac ynddo mae gan Nos Galan bennill i’w ganu. ‘O mor gynnes mynwes meinwen’ yw ei ddechrau. Mor fwyn yw llwyn meillionen, medd wedyn, ac mor felys yw’r cusanau.[[r84,h1]]",
    "Cân serch yw hi, felly, ac nid oes sôn am y Calan ynddi yn unman. Ond ni feddyliodd neb erioed mai’r rhain oedd yr unig eiriau a berthynai i’r alaw. Pennill oedd ef, pennill rhydd, un o gannoedd a oedd gan bobl ar eu cof. Nid yw un set o eiriau wedi’i chyfyngu i un alaw, fel cân Saesneg, eglurodd Jones, ond fe’i cenir yn gyffredin i sawl un.[[r84]] Pan argraffodd y llyfr eto yn 1794 rhoddodd deitl Saesneg uwchben yr alaw, ‘New year’s Night’, a nodyn oddi tani i ddweud bod gwledda a llawenydd ym mhob man yng Nghymru, hyd y dydd hwnnw, ar noswyl y Calan.[[h1]]",
    "-> person-bardd-y-brenin.html | Edward Jones, Bardd y Brenin",
    "## O ble daeth y ffa la la",
    "Pam y byddai bwlch mewn alaw ar ôl pob llinell? Am mai i gwmni y gwnaed hi. Mae Jones yn adrodd sut y gwneid hynny yn siroedd mynyddig Meirionnydd a Chaernarfon. Eisteddai dynion a merched o gylch y delyn a chanu penillion bob yn ail, y naill yn ateb y llall. Cariai rhai ohonynt gannoedd o benillion ar eu cof, neu filoedd, ac os pallai’r cof fe luniai rhywun un newydd. Ni châi neb ganu pennill a ganwyd eisoes. Dawnsient nes blino, ac yna canent, ac âi’r cyfan ymlaen drwy’r nos, plwyf yn erbyn plwyf.[[r84]]",
    "!! dth-harp",
    "Un a ganai’r llinell, a dôi’r lleill i mewn ar y byrdwn. J. Lloyd Williams oedd golygydd cylchgrawn Cymdeithas Alawon Gwerin Cymru, ac enwodd ef Nos Galan yn batrwm o’r dull hwnnw, unawd a chorws bob yn ail, gan ddweud ei fod yn gyffredin yn y gogledd ac yn y de.[[h4]] Câi’r delyn ei thro hefyd. Yn llyfr 1784 mae gan y lleisiau eu ffal lal ar ôl y llinell gyntaf, yr ail a’r olaf, ond ar ôl y drydedd nid oes geiriau. Y telynor sy’n rhedeg drwyddi ar ei ben ei hun. Ddeng mlynedd wedyn rhoddodd Jones rywbeth i’r cantorion yn y fan honno hefyd, ‘dadlea dadlea lal lal la’. Felly’r ffa la la yw’r hyn sydd ar ôl o lond ystafell o bobl yn ateb y canwr.[[h1]]",
    "-> story-penillion-and-cerdd-dant.html | Canu penillion a cherdd dant",
    "## Y noson yr oedd hi ar ei chyfer",
    "Roedd y noson ei hun yn haeddu alaw. I’r Cymry gynt roedd troad y flwyddyn yn ŵyl fwy na’r Nadolig. Telid dyledion cyn i’r hen flwyddyn fynd allan, ac ni fenthycid dim byd o gwbl ar ddydd cyntaf yr un newydd. Gwyliai pobl i weld pwy fyddai’r cyntaf dros y rhiniog, oherwydd yr ymwelydd hwnnw a ddôi â lwc y flwyddyn gyfan, yn dda neu’n ddrwg.[[cite:lr-cal-owen]] Yn ne Sir Benfro dawnsiai rhai’r hen flwyddyn allan, yfai rhai hi allan, a cherddai llawer hi allan. Ym Morgannwg âi’r Fari Lwyd o ddrws i ddrws yn y tywyllwch, y gaseg lwyd â’i rhubanau a’i chynfas wen, a chriw swnllyd o gantorion y tu ôl iddi. Erbyn y bore roedd y plant wrth y drws yn gofyn am eu calennig.[[cite:lr-galan-jcd]]",
    "-> story-calennig.html | Calennig, rhodd y Calan",
    "-> story-mari-lwyd.html | Y Fari Lwyd, y gaseg lwyd wrth y drws",
    "## Copi Jane Austen",
    "Unwaith yr oedd mewn print, cymerodd y Saeson ati. Yn 1794 roedd hi ar lwyfan yn Llundain. Canodd rhyw Mrs Bland hi mewn opera o’r enw The Cherokee, â geiriau newydd am fugail, ac fel ‘Fal Lal La, the Favorite Welch Air’ fe’i gwerthwyd yn ddalen ar ôl dalen. Y flwyddyn wedyn roedd hi’n ei chanu eto, mewn darn arall, ac yn 1798 trowyd hi’n ymdeithgan i Blue Beard.[[h1]] Tua’r un adeg copïodd merch ifanc hi â llaw i’w llyfr cerdd, dan yr enw Nos Galen, gyda deg amrywiad i’r allweddell. Llawysgrifen Jane Austen yw hi. Hi yw’r bedwaredd o ryw ddeg ar hugain o alawon a gopïodd i’r albwm hwnnw, a oedd ar gyfer dechreuwyr ifanc.[[h1]]",
    "Mae enwau mawr wedi hel o’i chwmpas ers hynny. Mae gan Joseph Haydn hawl i’w le. Cyhoeddodd George Thomson o Gaeredin dair cyfrol o alawon Cymreig gyda chyfeiliant gan rai o gyfansoddwyr pennaf Ewrop, ac yn yr ail, tua 1813, mae Nos Galan gyda cherddoriaeth gan Haydn. Rhyw Mrs Grant a ysgrifennodd y geiriau, yn eira ac yn wynt y gogledd i gyd, â chastell wedi’i oleuo ar gyfer y wledd, a chadwodd hi’r ffal la.[[h2]] Mater arall yw enw Mozart. Dywed llyfrau o’r 1930au iddo ddefnyddio’r alaw mewn darn i’r ffidil a’r piano. Gwrandawodd un ymchwilydd ar bob un o’i sonatâu i’r ffidil, ac ar ei amrywiadau hefyd, a heb ei chael yn yr un ohonynt.[[h1]]",
    "## Dydd Gŵyl Dewi, 1862",
    "Ganed John Thomas ym Mhen-y-bont ar Ogwr ar Ddydd Gŵyl Dewi 1826. Enillodd delyn deires yn eisteddfod y Fenni yn ddeuddeg oed, a bu Ada, Iarlles Lovelace, merch yr Arglwydd Byron, yn gymorth i’w anfon i’r Academi Gerdd Frenhinol. Canodd ledled Ewrop. Eisteddfod Aberdâr a roddodd iddo’r enw Pencerdd Gwalia yn 1861, ac yn 1862 rhoddodd ei gyngerdd cyntaf yn Llundain o gerddoriaeth ei wlad ei hun.[[jt]] Yn yr un flwyddyn cyhoeddodd ei Welsh Melodies. Dydd Gŵyl Dewi yw’r dyddiad ar y rhagair. Roedd gan Gymru gymaint o’i cherddoriaeth ei hun, ysgrifennodd, a chyn lleied o’r alawon yn hysbys y tu allan iddi, neu yn hysbys ar ffurf wedi’i llurgunio. Llafur cariad oedd y llyfr, meddai.[[h3]]",
    "Roedd arno eisiau geiriau yn y ddwy iaith, a gofynnodd i ddau ddyn amdanynt. Am y Cymraeg aeth at Talhaiarn, sef John Jones, pensaer, un o’r rhai a arolygai godi’r Plas Grisial. Mewn tafarn o’r enw yr Harp, yn Llanfair Talhaearn, y ganed Talhaiarn.[[ta]] Yn ddyn ifanc roedd wedi dysgu canu penillion gan deiliwr, Sam o Efenechtyd, na allai ddarllen ond a wyddai faint a fynnech o benillion ar ei gof.[[cite:bk-penillion-ccd2]] ‘Goreu pleser ar nos Galan, Tŷ a thân a theulu diddan’, ysgrifennodd. Calon lân a ddaw nesaf, a chwrw melyn, a phennill mwyn a llais y delyn. Ar y diwedd mae’n dymuno blwyddyn newydd dda i’r teulu, a blwyddyn newydd dda i Gymru.[[h3]]",
    "!! dth-talhaiarn",
    "-> person-talhaiarn.html | Talhaiarn, bardd yr Harp",
    "-> person-john-thomas-pencerdd-gwalia.html | John Thomas, Pencerdd Gwalia",
    "## Canghennau celyn",
    "Am y geiriau Saesneg aeth at Thomas Oliphant, Albanwr o Swydd Perth, a aned ar Ddydd Nadolig 1799. Bu’n ysgrifennydd mygedol y Madrigal Society yn Llundain, ac roedd wedi llunio geiriau Saesneg i nifer mawr o fadrigalau Eidalaidd, weithiau’n eu cyfieithu ac weithiau’n ysgrifennu rhywbeth newydd.[[ol,h3]] Rhywbeth newydd a ysgrifennodd y tro hwn. ‘Deck the hall with boughs of holly’, dechreuodd, addurnwch y neuadd â changhennau celyn, a dyna’r llinell enwocaf a gafodd alaw Gymreig erioed. Cadwodd y wledd, a’r delyn hefyd: ‘Strike the harp, and join in chorus’. Roedd yn gân lawenach na’r un a genir yn awr. Llenwi’r cwpan medd a gwagio’r gasgen a wneir yn y drydedd linell, ac yfed a chwerthin gyda’i gilydd hyd y diwedd.[[h3]]",
    "Mae rhagair John Thomas ei hun yn egluro sut y gweithiodd y ddau. Rhoddwyd i bob un hen enw’r alaw, ac o’r enw y gwnaeth ei gerdd ei hun.[[h3]] Saif y ddwy gân ochr yn ochr ar y tudalen fel dau westai yn yr un wledd. Ond yn 1866 rhoddodd John Hullah yr un Saesneg yn ei Song Book, dan y teitl Deck the Hall, ac ychwanegu bod y geiriau wedi’u cyfieithu o waith Talhaiarn. Nid oeddent. Mae pobl wedi dal i ailadrodd hynny byth oddi ar hynny. Eto i gyd, dywedodd Hullah yn blaen mai o ‘Thomas’s Welsh Melodies’ y daeth, ac mai Nos Galan oedd yr alaw.[[h3]]",
    "## Cân ysgol o Pennsylvania",
    "Yn America, at ddefnydd ysgolion, y trwsiwyd y geiriau y mae’r rhan fwyaf yn eu canu. Ym mis Rhagfyr 1877 argraffwyd y gân yn y Pennsylvania School Journal. Un o’i ddau olygydd oedd J. P. McCaskey o Lancaster, a werthai atodiadau cerdd i athrawon. Roedd y gasgen wedi mynd. Yn lle llenwi’r cwpan medd, roedd y plant i ganu ‘Don we now our gay apparel’, gwisgwn yn awr ein dillad llon, ac roedd y fowlen lawn wedi troi’n dân Nadolig. Newidiwyd yr alaw hefyd. Torrwyd tro’r telynor ar ôl y drydedd linell allan yn llwyr, a dechreuai’r ffa la la olaf ar un nodyn a drewid bedair gwaith.[[h3]]",
    "Rhoddodd McCaskey’r fersiwn honno mewn un llyfr canu ar ôl y llall, ac ar brydiau gadewid y geiriau ‘Welsh Air’ oddi arni. Yn 1917 rhoddodd y Tad Finn y barrau coll yn ôl yn ei lyfr carolau ei hun, ac argraffodd ‘Old Welsh Air’ ar ei phen. ‘Yuletide’ sydd ganddo ef yn lle ‘Christmas’, ac yn ei linell gyntaf ‘halls’ sydd yno ac nid ‘hall’, er mai un neuadd sydd yn y teitl o hyd.[[h3,h4]] Dyna’r garol fel yr adwaenir hi heddiw: alaw Gymreig, celyn Albanwr, a dillad newydd o Pennsylvania.",
    "## Yr alaw gartref",
    "Yng Nghymru daliodd y beirdd i roi ei phenillion ei hun iddi. Gresynai Ceiriog fod cynifer o alawon Cymru wedi cael geiriau Saesneg, heb ddim cystal yn Gymraeg, ac aeth ati i unioni hynny. Argraffodd un set o eiriau i Nos Galan yn ei Cant o Ganeuon yn 1863, ac yn 1873 roedd un arall yn Songs of Wales Brinley Richards. ‘Oer yw’r gŵr sy’n methu caru’ yw eu dechrau, a hen fynyddoedd annwyl Cymru sydd ganddo mewn golwg. Mae eira ar Eryri, er bod gwrthban gwlanen arni, ac oerach na hynny yw’r bobl na ofalant gwrdd â’i gilydd ar Nos Galan.[[h3]] Cafodd y mudiad dirwest ei dro hyd yn oed. Yn 1865 argraffwyd hi â phenillion yn canmol sobrwydd, ac nid oedd cwrw melyn yn y rheini.[[h3]]",
    "Roedd ganddi berthnasau hefyd. Ym mis Gorffennaf 1910 cofnododd Mrs Mary Davies gân gan David Jones, saer maen o’r Bermo, a’r gwanwyn wedyn cafodd ganddo ei chanu i’r ffonograff. Adrodd y mae hi am daith i Dywyn gyda chyfaill o’r enw Deio, heibio i Dal-y-llyn, ac ar ôl pob llinell mae la la la. Mae’n perthyn i’r un teulu â Nos Galan. Yn 1920 gosodwyd yr hen alaw i ysgolion Cymru fel darn o ganu penillion, a’r delyn neu’r piano’n canu’r alaw a’r plant yn ffitio nodau eraill wrthi, fel y clywsai Edward Jones y peth yn cael ei wneud.[[h4]]",
    "Felly pan ddaw’r ffa la la heibio fis Rhagfyr nesaf, mae’n werth gwybod beth yw ef. Dyna’r ateb a roddai cwmni o gymdogion i un canwr wrth ymyl y delyn, cyn i’r nesaf gydio yn y pennill. Nododd ffidler yr alaw rhag iddo ei hanghofio. Dyn dall a’i rhoddodd mewn print. Mae hi wedi bod yn yr opera ac yn yr ysgol yn Pennsylvania ers hynny, ac wedi codi tipyn o gelyn ar y ffordd, ond cadwodd ei siâp, a chadwodd y bylchau lle daw pawb i mewn. Yng Nghymru mae ganddi ei henw ei hun o hyd, a’i noson ei hun.[[h1,h3,h4]]",
])

STORY = dict(id="deck-the-halls-nos-galan", era="revival", art="book", mins=11, figs=FIGS,
  people=["parri-ddall", "bardd-y-brenin", "talhaiarn", "john-thomas-pencerdd-gwalia", "ceiriog"], places=[],
  links=[("person-parri-ddall.html", "Parri Ddall, the blind harper", "Parri Ddall, y telynor dall"), ("story-calennig.html", "Calennig, the New Year’s gift", "Calennig, rhodd y Calan"),
         ("story-penillion-and-cerdd-dant.html", "Penillion singing and cerdd dant", "Canu penillion a cherdd dant"), ("story-nos-galan-races.html", "The Nos Galan races", "Rasys Nos Galan")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The tune of Deck the Halls is Nos Galan, a Welsh harper’s tune for New Year’s Eve. A fiddler wrote it down about 1752, the blind harper John Parry printed it, Jane Austen copied it out, and in 1862 it was given its boughs of holly.",
  sumCy="Alaw Deck the Halls yw Nos Galan, alaw telynorion Cymru ar gyfer noson olaf y flwyddyn. Ysgrifennodd ffidler hi tua 1752, argraffodd y telynor dall John Parry hi, copïodd Jane Austen hi, ac yn 1862 y cafodd ei changhennau celyn.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"deck-the-halls-nos-galan": dict(cy_slug="nos-galan-yr-alaw", picture="c:John_Parry,_harpist.jpeg",
    related=["calennig", "penillion-and-cerdd-dant", "the-welsh-harp", "mari-lwyd"], subjects=["books", "language"], dwb=[],
    refs=[
      (_B, "Edward Jones", "Musical and Poetical Relicks of the Welsh Bards", "London, 1784",
       "The first words to the tune, and how penillion were sung. Free to read.", "Geiriau cyntaf yr alaw, a sut y cenid penillion. Am ddim i’w ddarllen.", _R84),
      (_W, "Handy Finch", "Deck the Hall: A Comprehensive History", "Four parts, 2020–22",
       "Every known printing of the tune, with pictures and music.", "Pob argraffiad hysbys o’r alaw, gyda lluniau a cherddoriaeth.", _H1),
      (_W, "Robert David Griffith", "PARRY, JOHN (‘The Blind Harpist’)", "Dictionary of Welsh Biography",
       "The harper who first printed the tune.", "Y telynor a argraffodd yr alaw gyntaf.", _JP),
      (_W, "Tecwyn Ellis", "JONES, EDWARD (‘Bardd y Brenin’)", "Dictionary of Welsh Biography",
       "The harper who first gave it words in print.", "Y telynor a roddodd eiriau iddi mewn print gyntaf.", _EJ),
      (_W, "Dictionary of Welsh Biography", "THOMAS, JOHN (‘Pencerdd Gwalia’)", "National Library of Wales",
       "The harpist whose book of 1862 held the holly.", "Y telynor yr oedd y celyn yn ei lyfr yn 1862.", _JT),
      (_W, "David Gwenallt Jones", "JONES, JOHN (‘Talhaiarn’)", "Dictionary of Welsh Biography",
       "The poet of the Cymraeg words.", "Bardd y geiriau Cymraeg.", _TA),
    ])}
