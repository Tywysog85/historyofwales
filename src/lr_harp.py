"""The Welsh Harp: A Thousand Years of the National Instrument, a ten-minute long read
(story-the-welsh-harp.html, /en/long-reads/the-welsh-harp, /cy/erthyglau/y-delyn).
One of the new long reads for the symbols whose cards had no page (src/kings_before_rome.py reads lr_*.py), 3 December 2026.

Read for this page: the Laws of Hywel Dda in A. W. Wade-Evans, Welsh Medieval Law (1909) (the bard of the household,
the chief of song, the value of the harps), quoted; Gerald of Wales, Description of Wales I.10 and I.12, in Sir
Richard Colt Hoare's English (Everyman, 1908), quoted; Henry VII's privy purse in Excerpta Historica (1831) (a Welsh
harper rewarded); the Dictionary of Welsh Biography on Wiliam Penllyn (and Robert ap Huw's copy of his music-book),
John Parry (Parry Ddall), Edward Jones (Bardd y Brenin), Augusta Hall, Lady Llanover, Thomas Gruffydd, the Wood
family, John Roberts (Telynor Cymru) and Nansi Richards; the V&A on the triple harp attributed to John Richards of
Llanrwst, given by Lady Llanover; royal.uk on the Official Harpist to the Prince of Wales.
House rules (EDITORIAL.md): proud; voice "I"; Hywel Dda a king; the Wood family told with respect; nothing unkind.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_LAW = "https://archive.org/details/welshmedievallaw00howeuoft"
_GER = "https://archive.org/details/itinerarythrough00giraiala"
_H7 = "https://archive.org/details/excerptahistori00bentgoog"
_PEN = "https://biography.wales/article/s-WILI-PEN-1550"
_PARRY = "https://biography.wales/article/s-PARR-JOH-1710"
_EJ = "https://biography.wales/article/s-JONE-EDW-1752"
_LLAN = "https://biography.wales/article/s10-HALL-AUG-1802"
_GRUF = "https://biography.wales/article/s-GRUF-THO-1815"
_VAM = "https://collections.vam.ac.uk/item/O58942/triple-harp-richards-john/"
_WOOD = "https://biography.wales/article/s-WOOD-SIP-1500"
_JR = "https://biography.wales/article/s-ROBE-JOH-1816"
_NANSI = "https://biography.wales/article/s10-RICH-NAN-1888"
_ROY = "https://www.royal.uk/news-and-activity/2019-07-02/alis-huws-becomes-the-new-official-harpist-to-hrh-the-prince-of-wales"
_REL = "https://archive.org/details/musicalpoeticalr00jone"

_K = "lr-harp-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(_K + k for k in keys) + "]]"


CITES = dict([
    _src("law", "Laws of Hywel Dda, Welsh Medieval Law", "Cyfraith Hywel Dda, Welsh Medieval Law",
         "Welsh Medieval Law: being a text of the Laws of Howel the Good (Harleian MS 4353)", "ed. and trans. A. W. Wade-Evans, Oxford, 1909",
         "gol. a chyf. A. W. Wade-Evans, Rhydychen, 1909",
         "The bard of the household has a harp from the king and a gold ring from the queen when he takes office, and must never part with the harp; he sings ‘the Monarchy of Britain’ before the warband on the day of battle; the chief of song sits on the left of the edling and sings first in the hall; a bard who has won a chair is a chief of song; every chief of song has a harp from the king and gives his pupil a harp when he leaves him; the king’s harp and the harp of a chief of song are each worth six score pence, a breyr’s harp three score.",
         "Mae bardd teulu yn cael telyn gan y brenin a modrwy aur gan y frenhines pan roddir ei swydd iddo, ac nid yw byth i ymadael â’r delyn; mae’n canu ‘Unbeiniaeth Prydain’ o flaen y teulu ddydd brwydr; mae’r pencerdd yn eistedd ar law chwith yr edling ac yn canu gyntaf yn y neuadd; bardd a enillodd gadair yw pencerdd; mae pob pencerdd yn cael telyn gan y brenin ac yn rhoi telyn i’w ddisgybl pan â oddi wrtho; mae telyn y brenin a thelyn pencerdd yn werth chweugain bob un, a thelyn breyr yn werth trigain.",
         _LAW),
    _src("ger", "Gerald of Wales, Description of Wales", "Gerallt Gymro, Disgrifiad o Gymru",
         "The Description of Wales, book I, chapters 10 and 12", "Gerald of Wales, trans. Sir Richard Colt Hoare, Everyman, 1908",
         "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman, 1908",
         "Guests are entertained with the music of the harp, for each house has its harps for this purpose, and in each family the art of playing the harp is held preferable to any other learning; the Welsh play with wonderful speed and delicacy, and use three instruments, the harp, the pipe and the crwth.",
         "Diddenir gwesteion â cherdd y delyn, oherwydd mae gan bob tŷ ei delynau at y diben hwn, ac ym mhob teulu cyfrifir crefft canu’r delyn yn well nag unrhyw ddysg arall; mae’r Cymry’n canu â chyflymder a thynerwch rhyfeddol, ac yn defnyddio tri offeryn, y delyn, y pibau a’r crwth.",
         _GER),
    _src("h7", "Henry VII’s privy purse, Excerpta Historica", "Pwrs preifat Harri VII, Excerpta Historica",
         "Extracts from the Privy Purse Expenses of King Henry the Seventh, in Excerpta Historica", "ed. Samuel Bentley, London, 1831",
         "gol. Samuel Bentley, Llundain, 1831",
         "On New Year’s Day, about 1501, Henry VII gave ‘the Walshe harper in rewarde’ 6s 8d; the accounts also reward Welsh rhymers.",
         "Ar Ddydd Calan, tua 1501, rhoddodd Harri VII 6s 8c i ‘the Walshe harper in rewarde’; mae’r cyfrifon hefyd yn gwobrwyo beirdd Cymreig.",
         _H7),
    _src("pen", "DWB, Wiliam Penllyn", "Y Bywgraffiadur, Wiliam Penllyn",
         "WILIAM PENLLYN (fl. c. 1550–1570), chief harpist", "David James Bowen, Dictionary of Welsh Biography", "David James Bowen, Y Bywgraffiadur Cymreig",
         "Wiliam Penllyn graduated chief harpist and instructor at the Caerwys eisteddfod of 1568; a copy of his music-book in the hand of Robert ap Huw survives in the British Library (Additional MS 14905), printed in 1936 as Musica neu Beroriaeth, the Music of the Britons.",
         "Graddiodd Wiliam Penllyn yn bencerdd telyn ac yn athro yn eisteddfod Caerwys 1568; mae copi o’i lyfr cerdd yn llaw Robert ap Huw ar glawr yn y Llyfrgell Brydeinig (Ychwanegol 14905), a argraffwyd yn 1936 fel Musica neu Beroriaeth.",
         _PEN),
    _src("parry", "DWB, John Parry (Parry Ddall)", "Y Bywgraffiadur, John Parry (Parry Ddall)",
         "PARRY, JOHN (‘The Blind Harpist’; 1710?–1782), of Ruabon", "Robert David Griffith, Dictionary of Welsh Biography", "Robert David Griffith, Y Bywgraffiadur Cymreig",
         "Born at Bryn Cynan near Nefyn about 1710, John Parry became one of the best harpists in the kingdom, played in London, Cambridge, Oxford and Dublin, was family harpist at Wynnstay, and published Antient British Music (1742), A Collection of Welsh, English and Scotch Airs (1761) and British Harmony (1781).",
         "Ganed John Parry ym Mryn Cynan ger Nefyn tua 1710; daeth yn un o delynorion gorau’r deyrnas, canodd yn Llundain, Caergrawnt, Rhydychen a Dulyn, bu’n delynor teulu yn Wynnstay, a chyhoeddodd Antient British Music (1742), A Collection of Welsh, English and Scotch Airs (1761) a British Harmony (1781).",
         _PARRY),
    _src("ej", "DWB, Edward Jones (Bardd y Brenin)", "Y Bywgraffiadur, Edward Jones (Bardd y Brenin)",
         "JONES, EDWARD (Bardd y Brenin; 1752–1824), harpist", "Tecwyn Ellis, Dictionary of Welsh Biography", "Tecwyn Ellis, Y Bywgraffiadur Cymreig",
         "Born at Henblas, Llandderfel, son of a harpist and harp-maker, Edward Jones went to London about 1775, became harpist to the Prince of Wales and, when the prince became king, was known as Bardd y Brenin; he lived at St James’s Palace, gave medals at the Corwen and Bala eisteddfodau of 1789, and published about twenty books of music.",
         "Ganed Edward Jones yn Henblas, Llandderfel, yn fab i delynor a gwneuthurwr telynau; aeth i Lundain tua 1775, daeth yn delynor i Dywysog Cymru a, phan ddaeth y tywysog yn frenin, fe’i gelwid yn Fardd y Brenin; bu’n byw ym Mhalas St James, rhoddodd fedalau yn eisteddfodau Corwen a’r Bala 1789, a chyhoeddodd tua ugain llyfr o gerddoriaeth.",
         _EJ),
    _src("vam", "V&A, triple harp", "V&A, telyn deires",
         "Triple harp, about 1740, attributed to John Richards of Llanrwst (W.24-1918)", "Victoria and Albert Museum, London", "Amgueddfa Victoria ac Albert, Llundain",
         "A triple harp of about 1740 marked ‘J.R.’, perhaps for John Richards of Llanrwst (1711–1789), a leading Welsh harp-maker; the two outer rows of strings are tuned alike and the middle row gives the sharps and flats; the three-row harp came from Italy and Spain and was played in Wales until the 1890s; it belonged to Lady Llanover, who gave it to the museum.",
         "Telyn deires tua 1740 a’r nod ‘J.R.’ arni, efallai am John Richards o Lanrwst (1711–1789), gwneuthurwr telynau Cymreig blaenllaw; mae dwy res allanol y tannau wedi’u tiwnio’r un fath a’r rhes ganol yn rhoi’r llonnod a’r meddalnod; daeth y delyn deires o’r Eidal a Sbaen a chanwyd hi yng Nghymru hyd y 1890au; bu’n eiddo i Arglwyddes Llanofer, a’i rhoddodd i’r amgueddfa.",
         _VAM),
    _src("llan", "DWB, Augusta Hall, Lady Llanover", "Y Bywgraffiadur, Augusta Hall, Arglwyddes Llanofer",
         "HALL, AUGUSTA, Lady Llanover (‘Gwenynen Gwent’) (1802–1896)", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Lady Llanover was one of the main champions of the triple harp as the national instrument; she kept a family harpist, John Wood Jones from about 1826 and Thomas Gruffydd from 1844; made the triple harp the official instrument of the Abergavenny eisteddfodau and gave prizes for it all her life; had harps made as gifts, one for Prince Albert in 1843; and her daughter’s Choir of Triple Harps played at eisteddfodau about 1900.",
         "Roedd Arglwyddes Llanofer yn un o brif hyrwyddwyr y delyn deires fel yr offeryn cenedlaethol; cadwai delynor teulu, John Wood Jones o tua 1826 a Thomas Gruffydd o 1844; gwnaeth y delyn deires yn offeryn swyddogol eisteddfodau’r Fenni a rhoi gwobrau amdani gydol ei hoes; comisiynodd delynau yn rhoddion, un i’r Tywysog Albert yn 1843; a chanodd Côr Telynau Teires ei merch mewn eisteddfodau tua 1900.",
         _LLAN),
    _src("gruf", "DWB, Thomas Gruffydd", "Y Bywgraffiadur, Thomas Gruffydd",
         "GRUFFYDD, THOMAS (1815–1887), harpist", "Ray Looker, Dictionary of Welsh Biography", "Ray Looker, Y Bywgraffiadur Cymreig",
         "Born at Llangynidr and blind from early childhood, Thomas Gruffydd learned from John Wood Jones, became family harpist at Llanover, won the triple harp at the Abergavenny eisteddfod of 1836, played at Buckingham Palace in 1843, was the guest of the Comte de la Villemarqué in Brittany in 1867, and was buried at Llanover.",
         "Ganed Thomas Gruffydd yn Llangynidr a chollodd ei olwg yn blentyn; dysgodd gan John Wood Jones, daeth yn delynor teulu yn Llanofer, enillodd y delyn deires yn eisteddfod y Fenni 1836, canodd ym Mhalas Buckingham yn 1843, bu’n westai i’r Comte de la Villemarqué yn Llydaw yn 1867, ac fe’i claddwyd yn Llanofer.",
         _GRUF),
    _src("wood", "DWB, the Wood family", "Y Bywgraffiadur, teulu Wood",
         "WOOD, family of Welsh Romani people", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "The family of Abram Wood gave Wales a remarkable line of harpists for nearly two centuries; Abram, a fiddler, died near Llwyngwril and was buried at Llangelynnin on 12 November 1799; the first harpist of the family was Valentine (or John) Wood (about 1742–1818); John Wood Jones (1800–1844) and Jeremiah Wood Jones, harpist at Gogerddan for fifty-one years, followed.",
         "Rhoddodd teulu Abram Wood linach ryfeddol o delynorion i Gymru am bron i ddwy ganrif; bu farw Abram, ffidlwr, ger Llwyngwril a’i gladdu yn Llangelynnin ar 12 Tachwedd 1799; telynor cyntaf y teulu oedd Valentine (neu John) Wood (tua 1742–1818); dilynodd John Wood Jones (1800–1844) a Jeremiah Wood Jones, telynor Gogerddan am un mlynedd ar ddeg a deugain.",
         _WOOD),
    _src("jr", "DWB, John Roberts (Telynor Cymru)", "Y Bywgraffiadur, John Roberts (Telynor Cymru)",
         "ROBERTS, JOHN (Alaw Elwy, ‘Telynor Cymru’; 1816–1894), harpist", "Robert David Griffith, Dictionary of Welsh Biography", "Robert David Griffith, Y Bywgraffiadur Cymreig",
         "Grandson of William Wood through his mother, John Roberts served nine and a half years in the Royal Welch Fusiliers, settled at Newtown, won the triple harp at Abergavenny in 1842 and Cardiff in 1850, played before royalty, taught nine of his children, who played before Queen Victoria at Palé in 1889, was named Telynor Cymru at a gorsedd on the shore of Llyn Geirionydd, and spoke Romani fluently.",
         "Yn ŵyr i William Wood drwy ei fam, gwasanaethodd John Roberts naw mlynedd a hanner yn y Ffiwsilwyr Cymreig Brenhinol, ymsefydlodd yn y Drenewydd, enillodd y delyn deires yn y Fenni yn 1842 ac yng Nghaerdydd yn 1850, canodd gerbron brenhinoedd, dysgodd naw o’i blant, a ganodd gerbron y Frenhines Victoria ym Mhalé yn 1889, fe’i henwyd yn Delynor Cymru mewn gorsedd ar lan Llyn Geirionydd, a siaradai Romani’n rhugl.",
         _JR),
    _src("nansi", "DWB, Nansi Richards", "Y Bywgraffiadur, Nansi Richards",
         "JONES, NANSI RICHARDS (‘Telynores Maldwyn’) (1888–1979), harpist", "Nia Gwyn Evans, Dictionary of Welsh Biography", "Nia Gwyn Evans, Y Bywgraffiadur Cymreig",
         "Born at Penybont Farm, Pen-y-bont-fawr, she named as her main influences her father, the Romani families who stayed for long spells on the farm, and her first teacher Tom Lloyd (Telynor Ceiriog); she won the triple harp at the National Eisteddfod three years running, 1908–1910, played for the royal family during the investiture of 1911, toured America in 1923, and founded Côr Telyn Eryri in 1930.",
         "Ganed hi ar Fferm Penybont, Pen-y-bont-fawr; enwai fel ei phrif ddylanwadau ei thad, y teuluoedd Romani a arhosai am gyfnodau hir ar y fferm, a’i hathro cyntaf Tom Lloyd (Telynor Ceiriog); enillodd y delyn deires yn yr Eisteddfod Genedlaethol dair blynedd yn olynol, 1908–1910, canodd i’r teulu brenhinol adeg arwisgiad 1911, teithiodd America yn 1923, a sefydlodd Gôr Telyn Eryri yn 1930.",
         _NANSI),
    _src("roy", "royal.uk, the Official Harpist", "royal.uk, y Telynor Swyddogol",
         "Alis Huws becomes the new Official Harpist to HRH The Prince of Wales", "The Royal Household, 2019", "Yr Aelwyd Frenhinol, 2019",
         "John Thomas (1826–1913), a Welshman, became Royal Harpist to Queen Victoria in 1871; Nansi Richards was appointed harpist to the Prince of Wales at his investiture in 1911; the Prince of Wales revived the post in 2000 to support musical talent in Wales and raise the profile of the harp, and Catrin Finch (2000–04) was the first to hold it; Alis Huws of Montgomeryshire was appointed in 2019.",
         "Daeth John Thomas (1826–1913), Cymro, yn Delynor Brenhinol i’r Frenhines Victoria yn 1871; penodwyd Nansi Richards yn delynores i Dywysog Cymru adeg ei arwisgo yn 1911; adferodd Tywysog Cymru’r swydd yn 2000 i gefnogi doniau cerddorol yng Nghymru a chodi proffil y delyn, a Catrin Finch (2000–04) oedd y gyntaf i’w dal; penodwyd Alis Huws o Sir Drefaldwyn yn 2019.",
         _ROY),
])
CITES["rv8-lmn-harpist"] = dict(short=("Live Music Now", "Live Music Now"), t="Mared Pugh-Evans announced as the new Royal Harpist",
    by=("Live Music Now, 19 July 2024", "Live Music Now, 19 Gorffennaf 2024"),
    note=("Mared Pugh-Evans was announced on 19 July 2024 as the new Royal Harpist, Harpist to His Majesty The King.",
          "Cyhoeddwyd Mared Pugh-Evans ar 19 Gorffennaf 2024 yn Delynores Frenhinol newydd, Telynores i’w Fawrhydi’r Brenin."),
    url="https://www.livemusicnow.org.uk/mared-pugh-evans-announced-as-royal-harpist/", lang="en")
CITES["rv8-royal-senedd2026"] = dict(short=("The Royal Family", "Y Teulu Brenhinol"), t="The King and Queen attend the Ceremonial Opening of the Seventh Senedd",
    by=("royal.uk, October 2026", "royal.uk, Hydref 2026"),
    note=("At the ceremonial opening of the seventh Senedd in October 2026, Mared Pugh Evans, the King’s Harpist, performed.",
          "Yn agoriad seremonïol y seithfed Senedd ym mis Hydref 2026, perfformiodd Mared Pugh Evans, Telynores y Brenin."),
    url="https://www.everydayexceptional.royal.uk/news-and-activity/2026-10-15/the-king-and-queen-attend-the-ceremonial-opening-of-the-seventh-senedd", lang="en")

TITLE = "The Welsh Harp: A Thousand Years of the National Instrument"
TITLE_CY = "Y Delyn: Mil o Flynyddoedd o’r Offeryn Cenedlaethol"

P_EN = [
    "No sound belongs to Wales more than the sound of the harp. It rang in the halls of the kings whose laws Hywel Dda set down, it went with the bards of the princes, it was played in every gentleman’s house that Gerald of Wales visited, and it was carried along the roads of Wales by the harpers of the Romani family of Abram Wood. Today it is played in schools, chapels and concert halls, and the Prince of Wales has his own harpist again.",
    "This is the story of the national instrument of Wales: the harp of the old laws, the harpers of the princes and the music-book of Robert ap Huw, the triple harp and the great harpers of the eighteenth and nineteenth centuries, Lady Llanover and her harpists at Llanover, the Wood family who kept the old harp alive, and Nansi Richards, who carried it into the age of the radio and passed it on.",
    "|| What | The harp, telyn in Cymraeg (Welsh), the national instrument of Wales",
    "|| In the laws | The king’s harp worth six score pence; every chief of song given a harp by the king",
    "|| Witness | Gerald of Wales, about 1194: harp playing ‘preferable to any other learning’",
    "|| Oldest written music | Robert ap Huw’s copy of the harp music of Wiliam Penllyn, early 1600s",
    "|| The triple harp | Telyn deires, three rows of strings, the Welsh harp from the 1700s",
    "|| Its guardians | Lady Llanover, Thomas Gruffydd, the Wood family, Nansi Richards",
    "|| Today | Official Harpist to the Prince of Wales, revived in 2000; first holder Catrin Finch",
    "|| How we know | Recorded: the laws, Gerald, royal accounts, the Dictionary of Welsh Biography",
    "## The Instrument of the Hall",
    "When Gerald of Wales rode through his own country in 1188 and wrote his Description of Wales a few years later, the harp was what he heard in every house. Travellers in Wales, he wrote, did not need to ask for hospitality; they were simply taken in. Those who came in the morning were entertained until evening with conversation and the music of the harp, ‘for each house has its young women and harps allotted to this purpose’. And he added a line that every harper in Wales has been proud of since:",
    "> in each family the art of playing on the harp is held preferable to any other learning. | Gerald of Wales, Description of Wales, I.10",
    "Gerald was a learned man who had studied in Paris, and he was astonished by the skill of the Welsh players. Their music, he wrote, was borne along with such speed and delicacy, with so rapid a movement of the fingers, that the harmony was kept perfectly through all its turns. The Welsh, he said, made use of three instruments: the harp, the pipe and the crwth.[[cite:" + _K + "ger]] Of the three, the harp was the queen.",
    "## The Harp in the Laws of Hywel Dda",
    "The harp was more than music in the old Wales. It was part of the order of the king’s court, and the laws gathered under King Hywel Dda in the tenth century set down its place with care. The laws name two great poets of the court. The pencerdd, the chief of song, was the master poet: a bard became a pencerdd by winning a chair. He sat on the left hand of the edling, the heir to the throne, and when songs were sung in the hall, he sang first. When the king wished to hear a song, the pencerdd sang two songs of God and a third of the chiefs.[[cite:" + _K + "law]]",
    "!! trea-laws-hywel",
    "The second was the bardd teulu, the bard of the household, the poet of the king’s warband. He sat second nearest to the captain of the household, he sang the second song in the hall, and on the day of battle he sang the old song ‘the Monarchy of Britain’ in front of the warriors. When he took up his office, the law says,",
    "> He has a harp from the king, and a gold ring from the queen, when his office shall be given him; and the harp let him never part with. | The Laws of Hywel Dda, trans. A. W. Wade-Evans, 1909",
    "The harp was the sign of the poet’s office, as a sword was the sign of a warrior’s. The laws go on: every pencerdd was to have a harp from the king, and when a pupil left his master, the pencerdd was to give him a harp to take with him.[[cite:" + _K + "law]] So the harp passed from king to master and from master to pupil, and with it the craft.",
    "The laws even set a price on harps, in the list of the value of things. A king’s harp was worth six score pence, the same as his cloak and his gaming board. The harp of a pencerdd was worth six score pence too, and its tuning key twenty-four pence. A harp of a breyr, a free landowner, was worth three score pence.[[cite:" + _K + "law]] The poet’s harp stood level with the king’s. There could be no clearer sign of how Wales honoured its music.",
    "## The Harpers of the Princes",
    "From the age of the princes onwards, the harper was a master of a learned craft, cerdd dant, the music of the string, as the poet was master of cerdd dafod, the music of the tongue. Harpers travelled the great houses, playing at the feasts of Christmas and Easter, and they were trained, examined and given degrees, just like the poets.",
    "When the Tudors came to the throne, the Welsh harp came with them to London. The privy purse accounts of Henry VII, the Welsh king who won the crown at Bosworth in 1485, record on New Year’s Day, about 1501, a gift of six shillings and eightpence ‘to the Walshe harper in rewarde’, alongside rewards for Welsh rhymers who came to court.[[cite:" + _K + "h7]]",
    "In 1568 the poets and musicians of Wales gathered at the great eisteddfod of Caerwys in Flintshire, under a commission from Queen Elizabeth I, to have their degrees confirmed. One of the harpers who graduated there as pencerdd, chief harpist and teacher, was Wiliam Penllyn, who played in the houses of the gentry of north Wales alongside other harpers and the players of the crwth.[[cite:" + _K + "pen]] The old order of the laws of Hywel, master and pupil and the harp passed between them, was still alive.",
    "## Robert ap Huw’s Book",
    "Most of the music of the medieval harpers was never written down; it was passed by ear and by hand from master to pupil. But one precious book survives. Early in the 1600s Robert ap Huw, a harper of Anglesey, copied out the music-book of Wiliam Penllyn, and his manuscript is kept today in the British Library in London, as Additional Manuscript 14905.[[cite:" + _K + "pen]]",
    "Robert ap Huw wrote the music in a notation of his own tradition, not in the notes of the rest of Europe, and it shows the old measures of cerdd dant, with their own names, as the harpers learned them. In 1936 it was printed at Cardiff, edited by Henry Lewis, under the title Musica neu Beroriaeth, the Music of the Britons.[[cite:" + _K + "pen]] It is the great treasure of Welsh harp music, and it gives us a window into the hall of the princes: the music that Gerald heard, written down at last by a Welsh harper.",
    "## The Triple Harp",
    "In the seventeenth century a new harp came to Wales. The triple harp, telyn deires, had three rows of strings. The two outer rows were tuned alike, one for each hand, and the middle row, reached between them, gave the sharps and flats. The three-row harp had been developed in Italy and Spain late in the sixteenth century, and in Wales it found its true home: it was played there for some two hundred years, until the 1890s.[[cite:" + _K + "vam]]",
    "!! trea-welsh-harp",
    "Welsh makers built triple harps of great beauty. One in the Victoria and Albert Museum in London, made about 1740 of sycamore and pine and standing over six feet tall, is marked ‘J.R.’, perhaps for John Richards of Llanrwst, one of the leading Welsh harp-makers and harpers of his day.[[cite:" + _K + "vam]] So completely did the Welsh make the instrument their own that the world came to call it the Welsh harp.",
    "Its greatest player in the eighteenth century was John Parry, the blind harper, Parry Ddall, born at Bryn Cynan near Nefyn about 1710. He became one of the best harpists in the kingdom, playing in London, Oxford, Cambridge and Dublin, and he was family harpist to the Williams Wynn family at Wynnstay. His greatest gift to Wales was in print: Antient British Music in 1742, followed by two more collections in 1761 and 1781. He died in 1782 and is believed to lie in Ruabon churchyard.[[cite:" + _K + "parry]]",
    "## Bardd y Brenin",
    "Edward Jones was born at Henblas, Llandderfel, in Merioneth, in 1752, the son of a harper and harp-maker who taught his children to play. About 1775 he went to London under the patronage of Welsh gentry, taught the harp to people of rank, and became harpist to the Prince of Wales. When the prince became king, Edward Jones became known as Bardd y Brenin, the King’s Bard, and he lived for fifteen years at St James’s Palace.[[cite:" + _K + "ej]]",
    "He never forgot where he came from. He gave medals at the eisteddfodau of Corwen and Bala in 1789, for the best singing to the harp and the best collection of penillion, and he judged the harp at the eisteddfodau of Carmarthen and Wrexham. His Musical and Poetical Relicks of the Welsh Bards, first published in 1784, gathered the airs of Wales with the history of its poets and its instruments, and he published some twenty books of music in all.[[cite:" + _K + "ej]] Through his books the music of the Welsh harp reached every drawing room in Britain.",
    "## Lady Llanover and the Harpers of Gwent",
    "In the nineteenth century the triple harp found its greatest champion in Augusta Hall, Lady Llanover, Gwenynen Gwent, the Bee of Gwent. She played the harp herself, and she brought back the old custom of the family harpist, keeping one at Llanover Court in Monmouthshire: first John Wood Jones, from about 1826, and from 1844 Thomas Gruffydd.[[cite:" + _K + "llan]]",
    "!! person-lady-llanover",
    "Thomas Gruffydd was born at Llangynidr in Breconshire in 1815 and lost his sight in childhood, but nothing held him back. He learned from John Wood Jones, won the triple harp at the Abergavenny eisteddfod of 1836, and played before Queen Victoria at Buckingham Palace in 1843. In 1867 he was the guest of the Comte de la Villemarqué in Brittany, who spoke Cymraeg and gave him an engraved ring. He spent most of his life at Llanover, and he lies in its churchyard.[[cite:" + _K + "gruf]]",
    "Lady Llanover made the triple harp the official instrument of the Abergavenny eisteddfodau, held harp competitions at Llanover and elsewhere, and gave prizes for triple harp playing to the end of her life. She had harps made as gifts for harpers and for families of the gentry; one went to Prince Albert in 1843. After her death her daughter, Augusta Herbert of Llanarth, kept the work going, and her Choir of Triple Harps played at eisteddfodau around 1900.[[cite:" + _K + "llan]] The harp in the Victoria and Albert Museum, marked ‘J.R.’, was hers, and she gave it to the nation.[[cite:" + _K + "vam]]",
    "## The Children of Abram Wood",
    "No family did more to keep the Welsh harp alive than the Woods, the Romani family of Abram Wood. The Dictionary of Welsh Biography says they gave Wales a remarkable line of harpists for nearly two centuries. Abram himself was a fiddler; he died on the roadside near Llwyngwril in Merioneth and was buried at Llangelynnin on 12 November 1799. His family took up the harp in Wales, and its first harper was Valentine Wood, who lived from about 1742 to 1818.[[cite:" + _K + "wood]]",
    "His descendants became some of the finest harpers in the country. John Wood Jones, born in 1800, was harpist at Llanover and the teacher of Thomas Gruffydd. Jeremiah Wood Jones was harpist to the Pryse family of Gogerddan, near Aberystwyth, for fifty-one years.[[cite:" + _K + "wood," + _K + "gruf]]",
    "The greatest of them was John Roberts, Telynor Cymru, the Harper of Wales, grandson of William Wood through his mother. He served nine and a half years in the Royal Welch Fusiliers, then settled at Newtown in Montgomeryshire. He won the triple harp at the Abergavenny eisteddfod in 1842 and at Cardiff in 1850, and played before royalty more than once. He taught nine of his children the harp, the violin and the flute, and in 1889 they played together before Queen Victoria at Palé in Merioneth. A gorsedd held on the shore of Llyn Geirionydd gave him his title, Telynor Cymru, and to the end of his life he spoke Romani as fluently as Cymraeg and English.[[cite:" + _K + "jr]]",
    "## Nansi Richards and the Harp Today",
    "By the twentieth century the triple harp was becoming rare, but it had one more great champion. Nansi Richards was born in 1888 at Penybont Farm, Pen-y-bont-fawr, in Montgomeryshire. She named three great influences: her father, her first harp teacher, Tom Lloyd, Telynor Ceiriog, and the Romani families who stayed for long spells on her family’s farm. She won the triple-harp competition at the National Eisteddfod three years running, in 1908, 1909 and 1910.[[cite:" + _K + "nansi]]",
    "In 1911, after the investiture of the Prince of Wales at Caernarfon, she played for the royal family at Plas Machynlleth, and from then on she was the Royal Harpist. She played for Lloyd George at 10 Downing Street, toured America in 1923 and was given a golden harp in Chicago, and in 1930 she founded Côr Telyn Eryri, the Snowdonia Harp Choir, which gave more than two thousand concerts.[[cite:" + _K + "nansi]] Above all she taught, and through her pupils the old Welsh harp passed safely to a new age.",
    "Before her, John Thomas, a Welshman, had been Royal Harpist to Queen Victoria from 1871, and he kept the title as the King’s Harper until he died in 1913. In 2000 the Prince of Wales revived the post of Official Harpist, to support the musical talent of Wales and to raise the profile of the harp. The first to hold it was Catrin Finch, from 2000 to 2004, and others have followed; in 2019 the post went to Alis Huws of Montgomeryshire, Nansi’s own county.[[cite:" + _K + "roy]] In 2024 Mared Pugh-Evans was named the King’s Harpist, and in October 2026 she played in that role at the ceremonial opening of the seventh Senedd.[[cite:rv8-lmn-harpist,rv8-royal-senedd2026]]",
    "Today the harp is everywhere in Wales: in the eisteddfodau, where children compete on it every year, in the cerdd dant of choirs and soloists, in chapels and concert halls, and in the hands of young players who have made it a sound the world knows. It is the truest voice of Wales. It was in the hall of Hywel’s kings, it was the gift no bard should ever part with, and it has never once fallen silent.",
    "## Reading More",
    "The laws of the harp are in A. W. Wade-Evans’s Welsh Medieval Law (1909), and Gerald’s words in his Description of Wales, in Sir Richard Colt Hoare’s English; both are free to read online. Edward Jones’s Musical and Poetical Relicks of the Welsh Bards (1784) is free to read too. The lives of Wiliam Penllyn, John Parry, Edward Jones, Lady Llanover, Thomas Gruffydd, John Roberts, the Wood family and Nansi Richards are all in the Dictionary of Welsh Biography.",
]

P_CY = [
    "Nid oes sain sy’n perthyn i Gymru’n fwy na sain y delyn. Canai yn neuaddau’r brenhinoedd y cofnododd Hywel Dda eu cyfreithiau, âi gyda beirdd y tywysogion, fe’i chwaraeid ym mhob tŷ bonheddwr yr ymwelodd Gerallt Gymro ag ef, a’i chario ar hyd ffyrdd Cymru gan delynorion teulu Romani Abram Wood. Heddiw fe’i chwaraeir mewn ysgolion, capeli a neuaddau cyngerdd, ac mae gan Dywysog Cymru ei delynor ei hun unwaith eto.",
    "Dyma hanes offeryn cenedlaethol Cymru: telyn yr hen gyfreithiau, telynorion y tywysogion a llyfr cerdd Robert ap Huw, y delyn deires a thelynorion mawr y ddeunawfed a’r bedwaredd ganrif ar bymtheg, Arglwyddes Llanofer a’i thelynorion yn Llanofer, teulu Wood a gadwodd yr hen delyn yn fyw, a Nansi Richards, a’i dug i oes y radio a’i throsglwyddo ymlaen.",
    "|| Beth | Y delyn, offeryn cenedlaethol Cymru",
    "|| Yn y cyfreithiau | Telyn y brenin yn werth chweugain; pob pencerdd yn cael telyn gan y brenin",
    "|| Tyst | Gerallt Gymro, tua 1194: canu’r delyn ‘yn well nag unrhyw ddysg arall’",
    "|| Y gerddoriaeth ysgrifenedig hynaf | Copi Robert ap Huw o gerddoriaeth delyn Wiliam Penllyn, dechrau’r 1600au",
    "|| Y delyn deires | Tair rhes o dannau, telyn Cymru o’r 1700au",
    "|| Ei gwarcheidwaid | Arglwyddes Llanofer, Thomas Gruffydd, teulu Wood, Nansi Richards",
    "|| Heddiw | Telynor Swyddogol Tywysog Cymru, a adferwyd yn 2000; y gyntaf oedd Catrin Finch",
    "|| Sut y gwyddom | Wedi’i gofnodi: y cyfreithiau, Gerallt, cyfrifon brenhinol, y Bywgraffiadur Cymreig",
    "## Offeryn y Neuadd",
    "Pan farchogodd Gerallt Gymro drwy ei wlad ei hun yn 1188 ac ysgrifennu ei Ddisgrifiad o Gymru ychydig flynyddoedd wedyn, y delyn a glywai ym mhob tŷ. Nid oedd raid i deithwyr yng Nghymru, meddai, ofyn am letygarwch; fe’u derbynnid yn syml. Diddenid y rhai a ddeuai yn y bore hyd yr hwyr â sgwrs ac â cherdd y delyn, ‘oherwydd mae gan bob tŷ ei merched ifanc a’i delynau at y diben hwn’. Ac ychwanegodd linell y bu pob telynor yng Nghymru’n falch ohoni byth oddi ar hynny:",
    "> in each family the art of playing on the harp is held preferable to any other learning. | Gerallt Gymro, Disgrifiad o Gymru, I.10",
    "Gŵr dysgedig a fu’n astudio ym Mharis oedd Gerallt, a synnwyd ef gan fedr y chwaraewyr Cymreig. Dygid eu cerddoriaeth, meddai, â’r fath gyflymder a thynerwch, â symudiad mor chwim o’r bysedd, fel y cedwid y cytgord yn berffaith drwy ei holl droeon. Defnyddiai’r Cymry, meddai, dri offeryn: y delyn, y pibau a’r crwth.[[cite:" + _K + "ger]] O’r tri, y delyn oedd y frenhines.",
    "## Y Delyn yng Nghyfraith Hywel Dda",
    "Roedd y delyn yn fwy na cherddoriaeth yn yr hen Gymru. Roedd yn rhan o drefn llys y brenin, ac mae’r cyfreithiau a gasglwyd dan y Brenin Hywel Dda yn y ddegfed ganrif yn gosod ei lle yn ofalus. Mae’r cyfreithiau’n enwi dau fardd mawr y llys. Y pencerdd oedd y prifardd: deuai bardd yn bencerdd drwy ennill cadair. Eisteddai ar law chwith yr edling, etifedd yr orsedd, a phan genid caneuon yn y neuadd, ef a ganai gyntaf. Pan fynnai’r brenin glywed cân, canai’r pencerdd ddwy gân i Dduw a’r drydedd i’r penaethiaid.[[cite:" + _K + "law]]",
    "!! trea-laws-hywel",
    "Yr ail oedd y bardd teulu, bardd gosgordd y brenin. Eisteddai’n ail nesaf at y penteulu, canai’r ail gân yn y neuadd, ac ar ddydd brwydr canai’r hen gân ‘Unbeiniaeth Prydain’ o flaen y rhyfelwyr. Pan gymerai ei swydd, medd y gyfraith,",
    "> He has a harp from the king, and a gold ring from the queen, when his office shall be given him; and the harp let him never part with. | Cyfraith Hywel Dda, cyf. A. W. Wade-Evans, 1909",
    "Y delyn oedd arwydd swydd y bardd, fel y cleddyf yn arwydd swydd y rhyfelwr. Â’r cyfreithiau ymlaen: roedd pob pencerdd i gael telyn gan y brenin, a phan âi disgybl oddi wrth ei feistr, roedd y pencerdd i roi telyn iddo i’w chymryd gydag ef.[[cite:" + _K + "law]] Felly âi’r delyn o’r brenin i’r meistr ac o’r meistr i’r disgybl, a’r grefft gyda hi.",
    "Mae’r cyfreithiau hyd yn oed yn rhoi pris ar delynau, yn rhestr gwerth pethau. Roedd telyn brenin yn werth chweugain, yr un faint â’i fantell a’i fwrdd chwarae. Roedd telyn pencerdd yn werth chweugain hefyd, a’i chywair yn werth pedair ceiniog ar hugain. Roedd telyn breyr, perchennog tir rhydd, yn werth trigain.[[cite:" + _K + "law]] Safai telyn y bardd yn gyfuwch â thelyn y brenin. Ni allai fod arwydd cliriach o’r modd yr anrhydeddai Cymru ei cherddoriaeth.",
    "## Telynorion y Tywysogion",
    "O oes y tywysogion ymlaen, roedd y telynor yn feistr ar grefft ddysgedig, cerdd dant, fel yr oedd y bardd yn feistr ar gerdd dafod. Teithiai telynorion y tai mawr, gan ganu yng ngwleddoedd y Nadolig a’r Pasg, ac fe’u hyfforddid, eu harholi a rhoi graddau iddynt, yn union fel y beirdd.",
    "Pan ddaeth y Tuduriaid i’r orsedd, daeth y delyn Gymreig gyda hwy i Lundain. Mae cyfrifon pwrs preifat Harri VII, y brenin Cymreig a enillodd y goron ym Mosworth yn 1485, yn cofnodi ar Ddydd Calan, tua 1501, rodd o chwe swllt ac wyth geiniog ‘to the Walshe harper in rewarde’, ochr yn ochr â gwobrau i feirdd Cymreig a ddaeth i’r llys.[[cite:" + _K + "h7]]",
    "Yn 1568 ymgasglodd beirdd a cherddorion Cymru yn eisteddfod fawr Caerwys yn Sir y Fflint, dan gomisiwn gan y Frenhines Elisabeth I, i gael cadarnhau eu graddau. Un o’r telynorion a raddiodd yno’n bencerdd, yn brif delynor ac yn athro, oedd Wiliam Penllyn, a ganai yn nhai bonedd gogledd Cymru ochr yn ochr â thelynorion eraill a chwaraewyr y crwth.[[cite:" + _K + "pen]] Roedd hen drefn cyfreithiau Hywel, meistr a disgybl a’r delyn yn mynd rhyngddynt, yn fyw o hyd.",
    "## Llyfr Robert ap Huw",
    "Ni ysgrifennwyd y rhan fwyaf o gerddoriaeth telynorion yr Oesoedd Canol erioed; fe’i trosglwyddid drwy’r glust a’r llaw o’r meistr i’r disgybl. Ond mae un llyfr gwerthfawr wedi goroesi. Yn gynnar yn y 1600au copïodd Robert ap Huw, telynor o Fôn, lyfr cerdd Wiliam Penllyn, a chedwir ei lawysgrif heddiw yn y Llyfrgell Brydeinig yn Llundain, fel Llawysgrif Ychwanegol 14905.[[cite:" + _K + "pen]]",
    "Ysgrifennodd Robert ap Huw y gerddoriaeth mewn nodiant o’i draddodiad ei hun, nid yn nodau gweddill Ewrop, ac mae’n dangos hen fesurau cerdd dant, â’u henwau eu hunain, fel y’u dysgai’r telynorion. Yn 1936 fe’i hargraffwyd yng Nghaerdydd, dan olygyddiaeth Henry Lewis, dan y teitl Musica neu Beroriaeth.[[cite:" + _K + "pen]] Dyma drysor mawr cerddoriaeth delyn Cymru, ac mae’n rhoi ffenestr i ni ar neuadd y tywysogion: y gerddoriaeth a glywodd Gerallt, wedi’i hysgrifennu o’r diwedd gan delynor o Gymro.",
    "## Y Delyn Deires",
    "Yn yr ail ganrif ar bymtheg daeth telyn newydd i Gymru. Roedd gan y delyn deires dair rhes o dannau. Tiwniwyd y ddwy res allanol yr un fath, un i bob llaw, a rhoddai’r rhes ganol, a gyrhaeddid rhyngddynt, y llonnod a’r meddalnod. Datblygwyd y delyn deires yn yr Eidal a Sbaen ar ddiwedd yr unfed ganrif ar bymtheg, ac yng Nghymru y cafodd ei gwir gartref: fe’i chwaraewyd yno am ryw ddau can mlynedd, hyd y 1890au.[[cite:" + _K + "vam]]",
    "!! trea-welsh-harp",
    "Adeiladodd gwneuthurwyr Cymreig delynau teires o harddwch mawr. Mae un yn Amgueddfa Victoria ac Albert yn Llundain, a wnaed tua 1740 o fasarn a phinwydd ac sy’n sefyll dros chwe throedfedd o daldra, yn dwyn y nod ‘J.R.’, efallai am John Richards o Lanrwst, un o wneuthurwyr telynau a thelynorion Cymreig blaenllaw ei ddydd.[[cite:" + _K + "vam]] Mor llwyr y gwnaeth y Cymry’r offeryn yn eiddo iddynt eu hunain nes i’r byd ei galw’n delyn Gymreig.",
    "Ei chwaraewr mwyaf yn y ddeunawfed ganrif oedd John Parry, y telynor dall, Parry Ddall, a aned ym Mryn Cynan ger Nefyn tua 1710. Daeth yn un o delynorion gorau’r deyrnas, gan ganu yn Llundain, Rhydychen, Caergrawnt a Dulyn, a bu’n delynor teulu i deulu Williams Wynn yn Wynnstay. Mewn print y bu ei rodd fwyaf i Gymru: Antient British Music yn 1742, a dau gasgliad arall yn 1761 a 1781 i’w ddilyn. Bu farw yn 1782, a chredir ei fod yn gorwedd ym mynwent Rhiwabon.[[cite:" + _K + "parry]]",
    "## Bardd y Brenin",
    "Ganed Edward Jones yn Henblas, Llandderfel, ym Meirionnydd, yn 1752, yn fab i delynor a gwneuthurwr telynau a ddysgodd ei blant i ganu offerynnau. Tua 1775 aeth i Lundain dan nawdd bonedd Cymreig, dysgodd y delyn i bobl o radd, a daeth yn delynor i Dywysog Cymru. Pan ddaeth y tywysog yn frenin, adwaenid Edward Jones fel Bardd y Brenin, a bu’n byw am bymtheng mlynedd ym Mhalas St James.[[cite:" + _K + "ej]]",
    "Nid anghofiodd erioed o ble y daeth. Rhoddodd fedalau yn eisteddfodau Corwen a’r Bala yn 1789, am y canu gorau gyda’r delyn a’r casgliad gorau o benillion, a beirniadodd y delyn yn eisteddfodau Caerfyrddin a Wrecsam. Casglodd ei Musical and Poetical Relicks of the Welsh Bards, a gyhoeddwyd gyntaf yn 1784, alawon Cymru ynghyd â hanes ei beirdd a’i hofferynnau, a chyhoeddodd ryw ugain llyfr o gerddoriaeth i gyd.[[cite:" + _K + "ej]] Drwy ei lyfrau cyrhaeddodd cerddoriaeth y delyn Gymreig bob parlwr ym Mhrydain.",
    "## Arglwyddes Llanofer a Thelynorion Gwent",
    "Yn y bedwaredd ganrif ar bymtheg cafodd y delyn deires ei hyrwyddwr mwyaf yn Augusta Hall, Arglwyddes Llanofer, Gwenynen Gwent. Canai’r delyn ei hun, ac adferodd yr hen arfer o gadw telynor teulu, gan gadw un yn Llys Llanofer yn Sir Fynwy: John Wood Jones yn gyntaf, o tua 1826, ac o 1844 Thomas Gruffydd.[[cite:" + _K + "llan]]",
    "!! person-lady-llanover",
    "Ganed Thomas Gruffydd yn Llangynidr yn Sir Frycheiniog yn 1815 a chollodd ei olwg yn blentyn, ond ni ddaliodd dim ef yn ôl. Dysgodd gan John Wood Jones, enillodd y delyn deires yn eisteddfod y Fenni 1836, a chanodd gerbron y Frenhines Victoria ym Mhalas Buckingham yn 1843. Yn 1867 bu’n westai i’r Comte de la Villemarqué yn Llydaw, a siaradai Gymraeg ac a roddodd iddo fodrwy wedi’i hysgythru. Treuliodd y rhan fwyaf o’i oes yn Llanofer, ac yno, yn y fynwent, y gorwedd.[[cite:" + _K + "gruf]]",
    "Gwnaeth Arglwyddes Llanofer y delyn deires yn offeryn swyddogol eisteddfodau’r Fenni, cynhaliodd gystadlaethau telyn yn Llanofer a mannau eraill, a rhoddodd wobrau am ganu’r delyn deires hyd ddiwedd ei hoes. Comisiynodd delynau yn rhoddion i delynorion ac i deuluoedd bonheddig; aeth un i’r Tywysog Albert yn 1843. Wedi ei marw cadwodd ei merch, Augusta Herbert o Lanarth, y gwaith i fynd, a chanodd ei Chôr Telynau Teires hi mewn eisteddfodau tua 1900.[[cite:" + _K + "llan]] Hi oedd biau’r delyn yn Amgueddfa Victoria ac Albert a’r nod ‘J.R.’ arni, a rhoddodd hi i’r genedl.[[cite:" + _K + "vam]]",
    "## Plant Abram Wood",
    "Ni wnaeth unrhyw deulu fwy i gadw’r delyn Gymreig yn fyw na theulu Wood, teulu Romani Abram Wood. Dywed y Bywgraffiadur Cymreig iddynt roi llinach ryfeddol o delynorion i Gymru am bron i ddwy ganrif. Ffidlwr oedd Abram ei hun; bu farw ar fin y ffordd ger Llwyngwril ym Meirionnydd a’i gladdu yn Llangelynnin ar 12 Tachwedd 1799. Cymerodd ei deulu’r delyn yng Nghymru, a’i thelynor cyntaf oedd Valentine Wood, a fu fyw o tua 1742 hyd 1818.[[cite:" + _K + "wood]]",
    "Daeth ei ddisgynyddion yn rhai o delynorion gorau’r wlad. Roedd John Wood Jones, a aned yn 1800, yn delynor yn Llanofer ac yn athro Thomas Gruffydd. Bu Jeremiah Wood Jones yn delynor i deulu Pryse Gogerddan, ger Aberystwyth, am un mlynedd ar ddeg a deugain.[[cite:" + _K + "wood," + _K + "gruf]]",
    "Y mwyaf ohonynt oedd John Roberts, Telynor Cymru, ŵyr William Wood drwy ei fam. Gwasanaethodd naw mlynedd a hanner yn y Ffiwsilwyr Cymreig Brenhinol, yna ymsefydlu yn y Drenewydd yn Sir Drefaldwyn. Enillodd y delyn deires yn eisteddfod y Fenni yn 1842 ac yng Nghaerdydd yn 1850, a chanodd gerbron brenhinoedd fwy nag unwaith. Dysgodd naw o’i blant i ganu’r delyn, y ffidil a’r ffliwt, ac yn 1889 canasant gyda’i gilydd gerbron y Frenhines Victoria ym Mhalé ym Meirionnydd. Rhoddodd gorsedd a gynhaliwyd ar lan Llyn Geirionydd iddo ei deitl, Telynor Cymru, a hyd ddiwedd ei oes siaradai Romani mor rhugl â’r Gymraeg a’r Saesneg.[[cite:" + _K + "jr]]",
    "## Nansi Richards a’r Delyn Heddiw",
    "Erbyn yr ugeinfed ganrif roedd y delyn deires yn mynd yn brin, ond roedd ganddi un hyrwyddwr mawr arall. Ganed Nansi Richards yn 1888 ar Fferm Penybont, Pen-y-bont-fawr, yn Sir Drefaldwyn. Enwai dri dylanwad mawr: ei thad, ei hathro telyn cyntaf, Tom Lloyd, Telynor Ceiriog, a’r teuluoedd Romani a arhosai am gyfnodau hir ar fferm ei theulu. Enillodd gystadleuaeth y delyn deires yn yr Eisteddfod Genedlaethol dair blynedd yn olynol, yn 1908, 1909 ac 1910.[[cite:" + _K + "nansi]]",
    "Yn 1911, wedi arwisgo Tywysog Cymru yng Nghaernarfon, canodd i’r teulu brenhinol ym Mhlas Machynlleth, ac o hynny ymlaen hi oedd y Delynores Frenhinol. Canodd i Lloyd George yn 10 Downing Street, teithiodd America yn 1923 a chael telyn aur yn Chicago, ac yn 1930 sefydlodd Gôr Telyn Eryri, a roddodd fwy na dwy fil o gyngherddau.[[cite:" + _K + "nansi]] Yn anad dim, dysgodd, a thrwy ei disgyblion aeth yr hen delyn Gymreig yn ddiogel i oes newydd.",
    "O’i blaen hi bu John Thomas, Cymro, yn Delynor Brenhinol i’r Frenhines Victoria o 1871, a chadwodd y teitl fel Telynor y Brenin hyd ei farw yn 1913. Yn 2000 adferodd Tywysog Cymru swydd y Telynor Swyddogol, i gefnogi doniau cerddorol Cymru ac i godi proffil y delyn. Y gyntaf i’w dal oedd Catrin Finch, o 2000 hyd 2004, a dilynodd eraill; yn 2019 aeth y swydd i Alis Huws o Sir Drefaldwyn, sir Nansi ei hun.[[cite:" + _K + "roy]] Yn 2024 penodwyd Mared Pugh-Evans yn Delynores y Brenin, ac ym mis Hydref 2026 perfformiodd yn y rôl honno yn agoriad seremonïol y seithfed Senedd.[[cite:rv8-lmn-harpist,rv8-royal-senedd2026]]",
    "Heddiw mae’r delyn ym mhobman yng Nghymru: yn yr eisteddfodau, lle mae plant yn cystadlu arni bob blwyddyn, yng nghanu cerdd dant corau ac unawdwyr, mewn capeli a neuaddau cyngerdd, ac yn nwylo chwaraewyr ifanc a’i gwnaeth yn sain y mae’r byd yn ei hadnabod. Hi yw llais cywiraf Cymru. Roedd yn neuadd brenhinoedd Hywel, hi oedd y rhodd na ddylai’r un bardd fyth ymadael â hi, ac ni thawodd unwaith erioed.",
    "## Darllen Rhagor",
    "Mae cyfreithiau’r delyn yn Welsh Medieval Law A. W. Wade-Evans (1909), a geiriau Gerallt yn ei Ddisgrifiad o Gymru, yn Saesneg Syr Richard Colt Hoare; mae’r ddau i’w darllen am ddim ar-lein. Mae Musical and Poetical Relicks of the Welsh Bards Edward Jones (1784) i’w ddarllen am ddim hefyd. Mae bywydau Wiliam Penllyn, John Parry, Edward Jones, Arglwyddes Llanofer, Thomas Gruffydd, John Roberts, teulu Wood a Nansi Richards i gyd yn y Bywgraffiadur Cymreig.",
]

STORY = dict(id="the-welsh-harp", era="revival", art="book", mins=11, figs={},
  people=["hywel-dda", "lady-llanover", "gerallt-gymro"],
  places=[],
  links=[("story-hywel.html", "Hywel Dda and his laws", "Hywel Dda a’i gyfreithiau"),
         ("laws.html", "The laws of Wales", "Cyfreithiau Cymru"),
         ("person-lady-llanover.html", "Lady Llanover", "Arglwyddes Llanofer"),
         ("story-eisteddfod.html", "The eisteddfod", "Yr eisteddfod"),
         ("symbols.html", "The symbols of Wales", "Symbolau Cymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="The national instrument of Wales, from the harp of the king and the chief of song in the laws of Hywel Dda and Gerald’s praise of Welsh harpers, through Robert ap Huw’s book and the triple harp, to Lady Llanover, the Wood family, Nansi Richards and the Royal Harpist today.",
  sumCy="Offeryn cenedlaethol Cymru, o delyn y brenin a’r pencerdd yng nghyfraith Hywel Dda a chlod Gerallt i delynorion Cymru, drwy lyfr Robert ap Huw a’r delyn deires, at Arglwyddes Llanofer, teulu Wood, Nansi Richards a’r Telynor Brenhinol heddiw.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "the-welsh-harp": dict(cy_slug="y-delyn", picture="c:Welsh Triple Harp MET DT267636.jpg",
        related=["eisteddfod", "hywel", "the-leek"],
        subjects=[], dwb=[],
        refs=[(_O, "A. W. Wade-Evans (ed. and trans.)", "Welsh Medieval Law", "Oxford, 1909",
               "The laws of Hywel Dda: the bard of the household, the chief of song and the value of the harps. Free to read.",
               "Cyfraith Hywel Dda: y bardd teulu, y pencerdd a gwerth y telynau. I’w ddarllen am ddim.", _LAW),
              (_O, "Gerald of Wales", "The Itinerary through Wales and the Description of Wales", "trans. Sir Richard Colt Hoare, Everyman, 1908",
               "The harp in every Welsh house, and the skill of the Welsh players. Free to read.",
               "Y delyn ym mhob tŷ Cymreig, a medr y chwaraewyr Cymreig. I’w ddarllen am ddim.", _GER),
              (_O, "Edward Jones", "Musical and Poetical Relicks of the Welsh Bards", "London, 1784",
               "Bardd y Brenin’s collection of Welsh airs, with the history of the bards and their instruments. Free to read.",
               "Casgliad Bardd y Brenin o alawon Cymreig, gyda hanes y beirdd a’u hofferynnau. I’w ddarllen am ddim.", _REL),
              (_W, "Dictionary of Welsh Biography", "Wood, family of Welsh Romani harpers", "online",
               "The family of Abram Wood and their two centuries of harpers.", "Teulu Abram Wood a’u dwy ganrif o delynorion.", _WOOD),
              (_W, "Nia Gwyn Evans", "Jones, Nansi Richards (‘Telynores Maldwyn’)", "Dictionary of Welsh Biography",
               "The life of the great triple harpist of the twentieth century.", "Bywyd telynores deires fawr yr ugeinfed ganrif.", _NANSI),
              (_W, "Victoria and Albert Museum", "Triple harp, about 1740, attributed to John Richards", "online",
               "A Welsh triple harp given by Lady Llanover.", "Telyn deires Gymreig a roddwyd gan Arglwyddes Llanofer.", _VAM)]),
}
