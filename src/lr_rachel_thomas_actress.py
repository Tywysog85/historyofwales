"""Rachel Thomas of Alltwen, the actress who played the Welsh Mam: a long read (story-rachel-thomas-actress.html,
/en/long-reads/rachel-thomas-actress, /cy/erthyglau/rachel-thomas-actores). For 10 February, her birthday.

Read for this page (no Wikipedia): Dictionary of Welsh Biography, Rachel Thomas (Gwenno Ffrancon, 2016), EN and CY, and Jack Jones; Tony Heath,
The Independent, 10 February 1995; Cadw, Paul Robeson’s Wales; The Arts Shelf; Comet Over Hollywood; Film Hub Wales (The Proud Valley, Blue Scar,
Tiger Bay, David); BFI Player (Blue Scar); Eye for Film (Valley of Song); Roath Local History Society (Minny Street); Amanda Wrigley on Under Milk
Wood; Aberystwyth University, Jamie Medhurst (Pobol y Cwm). Swansea University’s Robeson pages did not open today: used only through the note already on the site (pr-sw-proud).
Refused or gone, so left alone: Reelstreets, BBC Genome, ATV Today, Senedd petitions, BFI Screenonline (closed down).
Sources differ: The Independent calls the television How Green Was My Valley 1968 and the film of Under Milk Wood 1971; the Dictionary has 1960 and
1975-6, and 1972: the Dictionary is followed. The Dictionary has her in Uncle Vanya at Sheffield in 1994 with John Gregson, who died in 1975: the
year must be a slip, so the play is left out. The Independent prints her motto as ‘Nid da lla gellir gwell’: the proverb is ‘lle’.
"""
from lrkit import PD, SA2, SA3, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("rt-")
_DWB = "https://biography.wales/article/s10-THOM-RAC-1905"
_JJ = "https://biography.wales/article/s2-JONE-JAC-1884"
_IND = "https://www.independent.co.uk/news/people/obituaryrachel-thomas-1572351.html"
_CAD = "https://cadw.gov.wales/paul-robesons-wales"
_ART = "https://theartsshelf.com/2017/04/05/latest-review-the-proud-valley-blu-ray-studiocanal/"
_COM = "https://cometoverhollywood.com/2025/02/03/musical-monday-the-proud-valley-1940/"
_FPV = "https://filmhubwales.org/en/films/the-proud-valley/"
_FBS = "https://filmhubwales.org/en/films/blue-scar/"
_FTB = "https://filmhubwales.org/en/films/tiger-bay/"
_BFI = "https://player.bfi.org.uk/rentals/film/watch-blue-scar-1949-online"
_EFF = "https://www.eyeforfilm.co.uk/review/valley-of-song-1953-film-review-by-merlin-harries"
_ROA = "https://roathlocalhistorysociety.org/local-history/churches/"
_WRI = "https://publiclistenings.wordpress.com/2014-early-radio-features/undermilkwood/"
_ABE = "https://aber.ac.uk/en/news/archive/2024/10/title-276823-en.html"

FIGS = {
    "rachel-valley": fig("Pontardawe -panorama.jpg", "Adrianmiller85", SA3,
        "Pontardawe and the Swansea Valley. Rachel Thomas was born in the village of Alltwen, close by, and taught at Rhos School",
        "Pontardawe a Chwm Tawe. Ym mhentref yr Alltwen, gerllaw, y ganed Rachel Thomas, a bu’n dysgu yn Ysgol y Rhos", 720, 540),
    "rachel-robeson": fig("Paul Robeson by Karsh, 1941.jpg", "Yousuf Karsh", PD,
        "Paul Robeson, photographed by Yousuf Karsh in 1941. Rachel Thomas’s first film was made with him",
        "Paul Robeson, wedi’i dynnu gan Yousuf Karsh yn 1941. Gydag ef y gwnaeth Rachel Thomas ei ffilm gyntaf", 799, 1000),
    "rachel-llantrisant": fig("Llantrisant gateway to the Rhondda Valley.jpg", "Mick Lobb", SA2,
        "Llantrisant on its hill, one of the places where The Proud Valley was filmed in 1939",
        "Llantrisant ar ei bryn, un o’r lleoedd lle ffilmiwyd The Proud Valley yn 1939", 640, 480),
}

