"""Jonathan ‘Buck’ Rogers GC of Froncysyllte, coxswain of HMAS Voyager: a long read (story-jonathan-rogers-gc.html, /en/long-reads/jonathan-rogers-gc,
/cy/erthyglau/jonathan-rogers-croes-sior). For 10 February 2027.

Read for this page (no Wikipedia): Australian War Memorial (the person’s record, the George Cross and the Distinguished Service Medal, Fifty Australians,
and the Director’s speech to the survivors, 28 February 2022); Navy Victoria Network, which prints the Australian Dictionary of Biography’s account of him;
Australian National Maritime Museum; Naval Historical Society of Australia (the acceptance of Voyager, 1957; the rescue boats; the Albert Medal; the essay of
MIDN Burns); Places of Pride; Virtual War Memorial Australia; Robert Menzies Institute; the Guardian’s interview with Alan Hellier, 2018 (headline and opening
only, as carried by inkl); South Coast Register, 2014; Monument Australia; Ty Pawb, Wrexham; Llangollen Rural Community Council; Bangor University; UNESCO; uboat.net.
Not opened: the Dictionary’s own page (it would not answer), the Royal Commission’s report of 1964 (used only through the pages above).
The sources differ on: birthplace, Llangollen (the War Memorial) or Froncysyllte near Llangollen (the Dictionary: the page says Froncysyllte); January or July
1963 for his joining Voyager (the page says 1963); one hatch or several (the page follows the survivors’ account in the Dictionary).
Left out: the bodies and injuries, and the private life of Captain Stevens argued over in 1967.
"""
from lrkit import SA4, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-jr-")
_NV = "https://navyvic.net/heroes/rogers.html"
_GC = "https://www.awm.gov.au/collection/C288436"
_DS = "https://www.awm.gov.au/collection/C288437"
_50 = "https://www.awm.gov.au/visit/exhibitions/fiftyaustralians/40"
_PE = "https://www.awm.gov.au/collection/P10676742"
_SP = "https://www.awm.gov.au/commemoration/speeches/hmas-voyager"
_MM = "https://www.sea.museum/australias-role-in-the-indo-pacific-region/tragedy-and-courage-hmas-voyager"
_AC = "https://navyhistory.au/the-acceptance-of-the-second-hmas-voyager-into-her-majestys-service/"
_AN = "https://navyhistory.au/the-melbournevoyager-collision-untold-story/"
_AM = "https://navyhistory.au/the-albert-medal/"
_ES = "https://navyhistory.au/the-hmas-melbourne-voyager-collision-a-tragedy-that-damaged-and-reformed/"
_PP = "https://placesofpride.awm.gov.au/stories/201311/263904"
_VW = "https://vwma.org.au/collections/home-page-stories/the-hmas-melbourne-hmas-voyager-collision--australias-worst-peace-time-naval-disaster"
_RM = "https://robertmenziesinstitute.org.au/on-this-day/voyager-disaster"
_HE = "https://www.inkl.com/news/the-coxswain-said-sorry-lads-we-re-done-for-and-sang-abide-with-me"
_LO = "https://www.southcoastregister.com.au/story/2046739/lofty-recalls-a-dreadful-evening-in-february/"
_TP = "https://www.typawb.wales/terracottapolis-local-history/"
_LR = "https://www.llangollen-ruralcc.co.uk/"
_BA = "https://footsteps.bangor.ac.uk/en/location/pontcysyllte"
_MO = "https://www.monumentaustralia.org/themes/people/tragedy/display/121566-chief-petty-officer-jonathan-rogers"
_UB = "https://uboat.net/allies/warships/ship/17235.html"

FIGS = {
    "jr-aqueduct": fig("Pontcysyllte Aqueduct from the south end.jpg", "DeFacto", SA4,
        "Pontcysyllte Aqueduct from its south end, the Froncysyllte side", "Traphont Pontcysyllte o’i phen deheuol, ochr Froncysyllte", 1280, 856),
    "jr-voyager": fig("HMAS Melbourne (R21), HMAS Voyager (D04) and HMAS Vendetta (D08) underway, circa in 1959 (AWM 301014).jpg", "Australian armed forces", PD,
        "HMAS Melbourne at sea with the destroyers Voyager and Vendetta, about 1959", "HMAS Melbourne ar y môr gyda’r llongau distryw Voyager a Vendetta, tua 1959", 1280, 933),
    "jr-memorial": fig("Court of Remembrance at the Voyager Memorial Park in November 2020.jpg", "Nick-D", SA4,
        "The Court of Remembrance in Voyager Memorial Park at Huskisson, New South Wales", "Y Court of Remembrance ym Mharc Coffa Voyager yn Huskisson, De Cymru Newydd", 1280, 960),
}

