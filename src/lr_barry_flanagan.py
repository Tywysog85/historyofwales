"""Barry Flanagan of Prestatyn, sculptor of hares: a long read (story-barry-flanagan-hare-sculptor.html). For 11 January 2027.

Born 11 January 1941, died 31 August 2009. His sculptures are in copyright: the pictures here are of places and of a medieval shrine, none of them his work.
Read for this page (no Wikipedia): The Irish Times, 5 September 2009 and 1 July 2006; Catherine Lampert, The Guardian, 2009; Tate Etc., 2011; The Art Newspaper, 2004; Tate Britain, 2011;
Waddington Custot chronology; Galerie Lelong biography; IMMA, 2006; Sotheby’s; Dictionary of Welsh Biography (George Ewart Evans).
Sources differ: his father worked for Warner Brothers (The Guardian); both parents worked in variety theatre (Tate Etc.). The page gives both.
Museum Wales blocked its page on Small Nijinsky Hare; the National Museum’s holding is cited from the Waddington list only.
"""
from lrkit import SA4, fig, sources

BY3_ = ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0/")
BY4_ = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-bfl-")
_IT = "https://www.irishtimes.com/news/sculptor-whose-giant-hares-took-over-dublin-1.732736"
_CH = "https://www.irishtimes.com/news/chasing-the-hare-1.1024927"
_GDN = "https://www.theguardian.com/artanddesign/2009/sep/01/barry-flanagan-obituary"
_TE = "https://www.tate.org.uk/tate-etc/issue-23-autumn-2011/poet-life-and-sculpture"
_TB = "https://www.tate.org.uk/whats-on/tate-britain/barry-flanagan-early-works-1965-1982"
_TAN = "https://www.theartnewspaper.com/2004/03/01/interview-with-barry-flanagan-on-his-fascination-with-bronze-a-tradesman-not-an-artist"
_WAD = "https://www.waddingtoncustot.com/usr/library/documents/main/35/flanagan.pdf"
_LEL = "https://www.galerie-lelong.com/files/artistes/ART73470378273844H64H/Biographie_OL_Barry_Flanagan_EN.pdf"
_IMMA = "https://imma.ie/whats-on/barry-flanagan-sculpture-1965-2005/"
_SOTH = "https://www.sothebys.com/en/artists/barry-flanagan"
_LOT = "https://sothebys.com/en/auctions/ecatalogue/2010/20th-century-british-art-l10141/lot.130.html"
_DWB = "https://biography.wales/article/s6-EVAN-EWA-1909"

FIGS = {
    "bfl-prestatyn": fig("Prestatyn Overview.jpg", "WelshOfWallStreet", SA4,
        "Prestatyn, between the hills and the sea. Barry Flanagan was born in the town on 11 January 1941",
        "Prestatyn, rhwng y bryniau a’r môr. Yn y dref y ganed Barry Flanagan ar 11 Ionawr 1941", 1080, 810),
    "bfl-abercynon": fig("ThornHotelAbercynon.jpg", "Darren Wyn Rees at Aberdare Blog", BY3_,
        "The Thorn Hotel, Abercynon. George Ewart Evans, who wrote The Leaping Hare with David Thomson, was born in Abercynon in 1909",
        "Gwesty’r Thorn, Abercynon. Yn Abercynon, yn 1909, y ganed George Ewart Evans, awdur The Leaping Hare gyda David Thomson", 1280, 853),
    "bfl-shrine": fig("The Shrine of St Melangell, St Melangell's Church, Pennant Melangell, Wales.jpg", "Rosser1954", BY4_,
        "The shrine of Saint Melangell, protector of hares, in the church at Pennant Melangell",
        "Creirfa Santes Melangell, nawddsantes yr ysgyfarnogod, yn eglwys Pennant Melangell", 1054, 1000),
}

