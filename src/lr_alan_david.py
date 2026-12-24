"""Alan David of Merthyr Tydfil, actor: a long read (story-alan-david-actor.html, /en/long-reads/alan-david-actor,
/cy/erthyglau/alan-david-actor). A living person: his public work only, nothing about his family.

Read for this page (no Wikipedia): Rugby World, 8 March 2011 (an interview); RADA's staff page; the Internet Broadway Database; the
British Comedy Guide; John Caird's own site on the RSC As You Like It of 1977; The Christian Science Monitor, 3 September 1986;
WhatsOnStage (2001, 2021, 2022); ReviewsGate; the British Theatre Guide; The Komisar Scoop; the National Theatre; BritishTheatre.com;
the BBC's Doctor Who site and the Doctor Who Locations Guide. Merthyr: the site's own sources.
Birthday: 29 December (Internet Broadway Database). No year is given on the page: that database has 1947, and Rugby World's ‘63-year-old’
in March 2011 agrees, but 1941 is in print elsewhere.
Left out: his parts in Richard II and Coriolanus for the Almeida (no page that names them could be opened).
"""
from lrkit import BY2, CC0, SA4, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-ad-")
_RU = "https://www.rugbyworld.com/?p=8746"
_RA = "https://www.rada.ac.uk/about-us/acting-teaching-staff/alan-david/"
_IB = "https://www.ibdb.com/broadway-cast-staff/91170"
_JC = "https://johncaird.com/as-you-like-it-rsc-1977"
_CS = "https://csmonitor.com/1986/0903/lnick.html"
_PB = "https://playbill.com/article/ralph-fiennes-takes-on-coriolanus-at-bam-beginning-sept-9-com-91739"
_WH = "https://www.whatsonstage.com/news/hamlet-rsc_18288"
_RG = "https://www.reviewsgate.co.uk/reviews-archive-part-2/hamlet-shakespeare-rsc-barbican-till-2-april"
_BT = "https://www.britishtheatreguide.info/reviews/jerusalemHL-rev.pdf"
_KO = "https://thekomisarscoop.com/?p=6869"
_WJ = "https://www.whatsonstage.com/london-theatre/news/jerusalem-mark-rylance-west-end_56412.html"
_LO = "https://londonist.com/london/on-stage/jerusalem-mark-rylance-apollo-theatre-review"
_NT = "https://www.nationaltheatre.org.uk/whats-on/under-milk-wood-2021"
_WU = "https://www.whatsonstage.com/news/review-under-milk-wood-with-michael-sheen-national-theatre_54347"
_BU = "https://britishtheatre.com/posts/review-under-milk-wood-national-theatre-london"
_DW = "https://www.doctorwho.tv/stories/the-unquiet-dead"
_DL = "https://doctorwholocations.net/stories/unquietdead"
_BC = "https://www.comedy.co.uk/people/alan_david/"
_NK = "https://www.gutenberg.org/ebooks/967"
_MW = "https://www.crescent-theatre.co.uk/wp-content/uploads/2025/02/Under-Milk-Wood-Reading-Copy.pdf"
_SQ = "https://www.comedy.co.uk/tv/the_squirrels/"
_MO = "https://www.comedy.co.uk/tv/making_out/"
_GG = "https://www.comedy.co.uk/tv/the_green_green_grass/characters/"

FIGS = {
    "ad-merthyr": fig("MerthyrTydfilCyfarthfaCastleFrontView.jpg", "Keith Willoughby", CC0,
        "Cyfarthfa Castle in Merthyr Tydfil, the town where Alan David was born",
        "Castell Cyfarthfa ym Merthyr Tudful, y dref lle y ganed Alan David", 1280, 776),
    "ad-musicbox": fig("Music Box Theater - Front (48193460267).jpg", "Ajay Suresh", BY2,
        "The Music Box Theatre in New York, photographed in 2019: Jerusalem played here in 2011",
        "Theatr y Music Box yn Efrog Newydd, llun o 2019: yma y chwaraewyd Jerusalem yn 2011", 4608, 2880),
    "ad-milkwood": fig("Cwmni Theatr Cymru, presentation of Under Milk Wood by Dylan Thomas (1549212).jpg", "Geoff Charles", SA4,
        "An earlier Under Milk Wood: actors shaving in Cwmni Theatr Cymru’s presentation, photographed by Geoff Charles",
        "Under Milk Wood cynharach: actorion yn eillio yng nghyflwyniad Cwmni Theatr Cymru, llun gan Geoff Charles", 1200, 1824),
}

