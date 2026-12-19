# -*- coding: utf-8 -*-
"""Ten-minute top-up (19 December 2026, the 101st anniversary of her death): Elizabeth Phillips Hughes, person page.
Adds her Carmarthen childhood, her years at Cheltenham and Newnham, the founding and building of the Cambridge Training
College for Women Teachers, her work for Wales and its university, the Barry years and a closing chapter, from Ged
Martin's history of the college's founding decade, the Dictionary of Welsh Biography (Megan Lewis, 1959), the Vale of
Glamorgan Council's Barry Women's Trail and the University of Wales. Appended by src/five.py after
ADD["person:elizabeth-phillips-hughes"] in src/five_b10a.py (five_ten files extend an existing key)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_c("teph-gedmartin", ("Ged Martin: the founding decade", "Ged Martin: y degawd cyntaf"),
   "The Cambridge Training College for Women Teachers: the founding decade 1885-1895",
   ("Ged Martin (basis of Hughes Hall Cambridge 1885-2010, 2011)", "Ged Martin (sail Hughes Hall Cambridge 1885-2010, 2011)"),
   ("Founded in 1885 by Frances Buss, headmistress of North London Collegiate School, and her deputy Sophie Bryant; first Principal Elizabeth Phillips Hughes; born in Carmarthen in 1851, daughter of the respected surgeon John Hughes, whose work to protect the army garrison from fevers brought by Irish Famine victims won him the personal thanks of the Duke of Wellington, and of whom it was said ‘there was scarcely any public or municipal office that he did not fill’; her maternal grandfather took the name Phillips in place of Levi on becoming a Christian; she made a good deal of her Welsh heritage; as a child in Carmarthen she was reared in Welsh and turned to English at about ten, which explains the story that she could scarcely read at ten; ‘having once made a start a year or two later, she left the rest of her generation behind her’; she toured Germany and Sweden to see teacher training and talked direct to German teachers; in 1888 she told a teachers’ conference that girls ‘should have a thorough knowledge of their own – not always given – and of one, or perhaps, two others’ and that ‘grammar ought to be founded on language rather than language on grammar’; in 1884 she argued that Welsh education should not be a mere replication of the English system; in later years active in the Eisteddfod movement, taking a bardic name that recalled Merlin (Myrddin) and Carmarthen; photographed in Japan in Welsh national costume, steeple hat and flannel petticoat; papers on the education of girls with special reference to Wales read for her at the 1883 and 1884 Eisteddfods; sent to Cheltenham Ladies’ College in her mid-twenties, on its staff as assistant mistress from 1877, trained in-house by Dorothea Beale, using her four years to gain Cambridge Local qualifications and study for South Kensington science examinations; ‘known to Miss Clough as an able woman, to Miss Beale as a gifted teacher’; at Newnham she started an evening class for local working men and a national association for assistant schoolmistresses; moral sciences held much psychology, from which she formed her views on child-centred teaching; in 1884 a First, the only one awarded that year; she refused the post at first, but Miss Buss told her it was a grand opportunity and that there was no one else to do it; accepted for twelve months at a salary of £100; on Monday 14 September 1885 Molly Thomas, the last of the fourteen students, arrived by cab at Crofton Cottages, Merton Street, Newnham Croft, where seven students lived with Miss Hughes, a housekeeper and a maid; ten years later she said the college started with ‘a large capital, in the shape of Infinite Faith’; first report: ‘the special object of our College was not so much to increase the information of the students, as to enable them to teach what they already knew’; every student gave a lecture to the college; voice training for speaking and singing; leave to give practice lessons to boys; ‘Miss Hughes’s sitting-room counted perhaps for more than the lecture-room’ (a student of 1891); prayers ‘as unsectarian as I can make them’, no distinction between members of the Church of England and others; in 1886 a letter to publishers brought 250 titles, a further appeal 150 in 1888, over 2,000 titles by 1891; 23 students in December 1888; two rented houses on Queen Anne Terrace by Parker’s Piece; seven houses by 1894; an impressive witness before the royal commission of 1894-95; the Wollaston Road building, east of Fenner’s, opened in 1895 by the Marquess of Ripon, who praised her for ‘carrying on a public institution so successfully without capital’ and wished she would take on one of his farms; on 9 April 1886, the last day of the first academic year, she cancelled classes so that Gladstone’s Home Rule speech of the night before could be read from The Times; Tetsu Yasui came from Japan in 1896, and Miss Hughes took her on a walking tour in the Alps; five years later Miss Yasui took her to Mount Fuji.",
    "Sefydlwyd yn 1885 gan Frances Buss, prifathrawes Ysgol Golegol Gogledd Llundain, a’i dirprwy Sophie Bryant; y Brifathrawes gyntaf oedd Elizabeth Phillips Hughes; ganed yng Nghaerfyrddin yn 1851, merch y llawfeddyg uchel ei barch John Hughes, a gafodd ddiolch personol Dug Wellington am ddiogelu’r garsiwn rhag twymynau a ddaeth gyda ffoaduriaid Newyn Iwerddon, ac y dywedid amdano nad oedd braidd unrhyw swydd gyhoeddus neu ddinesig na fu ynddi; cymerodd ei thaid ar ochr ei mam yr enw Phillips yn lle Levi wrth droi’n Gristion; gwnaeth lawer o’i threftadaeth Gymreig; yn blentyn yng Nghaerfyrddin magwyd hi yn Gymraeg a throdd at Saesneg tua deg oed, sy’n esbonio’r stori mai prin y gallai ddarllen yn ddeg; ‘wedi gwneud dechrau flwyddyn neu ddwy yn ddiweddarach, gadawodd weddill ei chenhedlaeth ar ei hôl’; teithiodd yr Almaen a Sweden i weld hyfforddi athrawon a siarad yn uniongyrchol ag athrawon yr Almaen; yn 1888 dywedodd wrth gynhadledd athrawon y dylai merched gael gwybodaeth drylwyr o’u hiaith eu hunain ac o un neu ddwy arall, ac y dylai gramadeg seilio ar iaith yn hytrach nag iaith ar ramadeg; yn 1884 dadleuodd na ddylai addysg Cymru fod yn gopi o’r drefn Seisnig; yn ei blynyddoedd olaf bu’n weithgar ym mudiad yr Eisteddfod, gydag enw barddol a gofiai Fyrddin a Chaerfyrddin; tynnwyd ei llun yn Japan yn y wisg Gymreig, het uchel a pheisiau gwlanen; darllenwyd ei phapurau ar addysg merched gan gyfeirio’n arbennig at Gymru yn eisteddfodau 1883 a 1884; aeth i Goleg y Merched, Cheltenham, yng nghanol ei hugeiniau, ac ymuno â’r staff yn athrawes gynorthwyol yn 1877, wedi’i hyfforddi yno gan Dorothea Beale, gan ennill cymwysterau Cambridge Local ac astudio ar gyfer arholiadau gwyddoniaeth South Kensington yn ei phedair blynedd; adwaenai Miss Clough hi fel menyw alluog a Miss Beale fel athrawes ddawnus; yn Newnham dechreuodd ddosbarth nos i weithwyr lleol a chymdeithas genedlaethol i athrawesau cynorthwyol; roedd llawer o seicoleg yn y gwyddorau moesol, ac o hyn y ffurfiodd ei barn ar addysgu sy’n dechrau o’r plentyn; dosbarth cyntaf yn 1884, yr unig un a ddyfarnwyd y flwyddyn honno; gwrthododd y swydd i ddechrau, ond dywedodd Miss Buss wrthi ei bod yn gyfle mawr ac nad oedd neb arall i’w gwneud; derbyniodd am ddeuddeg mis ar gyflog o £100; ddydd Llun 14 Medi 1885 cyrhaeddodd Molly Thomas, yr olaf o’r pedair myfyrwraig ar ddeg, mewn cab yn Crofton Cottages, Merton Street, Newnham Croft, lle bu saith o fyfyrwyr yn byw gyda Miss Hughes, howsgiper a morwyn; ddeng mlynedd wedyn dywedodd i’r coleg ddechrau â chyfalaf mawr ar ffurf Ffydd Ddiderfyn; ei hadroddiad cyntaf: nod arbennig y coleg oedd nid cynyddu gwybodaeth y myfyrwyr gymaint â’u galluogi i ddysgu’r hyn a wyddent eisoes; rhoddai pob myfyrwraig ddarlith i’r coleg; hyfforddi’r llais i siarad a chanu; caniatâd i roi gwersi ymarfer i fechgyn; ystafell eistedd Miss Hughes a gyfrifai fwy na’r ystafell ddarlithio (myfyrwraig 1891); gweddïau mor anenwadol ag y gallai, heb wahaniaeth rhwng aelodau Eglwys Loegr ac eraill; yn 1886 daeth llythyr at gyhoeddwyr â 250 o deitlau, apêl arall â 150 yn 1888, dros 2,000 o deitlau erbyn 1891; 23 o fyfyrwyr ym mis Rhagfyr 1888; dau dŷ ar rent yn Queen Anne Terrace ger Parker’s Piece; saith tŷ erbyn 1894; tyst trawiadol gerbron comisiwn brenhinol 1894-95; agorwyd adeilad Wollaston Road, i’r dwyrain o Fenner’s, yn 1895 gan Ardalydd Ripon, a’i chanmolodd am gynnal sefydliad cyhoeddus mor llwyddiannus heb gyfalaf; ar 9 Ebrill 1886, diwrnod olaf y flwyddyn gyntaf, canslodd y gwersi er mwyn darllen araith Gladstone ar Ymreolaeth o’r Times; daeth Tetsu Yasui o Japan yn 1896, ac aeth Miss Hughes â hi ar daith gerdded yn yr Alpau; bum mlynedd wedyn aeth Miss Yasui â hi i Fynydd Fuji."),
   "https://gedmartin.net/martinalia-mainmenu-3/232-the-cambridge-training-college-for-women-teachers")
_c("teph-dwb", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "Hughes, Elizabeth Phillips (1851 – 1925), educationalist",
   ("Megan Lewis, Dictionary of Welsh Biography (1959)", "Megan Lewis, Y Bywgraffiadur Cymreig (1959)"),
   ("Born 12 July 1851 at Carmarthen, daughter of John Hughes, surgeon, and Anne Hughes (née Phillips); on her mother’s side her descent was partly Jewish, and her brother Hugh Price Hughes attributed to this the liveliness of mind of himself and his sisters, who distinguished themselves in the professions; first principal of the Cambridge Training College for Women Teachers, 1885; retired to Barry in 1899; during her retirement she continued to work for the higher education of women and was an active member of the Association for Promoting the Education of Girls in Wales; writings include ‘A National Education and its Application to Wales’, ‘The Education of the Majority’ and ‘The Training of Teachers’, a matter of the greatest concern to her; her connection with the University of Wales was a long one, and she was the only woman on the committee which drafted its original charter; honorary LL.D., University of Wales, 1920; died 19 December 1925.",
    "Ganed 12 Gorffennaf 1851 yng Nghaerfyrddin, merch John Hughes, llawfeddyg, ac Anne Hughes (gynt Phillips); ar ochr ei mam roedd ei thras yn rhannol Iddewig, a phriodolai ei brawd Hugh Price Hughes i hyn fywiogrwydd meddwl ef a’i chwiorydd, a ragorodd yn y proffesiynau; prifathrawes gyntaf Coleg Hyfforddi Athrawesau Caergrawnt, 1885; ymddeolodd i’r Barri yn 1899; yn ei hymddeoliad parhaodd i weithio dros addysg uwch i fenywod a bu’n aelod gweithgar o’r Gymdeithas er Hyrwyddo Addysg Merched yng Nghymru; ymhlith ei hysgrifau mae ‘A National Education and its Application to Wales’, ‘The Education of the Majority’ a ‘The Training of Teachers’; bu ei chysylltiad â Phrifysgol Cymru yn un hir, a hi oedd yr unig fenyw ar y pwyllgor a ddrafftiodd ei siarter wreiddiol; LL.D. er anrhydedd, Prifysgol Cymru, 1920; bu farw 19 Rhagfyr 1925."),
   "https://biography.wales/article/s-HUGH-PHI-1851")
_c("teph-trail", ("Barry Women’s Trail", "Llwybr Menywod y Barri"),
   "Barry Women’s Trail (booklet), no. 14: Elizabeth Phillips Hughes MBE, 1851–1925",
   ("Vale of Glamorgan Council", "Cyngor Bro Morgannwg"),
   ("Special place of interest: Penrheol, 2 Park Road, Barry CF62 6NU, now Baltimore Care Home; Miss E P Hughes MBE was a well-known educationalist, becoming Principal of Cambridge College, and Hughes Hall, Cambridge, is named after her; she became Professor of English at three Japanese universities, where the Emperor presented her with a gift for her services to women’s education in that country; on her return to Barry she became the driving force in the establishment of the 20th Century Women’s Club, which had over 700 members in the 1930s.",
    "Man o ddiddordeb arbennig: Penrheol, 2 Park Road, y Barri CF62 6NU, Cartref Gofal Baltimore heddiw; addysgwraig adnabyddus oedd Miss E P Hughes MBE, a ddaeth yn Brifathrawes coleg yng Nghaergrawnt, ac mae Hughes Hall, Caergrawnt, wedi’i enwi ar ei hôl; daeth yn Athro Saesneg mewn tair prifysgol yn Japan, lle rhoddodd yr Ymerawdwr rodd iddi am ei gwasanaeth i addysg menywod yn y wlad honno; wedi dychwelyd i’r Barri hi oedd y grym y tu ôl i sefydlu Clwb Menywod yr 20fed Ganrif, a chanddo dros 700 o aelodau yn y 1930au."),
   "https://www.valeofglamorgan.gov.uk/Documents/Enjoying/Walking/Barry-Women-Trail-Booklet.pdf")
_c("teph-uw", ("University of Wales", "Prifysgol Cymru"), "History of the University of Wales",
   ("University of Wales", "Prifysgol Cymru"),
   ("The establishment of the University in 1893 was regarded as one of the most important political and social developments of the nineteenth century; the citizens of Wales, through the generosity of ordinary men and women, campaigned for the right to university education in their own country; the granting of a Royal Charter for a new national university signified a clear commitment to the people of Wales; a federal university of colleges at Aberystwyth, Bangor, Cardiff and later Swansea.",
    "Ystyrid sefydlu’r Brifysgol yn 1893 yn un o ddatblygiadau gwleidyddol a chymdeithasol pwysicaf y bedwaredd ganrif ar bymtheg; ymgyrchodd dinasyddion Cymru, drwy haelioni dynion a menywod cyffredin, dros yr hawl i addysg prifysgol yn eu gwlad eu hunain; roedd rhoi Siarter Frenhinol i brifysgol genedlaethol newydd yn ymrwymiad clir i bobl Cymru; prifysgol ffederal o golegau yn Aberystwyth, Bangor, Caerdydd ac yn ddiweddarach Abertawe."),
   "https://www.wales.ac.uk/about-us/history-university-wales")

ADD["person:elizabeth-phillips-hughes"] = dict(
    en=[
        "## A Surgeon’s Daughter of Carmarthen",
        "That life’s work had its roots in Carmarthen, in a house at the heart of the town’s public life. Her father, John "
        "Hughes, was a highly respected surgeon. When fevers came into the town with people fleeing the famine in Ireland, "
        "his work to protect the soldiers of the Carmarthen garrison won him the personal thanks of the Duke of Wellington, "
        "and it was said that there was scarcely any public or municipal office in the town that he did not fill at one "
        "time or another.[[cite:teph-gedmartin]]",
        "Her mother’s family brought another strand to the story. Her grandfather on that side had been born with the "
        "surname Levi and took the name Phillips when he became a Christian. Her brother Hugh Price Hughes believed that "
        "this mixture of descent gave him and his sisters their liveliness of mind, and the sisters, like him, made their "
        "mark in the professions.[[cite:teph-gedmartin,teph-dwb]]",
        "Elizabeth was brought up in Cymraeg (Welsh). Ged Martin, the historian of her college, explains the old family "
        "story that she could scarcely read at the age of ten: she was reading in a second language, for she turned to "
        "English at about the age when the question of sending her away to school arose. Once she had made a start, a year "
        "or two later, ‘she left the rest of her generation behind her’.[[cite:teph-gedmartin]]",
        "That start in two languages stayed with her. Speaking to a teachers’ conference in 1888, she said that girls "
        "‘should have a thorough knowledge of their own’ language, ‘and of one, or perhaps, two others’, and that ‘grammar "
        "ought to be founded on language rather than language on grammar’. In later years she toured Germany and Sweden to "
        "see teacher training at first hand, and talked direct to the German teachers.[[cite:teph-gedmartin]]",
        "## Learning to Teach at Cheltenham",
        "Her own schooling came late. She was in her mid-twenties when she went to Cheltenham Ladies’ College, and in 1877 "
        "she joined its staff as an assistant mistress. Its great principal, Dorothea Beale, trained her young teachers in "
        "the school itself, and Elizabeth used her four years there to pass the Cambridge Local examinations and to study "
        "for the science examinations of South Kensington.[[cite:teph-gedmartin]]",
        "By then she was known ‘to Miss Clough as an able woman, to Miss Beale as a gifted teacher’, and at Newnham College "
        "she was soon busy beyond her books. As a student she started an evening class for the working men of Cambridge, "
        "and a national association for assistant schoolmistresses.[[cite:teph-gedmartin]]",
        "Moral sciences at Cambridge took in a good deal of psychology, and from it she formed her belief that good "
        "teaching starts from the child. Her first class in 1884 was the only one awarded in that tripos that year.[[cite:teph-gedmartin]]",
        "## Fourteen Students and Infinite Faith",
        "The college itself was the plan of Frances Buss, headmistress of the North London Collegiate School, and her "
        "deputy, Sophie Bryant, who wanted educated women properly trained for teaching. Miss Buss chose Elizabeth Hughes to "
        "lead it. At first she refused outright, but Miss Buss told her that it was a grand opportunity and that there was "
        "no one else to do it, and so she accepted, for twelve months, at a salary of £100.[[cite:teph-gedmartin]]",
        "On Monday 14 September 1885 the last of the fourteen first students, Molly Thomas, arrived by cab at Crofton Cottages in Merton Street, "
        "Newnham Croft, a little row of brick houses on the edge of the town. The new principal lived there with seven of "
        "the students, a housekeeper and a maid. Ten years later she would say that the college had started with ‘a large "
        "capital, in the shape of Infinite Faith’.[[cite:teph-gedmartin]]",
        "Her aim was set out in her first report: ‘the special object of our College was not so much to increase the "
        "information of the students, as to enable them to teach what they already knew.’ Every student gave a lecture to "
        "the whole college, their voices were trained for speaking and singing, and she won leave for them to give practice "
        "lessons to boys as well as girls.[[cite:teph-gedmartin]]",
        "The heart of the college was her own room. ‘Miss Hughes’s sitting-room counted perhaps for more than the "
        "lecture-room,’ a student of 1891 recalled. She began each day with prayers ‘as unsectarian as I can make them’, and "
        "she allowed no distinction between members of the Church of England and those who were not.[[cite:teph-gedmartin]]",
        "## Building a College From Nothing",
        "Everything had to be built from nothing. There was no library at first, so in 1886 she wrote to the leading "
        "publishers and asked for books. They sent 250 titles, a second appeal in 1888 brought 150 more, and by 1891 the "
        "college had a working library of over 2,000 books.[[cite:teph-gedmartin]]",
        "The college soon outgrew its cottages. By December 1888 there were twenty-three students, and it moved to two "
        "rented houses on Queen Anne Terrace beside Parker’s Piece; by 1894 it was spread over seven houses. That year she "
        "was an impressive witness before the royal commission on secondary education.[[cite:teph-gedmartin]]",
        "Then came the new building on Wollaston Road, beside Fenner’s, the University cricket ground. When the Marquess of "
        "Ripon opened it in 1895, he praised Elizabeth Hughes for ‘carrying on a public institution so successfully without "
        "capital’, and said that he wished she would take on one of his farms and run it the same way.[[cite:teph-gedmartin]]",
        "## Wales and Its University",
        "All through her Cambridge years she kept her eyes on Wales. In 1884 she argued that the education of Wales should "
        "not be a mere copy of the English system, and her papers on the education of girls, with special reference to "
        "Wales, were read for her at the eisteddfodau of 1883 and 1884.[[cite:teph-gedmartin]]",
        "Wales was winning its own national university in those years. The people of Wales, through the generosity of "
        "ordinary men and women, had campaigned for the right to a university in their own country, and its royal charter "
        "in 1893 was one of the great achievements of the century. Elizabeth Hughes was the only woman on the committee "
        "that drafted that original charter.[[cite:teph-uw,teph-dwb]]",
        "In her later years she was active in the eisteddfod movement and took a bardic name that recalled the old tie "
        "between Myrddin and her home town of Carmarthen. On her visit to Japan she was even photographed in Welsh national "
        "costume, steeple hat and flannel petticoat and all.[[cite:teph-gedmartin]]",
        "The great questions of the day came into her college too. She was never shy of politics, and on 9 April 1886, the last "
        "day of the college’s first year, she cancelled classes so that a student could read aloud from The Times the "
        "speech in which Gladstone had brought in his Irish Home Rule Bill the evening before.[[cite:teph-gedmartin]]",
        "## The Barry Years",
        "When she left Cambridge in 1899, she made her home at Barry, in the house called Penrheol at 2 Park Road, which is "
        "now the Baltimore Care Home.[[cite:teph-trail,teph-dwb]]",
        "Her travels went on from there. She had taken Tetsu Yasui, her student from Japan, on a walking tour in the Alps, "
        "and five years later, when Elizabeth began her long visit to Japan, Yasui took her to Mount Fuji. In Japan she was "
        "professor of English at three universities, and the Emperor presented her with a gift for her service to the "
        "education of women in his country.[[cite:teph-gedmartin,teph-trail]]",
        "Back in Barry she was the driving force behind the founding of the 20th Century Women’s Club, which had over 700 "
        "members in the 1930s, and she kept working for the higher education of women as an active member of the "
        "Association for Promoting the Education of Girls in Wales. She was made an MBE, and the town counts her among its "
        "famous women on the Barry Women’s Trail.[[cite:teph-trail,teph-dwb]]",
        "## A Life Given to Teachers",
        "Her writing carried the same message to the end. In pamphlets and articles such as ‘The Education of the Majority’ "
        "and ‘The Training of Teachers’, the matter of greatest concern to her, she argued that the surest way to better "
        "schools was better-trained teachers. In 1920 the University of Wales, whose charter she had helped to draft, made "
        "her an honorary doctor of laws.[[cite:teph-dwb]]",
        "Elizabeth Phillips Hughes died at Barry on 19 December 1925. Her story runs from a surgeon’s house in Carmarthen, "
        "where a girl brought up in Cymraeg came late to her books, to a first class at Cambridge, a college built from two "
        "cottages and infinite faith, the charter of the national university of Wales and a chair in Tokyo. Since 1949 her "
        "name has stood on Hughes Hall, and every teacher trained there carries on the work that the surgeon’s daughter "
        "from Carmarthen began.[[cite:teph-dwb,f10a-hh-history]]",
    ],
    cy=[
        "## Merch y meddyg o Gaerfyrddin",
        "Yng Nghaerfyrddin y mae gwreiddiau gwaith ei hoes, mewn tŷ yng nghanol bywyd cyhoeddus y dref. Llawfeddyg uchel "
        "ei barch oedd ei thad, John Hughes. Pan ddaeth twymynau i’r dref gyda phobl a ffoai rhag y newyn yn Iwerddon, "
        "enillodd ei waith i ddiogelu milwyr garsiwn Caerfyrddin ddiolch personol Dug Wellington iddo, a dywedid nad oedd "
        "braidd unrhyw swydd gyhoeddus neu ddinesig yn y dref na fu ef ynddi rywbryd.[[cite:teph-gedmartin]]",
        "Daeth teulu ei mam ag edefyn arall i’r stori. Ganed ei thaid ar yr ochr honno â’r cyfenw Levi, a chymerodd yr "
        "enw Phillips pan ddaeth yn Gristion. Credai ei brawd Hugh Price Hughes mai’r cymysgedd hwn o dras a roddodd iddo "
        "ef a’i chwiorydd eu bywiogrwydd meddwl, a gwnaeth y chwiorydd, fel yntau, eu marc yn y proffesiynau.[[cite:teph-gedmartin,teph-dwb]]",
        "Yn Gymraeg y magwyd Elizabeth. Mae Ged Martin, hanesydd ei choleg, yn esbonio’r hen stori deuluol mai prin y "
        "gallai ddarllen yn ddeg oed: darllen mewn ail iaith yr oedd hi, gan iddi droi at Saesneg tua’r oed pan godai’r "
        "cwestiwn o’i hanfon i ffwrdd i’r ysgol. Wedi iddi wneud dechrau, flwyddyn neu ddwy yn ddiweddarach, ‘gadawodd "
        "weddill ei chenhedlaeth ar ei hôl’.[[cite:teph-gedmartin]]",
        "Arhosodd y dechrau hwnnw mewn dwy iaith gyda hi. Wrth siarad â chynhadledd athrawon yn 1888, dywedodd y dylai "
        "merched gael ‘gwybodaeth drylwyr o’u hiaith eu hunain’, ‘ac o un, neu efallai ddwy, arall’, ac ‘y dylai gramadeg "
        "seilio ar iaith yn hytrach nag iaith ar ramadeg’. Yn ddiweddarach teithiodd yr Almaen a Sweden i weld hyfforddi "
        "athrawon drosti ei hun, a siaradodd yn uniongyrchol ag athrawon yr Almaen.[[cite:teph-gedmartin]]",
        "## Dysgu dysgu yn Cheltenham",
        "Daeth ei haddysg ei hun yn hwyr. Roedd yng nghanol ei hugeiniau pan aeth i Goleg y Merched, Cheltenham, ac yn "
        "1877 ymunodd â’r staff yn athrawes gynorthwyol. Byddai prifathrawes fawr y coleg, Dorothea Beale, yn hyfforddi ei "
        "hathrawon ifanc yn yr ysgol ei hun, a defnyddiodd Elizabeth ei phedair blynedd yno i basio arholiadau Cambridge "
        "Local ac i astudio ar gyfer arholiadau gwyddoniaeth South Kensington.[[cite:teph-gedmartin]]",
        "Erbyn hynny roedd Miss Clough yn ei hadnabod ‘fel menyw alluog’ a Miss Beale ‘fel athrawes ddawnus’, ac yng "
        "Ngholeg Newnham buan y bu’n brysur y tu hwnt i’w llyfrau. Yn fyfyrwraig dechreuodd ddosbarth nos i weithwyr "
        "Caergrawnt, a chymdeithas genedlaethol i athrawesau cynorthwyol.[[cite:teph-gedmartin]]",
        "Roedd llawer o seicoleg yn y gwyddorau moesol yng Nghaergrawnt, ac ohono y ffurfiodd ei chred fod addysgu da yn "
        "dechrau o’r plentyn. Ei dosbarth cyntaf yn 1884 oedd yr unig un a ddyfarnwyd yn y tripos hwnnw y flwyddyn honno.[[cite:teph-gedmartin]]",
        "## Pedair ar ddeg o fyfyrwyr a ffydd ddiderfyn",
        "Cynllun Frances Buss, prifathrawes Ysgol Golegol Gogledd Llundain, a’i dirprwy, Sophie Bryant, oedd y coleg ei "
        "hun, gan eu bod am weld menywod addysgedig yn cael eu hyfforddi’n iawn i ddysgu. Dewisodd Miss Buss Elizabeth "
        "Hughes i’w arwain. Gwrthododd yn blwmp ac yn blaen i ddechrau, ond dywedodd Miss Buss wrthi ei fod yn gyfle mawr ac "
        "nad oedd neb arall i’w wneud, ac felly derbyniodd, am ddeuddeg mis, ar gyflog o £100.[[cite:teph-gedmartin]]",
        "Ddydd Llun 14 Medi 1885 cyrhaeddodd yr olaf o’r pedair myfyrwraig ar ddeg cyntaf, Molly Thomas, mewn cab yn Crofton Cottages yn Merton "
        "Street, Newnham Croft, rhes fach o dai brics ar gyrion y dref. Yno bu’r brifathrawes newydd yn byw gyda saith o’r "
        "myfyrwyr, howsgiper a morwyn. Ddeng mlynedd yn ddiweddarach dywedodd i’r coleg ddechrau â ‘chyfalaf mawr, ar ffurf "
        "Ffydd Ddiderfyn’.[[cite:teph-gedmartin]]",
        "Gosododd ei nod yn ei hadroddiad cyntaf: ‘nid cynyddu gwybodaeth y myfyrwyr oedd nod arbennig ein Coleg gymaint "
        "â’u galluogi i ddysgu’r hyn a wyddent eisoes.’ Rhoddai pob myfyrwraig ddarlith i’r coleg cyfan, hyfforddid eu "
        "lleisiau i siarad ac i ganu, ac enillodd hi ganiatâd iddynt roi gwersi ymarfer i fechgyn yn ogystal â merched.[[cite:teph-gedmartin]]",
        "Calon y coleg oedd ei hystafell ei hun. ‘Efallai fod ystafell eistedd Miss Hughes yn cyfrif am fwy na’r ystafell "
        "ddarlithio,’ cofiai myfyrwraig o 1891. Dechreuai bob dydd â gweddïau ‘mor anenwadol ag y gallaf eu gwneud’, ac ni "
        "chaniatâi unrhyw wahaniaeth rhwng aelodau Eglwys Loegr a’r rhai nad oeddent.[[cite:teph-gedmartin]]",
        "## Codi coleg o ddim",
        "Roedd yn rhaid codi popeth o ddim. Nid oedd llyfrgell ar y dechrau, felly yn 1886 ysgrifennodd at y prif "
        "gyhoeddwyr i ofyn am lyfrau. Anfonasant 250 o deitlau, daeth apêl arall yn 1888 â 150 yn rhagor, ac erbyn 1891 "
        "roedd gan y coleg lyfrgell waith o dros 2,000 o lyfrau.[[cite:teph-gedmartin]]",
        "Buan y tyfodd y coleg yn rhy fawr i’w fythynnod. Erbyn Rhagfyr 1888 roedd yno dair ar hugain o fyfyrwyr, a "
        "symudodd i ddau dŷ ar rent yn Queen Anne Terrace ger Parker’s Piece; erbyn 1894 roedd ar wasgar mewn saith tŷ. Y "
        "flwyddyn honno bu’n dyst trawiadol gerbron y comisiwn brenhinol ar addysg uwchradd.[[cite:teph-gedmartin]]",
        "Yna daeth yr adeilad newydd yn Wollaston Road, ger Fenner’s, maes criced y Brifysgol. Pan agorodd Ardalydd Ripon "
        "ef yn 1895, canmolodd Elizabeth Hughes am ‘gynnal sefydliad cyhoeddus mor llwyddiannus heb gyfalaf’, a dywedodd yr "
        "hoffai iddi gymryd un o’i ffermydd ef a’i rhedeg yn yr un modd.[[cite:teph-gedmartin]]",
        "## Cymru a’i phrifysgol",
        "Drwy gydol ei blynyddoedd yng Nghaergrawnt cadwodd ei llygaid ar Gymru. Yn 1884 dadleuodd na ddylai addysg Cymru "
        "fod yn ddim ond copi o’r drefn Seisnig, a darllenwyd ei phapurau ar addysg merched, gan gyfeirio’n arbennig at "
        "Gymru, ar ei rhan yn eisteddfodau 1883 a 1884.[[cite:teph-gedmartin]]",
        "Roedd Cymru’n ennill ei phrifysgol genedlaethol ei hun yn y blynyddoedd hynny. Bu pobl Cymru, drwy haelioni dynion "
        "a menywod cyffredin, yn ymgyrchu dros yr hawl i brifysgol yn eu gwlad eu hunain, ac roedd ei siarter frenhinol yn "
        "1893 yn un o gampau mawr y ganrif. Elizabeth Hughes oedd yr unig fenyw ar y pwyllgor a ddrafftiodd y siarter "
        "wreiddiol honno.[[cite:teph-uw,teph-dwb]]",
        "Yn ei blynyddoedd olaf bu’n weithgar ym mudiad yr eisteddfod a chymerodd enw barddol a gofiai’r hen gwlwm rhwng "
        "Myrddin a’i thref enedigol, Caerfyrddin. Ar ei hymweliad â Japan tynnwyd ei llun hyd yn oed yn y wisg Gymreig, yn "
        "het uchel a pheisiau gwlanen a’r cyfan.[[cite:teph-gedmartin]]",
        "Daeth cwestiynau mawr y dydd i mewn i’w choleg hefyd. Nid oedd byth yn swil o wleidyddiaeth, ac ar 9 Ebrill 1886, "
        "diwrnod olaf blwyddyn gyntaf y coleg, canslodd y gwersi er mwyn i fyfyrwraig ddarllen yn uchel o’r Times yr araith "
        "y cyflwynodd Gladstone ei Fesur Ymreolaeth i Iwerddon ynddi y noson cynt.[[cite:teph-gedmartin]]",
        "## Blynyddoedd y Barri",
        "Pan adawodd Gaergrawnt yn 1899, gwnaeth ei chartref yn y Barri, yn y tŷ o’r enw Penrheol yn 2 Park Road, sydd "
        "heddiw’n Gartref Gofal Baltimore.[[cite:teph-trail,teph-dwb]]",
        "Aeth ei theithiau yn eu blaen oddi yno. Roedd wedi mynd â Tetsu Yasui, ei myfyrwraig o Japan, ar daith gerdded yn "
        "yr Alpau, a bum mlynedd yn ddiweddarach, pan ddechreuodd Elizabeth ar ei hymweliad hir â Japan, aeth Yasui â hi i "
        "Fynydd Fuji. Yn Japan bu’n athro Saesneg mewn tair prifysgol, a rhoddodd yr Ymerawdwr rodd iddi am ei gwasanaeth i "
        "addysg menywod yn ei wlad.[[cite:teph-gedmartin,teph-trail]]",
        "Yn ôl yn y Barri hi oedd y grym y tu ôl i sefydlu Clwb Menywod yr 20fed Ganrif, a chanddo dros 700 o aelodau yn y "
        "1930au, a daliodd ati i weithio dros addysg uwch i fenywod yn aelod gweithgar o’r Gymdeithas er Hyrwyddo Addysg "
        "Merched yng Nghymru. Fe’i gwnaed yn MBE, ac mae’r dref yn ei chyfrif ymhlith ei menywod enwog ar Lwybr Menywod y "
        "Barri.[[cite:teph-trail,teph-dwb]]",
        "## Oes dros athrawon",
        "Cariodd ei hysgrifau yr un neges hyd y diwedd. Mewn pamffledi ac erthyglau fel ‘The Education of the Majority’ a "
        "‘The Training of Teachers’, y pwnc a oedd agosaf at ei chalon, dadleuodd mai’r ffordd sicraf at ysgolion gwell oedd "
        "athrawon wedi’u hyfforddi’n well. Yn 1920 gwnaeth Prifysgol Cymru, y bu hi’n helpu i ddrafftio ei siarter, hi’n "
        "ddoethur yn y gyfraith er anrhydedd.[[cite:teph-dwb]]",
        "Bu farw Elizabeth Phillips Hughes yn y Barri ar 19 Rhagfyr 1925. Mae ei stori’n rhedeg o dŷ meddyg yng "
        "Nghaerfyrddin, lle daeth merch a fagwyd yn Gymraeg yn hwyr at ei llyfrau, i ddosbarth cyntaf yng Nghaergrawnt, "
        "coleg a godwyd o ddau fwthyn a ffydd ddiderfyn, siarter prifysgol genedlaethol Cymru a chadair yn Tokyo. Er 1949 "
        "mae ei henw ar Neuadd Hughes, ac mae pob athro a hyfforddir yno’n parhau’r gwaith a ddechreuodd merch y meddyg o "
        "Gaerfyrddin.[[cite:teph-dwb,f10a-hh-history]]",
    ],
)