CITES = dict([
    _src("nv", "Navy Victoria Network, from the Australian Dictionary of Biography", "Navy Victoria Network, o’r Australian Dictionary of Biography", "Chief Petty Officer Coxswain Jonathan Rogers GC DSM", "Navy Victoria Network, printing the account in the Australian Dictionary of Biography", "Navy Victoria Network, yn argraffu’r hanes yn yr Australian Dictionary of Biography",
         "Froncysyllte, Acrefair Central School, the brickyard, his ships, Penycae and Ettalong, and what the survivors said of the last ten minutes.",
         "Froncysyllte, Ysgol Ganolog Acrefair, yr iard frics, ei longau, Pen-y-cae ac Ettalong, a’r hyn a ddywedodd y rhai a oroesodd am y deng munud olaf.", _NV),
    _src("gc", "Australian War Memorial, his George Cross", "Cofeb Ryfel Awstralia, ei Groes Siôr", "George Cross: Chief Petty Officer J. Rogers, HMAS Voyager", "Australian War Memorial, Canberra", "Cofeb Ryfel Awstralia, Canberra",
         "The cross itself, in the Hall of Valour, with the words of the citation.", "Y groes ei hun, yn y Hall of Valour, a geiriau’r dyfarniad.", _GC),
    _src("ds", "Australian War Memorial, his Distinguished Service Medal", "Cofeb Ryfel Awstralia, ei Distinguished Service Medal", "Distinguished Service Medal: Petty Officer J. Rogers, Motor Torpedo Boat 698", "Australian War Memorial, Canberra", "Cofeb Ryfel Awstralia, Canberra",
         "The medal of 1944 and its citation.", "Medal 1944 a’i dyfarniad.", _DS),
    _src("fifty", "Australian War Memorial, Fifty Australians", "Cofeb Ryfel Awstralia, Fifty Australians", "Fifty Australians: Buck Rogers", "Australian War Memorial, Canberra", "Cofeb Ryfel Awstralia, Canberra",
         "One of the fifty Australians chosen by the Memorial; Rogers Park; what a survivor said.", "Un o’r hanner cant o Awstraliaid a ddewisodd y Gofeb; Rogers Park; geiriau un a oroesodd.", _50),
    _src("per", "Australian War Memorial, his record", "Cofeb Ryfel Awstralia, ei gofnod", "Chief Petty Officer Jonathan Rogers", "Australian War Memorial, Canberra", "Cofeb Ryfel Awstralia, Canberra",
         "His dates and all his medals; the George Cross awarded on 19 March 1965.", "Ei ddyddiadau a’i holl fedalau; dyfarnu’r Groes Siôr ar 19 Mawrth 1965.", _PE),
    _src("sp", "Australian War Memorial, speech to the survivors, 2022", "Cofeb Ryfel Awstralia, araith i’r rhai a oroesodd, 2022", "HMAS Voyager (II) Dinner", "Matthew Anderson, Director of the Australian War Memorial, February 2022", "Matthew Anderson, Cyfarwyddwr Cofeb Ryfel Awstralia, Chwefror 2022",
         "The young men of Voyager, the acts of courage, the new rules at sea, and Rogers’s daughter among the guests.", "Gwŷr ifanc y Voyager, y gwrhydri, y rheolau newydd ar y môr, a merch Rogers ymhlith y gwesteion.", _SP),
    _src("mm", "Australian National Maritime Museum", "Amgueddfa Forwrol Genedlaethol Awstralia", "Tragedy and courage: HMAS Voyager (II)", "Lindsey Shaw, Australian National Maritime Museum, Sydney", "Lindsey Shaw, Amgueddfa Forwrol Genedlaethol Awstralia, Sydney",
         "The exercise, the turn, the collision, the forward cafeteria and the years after.", "Yr ymarfer, y tro, y gwrthdrawiad, y caffeteria blaen a’r blynyddoedd wedyn.", _MM),
    _src("acc", "Naval Historical Society of Australia, Voyager in 1957", "Cymdeithas Hanes y Llynges, Awstralia, Voyager yn 1957", "The acceptance of the second HMAS Voyager into Her Majesty’s Service", "Naval Historical Review, March 1986, from the booklet of 1957", "Naval Historical Review, Mawrth 1986, o lyfryn 1957",
         "The size, the guns and the crew of the new ship.", "Maint, gynnau a chriw’r llong newydd.", _AC),
    _src("nymph", "Naval Historical Society of Australia, the rescue boats", "Cymdeithas Hanes y Llynges, Awstralia, y cychod achub", "The Melbourne/Voyager collision: untold story", "Naval Historical Review, by the commander of the rescue boat Air Nymph", "Naval Historical Review, gan bennaeth y cwch achub Air Nymph",
         "Seventy men brought ashore by two boats, and the man who left the cafeteria ten minutes before.", "Saith deg o ddynion a ddygwyd i’r lan gan ddau gwch, a’r dyn a adawodd y caffeteria ddeng munud ynghynt.", _AN),
    _src("albert", "Naval Historical Society of Australia, the Albert Medal", "Cymdeithas Hanes y Llynges, Awstralia, Medal Albert", "The Albert Medal", "John Ellis, Naval Historical Review", "John Ellis, Naval Historical Review",
         "William Condon, Kerry Marien, and the others of Voyager who were honoured.", "William Condon, Kerry Marien, a’r lleill o’r Voyager a anrhydeddwyd.", _AM),
    _src("essay", "Naval Historical Society of Australia, prize essay", "Cymdeithas Hanes y Llynges, Awstralia, traethawd arobryn", "The HMAS Melbourne–Voyager collision: a tragedy that damaged and reformed", "Midshipman Mollie Burns, RAN", "Y Canolwr Mollie Burns, RAN",
         "What the navy changed afterwards: hatches, lifejackets, swimming and the training of officers.", "Yr hyn a newidiodd y llynges wedyn: hatsys, siacedi achub, nofio a hyfforddi swyddogion.", _ES),
    _src("pride", "Places of Pride, Voyager Memorial Park", "Places of Pride, Parc Coffa Voyager", "Quo Fata Vocant: We Go Where Destiny Calls", "Places of Pride, Australian War Memorial", "Places of Pride, Cofeb Ryfel Awstralia",
         "The memorial with eighty-two names, and the twelve men honoured.", "Y gofeb a’i phedwar ugain a dau o enwau, a’r deuddeg a anrhydeddwyd.", _PP),
    _src("vwma", "Virtual War Memorial Australia", "Virtual War Memorial Australia", "The HMAS Melbourne–HMAS Voyager collision", "Virtual War Memorial Australia", "Virtual War Memorial Australia",
         "The collision, the memorial services and the two Royal Commissions.", "Y gwrthdrawiad, y gwasanaethau coffa a’r ddau Gomisiwn Brenhinol.", _VW),
    _src("rmi", "Robert Menzies Institute", "Robert Menzies Institute", "On this day: Voyager disaster", "Robert Menzies Institute, Melbourne", "Robert Menzies Institute, Melbourne",
         "The words of the Prime Minister on the next day.", "Geiriau’r Prif Weinidog drannoeth.", _RM),
    _src("hell", "The Guardian, 2018, carried by inkl", "The Guardian, 2018, a gariwyd gan inkl", "Voyager disaster: ‘The coxswain said “Sorry lads, we’re done for” and sang Abide With Me’", "The Guardian Australia, February 2018 (opening, carried by inkl)", "The Guardian Australia, Chwefror 2018 (y rhan agoriadol, a gariwyd gan inkl)",
         "Alan Hellier, radio operator, who was sitting in the cafeteria, and his watch.", "Alan Hellier, gweithredwr radio, a eisteddai yn y caffeteria, a’i oriawr.", _HE),
    _src("lofty", "South Coast Register, 27 January 2014", "South Coast Register, 27 Ionawr 2014", "Lofty recalls a dreadful evening in February", "South Coast Register, Nowra, New South Wales", "South Coast Register, Nowra, De Cymru Newydd",
         "John Duncan, twenty years old, and the hatch that would not open.", "John Duncan, ugain oed, a’r hats na fynnai agor.", _LO),
    _src("typ", "Tŷ Pawb, Wrexham, on the brickworks", "Tŷ Pawb, Wrecsam, ar y gweithfeydd brics", "Terracottapolis: local history", "Tŷ Pawb, Wrexham", "Tŷ Pawb, Wrecsam",
         "The red clay, the brickworks at Acrefair and Ruabon, and where the bricks went.", "Y clai coch, y gweithfeydd brics yn Acrefair a Rhiwabon, ac i ble’r âi’r brics.", _TP),
    _src("llr", "Llangollen Rural Community Council", "Cyngor Cymuned Llangollen Wledig", "Froncysyllte, Garth and Trevor", "Llangollen Rural Community Council", "Cyngor Cymuned Llangollen Wledig",
         "The village of Froncysyllte, its road, its canal and its choir.", "Pentref Froncysyllte, ei ffordd, ei gamlas a’i gôr.", _LR),
    _src("ban", "Bangor University, Pontcysyllte", "Prifysgol Bangor, Pontcysyllte", "Pontcysyllte Aqueduct", "Bangor University, Journey to the Past", "Prifysgol Bangor, Taith i’r Gorffennol",
         "The building of the aqueduct, 1796 to 1805, and its size.", "Codi’r draphont, 1796 i 1805, a’i maint.", _BA),
    _src("mon", "Monument Australia, Rogers Park", "Monument Australia, Rogers Park", "Chief Petty Officer Jonathan Rogers", "Monument Australia", "Monument Australia",
         "The park that carries his name, and the wife, son and three daughters he left.", "Y parc sy’n dwyn ei enw, a’r wraig, y mab a’r tair merch a adawodd.", _MO),
    _src("ub", "uboat.net, MTB 698", "uboat.net, MTB 698", "HMS MTB 698, Fairmile D class", "uboat.net, Allied Warships of WWII", "uboat.net, Allied Warships of WWII",
         "The boat, her builder and her commander.", "Y cwch, ei adeiladwr a’i bennaeth.", _UB),
])

