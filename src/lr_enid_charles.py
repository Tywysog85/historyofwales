"""Enid Charles of Denbigh, who counted the children of nations: a long read (story-enid-charles-denbigh.html,
/en/long-reads/enid-charles-denbigh, /cy/erthyglau/enid-charles-dinbych).

Read for this page (no Wikipedia): Alison Macfarlane’s talk for the Royal Statistical Society, 2021 (slides), and the Society’s report of it; the
Dictionary of Welsh Biography on her father, James Charles; MacTutor (St Andrews) on Lancelot Hogben, which names her parents; her own books, The Menace
of Under-Population (1936, first issued as The Twilight of Parenthood, 1934) and The Changing Size of the Family in Canada (1948), read in full text at
the Internet Archive; Jacques Martinot-Lagarde, IUSSP 2001; Works in Progress on the baby boom; Cambridge University on the vote of 1897; Office for National Statistics, mid-2025.
Refused, so left alone: Canadian Studies in Population (Sylvia Wargon’s two articles on her), Orwell Society, Welsh Newspapers Online, Who Was Who.
Not on the page: the day of her birth. Only Wikipedia and Wikidata (which copies it) were found giving 29 December; the sources read say 1894.
Death: Exeter, 26 March 1972 (Macfarlane); others print Torquay.
"""
from lrkit import SA2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("ecd-")
_RP = "https://rss.org.uk/RSS/media/File-library/News/2021/Presentation_ECharles_A-Macfarlane-Aberdeen08-03-21.pdf"
_RR = "https://rss.org.uk/news-publication/news-publications/2021/section-group-reports/international-women-s-day-webinar-on-enid-charles/"
_DW = "https://biography.wales/article/s-CHAR-JAM-1846.html"
_MT = "https://mathshistory.st-andrews.ac.uk/Biographies/Hogben/"
_BK = "https://archive.org/details/in.ernet.dli.2015.90166"
_CN = "https://archive.org/details/1941981941M51948eng"
_IU = "https://iussp.org/sites/default/files/Brazil2001/s00/S07_P07_MartinotLagarde.pdf"
_CA = "https://www.cam.ac.uk/node/208202"
_GE = "https://biography.wales/article/s-GEE0-THO-1815.html"
_WB = "https://worksinprogress.co/issue/understanding-the-baby-boom/"
_ON = "https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/annualmidyearpopulationestimates/latest"

FIGS = {
    "enid-denbigh": fig("Denbigh Library (geograph 4696820).jpg", "Jeff Buck", SA2,
        "Denbigh, where Enid Charles was born in 1894. The old hall in the middle of the town is now the library",
        "Dinbych, lle ganed Enid Charles yn 1894. Y llyfrgell yw’r hen neuadd yng nghanol y dref erbyn hyn", 1280, 853),
    "enid-castle": fig("Denbigh Castle 02222.jpg", "Thomas Pennant; National Library of Wales", PD,
        "Denbigh and its castle on the hill, a print from Thomas Pennant’s own set of A Tour in Wales",
        "Dinbych a’i gastell ar y bryn, print o set Thomas Pennant ei hun o A Tour in Wales", 1280, 895),
    "enid-newnham": fig("Newnham College - geograph.org.uk - 4055311.jpg", "N Chadwick", SA2,
        "The Principal’s Lodge at Newnham College, Cambridge, photographed in 2014. Enid Charles studied at Newnham from 1913 to 1916",
        "Llety’r Brifathrawes yng Ngholeg Newnham, Caergrawnt, tynnwyd yn 2014. Bu Enid Charles yn astudio yn Newnham o 1913 hyd 1916", 500, 336),
}