CITES = dict([
    _src("rugby", "Rugby World, 8 March 2011", "Rugby World, 8 Mawrth 2011", "London Welsh match-day announcer heading to Broadway", "Rugby World", "Rugby World",
         "Born in Merthyr Tydfil, gave up teaching to act; four seasons at the microphone for London Welsh; his words on going to Broadway.",
         "Ganed ym Merthyr Tudful, rhoddodd y gorau i ddysgu er mwyn actio; pedwar tymor wrth y meicroffon i Gymry Llundain; ei eiriau am fynd i Broadway.", _RU),
    _src("rada", "RADA, Alan David", "RADA, Alan David", "Alan David, Associate Teacher", "Royal Academy of Dramatic Art, London", "Yr Academi Frenhinol Celfyddyd Ddramatig, Llundain",
         "His theatre, film and television work, his teaching in California and Texas, and the audition panel.",
         "Ei waith theatr, ffilm a theledu, ei ddysgu yng Nghaliffornia a Texas, a’r panel clyweliadau.", _RA),
    _src("ibdb", "Internet Broadway Database, Alan David", "Internet Broadway Database, Alan David", "Alan David", "The Broadway League, New York", "The Broadway League, Efrog Newydd",
         "Born in Merthyr Tydfil on 29 December; his four parts in Nicholas Nickleby in 1986 and the Professor in 2011.",
         "Ganed ym Merthyr Tudful ar 29 Rhagfyr; ei bedair rhan yn Nicholas Nickleby yn 1986 a’r Athro yn 2011.", _IB),
    _src("caird", "John Caird, As You Like It, RSC, 1977", "John Caird, As You Like It, RSC, 1977", "As You Like It: RSC 1977", "John Caird, director", "John Caird, cyfarwyddwr",
         "The casts at Stratford and in London, both with Alan David as Touchstone.", "Y ddau gast, yn Stratford ac yn Llundain, ac Alan David yn Touchstone yn y ddau.", _JC),
    _src("monitor", "The Christian Science Monitor, 3 September 1986", "The Christian Science Monitor, 3 Medi 1986", "‘Nickleby’ on Broadway: spectacular success", "David Sterritt, The Christian Science Monitor", "David Sterritt, The Christian Science Monitor",
         "Nine weeks in Los Angeles, then the Broadhurst Theatre; more than eight hours long.", "Naw wythnos yn Los Angeles, yna Theatr y Broadhurst; dros wyth awr o hyd.", _CS),
    _src("playbill", "Playbill, 9 September 2000", "Playbill, 9 Medi 2000", "Ralph Fiennes Takes on Coriolanus at BAM", "Playbill, New York", "Playbill, Efrog Newydd",
         "The Almeida company’s Richard II and Coriolanus, turn about, in Brooklyn.", "Richard II a Coriolanus cwmni’r Almeida, bob yn ail, yn Brooklyn.", _PB),
    _src("wosham", "WhatsOnStage, Hamlet, 2001", "WhatsOnStage, Hamlet, 2001", "Hamlet (RSC)", "WhatsOnStage", "WhatsOnStage",
         "Steven Pimlott’s production, more than four hours long, and Alan David’s Polonius and ‘droll Welsh gravedigger’.",
         "Cynhyrchiad Steven Pimlott, dros bedair awr o hyd, a Polonius a thorrwr beddau Cymreig ffraeth Alan David.", _WH),
    _src("gate", "ReviewsGate, Hamlet", "ReviewsGate, Hamlet", "Hamlet: Shakespeare, RSC, Barbican", "ReviewsGate", "ReviewsGate",
         "Polonius’s voice catching on ‘To thine own self be true’.", "Llais Polonius yn torri ar y cyngor i’w fab fod yn driw iddo’i hun.", _RG),
    _src("guide", "British Theatre Guide, Jerusalem", "British Theatre Guide, Jerusalem", "Jerusalem, Apollo Theatre, 2010", "British Theatre Guide", "British Theatre Guide",
         "The play’s setting, its length, and the Professor ‘who knows everything about our ancient lore’.", "Lleoliad y ddrama, ei hyd, a’r Athro sy’n gwybod popeth am hen ddysg y wlad.", _BT),
    _src("komisar", "The Komisar Scoop, Jerusalem", "The Komisar Scoop, Jerusalem", "Jerusalem on Broadway", "Lucy Komisar", "Lucy Komisar",
         "The Professor, always in a beige suit and tie.", "Yr Athro, bob amser mewn siwt lwydfelyn a thei.", _KO),
    _src("wosjer", "WhatsOnStage, 29 April 2022", "WhatsOnStage, 29 Ebrill 2022", "Jerusalem review", "Sarah Crompton, WhatsOnStage", "Sarah Crompton, WhatsOnStage",
         "The members of the first cast who came back in 2022.", "Aelodau’r cast cyntaf a ddaeth yn ôl yn 2022.", _WJ),
    _src("londonist", "Londonist, Jerusalem, 2022", "Londonist, Jerusalem, 2022", "Mark Rylance Revisits His Career-Changing Performance in Jerusalem", "Londonist", "Londonist",
         "The play’s return to the Apollo on Shaftesbury Avenue after just over a decade.", "Y ddrama’n dychwelyd i’r Apollo yn Shaftesbury Avenue ar ôl ychydig dros ddegawd.", _LO),
    _src("nt", "National Theatre, Under Milk Wood", "National Theatre, Under Milk Wood", "Under Milk Wood (2021)", "National Theatre, London", "National Theatre, Llundain",
         "The cast and the dates; the first performances in the Olivier Theatre after the lockdown of 2021.", "Y cast a’r dyddiadau; y perfformiadau cyntaf yn Theatr Olivier ar ôl cyfnod clo 2021.", _NT),
    _src("wosmilk", "WhatsOnStage, Under Milk Wood, 2021", "WhatsOnStage, Under Milk Wood, 2021", "Review: Under Milk Wood with Michael Sheen", "WhatsOnStage", "WhatsOnStage",
         "The care home, and Mr Pugh reading Lives of the Great Poisoners.", "Y cartref gofal, a Mr Pugh yn darllen Lives of the Great Poisoners.", _WU),
    _src("btmilk", "BritishTheatre.com, Under Milk Wood", "BritishTheatre.com, Under Milk Wood", "Review: Under Milk Wood, National Theatre", "BritishTheatre.com", "BritishTheatre.com",
         "‘A joy to hear Welsh voices on the National stage.’", "Llawenydd clywed lleisiau Cymreig ar lwyfan y National.", _BU),
    _src("who", "Doctor Who, The Unquiet Dead", "Doctor Who, The Unquiet Dead", "The Unquiet Dead", "BBC Studios", "BBC Studios",
         "First shown on 9 April 2005: the cast, the writer and the director.", "Dangoswyd gyntaf ar 9 Ebrill 2005: y cast, yr awdur a’r cyfarwyddwr.", _DW),
    _src("wholoc", "Doctor Who: The Locations Guide", "Doctor Who: The Locations Guide", "The Unquiet Dead", "Chuck Foster", "Chuck Foster",
         "Where and when it was filmed: Cardiff, Swansea, Monmouth and Penarth.", "Ble a phryd y’i ffilmiwyd: Caerdydd, Abertawe, Trefynwy a Phenarth.", _DL),
    _src("comedy", "British Comedy Guide, Alan David", "British Comedy Guide, Alan David", "Alan David", "British Comedy Guide", "British Comedy Guide",
         "His comedy parts on television and film, series by series.", "Ei rannau comedi ar deledu a ffilm, gyfres wrth gyfres.", _BC),
    _src("grass", "British Comedy Guide, The Green Green Grass", "British Comedy Guide, The Green Green Grass", "The Green Green Grass: characters", "British Comedy Guide", "British Comedy Guide",
         "Boycie’s flight from London to the farm, and Llewellyn next door.", "Boycie’n ffoi o Lundain i’r fferm, a Llewellyn drws nesaf.", _GG),
    _src("squirrels", "British Comedy Guide, The Squirrels", "British Comedy Guide, The Squirrels", "The Squirrels", "British Comedy Guide", "British Comedy Guide",
         "The accounts department at International TV Rentals, 1974 to 1977.", "Adran gyfrifon International TV Rentals, 1974 i 1977.", _SQ),
    _src("making", "British Comedy Guide, Making Out", "British Comedy Guide, Making Out", "Making Out", "British Comedy Guide", "British Comedy Guide",
         "The women on a factory floor in Manchester, 1989 to 1991.", "Y merched ar lawr ffatri ym Manceinion, 1989 i 1991.", _MO),
    _src("nick", "Charles Dickens, Nicholas Nickleby", "Charles Dickens, Nicholas Nickleby", "The Life and Adventures of Nicholas Nickleby", "Charles Dickens, text at Project Gutenberg", "Charles Dickens, testun yn Project Gutenberg",
         "Mobbs, Mr Folair, Mr Mantalini and Arthur Gride in the novel.", "Mobbs, Mr Folair, Mr Mantalini ac Arthur Gride yn y nofel.", _NK),
    _src("milk", "Dylan Thomas, Under Milk Wood", "Dylan Thomas, Under Milk Wood", "Under Milk Wood: A Play for Voices", "Dylan Thomas, reading copy at the Crescent Theatre, Birmingham", "Dylan Thomas, copi darllen yn Theatr y Crescent, Birmingham",
         "Mr Pritchard and the blinds; Mr Pugh, schoolmaster, and his book in its brown-paper cover.", "Mr Pritchard a’r bleindiau; Mr Pugh, ysgolfeistr, a’i lyfr mewn clawr papur llwyd.", _MW),
])

