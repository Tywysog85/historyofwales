"""Agatha Christie's Welsh links: a long read (story-agatha-christie-wales.html, /en/long-reads/agatha-christie-wales,
/cy/erthyglau/agatha-christie-cymru). For 12 January 2027, the day she died in 1976.

Living people: Mathew Prichard's public work only (the trust, the Arts Council, the museum) and what he has said himself in print.
Read for this page (no Wikipedia): agathachristie.com (life, Endless Night, Agatha Christie's Witches, Why Didn't They Ask Evans?, The Mousetrap,
Black Coffee, The Case of the Caretaker); The Secret Adversary and The Mysterious Affair at Styles (Project Gutenberg); Glamorgan Cricket Archives;
London Remembers; Senedd Record; Welsh National Theatre; Five Books; Babylon Wales; Janet Redler Travel; Welsh Icons with Lewis's dictionary, 1849;
The Agatha Christie Challenge; Find That Location; TheTVDB; History News Network (BBC News, 2014). Museum Wales and wno.org.uk could not be opened and are not used.
"""
from lrkit import SA2, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-acw-")
_AC = "https://www.agathachristie.com/"
_ABOUT = _AC + "about-christie"
_END = _AC + "stories/endless-night"
_WIT = _AC + "en/news/2019/agatha-christies-witches"
_EVA = _AC + "stories/why-didnt-they-ask-evans"
_MT = _AC + "stories/the-mousetrap"
_BC = _AC + "stories/black-coffee"
_CARE = _AC + "stories/the-case-of-the-caretaker"
_SAD = _AC + "stories/the-secret-adversary"
_SA = "https://www.gutenberg.org/ebooks/1155"
_STY = "https://www.gutenberg.org/ebooks/863"
_CRI = "https://glamorgancricketarchives.com/hubert-prichard/"
_LR = "https://londonremembers.com/subjects/15082"
_SEN = "https://record.assembly.wales/Plenary/13050"
_WNT = "https://www.welshnationaltheatre.com/principal-funding-announcement"
_T30 = "https://colwinston.org.uk/30th-anniversary-fund/"
_FB = "https://fivebooks.com/best-books/agatha-christie-mathew-prichard/"
_BAB = "http://babylonwales.blogspot.com/2010/01/agatha-christie-and-her-welsh-grandson.html"
_EXH = "https://www.janetredlertravelandtourism.co.uk/news/new-agatha-christie-exhibition-opens-cardiff/"
_ICO = "https://www.welshicons.org/wici/html/colwinston.php"
_HNN = "https://hnn.us/article/154879"
_CHA = "https://therealchrisparkle.com/2021/09/16/the-agatha-christie-challenge-endless-night-1967/"
_FTL = "https://findthatlocation.com/blog/why-didnt-they-ask-evans-filming-locations-swansea-to-surrey"
_TV = "https://thetvdb.com/people/257420"

FIGS = {
    "acw-cowbridge": fig("Cowbridge High Street.jpg", "Tony Hodge", SA2,
        "The High Street of Cowbridge, the market town three miles from Colwinston",
        "Stryd Fawr y Bont-faen, y dref farchnad dair milltir o Dregolwyn", 640, 431),
    "acw-holyhead": fig("Holyhead - 2024-06-15 04.jpg", "瑞丽江的河水", SA4,
        "Holyhead and its harbour from Holyhead Mountain: the boat train and the cliffs of The Secret Adversary",
        "Caergybi a’i harbwr o Fynydd Twr: trên y llongau a chlogwyni The Secret Adversary", 4032, 2268),
    "acw-centre": fig("Wales Millennium Centre, Cardiff Bay.jpg", "The wub", SA4,
        "The Wales Millennium Centre in Cardiff Bay, one of the places helped by The Mousetrap’s money",
        "Canolfan Mileniwm Cymru ym Mae Caerdydd, un o’r lleoedd a gafodd gymorth arian The Mousetrap", 3535, 1988),
}