CITES = dict([
    _src("it", "The Irish Times, 2009", "The Irish Times, 2009", "Sculptor whose giant hares took over Dublin", "The Irish Times, 5 September 2009", "The Irish Times, 5 Medi 2009",
         "Born in Prestatyn on 11 January 1941, one of four children; the life, the hares, the dance pieces and Dublin.", "Ganed ym Mhrestatyn ar 11 Ionawr 1941, yn un o bedwar o blant; y bywyd, yr ysgyfarnogod, y dawnsiau a Dulyn.", _IT),
    _src("ch", "Aidan Dunne, The Irish Times, 2006", "Aidan Dunne, The Irish Times, 2006", "Chasing the hare", "Aidan Dunne, The Irish Times, 1 July 2006", "Aidan Dunne, The Irish Times, 1 Gorffennaf 2006",
         "Flanagan on the bronze shop, on rabbits, and on being outrun by the hare.", "Flanagan ar y gweithdy efydd, ar gwningod, ac ar gael ei adael ar ôl gan yr ysgyfarnog.", _CH),
    _src("gdn", "Catherine Lampert, The Guardian, 2009", "Catherine Lampert, The Guardian, 2009", "Barry Flanagan", "Catherine Lampert, The Guardian, 1 September 2009", "Catherine Lampert, The Guardian, 1 Medi 2009",
         "The dunes of his childhood, the sand, the foundry at Bow, and the first hare.", "Twyni ei blentyndod, y tywod, y ffowndri yn Bow, a’r ysgyfarnog gyntaf.", _GDN),
    _src("te", "Tate Etc., 2011", "Tate Etc., 2011", "The poet of life and sculpture", "Tate Etc., issue 23, autumn 2011", "Tate Etc., rhifyn 23, hydref 2011",
         "A friend remembers him in Bristol: the bakery, the sacking, the building sites, and the outline of the hare.", "Cyfaill yn ei gofio ym Mryste: y becws, y sachau, y safleoedd adeiladu, ac amlinell yr ysgyfarnog.", _TE),
    _src("tb", "Tate Britain, 2011", "Tate Britain, 2011", "Barry Flanagan: Early Works 1965–1982", "Tate Britain, 2011–12", "Tate Britain, 2011–12",
         "The early work in cloth, plaster, sand, hessian and rope.", "Y gwaith cynnar mewn brethyn, plastr, tywod, hesian a rhaff.", _TB),
    _src("tan", "The Art Newspaper, 2004", "The Art Newspaper, 2004", "Interview with Barry Flanagan on his fascination with bronze: a tradesman, not an artist", "The Art Newspaper, 1 March 2004", "The Art Newspaper, 1 Mawrth 2004",
         "His own words on The Leaping Hare, the foundry and the underdog.", "Ei eiriau ei hun am The Leaping Hare, y ffowndri a’r gwannaf.", _TAN),
    _src("wad", "Waddington Custot", "Waddington Custot", "Barry Flanagan: Biography", "Waddington Custot, London", "Waddington Custot, Llundain",
         "Every exhibition year by year, with those at Bangor, Llandudno, Mold, Swansea, Rhyl and Cardiff.", "Pob arddangosfa fesul blwyddyn, gan gynnwys Bangor, Llandudno, yr Wyddgrug, Abertawe, y Rhyl a Chaerdydd.", _WAD),
    _src("lel", "Galerie Lelong", "Galerie Lelong", "Barry Flanagan", "Galerie Lelong, Paris", "Galerie Lelong, Paris",
         "The soft sculpture of 1965, Park Avenue, and the exhibition at Ruthin in 2025.", "Cerflun meddal 1965, Park Avenue, a’r arddangosfa yn Rhuthun yn 2025.", _LEL),
    _src("imma", "Irish Museum of Modern Art, 2006", "Amgueddfa Celf Fodern Iwerddon, 2006", "Barry Flanagan: Sculpture 1965–2005", "Irish Museum of Modern Art, 2006", "Amgueddfa Celf Fodern Iwerddon, 2006",
         "Fifty works at Kilmainham and ten bronzes in O’Connell Street.", "Hanner cant o weithiau yn Kilmainham a deg efydd yn O’Connell Street.", _IMMA),
    _src("soth", "Sotheby’s", "Sotheby’s", "Barry Flanagan", "Sotheby’s, biography", "Sotheby’s, bywgraffiad",
         "The music hall performers, stunt artists and acrobats in his family.", "Perfformwyr theatr gerdd, styntwyr ac acrobatiaid ei deulu.", _SOTH),
    _src("lot", "Sotheby’s, 2010", "Sotheby’s, 2010", "Barry Flanagan, Left Handed Drummer", "Sotheby’s, 20th Century British Art, 2010", "Sotheby’s, 20th Century British Art, 2010",
         "Quotes his interviews with Judith Bumpus and with the BBC in 1982.", "Yn dyfynnu ei sgyrsiau â Judith Bumpus ac â’r BBC yn 1982.", _LOT),
    _src("dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Evans, George Ewart (1909–1988), writer and oral historian", "Gareth W. Williams, Dictionary of Welsh Biography", "Gareth W. Williams, Y Bywgraffiadur Cymreig",
         "Abercynon, the miners on the hill, Suffolk, and his death on 11 January 1988.", "Abercynon, y glowyr ar y mynydd, Suffolk, a’i farw ar 11 Ionawr 1988.", _DWB),
])

TITLE = "Barry Flanagan: The Prestatyn Sculptor Who Made Hares Dance"
TITLE_CY = "Barry Flanagan: Gŵr Prestatyn a’r Ysgyfarnogod Efydd"