CITES = dict([
    _src("rp", "Alison Macfarlane, 2021", "Alison Macfarlane, 2021", "Enid Charles, 1894–1972: a socialist, feminist demographer and her analysis of the timing of birth", "Alison Macfarlane, City, University of London, for the Royal Statistical Society, 8 March 2021", "Alison Macfarlane, City, Prifysgol Llundain, i’r Gymdeithas Ystadegol Frenhinol, 8 Mawrth 2021",
         "Her life year by year, built on the work of Sylvia Wargon in Canada, and the study of the hour of birth.", "Ei bywyd fesul blwyddyn, ar sail gwaith Sylvia Wargon yng Nghanada, a’r astudiaeth o awr y geni.", _RP),
    _src("rr", "Royal Statistical Society, 2021", "Y Gymdeithas Ystadegol Frenhinol, 2021", "International Women’s Day webinar: report", "Royal Statistical Society, Highlands Local Group and History of Statistics Section, 2021", "Y Gymdeithas Ystadegol Frenhinol, Grŵp yr Ucheldiroedd ac Adran Hanes Ystadegaeth, 2021",
         "Among the first demographers to challenge eugenics; Canada, Birmingham and the World Health Organization.", "Ymhlith y demograffwyr cyntaf i herio ewgeneg; Canada, Birmingham a Sefydliad Iechyd y Byd.", _RR),
    _src("dw", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Charles, James (1846–1920), Independent minister and theologian", "Thomas Eirug Davies, Dictionary of Welsh Biography", "Thomas Eirug Davies, Y Bywgraffiadur Cymreig",
         "Her father: Swan Lane, Denbigh, 1892–1917, and his books.", "Ei thad: Lôn Swan, Dinbych, 1892–1917, a’i lyfrau.", _DW),
    _src("mt", "MacTutor, St Andrews", "MacTutor, St Andrews", "Lancelot Thomas Hogben", "MacTutor History of Mathematics, University of St Andrews", "MacTutor History of Mathematics, Prifysgol St Andrews",
         "Her parents, her studies, her work for the trade unions, and the years in Montreal and Cape Town.", "Ei rhieni, ei hastudiaethau, ei gwaith dros yr undebau, a’r blynyddoedd ym Montreal a Cape Town.", _MT),
    _src("bk", "The Menace of Under-Population", "The Menace of Under-Population", "The Menace of Under-Population: A Biological Study of the Decline of Population Growth", "Enid Charles, Watts & Co., London, 1936 (first issued in 1934 as The Twilight of Parenthood), Internet Archive", "Enid Charles, Watts & Co., Llundain, 1936 (cyhoeddwyd gyntaf yn 1934 fel The Twilight of Parenthood), Internet Archive",
         "Her own words, from the introduction of 20 February 1934 to the last chapter.", "Ei geiriau ei hun, o’r rhagymadrodd ar 20 Chwefror 1934 i’r bennod olaf.", _BK),
    _src("cn", "The Changing Size of the Family in Canada", "The Changing Size of the Family in Canada", "The Changing Size of the Family in Canada: Census Monograph No. 1", "Enid Charles, Dominion Bureau of Statistics, Ottawa, 1948, Internet Archive", "Enid Charles, Dominion Bureau of Statistics, Ottawa, 1948, Internet Archive",
         "The three questions of 1941, what the answers showed, and the preface by Herbert Marshall.", "Tri chwestiwn 1941, yr hyn a ddangosodd yr atebion, a rhagair Herbert Marshall.", _CN),
    _src("ge", "Dictionary of Welsh Biography, Thomas Gee", "Y Bywgraffiadur Cymreig, Thomas Gee", "Gee, Thomas (1815–1898), Calvinistic Methodist minister, journalist, and politician", "Edward Morgan Humphreys, Dictionary of Welsh Biography", "Edward Morgan Humphreys, Y Bywgraffiadur Cymreig",
         "The press at Denbigh, Y Gwyddoniadur and Baner ac Amserau Cymru.", "Y wasg yn Ninbych, Y Gwyddoniadur a Baner ac Amserau Cymru.", _GE),
    _src("wb", "Works in Progress", "Works in Progress", "Understanding the baby boom", "Works in Progress", "Works in Progress",
         "The baby boom, and Enid Charles on work and motherhood.", "Y cynnydd mewn genedigaethau, ac Enid Charles ar waith a mamolaeth.", _WB),
    _src("iu", "Martinot-Lagarde, 2001", "Martinot-Lagarde, 2001", "The intricacy of demography and politics: the case of population projections", "Martinot-Lagarde, International Union for the Scientific Study of Population, Brazil, 2001", "Martinot-Lagarde, International Union for the Scientific Study of Population, Brasil, 2001",
         "Her three estimates of 1935, each with its own assumptions.", "Ei thri amcangyfrif yn 1935, pob un â’i dybiaethau ei hun.", _IU),
    _src("ca", "University of Cambridge", "Prifysgol Caergrawnt", "The Rising Tide: Women at Cambridge", "University of Cambridge", "Prifysgol Caergrawnt",
         "The vote of 1897, the riot of 1921, and the degrees of 1948.", "Pleidlais 1897, terfysg 1921, a graddau 1948.", _CA),
    _src("on", "Office for National Statistics", "Swyddfa Ystadegau Gwladol", "Population estimates for the UK, England, Wales, Scotland and Northern Ireland: mid-2025", "Office for National Statistics", "Swyddfa Ystadegau Gwladol",
         "England 58,834,800 and Wales 3,175,200 people in mid-2025, about 62 million together; 69.5 million in the whole United Kingdom.", "Lloegr 58,834,800 a Chymru 3,175,200 o bobl ganol 2025, tua 62 miliwn gyda’i gilydd; 69.5 miliwn yn y Deyrnas Unedig gyfan.", _ON),
])

TITLE = "Enid Charles of Denbigh: Where Have All the Babies Gone?"
TITLE_CY = "Enid Charles o Ddinbych: I Ble’r Aeth y Babanod?"