CITES = dict([
    _src("about", "agathachristie.com, her life", "agathachristie.com, ei bywyd", "About Agatha Christie", "Agatha Christie Limited", "Agatha Christie Limited",
         "Torquay, the dispensary, the marriages, Rosalind and Hubert, the baby, the plays, and her death on 12 January 1976.", "Torquay, y fferyllfa, y priodasau, Rosalind a Hubert, y baban, y dramâu, a’i marw ar 12 Ionawr 1976.", _ABOUT),
    _src("end", "agathachristie.com, Endless Night", "agathachristie.com, Endless Night", "Endless Night", "Agatha Christie Limited", "Agatha Christie Limited",
         "The dedication, the field on the Welsh moors, the six weeks, and ‘my own favourite at present’.", "Y cyflwyniad, y cae ar rostir Cymru, y chwe wythnos, a’i ffefryn ar y pryd.", _END),
    _src("wit", "agathachristie.com, Christie’s Witches", "agathachristie.com, Gwrachod Christie", "Agatha Christie’s Witches", "Agatha Christie Limited, 2019", "Agatha Christie Limited, 2019",
         "The idea came from her grandson’s other grandmother, who told her the Welsh story.", "Gan fam-gu arall ei hŵyr y daeth y syniad; hi a adroddodd y stori o Gymru.", _WIT),
    _src("eva", "agathachristie.com, Why Didn’t They Ask Evans?", "agathachristie.com, Why Didn’t They Ask Evans?", "Why Didn’t They Ask Evans?", "Agatha Christie Limited", "Agatha Christie Limited",
         "The golf ball, the cliff and the last words; September 1934.", "Y bêl golff, y clogwyn a’r geiriau olaf; Medi 1934.", _EVA),
    _src("mt", "agathachristie.com, The Mousetrap", "agathachristie.com, The Mousetrap", "The Mousetrap", "Agatha Christie Limited", "Agatha Christie Limited",
         "The birthday present, and the bicycle he had hoped for.", "Yr anrheg pen-blwydd, a’r beic y gobeithiai amdano.", _MT),
    _src("bc", "agathachristie.com, Black Coffee", "agathachristie.com, Black Coffee", "Black Coffee", "Agatha Christie Limited", "Agatha Christie Limited",
         "Her first play, put on in 1930.", "Ei drama gyntaf, a lwyfannwyd yn 1930.", _BC),
    _src("care", "agathachristie.com, The Case of the Caretaker", "agathachristie.com, The Case of the Caretaker", "The Case of the Caretaker", "Agatha Christie Limited", "Agatha Christie Limited",
         "The Miss Marple story that shares its plot with Endless Night.", "Y stori am Miss Marple sy’n rhannu ei phlot ag Endless Night.", _CARE),
    _src("sad", "agathachristie.com, The Secret Adversary", "agathachristie.com, The Secret Adversary", "The Secret Adversary", "Agatha Christie Limited", "Agatha Christie Limited",
         "Her second novel, 1922, and the dedication to people with dull lives.", "Ei hail nofel, 1922, a’r cyflwyniad i bobl â bywydau undonog.", _SAD),
    _src("sa", "The Secret Adversary, 1922", "The Secret Adversary, 1922", "The Secret Adversary", "Agatha Christie, 1922, chapters 9, 19 and 20", "Agatha Christie, 1922, penodau 9, 19 ac 20",
         "Jane Finn at Holyhead, the road to Trearddur Bay, and the Parsonage at Llanelli.", "Jane Finn yng Nghaergybi, y ffordd i Fae Trearddur, a’r Parsonage yn Llanelli.", _SA),
    _src("sty", "The Mysterious Affair at Styles", "The Mysterious Affair at Styles", "The Mysterious Affair at Styles", "Agatha Christie, 1920", "Agatha Christie, 1920",
         "Lawrence Cavendish was staying in Wales.", "Roedd Lawrence Cavendish yn aros yng Nghymru.", _STY),
    _src("cri", "Glamorgan Cricket Archives, Hubert Prichard", "Archifau Criced Morgannwg, Hubert Prichard", "Hubert Prichard", "Glamorgan Cricket Archives", "Archifau Criced Morgannwg",
         "The Prichards of Pwll-y-wrach, the cricketer of 1899, and his son who married Rosalind.", "Prichardiaid Pwll-y-wrach, cricedwr 1899, a’i fab a briododd Rosalind.", _CRI),
    _src("lr", "London Remembers, Rosalind Hicks", "London Remembers, Rosalind Hicks", "Rosalind Hicks", "London Remembers", "London Remembers",
         "Married in 1940; Mathew born in 1943; Hubert killed in 1944; married Anthony Hicks in 1949.", "Priodi yn 1940; geni Mathew yn 1943; lladd Hubert yn 1944; priodi Anthony Hicks yn 1949.", _LR),
    _src("sen", "Senedd Record, 30 November 2022", "Cofnod y Senedd, 30 Tachwedd 2022", "Plenary, 30 November 2022: the seventieth birthday of The Mousetrap", "Senedd Cymru", "Senedd Cymru",
         "The Colwinston trust of 1995, and four fifths of its grants to Wales.", "Ymddiriedolaeth Colwinston 1995, a phedair rhan o bump o’i grantiau i Gymru.", _SEN),
    _src("wnt", "Welsh National Theatre, 2026", "Welsh National Theatre, 2026", "Principal Funding Announcement", "Welsh National Theatre, January 2026", "Welsh National Theatre, Ionawr 2026",
         "The Mousetrap’s money behind Our Town at Swansea, and Owain & Henry.", "Arian The Mousetrap y tu ôl i Our Town yn Abertawe, ac Owain & Henry.", _WNT),
    _src("thirty", "Colwinston Charitable Trust, 30 years", "Ymddiriedolaeth Elusennol Colwinston, 30 mlynedd", "30th Anniversary Fund", "Colwinston Charitable Trust", "Ymddiriedolaeth Elusennol Colwinston",
         "The fund of a million pounds, and Mathew Prichard on his grandmother and the arts.", "Y gronfa o filiwn o bunnoedd, a Mathew Prichard ar ei fam-gu a’r celfyddydau.", _T30),
    _src("fb", "Five Books, Mathew Prichard", "Five Books, Mathew Prichard", "The Best Agatha Christie Books, recommended by Mathew Prichard", "Five Books, interview", "Five Books, cyfweliad",
         "His grandmother as he knew her; his years at the Welsh Arts Council and the National Museum.", "Ei fam-gu fel yr adwaenai ef hi; ei flynyddoedd gyda Chyngor Celfyddydau Cymru a’r Amgueddfa Genedlaethol.", _FB),
    _src("bab", "Babylon Wales, 2010", "Babylon Wales, 2010", "Agatha Christie and her Welsh Grandson", "Babylon Wales, 2010", "Babylon Wales, 2010",
         "Black Coffee at the Prince of Wales Theatre, Cardiff, in 1951.", "Black Coffee yn Theatr y Prince of Wales, Caerdydd, yn 1951.", _BAB),
    _src("exh", "The Cardiff exhibition", "Arddangosfa Caerdydd", "New Agatha Christie exhibition opens in Cardiff", "Janet Redler Travel & Tourism", "Janet Redler Travel & Tourism",
         "A Life in Photographs at the National Museum Cardiff, with the album of Pwll-y-wrach.", "A Life in Photographs yn Amgueddfa Genedlaethol Caerdydd, a’r albwm o Bwll-y-wrach.", _EXH),
    _src("ico", "Colwinston, with Lewis, 1849", "Tregolwyn, gyda Lewis, 1849", "Colwinston", "Welsh Icons, with Samuel Lewis’s Topographical Dictionary of Wales, 1849", "Welsh Icons, gyda Topographical Dictionary of Wales Samuel Lewis, 1849",
         "The village, the Golden Mile and Pwll-y-wrach in 1849.", "Y pentref, y Filltir Aur a Phwll-y-wrach yn 1849.", _ICO),
    _src("hnn", "The three thankful villages of Wales, 2014", "Tri phentref diolchgar Cymru, 2014", "‘Thankful villages’ of WW1 acknowledge their good fortune", "BBC News, 27 February 2014, in History News Network", "BBC News, 27 Chwefror 2014, yn History News Network",
         "Colwinston, Llanfihangel-y-Creuddyn and Herbrandston, where every man came home.", "Tregolwyn, Llanfihangel-y-Creuddyn a Herbrandston, lle daeth pob dyn adref.", _HNN),
    _src("cha", "The Agatha Christie Challenge", "The Agatha Christie Challenge", "The Agatha Christie Challenge: Endless Night (1967)", "Chris Sparkle, 2021", "Chris Sparkle, 2021",
         "The field near Pentre Meyrick, the camp, the curse and the road; the book’s first publication.", "Y cae ger Pentre Meyrick, y gwersyll, y felltith a’r ffordd; cyhoeddi’r llyfr gyntaf.", _CHA),
    _src("ftl", "Find That Location, 2022 series", "Find That Location, cyfres 2022", "Why Didn’t They Ask Evans? Filming Locations", "Find That Location", "Find That Location",
         "Marchbolt on the Welsh coast; Three Cliffs Bay and Pennard Castle.", "Marchbolt ar arfordir Cymru; Bae’r Tri Chlogwyn a Chastell Pennard.", _FTL),
    _src("tv", "TheTVDB, Rachel Roberts", "TheTVDB, Rachel Roberts", "Rachel Roberts", "TheTVDB", "TheTVDB",
         "Born in Llanelli; Hildegarde Schmidt in Murder on the Orient Express.", "Ganed yn Llanelli; Hildegarde Schmidt yn Murder on the Orient Express.", _TV),
])

