"""Cadrawd (Thomas Christopher Evans, 1846-1918), the blacksmith of Llangynwyd who saved the folklore of Glamorgan: a long read
(story-cadrawd.html, /en/long-reads/cadrawd, /cy/erthyglau/cadrawd). For 28 December 2026 (born 28 December 1846, DWB).

Read for this page (no Wikipedia): Dictionary of Welsh Biography, English and Cymraeg articles (D. Myrddin Lloyd and Arwyn Lloyd Hughes);
Cadrawd's own History of Llangynwyd Parish (Llanelli, 1887), Internet Archive scan; the Iolo Morganwg and the Romantic Tradition project
(University of Wales Centre for Advanced Welsh and Celtic Studies), its page on Cadrawd; Cadw listings 11243 (Church of St Cynwyd) and
20429 (the Hopcyn Cross).
Not used: the 1914 death year on the Iolo project page (DWB and the Cadw cross give 1918; DWB date 24 July 1918 used); the St Fagans
papers and the Llangynwyd Mari Lwyd skull in the National Museum (catalogue pages blocked to the cloud, so not read); the photographer
Frederic Evans is not tied to Cadrawd's family, as no source read says so. His father's age: DWB says 75, the gravestone he printed says 76;
the page gives the stone's words.
"""
from lrkit import SA2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-cad-")
_DWB = "https://biography.wales/article/s-EVAN-CHR-1846"
_DWBCY = "https://bywgraffiadur.cymru/article/c-EVAN-CHR-1846"
_HIST = "https://archive.org/details/historyllangynw00evangoog"
_IOLO = "https://iolomorganwg.cymru.ac.uk/pobl-tcevans.php?lang=en"
_CADCH = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11243"
_CADX = "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=20429"

FIGS = {
    "cad-church": fig("Llangynwyd, St Cynwyd (geograph 6372699).jpg", "Dave Kelly", SA2,
        "The tower of St Cynwyd’s Church, Llangynwyd. Cadrawd was born beside this churchyard, his father was its parish clerk, and he is buried here",
        "Tŵr Eglwys Cynwyd Sant, Llangynwyd. Ganed Cadrawd wrth y fynwent hon, clerc ei phlwyf oedd ei dad, ac yma y mae’n gorwedd", 750, 1000),
    "cad-mari": fig("Mari Lwyd at Llangynwyd in the early 20th century.jpg", "Frederic Evans", PD,
        "The Mari Lwyd at Llangynwyd, led by Sianco’r Castell, photographed by Frederic Evans between 1904 and 1910, in Cadrawd’s lifetime",
        "Y Fari Lwyd yn Llangynwyd, dan arweiniad Sianco’r Castell, mewn llun gan Frederic Evans rhwng 1904 a 1910, yn oes Cadrawd", 726, 1000),
}

CITES = dict([
    _src("dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "EVANS, THOMAS CHRISTOPHER (Cadrawd; 1846 - 1918), antiquary and folk-lorist",
         "D. Myrddin Lloyd and Arwyn Lloyd Hughes, Dictionary of Welsh Biography (1959)", "D. Myrddin Lloyd ac Arwyn Lloyd Hughes, Y Bywgraffiadur Cymreig (1959)",
         "Born 28 December 1846; the parish clerk’s son; blacksmith; Pittsburgh; Ty Cynwyd and the collection; the 1885 prize; Hen Gwndidau; Iolo; died 24 July 1918.",
         "Ganed 28 Rhagfyr 1846; mab clerc y plwyf; gof; Pittsburgh; Ty Cynwyd a’r casgliad; gwobr 1885; Hen Gwndidau; Iolo; bu farw 24 Gorffennaf 1918.", _DWB),
    _src("dwbcy", "Y Bywgraffiadur Cymreig (Cymraeg)", "Y Bywgraffiadur Cymreig", "EVANS, THOMAS CHRISTOPHER (Cadrawd; 1846-1918), hynafiaethydd, hanesydd lleol, a chasglydd llên gwerin",
         "D. Myrddin Lloyd and Arwyn Lloyd Hughes, the Cymraeg article", "D. Myrddin Lloyd ac Arwyn Lloyd Hughes, yr erthygl Gymraeg",
         "Elizabeth Thomas the schoolmistress and their eight children; the 1894 defence at Newport; the border place-names essay; Cymrodorion Tir Iarll and its badge; hymns of 1904–5; the Neath valley adjudication; the £50 pension.",
         "Elizabeth Thomas yr ysgolfeistres a’u hwyth plentyn; amddiffyniad 1894 yng Nghasnewydd; traethawd enwau’r gororau; Cymrodorion Tir Iarll a’i bathodyn; emynau 1904–5; beirniadaeth Dyffryn Nedd; y pensiwn o £50.",
         _DWBCY, lang="cy"),
    _src("hist", "Cadrawd, History of Llangynwyd Parish", "Cadrawd, History of Llangynwyd Parish", "History of Llangynwyd Parish (with illustrations)",
         "T. C. Evans (Cadrawd), Llanelli, 1887; Internet Archive", "T. C. Evans (Cadrawd), Llanelli, 1887; Internet Archive",
         "The preface; the Old Parish and its hamlets; the population; his father’s gravestone; the smithy and the iron plough; Jack y Gof; the sayings, the weather signs, the Plygain, the Mari Lwyd and the Gaseg Fedi.",
         "Y rhagair; yr Hen Blwyf a’i bentrefannau; y boblogaeth; carreg fedd ei dad; yr efail a’r aradr haearn; Jack y Gof; y dywediadau, arwyddion y tywydd, y Plygain, y Fari Lwyd a’r Gaseg Fedi.", _HIST),
    _src("iolo", "Iolo Morganwg project, Cadrawd", "Prosiect Iolo Morganwg, Cadrawd", "T. C. Evans (Cadrawd)",
         "Iolo Morganwg and the Romantic Tradition in Wales, 1740–1918, University of Wales Centre for Advanced Welsh and Celtic Studies",
         "Iolo Morganwg a’r Traddodiad Rhamantaidd yng Nghymru, 1740–1918, Canolfan Uwchefrydiau Cymreig a Cheltaidd Prifysgol Cymru",
         "The most influential of Iolo’s heirs in south Wales; the Maesteg pageant and the pockets full of papers.",
         "Y mwyaf dylanwadol o etifeddion Iolo yn y de; pasiant Maesteg a’r pocedi llawn papurau.", _IOLO),
    _src("cadwch", "Cadw, Church of St Cynwyd", "Cadw, Eglwys Cynwyd Sant", "Church of St Cynwyd, Llangynwyd (listed building 11243)", "Cadw, full report for listed buildings", "Cadw, adroddiad llawn ar adeiladau rhestredig",
         "Restored 1891–3 by G. E. Halliday for Miss Olive Talbot; the medieval pews, one in the National Museum; the Hopcyn and Ann Thomas stones; Cadrawd’s History among the sources.",
         "Adferwyd 1891–3 gan G. E. Halliday i Miss Olive Talbot; y seddau canoloesol, un yn yr Amgueddfa Genedlaethol; cerrig Hopcyn ac Ann Thomas; History Cadrawd ymysg y ffynonellau.", _CADCH),
    _src("cadwx", "Cadw, the Hopcyn Cross", "Cadw, Croes Hopcyn", "The Hopcyn Cross, Llangynwyd (listed building 20429)", "Cadw, full report for listed buildings", "Cadw, adroddiad llawn ar adeiladau rhestredig",
         "Raised 1927–8 to the design of Christopher Williams; the worthies of Tir Iarll cut on its steps, Cadrawd among them.",
         "Codwyd 1927–8 i gynllun Christopher Williams; enwogion Tir Iarll wedi’u torri ar ei risiau, Cadrawd yn eu plith.", _CADX),
])