P_EN = _own([
    "In 1934 there were still plenty of educated people who worried that the world was filling up with too many children. Then a book came out that said the opposite. The writer had done the sums. In the cities of England, Germany, Scandinavia and the United States, she said, there were no longer enough babies being born to take the places of the living.[[bk]]",
    "‘When a sports car is rushing downhill without brakes,’ she wrote, ‘it is no comfort to be told that the scenery may be more delightful a few yards further on.’[[bk]]",
    "Her name was Enid Charles. She was the daughter of a chapel minister at Denbigh, in the Vale of Clwyd.[[rp,mt,dw]] In time she would count the families of Canada, and go out to Asia for the World Health Organization.[[rp,cn]]",
    "|| Born | Denbigh, 1894, as Dorothy Enid Charles",
    "|| Parents | The Rev. James Charles, minister of Swan Lane, Denbigh, and Mary Jane Davis",
    "|| Education | Newnham College, Cambridge, 1913–16; Liverpool; PhD, Cape Town",
    "|| Books | The Practice of Birth Control, 1932; The Twilight of Parenthood, 1934; The Changing Size of the Family in Canada, 1948",
    "|| Canada | Dominion Bureau of Statistics, Ottawa, 1940–46",
    "|| World Health Organization | South-East Asia, from 1953; consultant until 1962",
    "|| Died | Exeter, 26 March 1972",
    "## Swan Lane",
    "James Charles was a Carmarthenshire man. He was born near Llanddowror in 1846 and brought up on a farm three miles from Carmarthen, and from the first he was meant for the ministry. He went to the Independents’ college at Bala, and had a chapel at Llanuwchllyn, and another at Oswestry. In 1892 he came to Swan Lane at Denbigh, and he stayed there for twenty-five years.[[dw]]",
    "He was there two years when his daughter was born.[[dw,rp]] They called her Dorothy Enid, and she was always known as Enid. Her mother was Mary Jane Davis.[[mt]]",
    "!! enid-denbigh",
    "It was a house of books. Her father wrote five of them while he was at work, and all but one in the years when she was growing up or away at college. There was a commentary on the Book of Amos, and one on the First Epistle of John, and a book on the Atonement. They were in Cymraeg (Welsh). He was chairman of the Union of Welsh Independents in 1916, and he helped to edit their magazine, Y Dysgedydd, until he died in 1920.[[dw]]",
    "What he wanted to do in those books, says the Dictionary of Welsh Biography, was to bring the science of his own time together with the faith of the chapels.[[dw]] His daughter went on to the science.",
    "Denbigh was a town of print as well. Thomas Gee had his press there. He brought out Y Gwyddoniadur, the great encyclopaedia in Cymraeg, in ten volumes, and his newspaper, Baner ac Amserau Cymru, had a great influence on the life of Wales. He died in 1898, when Enid Charles was a small child in the same town.[[ge,rp]]",
    "!! enid-castle",
    "-> person-thomas-gee.html | Thomas Gee of Denbigh, printer to the nation",
    "## Newnham",
    "In 1913 she went up to Newnham College, Cambridge, to read mathematics. She took the first part of the mathematical examination, which they call the Tripos, and then she changed to economics for the second.[[mt,rp]]",
    "A woman could sit those examinations, but the University would not give her a degree for them. The University had voted on it in 1897. The young men had let off rockets and thrown eggs outside the Senate House, and the women lost by 662 votes to 1,713. When it was over a mob marched on Newnham, and the doors and shutters were torn off the shops to make a bonfire in the market place. Cambridge did not give degrees to women until 1948.[[ca]]",
    "!! enid-newnham",
    "She finished in 1916 and went to Liverpool to study social science. By 1917 she was in London, organising for the women’s side of the trade unions.[[mt,rp]] She was a socialist and a feminist.[[mt]]",
    "In 1918 she married Lancelot Hogben, a zoologist whom she had known at Cambridge. She kept her own name, and it is the name on all her books.[[rp,mt,bk,cn]]",
    "## Montreal and Cape Town",
    "They had four children, and his work took them from place to place. In August 1925 they sailed for Quebec with three of the children, and he taught at McGill in Montreal. In January 1927 they went on to South Africa in a cargo boat.[[rp,mt]]",
    "It was at Cape Town, with a family to bring up, that she went back to her own work. She took a doctorate in physiology at the University there, and wrote papers on it afterwards.[[rp]] So she had mathematics, and economics, and now she knew how living bodies work as well.",
    "In 1930 they came back. Hogben had the new chair of Social Biology at the London School of Economics, and she became a research fellow in the same department.[[rp,mt]] It was her own subject that she took up there, and it was the study of births.",
    "## Nine Hundred Women",
    "She began by asking. The Practice of Birth Control came out in 1932, and it was made from the answers of nine hundred women.[[rp]]",
    "She thought that the change had come to stay, and that it was a good one. When people could choose, she wrote, it was ‘an advance in the amenities of civilized life’. She did not think that anybody would ever go back, or should.[[bk]] But she had seen where the numbers were going.",
    "Most people looked at the number of births and the number of deaths. There were more births than deaths, so all was well. She showed why this was wrong. A country may have a great many young mothers in it, because a great many girls were born thirty years before. It will have plenty of babies for a while, even if every mother has only one or two. Then the mothers grow old, and there are not enough daughters to come after them.[[bk]]",
    "The right question was a different one. How many daughters will a girl who is born today have, before she dies? If the answer is one, the people will keep up their numbers. Dr Kuczynski, a statistician whom she thanks in the book, had worked out the way to do it, and she set it out so that a student could follow.[[bk]] For England and Wales in 1933 the answer was about three-quarters.[[bk]]",
    "## The Twilight of Parenthood",
    "That was the book of 1934. She signed the introduction on 20 February, at Moretonhampstead in Devon, and it was called The Twilight of Parenthood.[[bk]]",
    "Two years later it was issued again as The Menace of Under-Population.[[bk]] The New York Times said that Miss Charles wrote ‘with vigor and cogency’, and that she had ‘a caustic humor’ at hand whenever she wanted it.[[rp]] She said that statistics showed clearly what people did when they had to choose between a baby and a Ford. They bought the Ford.[[bk]]",
    "She said why, too, and she did not blame the women. Children cost money, and they no longer earned any. A single man was about six times better off than a man with a wife and four children. Landlords did not want a big family in the house. Children held people back in their work.[[bk]] It was often said that it was the women who had decided it. She looked at the figures that she had, and found that the men were at least as determined to have few children as their wives were.[[bk]]",
    "In 1935 she worked out what might follow. She made three sums, and not one, and that was new.[[iu]] Suppose that things stayed as they were in 1933. Suppose that births went on falling. Suppose that they went back up to where they had been in 1931. The first gave Great Britain thirty million people by 1995. The second gave twenty million, and the third thirty-nine.[[iu]] In another of her sums births went on falling as fast as they had in Sweden, and the people of England and Wales came down from 40.6 million to 4.4 million in a hundred years.[[rp]]",
    "The hundred years are nearly up. There were about 62 million people in England and Wales in the middle of 2025.[[on]] The birth rate had already begun to turn when she wrote. The baby boom came, in Britain and over much of Europe, and nobody had expected it.[[wb]] But she had never said that her sums were a prophecy. She had put it in the book in so many words: ‘The business of science is not to predict but to prescribe.’[[bk]] She was showing people the road that they were on, so that they could turn off it.",
    "## Answering the Eugenists",
    "There was another kind of person writing about babies in those years. The eugenists were not afraid that there were too few. They were afraid that it was the wrong people who had them. The poor had big families and the professional classes had small ones, and so, they said, the nation was going downhill.[[bk]]",
    "The Eugenics Society spoke for them. The Population Investigation Committee, which Enid Charles worked with from 1935, had been started by the Society, though it soon moved away from it.[[rp]] In a long chapter of her book she took their arguments to pieces, one after another.[[bk]] The Royal Statistical Society says that she was among the first demographers to challenge eugenics.[[rr]] Even so, her book of 1934 accepted some eugenic ideas itself: she agreed that it would be desirable if people then classed as mentally defective did not become parents, and she wanted to see a ‘eugenic conscience’ grow.[[bk]]",
    "Was a poor mother less clever, because she had many children? There was no proof of it. She might be ‘not very different’, wrote Enid Charles, from an artist or a poet at work in a garret.[[bk]] Did the cleverest boys get the best trades? What settled it, in a study of boys from Hoxton, was the home and the money in it.[[bk]] People with few children got on in the world. That did not prove that they were cleverer. It was easier to get on with fewer children to feed.[[bk]]",
    "She was at her sharpest when it came to the lives of babies. Some of the eugenists wrote against spending money on the health of the poor. If the weak children died, they said, there would be fewer weak people. She called it an argument ‘hardly less foolish than insincere’.[[bk]] If it was right, she asked, why should the benefits of it not be extended ‘from Poplar to Mayfair’? ‘We have yet to hear,’ she wrote, ‘of the practising eugenist who conscientiously refuses medical attention to his own children.’[[bk]]",
    "Worry over the quality of the people, she said at the end of it, was ‘without sufficient basis’.[[bk]] That was printed in 1934.",
    "-> topic-science.html | Science in Wales, and the people who made it",
    "## The Families of Canada",
    "In 1937 they moved to Aberdeen, and there she had a research fellowship of her own.[[rp]] Then in 1940 she was asked to go to Canada, to study the birth rates there, and why they were so different from one people to another. She went, and she stayed until 1946. She worked at the Dominion Bureau of Statistics in Ottawa, which is now Statistics Canada.[[rp,rr]]",
    "There could not have been a better time. In the census of 1941 Canada asked three new questions of every woman who was married or had been. How old were you when you married? How many children have you had? How many of them are living?[[cn]] It was Enid Charles who was given the answers to read.",
    "The book that she made of them was printed in 1948, and it was Number One in the census series. ‘The monograph is the work of Dr. Enid Charles,’ said the head of the Bureau in the preface.[[cn]]",
    "She found that a woman between forty-five and fifty-five who had married had four children or a little over. If she waited five years longer before she married she had one child fewer. Families were bigger on the farm than in the town, bigger among Catholics than Protestants, and bigger where the mother had been to school for only a few years.[[cn]]",
    "The census sorted Canadians by what it called racial origin. She looked into it, and said that it had no biological meaning. What people really had in common was a language, a religion and the place that they came from, and so she used those instead.[[cn]]",
    "And there were the mothers behind the figures. She found nearly five hundred in Canada under sixty-five who had borne twenty-two children or more. She looked closely at a hundred of those families. Fewer than half of the children were alive.[[cn]] A very large family, she wrote, ‘can mean a glorious fulfilment or a woman dying before her time’.[[cn]]",
    "She lectured as well, at Carleton College in Ottawa. The slides of a talk given to the Royal Statistical Society in 2021 say that she was instrumental in developing the study of population in Canada.[[rp]]",
    "## The Hour of Birth",
    "She came back to Birmingham in 1946, and there was no post waiting for her. She was past fifty. The next year she was working in the statistics office of the City Council, and the year after that she was Reader in Demography at the University.[[rp]] In 1947 she was elected a fellow of the Royal Statistical Society.[[rr]]",
    "The city’s health visitors went from house to house to see every new baby, and wrote down what they found. She redesigned the record, so that the mother’s health, the birth, the house and the first five years of the child were all on the one form.[[rp]]",
    "One of the things that she looked into was an old question. Why are so many babies born at night? She took 12,359 births from the Birmingham records. They had to be sorted by hand, for the hour had never been punched on to the cards. She published the answer in 1953. Labour seemed to begin more readily, she wrote, ‘when the mother is at rest, if not actually asleep’.[[rp]] And then she said that she had raised many more questions than she could answer.[[rp]]",
    "## Asia",
    "In 1953 she was nearly sixty. She went out to work for the World Health Organization in many of the countries of South-East Asia.[[rp]] It was the kind of work that she had done in Birmingham, only the field was wider now. A doctor cannot tell if a clinic has done any good unless somebody has written down who was born and who died, and of what.",
    "She wrote report after report there, and they are hard to find now.[[rp]] She retired in 1959 and went to live in the United States, where her children were. Even then she went on working for the World Health Organization until 1962.[[rp]] The Royal Statistical Society’s report says that of all her work this did the most.[[rr]]",
    "She was against what America was doing in Vietnam, and in the end she left because of it. She came back to England and settled in Exeter, and she died there on 26 March 1972.[[rp]]",
    "## The Question She Asked",
    "In the Canadian book she says what she thought that knowledge was for. She had the words from Boyle, the old chemist, who valued no knowledge ‘but as it hath a tendency to use’.[[cn]] All her tables were made for that. She wanted mothers to live, and children to be wanted, and to have a house and enough to eat when they came.[[cn,bk]]",
    "England and Wales were still far above four million in 2025. All the same, in the year to the middle of 2025 there were only about 4,900 more births than deaths in the whole of the United Kingdom. In Wales there were more deaths than births.[[on]] It is Enid Charles’s old question come round again. She had asked it ninety years before, and she had gone on to ask the mothers of Birmingham and Canada for the answer. She was the minister’s daughter from Swan Lane, and she had four children of her own.[[bk,cn,rp,mt]]",
])

