"""Leslie (Ivor Leslie, ‘Les’) Dilley of the Rhondda, art director and production designer: a long read (story-leslie-dilley-star-wars-oscars.html). For 11 January 2027.

Born 11 January 1941, died 20 May 2025. Laughing Place prints 11 July, a slip: The Hollywood Reporter gives 11 January.
Read for this page (no Wikipedia): The Hollywood Reporter, TheWrap, The A.V. Club and the Idaho Mountain Express, 2025; Buzz, Cardiff, 2020 (his own words); The Guardian (opening paragraphs, on inkl);
The Astro-droids of 1977 (quoting Kenny Baker, 1978, and Roger Christian’s Cinema Alchemist); Visit Wales; People’s Collection Wales; Movie Locations; GamesRadar; SCIWAY; ScreenSkills (plasterer and art director).
Pontygwaith, his mother’s childhood home: BAFTA Cymru’s announcement of 14 October 2020, read as BritFlix printed it (bafta.org refuses).
"""
from lrkit import SA2, fig, sources

BY4_ = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-ldi-")
_THR = "https://www.hollywoodreporter.com/movies/movie-news/les-dilley-dead-art-director-star-wars-1236229476"
_WRAP = "https://www.thewrap.com/les-dilley-oscar-winning-star-wars-art-director-dies-at-84/"
_AV = "https://www.avclub.com/les-dilley-dies-star-wars-raiders-of-the-lost-ark-alien"
_IME = "https://www.mtexpress.com/obituaries/ivor-leslie-dilley/article_54d21c29-7d97-4eb1-9443-42f16f0910b8.html"
_BUZZ = "https://www.buzzmag.co.uk/?p=58327"
_GDN = "https://www.inkl.com/news/leslie-dilley-obituary"
_DROID = "https://sites.google.com/site/3dsfinfo/astro-droids/ii-the-astro-droids-of-1977"
_VW = "https://visitwales.com/things-do/attractions/tv-and-film-locations/story-wales-and-millennium-falcon"
_PCW = "https://www.peoplescollection.wales/items/2005016"
_ML = "https://movie-locations.com/movies/a/American-Werewolf-In-London.php"
_GR = "https://www.gamesradar.com/the-story-behind-an-american-werewolf-in-london/"
_SCI = "https://www.sciway.net/movies/sc-movie-abyss.html"
_BAF = "https://britflix.news/star-wars-alien-raiders-of-the-lost-ark-and-the-abyss-art-director-production-designer-to-be-honoured-at-british-academy-cymru-awards/"
_SSP = "https://www.screenskills.com/media/pksnosmi/plasterer-skills-checklist.pdf"
_SSA = "https://www.screenskills.com/media/8416/ad-v6-final_clean.pdf"

FIGS = {
    "ldi-rhondda": fig("View of the Rhondda from Penrhys, Rhondda Cynon Taf, Wales.jpg", "Rosser1954", BY4_,
        "The Rhondda from Penrhys. Leslie Dilley was born at Pontygwaith, in the Rhondda, on 11 January 1941",
        "Y Rhondda o Benrhys. Ym Mhont-y-gwaith, yn y Rhondda, y ganed Leslie Dilley ar 11 Ionawr 1941", 960, 506),
    "ldi-pembroke": fig("The Flying Boat Centre, Pembroke Dock - geograph.org.uk - 4383585.jpg", "Jaggery", SA2,
        "The flying boat centre at Pembroke Dock. The Millennium Falcon for The Empire Strikes Back was built in the town in 1979, in one of the old flying boat hangars",
        "Canolfan y cychod hedfan yn Noc Penfro. Yn y dref hon, yn un o hen awyrendai’r cychod hedfan, yr adeiladwyd y Millennium Falcon ar gyfer The Empire Strikes Back yn 1979", 800, 553),
}