P_EN = _own([
    "In the summer of 2006 there were hares in the middle of Dublin. They were on O’Connell Street, ten of them, and they were very large, and made of bronze. Others were in the grounds of the Irish Museum of Modern Art. They danced, and played the drum, and sat and thought.[[it,imma,ch]] ‘People ask me all the time why I make sculptures of rabbits,’ said the man who had made them.[[ch]]",
    "He was Barry Flanagan, and he was born at Prestatyn. Few works of art of his time were so quickly recognised as his hares, and they had stood on Park Avenue in New York.[[it,gdn]] But he had not always made hares. He had once been known for a heap of sand.",
    "|| Who | Barry Flanagan, sculptor",
    "|| Born | Prestatyn, 11 January 1941",
    "|| Died | Ibiza, 31 August 2009, aged 68",
    "|| Known for | Bronze hares, from 1979",
    "|| Before that | Sand, rope, sacking and sticks",
    "|| Honours | Britain’s sculptor at the Venice Biennale, 1982; Royal Academician and OBE, 1991",
    "|| In Wales | The collection of the National Museum in Cardiff",
    "## Prestatyn",
    "Prestatyn is where Offa’s Dyke Path comes down to the sea, after a hundred and seventy-seven miles.[[cite:g11-nt-offa]] It has a sandy beach.[[cite:t3a-lewis-prestatyn]] And it once had bronze. In Roman times, from about AD 100, there were smiths working in bronze there. There was a bath-house beside them, and one of its tiles still has the marks of a dog’s paws on it.[[cite:g24-coflein-prestatynroman,g24-ptc-bathhouse]]",
    "!! bfl-prestatyn",
    "-> town-prestatyn.html | Prestatyn, from the Romans to the seaside",
    "Barry Flanagan was born there on 11 January 1941, one of the four children of Bill and Monica Flanagan.[[it]] They were Irish people, and they were in the theatre. They worked in variety, and went from town to town.[[te]] There were music hall artists in the family, and stunt men, and acrobats.[[soth]] His father had a job with Warner Brothers, the film company, at Liverpool.[[gdn]] His grandfather had been a shipwright, from Cork.[[it]]",
    "It is worth remembering the acrobats. When he was a famous man, and his hares were balancing on bells and on the points of pyramids, some very learned things were written about them.",
    "He played in the sand dunes near his home, and he did not forget them.[[gdn]] But the family did not stay. They moved, and moved again, all through his childhood, and he was sent to boarding school in Sussex.[[te,gdn]]",
    "## A Sculptor at Seventeen",
    "In 1957 he went to the College of Art at Birmingham, to be an architect. He soon changed over to sculpture. ‘I was a fully fledged sculptor from the age of 17,’ he said. ‘I stepped right into it and embraced the physical world.’[[gdn]] They taught him the old skills there, drawing and carving, modelling and casting.[[ch]]",
    "Then he had to earn his living. He worked for frame-makers, for builders and for bakers.[[gdn]] He was a labourer on building sites in Bristol, and on a bank that they were putting up in Montreal. In 1962 and 1963 he was on the night shift at Parkers Bakery in Bristol. The tins came at him out of the dark in stacks nearly as high as a man, too hot to touch, and he had to handle them in gloves made of sacking. When he had cleared one stack and turned round there was another.[[te]]",
    "Most people would try to forget a job like that. He was taking note of it. He was learning what sacking is like, and what a stack is, and how sand lies when it has been tipped out of a barrow. He called these things his recipes.[[gdn]] They were all going to be used.[[te]]",
    "## One Hundredweight of Sand",
    "He got a grant, and in 1964 he went to St Martin’s School of Art in London.[[wad,tan]] He had been there before, at an evening class, in the summer of 1961. The sculptor Anthony Caro gave each of them a piece of wire and told them to make a sculpture of a ‘ZABAUUUM’.[[gdn]]",
    "Flanagan made something soft. He sewed up shapes out of cloth, and filled them with plaster or with sand. His tutor was the sculptor Phillip King. King thought him a deep thinker already, and wrote that his work was surprising, and was likely to remain challenging.[[gdn]] One of these soft pieces, which he made in 1965 while he was still a student, was bought by the Tate Gallery.[[lel]]",
    "Across the Charing Cross Road from the college there was a shop called Better Books, and the poets met there. He liked their company better than that of other artists. He helped to bring out a college magazine, five numbers of it, called Silâns, which is the French word for silence spelled as it sounds.[[gdn]] He was given a magazine about Alfred Jarry, a French writer who had invented a science of imaginary solutions, and Jarry was his hero from that day on.[[gdn,ch]] He would have liked to be an actor, he said, but he was too self-conscious. He had acted twice in his life, once as an old man, and once as a Welsh housewife.[[ch]]",
    "In August 1966 he had an exhibition of his own, at the Rowan Gallery in London. He poured a hundredweight of sand on to the floor, and scooped it four times from the middle. That was the sculpture. The soft curves in it, he said, put him in mind of the dunes near his childhood home, where he used to play.[[gdn]]",
    "So there was something of the shore of north Wales on the floor of a gallery in London. In the same year he showed his work at the art festival of the University College at Bangor.[[wad]]",
    "It was a new thing to do. In America Carl Andre and Robert Smithson came to be known for work of that kind, and in 1966 they did not know what Barry Flanagan was doing.[[gdn]] By 1969 he was being shown in Amsterdam and in Berne, and in New York at the Guggenheim.[[gdn,tan]] On the beach near The Hague, that year, he made a film called A Hole in the Sea. He did it with a clear cylinder, and for a little while there was a hole in the sea.[[gdn,te]]",
    "‘One merely causes things to reveal themselves to the sculptural awareness,’ he wrote.[[it,gdn]] It sounds difficult. It means that he put down a rope, or a pile of sacks, and let people look at it until they saw it.",
    "He would try anything. In 1972 he worked with a dance company, and he and a friend went on the stage with shovels, and moved a ton of sand from one side to the other to the music of The Nutcracker.[[te,wad]]",
    "## A Hare from the Butcher",
    "It is a poor way to make a living. Bronze cost a great deal of money, and that was one of the reasons why he had used sand.[[ch]] But he had never forgotten how bronze was done. At the Central School of Art in London, where he taught, the head of the bronze department was a man called Henry Abercrombie, and in 1978 Abercrombie and Andy Elton set up a foundry of their own, at Bow, in the East End. They asked Flanagan to come and make something.[[ch,gdn]]",
    "He went to a butcher and bought a hare.[[gdn]] He laid it down in his studio and drew the outline of it.[[te]]",
    "He had seen a live one, when there was snow on the Sussex Downs. It was going along from east to west, in no hurry, in great easy bounds.[[lot]] And he had been reading a book. ‘The leaping hare is the title of a book by George Ewart Evans and David Thomson,’ he told a newspaper years afterwards. It was all about the hare in the old beliefs of country people, and the laws about it, and the hunting of it. ‘In a way,’ he said, ‘the hare stands for the underdog.’[[tan]]",
    "## The Man from Abercynon",
    "George Ewart Evans was from Abercynon. His father kept the grocer’s shop there, next door to Calfaria, the Baptist chapel, and there were eleven children, and Cymraeg was the language of most of the family. In the 1930s he used to talk with the old miners who were out of work, on the hill above the village, and he saw that what they remembered was history.[[dwb]] He won a first prize at the National Eisteddfod at Denbigh in 1939, for a radio play about a disaster in a pit.[[dwb]]",
    "!! bfl-abercynon",
    "He went to live in Suffolk, and he listened to the old farm workers and did the same there. He was one of the first people in Britain to do it, before there was a name for it.[[dwb]] The Leaping Hare came out in 1972.[[gdn]] So there is a Welshman behind Flanagan’s hares as well as in front of them. The one had listened to the old people talking about the hare, and the other, from the opposite end of Wales, read what they had said and made it jump.",
    "-> town-abercynon.html | Abercynon",
    "The hare had been well thought of in Wales for a very long time. In the valley of Pennant, in Montgomeryshire, a hare that was hunted by Brochwel, prince of Powys, ran to Melangell for shelter, and the prince gave her his lands there for a sanctuary. In that parish the hares were called ŵyn Melangell, Melangell’s lambs, and nobody would kill one.[[cite:g29-lbs-melangell]] They are carved in the church, on the rood screen: the prince, and the saint, and the hare running to her.[[cite:g29-cadw-7634,g29-lbs-melangell]]",
    "!! bfl-shrine",
    "-> person-melangell.html | Melangell, the saint of the hares",
    "## The Leaping Hare",
    "The first of Flanagan’s hares was cast in bronze late in 1979.[[gdn]] It was leaping. He was thirty-eight, and there was no going back.",
    "People asked him why it had to be a hare. He had thought about it. There is not so much that one can do with a human face, he said. ‘The ears, for instance, are really able to convey far more than a squint in an eye of a figure, or grimace on the face of a model.’[[lot]] If he had made a man dancing on an anvil, it would have been a statue of somebody. A hare could be anybody at all.",
    "So they came out of the foundry, one after another, for thirty years. They leaped over bells and crescents. They played cricket, and the drum. One sits and ponders like Rodin’s Thinker, and another is perched on a gigantic computer with its legs folded, and it does not look comfortable.[[ch,gdn]] Rodin was the master, Flanagan said. ‘He is the boundless star.’[[it]] There were horses too, and elephants, and cougars.[[gdn]] In Italy, at Pietrasanta, he worked in marble with the men who carve it there.[[it,gdn]]",
    "In 1982 he was chosen to represent Britain at the Venice Biennale, one of the great art exhibitions of the world, and he filled the British Pavilion with stone and bronze.[[wad]] After that everybody wanted them. A hare nine feet high went to Victoria in London, and a hare on a bell to New York, and a pair of them, leaping, were put up on tall columns by the sea in Japan.[[wad,gdn]]",
    "He did not speak of himself as a genius. ‘I am no great intellect,’ he said. ‘I took up a trade, in the bronze shop. And I’ve proceeded as any trader would.’[[ch]] He liked a foundry, with several people working together at something hot. It was like a theatre company, he said.[[tan]] He would have known about that.",
    "‘You could say that I’ve been outrun by the hare,’ he said.[[ch]]",
    "## The Drummer at the Gate",
    "He lived like his parents, on the move. He had homes in London and Ibiza, Amsterdam, New York and Dublin, and in every one of them he put down a green carpet. His favourite way of going from one to the next was in an old camper van.[[gdn]] In the 1990s he settled in Dublin, his grandfather’s country, and became an Irish citizen.[[it]]",
    "He was generous. He gave The Cricketer to Jesus College, Cambridge, and a great bronze horse to the town of Santa Eulalia, near his house in Ibiza.[[wad,gdn]] In 2001 he gave the Irish Museum of Modern Art a hare with a drum, and they stood it at the main entrance. The director called it the unofficial emblem of the museum.[[it,ch]] He helped young artists, and composers, and people who were trying to make films.[[it]]",
    "He read poetry more than anything. When Seamus Heaney put into modern English a poem of the Middle Ages called The Names of the Hare, Flanagan made the pictures for it.[[it,imma]]",
    "And there were the ten hares on O’Connell Street in 2006, and fifty more works at the museum, from the sand to the drummer: forty years of them.[[imma]]",
    "He died on 31 August 2009, in Ibiza, of motor neurone disease. He was sixty-eight.[[it,gdn]]",
    "## Home Again",
    "Wales had seen his work all along. In 1981 the Mostyn gallery at Llandudno, along the coast from Prestatyn, gave him an exhibition of prints and drawings, and it went on to Mold and to Swansea. In 1986 he was in a show at Rhyl, which was called Some Famous Sons and Daughters.[[wad]] The National Museum in Cardiff has work of his in its collection.[[wad]] In 2025 the Craft Centre at Ruthin showed his prints and his pottery, and, as the title of the exhibition said, a hare.[[lel]]",
    "-> place-national-museum-cardiff.html | National Museum Cardiff",
    "Two years after he died the Tate put on a big exhibition of the early things, the cloth and the rope and the sand, so that people who had only heard of the hares could see what had come before.[[tb]] He had always said that there was no great change between the one and the other.[[ch]] He was right about it. The sand went back to the shore where he played, and the hares to a family of acrobats, and he had both of them from the beginning.",
    "George Ewart Evans died in 1988, on the eleventh of January. It was Barry Flanagan’s birthday.[[dwb,it]] The old man’s ashes were scattered on the hill above Abercynon, where he had listened to the miners.[[dwb]] The hare that he wrote about is still running. It has a drum with it now, and it stands on its hind legs, and nobody has caught it yet.",
])