TITLE = "Cadrawd: The Blacksmith Who Saved the Folklore of Glamorgan"
TITLE_CY = "Cadrawd: Y Gof a Achubodd Lên Gwerin Morgannwg"

P_EN = _own([
    "On the hill above Maesteg, in the old village of Llangynwyd, there was a blacksmith whose pockets were always crammed with an antiquary’s papers. He collected old words, old songs, the weather signs of the hill farms and the verses sung at the door on New Year’s night, and he wrote them down so that they would not be lost.[[iolo,dwb]]",
    "His name was Thomas Christopher Evans, and the whole of Wales knew him by his bardic name, Cadrawd. He was born on 28 December 1846.[[dwb]] When the people of Maesteg once sat down to plan a pageant at Llangynwyd, there was only one opinion about who should play Iolo Morganwg. It had to be Cadrawd. Iolo’s mantle, one of them wrote, had fallen on the boy born beside the graves of the Maid of Cefn Ydfa, Wil Hopcyn and Samuel Jones of Brynllywarch.[[iolo]]",
    "|| Who | Thomas Christopher Evans, ‘Cadrawd’, blacksmith, antiquary and collector of folklore",
    "|| Born | 28 December 1846, at Llangynwyd, in the Llynfi valley, Glamorgan",
    "|| Book | History of Llangynwyd Parish (1887)",
    "|| Prize | First at the National Eisteddfod, Aberdare, 1885, for the folklore of Glamorgan",
    "|| Died | 24 July 1918, buried at Llangynwyd",
    "## The Parish Clerk’s Son",
    "He was christened Thomas, and nothing more. His father, Thomas Evans, was the parish clerk of Llangynwyd. He was a staunch churchman who knew the prayers, the order and the history of the Church very well. His mother, Jane, was a Methodist, and the house was always open to Methodist preachers. Edward Matthews of Ewenny wrote about that home more than once in Y Cylchgrawn.[[dwb,dwbcy]]",
    "The father served the parish for forty-five years. When he died on 30 December 1877, the old parishioners raised a stone to him ‘in friendly remembrance’, and his son printed its words in his book: Thomas Evan, for 45 years parish clerk of Llangynwyd, aged 76.[[hist]] In the old days the parish clerk had a right to twopence from every hearth in the parish for his services. Cadrawd recorded that Thomas William, about sixty years before he wrote, was the last to collect it.[[hist]]",
    "From 1841 to 1891 the vicar of Llangynwyd was the Reverend Richard Pendril Llewelyn. He and his wife, Mary, cared a great deal for the antiquities and the folk culture of Glamorgan. He also had a good library, and the parish clerk’s boy was allowed to read in it as much as he liked. Mrs Pendril Llewelyn did much to spread the story of the Maid of Cefn Ydfa, and the boy grew up with it.[[dwb,dwbcy]]",
    "!! cad-church",
    "## The Old Parish",
    "The people of the district called the village ‘Llan’, and the whole parish ‘Yr Hen Blwyf’, the Old Parish. Cadrawd explained that it was what was left to the mother church after newer parishes were carved out of its land. One of the sayings he collected was ‘Gwŷr yr Hen Blwyf, tlawd a balch’: the men of the Old Parish, poor and proud.[[hist]]",
    "It was a big parish. It ran about eight miles long and three miles wide, more than fifteen thousand acres, divided into four hamlets that the people called ‘parcels’. It made up most of the old lordship of Tir Iarll, the Earl’s Land.[[hist]]",
    "-> place-llangynwyd-castle.html | Llangynwyd Castle and the lordship of Tir Iarll",
    "In Cadrawd’s lifetime the parish was turned upside down. In 1831 it held 1,726 people. Then came the ironworks and the coal pits of Maesteg, and by the census of 1881 the hamlet of Cwmdu alone held more than 6,200.[[hist]] He set down how the old people met the news. When the ironworks was going up at Maesteg, an old man of Llwyni was told that his neighbour Jack y Gof, John the Blacksmith, was making the boiler. He threw the young man out of the house for a liar: Jack would never make a thing bigger than his own shop. John Yorath was the first blacksmith at the Maesteg ironworks, and he died in 1843.[[hist]]",
    "-> town-maesteg.html | Maesteg and the Llynfi valley",
    "## The Smith",
    "Cadrawd was a blacksmith too. Twice in his youth he went to America and worked at his trade in Pittsburgh, where he stayed with relatives. But his heart was in the Old Parish, and he came home both times. He spent most of his life there.[[dwb,dwbcy]]",
    "The village smithy had its own place in the parish story. He wrote down the day the first iron plough was made there. The poet Thomas William saw two carpenters standing over the new plough, looking very glum, because it would take away a good part of their trade. Thomas William made a verse about them, and Cadrawd kept it.[[hist]]",
    "He married Elizabeth Thomas of Carmarthen, who had come to Llangynwyd as schoolmistress. She held that post for nearly thirty years, and in that time she had eight children of her own. Only one of them was lost, as a baby.[[dwbcy]] They lived at Ty Cynwyd, close to the churchyard.[[dwb]]",
    "## The Book of 1887",
    "In 1887 his History of Llangynwyd Parish came out, printed at Llanelli at the office of the Llanelly and County Guardian.[[hist]] It starts with the name of the parish and its saint, Cynwyd, and goes through the lordship, the church and its registers, the castle, the chapels, the ironworks and the railway. There are chapters on the Chair of Tir Iarll, on Samuel Jones of Brynllywarch, on Cefn Ydfa and on the poets of the parish.[[hist]]",
    "-> place-brynllywarch-academy.html | Samuel Jones and the Brynllywarch academy",
    "In the preface he wrote that he had only one ambition. It was to rescue and keep, for the generations to come, ‘the history, traditions, and the conversation of the native inhabitants of this typical old Welsh Parish’. He hoped it would remind the sons and daughters of the Old Parish, scattered over the four quarters of the globe, of the happy days spent among these hills.[[hist]]",
    "He named the people who had helped him. He thanked the vicar for the parish registers and for help in reading the faded lines. He thanked David Jones of Wallington for copies from the Record Office and the British Museum. But the searching, he wrote, had fallen on him.[[hist]] Cadw still lists his History among the sources for the parish church today.[[cadwch]]",
    "## The Words of the Old Parish",
    "The best of the book is the talk of the people. Cadrawd made a long list of the words and sayings used in the parish, with their meanings. ‘Agor un bwlch i gau’r llall’, to open one gap to fill another, was said of someone who sold one thing to pay for another. ‘Arllwys ei gwd’, to empty his bag, meant to tell a secret. He noted where the parish used a word in its own way. Dr Pughe’s dictionary gave ‘anach’ as a hindrance, but in Llangynwyd ‘mae anach glaw ganddi’ meant that rain was on the way, and ‘mae’n anach peidio talu’ meant that a man might not pay.[[hist]]",
    "He wrote down the weather signs of the hill farms too. A cat washing her ears meant rain, and if she did it with her back to the fire, snow. Swallows flying high meant fair weather, and flying low, rain. Gulls coming inland in great numbers meant a storm. Pigs carrying straw in their mouths, with their heads to the wind, meant a gale.[[hist]] He kept the old rhymes that went with them, among them one about Mynydd Caerau: when the hill wears its cap in the morning, there will be tears on its cheek before noon.[[hist]]",
    "## The Mari Lwyd at the Door",
    "He gave a full account of the old feasts of the parish. On old Christmas Day, twelve days after the new one, the church was lit up between four and five in the morning for the Plygain, with prayers and carols. When the church gave it up, the chapels took it on. As late as 1865 a Plygain was held in each of the chapels of the village, with seventy candles given and decorated by the women of the congregation.[[hist]]",
    "At the New Year came the Mari Lwyd. Cadrawd described it as it was done in Llangynwyd. A horse’s head was decked with ribbons and draped in white, and a man hidden under the sheet carried it and made it bow at the doors. With it went Punch and Judy in costume, and a party of men picked for their quick rhymes, their wit and their thirst.[[hist]]",
    "-> story-mari-lwyd.html | The Mari Lwyd",
    "!! cad-mari",
    "At every house the door was found shut and barred. The party sang at it, asking leave to sing, telling of the hard road there and begging for cake and for the barrel to be tapped. Those inside sang back that they had nothing. Then came a battle of wits in verse, riddles and answers, until one side was beaten. If the singers outside won, they were let in, and the wassail bowl came out.[[hist]] One of the old wassail bowls of the parish was kept at the vicarage in his day. It held about a gallon and a half and had eighteen handles, and each man took hold of a handle to drink in turn.[[hist]]",
    "He printed the verses as they were sung in the parish. The party opened with ‘Wel, dyma ni’n dŵad, gyfeillion diniwad, i ofyn cawn genad i ganu’: well, here we come, harmless friends, to ask if we may sing. They left with a blessing on the house and all its people.[[hist]] The Mari Lwyd still goes out at Llangynwyd every New Year’s Day, and the break in the custom there was shorter than anywhere else.[[cite:lr-mari-llan]] The old photograph of the Llangynwyd Mari beside a thatched cottage was taken between 1904 and 1910, in Cadrawd’s own lifetime.",
    "He kept the harvest game of the Gaseg Fedi, the harvest mare, as well. The last handful of corn in the field was left standing and plaited. The reapers stood back and threw their sickles at it in turn. Whoever won it had to carry it to the farmhouse table while the girls of the farm waited with pails of water to soak him. Few people alive in 1887 could remember it being played.[[hist]]",
    "The New Year belonged to the children too. Early on New Year’s morning they went round the neighbours wishing them a happy New Year and asking for a gift, with the same words at every house: ‘Blwyddyn newydd dda i chwi, a chalennig i finnau’, a good New Year to you, and a New Year’s gift for me. They carried an apple or an orange dressed up for the day, and came home with a good number of pennies. The church bells rang through Christmas and the New Year, and always rang the old year out and the new one in.[[hist]]",
    "-> story-calennig.html | Calennig, the New Year’s gift",
    "## Aberdare, 1885",
    "Two years before the book, Cadrawd won first prize at the National Eisteddfod at Aberdare in 1885 with a great collection of the folklore of Glamorgan. It was printed in the volume of the Eisteddfod’s competitions. Among much else it holds the fullest collection of the triban, the old four-line verse of Glamorgan, ever printed.[[dwb,dwbcy]]",
    "He won again and again after that. His last prize was for an essay on the Welsh place-names of the border counties. He also won the gold medal of the National Eisteddfod.[[dwbcy,dwb]]",
    "## The Scholar of the Hills",
    "The smith of Llangynwyd wrote for papers and magazines all his life: Cyfaill yr Aelwyd, O. M. Edwards’s Cymru, and the English papers of Cardiff.[[dwb,dwbcy]] In 1910 he and L. J. Hopkin-James brought out Hen Gwndidau, Carolau a Chywyddau, a collection of the old religious poetry of Glamorgan. In 1913 his edition of the work of Iolo Morganwg came out in O. M. Edwards’s series Cyfres y Fil.[[dwb,dwbcy]]",
    "-> person-iolo-morganwg.html | Iolo Morganwg",
    "He wrote to many of the leading scholars of his day, Sir John Rhŷs among them, and his letters are now in Cardiff. He stayed for a time with Sir Joseph Bradney while Bradney was working on his great History of Monmouthshire.[[dwb]] He belonged to the Gorsedd, the Cymmrodorion and the Cambrian Archaeological Association. When the Cymrodorion of Tir Iarll were founded early in the twentieth century, Cadrawd was their first secretary, and he designed their badge. In the revival of 1904–5 he wrote hymns.[[dwbcy]]",
    "In 1894 he stood before the Cymmrodorion of Newport and spoke up for the story of the Maid of Cefn Ydfa, the story he had heard all his life in the parish where she lived.[[dwbcy,dwb]] The Iolo Morganwg project calls him perhaps the most influential of Iolo’s heirs in south Wales.[[iolo]]",
    "## The House Full of Old Things",
    "He filled Ty Cynwyd with the past. There was old furniture, old farm tools, and the gear of the country craftsmen. Much of it went to the National Museum of Wales.[[dwb,dwbcy]] Many of his books are in the Cardiff library and others in the library of the college at Swansea. His manuscripts are shared between the National Library of Wales, the Cardiff library and the Museum of Welsh Life at St Fagans.[[dwb]]",
    "His church changed in those years as well. Between 1891 and 1893 St Cynwyd’s was restored by G. E. Halliday of Cardiff, at a cost of £3,000 paid by Miss Olive Talbot of Margam Castle. Four of the old oak pews still stand at the back of the church, and a fifth is in the National Museum.[[cadwch]]",
    "## The Last Work",
    "He worked to the end. In the summer of 1918, two days before he was taken ill, he sent in his adjudication on an essay on the history of the Neath valley. The winner was D. Rhys Phillips, and that essay grew into his book on the valley.[[dwbcy]]",
    "Cadrawd died on 24 July 1918. He was buried in the churchyard at Llangynwyd, beside the grave of Samuel Jones of Brynllywarch.[[dwb,dwbcy]] A year after his death the government honoured his work with a Civil List pension of £50 a year for his widow. She lived to receive it for ten years.[[dwbcy]]",
    "## His Name on the Cross",
    "In 1927 and 1928 a tall granite cross was raised at the road junction just south-west of the churchyard. It was designed by Christopher Williams and it remembers Wil Hopcyn and Ann Thomas, the Maid of Cefn Ydfa. On its steps are cut the names of the worthies of Tir Iarll: Twm Ifan Prys, Antoni Powel, Samuel Jones, Lewys Hopcyn, Siôn Bradford, Dafydd Niclas, Richard Pryce and others. The last name on the south side is CADRAWD.[[cadwx]]",
    "So the blacksmith stands with the poets and the scholars of his parish, cut in stone at the centre of the village where he was born. Less than ten years after his death, his own people had put him among the names he had spent his life saving.",
    "The words he wrote down in the Old Parish can still be read in his book: the cat at the fire, the cap on Mynydd Caerau, the shut door on New Year’s night and the song outside it. Every New Year’s Day the Mari Lwyd still comes to the doors of Llangynwyd, and the old verses of the parish that it sings are printed in his book.",
])