TITLE = "Jonathan Rogers GC: The Welsh Sailor Who Stayed With the Boys"
TITLE_CY = "Jonathan Rogers GC: Y Cymro a Arhosodd gyda’r Bechgyn"

P_EN = _own([
    "They were playing tombola. It was a Monday evening, 10 February 1964, out in the Pacific off the coast of New South Wales, and about sixty sailors of HMAS Voyager had come into the forward cafeteria for a game. The man in charge of the game was the coxswain, a big, broad, blue-eyed man of forty-three, and everybody on board called him Buck.[[nv]]",
    "His name was Jonathan Rogers. He came from Froncysyllte, a village on the side of a hill above the River Dee, a few miles from Llangollen.[[nv,llr]]",
    "At four minutes to nine there was a crash, and the lights went out. The ship had been cut in two.[[nv,lofty]] He had ten minutes to live, and he gave all of them to other people.[[nv,fifty]]",
    "|| Who | Chief Petty Officer Jonathan ‘Buck’ Rogers, GC, DSM",
    "|| Born | Froncysyllte, near Llangollen, 16 September 1920",
    "|| Work | Brickyard, colliery, and two navies",
    "|| First medal | Distinguished Service Medal, 1944, as coxswain of Motor Torpedo Boat 698",
    "|| Last ship | HMAS Voyager, a destroyer of the Royal Australian Navy",
    "|| Died | 10 February 1964, off Jervis Bay, New South Wales",
    "|| Honour | The George Cross, 19 March 1965",
    "## Under the Aqueduct",
    "The road from London to Holyhead goes through Froncysyllte, and at the end of the village the canal goes out on Thomas Telford’s aqueduct and crosses the valley in the air. Pontcysyllte was finished in 1805. It carries boats across a hundred and twenty-six feet above the river, in a trough of iron, and there is no taller one in the world that a boat can use.[[ban,llr]]",
    "!! jr-aqueduct",
    "-> place-pontcysyllte.html | Pontcysyllte, the stream in the sky",
    "Jonathan Rogers was born there on 16 September 1920. He had his father’s name. His father was a labourer, his mother was Sarah Ellen, and he was the fifth of their seven children. He went over the river to school at Acrefair, and he left it when he was fourteen.[[nv]]",
    "This was brick country. The clay under it burns to a deep red, and it does not crack or warp in the fire, and there had been more than a hundred brickworks in the two counties of Denbigh and Flint. Houses and schools, universities and hospitals all over Britain were built out of that clay, and there were tiles from Acrefair on board the Titanic.[[typ]] The boy got work at the Ruabon brickyard. In his spare time he boxed, and he played football.[[nv]]",
    "On 22 November 1938, at eighteen, he joined the Royal Navy. He was five feet eight inches tall and heavily built, with brown hair, blue eyes and a fresh complexion.[[nv]] In less than a year there was a war.",
    "## The Little Boats",
    "He served in thirteen ships altogether, in British waters and the North Sea, in the Atlantic and the Mediterranean.[[fifty,gc]] But most of his war was spent in vessels that were hardly big enough to be called ships. He was in a motor anti-submarine boat first, and after that in a motor launch, and then, from 1943, in Motor Torpedo Boat 698.[[nv]] She had been built at a yacht yard at Wallasea Bay in Essex, and she had her first commander that July.[[ub]]",
    "He was made a petty officer in 1943, and he was her coxswain.[[nv,ds]] The coxswain is the senior sailor on board, the man who stands between the officers and the crew, and good order is his business.[[nv]]",
    "In the spring of 1944 the boat was working in the Strait of Dover, with the enemy on the other side of it and the landing in France only weeks away. She was in action on the night of 23 March, and again on the night of 23 May, off Dunkirk, under fire.[[fifty,ds,nv]]",
    "For those two nights Petty Officer Rogers had the Distinguished Service Medal. It was given, so the papers say, for ‘coolness and leadership’.[[fifty,nv]] The medal’s own citation speaks of ‘outstanding courage, skill and determination in light coastal craft’.[[ds]] He was twenty-three. But it is the coolness and the leadership to remember, because the same man would need them again, twenty years later, in the dark.",
    "## Penycae",
    "He had married in the middle of it all. Her name was Lorraine Williams, and the wedding was at the parish church of Penycae, up under Ruabon mountain, on 4 April 1942. They made their home in the village.[[nv]] The navy let him go in January 1946, and he came back to it.[[nv]]",
    "-> town-ruabon.html | Ruabon and the country round it",
    "He worked on the surface at one of the collieries. He worked on the prefabs, the little houses that came from the factory in sections, ready to be put up.[[nv]] There were four children in the end, a boy and three girls.[[nv,mon]]",
    "But he had been a sailor for seven years, and he was still under thirty. In 1950 he applied to join the navy of Australia, on the other side of the world, and on 6 July they took him.[[nv]] So the family from Penycae became an Australian family. They went a long way from the Dee.",
    "## Coxswain",
    "He began again in an aircraft carrier, the Sydney. Then it was a frigate, and after that a destroyer, the Tobruk, which took him to the waters off Korea.[[nv]] He had fought in one war for the old country, and now he had a medal for service in another from the new one.[[per]]",
    "In 1956 he was made a chief petty officer.[[nv]] He had four more ships after that, and two turns ashore, one of them at Cerberus, the navy’s big training station in Victoria. The family settled at last at Ettalong Beach, a small place by the sea north of Sydney.[[nv]]",
    "Then, in 1963, he was sent to the Voyager as her coxswain. He was the senior sailor aboard, and had charge of what the navy calls the good order and discipline of the ship’s company.[[nv]]",
    "She was a fine ship. She was three hundred and ninety feet long, with six big guns, and there were over three hundred men in her. When she was finished, in 1957, she was the fastest ship ever built in an Australian yard, and the first in the country to have a hull that was welded all through.[[acc]] Early in 1964 she had just come out of dock, and there were a great many new faces on board. For some of them it was their first time at sea.[[sp,gc]]",
    "!! jr-voyager",
    "## Four Minutes to Nine",
    "She went out that Monday with the aircraft carrier Melbourne, to exercise off Jervis Bay. After dark the carrier was to practise with her aeroplanes. The Voyager had the job that destroyers always had on those nights. She was to keep close behind, on the left-hand side, and if an aeroplane came down in the sea she was to pick up the crew.[[mm]]",
    "It was a calm night, and only the navigation lights were showing.[[essay,sp]] At about twenty to nine the two ships began a fresh manoeuvre, and the Voyager had to go round to her place astern. She turned to the right, as if to come round in a loop. Then she turned to the left, across the front of the carrier.[[mm]]",
    "The Melbourne put her engines full astern. The Voyager went full ahead, with her wheel hard over. It was too late for either of them. The bow of the big ship went into the destroyer just behind the bridge and went right through her.[[mm]] The captain and the officers on the bridge were killed at once, and because of that nobody has ever been able to say for certain why she turned.[[mm,sp]] It was 8.56 in the evening.[[nv,vwma]]",
    "The after part of the Voyager floated for three hours more. Most of the men in it got off.[[pride,vwma]] But the forward part went over on its side straight away, and that was where the cafeteria was.[[nv,mm]]",
    "## Ten Minutes",
    "Alan Hellier was a radio operator. He had just come off watch, and was sitting at one of the tables. He heard a loud bang, and was flung against the steel foot of a gun, and his head was badly cut.[[hell]] He was one of the men who lived to tell what happened next.",
    "It was pitch dark, and the ship was lying over on her side. There were more than fifty of them in there. A good many were hardly more than boys, ordinary seamen in the first ship they had ever been sent to.[[gc,fifty]] They were terrified, as anybody would have been. The coxswain was in there with them.[[nv]]",
    "He took charge. He quieted them down. He did what he could to stop the water. There were escape hatches in that part of the ship, small ones, but some of them had jammed, and he got hold of a spanner and a length of pipe and went at one to try to shift it. He sent men through into the next compartments, where there were hatches that would open, and he saw that they went.[[nv,mm]]",
    "After five minutes that half of the ship turned right over, and the sea began to pour in.[[nv]]",
    "He was a big man, and the hatches were very small. All through those minutes he knew that he was not likely to get through one himself.[[nv,fifty,gc]] He went on getting the others away. ‘He was more intent on getting the younger chaps out first,’ said one of those who got away.[[fifty]]",
    "Then there was no more time, and there were still men in there with him. ‘Sorry, lads,’ said the coxswain, ‘we’re done for.’[[hell]] He led them in a prayer, and he led them in a hymn, there in the dark.[[nv,gc,fifty]] Alan Hellier, who was probably the last man to get out alive, said what the hymn was. It was Abide with Me. Hellier kept the watch that he had been wearing. It had stopped in the minute when the sea closed over him.[[hell]]",
    "The forward half of the Voyager went down about ten minutes after she was struck.[[fifty,nv]]",
    "## The Others",
    "There were other brave men in the ship that night. An electrical mechanic called William Condon stayed at his post with an emergency lantern, holding it so that the rest could see the way to the hatch, and he was there when she sank.[[albert,sp]] Kerry Marien was nineteen, and an officer in training. He was safe on a life raft when he saw men in the water, and he went back in for them, and was not seen again.[[sp,albert]]",
    "John Duncan was twenty. He found a hatch by the light of a lantern, and it would not turn, and the air was getting thin. Somebody came up with a long steel bar, and that did it. Twelve of them climbed out and jumped. He had swum sixty feet through the oil when he looked round and saw the bow go under.[[lofty]]",
    "Two fast rescue boats had come out from the naval college in Jervis Bay. They went about among the wreckage with their searchlights, and brought seventy men ashore between them. One of those seventy, Rick Reynolds, had been in the cafeteria that same evening, playing bridge. When the tombola was called he had gone off to his bunk at the other end of the ship, and it saved him.[[nymph]]",
    "Three hundred and fourteen had been on board. Eighty-two were dead, and Jonathan Rogers was one of them.[[vwma,nv]]",
    "## The Cross",
    "Nothing so bad had ever happened to the Australian navy in time of peace. ‘It is a shocking disaster,’ said the Prime Minister, Sir Robert Menzies, and he promised that a judge should look into it in public.[[rmi]] Services were held all over the country.[[vwma]] In the end there were two Royal Commissions, one after the other, a thing that had never been done before about a single accident. The second one cleared the captain of the Melbourne.[[rmi,vwma]] The navy changed its rules, so that no escort might come close to the carrier without orders, and it went over its hatches and lifejackets, and taught its men to swim better.[[sp,essay]]",
    "And the sailors who had come up out of that cafeteria told what the coxswain had done.[[nv]]",
    "The George Cross is given for the greatest courage when there is no enemy present. King George VI began it in the Blitz, and it stands beside the Victoria Cross.[[sp]] On 19 March 1965 it was awarded to Chief Petty Officer Rogers.[[per]] It was for saving life at sea, and for keeping up the hearts of young sailors, and for getting as many of them out as he could. It was ‘for supporting the spirits of those who could not escape and encouraging them to meet death alongside himself with dignity and honour’.[[gc]]",
    "The Queen gave the cross to his widow that July.[[nv]] It was Lorraine, whom he had married at Penycae in the middle of the other war. ‘It was typical of him,’ she said. ‘He never thought of himself.’[[nv]]",
    "## Where He Is Remembered",
    "The cross is at Canberra. It is in the Hall of Valour of the Australian War Memorial, next to the medal from Dunkirk and seven others, and the Memorial has chosen him as one of its Fifty Australians.[[gc,per,fifty]] At Woy Woy, close to where the family lived, there is a Rogers Park, named after him in 1986.[[fifty,mon]] And at Huskisson on Jervis Bay there is a park for the ship, with eighty-two names on a memorial.[[pride]]",
    "!! jr-memorial",
    "In February 2022 the survivors held a dinner at the naval college there. They were old men now. The Director of the War Memorial read out the names, and he told the story of the coxswain once more, and one of the people listening was Buck Rogers’s daughter.[[sp]]",
    "In Froncysyllte the boats still go over the aqueduct in the summer, and the lorries still go through on the road to Holyhead. If you mention the village to people today, the thing they are most likely to know about it is its male voice choir. It is known all over the world, and it has won prizes at one eisteddfod after another.[[llr]] It is a village that sings.",
    "Jonathan Rogers left it at eighteen, a brickyard lad with a fresh complexion, and at twenty-nine he left Wales for the other side of the world. But when there was nothing else left that he could give those boys, he gave them a hymn, and he saw to it that nobody was alone.",
])