CITES = dict([
    _src("thr", "The Hollywood Reporter, 2025", "The Hollywood Reporter, 2025", "Les Dilley, ‘Star Wars,’ ‘Raiders of the Lost Ark’ Art Director, Dies at 84",
         "Etan Vlessing, The Hollywood Reporter, 24 May 2025", "Etan Vlessing, The Hollywood Reporter, 24 Mai 2025",
         "Born 11 January 1941 in the Rhondda; the apprenticeship, the films, the great tank, and the words of his family.",
         "Ganed 11 Ionawr 1941 yn y Rhondda; y brentisiaeth, y ffilmiau, y tanc mawr, a geiriau ei deulu.", _THR),
    _src("wrap", "TheWrap, 2025", "TheWrap, 2025", "Les Dilley, Oscar-Winning ‘Star Wars’ Art Director, Dies at 84", "Stephanie Kaloi, TheWrap, 24 May 2025", "Stephanie Kaloi, TheWrap, 24 Mai 2025",
         "The sandcrawler, the landspeeder and the cantina; his large family in England and Wales.", "Y sandcrawler, y landspeeder a’r cantina; ei deulu mawr yn Lloegr a Chymru.", _WRAP),
    _src("av", "The A.V. Club, 2025", "The A.V. Club, 2025", "Les Dilley has died", "The A.V. Club, May 2025", "The A.V. Club, Mai 2025",
         "The boulder, the droid built in secret, the run of films, and James Cameron’s words in 2020.", "Y garreg fawr, y droid a wnaed yn gyfrinachol, y gyfres o ffilmiau, a geiriau James Cameron yn 2020.", _AV),
    _src("ime", "Idaho Mountain Express, 2025", "Idaho Mountain Express, 2025", "Ivor Leslie Dilley", "Obituary, Idaho Mountain Express, 2025", "Ysgrif goffa, Idaho Mountain Express, 2025",
         "Wembley Park, Willesden, the Oscars, the house he built at Hailey, and his last years.", "Wembley Park, Willesden, yr Oscars, y tŷ a gododd yn Hailey, a’i flynyddoedd olaf.", _IME),
    _src("buzz", "Buzz, Cardiff, 2020", "Buzz, Caerdydd, 2020", "Leslie Dilley: Interview", "Carl Marsh, Buzz, 23 October 2020", "Carl Marsh, Buzz, 23 Hydref 2020",
         "His own account of Tunisia, R2-D2, the moonbox, filming in Wales, and The Abyss.", "Ei hanes ei hun am Tunisia, R2-D2, y blwch lleuad, ffilmio yng Nghymru, a The Abyss.", _BUZZ),
    _src("gdn", "The Guardian, 2025", "The Guardian, 2025", "Leslie Dilley obituary", "Anthony Hayward, The Guardian, 2025, opening paragraphs on inkl", "Anthony Hayward, The Guardian, 2025, y paragraffau agoriadol ar inkl",
         "The cardboard drum with cardboard arms, and the search for an actor strong enough.", "Y drwm cardbord â breichiau cardbord, a’r chwilio am actor digon cryf.", _GDN),
    _src("droid", "The Astro-droids of 1977", "The Astro-droids of 1977", "The Astro-droids of 1977", "3DSF, a study of how the first R2-D2 droids were made", "3DSF, astudiaeth o’r modd y gwnaed y droids R2-D2 cyntaf",
         "Quotes Kenny Baker (Cinefantastique, 1978) and Roger Christian (Cinema Alchemist) on Les Dilley in the desert.",
         "Yn dyfynnu Kenny Baker (Cinefantastique, 1978) a Roger Christian (Cinema Alchemist) am Les Dilley yn yr anialwch.", _DROID),
    _src("vw", "Visit Wales", "Croeso Cymru", "The story of Wales and the Millennium Falcon", "Visit Wales", "Croeso Cymru",
         "Marcon Fabrications, the code name Magic Roundabout, and Richard Marquand of Cardiff.", "Marcon Fabrications, yr enw cudd Magic Roundabout, a Richard Marquand o Gaerdydd.", _VW),
    _src("pcw", "People’s Collection Wales, 2020", "Casgliad y Werin Cymru, 2020", "The North Atlantic and a Galaxy Far Far Away", "Rhys Jones, People’s Collection Wales, 2020", "Rhys Jones, Casgliad y Werin Cymru, 2020",
         "The flying boats of Pembroke Dock, the hangars, and the spaceship.", "Cychod hedfan Doc Penfro, yr awyrendai, a’r llong ofod.", _PCW),
    _src("ml", "Movie Locations", "Movie Locations", "An American Werewolf in London: film locations", "The Worldwide Guide to Movie Locations", "The Worldwide Guide to Movie Locations",
         "Crickadarn, the road below Hay Bluff, and the rebuilt Piccadilly Circus.", "Crucadarn, y ffordd islaw Penybegwn, a’r Piccadilly Circus a ailgodwyd.", _ML),
    _src("gr", "GamesRadar", "GamesRadar", "The Story Behind An American Werewolf in London", "James White, GamesRadar", "James White, GamesRadar",
         "John Landis on two February nights in Piccadilly Circus.", "John Landis am ddwy noson o Chwefror yn Piccadilly Circus.", _GR),
    _src("sci", "SCIWAY, South Carolina", "SCIWAY, De Carolina", "The Abyss, filmed in South Carolina", "South Carolina Information Highway", "South Carolina Information Highway",
         "The power station at Gaffney that never ran, and the largest underwater set of its day.", "Yr atomfa yn Gaffney na fu erioed ar waith, a’r set danddwr fwyaf hyd hynny.", _SCI),
    _src("baf", "BAFTA Cymru, 2020", "BAFTA Cymru, 2020", "Art Director/Production Designer to be honoured at British Academy Cymru Awards", "BAFTA Cymru’s announcement, printed by BritFlix, 14 October 2020", "Cyhoeddiad BAFTA Cymru, fel y’i hargraffwyd gan BritFlix, 14 Hydref 2020",
         "His birth at Pontygwaith, the five-year apprenticeship, Pinewood, the art department in 1966, and his words on the award.", "Ei eni ym Mhont-y-gwaith, y brentisiaeth bum mlynedd, Pinewood, yr adran gelf yn 1966, a’i eiriau am y wobr.", _BAF),
    _src("ssp", "ScreenSkills: plasterer", "ScreenSkills: plastrwr", "Plasterer: skills checklist", "ScreenSkills, construction department", "ScreenSkills, yr adran adeiladu",
         "What a film plasterer does: moulds, casts, and work from drawings.", "Gwaith plastrwr ffilm: mowldiau, castiau, a gweithio o luniadau.", _SSP),
    _src("ssa", "ScreenSkills: art director", "ScreenSkills: cyfarwyddwr celf", "Art director: skills checklist", "ScreenSkills, art department", "ScreenSkills, yr adran gelf",
         "What an art director does for the production designer.", "Gwaith y cyfarwyddwr celf i’r dylunydd cynhyrchu.", _SSA),
])

TITLE = "Leslie Dilley: From the Rhondda to Star Wars and Two Oscars"
TITLE_CY = "Leslie Dilley: O’r Rhondda i Star Wars a Dau Oscar"