TITLE = "Agatha Christie in Wales: The Cursed Field and The Mousetrap"
TITLE_CY = "Agatha Christie yng Nghymru: Y Cae dan Felltith a’r Mousetrap"

P_EN = _own([
    "There was a field near Pentre Meyrick, on the road between Cowbridge and Bridgend, that had a curse on it. A gypsy camp had been cleared off the land many years before, and the head of the family had cursed the place as they went. After that there were accidents on the road there, one after another.[[cha]]",
    "Mrs Nora Prichard lived close by, and she told the story to a relation by marriage, a quiet woman who often came to stay with the family, and who was a very good listener.[[cha,end,fb]] She did not forget it.",
    "When the book came out in 1967 it had a line at the front: ‘To Nora Prichard from whom I first heard the legend of Gipsy’s Acre.’[[wit]] The listener was Agatha Christie, and Nora Prichard was her grandson’s other grandmother.",
    "|| Who | Agatha Christie, 1890 to 1976, writer of detective stories",
    "|| Her Welsh family | Her daughter Rosalind, her son-in-law Hubert Prichard and her grandson Mathew",
    "|| The house | Pwll-y-wrach, Colwinston, in the Vale of Glamorgan",
    "|| Books with Wales in them | The Secret Adversary (1922), Why Didn’t They Ask Evans? (1934)",
    "|| Book with a Welsh root | Endless Night (1967)",
    "|| Her gift | The Mousetrap, whose earnings now help the arts in Wales",
    "## Pwll-y-Wrach",
    "She was a Devon woman, from Torquay, and it was in the hospital dispensary there, in the First World War, that she learned about poisons.[[about]] What brought her to Wales was a wedding.",
    "Her only child was Rosalind, born in 1919. In 1940 Rosalind married Hubert Prichard.[[about,lr]] His people had been at Pwll-y-wrach for a long time. His father, another Hubert, had come home from the Army to run the estate, and in 1899 he played cricket for Glamorgan and made fifty at the Arms Park. He used to get up matches in his own grounds.[[cri]]",
    "The house is at Colwinston, Tregolwyn in Cymraeg, a small village three miles from Cowbridge, among ash and elm and sycamore.[[ico]] Samuel Lewis described it in 1849: the barley and the turnips, the sheep on the common called the Golden Mile, and Pwll-y-wrach itself, a ‘well-built, modern mansion, pleasantly situated’.[[ico]] There were 287 people in the parish. The Roman road was believed to have run through it, and there were the marks of a small Roman camp on the common.[[ico]] More than a thousand parishes in Wales sent men to the First World War. Colwinston is one of only three where every one of them came home.[[hnn]]",
    "The name of the house is a gift to any writer of mysteries. Pwll-y-wrach means the witch’s pool.",
    "!! acw-cowbridge",
    "-> town-cowbridge.html | Cowbridge, the walled town in the Vale",
    "## The Baby and the War",
    "Mathew Prichard was born in 1943.[[lr]] His grandmother was in her early fifties. She was living in London by then and working in a hospital dispensary again, at University College, and her second husband, Max Mallowan, was away with the Air Force in north Africa. She was writing hard, and those were the years of The Body in the Library and Five Little Pigs.[[about]] And she would leave all that, often, and go to help Rosalind to look after the baby.[[about]]",
    "The next summer Hubert was killed. It was August 1944. He was the second Hubert Prichard of Pwll-y-wrach, and he had been married for four years.[[cri,lr]] Rosalind was left with a baby and a house in the Vale.",
    "So he grew up there, a boy from Glamorgan, and his grandmother came to stay.[[exh]] There was an album of photographs of her at Pwll-y-wrach. It was put on show at the National Museum in Cardiff, in an exhibition of her life in pictures, and so was a first edition of Endless Night.[[exh]] Other pictures there had her on a surfboard in South Africa, and going along Torquay pier on roller skates.[[exh]]",
    "‘She was a lovely grandmother,’ he has said, ‘because she didn’t stand out at all.’ She never acted the famous woman with her family. She was much more interested in what other people were doing.[[fb]] When he went to Oxford he was not far from her house at Wallingford,[[about,fb]] and he used to bring his friends to Sunday lunch. She asked them what they were doing and thinking, and she never judged them.[[fb]] She was in her seventies then, and she would soon write a whole novel in the voice of somebody of their age.",
    "## A Seat in the Balcony",
    "In 1951 she took him to the theatre in Cardiff. It was a birthday treat, and it was the first play that he had ever seen. It was on at the Prince of Wales, in the middle of the city, and it was called Black Coffee.[[bab]]",
    "She could have told him how it ended. She had written it. It was her first play, from 1930, with Hercule Poirot in it and a stolen formula.[[bc]] Word had got to the actors that Agatha Christie was up in the balcony, and they were nervous all evening. When the curtain came down she took the boy round behind the stage, and told them how well they had done.[[bab]]",
    "The Prince of Wales is a public house now.[[bab]]",
    "## The Birthday Present",
    "The next year he was nine, and what he wanted was a bicycle. His grandmother gave him a play.[[mt]]",
    "She had made it out of a piece for the radio, which the BBC had asked her to write for Queen Mary’s eightieth birthday.[[about]] It opened in the West End on 25 November 1952.[[sen]] The rights were Mathew’s. ‘Mathew, of course, was always the most lucky member of the family,’ she wrote afterwards, ‘and it would be Mathew’s gift that turned out the big money winner.’[[mt]]",
    "It was called The Mousetrap. By its seventieth birthday it had been done in London nearly twenty-nine thousand times, and more than ten million people had seen it. No play in the world has run so long.[[sen]] People who have seen it are asked not to tell the ending. When the Senedd wished it a happy birthday in November 2022, the member who spoke told the chamber about the birthday tour, which was coming to Cardiff and Swansea, and asked them all to keep the secret locked.[[sen]]",
    "## Where the Money Went",
    "He did not keep it to himself. In 1995 Mathew Prichard set up a charity, to pass on what The Mousetrap earned to people who make music and plays and pictures. He could have called it after his grandmother, whom the whole world has heard of. He called it after the village. It is the Colwinston Charitable Trust.[[sen,wnt]]",
    "About four fifths of what it gives comes to Wales. It has helped Welsh National Opera, the National Eisteddfod, the National Museum, the Royal Welsh College of Music and Drama, and work with children in the south Wales valleys.[[sen]] The Millennium Centre in Cardiff Bay has had its help, and so has Chapter, in Canton.[[bab]]",
    "!! acw-centre",
    "He gave his own time as well. From 1986 to 1994 he was chairman of the Welsh Arts Council, and from 1997 to 2002 he was President of the National Museum of Wales.[[fb]]",
    "For its thirtieth birthday the trust put up a special fund of a million pounds. ‘My grandmother spent her life being enthralled by the Arts,’ he wrote, and he thought that the work would have been ‘close to her heart’.[[thirty]] One of the eleven to be helped was Michael Sheen’s new Welsh National Theatre. It opened its first season at the Grand in Swansea in January 2026, with a play that went on to Llandudno and Mold, and the same season had Sheen as Owain Glyndŵr.[[wnt]] So a police sergeant arrives at a house on a London stage that is cut off by the snow,[[mt]] and somewhere in Wales a curtain goes up because of it.",
    "## Gipsy’s Acre",
    "She was seventy-six when she wrote the book that came from Nora Prichard’s field, and she was quick about it. Most of her novels took her three or four months. Endless Night took six weeks.[[end]]",
    "It is told by a young working man called Michael Rogers. He sees a piece of high ground among dark fir trees, with a view to the sea, and he wants to build a house there and bring a girl to it. An old gypsy woman tells him to keep away. There is no luck, they say in the village, for anybody who meddles with Gipsy’s Acre.[[end]] That is as much as anyone should be told who has not read it.",
    "She moved the field when she wrote it down. The village in the novel has an invented name, and Michael gets married in Plymouth.[[cha]] Part of the plot she had used before, for a short story about Miss Marple.[[care,wit]] But the curse on the land, and the place where accidents happen, she had brought away with her from the Vale of Glamorgan, and she said so on the page where nobody could miss it.[[wit,cha]]",
    "She told an interviewer that writing as a man in his twenties ‘wasn’t difficult’. ‘After all, you hear people like him talking all the time.’ A few years later a translator in Japan sent her a list of her ten best books, and Endless Night, she told him, was ‘my own favourite at present’.[[end]] It was made into a film in 1972, a radio play in 2008 and a television play in 2013.[[end]] Her grandson calls it ‘an astonishingly modern and human book’.[[fb]]",
    "## The Packet at Holyhead",
    "Wales had been in her books long before that. In the very first, The Mysterious Affair at Styles, one of the family has an awkward question to answer in court about a parcel, and he answers that he was away at the time, staying in Wales.[[sty]]",
    "In the second it has a chapter of its own. The Secret Adversary came out in 1922, and she dedicated it to ‘all those who lead monotonous lives’, in the hope that they might have a taste of adventure at second hand.[[sad]] It began in a café, where she heard two women talking about somebody called Jane Fish, and was delighted with the name. In the book it became Jane Finn.[[sad]] An American girl, this Jane is saved from the Lusitania in 1915. A stranger on the sinking ship has given her a packet of papers. She comes over on the Irish boat to Holyhead, and she thinks that she is being watched.[[sa]]",
    "So she slips off in the crowd on the quay and hires a car, and tells the man to drive out of the town. She sees a path going down to the sea between gorse bushes, ‘like golden flames’. There is a hole in the cliff there, just big enough for a hand. She puts in the packet, and stops up the hole with gorse, and marks the place by a boulder ‘for all the world like a dog sitting up begging’. And she runs back and catches the London train.[[sa]]",
    "!! acw-holyhead",
    "Five years afterwards two young men get down at Holyhead with a road map to look for it. They take a taxi out on the road to ‘Treaddur Bay’, which is how she spelled Trearddur, and find the gorse, and the path, and the stone dog.[[sa]] One of them keeps turning his head, sure that somebody is behind them.[[sa]] What they find in the hole is for the reader to discover.",
    "-> town-holyhead.html | Holyhead, the port for Ireland",
    "There is a scrap of Llanelli in it too. Tuppence, the heroine, has to get into a house as a parlourmaid, and she needs somebody to say that she is honest. The name she has been given to use is ‘Miss Dufferin, The Parsonage, Llanelly’.[[sa]]",
    "## Why Didn’t They Ask Evans?",
    "The book with the most Welsh name of all is from 1934. Bobby Jones, a vicar’s son, is playing a bad round of golf with the doctor, on a course along the cliffs at Marchbolt, on the coast of Wales. He hits his ball over the edge. When he goes to look for it there is a man lying on the rocks. The man opens his eyes, and says ‘Why didn’t they ask Evans?’ and dies.[[eva,ftl]]",
    "There is no Marchbolt on the map. But in Wales there are a good many people called Evans. It is for Bobby and his friend Lady Frances to find the right one, and it brings them into mortal danger.[[eva]] The critics enjoyed it. In spite of a murder or two, said the Chicago Daily Tribune, there was ‘scarcely a grim moment’.[[eva]]",
    "It came home in the end. When Hugh Laurie made it into a television series, shown in 2022, the actors came to Gower. The beach is Three Cliffs Bay, and the picnic in the ruins is at Pennard Castle, which stands above it.[[ftl]] The golf course on the cliffs is Pennard’s own.[[ftl]]",
    "-> place-pennard-castle.html | Pennard Castle, the castle in the sand",
    "## The Lights Go Down",
    "In November 1974 she went out in public for the last time, to the first night of the film of Murder on the Orient Express. She got up out of her chair to be greeted by the Queen.[[about]] One of the passengers on the train that night, the maid Hildegarde Schmidt, was Rachel Roberts, from Llanelli.[[tv]]",
    "Agatha Christie died on 12 January 1976. The theatres of the West End turned down their lights for her.[[about]] The Mousetrap went on.",
    "Colwinston still has its medieval church, its green and its inn.[[ico]] The best-selling novelist of all time used to come here to see a small boy.[[about,exh]] She went home with a story about a field, and what she gave the boy is still paying for operas and plays, and for work with children, all over Wales. It was a good exchange. The village has its name on the money, the field is in the book, and the secret of The Mousetrap is still locked.",
])