P_CY = _own([
    "Yn haf 2006 roedd ysgyfarnogod yng nghanol Dulyn. Ar O’Connell Street yr oedd deg ohonynt, yn fawr iawn, ac o efydd y’u gwnaed. Roedd eraill ar dir Amgueddfa Celf Fodern Iwerddon. Roeddent yn dawnsio, ac yn canu’r drwm, ac yn eistedd a meddwl.[[it,imma,ch]] Byddai pobl yn gofyn iddo o hyd pam y gwnâi gerfluniau o gwningod, meddai’r dyn a’u gwnaeth.[[ch]]",
    "Barry Flanagan oedd ef, ac ym Mhrestatyn y ganed ef. Ychydig o weithiau celf ei oes a adwaenid mor gyflym â’i ysgyfarnogod, a buasent yn sefyll ar Park Avenue yn Efrog Newydd.[[it,gdn]] Ond nid ysgyfarnogod a wnaethai erioed. Buasai unwaith yn adnabyddus am bentwr o dywod.",
    "|| Pwy | Barry Flanagan, cerflunydd",
    "|| Ganed | Prestatyn, 11 Ionawr 1941",
    "|| Bu farw | Ibiza, 31 Awst 2009, yn 68 oed",
    "|| Enwog am | Ysgyfarnogod efydd, o 1979",
    "|| Cyn hynny | Tywod, rhaff, sachau a phriciau",
    "|| Anrhydeddau | Cerflunydd Prydain yn y Biennale yn Fenis, 1982; aelod o’r Academi Frenhinol ac OBE, 1991",
    "|| Yng Nghymru | Casgliad yr Amgueddfa Genedlaethol yng Nghaerdydd",
    "## Prestatyn",
    "Ym Mhrestatyn y daw Llwybr Clawdd Offa i lawr at y môr, ar ôl cant saith deg a saith o filltiroedd.[[cite:g11-nt-offa]] Mae yno draeth tywod.[[cite:t3a-lewis-prestatyn]] Ac roedd yno efydd unwaith. Yn oes Rhufain, o tua 100 OC, bu gofaint yn gweithio mewn efydd yno. Roedd baddondy wrth eu hymyl, ac mae olion pawennau ci ar un o’i deils o hyd.[[cite:g24-coflein-prestatynroman,g24-ptc-bathhouse]]",
    "!! bfl-prestatyn",
    "-> town-prestatyn.html | Prestatyn, o’r Rhufeiniaid i lan y môr",
    "Yno y ganed Barry Flanagan ar 11 Ionawr 1941, yn un o bedwar o blant Bill a Monica Flanagan.[[it]] Gwyddelod oeddent, ac ym myd y theatr. Gweithient mewn sioeau amrywiaethol, a mynd o dref i dref.[[te]] Roedd artistiaid theatr gerdd yn y teulu, a styntwyr, ac acrobatiaid.[[soth]] Roedd gan ei dad waith gyda Warner Brothers, y cwmni ffilmiau, yn Lerpwl.[[gdn]] Saer llongau o Gorc oedd ei daid.[[it]]",
    "Mae’n werth cofio’r acrobatiaid. Pan oedd yn ddyn enwog, a’i ysgyfarnogod yn balansio ar glychau ac ar flaenau pyramidiau, ysgrifennwyd pethau dysgedig iawn amdanynt.",
    "Chwaraeai yn y twyni tywod ger ei gartref, ac nid anghofiodd hwy.[[gdn]] Ond nid arhosodd y teulu. Symudasant, a symud eto, ar hyd ei blentyndod, ac anfonwyd ef i ysgol breswyl yn Sussex.[[te,gdn]]",
    "## Cerflunydd yn Ddwy ar Bymtheg",
    "Yn 1957 aeth i’r Coleg Celf yn Birmingham, i fod yn bensaer. Cyn hir trodd at gerflunio. Roedd yn gerflunydd cyflawn yn ddwy ar bymtheg oed, meddai; camodd yn syth i mewn iddo a chofleidio’r byd y gellir ei gyffwrdd.[[gdn]] Dysgwyd yr hen grefftau iddo yno, tynnu llun a cherfio, modelu a chastio.[[ch]]",
    "Yna bu’n rhaid iddo ennill ei fara. Gweithiodd i wneuthurwyr fframiau, i adeiladwyr ac i bobyddion.[[gdn]] Bu’n labrwr ar safleoedd adeiladu ym Mryste, ac ar fanc yr oeddent yn ei godi ym Montreal. Yn 1962 ac 1963 roedd ar y shifft nos ym mecws Parkers ym Mryste. Dôi’r tuniau ato o’r tywyllwch yn staciau bron cyfuwch â dyn, yn rhy boeth i’w cyffwrdd, a rhaid oedd eu trin mewn menig o sachliain. Wedi iddo glirio un stac a throi rownd byddai un arall yno.[[te]]",
    "Ceisio anghofio gwaith fel yna a wnâi’r rhan fwyaf. Sylwi yr oedd ef. Roedd yn dysgu sut beth yw sachliain, a beth yw stac, a sut y gorwedd tywod wedi’i arllwys o ferfa. Ei ryseitiau oedd ei enw ar y pethau hyn.[[gdn]] Roeddent i gyd i’w defnyddio ryw ddydd.[[te]]",
    "## Canpwys o Dywod",
    "Cafodd grant, ac yn 1964 aeth i Ysgol Gelf St Martin yn Llundain.[[wad,tan]] Buasai yno o’r blaen, mewn dosbarth nos, yn haf 1961. Rhoddodd y cerflunydd Anthony Caro ddarn o wifren i bob un ohonynt a dweud wrthynt am wneud cerflun o ‘ZABAUUUM’.[[gdn]]",
    "Rhywbeth meddal a wnaeth Flanagan. Gwnïai siapiau o frethyn, a’u llenwi â phlastr neu â thywod. Y cerflunydd Phillip King oedd ei diwtor. Meddyliwr dwfn eisoes oedd ef ym marn King, a ysgrifennodd fod ei waith yn peri syndod, ac yn debyg o ddal i herio pobl.[[gdn]] Prynwyd un o’r darnau meddal hyn, a wnaeth yn 1965 ac yntau’n fyfyriwr o hyd, gan Oriel y Tate.[[lel]]",
    "Dros Charing Cross Road i’r coleg roedd siop o’r enw Better Books, ac yno y cyfarfyddai’r beirdd. Gwell oedd ganddo eu cwmni hwy na chwmni artistiaid eraill. Helpodd i gyhoeddi cylchgrawn yn y coleg, pum rhifyn ohono, o’r enw Silâns, sef y gair Ffrangeg am ddistawrwydd wedi’i sillafu fel y mae’n swnio.[[gdn]] Rhoddwyd iddo gylchgrawn am Alfred Jarry, llenor o Ffrancwr a ddyfeisiodd wyddor o atebion dychmygol, a Jarry fu ei arwr o’r dydd hwnnw ymlaen.[[gdn,ch]] Hoffai fod wedi bod yn actor, meddai, ond roedd yn rhy hunanymwybodol. Dwywaith yn ei oes yr oedd wedi actio, unwaith yn hen ŵr, ac unwaith yn wraig tŷ o Gymru.[[ch]]",
    "Ym mis Awst 1966 cafodd arddangosfa iddo’i hun, yn Oriel Rowan yn Llundain. Arllwysodd ganpwys o dywod ar y llawr, a chodi peth o’r canol bedair gwaith. Dyna’r cerflun. Roedd ei linellau meddal, meddai, yn ei atgoffa o’r twyni ger cartref ei blentyndod, lle byddai’n chwarae.[[gdn]]",
    "Felly roedd rhywbeth o lan môr gogledd Cymru ar lawr oriel yn Llundain. Yr un flwyddyn dangosodd ei waith yng ngŵyl gelf Coleg y Brifysgol ym Mangor.[[wad]]",
    "Peth newydd oedd hyn. Yn America daeth Carl Andre a Robert Smithson yn enwog am waith o’r fath, ac yn 1966 ni wyddent beth oedd Barry Flanagan yn ei wneud.[[gdn]] Erbyn 1969 dangosid ei waith yn Amsterdam ac yn Bern, ac yn Efrog Newydd yn y Guggenheim.[[gdn,tan]] Ar y traeth ger yr Hâg, y flwyddyn honno, gwnaeth ffilm o’r enw A Hole in the Sea. Â silindr clir y gwnaeth hynny, ac am ychydig bach roedd twll yn y môr.[[gdn,te]]",
    "Dim ond peri i bethau eu datguddio’u hunain i’r synnwyr cerfluniol a wnâi, ysgrifennodd.[[it,gdn]] Mae’n swnio’n anodd. Ei ystyr yw y byddai’n rhoi rhaff i lawr, neu bentwr o sachau, ac yn gadael i bobl edrych arno nes iddynt ei weld.",
    "Rhoddai gynnig ar bopeth. Yn 1972 gweithiodd gyda chwmni dawns, ac aeth ef a chyfaill ar y llwyfan â rhofiau, a symud tunnell o dywod o’r naill ochr i’r llall i gerddoriaeth The Nutcracker.[[te,wad]]",
    "## Ysgyfarnog o Siop y Cigydd",
    "Ffordd wael yw honno o wneud bywoliaeth. Costiai efydd lawer iawn o arian, a dyna un o’r rhesymau pam y defnyddiasai dywod.[[ch]] Ond nid anghofiasai erioed sut y gwneid gwaith efydd. Yn yr Ysgol Gelf Ganolog yn Llundain, lle dysgai, dyn o’r enw Henry Abercrombie oedd pennaeth yr adran efydd, ac yn 1978 agorodd Abercrombie ac Andy Elton eu ffowndri eu hunain, yn Bow, yn nwyrain Llundain. Gofynasant i Flanagan ddod i wneud rhywbeth.[[ch,gdn]]",
    "Aeth at gigydd a phrynu ysgyfarnog.[[gdn]] Gosododd hi i lawr yn ei stiwdio a thynnu ei hamlinell.[[te]]",
    "Gwelsai un fyw, a’r eira ar y Downs yn Sussex. Roedd yn mynd yn ei blaen o’r dwyrain i’r gorllewin, heb ddim brys, mewn llamau mawr rhwydd.[[lot]] A buasai’n darllen llyfr. The Leaping Hare oedd ei enw, meddai wrth bapur newydd flynyddoedd wedyn, gan George Ewart Evans a David Thomson. Sôn yr oedd am yr ysgyfarnog yn hen goelion pobl cefn gwlad, a’r cyfreithiau amdani, a’r hela arni. Mewn ffordd, meddai, y mae’r ysgyfarnog yn sefyll dros y gwannaf.[[tan]]",
    "## Y Gŵr o Abercynon",
    "Un o Abercynon oedd George Ewart Evans. Cadwai ei dad siop y groser yno, y drws nesaf i Galfaria, capel y Bedyddwyr, ac roedd un ar ddeg o blant, a Chymraeg oedd iaith y rhan fwyaf o’r teulu. Yn y 1930au byddai’n sgwrsio â’r hen lowyr di-waith ar y mynydd uwchben y pentref, a gwelodd mai hanes oedd yr hyn a gofient.[[dwb]] Enillodd wobr gyntaf yn Eisteddfod Genedlaethol Dinbych yn 1939, am ddrama radio am drychineb mewn pwll glo.[[dwb]]",
    "!! bfl-abercynon",
    "Aeth i fyw i Suffolk, a gwrandawodd ar hen weision fferm a gwneud yr un peth yno. Ef oedd un o’r rhai cyntaf ym Mhrydain i’w wneud, cyn bod enw arno.[[dwb]] Yn 1972 y daeth The Leaping Hare o’r wasg.[[gdn]] Felly mae Cymro y tu ôl i ysgyfarnogod Flanagan yn ogystal ag o’u blaen. Gwrandawsai’r naill ar yr hen bobl yn sôn am yr ysgyfarnog, a darllenodd y llall, o ben arall Cymru, yr hyn a ddywedasent, a gwneud iddi neidio.",
    "-> town-abercynon.html | Abercynon",
    "Bu parch i’r ysgyfarnog yng Nghymru ers amser maith iawn. Yng nghwm Pennant, yn Sir Drefaldwyn, rhedodd ysgyfarnog a helid gan Frochwel, tywysog Powys, at Felangell am loches, a rhoddodd y tywysog ei diroedd yno iddi’n noddfa. Ŵyn Melangell y gelwid yr ysgyfarnogod yn y plwyf hwnnw, ac ni laddai neb yr un ohonynt.[[cite:g29-lbs-melangell]] Maent wedi’u cerfio yn yr eglwys, ar y sgrin: y tywysog, a’r santes, a’r ysgyfarnog yn rhedeg ati.[[cite:g29-cadw-7634,g29-lbs-melangell]]",
    "!! bfl-shrine",
    "-> person-melangell.html | Melangell, santes yr ysgyfarnogod",
    "## Yr Ysgyfarnog yn Llamu",
    "Yn niwedd 1979 y castiwyd y gyntaf o ysgyfarnogod Flanagan mewn efydd.[[gdn]] Llamu yr oedd. Roedd yntau’n ddeunaw ar hugain, ac nid oedd troi’n ôl.",
    "Holai pobl ef pam roedd yn rhaid cael ysgyfarnog. Roedd wedi meddwl am hynny. Nid oes cymaint â hynny y gellir ei wneud ag wyneb dynol, meddai. Gall y clustiau, er enghraifft, gyfleu llawer mwy na chulhau llygad ffigwr, neu ystum ar wyneb model.[[lot]] Pe bai wedi gwneud dyn yn dawnsio ar einion, cerflun o rywun fuasai hwnnw. Gallai ysgyfarnog fod yn unrhyw un.",
    "Felly daethant allan o’r ffowndri, un ar ôl y llall, am ddeng mlynedd ar hugain. Llament dros glychau a chilgantau. Chwaraeent griced, a’r drwm. Mae un yn eistedd ac yn myfyrio fel Meddyliwr Rodin, ac un arall ar ben cyfrifiadur anferth â’i choesau ymhleth, ac nid yw’n edrych yn gyfforddus.[[ch,gdn]] Rodin oedd y meistr, meddai Flanagan, y seren ddiderfyn.[[it]] Roedd ceffylau hefyd, ac eliffantod, a phwmaod.[[gdn]] Yn yr Eidal, yn Pietrasanta, gweithiodd mewn marmor gyda’r dynion sy’n ei gerfio yno.[[it,gdn]]",
    "Yn 1982 dewiswyd ef i gynrychioli Prydain yn y Biennale yn Fenis, un o arddangosfeydd celf mawr y byd, a llanwodd Bafiliwn Prydain â cherrig ac efydd.[[wad]] Wedi hynny roedd pawb am eu cael. Aeth ysgyfarnog naw troedfedd o uchder i Victoria yn Llundain, ac ysgyfarnog ar gloch i Efrog Newydd, a chodwyd pâr ohonynt, yn llamu, ar golofnau uchel ar lan y môr yn Japan.[[wad,gdn]]",
    "Nid fel athrylith y soniai amdano’i hun. Nid oedd yn ddeallusyn mawr, meddai. Dysgu crefft a wnaeth, yn y gweithdy efydd, a mynd yn ei flaen fel y gwnâi unrhyw fasnachwr.[[ch]] Hoffai ffowndri, â nifer o bobl yn cydweithio ar rywbeth poeth. Roedd fel cwmni theatr, meddai.[[tan]] Gwyddai ef am y rheini.",
    "Gellid dweud, meddai, fod yr ysgyfarnog wedi rhedeg yn gynt nag ef a’i adael ar ôl.[[ch]]",
    "## Y Drymiwr wrth y Porth",
    "Fel ei rieni y bu fyw, ar daith. Bu ganddo gartrefi yn Llundain ac Ibiza, Amsterdam, Efrog Newydd a Dulyn, ac ym mhob un ohonynt rhoddai garped gwyrdd i lawr. Ei hoff ffordd o fynd o’r naill i’r llall oedd hen fan wersylla.[[gdn]] Yn y 1990au ymgartrefodd yn Nulyn, gwlad ei daid, a dod yn ddinesydd Gwyddelig.[[it]]",
    "Roedd yn hael. Rhoddodd The Cricketer i Goleg Iesu, Caergrawnt, a cheffyl mawr efydd i dref Santa Eulalia, ger ei dŷ yn Ibiza.[[wad,gdn]] Yn 2001 rhoddodd ysgyfarnog â drwm i Amgueddfa Celf Fodern Iwerddon, a gosodwyd hi wrth y brif fynedfa. Arwyddlun answyddogol yr amgueddfa oedd hi, meddai’r cyfarwyddwr.[[it,ch]] Helpai artistiaid ifainc, a chyfansoddwyr, a phobl a geisiai wneud ffilmiau.[[it]]",
    "Barddoniaeth a ddarllenai’n fwy na dim. Pan drodd Seamus Heaney gerdd o’r Oesoedd Canol o’r enw The Names of the Hare yn Saesneg heddiw, Flanagan a wnaeth y lluniau iddi.[[it,imma]]",
    "Ac yna’r deg ysgyfarnog ar O’Connell Street yn 2006, a hanner cant o weithiau eraill yn yr amgueddfa, o’r tywod i’r drymiwr: deugain mlynedd ohonynt.[[imma]]",
    "Bu farw ar 31 Awst 2009, yn Ibiza, o glefyd niwronau motor. Roedd yn wyth a thrigain.[[it,gdn]]",
    "## Adref Eto",
    "Gwelsai Cymru ei waith ar hyd yr amser. Yn 1981 rhoddodd oriel Mostyn yn Llandudno, ar hyd yr arfordir o Brestatyn, iddo arddangosfa o brintiau a darluniau, ac aeth ymlaen i’r Wyddgrug ac i Abertawe. Yn 1986 roedd mewn sioe yn y Rhyl o’r enw Some Famous Sons and Daughters.[[wad]] Mae gan yr Amgueddfa Genedlaethol yng Nghaerdydd waith ganddo yn ei chasgliad.[[wad]] Yn 2025 dangosodd y Ganolfan Grefft yn Rhuthun ei brintiau a’i grochenwaith, ac, fel y dywedai teitl yr arddangosfa, ysgyfarnog.[[lel]]",
    "-> place-national-museum-cardiff.html | Amgueddfa Genedlaethol Caerdydd",
    "Ddwy flynedd wedi iddo farw cynhaliodd y Tate arddangosfa fawr o’r pethau cynnar, y brethyn a’r rhaff a’r tywod, er mwyn i bobl na chlywsent ond am yr ysgyfarnogod gael gweld beth a ddaethai o’r blaen.[[tb]] Dywedasai ef erioed nad oedd newid mawr rhwng y naill a’r llall.[[ch]] Roedd yn iawn am hynny. Âi’r tywod yn ôl at y traeth lle chwaraeai, a’r ysgyfarnogod at deulu o acrobatiaid, ac roedd y ddau ganddo o’r dechrau.",
    "Bu farw George Ewart Evans yn 1988, ar yr unfed ar ddeg o Ionawr. Pen-blwydd Barry Flanagan oedd hi.[[dwb,it]] Gwasgarwyd llwch yr hen ŵr ar y mynydd uwchben Abercynon, lle bu’n gwrando ar y glowyr.[[dwb]] Mae’r ysgyfarnog yr ysgrifennodd amdani’n dal i redeg. Mae drwm ganddi bellach, a saif ar ei choesau ôl, ac nid oes neb wedi’i dal eto.",
])