TITLE = "From Merthyr to Broadway: Alan David, Teacher Turned Actor"
TITLE_CY = "O Ferthyr i Broadway: Alan David, yr Athro a Drodd yn Actor"

P_EN = _own([
    "In the spring of 2011 the crowd at Old Deer Park, where London Welsh played their rugby, had to get used to another voice. For four seasons the man at the microphone had been Alan David. He had a theatrical way with a team sheet, and he now and then got a name wrong. He once gave them Liam Gibson, on the wing, as Liam Neeson. They were very fond of him.[[rugby]]",
    "But the club was pushing for promotion, with Nottingham to come at home in the play-offs, and the announcer was off to New York. He was to fly on 27 March. He was going to be on Broadway, in a play that had taken the West End by storm. ‘I’m really excited; it will be wonderful,’ he told Rugby World. ‘I’ll really miss doing the end of the season at London Welsh, because I so enjoy doing it.’[[rugby]]",
    "He was born in Merthyr Tydfil, and he had been a teacher until he gave it up to act.[[rugby]] In the play he was to be the Professor.[[ibdb]]",
    "|| Who | Alan David, actor",
    "|| Born | 29 December, in Merthyr Tydfil",
    "|| First work | Teaching",
    "|| On stage | The Royal Shakespeare Company, the National Theatre, the Royal Court, the Almeida, Broadway",
    "|| On television | Doctor Who, The Green Green Grass, High Hopes, Stella, The Tuckers",
    "|| Teaches at | The Royal Academy of Dramatic Art, London",
    "## Merthyr",
    "Merthyr was the biggest town in Wales for sixty years, when four great ironworks were going at once, and Dowlais was the largest ironworks in the world.[[cite:g09-mw-rhydycar,cadw-dowlais]] The first steam locomotive that ever made a journey on rails made it from there, in 1804.[[cite:g09-mw-trevithick,guinness-loco]] The workers rose in 1831, and hoisted a red flag.[[cite:g09-pcw-industrial]] Joseph Parry was born there, who wrote the tune Aberystwyth.[[cite:pi-jpar-dwb]] The ironmaster’s castle at Cyfarthfa, which cost £30,000, belongs to the town now, and is its museum.[[cite:g09-cadw-cyfarthfa]]",
    "!! ad-merthyr",
    "-> town-merthyr-tydfil.html | Merthyr Tydfil, the iron town",
    "It has sent people a long way. John Hughes of Merthyr went to the Donets and built ironworks and a town, and the town was called Hughesoffka after him. Samuel Griffith of Merthyr became chief justice of Queensland.[[cite:pi-jhughes-dwb,pi-sgrif-dwb]] Alan David taught, and then he left teaching for the stage.[[rugby]] It is not such a very long step. A teacher has to be heard at the back.",
    "## The Fool in the Forest",
    "By 1977 he was with the Royal Shakespeare Company at Stratford-upon-Avon, in a very good part. Trevor Nunn was putting on As You Like It, with songs by Stephen Oliver, and Alan David was Touchstone, the court fool who goes off with the two girls into the Forest of Arden and complains about it. The melancholy Jaques was Emrys James. Kate Nelligan was Rosalind, and Charles Dance was the wicked brother.[[caird]]",
    "They played it at Newcastle-upon-Tyne that winter, and in September 1978 they took it to London, to the Aldwych Theatre, with John Caird helping Nunn to direct. It was cut about and redesigned, and there was a new Rosalind and a new Orlando, a new Celia and a new wicked duke. Touchstone was the same.[[caird]]",
    "## Four Men in One Play",
    "The company’s Nicholas Nickleby was made for people who like a long play. The Royal Shakespeare Company had put the whole of Dickens’s novel on the stage, and it took more than eight hours. In 1986 they sent it to America for the second time. It played for nine weeks in Los Angeles, and at the end of August it opened at the Broadhurst Theatre in New York.[[monitor,ibdb]]",
    "Alan David was four people in it.[[ibdb]] He was Mobbs, one of the poor boys at Dotheboys Hall, who is in trouble because he will not eat fat. He was Mr Folair, the actor and dancer in Mr Crummles’s troupe, and he was Mr Mantalini, who spends all his wife’s money and calls her pretty names. And he was old Arthur Gride, the moneylender, who has made up his mind to marry a girl young enough to be his granddaughter. A child, a dancer, a dandy and a miser: he had to be one after another of them, all in the one play.[[nick]]",
    "‘Spectacular success’ was the headline in The Christian Science Monitor. ‘You are theatrical!’ says young Nicholas when he first meets Mr Crummles, who takes it as a great compliment, and the critic said the same of the whole company: ‘These people are theatrical!’[[monitor]] The play closed on 12 October.[[ibdb]] It was twenty-five years before he had a part on Broadway again.",
    "## A Droll Welsh Gravedigger",
    "He went back to New York, but to Brooklyn. In the autumn of 2000 the Almeida Theatre took over two plays of Shakespeare’s, Richard II and Coriolanus, with Ralph Fiennes in the lead in both, and they played them turn about, from the first week of September to the first of October. Fiennes was a weak and elegant king in one of them, and in the other a soldier who despised the crowd.[[playbill]] Alan David was in the company for both.[[rada]] They took the plays to Tokyo as well.[[rada]]",
    "Then in 2001 the Royal Shakespeare Company did a Hamlet in modern dress, with Samuel West as the Prince. The King’s men wore sharp suits, and Hamlet had a video camera. It ran for more than four hours. Alan David was Polonius, the old courtier who is stabbed behind the curtain.[[wosham]]",
    "Polonius is generally played as a tedious old man. He did not do him like that. WhatsOnStage said that he made him ‘less of a fusspot and an old bore than is usual’.[[wosham]] The critic of ReviewsGate noticed what he did with the most famous piece of advice in the play. When he told his son, ‘To thine own self be true’, his voice caught on it.[[gate]]",
    "Polonius is dead long before the end. So he came on again in the last act, and was the Gravedigger. WhatsOnStage enjoyed him all over again: ‘a droll Welsh gravedigger’.[[wosham,gate]] The grave in that scene is Ophelia’s, and she is Polonius’s daughter. He had played the father, and now he dug the grave, and he did it as a Welshman.",
    "## Mr Sneed of Cardiff",
    "On 9 April 2005 Doctor Who went to Cardiff. It was the third story of the new series. The Doctor and Rose go back to the Cardiff of Queen Victoria’s time, and there are creatures made of gas about, and the dead have started to get up and walk, which is awkward for the undertaker. The undertaker is Gabriel Sneed, and he was Alan David.[[who]]",
    "Simon Callow was Charles Dickens. Eve Myles was Gwyneth. Mark Gatiss wrote it, and Euros Lyn directed it.[[who]] They used the New Theatre in Cardiff on 19 September 2004, and then the streets of old Cardiff had to be found somewhere else, so they were found in Swansea and in Monmouth. Beaufort Arms Court in Monmouth was the outside of Mr Sneed’s premises, on 21 September, and Headlands School at Penarth was the inside. They went back to Penarth for more on 19 and 20 October, and there was work in a studio at Newport too.[[wholoc]]",
    "‘Now I’m going to die in a dungeon … in Cardiff!’ says the Doctor.[[who]] He gets out. The story was set in Wales, and it was filmed in Wales, and the undertaker in the middle of it was an actor from Merthyr.[[who,wholoc]]",
    "## Llewellyn’s Land",
    "He has been in comedies on television for more than forty years. There was The Squirrels in the 1970s, about the accounts department of a firm that rented out televisions, where he was Harry, and always at odds with the book-keeper.[[squirrels,comedy]] There was Making Out, about the women on a factory floor in Manchester, in which he was Bernie.[[making,comedy]] In Goodnight Sweetheart he was a Prime Minister, Clement Attlee. He was Dr Basil Quinn for a whole series of Honey for Tea, and a football manager in The Thin Blue Line, and he turned up in Minder, and Lovejoy, and The Brittas Empire.[[comedy]] In 2005 John Sullivan, who wrote Only Fools and Horses, took two of its people out of London and put them on a farm. That was The Green Green Grass, and the neighbour over the hedge was Llewellyn.[[grass,rugby]]",
    "The British Comedy Guide describes Llewellyn like this. ‘He’s Welsh, fiercely patriotic and thinks the English should give him his land back. He doesn’t suffer fools gladly - which is a bit unfortunate as he lives next door to one.’[[grass]] Alan David played him through all four series, up to 2009. Rugby World thought that it was the part he was best known for.[[comedy,rugby]]",
    "And he kept coming home. He was in the 2006 Christmas special of High Hopes, which is set in the south Wales valleys, and in Gavin and Stacey the year after, in the last episode of the first series. In 2014 he was in Stella, Ruth Jones’s comedy, which is a valleys story too. He had seven episodes of Benidorm as Glynn Flint.[[comedy]] When Steve Speirs wrote The Tuckers, about a family of chancers in the valleys, there was a part in it for Alan David called Dai ‘Up and Down’. In 2021 he was Bert in the film Dream Horse.[[comedy]]",
    "There was plenty that was not comedy. He was in Les Misérables and The Hollow Crown, The Last Kingdom and Inspector Morse.[[rada]] He was in The Painted Veil with Edward Norton and Naomi Watts, and in The Oxford Murders with John Hurt and Elijah Wood. In Wimbledon, the film about tennis, he was the doctor.[[rugby,comedy]]",
    "## The Professor",
    "Jerusalem opened at the Royal Court in 2009.[[rugby]] Jez Butterworth’s play is about Johnny ‘Rooster’ Byron, who lives in a caravan in a wood in Wiltshire, and it all happens on St George’s Day. The council wants him out. The young people of the village come to him to drink, and Troy Whitworth is coming to give him a beating. It takes more than three hours, and the British Theatre Guide said that they went all too quickly.[[guide,rugby]] Mark Rylance was Rooster, and won the Olivier Award for Best Actor.[[rugby]]",
    "There is one old man among the hangers-on. He is the Professor, a retired one, who arrives in a beige suit and a tie and recites poetry, and in Rooster he has found somebody who will listen.[[komisar]] He ‘knows everything about our ancient lore’, said the British Theatre Guide.[[guide]] The play is as English as it could possibly be, with an English flag for a curtain. The man who carried its old learning about in his head came from Merthyr.",
    "It was named the best play of the year at the Evening Standard Awards. It moved to the Apollo in the West End, and on 21 April 2011 it opened at the Music Box on Broadway.[[rugby,ibdb]] It was not going to be altered much for the Americans. ‘They can’t Americanize it, because it’s about England,’ he said beforehand, though they might change a phrase or two.[[rugby]] So they gave the previews from 2 April, and went on rehearsing in the daytime, and found out as they went what an American audience understood and what it did not.[[rugby]] Rylance was Rooster again, and Mackenzie Crook, as his friend Ginger, had come over too.[[komisar]] It was to have finished in July, and it ran on until 21 August.[[rugby,ibdb]]",
    "!! ad-musicbox",
    "In 2022, eleven years later, it came back to the Apollo,[[londonist]] and he came back with it. The young ones were a new group. Sarah Crompton of WhatsOnStage picked out the members of the first cast who had returned to play beside Rylance and Crook, and his is the first name of them that she gives. They were ‘mining their roles with years of understanding’, she said.[[wosjer]]",
    "## Mr Pugh Reads at Table",
    "In between there was Dylan Thomas. In June 2021 the National Theatre had been dark for months, because of Covid. For the first performances in the Olivier after the lockdown they chose Under Milk Wood, with Michael Sheen, and Siân Phillips, and a company that was full of Welsh actors.[[nt]] They set it in a care home. A son comes to see his old father, whose memory is going, and tries to paint pictures in his mind with Dylan Thomas’s words. The staff and the other old people turn into the people of Llareggub.[[wosmilk]] The audience sat all round the stage. It was played from 16 June to 24 July.[[nt]]",
    "!! ad-milkwood",
    "-> person-dylan-thomas.html | Dylan Thomas, who wrote Under Milk Wood",
    "Alan David was Mr Pritchard, who is dead, and whose widow still makes him dust the blinds, and he was Mr Pugh, the schoolmaster.[[nt,milk]] Mr Pugh sits at dinner with Mrs Pugh, over cold cottage pie, and reads a book called Lives of the Great Poisoners. He has put a brown-paper cover on it. He underlines things, and smiles.[[milk]] WhatsOnStage picked him out as one of the turns of the evening, ‘simmering’ away over his book while ‘an icicle forms above their heads’.[[wosmilk]] BritishTheatre.com said that he was perfect as both of them. It was ‘a joy’, the critic wrote, ‘to hear Welsh voices on the National stage’.[[btmilk]]",
    "## Back to the Classroom",
    "He never quite gave up teaching. He has been a guest lecturer and director at the state university at Fullerton in California, and at Rice University in Houston. He is an Associate Teacher at the Royal Academy of Dramatic Art in London, and he sits on the panel that hears the auditions.[[rada]] The people who want to be actors now have to be heard by a man who was a teacher first and an actor afterwards, and who is still both.",
    "He has been a fool in the forest and a miser on Broadway. He has been an undertaker in Cardiff and a farmer who wanted his land back.[[caird,ibdb,who,grass]] But look at the two old men who came last. One was a schoolmaster and one was a professor. He had walked out of a classroom to go on the stage, and the stage, when he had been on it for more than thirty years, made a teacher of him again, and sent him to Broadway in a beige suit.",
])