P_EN = _own([
    "A robot cannot walk on sand. The little one that they had brought to Tunisia in 1976 could hardly walk on a floor. It was a metal barrel with a man inside, and in the dunes the ground shifted under it every time it put its weight down. So wherever the robot had to go, a man from the Rhondda went first. He laid boards in the desert, and he covered them with sand, and he moved about until he found the place where the camera could not see them.[[droid]]",
    "His name was Leslie Dilley, and most people called him Les. The robot was R2-D2. The film was Star Wars, and it brought him an Oscar. He won a second for Raiders of the Lost Ark, and was nominated for three more.[[thr]]",
    "|| Who | Ivor Leslie Dilley, art director and production designer",
    "|| Born | Pontygwaith, in the Rhondda, 11 January 1941",
    "|| Died | San Miguel de Allende, Mexico, 20 May 2025, aged 84",
    "|| Trade | Apprentice plasterer at a film studio, at fifteen",
    "|| Oscars | Star Wars (1977) and Raiders of the Lost Ark (1981)",
    "|| Nominated | Alien, The Empire Strikes Back and The Abyss",
    "|| Honoured in Wales | BAFTA Cymru award for Outstanding Contribution to Film and Television, 2020",
    "## The Rhondda, 1941",
    "He was born in the Rhondda on 11 January 1941, in the second winter of the war, at Pontygwaith, in the house where his mother had been a child.[[thr,baf]] The place had been built very fast. There were 951 people in the Rhondda in 1851, and 113,735 in 1901, and coal had brought them all.[[cite:g40-hirwaun-llynfawr]] It was a place where people worked with their hands.",
    "!! ldi-rhondda",
    "When the war ended his family went back to London, and he grew up at Wembley Park.[[ime]] He was a small boy when he left. But there was a large family still in Wales, and there was one until the end of his life.[[wrap]] When a magazine in Cardiff wrote about him in 2020 it called him Rhondda Valley-born, and he told it that filming in Wales had been a great experience.[[buzz]]",
    "-> place-rhondda-heritage-park.html | The Rhondda Heritage Park",
    "## The Plasterer’s Boy",
    "He left school for work at fifteen, and he did not go into the film business by way of a drama school or a camera. He went in by way of a bucket of plaster. The Associated British Picture Corporation took him on as an apprentice, to learn plastering and construction. While he was doing that he studied architecture and building construction at Willesden Technical College.[[thr]]",
    "He served the whole five years of it.[[baf]] A film plasterer makes moulds and casts from them, and what comes out of the mould may be a brick wall, or an aeroplane, or a monster. He works from a drawing, and what he makes has to fit it.[[ssp]] Les Dilley learned to read the drawings first, and afterwards he learned to make them. Pinewood, the other great studio, had told him when he was a boy that it had no place for him. By twenty-one he was working there, and he was a master plasterer.[[baf]]",
    "From Russia with Love, the James Bond picture of 1963, was one of the films that he plastered.[[baf,ime]] In 1966 he went into the art department as a junior draughtsman.[[baf]] He rose one step at a time, and was an assistant art director on films such as Kelly’s Heroes and Jesus Christ Superstar. In 1973 he was an art director, on Richard Lester’s The Three Musketeers.[[thr,ime]] It had taken him seventeen years from the first bucket of plaster.",
    "The names of these jobs are confusing to people outside the business. The production designer decides how the whole film is to look. The art director has to get it made. He takes the designer’s ideas and turns them into a place that can be built and used, and he oversees the building of it, and keeps to the time and the money.[[ssa]] An on-set art director, which is what Dilley was on Star Wars, does not go back to the drawing office when the filming starts. He works beside the film crew and mends whatever goes wrong. ‘On-the-spot problem solving’, he called it.[[buzz]]",
    "## A Cardboard Drum with Cardboard Arms",
    "Then came George Lucas. He was a young American director with a story about two robots. The production designer was John Barry, and the men who worked with him were Norman Reynolds, Roger Christian and Les Dilley.[[thr]]",
    "One of the two robots was small. An artist, Ralph McQuarrie, had painted it, and it looked splendid in the painting. Nobody knew how it was to move. Nowadays a computer would do it. In 1975 there had to be a thing. ‘We started out with a cardboard drum,’ Dilley remembered, ‘added cardboard arms and then tried to walk it.’ It was a head-scratching business.[[gdn]]",
    "He built one version after another. In the end Dilley, Lucas and Barry settled on a robot that a very small person could step into and walk about in. They tried several actors, and many of them were not strong enough.[[gdn]] A draughtsman called Peter Childs made the working drawing, and Dilley gave him the credit for it.[[buzz]] An engineering firm called Peteric made most of the metal droids.[[droid]] It is how all these things are done. Nobody makes a robot by himself.",
    "They found their man in the end. He was Kenny Baker, who was three feet eight inches tall, and he was strong, and he had been on the stage for years. But he did not want to do it. He and his partner had a comic act with music, and they were hoping to be on the television programme Opportunity Knocks.[[droid]] ‘I actually had to go to Kenny’s home and convince him to take on the role!’ said Dilley.[[buzz]]",
    "Baker told the same story in 1978. He had turned the film down four times, he said. ‘Les Dilley, John Barry’s assistant, persuaded me to do it.’[[droid]] Anyone who has ever felt sorry for R2-D2, or laughed at him, owes something to that visit. The robot was on the screen from 1977 until 2019.[[gdn]]",
    "## The Man Who Went to Tunisia",
    "They filmed the desert planet in Tunisia. Dilley had a hand in nearly everything that stood on the sand there: the farm where Luke Skywalker lives with his uncle and aunt, the outside of the cantina, the hut where Obi-Wan Kenobi is hiding, and the landspeeder, which had begun as a much larger vehicle. He was very proud of the sandcrawler, the great rusty fortress on tracks where the scavengers live.[[buzz]]",
    "And he was responsible for R2-D2. That was a job in itself. There was the droid with Baker in it, and there was another that was worked by radio, and neither of them could be trusted. The radio one fell over. So Dilley and Roger Christian had a third ready, that nobody had been told about, which could be pulled along on a string.[[buzz,droid]]",
    "Christian tells what happened next. The producer, Gary Kurtz, was worried about the time. He asked Les if he had any monofilament. Les went rushing round the back of the set, and he asked everybody he met, and there was not one of them who knew what monofilament was. Then somebody said that it might be fishing line. So Les went back and showed the producer the secret R2-D2, all ready, with the fishing line tied to it. ‘Yes,’ said Kurtz, ‘that’s what I meant.’[[droid]]",
    "When the desert was finished they went back to the studio in England, and Dilley was on the set there too.[[buzz]] The film came out in 1977, and was seen by more people than anybody had thought possible. Barry, Reynolds, Christian and Dilley were given an Oscar each.[[av]] He was thirty-seven.",
    "-> person-richard-burton.html | Richard Burton, from Pontrhydyfen to Hollywood",
    "## The Starship from Pembroke Dock",
    "He was an art director on the second film as well, The Empire Strikes Back, and he was nominated for the Oscar again.[[ime]] And here Wales comes into the story a second time.",
    "In the first film there had only been a piece of Han Solo’s spaceship, the Millennium Falcon, and the rest of it was painted. Now Lucas wanted the whole ship. It had to be built somewhere very large. The people who got the job were a firm of engineers in Pembrokeshire, Marcon Fabrications, who made heavy steel things for the oil industry at Milford Haven.[[vw,pcw]]",
    "They built it at Pembroke Dock in 1979, in one of the enormous hangars where the Sunderland flying boats had been kept in the war. Thirty or forty people worked on it for three months. It weighed twenty-three tonnes. The work was supposed to be a secret, and it had a code name, which was Magic Roundabout. Nobody in the town was deceived for long. There was a UFO in the old hangar, and everybody knew. When it was done they took it to pieces, and it went up the M4 to the studio at Elstree.[[vw,pcw]]",
    "!! ldi-pembroke",
    "-> town-pembroke-dock.html | Pembroke Dock, the town that built ships for the Navy",
    "The third film of the three, Return of the Jedi, was directed by a man from Cardiff, Richard Marquand.[[vw]] So it was a Rhondda man who saw R2-D2 across the sand, and Pembrokeshire people who built the Falcon, and a Cardiff man who brought the story to its end.",
    "## Pushing the Boulder",
    "The years around 1980 were the busiest of his life. He was an art director on Superman and on Alien and The Empire Strikes Back, and then on Raiders of the Lost Ark and An American Werewolf in London, one after another. Any one of them would have been enough to make a name. They are still being shown.[[av,thr]]",
    "For Ridley Scott’s Alien, in 1979, he had to build things that looked as if nobody had built them. The Swiss artist H. R. Giger had painted a world that was half bones and half machinery, and it had to be turned into rooms that actors could walk through.[[ime]] That was his second nomination.",
    "Raiders of the Lost Ark is the film that begins with a man running. Harrison Ford has taken a golden idol from a temple, and a gigantic ball of stone comes rolling down the tunnel behind him. Everybody who has seen it remembers it. It rolled because there were people behind it, pushing, and one of them was the art director.[[av,ime]] The film won him his second Oscar. He had one already when he pushed that boulder, and he did not mind putting his shoulder to things.",
    "## A Werewolf in Powys",
    "In the same year he came home to work. John Landis was making An American Werewolf in London, and it opens on the Yorkshire moors. But it is not Yorkshire. It is the road that goes over from Capel-y-ffin to Hay-on-Wye, under Hay Bluff, in the Black Mountains.[[ml,gr]]",
    "The village in the film, East Proctor, is Crickadarn, up above the Wye south-east of Builth Wells. The art department dressed an empty cottage there to look like a public house, and so it became the Slaughtered Lamb. The church and the red telephone box were real. The statue of the Angel of Death was not. It was made for the film. The road signs were in the wrong language for Yorkshire, and they hid them behind a tree, and the tree was not real either.[[ml]]",
    "-> story-erwood.html | Erwood, the village on the Wye close by",
    "Landis was allowed two nights in February to film the end of it in Piccadilly Circus. He had the traffic stopped three times, for two minutes each time. To be ready, they built a copy of Piccadilly Circus somewhere else, and practised.[[gr]] ‘Shooting in Piccadilly at night was a highlight,’ said Dilley, forty years afterwards. ‘And shooting in Wales was a great experience, of course.’[[buzz]]",
    "The thing that stayed with him was the moon. There had to be a full moon for the scene in the hospital. So he made one. It was a box with lights in it, and it was hung from a crane. Twenty-five years later he was on the other side of the world, in Australia, working on a comedy, and he needed a moon again. He made another box.[[buzz]]",
    "## Seven and a Half Million US Gallons",
    "In 1985 he moved to Hollywood. He was a production designer now, and the one who decided. The biggest of all his jobs came from James Cameron, who wanted to make a film at the bottom of the sea.[[thr]]",
    "For that he needed a tank such as nobody had ever had. Near the town of Gaffney, in South Carolina, there was a nuclear power station that had been given up before it was finished, and had never been used. They filled the great round vessel meant for the reactor with water. It held seven and a half million US gallons, and was fifty-five feet deep and more than two hundred feet across. Nobody had ever built so large a set under water.[[sci,thr]]",
    "‘The Abyss was the most challenging for me,’ he said. ‘It was over a year’s worth of work, very long days with a few nights until 3am.’ At the weekends, when others rested, his department went on building, and he went to look at it.[[buzz]] He was nominated for an Oscar for the fifth time.[[ime]]",
    "He worked on for nearly thirty years more. He designed The Exorcist III, Casper, Deep Impact and Men of Honor, and he directed second units.[[thr,ime]] The last thing he did was not for Hollywood. It was Teacup Travels, a series for small children on the BBC, in which children go adventuring in worlds of long ago.[[buzz,av]] By then nearly everything could be done on a green screen by a computer. He found it a handy tool, he said, and he was less enamoured of it than of the old way.[[buzz]]",
    "## The Prize from Wales",
    "In October 2020 BAFTA Cymru gave Leslie Dilley its award for Outstanding Contribution to Film and Television.[[buzz,ime]] He was the first production designer to have it. ‘It is such an honour to be recognised by my Welsh kinship at BAFTA Cymru,’ he said.[[baf]] George Lucas and Ridley Scott sent words of praise, and so did James Cameron, who had seen him at work for a year beside that tank. ‘Certainly,’ said Cameron, ‘no one in production design deserves this award more than Les.’[[av]]",
    "He said that he had been lucky. ‘For us old guys, we had it all,’ he told the Cardiff magazine, ‘because we did learn how to create illusions using practical effects with much smaller budgets.’ He would not have changed a thing.[[buzz]]",
    "He could never stop making things. He designed his own house, at Hailey in Idaho, and built it himself. He had a workshop there. He played ice hockey, and he liked a good cup of tea.[[ime,thr]] He died on 20 May 2025, at San Miguel de Allende in Mexico, with his wife and family about him, after living with Alzheimer’s disease. He was eighty-four.[[ime]]",
    "The Falcon from Pembroke Dock was sold for scrap when the filming was over.[[vw]] But somewhere tonight a child is watching a small blue and silver robot go off by himself across the sand, and is afraid for him. The child does not see any boards. They are there, just under the surface, where Les Dilley of the Rhondda put them.[[droid]]",
])