P_CY = _own([
    "Ar y bryn uwchlaw Maesteg, yn hen bentref Llangynwyd, roedd gof a’i bocedi bob amser yn llawnion o ddalennau’r hynafiaethydd. Casglai hen eiriau, hen ganeuon, arwyddion tywydd ffermydd y bryniau a’r penillion a genid wrth y drws ar nos Galan, a’u hysgrifennu i lawr fel na fyddent yn mynd ar goll.[[iolo,dwb]]",
    "Thomas Christopher Evans oedd ei enw, ac adwaenai Cymru gyfan ef wrth ei enw barddol, Cadrawd. Fe’i ganed ar 28 Rhagfyr 1846.[[dwb]] Pan eisteddodd pobl Maesteg unwaith i drefnu pasiant yn Llangynwyd, nid oedd ond un farn am bwy a ddylai chwarae Iolo Morganwg. Rhaid oedd cael Cadrawd, a neb arall. Roedd mantell Iolo, meddai un ohonynt, wedi disgyn ar ysgwyddau’r bachgen a aned yn ymyl beddau’r Ferch o Gefn Ydfa, Wil Hopcyn a Samuel Jones, Brynllywarch.[[iolo]]",
    "|| Pwy | Thomas Christopher Evans, ‘Cadrawd’, gof, hynafiaethydd a chasglwr llên gwerin",
    "|| Ganed | 28 Rhagfyr 1846, yn Llangynwyd, yng Nghwm Llynfi, Morgannwg",
    "|| Llyfr | History of Llangynwyd Parish (1887)",
    "|| Gwobr | Y gyntaf yn yr Eisteddfod Genedlaethol, Aberdâr, 1885, am lên gwerin Morgannwg",
    "|| Bu farw | 24 Gorffennaf 1918, a’i gladdu yn Llangynwyd",
    "## Mab Clerc y Plwyf",
    "Thomas yn unig oedd ei enw bedydd. Thomas Evans, clerc plwyf Llangynwyd, oedd ei dad. Eglwyswr selog ydoedd, a wyddai weddïau, trefn a hanes yr Eglwys yn dda iawn. Methodist oedd ei fam, Jane, ac roedd y tŷ bob amser yn agored i bregethwyr Methodistaidd. Ysgrifennodd Edward Matthews, Ewenni, am yr aelwyd honno fwy nag unwaith yn Y Cylchgrawn.[[dwb,dwbcy]]",
    "Gwasanaethodd y tad y plwyf am bum mlynedd a deugain. Pan fu farw ar 30 Rhagfyr 1877, cododd hen blwyfolion garreg iddo ‘in friendly remembrance’, ac argraffodd ei fab ei geiriau yn ei lyfr: Thomas Evan, clerc plwyf Llangynwyd am 45 mlynedd, yn 76 oed.[[hist]] Yn yr hen ddyddiau roedd gan glerc y plwyf hawl i ddwy geiniog o bob aelwyd yn y plwyf am ei wasanaeth. Cofnododd Cadrawd mai Thomas William, tua thrigain mlynedd cyn iddo ysgrifennu, oedd yr olaf i’w chasglu.[[hist]]",
    "O 1841 hyd 1891 ficer Llangynwyd oedd y Parchedig Richard Pendril Llewelyn. Roedd ganddo ef a’i wraig, Mary, ddiddordeb mawr yn hynafiaethau a diwylliant gwerin Morgannwg. Roedd ganddo hefyd lyfrgell dda, a chafodd bachgen clerc y plwyf bori ynddi gymaint ag a fynnai. Bu gan Mrs Pendril Llewelyn ran bwysig mewn taenu stori’r Ferch o Gefn Ydfa, a thyfodd y bachgen i fyny yn sŵn y stori honno.[[dwb,dwbcy]]",
    "!! cad-church",
    "## Yr Hen Blwyf",
    "‘Llan’ oedd enw pobl yr ardal ar y pentref, a’r ‘Hen Blwyf’ ar y plwyf cyfan. Eglurodd Cadrawd mai dyma’r hyn a adawyd i’r fam eglwys ar ôl torri plwyfi newydd o’i thir. Un o’r dywediadau a gasglodd oedd ‘Gwŷr yr Hen Blwyf, tlawd a balch’: hynny yw, roedd dynion yr Hen Blwyf yn dlawd ond yn falch.[[hist]]",
    "Plwyf mawr ydoedd. Roedd tua wyth milltir o hyd a thair milltir o led, mwy na phymtheng mil o erwau, wedi’i rannu’n bedair pentrefan a alwai’r bobl yn ‘barseli’. Ef oedd y rhan fwyaf o hen arglwyddiaeth Tir Iarll, sef tir yr Iarll.[[hist]]",
    "-> place-llangynwyd-castle.html | Castell Llangynwyd ac arglwyddiaeth Tir Iarll",
    "Yn oes Cadrawd trowyd y plwyf â’i ben i waered. Yn 1831 roedd 1,726 o bobl ynddo. Yna daeth gwaith haearn a phyllau glo Maesteg, ac erbyn cyfrifiad 1881 roedd mwy na 6,200 ym mhentrefan Cwm-du yn unig.[[hist]] Cofnododd sut y derbyniodd yr hen bobl y newydd. Pan oedd y gwaith haearn yn codi ym Maesteg, dywedwyd wrth hen ŵr o’r Llwyni fod ei gymydog Jack y Gof yn gwneud y boeler. Taflodd yr hen ŵr y llanc allan o’r tŷ am ddweud celwydd: ni wnâi Jack byth beth mwy na’i efail ei hun. John Yorath oedd y gof cyntaf yng ngwaith haearn Maesteg, a bu farw yn 1843.[[hist]]",
    "-> town-maesteg.html | Maesteg a Chwm Llynfi",
    "## Y Gof",
    "Gof oedd Cadrawd hefyd. Ddwywaith yn ei ieuenctid aeth i America a dilyn ei grefft yn Pittsburgh, lle’r arhosai gyda pherthnasau. Ond yn yr Hen Blwyf yr oedd ei fryd, a daeth adref i Langynwyd y ddau dro. Yno y treuliodd y rhan helaethaf o’i oes.[[dwb,dwbcy]]",
    "Roedd gan efail y pentref ei lle ei hun yn hanes y plwyf. Cofnododd y diwrnod y gwnaed yr aradr haearn gyntaf yno. Gwelodd y bardd Thomas William ddau saer coed yn sefyll uwchben yr aradr newydd, yn edrych yn ddigalon iawn, am y byddai’n mynd â rhan dda o’u crefft. Gwnaeth Thomas William bennill amdanynt, a chadwodd Cadrawd ef.[[hist]]",
    "Priododd Elizabeth Thomas o Gaerfyrddin, a ddaethai i Langynwyd yn ysgolfeistres. Daliodd y swydd honno am agos i ddeng mlynedd ar hugain, ac yn yr amser hwnnw cafodd wyth o blant ei hun. Dim ond un ohonynt a gollwyd, yn ei fabandod.[[dwbcy]] Yn Nhy Cynwyd, yn ymyl y fynwent, yr oedden nhw’n byw.[[dwb]]",
    "## Llyfr 1887",
    "Yn 1887 daeth ei History of Llangynwyd Parish allan, wedi’i argraffu yn Llanelli yn swyddfa’r Llanelly and County Guardian.[[hist]] Mae’n dechrau gydag enw’r plwyf a’i sant, Cynwyd, ac yn mynd drwy’r arglwyddiaeth, yr eglwys a’i chofrestrau, y castell, y capeli, y gwaith haearn a’r rheilffordd. Mae penodau ar Gadair Tir Iarll, ar Samuel Jones, Brynllywarch, ar Gefn Ydfa ac ar feirdd y plwyf.[[hist]]",
    "-> place-brynllywarch-academy.html | Samuel Jones ac athrofa Brynllywarch",
    "Yn y rhagair ysgrifennodd nad oedd ganddo ond un uchelgais. Achub a chadw, i’r cenedlaethau a ddeuai, ‘the history, traditions, and the conversation of the native inhabitants of this typical old Welsh Parish’ oedd hynny. Gobeithiai y byddai’n atgoffa meibion a merched yr Hen Blwyf, ar wasgar dros bedwar ban byd, o’r dyddiau dedwydd a dreuliwyd ymysg y bryniau hyn.[[hist]]",
    "Enwodd y rhai a fu’n ei helpu. Diolchodd i’r ficer am gofrestrau’r plwyf ac am help i ddarllen y llinellau pŵl. Diolchodd i David Jones o Wallington am gopïau o’r Swyddfa Gofnodion a’r Amgueddfa Brydeinig. Ond arno ef, meddai, y disgynnodd y chwilio.[[hist]] Mae Cadw yn dal i restru ei History ymysg y ffynonellau ar gyfer eglwys y plwyf heddiw.[[cadwch]]",
    "## Geiriau’r Hen Blwyf",
    "Y gorau yn y llyfr yw siarad y bobl. Gwnaeth Cadrawd restr hir o’r geiriau a’r dywediadau a ddefnyddid yn y plwyf, gyda’u hystyron. Dywedid ‘Agor un bwlch i gau’r llall’, sef agor un bwlch er mwyn cau un arall, am rywun a werthai un peth i dalu am beth arall. Ystyr ‘Arllwys ei gwd’, sef gwagio’i gwd, oedd dweud cyfrinach. Nododd lle defnyddiai’r plwyf air yn ei ffordd ei hun. Rhoddai geiriadur Dr Pughe ‘anach’ am rwystr, ond yn Llangynwyd ystyr ‘mae anach glaw ganddi’ oedd bod glaw ar y ffordd, ac ystyr ‘mae’n anach peidio talu’ oedd na fyddai dyn efallai yn talu.[[hist]]",
    "Cofnododd arwyddion tywydd ffermydd y bryniau hefyd. Os gwelid cath yn golchi ei chlustiau, golygai hynny law, ac os gwnâi hynny â’i chefn at y tân, eira. Golygai’r gwenoliaid yn hedfan yn uchel dywydd teg, ac yn isel, glaw. Golygai’r gwylanod yn dod i mewn i’r tir yn eu niferoedd mawr storm. Golygai moch yn cario gwellt yn eu cegau, â’u pennau i’r gwynt, dymestl.[[hist]] Cadwodd yr hen rigymau a âi gyda hwy, yn eu plith un am Fynydd Caerau: pan wisga’r mynydd ei gap yn y bore, bydd dagrau ar ei rudd cyn hanner dydd.[[hist]]",
    "## Y Fari Lwyd wrth y Drws",
    "Rhoddodd hanes llawn hen wyliau’r plwyf. Ar yr hen Ddydd Nadolig, ddeuddeng niwrnod ar ôl y newydd, goleuid yr eglwys rhwng pedwar a phump y bore ar gyfer y Plygain, gyda gweddïau a charolau. Pan roddodd yr eglwys y gorau iddo, cymerodd y capeli ef drosodd. Mor ddiweddar ag 1865 cynhaliwyd Plygain ym mhob un o gapeli’r pentref, gyda saith deg o ganhwyllau wedi’u rhoi a’u haddurno gan wragedd y gynulleidfa.[[hist]]",
    "Ar y Calan deuai’r Fari Lwyd. Disgrifiodd Cadrawd hi fel y’i gwneid yn Llangynwyd ei hun. Addurnid pen ceffyl â rhubanau a’i orchuddio â gwyn, a chariai dyn a guddiai dan y gynfas ef, gan wneud iddo foesymgrymu wrth y drysau. Gydag ef âi Pwnsh a Jiwdi mewn gwisgoedd, a pharti o ddynion a ddewisid am eu rhigymau parod, eu ffraethineb a’u syched.[[hist]]",
    "-> story-mari-lwyd.html | Y Fari Lwyd",
    "!! cad-mari",
    "Wrth bob tŷ ceid y drws ynghau a’i folltio. Canai’r parti wrtho, gan ofyn caniatâd i ganu, adrodd am y daith galed yno ac erfyn am deisen ac am dapio’r faril. Canai’r rhai oddi mewn yn ôl nad oedd ganddynt ddim. Yna deuai brwydr ffraethineb ar gân, posau ac atebion, nes curo un ochr. Os y cantorion y tu allan a enillai, fe’u gollyngid i mewn, a deuai’r fowlen wasael allan.[[hist]] Cedwid un o hen fowlenni gwasael y plwyf yn y ficerdy yn ei ddydd. Daliai tua galwyn a hanner ac roedd iddi ddeunaw dolen, a chydiai pob dyn mewn dolen i yfed yn ei dro.[[hist]]",
    "Argraffodd y penillion fel y’u cenid yn y plwyf. Agorai’r parti â ‘Wel, dyma ni’n dŵad, gyfeillion diniwad, i ofyn cawn genad i ganu’: dyma ni’n dod, gyfeillion diniwed, i ofyn a gawn ni ganiatâd i ganu. Gadawent gyda bendith ar y tŷ a’i holl bobl.[[hist]] Mae’r Fari Lwyd yn dal i fynd allan yn Llangynwyd bob Dydd Calan, ac roedd y bwlch yn yr arfer yno’n fyrrach nag yn unman arall.[[cite:lr-mari-llan]] Tynnwyd yr hen lun o Fari Llangynwyd wrth fwthyn to gwellt rhwng 1904 a 1910, yn oes Cadrawd ei hun.",
    "Cadwodd hefyd gêm gynhaeaf y Gaseg Fedi. Gadewid y dyrnaid olaf o ŷd yn y cae ar ei draed a’i blethu. Safai’r medelwyr yn ôl a thaflu eu crymanau ato yn eu tro. Rhaid i’r sawl a’i henillai ei gario at fwrdd y ffermdy tra disgwyliai merched y fferm â phwcedi o ddŵr i’w wlychu. Ychydig o bobl yn fyw yn 1887 a gofiai ei chwarae.[[hist]]",
    "Roedd y Calan yn perthyn i’r plant hefyd. Yn gynnar fore Dydd Calan aent o gwmpas y cymdogion i ddymuno blwyddyn newydd dda iddynt a gofyn am rodd, gyda’r un geiriau wrth bob tŷ: ‘Blwyddyn newydd dda i chwi, a chalennig i finnau’: blwyddyn newydd dda i chi, a rhodd y Calan i minnau. Cariynt afal neu oren wedi’i addurno ar gyfer y dydd, a deuent adref â chryn nifer o geiniogau. Canai clychau’r eglwys drwy’r Nadolig a’r Calan, a chanent yr hen flwyddyn allan a’r newydd i mewn bob amser.[[hist]]",
    "-> story-calennig.html | Calennig, rhodd y Calan",
    "## Aberdâr, 1885",
    "Ddwy flynedd cyn y llyfr, enillodd Cadrawd y wobr gyntaf yn Eisteddfod Genedlaethol Aberdâr yn 1885 gyda chasgliad helaeth o lên gwerin Morgannwg. Fe’i hargraffwyd yng nghyfrol cyfansoddiadau’r eisteddfod. Ymysg llawer peth arall mae ynddo’r casgliad llawnaf o dribannau Morgannwg, yr hen bennill pedair llinell, a argraffwyd erioed.[[dwb,dwbcy]]",
    "Enillodd dro ar ôl tro wedi hynny. Ei wobr olaf oedd am draethawd ar enwau lleoedd Cymraeg siroedd y gororau. Enillodd hefyd fedal aur yr Eisteddfod Genedlaethol.[[dwbcy,dwb]]",
    "## Ysgolhaig y Bryniau",
    "Ysgrifennodd gof Llangynwyd i bapurau a chylchgronau ar hyd ei oes: Cyfaill yr Aelwyd, Cymru O. M. Edwards, a phapurau Saesneg Caerdydd.[[dwb,dwbcy]] Yn 1910 cyhoeddodd ef a L. J. Hopkin-James Hen Gwndidau, Carolau a Chywyddau, casgliad o hen farddoniaeth grefyddol Morgannwg. Yn 1913 daeth ei olygiad o waith Iolo Morganwg allan yng Nghyfres y Fil O. M. Edwards.[[dwb,dwbcy]]",
    "-> person-iolo-morganwg.html | Iolo Morganwg",
    "Gohebai â llawer o ysgolheigion blaenaf ei ddydd, Syr John Rhŷs yn eu plith, ac mae ei lythyrau yng Nghaerdydd heddiw. Arhosodd am gyfnod gyda Syr Joseph Bradney tra oedd Bradney yn llafurio ar ei History of Monmouthshire fawr.[[dwb]] Roedd yn aelod o’r Orsedd, y Cymmrodorion a Chymdeithas Hynafiaethau Cymru. Pan sefydlwyd Cymrodorion Tir Iarll yn gynnar yn yr ugeinfed ganrif, Cadrawd oedd eu hysgrifennydd cyntaf, ac ef a luniodd eu bathodyn. Adeg diwygiad 1904–5 cyfansoddodd emynau.[[dwbcy]]",
    "Yn 1894 safodd o flaen Cymmrodorion Casnewydd a siarad dros stori’r Ferch o Gefn Ydfa, y stori a glywsai ar hyd ei oes yn y plwyf lle bu hi’n byw.[[dwbcy,dwb]] Geilw prosiect Iolo Morganwg ef y mwyaf dylanwadol, efallai, o etifeddion Iolo yn y de.[[iolo]]",
    "## Y Tŷ Llawn Hen Bethau",
    "Llanwodd Dy Cynwyd â’r gorffennol. Roedd yno hen ddodrefn, hen offer fferm, ac offer a gêr crefftwyr cefn gwlad. Aeth llawer o’r casgliad hwnnw wedyn i Amgueddfa Genedlaethol Cymru.[[dwb,dwbcy]] Mae llawer o’i lyfrau yn llyfrgell Caerdydd ac eraill yn llyfrgell y coleg yn Abertawe. Rhennir ei lawysgrifau rhwng Llyfrgell Genedlaethol Cymru, llyfrgell Caerdydd ac Amgueddfa Werin Cymru yn Sain Ffagan.[[dwb]]",
    "Newidiodd ei eglwys yn y blynyddoedd hynny hefyd. Rhwng 1891 a 1893 adferwyd eglwys Cynwyd Sant gan G. E. Halliday o Gaerdydd, ar gost o £3,000 a dalwyd gan Miss Olive Talbot o Gastell Margam. Mae pedair o’r hen seddau derw yn dal yng nghefn yr eglwys, ac mae’r bumed yn yr Amgueddfa Genedlaethol.[[cadwch]]",
    "## Y Gwaith Olaf",
    "Bu wrthi’n gweithio hyd y diwedd un. Yn haf 1918, ddeuddydd cyn ei daro’n wael, anfonodd ei feirniadaeth ar draethawd ar hanes Dyffryn Nedd. D. Rhys Phillips a enillodd, a thyfodd y traethawd buddugol hwnnw yn ddiweddarach yn llyfr ganddo ar hanes y dyffryn.[[dwbcy]]",
    "Bu farw Cadrawd ar 24 Gorffennaf 1918. Fe’i claddwyd ym mynwent Llangynwyd, yn ymyl bedd Samuel Jones, Brynllywarch.[[dwb,dwbcy]] Flwyddyn wedi ei farw rhoes y Llywodraeth deyrnged i’w waith trwy roi pensiwn gwladol o £50 y flwyddyn i’w weddw. Bu hi fyw i’w dderbyn am ddeng mlynedd.[[dwbcy]]",
    "## Ei Enw ar y Groes",
    "Yn 1927 a 1928 codwyd croes wenithfaen dal wrth y groesffordd ychydig i’r de-orllewin o’r fynwent. Christopher Williams a’i cynlluniodd, ac mae’n cofio Wil Hopcyn ac Ann Thomas, y Ferch o Gefn Ydfa. Ar ei grisiau torrwyd enwau enwogion Tir Iarll: Twm Ifan Prys, Antoni Powel, Samuel Jones, Lewys Hopcyn, Siôn Bradford, Dafydd Niclas, Richard Pryce ac eraill. Yr enw olaf ar yr ochr ddeheuol yw CADRAWD.[[cadwx]]",
    "Felly saif y gof gyda beirdd ac ysgolheigion ei blwyf, wedi’i dorri mewn carreg yng nghanol y pentref lle’i ganed. Lai na deng mlynedd wedi ei farw, roedd ei bobl ei hun wedi’i osod ymysg yr enwau y treuliodd ei oes yn eu hachub.",
    "Gellir darllen y geiriau a gofnododd yn yr Hen Blwyf yn ei lyfr o hyd: y gath wrth y tân, y cap ar Fynydd Caerau, y drws ynghau ar nos Galan a’r gân y tu allan iddo. Bob Dydd Calan mae’r Fari Lwyd yn dal i ddod at ddrysau Llangynwyd, ac mae hen benillion y plwyf a gân hi wedi’u hargraffu yn ei lyfr.",
])