P_CY = _own([
    "Roedd cae ger Pentre Meyrick, ar y ffordd rhwng y Bont-faen a Phen-y-bont ar Ogwr, a melltith arno. Roedd gwersyll sipsiwn wedi’i glirio oddi ar y tir flynyddoedd maith ynghynt, a phennaeth y teulu wedi melltithio’r lle wrth fynd. Wedi hynny bu damweiniau ar y ffordd yno, y naill ar ôl y llall.[[cha]]",
    "Roedd Mrs Nora Prichard yn byw gerllaw, ac adroddodd y stori wrth berthynas drwy briodas, gwraig dawel a ddôi’n aml i aros gyda’r teulu, ac a oedd yn un dda iawn am wrando.[[cha,end,fb]] Nid anghofiodd hi mohoni.",
    "Pan ddaeth y llyfr allan yn 1967 roedd llinell yn y blaen, yn ei gyflwyno i Nora Prichard, y clywsai ganddi gyntaf am Gipsy’s Acre.[[wit]] Agatha Christie oedd y wrandawraig, a Nora Prichard oedd mam-gu arall ei hŵyr.",
    "|| Pwy | Agatha Christie, 1890 hyd 1976, awdur straeon ditectif",
    "|| Ei theulu yng Nghymru | Ei merch Rosalind, ei mab yng nghyfraith Hubert Prichard a’i hŵyr Mathew",
    "|| Y tŷ | Pwll-y-wrach, Tregolwyn, ym Mro Morgannwg",
    "|| Llyfrau â Chymru ynddynt | The Secret Adversary (1922), Why Didn’t They Ask Evans? (1934)",
    "|| Llyfr â’i wraidd yng Nghymru | Endless Night (1967)",
    "|| Ei hanrheg | The Mousetrap, y mae ei henillion bellach yn helpu’r celfyddydau yng Nghymru",
    "## Pwll-y-Wrach",
    "Un o Ddyfnaint oedd hi, o Torquay, ac yn fferyllfa’r ysbyty yno, yn y Rhyfel Byd Cyntaf, y dysgodd am wenwynau.[[about]] Priodas a ddaeth â hi i Gymru.",
    "Rosalind oedd ei hunig blentyn, a aned yn 1919. Yn 1940 priododd Rosalind Hubert Prichard.[[about,lr]] Roedd ei deulu ef ym Mhwll-y-wrach ers amser maith. Daethai ei dad, Hubert arall, adref o’r Fyddin i redeg y stad, ac yn 1899 chwaraeodd griced dros Forgannwg a gwneud hanner cant ym Mharc yr Arfau. Arferai drefnu gemau yn ei dir ei hun.[[cri]]",
    "Yn Nhregolwyn y mae’r tŷ, Colwinston yn Saesneg, pentref bach dair milltir o’r Bont-faen, ymhlith ynn a llwyfenni a sycamorwydd.[[ico]] Disgrifiodd Samuel Lewis y lle yn 1849: yr haidd a’r maip, y defaid ar y comin a elwid y Filltir Aur, a Phwll-y-wrach ei hun, plasty modern wedi’i godi’n dda mewn man dymunol.[[ico]] Roedd 287 o bobl yn y plwyf. Credid i’r ffordd Rufeinig redeg drwyddo, ac roedd olion gwersyll Rhufeinig bach ar y comin.[[ico]] Anfonodd mwy na mil o blwyfi Cymru ddynion i’r Rhyfel Byd Cyntaf. Mae Tregolwyn yn un o dri yn unig lle daeth pob un ohonynt adref.[[hnn]]",
    "Mae enw’r tŷ yn rhodd i unrhyw awdur dirgelion: pwll y wrach.",
    "!! acw-cowbridge",
    "-> town-cowbridge.html | Y Bont-faen, y dref gaerog yn y Fro",
    "## Y Baban a’r Rhyfel",
    "Ganed Mathew Prichard yn 1943.[[lr]] Roedd ei fam-gu yn ei phumdegau cynnar. Yn Llundain yr oedd hi’n byw erbyn hynny, ac yn gweithio mewn fferyllfa ysbyty unwaith eto, yn University College, ac roedd ei hail ŵr, Max Mallowan, i ffwrdd gyda’r Awyrlu yng ngogledd Affrica. Roedd Agatha yn ysgrifennu’n galed, a dyna flynyddoedd The Body in the Library a Five Little Pigs.[[about]] A gadawai hynny i gyd, yn aml, a mynd i helpu Rosalind i ofalu am y baban.[[about]]",
    "Yr haf canlynol lladdwyd Hubert. Awst 1944 oedd hi. Ef oedd ail Hubert Prichard Pwll-y-wrach, a phedair blynedd y bu’n briod.[[cri,lr]] Gadawyd Rosalind â baban a thŷ yn y Fro.",
    "Felly yno y tyfodd ef, yn fachgen o Forgannwg, a deuai ei fam-gu i aros.[[exh]] Roedd albwm o ffotograffau ohoni ym Mhwll-y-wrach. Dangoswyd ef yn yr Amgueddfa Genedlaethol yng Nghaerdydd, mewn arddangosfa o’i bywyd mewn lluniau, ac argraffiad cyntaf o Endless Night hefyd.[[exh]] Mewn lluniau eraill yno roedd hi ar fwrdd syrffio yn Ne Affrica, ac yn mynd ar hyd pier Torquay ar esgidiau rholio.[[exh]]",
    "Mam-gu hyfryd oedd hi, meddai ef, am nad oedd yn sefyll allan o gwbl. Ni fyddai byth yn chwarae’r wraig enwog gyda’i theulu. Roedd ganddi lawer mwy o ddiddordeb yn yr hyn a wnâi pobl eraill.[[fb]] Pan aeth i Rydychen nid oedd ymhell o’i thŷ hi yn Wallingford,[[about,fb]] a deuai â’i gyfeillion i ginio dydd Sul. Holai hi beth a wnaent ac a feddylient, ac ni fyddai byth yn eu barnu.[[fb]] Yn ei saithdegau yr oedd hi erbyn hynny, a chyn hir ysgrifennai nofel gyfan yn llais rhywun o’u hoed hwy.",
    "## Sedd yn y Balconi",
    "Yn 1951 aeth ag ef i’r theatr yng Nghaerdydd. Trêt pen-blwydd ydoedd, a’r ddrama gyntaf a welsai erioed. Yn y Prince of Wales yr oedd hi, yng nghanol y ddinas, a’i henw oedd Black Coffee.[[bab]]",
    "Gallasai fod wedi dweud wrtho sut y gorffennai. Hi oedd wedi’i hysgrifennu. Ei drama gyntaf oedd hi, o 1930, a Hercule Poirot ynddi a fformiwla wedi’i dwyn.[[bc]] Clywsai’r actorion fod Agatha Christie i fyny yn y balconi, ac roeddent yn nerfus drwy’r nos. Pan ddaeth y llen i lawr aeth â’r bachgen y tu ôl i’r llwyfan, a dweud wrthynt mor dda y gwnaethent.[[bab]]",
    "Tafarn yw’r Prince of Wales bellach.[[bab]]",
    "## Yr Anrheg Pen-blwydd",
    "Y flwyddyn wedyn roedd yn naw oed, a beic oedd arno ei eisiau. Drama a roddodd ei fam-gu iddo.[[mt]]",
    "Roedd wedi’i gwneud o ddarn i’r radio, y gofynnodd y BBC iddi ei ysgrifennu at ben-blwydd y Frenhines Mary yn bedwar ugain.[[about]] Agorodd yn y West End ar 25 Tachwedd 1952.[[sen]] Eiddo Mathew oedd yr hawliau. Mathew oedd aelod mwyaf lwcus y teulu bob amser, ysgrifennodd hi wedyn, ac anrheg Mathew a drodd allan i ennill yr arian mawr.[[mt]]",
    "The Mousetrap oedd ei henw. Erbyn ei phen-blwydd yn ddeg a thrigain roedd wedi’i pherfformio yn Llundain bron naw mil ar hugain o weithiau, ac roedd dros ddeg miliwn o bobl wedi’i gweld. Ni redodd yr un ddrama yn y byd cyhyd.[[sen]] Gofynnir i’r rhai a’i gwelodd beidio â dweud y diwedd. Pan ddymunodd y Senedd ben-blwydd hapus iddi ym mis Tachwedd 2022, soniodd yr aelod a siaradai wrth y siambr am y daith ben-blwydd, a oedd ar ei ffordd i Gaerdydd ac Abertawe, a gofyn iddynt i gyd gadw’r gyfrinach dan glo.[[sen]]",
    "## I Ble’r Aeth yr Arian",
    "Ni chadwodd ef iddo’i hun. Yn 1995 sefydlodd Mathew Prichard elusen, i drosglwyddo enillion The Mousetrap i bobl sy’n gwneud cerddoriaeth a dramâu a lluniau. Gallasai fod wedi’i henwi ar ôl ei fam-gu, y clywodd y byd i gyd amdani. Ar ôl y pentref yr enwodd hi. Ymddiriedolaeth Elusennol Colwinston ydyw.[[sen,wnt]]",
    "I Gymru y daw tua phedair rhan o bump o’r hyn a rydd. Mae wedi helpu Opera Cenedlaethol Cymru, yr Eisteddfod Genedlaethol, yr Amgueddfa Genedlaethol, Coleg Brenhinol Cerdd a Drama Cymru, a gwaith gyda phlant yng nghymoedd y de.[[sen]] Cafodd Canolfan y Mileniwm ym Mae Caerdydd ei chymorth, a Chapter, yn Nhreganna, hefyd.[[bab]]",
    "!! acw-centre",
    "Rhoddodd ei amser ei hun hefyd. O 1986 hyd 1994 bu’n gadeirydd Cyngor Celfyddydau Cymru, ac o 1997 hyd 2002 yn Llywydd Amgueddfa Genedlaethol Cymru.[[fb]]",
    "At ei phen-blwydd yn ddeg ar hugain rhoes yr ymddiriedolaeth gronfa arbennig o filiwn o bunnoedd. Treuliodd ei fam-gu ei hoes wedi’i chyfareddu gan y celfyddydau, ysgrifennodd ef, a chredai y buasai’r gwaith yn agos at ei chalon.[[thirty]] Un o’r un ar ddeg a gafodd gymorth oedd Welsh National Theatre newydd Michael Sheen. Agorodd ei dymor cyntaf yn y Grand yn Abertawe ym mis Ionawr 2026, â drama a aeth ymlaen i Landudno a’r Wyddgrug, ac yn yr un tymor bu Sheen yn chwarae Owain Glyndŵr.[[wnt]] Felly daw rhingyll o’r heddlu i dŷ ar lwyfan yn Llundain a’r eira wedi cau amdano,[[mt]] a rhywle yng Nghymru mae llen yn codi o’r herwydd.",
    "## Gipsy’s Acre",
    "Roedd yn un ar bymtheg a thrigain pan ysgrifennodd y llyfr a ddaeth o gae Nora Prichard, a bu’n gyflym wrthi. Tri neu bedwar mis a gymerai’r rhan fwyaf o’i nofelau. Chwe wythnos a gymerodd Endless Night.[[end]]",
    "Gweithiwr ifanc o’r enw Michael Rogers sy’n ei hadrodd. Gwêl ddarn o dir uchel ymhlith coed ffynidwydd tywyll, a golwg i’r môr, ac mae arno eisiau codi tŷ yno a dod â merch iddo. Dywed hen sipsi wrtho am gadw draw. Nid oes lwc, meddant yn y pentref, i neb a ymyrro â Gipsy’s Acre.[[end]] Dyna gymaint ag y dylai neb gael ei ddweud na ddarllenodd mohono.",
    "Symudodd y cae pan ysgrifennodd ef i lawr. Enw dychmygol sydd ar y pentref yn y nofel, ac yn Plymouth y mae Michael yn priodi.[[cha]] Roedd wedi defnyddio rhan o’r plot o’r blaen, mewn stori fer am Miss Marple.[[care,wit]] Ond y felltith ar y tir, a’r fan lle mae damweiniau’n digwydd, daethai â hwy gyda hi o Fro Morgannwg, a dywedodd hynny ar y dudalen lle na allai neb ei fethu.[[wit,cha]]",
    "Dywedodd wrth holwr nad oedd yn anodd ysgrifennu fel dyn yn ei ugeiniau. Wedi’r cyfan, clywir pobl debyg iddo’n siarad drwy’r amser. Rai blynyddoedd wedyn anfonodd cyfieithydd yn Japan restr ati o’i deg llyfr gorau, ac Endless Night, meddai hithau, oedd ei ffefryn hi ei hun ar y pryd.[[end]] Gwnaed ffilm ohono yn 1972, drama radio yn 2008 a drama deledu yn 2013.[[end]] Llyfr rhyfeddol o fodern a dynol yw, meddai ei hŵyr.[[fb]]",
    "## Y Pecyn yng Nghaergybi",
    "Buasai Cymru yn ei llyfrau ymhell cyn hynny. Yn y cyntaf un, The Mysterious Affair at Styles, mae gan un o’r teulu gwestiwn lletchwith i’w ateb mewn llys am barsel, a’i ateb yw ei fod i ffwrdd ar y pryd, yn aros yng Nghymru.[[sty]]",
    "Yn yr ail mae ganddi ei phennod ei hun. Daeth The Secret Adversary allan yn 1922, a chyflwynodd ef i bawb sy’n byw bywydau undonog, yn y gobaith y caent flas ar antur yn ail-law.[[sad]] Mewn caffi y dechreuodd, lle clywodd ddwy wraig yn siarad am rywun o’r enw Jane Fish, a gwirioni ar yr enw. Yn y llyfr aeth yn Jane Finn.[[sad]] Merch o America yw’r Jane hon, ac fe’i hachubir oddi ar y Lusitania yn 1915. Mae dieithryn ar y llong wrth iddi suddo wedi rhoi pecyn o bapurau iddi. Daw drosodd ar long Iwerddon i Gaergybi, ac mae’n credu bod rhywun yn ei gwylio.[[sa]]",
    "Felly mae’n llithro i ffwrdd yn y dorf ar y cei ac yn llogi car, ac yn dweud wrth y dyn am yrru allan o’r dref. Gwêl lwybr yn mynd i lawr at y môr rhwng llwyni eithin fel fflamau aur. Mae twll yn y clogwyn yno, prin ddigon mawr i law. Rhydd y pecyn ynddo, a chau’r twll ag eithin, a nodi’r lle wrth glogfaen sy’n union fel ci’n eistedd i fyny ac yn begera. Ac mae’n rhedeg yn ôl ac yn dal y trên i Lundain.[[sa]]",
    "!! acw-holyhead",
    "Bum mlynedd wedyn daw dau ddyn ifanc i lawr yng Nghaergybi â map ffyrdd i chwilio amdano. Cymerant dacsi allan ar y ffordd i ‘Treaddur Bay’, fel y sillafodd hi Trearddur, a chael hyd i’r eithin, a’r llwybr, a’r ci carreg.[[sa]] Mae un ohonynt yn troi ei ben o hyd, yn siŵr bod rhywun y tu ôl iddynt.[[sa]] Mater i’r darllenydd ei ddarganfod yw’r hyn a gânt yn y twll.",
    "-> town-holyhead.html | Caergybi, porthladd Iwerddon",
    "Mae tamaid o Lanelli ynddo hefyd. Rhaid i Tuppence, yr arwres, fynd i mewn i dŷ yn forwyn, ac mae arni angen rhywun i ddweud ei bod yn onest. Yr enw a roddwyd iddi i’w ddefnyddio yw ‘Miss Dufferin, The Parsonage, Llanelly’.[[sa]]",
    "## Why Didn’t They Ask Evans?",
    "O 1934 y daw’r llyfr â’r enw mwyaf Cymreig o’r cwbl. Mae Bobby Jones, mab ficer, yn chwarae rownd wael o golff gyda’r meddyg, ar gwrs ar hyd y clogwyni yn Marchbolt, ar arfordir Cymru. Mae’n taro’i bêl dros yr ymyl. Pan â i chwilio amdani mae dyn yn gorwedd ar y creigiau. Egyr y dyn ei lygaid, a gofyn pam na ofynnwyd i Evans, a marw.[[eva,ftl]]",
    "Nid oes Marchbolt ar y map. Ond yng Nghymru mae llawer iawn o bobl o’r enw Evans. Gwaith Bobby a’i gyfaill y Fonesig Frances yw cael hyd i’r un iawn, ac mae’n dod â hwy i berygl einioes.[[eva]] Mwynhaodd y beirniaid ef. Er gwaethaf llofruddiaeth neu ddwy, meddai’r Chicago Daily Tribune, prin fod moment ddifrifol ynddo.[[eva]]",
    "Daeth adref yn y diwedd. Pan wnaeth Hugh Laurie gyfres deledu ohono, a ddangoswyd yn 2022, daeth yr actorion i Benrhyn Gŵyr. Bae’r Tri Chlogwyn yw’r traeth, ac yng Nghastell Pennard, sy’n sefyll uwch ei ben, y mae’r picnic yn yr adfeilion.[[ftl]] Cwrs Pennard ei hun yw’r cwrs golff ar y clogwyni.[[ftl]]",
    "-> place-pennard-castle.html | Castell Pennard, y castell yn y tywod",
    "## Gostwng y Goleuadau",
    "Ym mis Tachwedd 1974 aeth allan yn gyhoeddus am y tro olaf, i noson gyntaf ffilm Murder on the Orient Express. Cododd o’i chadair i gael ei chyfarch gan y Frenhines.[[about]] Un o’r teithwyr ar y trên y noson honno, y forwyn Hildegarde Schmidt, oedd Rachel Roberts, o Lanelli.[[tv]]",
    "Bu farw Agatha Christie ar 12 Ionawr 1976. Gostyngodd theatrau’r West End eu goleuadau iddi.[[about]] Aeth The Mousetrap yn ei blaen.",
    "Mae gan Dregolwyn ei heglwys ganoloesol, ei llain las a’i thafarn o hyd.[[ico]] Yma yr arferai’r nofelydd a werthodd fwyaf erioed ddod i weld bachgen bach.[[about,exh]] Aeth adref â stori am gae, ac mae’r hyn a roddodd i’r bachgen yn dal i dalu am operâu a dramâu, ac am waith gyda phlant, ledled Cymru. Bargen dda oedd hi. Mae enw’r pentref ar yr arian, mae’r cae yn y llyfr, ac mae cyfrinach The Mousetrap dan glo o hyd.",
])