P_CY = _own([
    "Ni all robot gerdded ar dywod. Prin y gallai’r un bach a ddaethai gyda nhw i Tunisia yn 1976 gerdded ar lawr. Casgen fetel oedd hi â dyn y tu mewn, ac yn y twyni symudai’r ddaear odani bob tro y rhoddai ei phwysau i lawr. Felly ble bynnag yr oedd y robot i fynd, âi dyn o’r Rhondda yno’n gyntaf. Gosodai fyrddau yn yr anialwch, a rhoi tywod drostynt, a symud o gwmpas nes cael y man lle na allai’r camera eu gweld.[[droid]]",
    "Leslie Dilley oedd ei enw, a Les i’r rhan fwyaf o bobl. R2-D2 oedd y robot. Star Wars oedd y ffilm, a daeth ag Oscar iddo. Enillodd un arall am Raiders of the Lost Ark, a chael ei enwebu am dri arall.[[thr]]",
    "|| Pwy | Ivor Leslie Dilley, cyfarwyddwr celf a dylunydd cynhyrchu",
    "|| Ganed | Pont-y-gwaith, yn y Rhondda, 11 Ionawr 1941",
    "|| Bu farw | San Miguel de Allende, Mecsico, 20 Mai 2025, yn 84 oed",
    "|| Crefft | Prentis plastrwr mewn stiwdio ffilm, yn bymtheg oed",
    "|| Oscars | Star Wars (1977) a Raiders of the Lost Ark (1981)",
    "|| Enwebwyd | Alien, The Empire Strikes Back a The Abyss",
    "|| Anrhydedd yng Nghymru | Gwobr BAFTA Cymru am Gyfraniad Eithriadol i Ffilm a Theledu, 2020",
    "## Y Rhondda, 1941",
    "Fe’i ganed yn y Rhondda ar 11 Ionawr 1941, yn ail aeaf y rhyfel, ym Mhont-y-gwaith, yn y tŷ lle bu ei fam yn blentyn.[[thr,baf]] Lle a godwyd yn gyflym iawn oedd hwn. Roedd 951 o bobl yn y Rhondda yn 1851, a 113,735 yn 1901, a’r glo a ddaeth â nhw i gyd.[[cite:g40-hirwaun-llynfawr]] Â’u dwylo y gweithiai pobl yno.",
    "!! ldi-rhondda",
    "Pan ddaeth y rhyfel i ben aeth ei deulu’n ôl i Lundain, ac yn Wembley Park y magwyd ef.[[ime]] Bachgen bach oedd pan adawodd. Ond roedd teulu mawr o hyd yng Nghymru, a bu yno hyd ddiwedd ei oes.[[wrap]] Pan ysgrifennodd cylchgrawn yng Nghaerdydd amdano yn 2020, fel un a aned yng Nghwm Rhondda y cyflwynwyd ef, a dywedodd yntau fod ffilmio yng Nghymru wedi bod yn brofiad gwych.[[buzz]]",
    "-> place-rhondda-heritage-park.html | Parc Treftadaeth y Rhondda",
    "## Prentis y Plastrwr",
    "Aeth i weithio yn bymtheg oed, ac nid drwy ysgol ddrama na chamera y daeth i fyd y ffilmiau. Drwy fwced o blastr y daeth. Cymerodd yr Associated British Picture Corporation ef yn brentis, i ddysgu plastro ac adeiladu. Wrth wneud hynny astudiai bensaernïaeth ac adeiladu yng Ngholeg Technegol Willesden.[[thr]]",
    "Gwasanaethodd y pum mlynedd ar eu hyd.[[baf]] Gwneud mowldiau a chastio ohonynt yw gwaith plastrwr ffilm, a gall mai wal frics a ddaw o’r mowld, neu awyren, neu anghenfil. O luniad y mae’n gweithio, a rhaid i’r hyn a wna ffitio’r lluniad.[[ssp]] Dysgu darllen y lluniadau a wnaeth Les Dilley yn gyntaf, a dysgu eu gwneud wedyn. Dywedasai Pinewood, y stiwdio fawr arall, wrtho pan oedd yn fachgen nad oedd lle iddo yno. Erbyn ei fod yn un ar hugain roedd yn gweithio yno, ac yn feistr plastrwr.[[baf]]",
    "Un o’r ffilmiau y bu’n plastro ar eu cyfer oedd From Russia with Love, ffilm James Bond 1963.[[baf,ime]] Yn 1966 aeth i’r adran gelf yn ddrafftsmon iau.[[baf]] Cododd gam wrth gam, a bu’n gyfarwyddwr celf cynorthwyol ar ffilmiau megis Kelly’s Heroes a Jesus Christ Superstar. Yn 1973 roedd yn gyfarwyddwr celf, ar The Three Musketeers gan Richard Lester.[[thr,ime]] Roedd dwy flynedd ar bymtheg wedi mynd heibio er y bwced cyntaf o blastr.",
    "Mae enwau’r swyddi hyn yn ddryslyd i bobl o’r tu allan. Y dylunydd cynhyrchu sy’n penderfynu sut olwg fydd ar y ffilm gyfan. Y cyfarwyddwr celf sy’n gorfod cael y cyfan wedi’i wneud. Mae’n cymryd syniadau’r dylunydd a’u troi’n lle y gellir ei godi a’i ddefnyddio, yn goruchwylio’r adeiladu, ac yn cadw at yr amser a’r arian.[[ssa]] Cyfarwyddwr celf ar y set oedd Dilley ar Star Wars, ac nid yw hwnnw’n mynd yn ôl i’r swyddfa pan fydd y ffilmio’n dechrau. Mae’n gweithio wrth ochr y criw ffilmio ac yn trwsio beth bynnag sy’n mynd o’i le. Datrys problemau yn y fan a’r lle oedd ei enw ef ar hynny.[[buzz]]",
    "## Drwm Cardbord â Breichiau Cardbord",
    "Yna daeth George Lucas. Cyfarwyddwr ifanc o America oedd ef, a chanddo stori am ddau robot. John Barry oedd y dylunydd cynhyrchu, a’r dynion a weithiai gydag ef oedd Norman Reynolds, Roger Christian a Les Dilley.[[thr]]",
    "Un bach oedd un o’r ddau robot. Roedd artist, Ralph McQuarrie, wedi’i beintio, ac edrychai’n wych yn y llun. Ni wyddai neb sut yr oedd i symud. Heddiw cyfrifiadur a wnâi’r gwaith. Yn 1975 roedd yn rhaid cael rhywbeth go iawn. Drwm cardbord oedd ganddynt i ddechrau, cofiai Dilley, ac ychwanegwyd breichiau cardbord ato, ac yna ceisio’i gerdded. Gwaith crafu pen ydoedd.[[gdn]]",
    "Gwnaeth un fersiwn ar ôl y llall. Yn y diwedd penderfynodd Dilley, Lucas a Barry ar robot y gallai rhywun bach iawn gamu i mewn iddo a cherdded o gwmpas. Rhoddwyd cynnig ar sawl actor, ac nid oedd llawer ohonynt yn ddigon cryf.[[gdn]] Drafftsmon o’r enw Peter Childs a wnaeth y lluniad gwaith, a rhoddodd Dilley’r clod iddo am hynny.[[buzz]] Cwmni peirianyddol o’r enw Peteric a wnaeth y rhan fwyaf o’r droids metel.[[droid]] Felly y gwneir y pethau hyn i gyd. Nid oes neb yn gwneud robot ar ei ben ei hun.",
    "Cawsant eu dyn yn y diwedd. Kenny Baker oedd ef, tair troedfedd ac wyth modfedd o daldra, ac roedd yn gryf, a buasai ar lwyfan ers blynyddoedd. Ond nid oedd am wneud y gwaith. Roedd ganddo ef a’i bartner act ddoniol â cherddoriaeth, a’u gobaith oedd cael bod ar y rhaglen deledu Opportunity Knocks.[[droid]] Bu’n rhaid i Dilley fynd i gartref Kenny, meddai, a’i berswadio i gymryd y rhan.[[buzz]]",
    "Yr un oedd stori Baker yn 1978. Gwrthodasai’r ffilm bedair gwaith, meddai, a Les Dilley, cynorthwyydd John Barry, a’i perswadiodd.[[droid]] Mae pawb a fu erioed yn tosturio wrth R2-D2, neu’n chwerthin am ei ben, yn ddyledus i’r ymweliad hwnnw. Bu’r robot ar y sgrin o 1977 hyd 2019.[[gdn]]",
    "## Y Dyn a Aeth i Tunisia",
    "Yn Tunisia y ffilmiwyd y blaned anial. Roedd gan Dilley law ym mron popeth a safai ar y tywod yno: y fferm lle mae Luke Skywalker yn byw gyda’i ewythr a’i fodryb, y tu allan i’r cantina, y cwt lle mae Obi-Wan Kenobi yn cuddio, a’r landspeeder, a ddechreuodd yn gerbyd llawer mwy. Roedd yn falch iawn o’r sandcrawler, y gaer fawr rydlyd ar draciau lle mae’r casglwyr sgrap yn byw.[[buzz]]",
    "Ac ef oedd yn gyfrifol am R2-D2. Roedd hynny’n waith ynddo’i hun. Roedd y droid â Baker ynddo, ac roedd un arall a weithid â radio, ac ni ellid ymddiried yn yr un o’r ddau. Cwympo a wnâi’r un radio. Felly roedd gan Dilley a Roger Christian drydydd yn barod, na wyddai neb arall amdano, y gellid ei dynnu ar linyn.[[buzz,droid]]",
    "Christian sy’n dweud beth a ddigwyddodd wedyn. Roedd y cynhyrchydd, Gary Kurtz, yn poeni am yr amser. Gofynnodd i Les a oedd ganddo monofilament. Rhuthrodd Les o gwmpas cefn y set, a holi pawb a welai, ac nid oedd yr un ohonynt yn gwybod beth oedd monofilament. Yna dywedodd rhywun mai lein bysgota oedd, efallai. Felly aeth Les yn ôl a dangos yr R2-D2 cudd i’r cynhyrchydd, yn barod i gyd, a’r lein bysgota’n sownd ynddo. Ie, meddai Kurtz, dyna’r oedd yn ei feddwl.[[droid]]",
    "Wedi gorffen yn yr anialwch aethant yn ôl i’r stiwdio yn Lloegr, a bu Dilley ar y set yno hefyd.[[buzz]] Daeth y ffilm allan yn 1977, a gwelwyd hi gan fwy o bobl nag y tybiai neb y byddai’n bosibl. Rhoddwyd Oscar yr un i Barry, Reynolds, Christian a Dilley.[[av]] Roedd yn ddwy ar bymtheg ar hugain.",
    "-> person-richard-burton.html | Richard Burton, o Bont-rhyd-y-fen i Hollywood",
    "## Y Llong Ofod o Ddoc Penfro",
    "Bu’n gyfarwyddwr celf ar yr ail ffilm hefyd, The Empire Strikes Back, a’i enwebu am yr Oscar eto.[[ime]] A dyma Gymru’n dod i’r stori am yr eildro.",
    "Yn y ffilm gyntaf dim ond darn o long ofod Han Solo, y Millennium Falcon, a gafwyd, a llun oedd y gweddill. Yn awr roedd Lucas am gael y llong gyfan. Roedd yn rhaid wrth le mawr iawn i’w chodi. Y rhai a gafodd y gwaith oedd cwmni o beirianwyr yn Sir Benfro, Marcon Fabrications, a wnâi bethau trwm o ddur i’r diwydiant olew yn Aberdaugleddau.[[vw,pcw]]",
    "Fe’i codwyd yn Noc Penfro yn 1979, yn un o’r awyrendai enfawr lle cedwid cychod hedfan Sunderland yn y rhyfel. Bu deg ar hugain neu ddeugain o bobl wrthi am dri mis. Pwysai dair tunnell ar hugain. Roedd y gwaith i fod yn gyfrinach, ac roedd iddo enw cudd, sef Magic Roundabout. Ni thwyllwyd neb yn y dref yn hir. Roedd UFO yn yr hen awyrendy, a gwyddai pawb. Wedi’i gorffen fe’i tynnwyd yn ddarnau, ac aeth i fyny’r M4 i’r stiwdio yn Elstree.[[vw,pcw]]",
    "!! ldi-pembroke",
    "-> town-pembroke-dock.html | Doc Penfro, y dref a adeiladodd longau i’r Llynges",
    "Dyn o Gaerdydd, Richard Marquand, a gyfarwyddodd y drydedd ffilm o’r tair, Return of the Jedi.[[vw]] Felly gŵr o’r Rhondda a welodd R2-D2 yn saff ar draws y tywod, pobl Sir Benfro a adeiladodd y Falcon, a gŵr o Gaerdydd a ddaeth â’r stori i’w therfyn.",
    "## Gwthio’r Garreg Fawr",
    "Y blynyddoedd o gwmpas 1980 oedd rhai prysuraf ei fywyd. Bu’n gyfarwyddwr celf ar Superman ac ar Alien a The Empire Strikes Back, ac yna ar Raiders of the Lost Ark ac An American Werewolf in London, un ar ôl y llall. Buasai unrhyw un ohonynt yn ddigon i wneud enw. Fe’u dangosir o hyd.[[av,thr]]",
    "Ar gyfer Alien, ffilm Ridley Scott yn 1979, roedd yn rhaid iddo godi pethau a edrychai fel pe na bai neb wedi’u codi. Peintiasai’r artist o’r Swistir H. R. Giger fyd a oedd yn hanner esgyrn ac yn hanner peiriannau, ac roedd yn rhaid ei droi’n ystafelloedd y gallai actorion gerdded drwyddynt.[[ime]] Dyna’i ail enwebiad.",
    "Raiders of the Lost Ark yw’r ffilm sy’n dechrau â dyn yn rhedeg. Mae Harrison Ford wedi cymryd delw aur o deml, a daw pelen anferth o garreg i lawr y twnnel ar ei ôl. Mae pawb a’i gwelodd yn ei chofio. Rholiai am fod pobl y tu ôl iddi, yn gwthio, a’r cyfarwyddwr celf yn un ohonynt.[[av,ime]] Enillodd y ffilm ei ail Oscar iddo. Roedd un ganddo’n barod pan wthiodd y garreg honno, ac nid oedd ots ganddo dorchi ei lewys.",
    "## Blaidd-ddyn ym Mhowys",
    "Yr un flwyddyn daeth adref i weithio. Roedd John Landis yn gwneud An American Werewolf in London, sy’n agor ar weunydd Swydd Efrog. Ond nid Swydd Efrog ydyw. Y ffordd sy’n mynd drosodd o Gapel-y-ffin i’r Gelli Gandryll ydyw, dan Benybegwn, yn y Mynydd Du.[[ml,gr]]",
    "East Proctor yw’r pentref yn y ffilm, a Chrucadarn ydyw, uwchlaw Gwy i’r de-ddwyrain o Lanfair-ym-Muallt. Gwisgodd yr adran gelf fwthyn gwag yno i edrych fel tafarn, ac felly y daeth yn Slaughtered Lamb. Roedd yr eglwys a’r blwch ffôn coch yn rhai go iawn. Nid felly’r cerflun o Angel Angau. I’r ffilm y gwnaed hwnnw. Roedd yr arwyddion ffordd yn yr iaith anghywir i Swydd Efrog, a chuddiwyd hwy y tu ôl i goeden, ac nid oedd y goeden yn un go iawn chwaith.[[ml]]",
    "-> story-erwood.html | Erwyd, y pentref gerllaw ar lan afon Gwy",
    "Cafodd Landis ddwy noson ym mis Chwefror i ffilmio’r diwedd yn Piccadilly Circus. Câi atal y traffig deirgwaith, am ddau funud bob tro. I fod yn barod, codwyd copi o Piccadilly Circus yn rhywle arall, ac ymarfer.[[gr]] Uchafbwynt oedd ffilmio yn Piccadilly liw nos, meddai Dilley ddeugain mlynedd wedyn, a phrofiad gwych, wrth gwrs, oedd ffilmio yng Nghymru.[[buzz]]",
    "Y lleuad a arhosodd yn ei gof. Roedd yn rhaid cael lleuad lawn ar gyfer yr olygfa yn yr ysbyty. Felly gwnaeth un. Blwch â goleuadau ynddo ydoedd, a chrogwyd ef oddi ar graen. Bum mlynedd ar hugain yn ddiweddarach roedd yr ochr arall i’r byd, yn Awstralia, yn gweithio ar gomedi, ac roedd arno angen lleuad eto. Gwnaeth flwch arall.[[buzz]]",
    "## Saith Miliwn a Hanner o Alwyni UDA",
    "Yn 1985 symudodd i Hollywood. Dylunydd cynhyrchu ydoedd bellach, a’r un a benderfynai. Gan James Cameron y daeth y gwaith mwyaf oll, ac yntau am wneud ffilm ar waelod y môr.[[thr]]",
    "I hynny roedd arno angen tanc na fu gan neb ei debyg. Ger tref Gaffney, yn Ne Carolina, roedd atomfa y rhoddwyd y gorau iddi cyn ei gorffen, ac na ddefnyddiwyd erioed. Llanwyd y llestr mawr crwn a fwriadwyd i’r adweithydd â dŵr. Daliai saith miliwn a hanner o alwyni UDA, ac roedd yn bymtheg troedfedd a deugain o ddyfnder a mwy na dau gan troedfedd ar draws. Nid oedd neb erioed wedi codi set mor fawr dan ddŵr.[[sci,thr]]",
    "The Abyss oedd y ffilm a ofynnodd fwyaf ganddo, meddai. Roedd yn fwy na gwerth blwyddyn o waith, yn ddyddiau hir iawn ac ambell noson hyd dri o’r gloch y bore. Ar y penwythnosau, pan orffwysai eraill, daliai ei adran ati i adeiladu, ac âi yntau i weld.[[buzz]] Enwebwyd ef am Oscar am y pumed tro.[[ime]]",
    "Daliodd ati am bron ddeng mlynedd ar hugain eto. Ef a ddyluniodd The Exorcist III, Casper, Deep Impact a Men of Honor, a bu’n cyfarwyddo ail unedau.[[thr,ime]] Nid i Hollywood y gwnaeth ei waith olaf. Teacup Travels oedd hwnnw, cyfres i blant bach ar y BBC, lle mae plant yn mynd ar antur i fydoedd yr oes a fu.[[buzz,av]] Erbyn hynny gallai cyfrifiadur wneud bron popeth ar sgrin werdd. Offeryn hwylus, meddai yntau, ond nid oedd wedi gwirioni arno fel ar yr hen ddull.[[buzz]]",
    "## Y Wobr o Gymru",
    "Ym mis Hydref 2020 rhoddodd BAFTA Cymru ei gwobr am Gyfraniad Eithriadol i Ffilm a Theledu i Leslie Dilley.[[buzz,ime]] Ef oedd y dylunydd cynhyrchu cyntaf i’w chael. Anrhydedd fawr, meddai, oedd cael ei gydnabod gan ei bobl ei hun yng Nghymru.[[baf]] Anfonodd George Lucas a Ridley Scott eiriau o glod, ac felly hefyd James Cameron, a’i gwelsai wrth ei waith am flwyddyn wrth ymyl y tanc hwnnw. Yn sicr, meddai Cameron, nid oedd neb ym myd dylunio cynhyrchu yn haeddu’r wobr hon yn fwy na Les.[[av]]",
    "Dywedodd iddo fod yn lwcus. Roedd y cyfan gan yr hen griw, meddai wrth y cylchgrawn o Gaerdydd, am iddynt ddysgu sut i greu rhith ag effeithiau ymarferol ac â llawer llai o arian. Ni fuasai wedi newid dim.[[buzz]]",
    "Ni allai beidio â gwneud pethau. Dyluniodd ei dŷ ei hun, yn Hailey yn Idaho, a’i godi â’i ddwylo ei hun. Roedd ganddo weithdy yno. Chwaraeai hoci iâ, ac roedd yn hoff o gwpanaid da o de.[[ime,thr]] Bu farw ar 20 Mai 2025, yn San Miguel de Allende ym Mecsico, a’i wraig a’i deulu o’i gwmpas, wedi byw gyda chlefyd Alzheimer. Roedd yn bedair a phedwar ugain.[[ime]]",
    "Gwerthwyd y Falcon o Ddoc Penfro yn sgrap pan ddaeth y ffilmio i ben.[[vw]] Ond yn rhywle heno mae plentyn yn gwylio robot bach glas ac arian yn mynd ar ei ben ei hun ar draws y tywod, ac yn ofni drosto. Nid yw’r plentyn yn gweld yr un bwrdd. Maent yno, fymryn dan yr wyneb, lle rhoddodd Les Dilley o’r Rhondda hwy.[[droid]]",
])