P_CY = _own([
    "Chwarae tombola yr oeddent. Nos Lun oedd hi, 10 Chwefror 1964, allan yn y Môr Tawel oddi ar arfordir De Cymru Newydd, ac roedd tua thrigain o forwyr HMAS Voyager wedi dod i’r caffeteria blaen am gêm. Y dyn a ofalai am y gêm oedd y cocsyn, dyn mawr, llydan, llygatlas, tair a deugain oed, a Buck oedd ef i bawb ar y llong.[[nv]]",
    "Jonathan Rogers oedd ei enw. O Froncysyllte y deuai, pentref ar ochr bryn uwchlaw afon Dyfrdwy, ychydig filltiroedd o Langollen.[[nv,llr]]",
    "Am bedair munud i naw bu clec, a diffoddodd y goleuadau. Roedd y llong wedi’i thorri’n ddwy.[[nv,lofty]] Roedd ganddo ddeng munud i fyw, ac fe’u rhoddodd i gyd i bobl eraill.[[nv,fifty]]",
    "|| Pwy | Y Prif Is-swyddog Jonathan ‘Buck’ Rogers, GC, DSM",
    "|| Ganed | Froncysyllte, ger Llangollen, 16 Medi 1920",
    "|| Gwaith | Iard frics, glofa, a dwy lynges",
    "|| Medal gyntaf | Distinguished Service Medal, 1944, yn gocsyn y Motor Torpedo Boat 698",
    "|| Llong olaf | HMAS Voyager, llong ddistryw yn Llynges Frenhinol Awstralia",
    "|| Bu farw | 10 Chwefror 1964, oddi ar Fae Jervis, De Cymru Newydd",
    "|| Anrhydedd | Croes Siôr, 19 Mawrth 1965",
    "## Dan y Draphont",
    "Â’r ffordd o Lundain i Gaergybi drwy Froncysyllte, ac ym mhen y pentref â’r gamlas allan ar draphont ddŵr Thomas Telford a chroesi’r dyffryn drwy’r awyr. Yn 1805 y gorffennwyd Pontcysyllte. Mae’n cario cychod ar draws y dyffryn mewn cafn haearn, gant a chwech ar hugain o droedfeddi uwchlaw’r afon, ac nid oes un dalach yn y byd y gall cwch ei defnyddio.[[ban,llr]]",
    "!! jr-aqueduct",
    "-> place-pontcysyllte.html | Pontcysyllte, y nant yn yr awyr",
    "Yno y ganed Jonathan Rogers ar 16 Medi 1920. Enw ei dad a gafodd. Labrwr oedd ei dad, Sarah Ellen oedd ei fam, ac ef oedd y pumed o’u saith plentyn. Aeth dros yr afon i’r ysgol yn Acrefair, a gadawodd hi yn bedair ar ddeg oed.[[nv]]",
    "Gwlad y brics oedd hon. Mae’r clai oddi tani’n llosgi’n goch dwfn, ac nid yw’n cracio nac yn camu yn y tân, a buasai mwy na chant o weithfeydd brics yn y ddwy sir, Dinbych a’r Fflint. O’r clai hwnnw y codwyd tai ac ysgolion, prifysgolion ac ysbytai ledled Prydain, ac roedd teils o Acrefair ar fwrdd y Titanic.[[typ]] Cafodd y bachgen waith yn iard frics Rhiwabon. Yn ei oriau hamdden bocsiai, a chwaraeai bêl-droed.[[nv]]",
    "Ar 22 Tachwedd 1938, yn ddeunaw oed, ymunodd â’r Llynges Frenhinol. Roedd yn bum troedfedd ac wyth modfedd o daldra ac yn drwm o gorff, a chanddo wallt brown, llygaid glas ac wyneb iach.[[nv]] Cyn pen blwyddyn roedd y rhyfel wedi dechrau.",
    "## Y Cychod Bach",
    "Gwasanaethodd mewn tair ar ddeg o longau i gyd, ym moroedd Prydain a Môr y Gogledd, yn yr Iwerydd a’r Môr Canoldir.[[fifty,gc]] Ond treuliodd y rhan fwyaf o’i ryfel mewn cychod a oedd prin yn ddigon mawr i’w galw’n llongau. Mewn cwch modur gwrth-longau-tanfor y bu gyntaf, ac wedi hynny mewn lansh fodur, ac yna, o 1943, yn y Motor Torpedo Boat 698.[[nv]] Mewn iard gychod hwylio yn Wallasea Bay, Essex, yr adeiladwyd hi, a’r mis Gorffennaf hwnnw y cafodd ei phennaeth cyntaf.[[ub]]",
    "Gwnaed ef yn is-swyddog yn 1943, ac ef oedd ei chocsyn.[[nv,ds]] Y cocsyn yw’r morwr uchaf ar y bwrdd, y dyn a saif rhwng y swyddogion a’r criw, a’i fusnes ef yw trefn dda.[[nv]]",
    "Yng ngwanwyn 1944 gweithiai’r cwch yng Nghulfor Dover, a’r gelyn yr ochr draw iddo a’r glanio yn Ffrainc ond ychydig wythnosau i ffwrdd. Bu mewn brwydr ar noson 23 Mawrth, ac eto ar noson 23 Mai, oddi ar Dunkirk, dan dân.[[fifty,ds,nv]]",
    "Am y ddwy noson hynny y cafodd yr Is-swyddog Rogers y Distinguished Service Medal. Fe’i rhoddwyd, medd y papurau, am bwyll ac arweiniad.[[fifty,nv]] Sôn y mae dyfarniad y fedal ei hun am ddewrder, medr a phenderfyniad eithriadol mewn cychod ysgafn y glannau.[[ds]] Tair ar hugain oedd ef. Ond y pwyll a’r arweiniad yw’r pethau i’w cofio, oherwydd byddai ar yr un dyn eu hangen eto, ugain mlynedd yn ddiweddarach, yn y tywyllwch.",
    "## Pen-y-cae",
    "Roedd wedi priodi yng nghanol y cwbl. Lorraine Williams oedd ei henw, ac yn eglwys blwyf Pen-y-cae, i fyny dan fynydd Rhiwabon, y bu’r briodas, ar 4 Ebrill 1942. Yn y pentref y gwnaethant eu cartref.[[nv]] Gollyngodd y llynges ef yn rhydd ym mis Ionawr 1946, a daeth yn ôl yno.[[nv]]",
    "-> town-ruabon.html | Rhiwabon a’r wlad o’i chwmpas",
    "Gweithiodd ar yr wyneb yn un o’r glofeydd. Gweithiodd ar y prefabs, y tai bach a ddeuai’n ddarnau o’r ffatri, yn barod i’w codi.[[nv]] Bu pedwar o blant yn y diwedd, un bachgen a thair merch.[[nv,mon]]",
    "Ond buasai’n forwr am saith mlynedd, ac nid oedd eto’n ddeg ar hugain. Yn 1950 gwnaeth gais i ymuno â llynges Awstralia, ar ochr arall y byd, ac ar 6 Gorffennaf fe’i derbyniwyd.[[nv]] Felly daeth y teulu o Ben-y-cae yn deulu o Awstralia. Aethant ymhell o lannau Dyfrdwy.",
    "## Y Cocsyn",
    "Dechreuodd o’r newydd mewn llong awyrennau, y Sydney. Yna ffrigad, ac wedi hynny llong ddistryw, y Tobruk, a aeth ag ef i foroedd Korea.[[nv]] Roedd wedi ymladd mewn un rhyfel dros yr hen wlad, ac yn awr roedd ganddo fedal am wasanaeth mewn un arall gan y newydd.[[per]]",
    "Yn 1956 gwnaed ef yn brif is-swyddog.[[nv]] Cafodd bedair llong arall ar ôl hynny, a dau gyfnod ar y lan, un ohonynt yn Cerberus, gorsaf hyfforddi fawr y llynges yn Victoria. Ymgartrefodd y teulu o’r diwedd yn Ettalong Beach, lle bach ar lan y môr i’r gogledd o Sydney.[[nv]]",
    "Yna, yn 1963, anfonwyd ef i’r Voyager yn gocsyn. Ef oedd y morwr uchaf ar ei bwrdd, a gofalai am yr hyn a eilw’r llynges yn drefn dda a disgyblaeth cwmni’r llong.[[nv]]",
    "Llong wych oedd hi. Roedd yn dri chant naw deg o droedfeddi o hyd, a chwe gwn mawr arni, a thros dri chant o ddynion ynddi. Pan orffennwyd hi, yn 1957, hi oedd y llong gyflymaf a adeiladwyd erioed mewn iard yn Awstralia, a’r gyntaf yn y wlad â chorff wedi’i weldio drwyddo.[[acc]] Yn gynnar yn 1964 roedd newydd ddod allan o’r doc, ac roedd llawer iawn o wynebau newydd ar y bwrdd. I rai ohonynt hwn oedd eu tro cyntaf ar y môr.[[sp,gc]]",
    "!! jr-voyager",
    "## Pedair Munud i Naw",
    "Aeth allan y dydd Llun hwnnw gyda’r llong awyrennau Melbourne, i ymarfer oddi ar Fae Jervis. Ar ôl iddi dywyllu roedd y llong fawr i ymarfer gyda’i hawyrennau. Gan y Voyager roedd y gwaith a oedd gan longau distryw bob amser ar y nosweithiau hynny. Roedd i gadw’n agos y tu ôl, ar yr ochr chwith, ac os deuai awyren i lawr yn y môr hi oedd i godi’r criw.[[mm]]",
    "Noson dawel oedd hi, a dim ond y goleuadau mordwyo a ddangosid.[[essay,sp]] Tuag ugain munud i naw dechreuodd y ddwy long ar symudiad newydd, ac roedd yn rhaid i’r Voyager fynd o amgylch i’w lle y tu ôl. Trodd i’r dde, fel pe bai am ddod o gwmpas mewn dolen. Yna trodd i’r chwith, ar draws blaen y llong awyrennau.[[mm]]",
    "Gyrrodd y Melbourne ei pheiriannau’n llawn tuag yn ôl. Aeth y Voyager yn llawn ymlaen, a’i llyw drosodd i’r pen. Roedd yn rhy hwyr i’r naill a’r llall. Aeth pen blaen y llong fawr i mewn i’r llong ddistryw yn union y tu ôl i’r bont a mynd yn syth drwyddi.[[mm]] Lladdwyd y capten a’r swyddogion ar y bont ar unwaith, ac oherwydd hynny ni fedrodd neb erioed ddweud i sicrwydd pam y trodd.[[mm,sp]] 8.56 yr hwyr oedd hi.[[nv,vwma]]",
    "Arnofiodd rhan ôl y Voyager am deirawr arall. Daeth y rhan fwyaf o’r dynion ynddi oddi arni.[[pride,vwma]] Ond aeth y rhan flaen drosodd ar ei hochr yn syth, ac yno yr oedd y caffeteria.[[nv,mm]]",
    "## Deng Munud",
    "Gweithredwr radio oedd Alan Hellier. Roedd newydd orffen ei wyliadwriaeth, ac yn eistedd wrth un o’r byrddau. Clywodd glec uchel, a hyrddiwyd ef yn erbyn troed ddur gwn, ac anafwyd ei ben yn ddrwg.[[hell]] Roedd yn un o’r dynion a fu fyw i ddweud beth a ddigwyddodd nesaf.",
    "Roedd hi’n dywyll fel y fagddu, a’r llong yn gorwedd ar ei hochr. Roedd mwy na hanner cant ohonynt i mewn yno. Nid oedd llawer ohonynt fawr mwy na bechgyn, morwyr cyffredin yn y llong gyntaf yr anfonwyd hwy iddi erioed.[[gc,fifty]] Roedd arnynt ofn am eu bywydau, fel y byddai ar unrhyw un. Roedd y cocsyn i mewn yno gyda hwy.[[nv]]",
    "Cymerodd yr awenau. Tawelodd hwy. Gwnaeth yr hyn a allai i atal y dŵr. Roedd hatsys dianc yn y rhan honno o’r llong, rhai bach, ond roedd rhai ohonynt wedi jamio, a chafodd afael ar sbaner a darn o bibell a mynd ati i geisio symud un. Trefnodd i ddynion fynd drwodd i’r adrannau nesaf, lle’r oedd hatsys a agorai, a gofalodd eu bod yn mynd.[[nv,mm]]",
    "Ar ôl pum munud trodd yr hanner hwnnw o’r llong drosodd yn llwyr, a dechreuodd y môr arllwys i mewn.[[nv]]",
    "Dyn mawr oedd ef, a bach iawn oedd yr hatsys. Drwy gydol y munudau hynny gwyddai nad oedd yn debygol o fynd drwy un ei hun.[[nv,fifty,gc]] Daliodd ati i gael y lleill allan. Cael y bechgyn iau allan yn gyntaf oedd ar ei feddwl, meddai un o’r rhai a ddihangodd.[[fifty]]",
    "Yna nid oedd rhagor o amser, ac roedd dynion i mewn yno gydag ef o hyd. ‘Mae’n ddrwg gen i, fechgyn,’ meddai’r cocsyn, ‘mae hi ar ben arnon ni.’[[hell]] Arweiniodd hwy mewn gweddi, ac arweiniodd hwy mewn emyn, yno yn y tywyllwch.[[nv,gc,fifty]] Dywedodd Alan Hellier, yr olaf i ddod allan yn fyw yn ôl pob tebyg, pa emyn ydoedd. Abide with Me oedd hwnnw. Cadwodd Hellier yr oriawr a oedd am ei arddwrn. Peidiasai yn y funud y caeodd y môr drosto.[[hell]]",
    "Aeth hanner blaen y Voyager i lawr ryw ddeng munud ar ôl iddi gael ei tharo.[[fifty,nv]]",
    "## Y Lleill",
    "Roedd dynion dewr eraill ar y llong y noson honno. Arhosodd mecanydd trydan o’r enw William Condon wrth ei waith â llusern argyfwng, gan ei dal er mwyn i’r lleill weld y ffordd at yr hats, ac yno yr oedd pan suddodd.[[albert,sp]] Pedair ar bymtheg oedd Kerry Marien, swyddog dan hyfforddiant. Roedd yn ddiogel ar rafft achub pan welodd ddynion yn y dŵr, ac aeth yn ôl i mewn atynt, ac ni welwyd ef eto.[[sp,albert]]",
    "Ugain oed oedd John Duncan. Cafodd hyd i hats wrth olau llusern, ac ni fynnai droi, ac roedd yr awyr yn teneuo. Daeth rhywun â bar dur hir, a hwnnw a’i gwnaeth. Dringodd deuddeg ohonynt allan a neidio. Roedd wedi nofio trigain troedfedd drwy’r olew pan edrychodd yn ôl a gweld y pen blaen yn mynd dan y dŵr.[[lofty]]",
    "Daethai dau gwch achub cyflym allan o goleg y llynges ym Mae Jervis. Aethant o gwmpas ymhlith y broc â’u chwiloleuadau, a dod â saith deg o ddynion i’r lan rhyngddynt. Buasai un o’r saith deg, Rick Reynolds, yn y caffeteria yr un noson honno, yn chwarae bridge. Pan alwyd y tombola roedd wedi mynd i’w wely ym mhen arall y llong, a hynny a’i hachubodd.[[nymph]]",
    "Buasai tri chant a phedwar ar ddeg ar y bwrdd. Roedd pedwar ugain a dau wedi marw, ac roedd Jonathan Rogers yn un ohonynt.[[vwma,nv]]",
    "## Y Groes",
    "Ni ddigwyddasai dim cynddrwg i lynges Awstralia erioed mewn amser heddwch. Trychineb enbyd oedd hi, meddai’r Prif Weinidog, Syr Robert Menzies, ac addawodd y câi barnwr edrych i mewn i’r mater yn gyhoeddus.[[rmi]] Cynhaliwyd gwasanaethau dros y wlad i gyd.[[vwma]] Yn y diwedd bu dau Gomisiwn Brenhinol, y naill ar ôl y llall, peth nas gwnaed erioed o’r blaen am un ddamwain. Cliriodd yr ail enw capten y Melbourne.[[rmi,vwma]] Newidiodd y llynges ei rheolau, fel na châi’r un llong hebrwng ddod yn agos at y llong awyrennau heb orchymyn, ac aeth dros ei hatsys a’i siacedi achub, a dysgu ei dynion i nofio’n well.[[sp,essay]]",
    "Ac adroddodd y morwyr a ddaethai i fyny o’r caffeteria hwnnw beth a wnaethai’r cocsyn.[[nv]]",
    "Am y dewrder mwyaf pan nad oes gelyn yn bresennol y rhoddir Croes Siôr. Y Brenin Siôr VI a’i cychwynnodd, yn ystod y Blitz, ac mae’n sefyll ochr yn ochr â Chroes Victoria.[[sp]] Ar 19 Mawrth 1965 fe’i dyfarnwyd i’r Prif Is-swyddog Rogers.[[per]] Fe’i rhoddwyd am achub bywyd ar y môr, ac am gadw calonnau morwyr ifanc i fyny, ac am gael cynifer ohonynt allan ag y gallai. Fe’i rhoddwyd am gynnal ysbryd y rhai na allent ddianc, a’u hannog i gwrdd ag angau wrth ei ochr ef ag urddas ac anrhydedd.[[gc]]",
    "Rhoddodd y Frenhines y groes i’w weddw y mis Gorffennaf hwnnw.[[nv]] Lorraine oedd honno, y wraig a briodasai ym Mhen-y-cae yng nghanol y rhyfel arall. Un felly oedd ef, meddai hi. Ni feddyliai byth amdano’i hun.[[nv]]",
    "## Lle y’i Cofir",
    "Yn Canberra y mae’r groes. Mae yn y Hall of Valour yng Nghofeb Ryfel Awstralia, wrth ymyl y fedal o Dunkirk a saith arall, ac mae’r Gofeb wedi’i ddewis yn un o’i Hanner Cant o Awstraliaid.[[gc,per,fifty]] Yn Woy Woy, yn agos i’r lle yr oedd y teulu’n byw, mae Rogers Park, a enwyd ar ei ôl yn 1986.[[fifty,mon]] Ac yn Huskisson ar Fae Jervis mae parc i’r llong, a phedwar ugain a dau o enwau ar gofeb.[[pride]]",
    "!! jr-memorial",
    "Ym mis Chwefror 2022 cynhaliodd y rhai a oroesodd ginio yng ngholeg y llynges yno. Hen ddynion oeddent erbyn hyn. Darllenodd Cyfarwyddwr y Gofeb Ryfel yr enwau, ac adroddodd hanes y cocsyn unwaith yn rhagor, ac un o’r rhai a wrandawai oedd merch Buck Rogers.[[sp]]",
    "Yn Froncysyllte â’r cychod dros y draphont o hyd yn yr haf, ac â’r lorïau drwodd o hyd ar y ffordd i Gaergybi. Os soniwch am y pentref wrth bobl heddiw, y peth y maent debycaf o’i wybod amdano yw ei gôr meibion. Mae’n adnabyddus ledled y byd, ac wedi ennill gwobrau yn y naill eisteddfod ar ôl y llall.[[llr]] Pentref sy’n canu ydyw.",
    "Gadawodd Jonathan Rogers ef yn ddeunaw oed, yn llanc o’r iard frics ag wyneb iach, ac yn naw ar hugain gadawodd Gymru am ochr arall y byd. Ond pan nad oedd dim arall ar ôl y gallai ei roi i’r bechgyn hynny, rhoddodd emyn iddynt, a gofalodd nad oedd neb ar ei ben ei hun.",
])