P_CY = _own([
    "Yng ngwanwyn 2011 bu’n rhaid i’r dorf yn Old Deer Park, lle chwaraeai Cymry Llundain eu rygbi, ddod i arfer â llais arall. Am bedwar tymor Alan David fu’r dyn wrth y meicroffon. Roedd ganddo ddull theatrig o ddarllen tîm, ac weithiau câi enw’n anghywir. Unwaith rhoddodd Liam Gibson, ar yr asgell, iddynt fel Liam Neeson. Roeddent yn hoff iawn ohono.[[rugby]]",
    "Ond roedd y clwb yn gwthio am ddyrchafiad, a Nottingham i ddod yno yn y gemau ail gyfle, ac roedd y cyhoeddwr ar ei ffordd i Efrog Newydd. Rhaid oedd iddo hedfan ar 27 Mawrth. Roedd i fod ar Broadway, mewn drama a oedd wedi cipio’r West End. Roedd yn llawn cyffro, meddai wrth Rugby World, a byddai’n wych. Ond byddai’n gweld eisiau diwedd y tymor gyda Chymry Llundain, am ei fod yn mwynhau’r gwaith gymaint.[[rugby]]",
    "Ganed ef ym Merthyr Tudful, a bu’n athro nes iddo roi’r gorau iddi er mwyn actio.[[rugby]] Yn y ddrama ef oedd yr Athro.[[ibdb]]",
    "|| Pwy | Alan David, actor",
    "|| Ganed | 29 Rhagfyr, ym Merthyr Tudful",
    "|| Gwaith cyntaf | Dysgu",
    "|| Ar lwyfan | Y Royal Shakespeare Company, y National Theatre, y Royal Court, yr Almeida, Broadway",
    "|| Ar deledu | Doctor Who, The Green Green Grass, High Hopes, Stella, The Tuckers",
    "|| Yn dysgu yn | Yr Academi Frenhinol Celfyddyd Ddramatig, Llundain",
    "## Merthyr",
    "Merthyr oedd tref fwyaf Cymru am drigain mlynedd, pan oedd pedwar gwaith haearn mawr yn mynd ar unwaith, a Dowlais oedd y gwaith haearn mwyaf yn y byd.[[cite:g09-mw-rhydycar,cadw-dowlais]] Oddi yno, yn 1804, yr aeth y locomotif ager cyntaf erioed i deithio ar gledrau.[[cite:g09-mw-trevithick,guinness-loco]] Cododd y gweithwyr yn 1831, a chodi baner goch.[[cite:g09-pcw-industrial]] Yno y ganed Joseph Parry, a gyfansoddodd y dôn Aberystwyth.[[cite:pi-jpar-dwb]] Eiddo’r dref bellach yw castell y meistr haearn yng Nghyfarthfa, a gostiodd £30,000, a’i hamgueddfa hi ydyw.[[cite:g09-cadw-cyfarthfa]]",
    "!! ad-merthyr",
    "-> town-merthyr-tydfil.html | Merthyr Tudful, y dref haearn",
    "Anfonodd hi bobl ymhell. Aeth John Hughes o Ferthyr i’r Donets a chodi gwaith haearn a thref, a galwyd y dref yn Hughesoffka ar ei ôl. Daeth Samuel Griffith o Ferthyr yn brif ustus Queensland.[[cite:pi-jhughes-dwb,pi-sgrif-dwb]] Bu Alan David yn dysgu, ac yna gadawodd ddysgu am y llwyfan.[[rugby]] Nid yw’n gam mor hir â hynny. Rhaid i athro gael ei glywed yn y cefn.",
    "## Y Ffŵl yn y Fforest",
    "Erbyn 1977 roedd gyda’r Royal Shakespeare Company yn Stratford-upon-Avon, mewn rhan dda iawn. Roedd Trevor Nunn yn llwyfannu As You Like It, â chaneuon gan Stephen Oliver, ac Alan David oedd Touchstone, ffŵl y llys sy’n mynd gyda’r ddwy ferch i Fforest Arden a chwyno am y peth. Emrys James oedd Jaques bruddglwyfus. Kate Nelligan oedd Rosalind, a Charles Dance oedd y brawd drwg.[[caird]]",
    "Chwaraewyd hi yn Newcastle-upon-Tyne y gaeaf hwnnw, ac ym mis Medi 1978 aethant â hi i Lundain, i Theatr yr Aldwych, a John Caird yn helpu Nunn i gyfarwyddo. Torrwyd arni a’i hailgynllunio, ac roedd Rosalind newydd ac Orlando newydd, Celia newydd a dug drwg newydd. Yr un oedd Touchstone.[[caird]]",
    "## Pedwar Dyn mewn Un Ddrama",
    "I bobl sy’n hoffi drama hir y gwnaed Nicholas Nickleby y cwmni. Roedd y Royal Shakespeare Company wedi rhoi nofel gyfan Dickens ar y llwyfan, a chymerai dros wyth awr. Yn 1986 anfonwyd hi i America am yr eildro. Chwaraeodd am naw wythnos yn Los Angeles, a ddiwedd Awst agorodd yn Theatr y Broadhurst yn Efrog Newydd.[[monitor,ibdb]]",
    "Pedwar o bobl oedd Alan David ynddi.[[ibdb]] Ef oedd Mobbs, un o fechgyn tlawd Dotheboys Hall, sydd mewn trwbl am na wnaiff fwyta braster. Ef oedd Mr Folair, yr actor a’r dawnsiwr yng nghwmni Mr Crummles, ac ef oedd Mr Mantalini, sy’n gwario holl arian ei wraig ac yn galw enwau tlws arni. Ac ef oedd yr hen Arthur Gride, y benthyciwr arian, sydd wedi rhoi ei fryd ar briodi merch ddigon ifanc i fod yn wyres iddo. Plentyn, dawnsiwr, dandi a chybydd: rhaid oedd iddo fod y naill ar ôl y llall, i gyd yn yr un ddrama.[[nick]]",
    "Llwyddiant ysgubol, meddai’r pennawd yn The Christian Science Monitor. Dywed Nicholas ifanc wrth Mr Crummles, pan gyfarfyddant gyntaf, ei fod yn theatrig, a chymer hwnnw’r peth yn glod mawr. Dywedodd y beirniad yr un peth am y cwmni i gyd: pobl theatrig yw’r rhain.[[monitor]] Caeodd y ddrama ar 12 Hydref.[[ibdb]] Bu’n bum mlynedd ar hugain cyn iddo gael rhan ar Broadway eto.",
    "## Torrwr Beddau Cymreig Ffraeth",
    "Aeth yn ôl i Efrog Newydd, ond i Brooklyn. Yn hydref 2000 aeth Theatr yr Almeida â dwy ddrama gan Shakespeare drosodd, Richard II a Coriolanus, a Ralph Fiennes yn y brif ran yn y ddwy, a’u chwarae bob yn ail, o wythnos gyntaf Medi hyd y cyntaf o Hydref. Brenin gwan a choeth oedd Fiennes yn y naill, ac yn y llall milwr a ddirmygai’r dorf.[[playbill]] Roedd Alan David yn y cwmni ar gyfer y ddwy.[[rada]] Aethant â’r dramâu i Tokyo hefyd.[[rada]]",
    "Yna yn 2001 gwnaeth y Royal Shakespeare Company Hamlet mewn dillad modern, a Samuel West yn Dywysog. Gwisgai gwŷr y Brenin siwtiau trwsiadus, ac roedd gan Hamlet gamera fideo. Rhedai am dros bedair awr. Alan David oedd Polonius, yr hen ŵr llys a drywenir y tu ôl i’r llen.[[wosham]]",
    "Hen ŵr diflas yw Polonius gan amlaf. Nid felly y gwnaeth ef ef. Yn ôl WhatsOnStage, roedd yn llai o hen ffwdanwr ac o hen ddiflaswr nag arfer.[[wosham]] Sylwodd beirniad ReviewsGate ar yr hyn a wnaeth â’r cyngor enwocaf yn y ddrama. Pan ddywedodd wrth ei fab am fod yn driw iddo’i hun, torrodd ei lais arno.[[gate]]",
    "Mae Polonius wedi marw ymhell cyn y diwedd. Felly daeth ymlaen eto yn yr act olaf, yn Dorrwr Beddau. Mwynhaodd WhatsOnStage ef o’r newydd: torrwr beddau Cymreig ffraeth.[[wosham,gate]] Bedd Ophelia yw’r bedd yn yr olygfa honno, a merch Polonius yw hi. Roedd wedi chwarae’r tad, ac yn awr ef a dorrai’r bedd, a gwnaeth hynny’n Gymro.",
    "## Mr Sneed o Gaerdydd",
    "Ar 9 Ebrill 2005 aeth Doctor Who i Gaerdydd. Trydedd stori’r gyfres newydd oedd hi. Mae’r Doctor a Rose yn mynd yn ôl i Gaerdydd oes Victoria, ac mae creaduriaid o nwy o gwmpas, ac mae’r meirw wedi dechrau codi a cherdded, sy’n lletchwith i’r trefnydd angladdau. Gabriel Sneed yw hwnnw, ac Alan David oedd ef.[[who]]",
    "Simon Callow oedd Charles Dickens. Eve Myles oedd Gwyneth. Mark Gatiss a’i hysgrifennodd, ac Euros Lyn a gyfarwyddodd.[[who]] Defnyddiwyd y Theatr Newydd yng Nghaerdydd ar 19 Medi 2004, ac yna rhaid oedd cael hyd i strydoedd yr hen Gaerdydd yn rhywle arall, ac yn Abertawe ac yn Nhrefynwy y’u cafwyd. Beaufort Arms Court yn Nhrefynwy oedd y tu allan i le Mr Sneed, ar 21 Medi, ac Ysgol Headlands ym Mhenarth oedd y tu mewn. Aethant yn ôl i Benarth am ragor ar 19 a 20 Hydref, a bu gwaith mewn stiwdio yng Nghasnewydd hefyd.[[wholoc]]",
    "Mae’r Doctor yn cwyno ei fod ar fin marw mewn daeargell, ac yng Nghaerdydd o bobman.[[who]] Mae’n dianc. Yng Nghymru y gosodwyd y stori, ac yng Nghymru y’i ffilmiwyd, ac actor o Ferthyr oedd y trefnydd angladdau yn ei chanol.[[who,wholoc]]",
    "## Tir Llewellyn",
    "Bu mewn comedïau ar y teledu am dros ddeugain mlynedd. Dyna The Squirrels yn y 1970au, am adran gyfrifon cwmni a rentai setiau teledu, lle’r oedd yn Harry, ac yn anghytuno beunydd â’r ceidwad llyfrau.[[squirrels,comedy]] Dyna Making Out, am y merched ar lawr ffatri ym Manceinion, lle’r oedd yn Bernie.[[making,comedy]] Yn Goodnight Sweetheart bu’n Brif Weinidog, Clement Attlee. Bu’n Dr Basil Quinn am gyfres gyfan o Honey for Tea, ac yn rheolwr pêl-droed yn The Thin Blue Line, ac ymddangosodd yn Minder, ac yn Lovejoy, ac yn The Brittas Empire.[[comedy]] Yn 2005 cymerodd John Sullivan, awdur Only Fools and Horses, ddau o bobl honno allan o Lundain a’u rhoi ar fferm. The Green Green Grass oedd hon, a’r cymydog dros y clawdd oedd Llewellyn.[[grass,rugby]]",
    "Cymro yw Llewellyn, medd y British Comedy Guide, yn wladgarol i’r carn, ac mae’n meddwl y dylai’r Saeson roi ei dir yn ôl iddo. Nid yw’n hoff o ffyliaid, sy’n anffodus braidd, gan ei fod yn byw drws nesaf i un.[[grass]] Chwaraeodd Alan David ef drwy’r pedair cyfres, hyd 2009. Am y rhan hon yr oedd fwyaf adnabyddus, ym marn Rugby World.[[comedy,rugby]]",
    "A daliai i ddod adref. Roedd yn rhaglen Nadolig 2006 High Hopes, a osodir yng nghymoedd y de, ac yn Gavin and Stacey y flwyddyn wedyn, ym mhennod olaf y gyfres gyntaf. Yn 2014 roedd yn Stella, comedi Ruth Jones, sydd hefyd yn stori am y cymoedd. Cafodd saith pennod o Benidorm fel Glynn Flint.[[comedy]] Pan ysgrifennodd Steve Speirs The Tuckers, am deulu o rai mentrus yn y cymoedd, roedd rhan ynddi i Alan David o’r enw Dai ‘Up and Down’. Yn 2021 ef oedd Bert yn y ffilm Dream Horse.[[comedy]]",
    "Roedd digon nad oedd yn gomedi. Bu yn Les Misérables ac yn The Hollow Crown, yn The Last Kingdom ac yn Inspector Morse.[[rada]] Bu yn The Painted Veil gydag Edward Norton a Naomi Watts, ac yn The Oxford Murders gyda John Hurt ac Elijah Wood. Yn Wimbledon, y ffilm am dennis, ef oedd y meddyg.[[rugby,comedy]]",
    "## Yr Athro",
    "Agorodd Jerusalem yn y Royal Court yn 2009.[[rugby]] Mae drama Jez Butterworth yn sôn am Johnny ‘Rooster’ Byron, sy’n byw mewn carafán mewn coedwig yn Wiltshire, ac ar Ddydd San Siôr y mae’r cyfan yn digwydd. Mae’r cyngor am ei gael allan. Daw pobl ifanc y pentref ato i yfed, ac mae Troy Whitworth yn dod i roi curfa iddo. Mae’n cymryd dros dair awr, ac yn rhy gyflym o lawer yr aethant, meddai’r British Theatre Guide.[[guide,rugby]] Mark Rylance oedd Rooster, ac enillodd Wobr Olivier am yr Actor Gorau.[[rugby]]",
    "Mae un hen ŵr ymhlith y criw o’i gwmpas. Yr Athro yw hwnnw, un wedi ymddeol, sy’n cyrraedd mewn siwt lwydfelyn a thei ac yn adrodd barddoniaeth, ac yn Rooster mae wedi cael hyd i rywun a wrendy arno.[[komisar]] Mae’n gwybod popeth am hen ddysg y wlad, meddai’r British Theatre Guide.[[guide]] Mae’r ddrama mor Seisnig ag y gallai fod, a baner Lloegr yn llen iddi. O Ferthyr y deuai’r dyn a gariai ei hen ddysg yn ei ben.",
    "Enwyd hi’n ddrama orau’r flwyddyn yng Ngwobrau’r Evening Standard. Symudodd i’r Apollo yn y West End, ac ar 21 Ebrill 2011 agorodd yn y Music Box ar Broadway.[[rugby,ibdb]] Nid oedd fawr o newid i fod arni i’r Americanwyr. Ni allent ei Hamericaneiddio, meddai ymlaen llaw, am mai am Loegr y mae, er y gallent newid ambell ymadrodd.[[rugby]] Felly cynhaliwyd rhagberfformiadau o 2 Ebrill, a dal i ymarfer yn ystod y dydd, a chael gwybod wrth fynd ymlaen beth a ddeallai cynulleidfa o Americanwyr a beth na ddeallai.[[rugby]] Rylance oedd Rooster eto, ac roedd Mackenzie Crook, fel ei ffrind Ginger, wedi dod drosodd hefyd.[[komisar]] Roedd i fod i orffen ym mis Gorffennaf, a rhedodd ymlaen tan 21 Awst.[[rugby,ibdb]]",
    "!! ad-musicbox",
    "Yn 2022, un mlynedd ar ddeg yn ddiweddarach, daeth yn ôl i’r Apollo,[[londonist]] a daeth yntau’n ôl gyda hi. Criw newydd oedd y rhai ifanc. Tynnodd Sarah Crompton o WhatsOnStage sylw at aelodau’r cast cyntaf a oedd wedi dychwelyd i chwarae wrth ochr Rylance a Crook, a’i enw ef yw’r cyntaf ohonynt a rydd. Roeddent yn cloddio’u rhannau, meddai, â blynyddoedd o ddealltwriaeth.[[wosjer]]",
    "## Mr Pugh yn Darllen wrth y Bwrdd",
    "Rhwng y ddau dro bu Dylan Thomas. Ym mis Mehefin 2021 roedd y National Theatre wedi bod yn dywyll ers misoedd, oherwydd Covid. Ar gyfer y perfformiadau cyntaf yn yr Olivier ar ôl y cyfnod clo dewiswyd Under Milk Wood, gyda Michael Sheen, a Siân Phillips, a chwmni’n llawn actorion o Gymru.[[nt]] Mewn cartref gofal y gosodwyd hi. Daw mab i weld ei hen dad, y mae ei gof yn pallu, a cheisio peintio lluniau yn ei feddwl â geiriau Dylan Thomas. Mae’r staff a’r hen bobl eraill yn troi’n bobl Llareggub.[[wosmilk]] Eisteddai’r gynulleidfa o gwmpas y llwyfan i gyd. Chwaraewyd hi o 16 Mehefin hyd 24 Gorffennaf.[[nt]]",
    "!! ad-milkwood",
    "-> person-dylan-thomas.html | Dylan Thomas, awdur Under Milk Wood",
    "Alan David oedd Mr Pritchard, sydd wedi marw, a’i weddw’n dal i wneud iddo dynnu llwch y bleindiau, ac ef oedd Mr Pugh, yr ysgolfeistr.[[nt,milk]] Mae Mr Pugh yn eistedd wrth ei ginio gyda Mrs Pugh, uwchben pastai bwthyn oer, ac yn darllen llyfr o’r enw Lives of the Great Poisoners. Mae wedi rhoi clawr papur llwyd amdano. Mae’n tanlinellu pethau, ac yn gwenu.[[milk]] Dewisodd WhatsOnStage ef yn un o berfformiadau’r noson, yn mudferwi uwchben ei lyfr a phibonwy’n ffurfio uwch eu pennau.[[wosmilk]] Yn ôl BritishTheatre.com roedd yn berffaith fel y ddau. Llawenydd, meddai’r beirniad, oedd clywed lleisiau Cymreig ar lwyfan y National.[[btmilk]]",
    "## Yn Ôl i’r Ystafell Ddosbarth",
    "Ni roddodd y gorau i ddysgu’n llwyr. Bu’n ddarlithydd gwadd ac yn gyfarwyddwr ym mhrifysgol y dalaith yn Fullerton yng Nghaliffornia, ac ym Mhrifysgol Rice yn Houston. Mae’n athro cysylltiol yn yr Academi Frenhinol Celfyddyd Ddramatig yn Llundain, ac yn eistedd ar y panel sy’n gwrando’r clyweliadau.[[rada]] Rhaid i’r rhai sydd am fod yn actorion yn awr gael eu clywed gan ddyn a fu’n athro’n gyntaf, ac yn actor wedyn, ac sy’n dal i fod y ddau.",
    "Bu’n ffŵl yn y fforest ac yn gybydd ar Broadway. Bu’n drefnydd angladdau yng Nghaerdydd ac yn ffermwr a oedd am gael ei dir yn ôl.[[caird,ibdb,who,grass]] Ond edrychwch ar y ddau hen ŵr a ddaeth olaf. Ysgolfeistr oedd un ac athro prifysgol oedd y llall. Cerddasai allan o ystafell ddosbarth i fynd ar y llwyfan, a’r llwyfan, wedi iddo fod arno am dros ddeng mlynedd ar hugain, a’i gwnaeth yn athro drachefn, a’i anfon i Broadway mewn siwt lwydfelyn.",
])