STORY = dict(id="leslie-dilley-star-wars-oscars", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-pembroke-dock.html", "Pembroke Dock", "Doc Penfro"), ("story-gary-jones-stargate-actor.html", "Gary Jones of Stargate", "Gary Jones, Stargate"),
         ("person-anthony-hopkins.html", "Anthony Hopkins", "Anthony Hopkins")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Leslie Dilley was born in the Rhondda in 1941 and began as a plasterer’s apprentice at fifteen. He took R2-D2 across the desert, pushed the boulder in Raiders of the Lost Ark, and won two Oscars.",
  sumCy="Yn y Rhondda y ganed Leslie Dilley yn 1941, a dechreuodd yn brentis plastrwr yn bymtheg oed. Aeth ag R2-D2 ar draws yr anialwch, gwthiodd y garreg fawr yn Raiders of the Lost Ark, ac enillodd ddau Oscar.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"leslie-dilley-star-wars-oscars": dict(cy_slug="leslie-dilley-star-wars-oscars", picture="c:View of the Rhondda from Penrhys, Rhondda Cynon Taf, Wales.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Etan Vlessing", "Les Dilley, ‘Star Wars,’ ‘Raiders of the Lost Ark’ Art Director, Dies at 84", "The Hollywood Reporter, 24 May 2025",
       "His birth in the Rhondda, and his career.", "Ei eni yn y Rhondda, a’i yrfa.", _THR),
      (_O, "Carl Marsh", "Leslie Dilley: Interview", "Buzz, Cardiff, 23 October 2020",
       "His work, in his own words.", "Ei waith, yn ei eiriau ei hun.", _BUZZ),
      (_O, "Idaho Mountain Express", "Ivor Leslie Dilley", "obituary, 2025",
       "Wembley Park, the films and the house at Hailey.", "Wembley Park, y ffilmiau a’r tŷ yn Hailey.", _IME),
      (_O, "Stephanie Kaloi", "Les Dilley, Oscar-Winning ‘Star Wars’ Art Director, Dies at 84", "TheWrap, 24 May 2025",
       "Star Wars, and his family in Wales.", "Star Wars, a’i deulu yng Nghymru.", _WRAP),
      (_O, "The A.V. Club", "Les Dilley has died", "May 2025",
       "The boulder, and James Cameron’s praise.", "Y garreg fawr, a chlod James Cameron.", _AV),
      (_O, "Anthony Hayward", "Leslie Dilley obituary", "The Guardian, 2025 (opening paragraphs, inkl)",
       "How R2-D2 began.", "Dechrau R2-D2.", _GDN),
      (_O, "3DSF", "The Astro-droids of 1977", "with the words of Kenny Baker and Roger Christian",
       "R2-D2 in Tunisia.", "R2-D2 yn Tunisia.", _DROID),
      (_O, "Visit Wales", "The story of Wales and the Millennium Falcon", "Visit Wales",
       "Pembroke Dock, 1979.", "Doc Penfro, 1979.", _VW),
      (_O, "Rhys Jones", "The North Atlantic and a Galaxy Far Far Away", "People’s Collection Wales, 2020",
       "The hangars and the flying boats.", "Yr awyrendai a’r cychod hedfan.", _PCW),
      (_O, "The Worldwide Guide to Movie Locations", "An American Werewolf in London", "Movie Locations",
       "Crickadarn and Hay Bluff.", "Crucadarn a Phenybegwn.", _ML),
      (_O, "James White", "The Story Behind An American Werewolf in London", "GamesRadar",
       "Two nights in Piccadilly Circus.", "Dwy noson yn Piccadilly Circus.", _GR),
      (_O, "South Carolina Information Highway", "The Abyss", "SCIWAY",
       "The power station at Gaffney.", "Yr atomfa yn Gaffney.", _SCI),
      (_O, "BAFTA Cymru", "Art Director/Production Designer to be honoured at British Academy Cymru Awards", "printed by BritFlix, 14 October 2020",
       "Pontygwaith, and his years as a plasterer.", "Pont-y-gwaith, a’i flynyddoedd yn blastrwr.", _BAF),
      (_O, "ScreenSkills", "Plasterer: skills checklist", "construction department",
       "The film plasterer’s work.", "Gwaith y plastrwr ffilm.", _SSP),
      (_O, "ScreenSkills", "Art director: skills checklist", "art department",
       "The art director’s work.", "Gwaith y cyfarwyddwr celf.", _SSA),
    ])}