STORY = dict(id="agatha-christie-wales", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-cowbridge.html", "Cowbridge", "Y Bont-faen"), ("town-holyhead.html", "Holyhead", "Caergybi"), ("place-pennard-castle.html", "Pennard Castle", "Castell Pennard")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Agatha Christie’s daughter married into Pwll-y-wrach, near Cowbridge, and there the Queen of Crime heard about a cursed field. Her Welsh family, her Welsh settings from Holyhead to Marchbolt, and how The Mousetrap came to pay for the arts in Wales.",
  sumCy="Priododd merch Agatha Christie i deulu Pwll-y-wrach, ger y Bont-faen, ac yno y clywodd Brenhines y Nofelau Ditectif am gae dan felltith. Ei theulu yng Nghymru, ei lleoedd Cymreig o Gaergybi i Marchbolt, a sut y daeth The Mousetrap i dalu am y celfyddydau yng Nghymru.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"agatha-christie-wales": dict(cy_slug="agatha-christie-cymru", picture="c:Three Cliffs Bay and Penmaen Burrows - geograph.org.uk - 1490096.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Agatha Christie Limited", "About Agatha Christie", "agathachristie.com", "Her life, her family and her last years.", "Ei bywyd, ei theulu a’i blynyddoedd olaf.", _ABOUT),
      (_O, "Agatha Christie Limited", "Endless Night", "agathachristie.com", "Nora Prichard and the field on the Welsh moors.", "Nora Prichard a’r cae ar rostir Cymru.", _END),
      (_O, "Agatha Christie", "The Secret Adversary", "1922, Project Gutenberg", "Jane Finn at Holyhead.", "Jane Finn yng Nghaergybi.", _SA),
      (_O, "Agatha Christie", "The Mysterious Affair at Styles", "1920, Project Gutenberg", "The first Welsh mention.", "Y sôn cyntaf am Gymru.", _STY),
      (_O, "Glamorgan Cricket Archives", "Hubert Prichard", "glamorgancricketarchives.com", "The Prichards of Pwll-y-wrach.", "Prichardiaid Pwll-y-wrach.", _CRI),
      (_O, "Senedd Cymru", "Plenary, 30 November 2022", "The Record of Proceedings", "The Mousetrap and the Colwinston trust.", "The Mousetrap ac ymddiriedolaeth Colwinston.", _SEN),
      (_O, "Welsh National Theatre", "Principal Funding Announcement", "January 2026", "The first season at Swansea.", "Y tymor cyntaf yn Abertawe.", _WNT),
      (_O, "Mathew Prichard", "The Best Agatha Christie Books", "Five Books, interview", "His grandmother, in his own words.", "Ei fam-gu, yn ei eiriau ei hun.", _FB),
      (_W, "Babylon Wales", "Agatha Christie and her Welsh Grandson", "2010", "Black Coffee in Cardiff, 1951.", "Black Coffee yng Nghaerdydd, 1951.", _BAB),
      (_W, "Chris Sparkle", "The Agatha Christie Challenge: Endless Night", "2021", "The field near Pentre Meyrick.", "Y cae ger Pentre Meyrick.", _CHA),
      (_W, "Find That Location", "Why Didn’t They Ask Evans? Filming Locations", "findthatlocation.com", "The series made in Gower.", "Y gyfres a wnaed ym Mhenrhyn Gŵyr.", _FTL),
    ])}