CITES = dict([
    _src("dwb", "Dictionary of Welsh Biography, Rachel Thomas", "Y Bywgraffiadur Cymreig, Rachel Thomas", "THOMAS, RACHEL (1905–1995), actress", "Gwenno Ffrancon, Dictionary of Welsh Biography, National Library of Wales, 2016", "Gwenno Ffrancon, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 2016",
         "Her whole life and work, written partly from her own papers.", "Ei holl fywyd a’i gwaith, wedi’i ysgrifennu’n rhannol o’i phapurau hi ei hun.", _DWB),
    _src("ind", "The Independent, 1995", "The Independent, 1995", "Obituary: Rachel Thomas", "Tony Heath, The Independent, 10 February 1995", "Tony Heath, The Independent, 10 Chwefror 1995",
         "The choice to stay in Wales, her last part, and her motto.", "Y dewis i aros yng Nghymru, ei rhan olaf, a’i harwyddair.", _IND),
    _src("jj", "Dictionary of Welsh Biography, Jack Jones", "Y Bywgraffiadur Cymreig, Jack Jones", "JONES, JACK (1884–1970), author and playwright", "Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "The miner from Merthyr who wrote the words of The Proud Valley.", "Y glöwr o Ferthyr a ysgrifennodd eiriau The Proud Valley.", _JJ),
    _src("cad", "Cadw", "Cadw", "Paul Robeson’s Wales", "Cadw", "Cadw",
         "Robeson and the miners, and where the film was made.", "Robeson a’r glowyr, a lle gwnaed y ffilm.", _CAD),
    _src("art", "The Arts Shelf, 2017", "The Arts Shelf, 2017", "The Proud Valley (Blu-ray)", "The Arts Shelf, 5 April 2017", "The Arts Shelf, 5 Ebrill 2017",
         "The filming of 1939, the war, and the new ending.", "Ffilmio 1939, y rhyfel, a’r diweddglo newydd.", _ART),
    _src("com", "Comet Over Hollywood, 2025", "Comet Over Hollywood, 2025", "Musical Monday: The Proud Valley (1940)", "Comet Over Hollywood, 3 February 2025", "Comet Over Hollywood, 3 Chwefror 2025",
         "The story of the film, and why Robeson agreed to make it.", "Stori’r ffilm, a pham y cytunodd Robeson i’w gwneud.", _COM),
    _src("fpv", "Film Hub Wales, The Proud Valley", "Canolfan Ffilm Cymru, The Proud Valley", "The Proud Valley", "Film Hub Wales, Made in Wales", "Canolfan Ffilm Cymru, Gwnaed yng Nghymru",
         "The cast, the makers and the date.", "Y cast, y gwneuthurwyr a’r dyddiad.", _FPV),
    _src("fbs", "Film Hub Wales, Blue Scar", "Canolfan Ffilm Cymru, Blue Scar", "Blue Scar", "Film Hub Wales, Made in Wales", "Canolfan Ffilm Cymru, Gwnaed yng Nghymru",
         "Jill Craigie’s film, with music by Grace Williams.", "Ffilm Jill Craigie, gyda cherddoriaeth gan Grace Williams.", _FBS),
    _src("ftb", "Film Hub Wales, Tiger Bay", "Canolfan Ffilm Cymru, Tiger Bay", "Tiger Bay", "Film Hub Wales, Made in Wales", "Canolfan Ffilm Cymru, Gwnaed yng Nghymru",
         "The film of 1959 with Hayley Mills.", "Ffilm 1959 gyda Hayley Mills.", _FTB),
    _src("fda", "Film Hub Wales, David", "Canolfan Ffilm Cymru, David", "David", "Film Hub Wales, Made in Wales", "Canolfan Ffilm Cymru, Gwnaed yng Nghymru",
         "The caretaker and old miner of Ammanford, filmed there by Paul Dickson.", "Gofalwr a hen löwr Rhydaman, a ffilmiwyd yno gan Paul Dickson.", "https://filmhubwales.org/en/films/david/"),
    _src("bfi", "BFI Player, Blue Scar", "BFI Player, Blue Scar", "Blue Scar", "British Film Institute, BFI Player", "British Film Institute, BFI Player",
         "‘Love, music, and coalmining in Abergwynfi’.", "Cariad, cerddoriaeth a glo yn Abergwynfi.", _BFI),
    _src("eff", "Eye for Film", "Eye for Film", "Valley of Song", "Merlin Harries, Eye for Film", "Merlin Harries, Eye for Film",
         "The quarrel in the choir at Cwmpant.", "Y ffrae yn y côr yng Nghwmpant.", _EFF),
    _src("roa", "Roath Local History Society", "Cymdeithas Hanes Lleol y Rhath", "Churches: Minny Street Welsh Independent church", "Roath Local History Society", "Cymdeithas Hanes Lleol y Rhath",
         "The chapel in the side streets of Cathays.", "Y capel yn strydoedd cefn Cathays.", _ROA),
    _src("wri", "Amanda Wrigley, 2014", "Amanda Wrigley, 2014", "Under Milk Wood (BBC Third Programme, 1954)", "Amanda Wrigley, University of Westminster, for In the Dark, 2014", "Amanda Wrigley, Prifysgol Westminster, i In the Dark, 2014",
         "The first broadcast, its cast from Wales and its welcome.", "Y darllediad cyntaf, ei gast o Gymru a’i groeso.", _WRI),
    _src("abe", "Aberystwyth University, 2024", "Prifysgol Aberystwyth, 2024", "Pobol y Cwm: BBC’s longest running TV soap celebrates 50 years on air", "Jamie Medhurst, Aberystwyth University, 16 October 2024", "Jamie Medhurst, Prifysgol Aberystwyth, 16 Hydref 2024",
         "How John Hefin and Gwenlyn Parry began the series in 1974, and its move to S4C in 1982.", "Sut y dechreuodd John Hefin a Gwenlyn Parry y gyfres yn 1974, a’i symud i S4C yn 1982.", _ABE),
])

TITLE = "Rachel Thomas: The Voice from Alltwen Who Became the Welsh Mam"
TITLE_CY = "Rachel Thomas, y Llais o’r Alltwen a Ddaeth yn Fam Gymreig"

P_EN = _own([
    "Towards the end of 1933 the BBC broadcast a service from a chapel in the back streets of Cardiff. A young woman got up and read from the Bible.[[dwb,roa]] She was not an actress. She was a member of the chapel, and she had been a teacher.[[dwb]]",
    "A good many people who heard it wanted to know who she was. It was the voice. The BBC sent for her.[[dwb]]",
    "Her name was Rachel Thomas, and she was from Alltwen in the Swansea Valley. She was on the radio the next year and in a film with Paul Robeson five years after that, and she did not stop acting for sixty years.[[dwb]]",
    "|| Born | Gwyn Street, Alltwen, 10 February 1905",
    "|| Work | Actress, on stage, radio, film and television, from 1934 to 1995",
    "|| Films | The Proud Valley, Blue Scar, David, Valley of Song, Tiger Bay, Under Milk Wood",
    "|| Television | Bella Davies in Pobol y Cwm",
    "|| Honours | OBE, 1968; the Gorsedd, 1990; BAFTA Cymru, 1991",
    "|| Died | Cardiff, 8 February 1995, two days before she was ninety",
    "## Gwyn Street",
    "Her mother was Emily Thomas, who was a maid. It was an aunt and uncle who brought Rachel up. Mary and David Roberts lived at 11 Gwyn Street, and David was a tinworker and a coal miner. They had four children of their own, and she grew up as one of them. Llewelyn was a merchant when he was a man. Richard was an alloy worker, and became a councillor and a magistrate. They never adopted her on paper, but she went by the name of Roberts until the day she was married.[[dwb]]",
    "!! rachel-valley",
    "When she was thirteen they moved to a farm, Tyle Coch, at Ynysymond, a little way down the valley.[[dwb]]",
    "-> town-pontardawe.html | Pontardawe and the Swansea Valley",
    "Alltwen gave Wales one of its great poets as well. Gwenallt grew up there, and he was six years older than Rachel. He made his name by turning the name of the village round.[[cite:f26a-dwb-gwenallt]] A generation later another actress came from Gwaun-Cae-Gurwen, a few miles to the north. She was Siân Phillips.[[cite:g56-nation-sphi90]] Gwenno Ffrancon, who wrote Rachel’s life for the Dictionary of Welsh Biography, has set the two actresses side by side in a study of the Welsh mother on the screen.[[dwb]]",
    "What Alltwen had was the chapel, the eisteddfod and the drama company. Rachel was in the Band of Hope. She was a keen competitor in the small eisteddfodau up and down the valley, and she acted for years with the local drama societies, where no one was paid for it.[[dwb]]",
    "She was clever, and she went on from the village school to the county school at Ystalyfera. She won a place at the training college in Swansea, to be a teacher. The family could not afford it, and she had to let it go.[[dwb]]",
    "She taught all the same. In those days a school could take on a teacher without a certificate, and she worked at the girls’ school at Abercerdin in Gilfach Goch. When Mary and David Roberts were both ill she came home to look after them, and taught at Rhos, near Pontardawe. They died in the same year, 1928.[[dwb]]",
    "## A Service on the Wireless",
    "In August 1931 she married Howell John Thomas, whom people called Hywel. He was a farmer’s son from Crai in Breconshire, and a teacher, and he became the first headmaster of Whitchurch School in Cardiff. They made their home in Rhiwbina. The house was called Tyle Coch, the same as the farm where she had lived as a girl.[[dwb]] They had one daughter, Delyth.[[dwb]]",
    "Her chapel was Minny Street. It is a church of the Welsh Independents, tucked away among the side streets of Cathays. Sixty-eight people from Ebenezer chapel had started it in 1884. They built a schoolroom first, and the chapel three years later, and the building was given a new look in 1904.[[roa]] Rachel was a faithful member there, and for a time a deacon.[[dwb]]",
    "So it was from Minny Street that the country first heard her, in the winter of 1933. Sam Jones was a producer with the BBC, and it was he who asked her to come in. In 1934 he put her in Y Practis, by Leyshon Williams. It was the first radio comedy that the BBC ever made in Cymraeg (Welsh).[[dwb]]",
    "After that there was plenty to do. When the National Eisteddfod came to Cardiff in 1938 she was in the play Land of My Fathers, by Jack Jones, put into Cymraeg and directed by Kitchener Davies. The next year she went on tour with it in English, with the Principality Players.[[dwb]]",
    "Jack Jones was a miner from Merthyr. He had gone down the pit with his father at twelve.[[jj]] He was writing something else that year, and it was a film.[[jj]]",
    "## The Proud Valley",
    "Paul Robeson had been turning down the big studios for two years. This one he took, because it let him play a real man, and not, as he put it, ‘the caricature he is always represented to be on the screen’.[[com]]",
    "He had been a friend of the Welsh miners for ten years, since he had met some of them singing in a London street.[[cad]] In the film he is David Goliath, a sailor who comes ashore at Cardiff and goes up the valleys to look for work.[[cad]] He hears a choir practising, and joins in from outside the window. The choirmaster is a miner called Dick Parry. He cannot believe his luck, and he takes the big man home to lodge.[[com,ind]]",
    "!! rachel-robeson",
    "Mrs Parry was Rachel Thomas. It was her first film, and she was thirty-four.[[dwb]] Edward Chapman played her husband.[[ind]] Jack Jones wrote the words, and gave himself a small part.[[jj]]",
    "-> person-paul-robeson.html | Paul Robeson, friend of the Welsh miners",
    "It has a line in it that people still quote. Some of the men do not want to work beside a man who is black. Dick Parry turns on them. ‘Damn and blast it, man,’ he says, ‘aren’t we all black down that pit?’[[ind,cad]] There is an eisteddfod in the film as well, and he sings ‘Deep River’ in it. To Robeson it was the most important of all his films.[[cite:pr-sw-proud]]",
    "They filmed at Llantrisant and Tonyrefail and in Cwm Darran, in 1939.[[cad,art]] They were still at work when war broke out in September, and they finished before the month was out. The pit in the story is closed, and the men walk to London to have it opened again. The ending that had been planned was thought too bold for a country at war, and they had to cut the film again and give it another.[[art,com]] The film came out in the spring of 1940.[[fpv]]",
    "!! rachel-llantrisant",
    "She played it simply, and it moved people.[[dwb]] Mrs Parry was a miner’s wife, one of the women who cared for everybody else before themselves and bore whatever came. The Welsh Mam was the symbol of the mining valleys, and in this film Rachel Thomas gave her a face. Other actresses who played such women afterwards had her to follow. When people in Wales, and in other countries too, thought of a Welsh mother, it was very often Rachel Thomas whom they saw.[[dwb]]",
    "## The Ship that did not Sail",
    "Then Hollywood wrote. John Ford was making How Green Was My Valley, from Richard Llewellyn’s book about a mining family, and Rachel Thomas was invited to play the mother.[[dwb]]",
    "She had to be in America for a screen test. But it was the beginning of the war, and there were German submarines in the Atlantic, and passenger ships were not free to cross. She could not go.[[dwb]] The film was made in 1941 without her. Years later there were people in Wales who would not have it. They were sure that they had seen her in it.[[ind]]",
    "She got her valley in the end. The BBC made the story for television in 1960, and she was the mother, Beth Morgan. In 1975 and 1976 they made it again, and she played a different part altogether, a sour and snobbish housekeeper.[[dwb]]",
    "She was never out of work after The Proud Valley.[[dwb]] In 1949 she was in Blue Scar. Jill Craigie wrote it and directed it, and shot it at Abergwynfi, at the top of the Afan valley, in the first years after the mines had been taken over by the nation.[[bfi,fbs]] Grace Williams of Barry wrote the music.[[fbs]] In 1950 she was in David, about a caretaker at Ammanford who had been a miner.[[dwb,fda]] Both times she was the brave Welsh Mam.[[dwb]]",
    "## Trouble in the Choir",
    "She could be funny as well, and there was one piece that let her show it. Choir Practice was a comedy for radio by Cliff Gordon, about a choir that cannot stop quarrelling. She was in it in 1946, when Ivor Novello played the conductor.[[dwb]]",
    "In 1949 they did it on television, from Alexandra Palace in London, with Stanley Baker and Donald Houston. It went out live. Nobody recorded it, and it is gone.[[dwb]]",
    "In 1953 it was made into a film, Valley of Song. A new conductor comes home to Cwmpant and gives a part to Mrs Davies. Mrs Lloyd has been the great singer of the place for years, and she has been passed over. So the Lloyds fall out with the Davieses, and nearly everybody in the village is one or the other. Meanwhile young Cliff Lloyd has fallen in love with Olwen Davies.[[eff]] Rachel Thomas was Mrs Lloyd, and The Independent called the film hilarious.[[ind,eff]] A girl named Rachel Roberts was in it, in her first film.[[eff]]",
    "In 1959 she was in Tiger Bay, which was filmed in Cardiff and Newport, with the young Hayley Mills.[[ftb]] By then she was on television often, in both languages. She was in Y Dieithryn by D. T. Davies in 1957, and in 1960 she was in After the Funeral, by Alun Owen, on ITV.[[dwb]]",
    "## Four Times to Llareggub",
    "Dylan Thomas died in 1953. On 25 January 1954 the BBC broadcast his play for voices, Under Milk Wood. Douglas Cleverdon was the producer. Everyone in it was Welsh, and Richard Burton was the First Voice.[[wri]] Rachel Thomas was one of the company.[[dwb]]",
    "It was a triumph, and it won the Prix Italia.[[wri]] She was back when Cleverdon did it again in 1963. She was in the film of 1972, with Burton and Elizabeth Taylor.[[dwb,ind]] And in 1987 George Martin, who had been the Beatles’ producer, made a recording of it, and there she was once more, in her eighties.[[dwb]]",
    "-> event-under-milk-wood.html | Under Milk Wood, the play for voices",
    "## Bella",
    "Howell Thomas died in 1964.[[dwb]] She stayed in Cardiff. She could have made a career in the West End, or in Hollywood, and she preferred to work in Wales.[[ind]] It suited her that the BBC in Cardiff was making more and more drama of its own.[[dwb]] People all over Britain saw her in Z Cars, in Dixon of Dock Green and in Dad’s Army.[[dwb]]",
    "In October 1974 the BBC tried something new. It was a serial in Cymraeg about the people of one village, Cwmderi, and John Hefin and Gwenlyn Parry had thought of it. It was called Pobol y Cwm, ‘People of the Valley’, and it was a success from the start.[[abe]]",
    "One of the places in the story was an old people’s home, Bryn Awelon, and Rachel Thomas moved in as Bella Davies. Bella sulked, and she bickered with the others, and thousands of people looked forward to it.[[dwb]] There was nothing of the patient Mrs Parry about her. Harriet Lewis was in it with her, and Charles Williams, and Islwyn Morris, and together they won it a firm place in the hearts of Wales.[[dwb]]",
    "When S4C went on the air in 1982 the series moved to it, and the viewers followed.[[abe]] It is still going, and no other soap opera on BBC television has lasted as long.[[dwb,abe]]",
    "She went on working with John Hefin. She was in his Bus to Bosworth in 1976, and in Off to Philadelphia in the Morning, about Joseph Parry of Merthyr, and in The Life and Times of David Lloyd George in 1981.[[dwb]] In 1976 she was on the stage in Vienna, in Gaslight, and two years later she was in London in Pygmalion.[[dwb]]",
    "## Rachel o’r Allt",
    "She was made an OBE in 1968.[[dwb]] In 1990, when the National Eisteddfod came to the Rhymney valley, she was given the white robe of the Gorsedd, which is its highest. Everyone who joins the Gorsedd takes a name. She could have had any that she liked. She chose Rachel o’r Allt, Rachel from Alltwen.[[dwb]]",
    "BAFTA Cymru gave her its award for a lifetime’s work the year after. The college of music and drama in Cardiff made her a Fellow in 1993, and that year BBC Wales told her story in a film of its own, The Time of My Life.[[dwb]]",
    "She had a motto, and it is an old Welsh proverb. ‘Nid da lle gellir gwell’: it is not good if it could be better.[[ind]] She lived by it. In January 1995 there was a new television play, Whistling By, and in it was an old woman who kept a farm. It was Rachel Thomas, a few weeks short of ninety. The Independent thought that she was superb.[[ind]]",
    "She had a fall at home, and she died in hospital in Cardiff on 8 February.[[dwb]] It was the Wednesday, and her birthday was on the Friday.[[dwb,ind]] The University at Swansea had offered her a Fellowship and she had not had time to receive it.[[dwb]] It was in Swansea that she had won a place as a girl, and had not had the money to take it up.[[dwb]]",
    "They held her funeral at Minny Street.[[dwb]] It was there that she had stood up to read from the Bible sixty-one years before, and somebody at the BBC had asked whose voice it was. By then all Wales could have told them. For sixty years she had been its mothers and its grandmothers, on the stage and the screen and over the air, in Cymraeg and in English. She had come from Gwyn Street in Alltwen, and when she was given the choice of any name in the world, she took the name of Alltwen.[[dwb]]",
])

P_CY = _own([
    "Tua diwedd 1933 darlledodd y BBC oedfa o gapel yn strydoedd cefn Caerdydd. Cododd gwraig ifanc a darllen o’r Beibl.[[dwb,roa]] Nid actores oedd hi. Aelod o’r capel ydoedd, a buasai’n athrawes.[[dwb]]",
    "Roedd llawer o’r rhai a’i clywodd am wybod pwy oedd hi. Y llais oedd yn gyfrifol. Anfonodd y BBC amdani.[[dwb]]",
    "Rachel Thomas oedd ei henw, ac o’r Alltwen yng Nghwm Tawe y dôi. Roedd ar y radio y flwyddyn wedyn ac mewn ffilm gyda Paul Robeson bum mlynedd ar ôl hynny, ac ni pheidiodd ag actio am drigain mlynedd.[[dwb]]",
    "|| Ganed | Gwyn Street, yr Alltwen, 10 Chwefror 1905",
    "|| Gwaith | Actores, ar lwyfan, radio, ffilm a theledu, o 1934 i 1995",
    "|| Ffilmiau | The Proud Valley, Blue Scar, David, Valley of Song, Tiger Bay, Under Milk Wood",
    "|| Teledu | Bella Davies yn Pobol y Cwm",
    "|| Anrhydeddau | OBE, 1968; yr Orsedd, 1990; BAFTA Cymru, 1991",
    "|| Bu farw | Caerdydd, 8 Chwefror 1995, ddeuddydd cyn ei phen-blwydd yn naw deg",
    "## Gwyn Street",
    "Emily Thomas oedd ei mam, a morwyn oedd hi. Modryb ac ewythr a fagodd Rachel. Yn 11 Gwyn Street y trigai Mary a David Roberts, a gweithiwr tun a glöwr oedd David. Roedd ganddynt bedwar o blant eu hunain, ac fel un ohonynt y tyfodd hithau. Masnachwr oedd Llewelyn yn ddyn. Gweithiwr aloi oedd Richard, a daeth yn gynghorydd ac yn ynad heddwch. Ni chafodd ei mabwysiadu ar bapur, ond wrth yr enw Roberts yr adwaenid hi hyd ddydd ei phriodas.[[dwb]]",
    "!! rachel-valley",
    "Pan oedd yn dair ar ddeg symudasant i fferm, Tyle Coch, yn Ynysymond, ychydig yn is i lawr y cwm.[[dwb]]",
    "-> town-pontardawe.html | Pontardawe a Chwm Tawe",
    "Rhoddodd yr Alltwen un o’i beirdd mawr i Gymru hefyd. Yno y magwyd Gwenallt, a oedd chwe blynedd yn hŷn na Rachel. Drwy droi enw’r pentref o chwith y gwnaeth ei enw barddol.[[cite:f26a-dwb-gwenallt]] Genhedlaeth yn ddiweddarach daeth actores arall o Waun-Cae-Gurwen, ychydig filltiroedd i’r gogledd. Siân Phillips oedd honno.[[cite:g56-nation-sphi90]] Mae Gwenno Ffrancon, a ysgrifennodd hanes Rachel i’r Bywgraffiadur Cymreig, wedi gosod y ddwy actores ochr yn ochr mewn astudiaeth o’r fam Gymreig ar y sgrin.[[dwb]]",
    "Yr hyn oedd gan yr Alltwen oedd y capel, yr eisteddfod a’r cwmni drama. Roedd Rachel yn y Band of Hope. Roedd yn gystadleuydd brwd yn yr eisteddfodau bach i fyny ac i lawr y cwm, a bu’n actio am flynyddoedd gyda’r cymdeithasau drama lleol, lle na châi neb dâl am actio.[[dwb]]",
    "Merch alluog oedd hi, ac aeth o ysgol y pentref i’r ysgol sir yn Ystalyfera. Enillodd le yn y coleg hyfforddi yn Abertawe, i fod yn athrawes. Ni allai’r teulu fforddio hynny, a bu raid iddi ildio’r lle.[[dwb]]",
    "Dysgu a wnaeth er hynny. Yn y dyddiau hynny gallai ysgol gymryd athrawes heb dystysgrif, a gweithiodd yn ysgol ferched Abercerdin yn y Gilfach Goch. Pan oedd Mary a David Roberts ill dau’n wael daeth adref i ofalu amdanynt, a dysgu yn y Rhos, ger Pontardawe. Buont farw yn yr un flwyddyn, 1928.[[dwb]]",
    "## Oedfa ar y Weirles",
    "Ym mis Awst 1931 priododd Howell John Thomas, Hywel i’w gydnabod. Mab fferm o’r Crai yn Sir Frycheiniog oedd ef, ac athro, a daeth yn brifathro cyntaf Ysgol yr Eglwys Newydd yng Nghaerdydd. Yn Rhiwbeina y gwnaethant eu cartref. Tyle Coch oedd enw’r tŷ, yr un enw â’r fferm lle bu’n byw yn ferch.[[dwb]] Cawsant un ferch, Delyth.[[dwb]]",
    "Minny Street oedd ei chapel. Eglwys yr Annibynwyr Cymraeg yw honno, o’r golwg ymhlith strydoedd cefn Cathays. Wyth a thrigain o bobl o gapel Ebeneser a’i cychwynnodd yn 1884. Codasant ysgoldy yn gyntaf, a’r capel dair blynedd wedyn, a rhoddwyd gwedd newydd arno yn 1904.[[roa]] Roedd Rachel yn aelod ffyddlon yno, ac am gyfnod yn ddiacon.[[dwb]]",
    "O Minny Street felly y clywodd y wlad hi gyntaf, yng ngaeaf 1933. Cynhyrchydd gyda’r BBC oedd Sam Jones, ac ef a ofynnodd iddi ddod i mewn. Yn 1934 rhoddodd ran iddi yn Y Practis, gan Leyshon Williams. Hon oedd y gomedi radio gyntaf i’r BBC ei gwneud yn Gymraeg.[[dwb]]",
    "Roedd digon i’w wneud wedyn. Pan ddaeth yr Eisteddfod Genedlaethol i Gaerdydd yn 1938 roedd yn y ddrama Land of My Fathers, gan Jack Jones, wedi’i throi i’r Gymraeg a’i chyfarwyddo gan Kitchener Davies. Y flwyddyn wedyn aeth ar daith â hi yn Saesneg, gyda’r Principality Players.[[dwb]]",
    "Glöwr o Ferthyr oedd Jack Jones. Aethai i’r pwll gyda’i dad yn ddeuddeg oed.[[jj]] Roedd yn ysgrifennu rhywbeth arall y flwyddyn honno, a ffilm oedd hwnnw.[[jj]]",
    "## The Proud Valley",
    "Am ddwy flynedd bu Paul Robeson yn gwrthod y stiwdios mawr. Derbyniodd hon am ei bod yn gadael iddo chwarae dyn go iawn, ac nid y gwawdlun ohono a welid bob amser ar y sgrin.[[com]]",
    "Buasai’n gyfaill i lowyr Cymru ers deng mlynedd, er pan gyfarfu â rhai ohonynt yn canu ar stryd yn Llundain.[[cad]] Yn y ffilm, David Goliath ydyw, morwr sy’n dod i’r lan yng Nghaerdydd ac yn mynd i’r cymoedd i chwilio am waith.[[cad]] Clyw gôr yn ymarfer, ac ymuna â hwy o’r tu allan i’r ffenestr. Glöwr o’r enw Dick Parry yw’r arweinydd. Ni all hwnnw gredu ei lwc, ac â â’r dyn mawr adref i letya.[[com,ind]]",
    "!! rachel-robeson",
    "Rachel Thomas oedd Mrs Parry. Hon oedd ei ffilm gyntaf, a phedair ar ddeg ar hugain oedd hi.[[dwb]] Edward Chapman a chwaraeai ei gŵr.[[ind]] Jack Jones a ysgrifennodd y geiriau, a rhoi rhan fach iddo’i hun.[[jj]]",
    "-> person-paul-robeson.html | Paul Robeson, cyfaill glowyr Cymru",
    "Mae ynddi linell y mae pobl yn ei dyfynnu o hyd. Nid yw rhai o’r dynion am weithio wrth ochr dyn du. Try Dick Parry arnynt. Onid ydym i gyd yn ddu i lawr yn y pwll yna, meddai.[[ind,cad]] Mae eisteddfod yn y ffilm hefyd, ac yno mae Robeson yn canu ‘Deep River’. Hon, yn ei olwg ef, oedd y bwysicaf o’i holl ffilmiau.[[cite:pr-sw-proud]]",
    "Yn Llantrisant a Thonyrefail ac yng Nghwm Darran y buont yn ffilmio, yn 1939.[[cad,art]] Roeddent wrthi o hyd pan dorrodd y rhyfel ym mis Medi, a gorffennwyd cyn diwedd y mis. Mae’r pwll yn y stori ar gau, a’r dynion yn cerdded i Lundain i gael ei ailagor. Barnwyd bod y diweddglo a fwriadwyd yn rhy feiddgar i wlad mewn rhyfel, a bu raid ail-dorri’r ffilm a rhoi un arall iddi.[[art,com]] Daeth y ffilm allan yng ngwanwyn 1940.[[fpv]]",
    "!! rachel-llantrisant",
    "Yn syml y chwaraeodd hi’r rhan, a chyffyrddodd â phobl.[[dwb]] Gwraig i löwr oedd Mrs Parry, un o’r gwragedd a ofalai am bawb arall cyn gofalu amdanynt eu hunain ac a ddygai beth bynnag a ddôi. Y Fam Gymreig oedd symbol y cymoedd glo, ac yn y ffilm hon rhoddodd Rachel Thomas wyneb iddi. Hi oedd gan yr actoresau eraill a chwaraeodd wragedd felly wedyn i’w dilyn. Pan feddyliai pobl yng Nghymru, ac mewn gwledydd eraill hefyd, am fam Gymreig, Rachel Thomas a welent yn aml iawn.[[dwb]]",
    "## Y Llong na Hwyliodd",
    "Yna ysgrifennodd Hollywood. Roedd John Ford yn gwneud How Green Was My Valley, o lyfr Richard Llewellyn am deulu o lowyr, a gwahoddwyd Rachel Thomas i chwarae’r fam.[[dwb]]",
    "Roedd yn rhaid iddi fod yn America i gael prawf sgrin. Ond dechrau’r rhyfel oedd hi, ac roedd llongau tanfor yr Almaen ym Môr Iwerydd, ac nid oedd llongau teithwyr yn rhydd i groesi. Ni allai fynd.[[dwb]] Gwnaed y ffilm yn 1941 hebddi. Flynyddoedd wedyn roedd pobl yng Nghymru na fynnent mo hynny. Roeddent yn siŵr eu bod wedi’i gweld ynddi.[[ind]]",
    "Cafodd ei chwm yn y diwedd. Gwnaeth y BBC y stori i’r teledu yn 1960, a hi oedd y fam, Beth Morgan. Yn 1975 a 1976 fe’i gwnaed eto, a chwaraeodd ran wahanol yn llwyr, howscipar sur a snobyddlyd.[[dwb]]",
    "Ni fu erioed yn brin o waith ar ôl The Proud Valley.[[dwb]] Yn 1949 roedd yn Blue Scar. Jill Craigie a’i hysgrifennodd ac a’i cyfarwyddodd, a’i saethu yn Abergwynfi, ym mhen uchaf Cwm Afan, yn y blynyddoedd cyntaf wedi i’r pyllau ddod yn eiddo i’r genedl.[[bfi,fbs]] Grace Williams o’r Barri a gyfansoddodd y gerddoriaeth.[[fbs]] Yn 1950 roedd yn David, am ofalwr yn Rhydaman a fuasai’n löwr.[[dwb,fda]] Y Fam Gymreig ddewr oedd hi y ddau dro.[[dwb]]",
    "## Helynt yn y Côr",
    "Gallai fod yn ddoniol hefyd, ac roedd un darn a adawai iddi ddangos hynny. Comedi radio gan Cliff Gordon oedd Choir Practice, am gôr na all beidio â chweryla. Roedd hi ynddi yn 1946, pan chwaraeodd Ivor Novello ran yr arweinydd.[[dwb]]",
    "Yn 1949 gwnaed hi ar y teledu, o Alexandra Palace yn Llundain, gyda Stanley Baker a Donald Houston. Aeth allan yn fyw. Ni recordiodd neb hi, ac mae wedi mynd.[[dwb]]",
    "Yn 1953 gwnaed hi’n ffilm, Valley of Song. Daw arweinydd newydd adref i Gwmpant a rhoi rhan i Mrs Davies. Mrs Lloyd fu cantores fawr y lle ers blynyddoedd, ac aed heibio iddi. Felly mae’r teulu Lloyd yn ffraeo â’r teulu Davies, ac mae bron pawb yn y pentref yn perthyn i’r naill neu’r llall. Yn y cyfamser mae Cliff Lloyd ifanc wedi syrthio mewn cariad ag Olwen Davies.[[eff]] Rachel Thomas oedd Mrs Lloyd, a galwodd The Independent y ffilm yn hynod o ddigrif.[[ind,eff]] Roedd merch o’r enw Rachel Roberts ynddi, yn ei ffilm gyntaf.[[eff]]",
    "Yn 1959 roedd yn Tiger Bay, a ffilmiwyd yng Nghaerdydd a Chasnewydd, gyda Hayley Mills ifanc.[[ftb]] Roedd hi’n aml ar y teledu erbyn hynny, yn y ddwy iaith. Roedd yn Y Dieithryn gan D. T. Davies yn 1957, ac yn 1960 yn After the Funeral, gan Alun Owen, ar ITV.[[dwb]]",
    "## Bedair Gwaith i Llareggub",
    "Bu farw Dylan Thomas yn 1953. Ar 25 Ionawr 1954 darlledodd y BBC ei ddrama i leisiau, Under Milk Wood. Douglas Cleverdon oedd y cynhyrchydd. Cymry oedd pawb ynddi, a Richard Burton oedd y Llais Cyntaf.[[wri]] Roedd Rachel Thomas yn un o’r cwmni.[[dwb]]",
    "Bu’n llwyddiant ysgubol, ac enillodd y Prix Italia.[[wri]] Roedd hi yno eto pan wnaeth Cleverdon hi yr eildro yn 1963. Roedd yn ffilm 1972, gyda Burton ac Elizabeth Taylor.[[dwb,ind]] Ac yn 1987 gwnaeth George Martin, a fuasai’n gynhyrchydd y Beatles, recordiad ohoni, a dyna lle roedd hi unwaith yn rhagor, a hithau yn ei hwythdegau.[[dwb]]",
    "-> event-under-milk-wood.html | Under Milk Wood, y ddrama i leisiau",
    "## Bella",
    "Bu farw Howell Thomas yn 1964.[[dwb]] Arhosodd hi yng Nghaerdydd. Gallai fod wedi gwneud gyrfa yn y West End, neu yn Hollywood, a gweithio yng Nghymru oedd orau ganddi.[[ind]] Roedd yn ei siwtio bod y BBC yng Nghaerdydd yn gwneud mwy a mwy o’i ddramâu ei hun.[[dwb]] Gwelodd pobl ledled Prydain hi yn Z Cars, yn Dixon of Dock Green ac yn Dad’s Army.[[dwb]]",
    "Ym mis Hydref 1974 rhoddodd y BBC gynnig ar rywbeth newydd. Cyfres yn Gymraeg oedd hi am bobl un pentref, Cwmderi, a John Hefin a Gwenlyn Parry a feddyliodd amdani. Ei henw oedd Pobol y Cwm, a bu’n llwyddiant o’r dechrau.[[abe]]",
    "Un o’r lleoedd yn y stori oedd cartref henoed Bryn Awelon, a symudodd Rachel Thomas i mewn fel Bella Davies. Pwdu a wnâi Bella, a chweryla â’r lleill, ac edrychai miloedd o bobl ymlaen at hynny.[[dwb]] Nid oedd dim o amynedd Mrs Parry yn perthyn iddi. Roedd Harriet Lewis ynddi gyda hi, a Charles Williams, ac Islwyn Morris, a rhyngddynt enillasant le cadarn iddi yng nghalonnau pobl Cymru.[[dwb]]",
    "Pan ddaeth S4C ar yr awyr yn 1982 symudodd y gyfres iddi, a’r gwylwyr i’w chanlyn.[[abe]] Mae’n mynd o hyd, ac ni pharhaodd yr un opera sebon arall ar deledu’r BBC cyhyd.[[dwb,abe]]",
    "Daliodd i weithio gyda John Hefin. Roedd yn ei Bus to Bosworth yn 1976, ac yn Off to Philadelphia in the Morning, am Joseph Parry o Ferthyr, ac yn The Life and Times of David Lloyd George yn 1981.[[dwb]] Yn 1976 roedd ar lwyfan yn Fienna, yn Gaslight, a dwy flynedd wedyn roedd yn Llundain yn Pygmalion.[[dwb]]",
    "## Rachel o’r Allt",
    "Cafodd yr OBE yn 1968.[[dwb]] Yn 1990, pan ddaeth yr Eisteddfod Genedlaethol i Gwm Rhymni, rhoddwyd iddi wisg wen yr Orsedd, yr uchaf sydd ganddi. Mae pawb sy’n ymuno â’r Orsedd yn cymryd enw. Gallai fod wedi cael unrhyw un a fynnai. Rachel o’r Allt a ddewisodd.[[dwb]]",
    "Rhoddodd BAFTA Cymru ei wobr am waith oes iddi y flwyddyn wedyn. Gwnaeth y coleg cerdd a drama yng Nghaerdydd hi’n Gymrawd yn 1993, a’r flwyddyn honno adroddodd BBC Cymru ei hanes mewn ffilm, The Time of My Life.[[dwb]]",
    "Roedd ganddi arwyddair, a hen ddihareb Gymraeg ydyw: ‘Nid da lle gellir gwell’.[[ind]] Bu fyw yn ôl y geiriau. Ym mis Ionawr 1995 roedd drama deledu newydd, Whistling By, ac ynddi hen wraig a gadwai fferm. Rachel Thomas oedd honno, ychydig wythnosau’n brin o naw deg. Roedd hi’n wych, ym marn The Independent.[[ind]]",
    "Cafodd gwymp gartref, a bu farw mewn ysbyty yng Nghaerdydd ar 8 Chwefror.[[dwb]] Dydd Mercher oedd hi, ac ar y dydd Gwener yr oedd ei phen-blwydd.[[dwb,ind]] Roedd y Brifysgol yn Abertawe wedi cynnig Cymrodoriaeth iddi ac ni chawsai amser i’w derbyn.[[dwb]] Yn Abertawe yr enillasai le yn ferch ifanc, heb fod ganddi’r arian i’w gymryd.[[dwb]]",
    "Yn Minny Street y cynhaliwyd ei hangladd.[[dwb]] Yno y cododd i ddarllen o’r Beibl un mlynedd a thrigain ynghynt, a rhywun yn y BBC yn holi llais pwy ydoedd. Erbyn hynny gallai Cymru gyfan fod wedi dweud wrthynt. Am drigain mlynedd bu’n famau ac yn neiniau iddi, ar lwyfan ac ar sgrin a thros yr awyr, yn Gymraeg ac yn Saesneg. O Gwyn Street yn yr Alltwen y daethai, a phan gafodd ddewis unrhyw enw yn y byd, enw’r Alltwen a gymerodd.[[dwb]]",
])

STORY = dict(id="rachel-thomas-actress", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-doris-hare-bargoed.html", "Doris Hare of Bargoed", "Doris Hare o Fargod"),
         ("person-paul-robeson.html", "Paul Robeson", "Paul Robeson"), ("event-under-milk-wood.html", "Under Milk Wood", "Under Milk Wood")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In 1933 a young woman from Alltwen read from the Bible in a chapel service on the radio, and people wanted to know whose voice it was. Rachel Thomas went on to film with Paul Robeson, to be the Welsh Mam of the screen, and to be Bella in Pobol y Cwm.",
  sumCy="Yn 1933 darllenodd gwraig ifanc o’r Alltwen o’r Beibl mewn oedfa ar y radio, ac roedd pobl am wybod llais pwy ydoedd. Aeth Rachel Thomas ymlaen i ffilmio gyda Paul Robeson, i fod yn Fam Gymreig y sgrin, ac i fod yn Bella yn Pobol y Cwm.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"rachel-thomas-actress": dict(cy_slug="rachel-thomas-actores", picture="c:Pontardawe -panorama.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Gwenno Ffrancon", "THOMAS, RACHEL (1905–1995), actress", "Dictionary of Welsh Biography, 2016",
       "The fullest account of her life.", "Yr hanes llawnaf o’i bywyd.", _DWB),
      (_O, "Tony Heath", "Obituary: Rachel Thomas", "The Independent, 10 February 1995",
       "Written on what would have been her ninetieth birthday.", "Fe’i cyhoeddwyd ar y diwrnod y buasai’n naw deg.", _IND),
      (_O, "Cadw", "Paul Robeson’s Wales", "cadw.gov.wales",
       "The Proud Valley and the miners.", "The Proud Valley a’r glowyr.", _CAD),
      (_O, "Film Hub Wales", "Blue Scar", "filmhubwales.org",
       "Jill Craigie’s film of 1949.", "Ffilm Jill Craigie o 1949.", _FBS),
      (_O, "Amanda Wrigley", "Under Milk Wood (BBC Third Programme, 1954)", "In the Dark, 2014",
       "The first broadcast.", "Y darllediad cyntaf.", _WRI),
      (_O, "Roath Local History Society", "Churches", "roathlocalhistorysociety.org",
       "Minny Street chapel.", "Capel Minny Street.", _ROA),
    ])}