STORY = dict(id="alan-david-actor", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-merthyr-tydfil.html", "Merthyr Tydfil", "Merthyr Tudful"), ("person-dylan-thomas.html", "Dylan Thomas", "Dylan Thomas")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Alan David of Merthyr Tydfil gave up teaching to act. He was Shakespeare’s fool at Stratford, four people in one play on Broadway, the undertaker in Doctor Who’s first trip to Cardiff, and the Professor in Jerusalem, in London and New York.",
  sumCy="Rhoddodd Alan David o Ferthyr Tudful y gorau i ddysgu er mwyn actio. Bu’n ffŵl Shakespeare yn Stratford, yn bedwar dyn mewn un ddrama ar Broadway, yn drefnydd angladdau pan aeth Doctor Who i Gaerdydd, ac yn Athro yn Jerusalem, yn Llundain ac Efrog Newydd.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"alan-david-actor": dict(cy_slug="alan-david-actor", picture="c:MerthyrTydfilCyfarthfaCastleFrontView.jpg@50% 55%",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Rugby World", "London Welsh match-day announcer heading to Broadway", "8 March 2011",
       "His own words on Broadway and London Welsh.", "Ei eiriau ei hun am Broadway a Chymry Llundain.", _RU),
      (_O, "Royal Academy of Dramatic Art", "Alan David, Associate Teacher", "RADA, London",
       "His work on stage and screen, and his teaching.", "Ei waith ar lwyfan a sgrin, a’i ddysgu.", _RA),
      (_O, "The Broadway League", "Alan David", "Internet Broadway Database",
       "His birthplace and his parts on Broadway.", "Man ei eni a’i rannau ar Broadway.", _IB),
      (_O, "John Caird", "As You Like It: RSC 1977", "johncaird.com",
       "The casts at Stratford and the Aldwych.", "Y ddau gast, yn Stratford a’r Aldwych.", _JC),
      (_O, "National Theatre", "Under Milk Wood (2021)", "National Theatre, London",
       "The cast and dates.", "Y cast a’r dyddiadau.", _NT),
      (_O, "BBC Studios", "The Unquiet Dead", "Doctor Who",
       "The cast of the Cardiff story.", "Cast y stori am Gaerdydd.", _DW),
      (_W, "Sarah Crompton", "Jerusalem review", "WhatsOnStage, 29 April 2022",
       "The return of the first cast.", "Dychweliad y cast cyntaf.", _WJ),
      (_W, "British Comedy Guide", "Alan David", "British Comedy Guide",
       "His parts in comedy.", "Ei rannau mewn comedi.", _BC),
    ])}