P_CY = _own([
    "Yn 1934 roedd digon o bobl ddysgedig yn dal i boeni bod y byd yn llenwi â gormod o blant. Yna daeth llyfr allan a ddywedai’r gwrthwyneb. Roedd yr awdur wedi gwneud y symiau. Yn ninasoedd Lloegr, yr Almaen, Llychlyn a’r Unol Daleithiau, meddai, nid oedd digon o fabanod yn cael eu geni mwyach i gymryd lle’r byw.[[bk]]",
    "Pan fydd car cyflym yn rhuthro i lawr rhiw heb frêc, ysgrifennodd, nid yw’n gysur clywed y gall yr olygfa fod yn hyfrytach ychydig lathenni ymlaen.[[bk]]",
    "Enid Charles oedd ei henw. Merch i weinidog capel yn Ninbych, yn Nyffryn Clwyd, oedd hi.[[rp,mt,dw]] Ymhen amser byddai’n cyfrif teuluoedd Canada, ac yn mynd allan i Asia dros Sefydliad Iechyd y Byd.[[rp,cn]]",
    "|| Ganed | Dinbych, 1894, yn Dorothy Enid Charles",
    "|| Rhieni | Y Parch. James Charles, gweinidog Lôn Swan, Dinbych, a Mary Jane Davis",
    "|| Addysg | Coleg Newnham, Caergrawnt, 1913–16; Lerpwl; PhD, Cape Town",
    "|| Llyfrau | The Practice of Birth Control, 1932; The Twilight of Parenthood, 1934; The Changing Size of the Family in Canada, 1948",
    "|| Canada | Dominion Bureau of Statistics, Ottawa, 1940–46",
    "|| Sefydliad Iechyd y Byd | De-ddwyrain Asia, o 1953; ymgynghorydd hyd 1962",
    "|| Bu farw | Caerwysg, 26 Mawrth 1972",
    "## Lôn Swan",
    "Un o Sir Gaerfyrddin oedd James Charles. Ganed ef ger Llanddowror yn 1846 a’i fagu ar fferm dair milltir o Gaerfyrddin, ac i’r weinidogaeth y bwriadwyd ef o’r dechrau. Aeth i goleg yr Annibynwyr yn y Bala, a bu ganddo gapel yn Llanuwchllyn, ac un arall yng Nghroesoswallt. Yn 1892 daeth i Lôn Swan yn Ninbych, ac yno y bu am bum mlynedd ar hugain.[[dw]]",
    "Roedd yno ers dwy flynedd pan aned ei ferch.[[dw,rp]] Dorothy Enid a roddwyd yn enw arni, ac wrth yr enw Enid yr adwaenid hi bob amser. Mary Jane Davis oedd ei mam.[[mt]]",
    "!! enid-denbigh",
    "Tŷ llyfrau oedd hwnnw. Ysgrifennodd ei thad bump ohonynt wrth ei waith, a phob un ond un yn y blynyddoedd pan oedd hi’n tyfu neu i ffwrdd yn y coleg. Roedd esboniad ar Lyfr Amos, ac un ar Epistol Cyntaf Ioan, a llyfr ar yr Iawn. Yn Gymraeg yr oeddent. Bu’n gadeirydd Undeb yr Annibynwyr yn 1916, a helpodd i olygu eu cylchgrawn, Y Dysgedydd, nes iddo farw yn 1920.[[dw]]",
    "Yr hyn y ceisiai ei wneud yn y llyfrau hynny, medd Y Bywgraffiadur Cymreig, oedd dod â gwyddoniaeth ei oes a ffydd y capeli at ei gilydd.[[dw]] Aeth ei ferch ymlaen at y wyddoniaeth.",
    "Tref argraffu oedd Dinbych hefyd. Yno yr oedd gwasg Thomas Gee. Ef a gyhoeddodd Y Gwyddoniadur, y gwyddoniadur mawr Cymraeg, mewn deg cyfrol, ac roedd dylanwad mawr gan ei bapur newydd, Baner ac Amserau Cymru, ar fywyd Cymru. Bu farw yn 1898, pan oedd Enid Charles yn blentyn bach yn yr un dref.[[ge,rp]]",
    "!! enid-castle",
    "-> person-thomas-gee.html | Thomas Gee o Ddinbych, argraffydd i’r genedl",
    "## Newnham",
    "Yn 1913 aeth i Goleg Newnham, Caergrawnt, i astudio mathemateg. Safodd ran gyntaf yr arholiad mewn mathemateg, y Tripos fel y’i gelwir, ac yna newidiodd i economeg ar gyfer yr ail.[[mt,rp]]",
    "Câi merch sefyll yr arholiadau hynny, ond ni roddai’r Brifysgol radd iddi amdanynt. Roedd wedi pleidleisio ar y peth yn 1897. Bu’r dynion ifanc yn tanio rocedi ac yn taflu wyau y tu allan i Dŷ’r Senedd, a cholli a wnaeth y merched, o 662 o bleidleisiau i 1,713. Wedyn gorymdeithiodd tyrfa ar Newnham, a rhwygwyd drysau a chaeadau oddi ar y siopau i wneud coelcerth yn y farchnad. Ni roddodd Caergrawnt raddau i ferched tan 1948.[[ca]]",
    "!! enid-newnham",
    "Gorffennodd yn 1916 ac aeth i Lerpwl i astudio gwyddor cymdeithas. Erbyn 1917 roedd yn Llundain, yn drefnydd dros adain y merched yn yr undebau llafur.[[mt,rp]] Roedd hi’n sosialydd ac yn ffeminydd.[[mt]]",
    "Yn 1918 priododd â Lancelot Hogben, swolegydd yr oedd wedi’i adnabod yng Nghaergrawnt. Cadwodd ei henw ei hun, a hwnnw yw’r enw ar ei llyfrau i gyd.[[rp,mt,bk,cn]]",
    "## Montreal a Cape Town",
    "Cawsant bedwar o blant, ac aeth ei waith ef â hwy o le i le. Ym mis Awst 1925 hwyliasant am Québec gyda thri o’r plant, a bu yntau’n dysgu yn McGill ym Montreal. Ym mis Ionawr 1927 aethant ymlaen i Dde Affrica mewn llong gargo.[[rp,mt]]",
    "Yn Cape Town, a theulu ganddi i’w fagu, yr aeth yn ôl at ei gwaith ei hun. Enillodd ddoethuriaeth mewn ffisioleg yn y Brifysgol yno, ac ysgrifennodd bapurau ar y pwnc wedyn.[[rp]] Felly roedd ganddi fathemateg, ac economeg, a bellach gwyddai sut y mae cyrff byw yn gweithio hefyd.",
    "Yn 1930 daethant yn ôl. Cafodd Hogben y gadair newydd mewn Bioleg Gymdeithasol yn Ysgol Economeg Llundain, a daeth hithau’n gymrawd ymchwil yn yr un adran.[[rp,mt]] Ei phwnc ei hun a gymerodd yno, sef astudio genedigaethau.",
    "## Naw Cant o Ferched",
    "Dechreuodd drwy ofyn. Daeth The Practice of Birth Control allan yn 1932, ac o atebion naw cant o ferched y gwnaed ef.[[rp]]",
    "Credai fod y newid wedi dod i aros, a’i fod yn un da. Pan allai pobl ddewis, ysgrifennodd, roedd hynny’n gam ymlaen mewn bywyd gwâr. Ni chredai yr âi neb byth yn ôl, nac y dylai neb.[[bk]] Ond roedd wedi gweld i ble’r oedd y rhifau’n mynd.",
    "Edrychai’r rhan fwyaf o bobl ar nifer y genedigaethau a nifer y marwolaethau. Roedd mwy o eni nag o farw, ac felly roedd popeth yn iawn. Dangosodd hi pam yr oedd hyn yn anghywir. Gall fod gan wlad lawer iawn o famau ifanc, am fod llawer iawn o ferched wedi’u geni ddeng mlynedd ar hugain ynghynt. Bydd ganddi ddigon o fabanod am sbel, hyd yn oed os un neu ddau sydd gan bob mam. Yna mae’r mamau’n heneiddio, ac nid oes digon o ferched i ddod ar eu hôl.[[bk]]",
    "Cwestiwn arall oedd yr un iawn. Sawl merch a gaiff geneth a enir heddiw, cyn iddi farw? Os un yw’r ateb, bydd y bobl yn cadw eu nifer. Roedd Dr Kuczynski, ystadegydd y mae’n diolch iddo yn y llyfr, wedi gweithio allan sut i wneud hyn, a gosododd hithau’r cyfan fel y gallai myfyriwr ei ddilyn.[[bk]] I Gymru a Lloegr yn 1933 tua thri chwarter oedd yr ateb.[[bk]]",
    "## The Twilight of Parenthood",
    "Hwnnw oedd llyfr 1934. Llofnododd y rhagymadrodd ar 20 Chwefror, ym Moretonhampstead yn Nyfnaint, a The Twilight of Parenthood oedd ei enw.[[bk]]",
    "Ddwy flynedd wedyn cyhoeddwyd ef eto fel The Menace of Under-Population.[[bk]] Dywedodd y New York Times fod Miss Charles yn ysgrifennu ag egni a nerth, a bod ganddi hiwmor miniog wrth law pryd bynnag y dymunai.[[rp]] Dywedodd hi fod yr ystadegau’n dangos yn eglur beth a wnâi pobl pan oedd yn rhaid dewis rhwng babi a Ford. Prynu’r Ford a wnaent.[[bk]]",
    "Dywedodd pam, hefyd, ac nid ar y merched y rhoddodd y bai. Costiai plant arian, ac nid enillent ddim mwyach. Roedd dyn sengl tua chwe gwaith yn well ei fyd na dyn â gwraig a phedwar o blant. Nid oedd landlordiaid am gael teulu mawr yn y tŷ. Roedd plant yn dal pobl yn ôl yn eu gwaith.[[bk]] Dywedid yn aml mai’r merched oedd wedi penderfynu’r peth. Edrychodd hi ar y ffigurau oedd ganddi, a chael bod y dynion o leiaf mor benderfynol â’u gwragedd o gael ychydig o blant.[[bk]]",
    "Yn 1935 gweithiodd allan beth a allai ddilyn. Gwnaeth dri swm, ac nid un, ac roedd hynny’n newydd.[[iu]] Beth pe bai pethau’n aros fel yr oeddent yn 1933? Beth pe bai’r genedigaethau’n dal i ostwng? Beth pe baent yn codi’n ôl i’r fan lle buont yn 1931? Rhoddai’r cyntaf 30 miliwn o bobl i Brydain Fawr erbyn 1995. Rhoddai’r ail 20 miliwn, a’r trydydd 39 miliwn.[[iu]] Mewn swm arall o’i heiddo daliai’r genedigaethau i ostwng mor gyflym ag y gwnaethant yn Sweden, a dôi pobl Cymru a Lloegr i lawr o 40.6 miliwn i 4.4 miliwn mewn can mlynedd.[[rp]]",
    "Mae’r can mlynedd bron ar ben. Roedd tua 62 miliwn o bobl yng Nghymru a Lloegr ganol 2025.[[on]] Roedd cyfradd y genedigaethau eisoes wedi dechrau troi pan oedd hi’n ysgrifennu. Daeth y cynnydd mawr, ym Mhrydain a thros lawer o Ewrop, a neb wedi’i ddisgwyl.[[wb]] Ond nid oedd hi erioed wedi dweud mai proffwydoliaeth oedd ei symiau. Roedd wedi’i roi yn y llyfr yn blaen: nid rhagweld yw gwaith gwyddoniaeth, ond dweud beth i’w wneud.[[bk]] Dangos i bobl y ffordd yr oeddent arni yr oedd hi, er mwyn iddynt allu troi oddi arni.",
    "## Ateb yr Ewgenegwyr",
    "Roedd math arall o bobl yn ysgrifennu am fabanod yn y blynyddoedd hynny. Nid ofni bod rhy ychydig yr oedd yr ewgenegwyr. Ofni yr oeddent mai’r bobl anghywir oedd yn eu cael. Roedd gan y tlawd deuluoedd mawr a chan y dosbarth proffesiynol rai bach, ac felly, meddent, roedd y genedl yn mynd ar i lawr.[[bk]]",
    "Y Gymdeithas Ewgeneg a siaradai drostynt. Y Gymdeithas honno oedd wedi cychwyn y Population Investigation Committee, y bu Enid Charles yn gweithio gydag ef o 1935, er iddo symud oddi wrthi’n fuan.[[rp]] Mewn pennod hir o’i llyfr tynnodd hi eu dadleuon yn ddarnau, y naill ar ôl y llall.[[bk]] Dywed y Gymdeithas Ystadegol Frenhinol ei bod ymhlith y demograffwyr cyntaf i herio ewgeneg.[[rr]] Er hynny, derbyniai ei llyfr yn 1934 rai syniadau ewgenig ei hun: cytunai hi y byddai’n ddymunol pe na bai pobl a ddosberthid bryd hynny’n feddyliol ddiffygiol yn dod yn rhieni, ac roedd am weld ‘cydwybod ewgenig’ yn tyfu.[[bk]]",
    "A oedd mam dlawd yn llai deallus, am fod ganddi lawer o blant? Nid oedd prawf o hynny. Efallai nad oedd yn wahanol iawn, ysgrifennodd Enid Charles, i arlunydd neu fardd wrth ei waith mewn garet.[[bk]] Ai’r bechgyn mwyaf deallus a gâi’r crefftau gorau? Yr hyn a benderfynai’r peth, mewn astudiaeth o fechgyn Hoxton, oedd y cartref a’r arian ynddo.[[bk]] Dôi pobl ag ychydig o blant ymlaen yn y byd. Nid oedd hynny’n profi eu bod yn fwy deallus. Roedd yn haws dod ymlaen â llai o blant i’w bwydo.[[bk]]",
    "Ar ei mwyaf miniog yr oedd hi wrth sôn am fywydau babanod. Ysgrifennai rhai o’r ewgenegwyr yn erbyn gwario arian ar iechyd y tlawd. Pe bai’r plant gwan yn marw, meddent, byddai llai o bobl wan. Dadl oedd honno, meddai hi, a oedd bron mor ffôl ag yr oedd yn ffuantus.[[bk]] Os oedd yn gywir, gofynnodd, pam na ddylid estyn ei bendithion o Poplar i Mayfair? Nid oedd neb eto wedi clywed, ysgrifennodd, am ewgenegydd a wrthodai feddyg i’w blant ei hun o ran cydwybod.[[bk]]",
    "Nid oedd sail ddigonol, meddai ar y diwedd, i’r pryder am ansawdd y bobl.[[bk]] Yn 1934 yr argraffwyd hynny.",
    "-> topic-science.html | Gwyddoniaeth yng Nghymru, a’r bobl a’i gwnaeth",
    "## Teuluoedd Canada",
    "Yn 1937 symudasant i Aberdeen, ac yno roedd ganddi gymrodoriaeth ymchwil ei hun.[[rp]] Yna yn 1940 gofynnwyd iddi fynd i Ganada, i astudio cyfraddau geni’r wlad, a pham yr oeddent mor wahanol o’r naill bobl i’r llall. Aeth, ac arhosodd hyd 1946. Gweithiai yn y Dominion Bureau of Statistics yn Ottawa, sef Statistics Canada erbyn hyn.[[rp,rr]]",
    "Ni allai fod wedi dod ar adeg well. Yng nghyfrifiad 1941 gofynnodd Canada dri chwestiwn newydd i bob gwraig a oedd yn briod neu a fu’n briod. Beth oedd eich oed yn priodi? Sawl plentyn a gawsoch? Sawl un ohonynt sy’n fyw?[[cn]] I Enid Charles y rhoddwyd yr atebion i’w darllen.",
    "Argraffwyd y llyfr a wnaeth ohonynt yn 1948, a Rhif Un yng nghyfres y cyfrifiad ydoedd. Gwaith Dr Enid Charles yw’r gyfrol, meddai pennaeth y Bureau yn y rhagair.[[cn]]",
    "Cafodd fod gan wraig briod rhwng 45 a 55 oed bedwar o blant neu ychydig dros hynny. Os arhosai bum mlynedd yn hwy cyn priodi, câi un plentyn yn llai. Roedd teuluoedd yn fwy ar y fferm nag yn y dref, yn fwy ymhlith Catholigion na Phrotestaniaid, ac yn fwy lle nad oedd y fam wedi cael ond ychydig flynyddoedd o ysgol.[[cn]]",
    "Byddai’r cyfrifiad yn dosbarthu pobl Canada yn ôl yr hyn a alwai’n darddiad hiliol. Edrychodd hi i mewn i’r peth, a dweud nad oedd iddo ystyr fiolegol. Iaith, crefydd a’r lle y daethant ohono oedd yn wirioneddol gyffredin rhwng pobl, ac felly defnyddiodd y rheini yn ei le.[[cn]]",
    "Ac roedd y mamau y tu ôl i’r ffigurau. Daeth o hyd i bron bum cant yng Nghanada dan bump a thrigain oed a oedd wedi geni dau ar hugain o blant neu ragor. Edrychodd yn fanwl ar gant o’r teuluoedd hynny. Roedd llai na hanner y plant yn fyw.[[cn]] Gall teulu mawr iawn, ysgrifennodd, fod yn gyflawniad gogoneddus, neu’n wraig yn marw cyn ei hamser.[[cn]]",
    "Bu’n darlithio hefyd, yng Ngholeg Carleton yn Ottawa. Dywed sleidiau darlith a roddwyd i’r Gymdeithas Ystadegol Frenhinol yn 2021 iddi fod yn allweddol yn natblygiad astudio poblogaeth yng Nghanada.[[rp]]",
    "## Awr y Geni",
    "Daeth yn ôl i Birmingham yn 1946, ac nid oedd swydd yn ei haros. Roedd hi dros ei hanner cant. Y flwyddyn wedyn roedd yn gweithio yn swyddfa ystadegau Cyngor y Ddinas, a’r flwyddyn ar ôl honno roedd yn Ddarllenydd mewn Demograffeg yn y Brifysgol.[[rp]] Yn 1947 etholwyd hi’n gymrawd o’r Gymdeithas Ystadegol Frenhinol.[[rr]]",
    "Âi ymwelwyr iechyd y ddinas o dŷ i dŷ i weld pob babi newydd, ac ysgrifennu’r hyn a welent. Ailgynlluniodd hi’r cofnod, fel bod iechyd y fam, yr enedigaeth, y tŷ a phum mlynedd cyntaf y plentyn i gyd ar yr un ffurflen.[[rp]]",
    "Un hen gwestiwn yr ymchwiliodd iddo oedd hwn. Pam y genir cynifer o fabanod yn y nos? Cymerodd 12,359 o enedigaethau o gofnodion Birmingham. Bu’n rhaid eu dosbarthu â llaw, gan nad oedd yr awr erioed wedi’i dyrnu ar y cardiau. Cyhoeddodd yr ateb yn 1953. Tueddai’r esgor i ddechrau’n haws, ysgrifennodd, pan fyddai’r fam yn gorffwys, os nad yn wir yn cysgu.[[rp]] Ac yna dywedodd ei bod wedi codi llawer mwy o gwestiynau nag y gallai eu hateb.[[rp]]",
    "## Asia",
    "Yn 1953 roedd hi bron yn drigain oed. Aeth allan i weithio i Sefydliad Iechyd y Byd mewn llawer o wledydd de-ddwyrain Asia.[[rp]] Yr un math o waith ydoedd ag a wnaethai yn Birmingham, ond bod y maes yn ehangach bellach. Ni all meddyg ddweud a wnaeth clinig unrhyw les oni bai fod rhywun wedi ysgrifennu pwy a aned a phwy a fu farw, ac o beth.",
    "Ysgrifennodd adroddiad ar ôl adroddiad yno, ac anodd cael gafael arnynt heddiw.[[rp]] Ymddeolodd yn 1959 a mynd i fyw i’r Unol Daleithiau, lle’r oedd ei phlant. Hyd yn oed wedyn daliodd i weithio i Sefydliad Iechyd y Byd hyd 1962.[[rp]] Dywed adroddiad y Gymdeithas Ystadegol Frenhinol mai hwn, o’i holl waith, a wnaeth fwyaf.[[rr]]",
    "Roedd hi yn erbyn yr hyn yr oedd America yn ei wneud yn Fietnam, ac yn y diwedd gadawodd o’r herwydd. Daeth yn ôl i Loegr ac ymgartrefu yng Nghaerwysg, ac yno y bu farw ar 26 Mawrth 1972.[[rp]]",
    "## Y Cwestiwn a Ofynnodd",
    "Yn y llyfr am Ganada mae’n dweud i beth yr oedd gwybodaeth yn dda, yn ei barn hi. Gan Boyle, yr hen gemegydd, y cafodd y geiriau. Nid oedd ef yn rhoi gwerth ar ddim gwybodaeth ond yr un a dueddai at ddefnydd.[[cn]] I hynny y gwnaed ei holl dablau. Roedd arni eisiau i famau fyw, ac i blant gael eu dymuno, a chael tŷ a digon i’w fwyta pan ddeuent.[[cn,bk]]",
    "Roedd poblogaeth Cymru a Lloegr yn dal ymhell dros bedair miliwn yn 2025. Er hynny, yn y flwyddyn hyd ganol 2025, dim ond tua 4,900 yn fwy a aned nag a fu farw yn y Deyrnas Unedig i gyd. Yng Nghymru bu farw mwy nag a aned.[[on]] Hen gwestiwn Enid Charles ydyw wedi dod yn ei ôl. Roedd hi wedi’i ofyn ddeng mlynedd a phedwar ugain ynghynt, ac aeth ymlaen i ofyn i famau Birmingham a Chanada am yr ateb. Hi oedd merch y gweinidog o Lôn Swan, ac roedd ganddi bedwar o blant ei hun.[[bk,cn,rp,mt]]",
])