STORY = dict(id="barry-flanagan-hare-sculptor", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-prestatyn.html", "Prestatyn", "Prestatyn"), ("person-melangell.html", "Saint Melangell, protector of hares", "Santes Melangell, nawddsantes yr ysgyfarnogod"),
         ("story-nick-evans-painter.html", "Nick Evans, who painted the pit", "Nick Evans, a beintiodd y pwll glo")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Barry Flanagan was born at Prestatyn in 1941 to a family of the variety stage. He put a heap of sand in a London gallery, and then he cast a hare in bronze, and it leaped from Venice to Park Avenue and Dublin.",
  sumCy="Ym Mhrestatyn y ganed Barry Flanagan yn 1941, i deulu o’r llwyfan. Rhoddodd bentwr o dywod mewn oriel yn Llundain, ac yna castiodd ysgyfarnog mewn efydd, a llamodd honno o Fenis i Park Avenue a Dulyn.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"barry-flanagan-hare-sculptor": dict(cy_slug="barry-flanagan-cerflunydd-ysgyfarnogod", picture="c:Prestatyn Overview.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "The Irish Times", "Sculptor whose giant hares took over Dublin", "The Irish Times, 5 September 2009",
       "His life, from Prestatyn to Dublin.", "Ei fywyd, o Brestatyn i Ddulyn.", _IT),
      (_O, "Catherine Lampert", "Barry Flanagan", "The Guardian, 1 September 2009",
       "The dunes, the sand and the first hare.", "Y twyni, y tywod a’r ysgyfarnog gyntaf.", _GDN),
      (_O, "Aidan Dunne", "Chasing the hare", "The Irish Times, 1 July 2006",
       "Flanagan in his own words.", "Flanagan yn ei eiriau ei hun.", _CH),
      (_O, "Tate Etc.", "The poet of life and sculpture", "issue 23, autumn 2011",
       "Bristol, the bakery and the building sites.", "Bryste, y becws a’r safleoedd adeiladu.", _TE),
      (_O, "The Art Newspaper", "Interview with Barry Flanagan: a tradesman, not an artist", "1 March 2004",
       "The Leaping Hare, and the foundry.", "The Leaping Hare, a’r ffowndri.", _TAN),
      (_O, "Waddington Custot", "Barry Flanagan: Biography", "London",
       "His exhibitions, year by year.", "Ei arddangosfeydd, fesul blwyddyn.", _WAD),
      (_O, "Gareth W. Williams", "Evans, George Ewart (1909–1988)", "Dictionary of Welsh Biography",
       "The author of The Leaping Hare.", "Awdur The Leaping Hare.", _DWB),
      (_O, "Tate Britain", "Barry Flanagan: Early Works 1965–1982", "2011–12",
       "Cloth, plaster, sand, hessian and rope.", "Brethyn, plastr, tywod, hesian a rhaff.", _TB),
      (_O, "Irish Museum of Modern Art", "Barry Flanagan: Sculpture 1965–2005", "Dublin, 2006",
       "Kilmainham and O’Connell Street.", "Kilmainham ac O’Connell Street.", _IMMA),
      (_O, "Galerie Lelong", "Barry Flanagan", "Paris",
       "Biography and exhibitions.", "Bywgraffiad ac arddangosfeydd.", _LEL),
      (_O, "Sotheby’s", "Barry Flanagan", "biography",
       "His family of performers.", "Ei deulu o berfformwyr.", _SOTH),
      (_O, "Sotheby’s", "Barry Flanagan, Left Handed Drummer", "20th Century British Art, 2010",
       "His words on why he chose the hare.", "Ei eiriau am ddewis yr ysgyfarnog.", _LOT),
      (_W, "George Ewart Evans and David Thomson", "The Leaping Hare", "Faber & Faber, London, 1972",
       "The book that Flanagan read.", "Y llyfr a ddarllenodd Flanagan.", None),
    ])}