STORY = dict(id="cadrawd", era="industrial", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-maesteg.html", "Maesteg", "Maesteg"), ("place-llangynwyd-castle.html", "Llangynwyd Castle", "Castell Llangynwyd"),
         ("story-mari-lwyd.html", "The Mari Lwyd", "Y Fari Lwyd")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Cadrawd, Thomas Christopher Evans, was a blacksmith at Llangynwyd, above Maesteg, born on 28 December 1846. He wrote down the old words, weather signs, Mari Lwyd songs and tribannau of Glamorgan, won at the National Eisteddfod in 1885 and wrote the history of the Old Parish.",
  sumCy="Gof yn Llangynwyd, uwchlaw Maesteg, oedd Cadrawd, Thomas Christopher Evans, a aned ar 28 Rhagfyr 1846. Cofnododd hen eiriau, arwyddion tywydd, caneuon y Fari Lwyd a thribannau Morgannwg, enillodd yn yr Eisteddfod Genedlaethol yn 1885 ac ysgrifennodd hanes yr Hen Blwyf.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"cadrawd": dict(cy_slug="cadrawd", picture="c:Llangynwyd, St Cynwyd (geograph 6372699).jpg",
    related=["mari-lwyd", "ww-price-aberdare"], subjects=["books", "language"], dwb=["s-EVAN-CHR-1846"],
    refs=[
      (_O, "D. Myrddin Lloyd and Arwyn Lloyd Hughes", "EVANS, THOMAS CHRISTOPHER (Cadrawd; 1846 - 1918), antiquary and folk-lorist", "Dictionary of Welsh Biography, 1959",
       "His life, his trade, his books and his collection.", "Ei fywyd, ei grefft, ei lyfrau a’i gasgliad.", _DWB),
      (_O, "D. Myrddin Lloyd and Arwyn Lloyd Hughes", "EVANS, THOMAS CHRISTOPHER (Cadrawd; 1846-1918)", "Y Bywgraffiadur Cymreig, the Cymraeg article",
       "His family, the 1894 lecture, Tir Iarll and his last work.", "Ei deulu, darlith 1894, Tir Iarll a’i waith olaf.", _DWBCY),
      (_B, "T. C. Evans (Cadrawd)", "History of Llangynwyd Parish", "Llanelli, 1887",
       "His own book: the parish, its words, its weather signs and its customs.", "Ei lyfr ei hun: y plwyf, ei eiriau, arwyddion ei dywydd a’i arferion.", _HIST),
      (_O, "Iolo Morganwg and the Romantic Tradition in Wales", "T. C. Evans (Cadrawd)", "University of Wales Centre for Advanced Welsh and Celtic Studies",
       "Cadrawd as heir to Iolo.", "Cadrawd yn etifedd i Iolo.", _IOLO),
      (_O, "Cadw", "Church of St Cynwyd, Llangynwyd", "Listed building 11243",
       "The church, its restoration and its pews.", "Yr eglwys, ei hadfer a’i seddau.", _CADCH),
      (_O, "Cadw", "The Hopcyn Cross, Llangynwyd", "Listed building 20429",
       "The cross of 1927–8 and the names on its steps.", "Croes 1927–8 a’r enwau ar ei grisiau.", _CADX),
    ])}