STORY = dict(id="enid-charles-denbigh", era="modern", art="book", mins=12, figs=FIGS, people=[], places=[],
  links=[("person-thomas-gee.html", "Thomas Gee", "Thomas Gee"), ("town-denbigh.html", "Denbigh", "Dinbych"),
         ("topic-science.html", "Science in Wales", "Gwyddoniaeth yng Nghymru")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Enid Charles was born at Denbigh in 1894, the daughter of the minister of Swan Lane. She asked what would happen to a country that had too few children, and she took the arguments of the eugenists to pieces. Then she counted the families of Canada, and went to work for the World Health Organization.",
  sumCy="Yn Ninbych yn 1894 y ganed Enid Charles, yn ferch i weinidog Lôn Swan. Gofynnodd beth a ddigwyddai i wlad a chanddi rhy ychydig o blant, a thynnodd ddadleuon yr ewgenegwyr yn ddarnau. Yna cyfrifodd deuluoedd Canada, ac aeth i weithio i Sefydliad Iechyd y Byd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"enid-charles-denbigh": dict(cy_slug="enid-charles-dinbych", picture="c:Denbigh Library (geograph 4696820).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_B, "Enid Charles", "The Menace of Under-Population", "Watts & Co., London, 1936; first issued as The Twilight of Parenthood, 1934",
       "The book itself, free to read.", "Y llyfr ei hun, am ddim i’w ddarllen.", _BK),
      (_B, "Enid Charles", "The Changing Size of the Family in Canada", "Census Monograph No. 1, Dominion Bureau of Statistics, Ottawa, 1948",
       "The families of the census of 1941.", "Teuluoedd cyfrifiad 1941.", _CN),
      (_O, "Alison Macfarlane", "Enid Charles, 1894–1972", "Royal Statistical Society, 8 March 2021",
       "Her life and the study of the hour of birth.", "Ei bywyd ac astudiaeth awr y geni.", _RP),
      (_O, "Royal Statistical Society", "International Women’s Day webinar: report", "2021",
       "What she did for the study of population.", "Yr hyn a wnaeth dros astudio poblogaeth.", _RR),
      (_O, "Thomas Eirug Davies", "Charles, James (1846–1920)", "Dictionary of Welsh Biography",
       "Her father, the minister of Swan Lane.", "Ei thad, gweinidog Lôn Swan.", _DW),
      (_W, "MacTutor", "Lancelot Thomas Hogben", "University of St Andrews",
       "Her parents, her studies and the years abroad.", "Ei rhieni, ei hastudiaethau a’r blynyddoedd dramor.", _MT),
    ])}