STORY = dict(id="jonathan-rogers-gc", era="modern", art="ship", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-linton-vc-hms-turbulent.html", "Commander Linton VC and HMS Turbulent", "Y Comander Linton VC a HMS Turbulent"),
         ("place-pontcysyllte.html", "Pontcysyllte", "Pontcysyllte"), ("town-llangollen.html", "Llangollen", "Llangollen"), ("town-ruabon.html", "Ruabon", "Rhiwabon")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Jonathan Rogers of Froncysyllte left a brickyard for the sea. On a February night in 1964 his ship was cut in two off Australia, and in ten minutes in the dark he got as many of his young sailors out as he could, and stayed with the rest. He was awarded the George Cross.",
  sumCy="Gadawodd Jonathan Rogers o Froncysyllte iard frics am y môr. Un noson o Chwefror yn 1964 torrwyd ei long yn ddwy oddi ar Awstralia, ac mewn deng munud yn y tywyllwch cafodd gynifer o’i forwyr ifanc allan ag y gallai, ac aros gyda’r lleill. Dyfarnwyd Croes Siôr iddo.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"jonathan-rogers-gc": dict(cy_slug="jonathan-rogers-croes-sior", picture="c:Pontcysyllte Aqueduct from the south end.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Australian War Memorial", "George Cross: Chief Petty Officer J. Rogers, HMAS Voyager", "Canberra, OL00222.001",
       "The cross and the whole of the citation.", "Y groes a’r dyfarniad yn llawn.", _GC),
      (_O, "Navy Victoria Network", "Chief Petty Officer Coxswain Jonathan Rogers GC DSM", "from the Australian Dictionary of Biography",
       "His life from Froncysyllte to the Voyager.", "Ei fywyd o Froncysyllte i’r Voyager.", _NV),
      (_O, "Australian War Memorial", "Fifty Australians: Buck Rogers", "Canberra",
       "His war, the collision and Rogers Park.", "Ei ryfel, y gwrthdrawiad a Rogers Park.", _50),
      (_O, "Matthew Anderson", "HMAS Voyager (II) Dinner", "speech, Australian War Memorial, February 2022",
       "The Director of the Memorial to the survivors.", "Cyfarwyddwr y Gofeb wrth y rhai a oroesodd.", _SP),
      (_O, "Lindsey Shaw", "Tragedy and courage: HMAS Voyager (II)", "Australian National Maritime Museum, Sydney",
       "How the collision happened.", "Sut y digwyddodd y gwrthdrawiad.", _MM),
      (_O, "Naval Historical Society of Australia", "The Melbourne/Voyager collision: untold story", "Naval Historical Review",
       "The rescue boats from Jervis Bay.", "Y cychod achub o Fae Jervis.", _AN),
      (_O, "John Ellis", "The Albert Medal", "Naval Historical Review",
       "Condon, Marien and the other awards.", "Condon, Marien a’r anrhydeddau eraill.", _AM),
      (_O, "Tŷ Pawb", "Terracottapolis: local history", "Wrexham",
       "The brickworks of Acrefair and Ruabon.", "Gweithfeydd brics Acrefair a Rhiwabon.", _TP),
      (_O, "Llangollen Rural Community Council", "Froncysyllte, Garth and Trevor", "community website",
       "The village and its choir.", "Y pentref a’i gôr.", _LR),
    ])}
