"""Patricia Wiltshire of Cefn Fforest, forensic ecologist: a long read (story-patricia-wiltshire.html, /en/long-reads/patricia-wiltshire,
/cy/erthyglau/patricia-wiltshire). For 1 January 2027.

She is living: only her work, her schooling and what she has chosen to tell of her childhood in interviews about her books are used.
Left out on purpose (no gossip): her parents' marriage, her first marriage, her daughter, and her health beyond her own account of her schooldays.
Victims and killers are not named, except that Soham is named as a place. Read for this page (no Wikipedia): David Collins, The Times, as printed
in the New Zealand Herald; Desert Island Discs (BBC Radio 4), programme notes; Amanda Riley-Jones, Essential Surrey; Bob McDonald, CBC Quirks & Quarks,
2019; BBC News Mundo, in El Universal, 27 January 2020; Ottawa Life; the Macaulay Institute's staff page; Penguin Random House.
Not used: her birthday (1 January on social media; no firm source). New Tredegar: 2005 in the BBC Mundo piece, 2006 in Ottawa Life; no year given.
"""
from lrkit import SA2, PD, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-pw-")
_NZ = "https://www.nzherald.co.nz/world/how-i-caught-soham-killer-ian-huntley-using-pollen-and-weeds/XHCBLCF7IFEVFI4CMNFQY72Z7E"
_DID = "https://poddtoppen.se/podcast/342735925/desert-island-discs/professor-patricia-wiltshire-forensic-scientist"
_SUR = "https://essentialsurrey.co.uk/lifestyle/the-plant-detective"
_CBC = "https://www.cbc.ca/radio/quirks/august-15-2020-quirks-quarks-annual-book-show-1.5397535/tales-of-a-forensic-ecologist-tracking-criminals-with-pollen-and-spores-1.5397537"
_MUN = "https://www.eluniversal.com.mx/ciencia-y-salud/polinizadores-como-el-polen-es-una-herramienta-para-resolver-crimenes/"
_MAC = "https://macaulay.webarchive.hutton.ac.uk/geoforensic/gimi_staff_PatriciaWiltshire.html"
_INK = "https://www.inkl.com/news/botanist-tells-how-nettles-helped-solve-soham-murders"
_OTT = "https://www.ottawalife.com/article/natures-witness-patricia-wiltshire-and-the-clues-that-solve-crimes/"
_PRH = "https://www.penguinrandomhouse.com/authors/2196226/patricia-wiltshire/"

FIGS = {
    "pw-pollen": fig("Misc pollen.jpg", "Dartmouth College Electron Microscope Facility", PD,
        "Pollen under an electron microscope: every plant makes a grain with a shape of its own",
        "Paill dan ficrosgop electron: mae gan bob planhigyn ronyn â’i siâp ei hun", 1024, 768),
}

CITES = dict([
    _src("times", "David Collins, The Times, in the NZ Herald", "David Collins, The Times, yn yr NZ Herald", "At 82, Professor Patricia Wiltshire is the world’s leading ‘forensic ecologist’",
         "David Collins, The Times of London, printed in the New Zealand Herald", "David Collins, The Times, Llundain, a argraffwyd yn y New Zealand Herald",
         "Cefn Fforest, her grandmother, the encyclopaedias, Lewis Girls’ School, London, the first case of 1994 and more than 300 since.",
         "Cefn Fforest, ei mam-gu, y gwyddoniaduron, Ysgol Lewis i Ferched, Llundain, achos cyntaf 1994 a mwy na 300 ers hynny.", _NZ),
    _src("did", "BBC Radio 4, Desert Island Discs", "BBC Radio 4, Desert Island Discs", "Professor Patricia Wiltshire, forensic scientist", "BBC Radio 4, programme notes", "BBC Radio 4, nodiadau’r rhaglen",
         "Born in Cefn Fforest; botany at King’s as a mature student; work with every police force in Britain; David Hawksworth.",
         "Ganed yng Nghefn Fforest; botaneg yn King’s yn fyfyriwr aeddfed; gwaith gyda phob heddlu ym Mhrydain; David Hawksworth.", _DID),
    _src("sur", "Essential Surrey, The Plant Detective", "Essential Surrey, The Plant Detective", "The Plant Detective", "Amanda Riley-Jones, Essential Surrey, 2019", "Amanda Riley-Jones, Essential Surrey, 2019",
         "Two years with her grandmother at Rhyl, the lawn and the scissors, how a car is washed for pollen, and the birch wood.",
         "Dwy flynedd gyda’i mam-gu yn y Rhyl, y lawnt a’r siswrn, sut y golchir car am baill, a’r goedlan fedw.", _SUR),
    _src("cbc", "CBC Radio, Quirks & Quarks, 2019", "CBC Radio, Quirks & Quarks, 2019", "Tales of a forensic ecologist", "Interview with Bob McDonald, CBC Radio, December 2019", "Cyfweliad â Bob McDonald, CBC Radio, Rhagfyr 2019",
         "The telephone call of 1994 and the walk along the hedge, in her own words; pollen in cloth, hair and shoes.",
         "Galwad ffôn 1994 a’r daith ar hyd y clawdd, yn ei geiriau ei hun; paill mewn brethyn, gwallt ac esgidiau.", _CBC),
    _src("mun", "BBC News Mundo, 27 January 2020", "BBC News Mundo, 27 Ionawr 2020", "How pollen is a tool for solving crimes", "BBC News Mundo, printed in El Universal, Mexico (in Spanish)", "BBC News Mundo, a argraffwyd yn El Universal, Mecsico (yn Sbaeneg)",
         "Vera May Tiley, the hawthorn and wild garlic, New Tredegar, the walnut tree at Bridgend, Hadrian’s Wall and Pompeii.",
         "Vera May Tiley, y ddraenen wen a’r craf, Tredegar Newydd, y goeden cnau Ffrengig ym Mhen-y-bont, Mur Hadrian a Pompeii.", _MUN),
    _src("mac", "Macaulay Institute, staff page", "Sefydliad Macaulay, tudalen staff", "Patricia Wiltshire: Geoforensics and Information Management for crime Investigation",
         "The Macaulay Institute, Aberdeen, archived page", "Sefydliad Macaulay, Aberdeen, tudalen archif",
         "Her protocols for crime scenes, the M.Sc. she set up at University College London, and her papers.",
         "Ei threfnau ar gyfer safleoedd trosedd, yr M.Sc. a sefydlodd yng Ngholeg y Brifysgol, Llundain, a’i phapurau.", _MAC),
    _src("inkl", "The Guardian on Desert Island Discs", "The Guardian ar Desert Island Discs", "Botanist tells how nettles helped solve Soham murders", "News report, carried by inkl", "Adroddiad newyddion, a gariwyd gan inkl",
         "How the regrowth of the nettles showed the time.", "Sut y dangosodd aildyfiant y danadl yr amser.", _INK),
    _src("ott", "Ottawa Life, Nature’s Witness", "Ottawa Life, Nature’s Witness", "Nature’s Witness: Patricia Wiltshire and the Clues That Solve Crimes", "Ottawa Life Magazine", "Cylchgrawn Ottawa Life",
         "A review of The Natural History of Crime: the bracken above the railway and the free run of the hills.",
         "Adolygiad o The Natural History of Crime: y rhedyn uwchlaw’r rheilffordd a rhyddid y bryniau.", _OTT),
    _src("prh", "Penguin Random House, author page", "Penguin Random House, tudalen yr awdur", "Patricia Wiltshire", "Penguin Random House", "Penguin Random House",
         "Fellow of the Chartered Society of Forensic Sciences, the Royal Society of Biology and the Linnean Society.",
         "Cymrawd o Gymdeithas Siartredig y Gwyddorau Fforensig, y Gymdeithas Fioleg Frenhinol a’r Gymdeithas Linneaidd.", _PRH),
])

TITLE = "Patricia Wiltshire: The Pollen Detective from Cefn Fforest"
TITLE_CY = "Patricia Wiltshire: Ditectif y Paill o Gefn Fforest"

P_EN = _own([
    "It was a very big field in Hertfordshire, with an old hedge all the way round it. The police knew where in that field a body had been found. The small woman walking beside the hedge did not, and she had asked them not to tell her.[[cbc]]",
    "She had never been there in her life. All she had seen was some dust out of a car. She went along looking at the hedge, and it was not here, and not here either. Then she stopped. She thought, she said, that this was the place.[[cbc]]",
    "It was. ‘Nobody was more shocked than I was,’ said Patricia Wiltshire.[[cbc]] That was in 1994, and she was past fifty. She had learned her first plants on walks with her grandmother round a mining village above Blackwood.",
    "|| Who | Professor Patricia Wiltshire, botanist, ecologist and palynologist",
    "|| From | Cefn Fforest, near Blackwood, in the Sirhowy valley",
    "|| Known for | Bringing pollen, spores and plants into the work of the police",
    "|| First case | Hertfordshire, 1994",
    "|| Since then | More than 300 investigations, with every police force in Britain",
    "|| Books | Traces (2019) and The Natural History of Crime",
    "## Vera May",
    "Cefn Fforest was a small mining village.[[did,mun]] It is on the high ground over Blackwood, in the old county of Monmouthshire, and it has produced two world champions at boxing. In the 1940s and 1950s a child could walk out of the street and be on the hill in a few minutes, and nobody worried about where she had got to.[[ott]]",
    "-> town-blackwood.html | Blackwood and the Sirhowy valley",
    "Her grandmother was called Vera May Tiley. She was a good gardener, at war with every pest that came near her vegetables, and from her Patricia learned what goes wrong with plants and how to grow food. When they went for a walk they went slowly. Her grandmother would show her a bird’s nest, or an insect. She showed her what you could eat: the young leaves of the hawthorn, and wild garlic.[[mun,times]] She knew which plants were poisonous too.[[sur]]",
    "There was a good deal of time for that sort of learning, because there was not much school. When she was seven Patricia was badly burned in an accident in the kitchen, and she was in bandages for two years. Then came pneumonia, measles, whooping cough and bronchitis.[[mun]] For two of those years she was sent to her grandmother’s at Rhyl, in the hope that sea air would do her chest some good.[[sur]]",
    "What she had instead of school was a set of children’s encyclopaedias. She read them right through: electricity, Shakespeare, the American constitution, how to knit. She has them still.[[times,sur]]",
    "And she had the lawn. She used to lie on it with a pair of scissors, and snip, and look at what she found between the blades. It was never the same twice. A foot to the left there were different stalks and different small creatures with legs. The soil itself changed, she saw, over very short distances.[[sur]] Half a century afterwards that would matter in the Old Bailey.",
    "## The Long Way Round",
    "She went to Lewis Girls’ School at Hengoed, the grammar school of the valley.[[times]] At seventeen she left for London and a job in the civil service.[[times,mun]]",
    "She was not going to be a botanist. Nobody had suggested it. She trained as a laboratory technician at Charing Cross Hospital, and learned about tissues, bacteria and the chemistry of the body.[[mun,times]] It was years later, as a grown woman, that she went to King’s College London to study plants. Maurice Wilkins was teaching there, who had shared the Nobel Prize for the discovery of the structure of DNA, and so was a great-grandson of Charles Darwin. She took a first, and stayed on to lecture.[[times,sur,did]]",
    "Then University College London wanted somebody for its archaeologists.[[times]] This was a new sort of work, and it suited her. When people dig up an old settlement they find walls and pots. The plants that grew round it have gone. But the pollen has not. It is a very tough little grain, and in the right soil it will last for thousands of years.",
    "!! pw-pollen",
    "Every plant has its own. Look down a microscope at a spoonful of mud from the bottom of a Roman ditch and you may see oak, and heather, and the weeds of a barley field. The person who can read those, and has the patience to count them grain by grain, can tell you what the soldier saw when he looked over the wall. Patricia Wiltshire did it at Hadrian’s Wall, and at Pompeii.[[mun]]",
    "Only the name of the science is hard. It is palynology, from a Greek word for sprinkling flour.",
    "## A Scottish Voice on the Telephone",
    "She was at her microscope, counting, when the telephone rang. A Scottish voice said that they had a murder. The police in Hertfordshire had been to Kew Gardens for help. Kew could not do it, but had said that they knew of a woman who might.[[cbc]]",
    "A man’s body had been left in a ditch beside a field. There were the marks of tyres, and there was a car. Had that car been in that field? One of the detectives had noticed that the field was sown with maize, and he wondered if there might be maize pollen in the car.[[cbc]] It was a clever idea. She told them that she had never done anything of the kind, and that she would have a look.[[times]]",
    "She had the car taken to pieces, and washed the dust out of all of it.[[cbc,sur]] There was no maize. It was spring, and maize does not flower until the summer. But there was a great deal else. On the pedals and in the footwell there was pollen from the edge of a field, the sort of edge where the plough does not reach, with an old hedge behind it. She could make out blackthorn and field maple, and white dead-nettle, woundwort, docks and goosefoot.[[cbc,sur]] The men had not walked in the crop. They had stepped in the hedge bottom.",
    "So she knew what the place looked like before she saw it. That is how she came to be walking round a field in Hertfordshire with a party of policemen behind her. She found the spot by the plants, and it was right to the yard. ‘That shook me rigid,’ she said.[[times]]",
    "Archaeologists had been using pollen for years to say what a landscape was like two thousand years ago. ‘If you can see a scenario in the past from vegetation,’ she asked, why not the present?[[cbc]] Nobody in Britain had made a profession of it. She was the one who did.[[mac]]",
    "## Reading a Shoe",
    "This is how it is done. Everybody who walks across a piece of ground takes some of it away. The grains are far too small to see, and they work down into the weave of a trouser leg and the stitching of a shoe, and hold on there through brushing and washing, for years sometimes. They get into hair.[[cbc,mun]]",
    "She washes the thing, whatever it is, and spins the dirty water until there is a pellet of mud at the bottom of the tube. Strong acid takes away the soil and leaves the pollen. The grains are stained red, and set in jelly on a slide. Then she sits down and counts them. It may take hours, and it may take weeks.[[sur]]",
    "What she is after is never one plant. A lawyer once put it to her in court that dandelions grow everywhere, and she told him that they do not.[[sur]] But it is the company they keep that counts: so much birch, a little bracken, one or two grains of something that has no business to be there. No two places have quite the same mixture. ‘Every spot is different,’ she says.[[times]] She had known that since the lawn.",
    "Once it was a young woman who had been missing from home. There was birch pollen on a man’s shoes and all over the prongs of his garden fork. Wiltshire told the police to go along an open track until they came to some tall old birches, and to look in a hollow away from the path. They found her there. The parents wrote to thank her for bringing their daughter home.[[sur]]",
    "She does not claim more than she can show. Pollen gives no certain proof that a person was in a place, she says. It gives the likelihood, and it points the way.[[sur]] She has been called by the defence as well as by the prosecution, and it is the same science for both.[[prh]]",
    "## Back in the Valleys",
    "The work took her back to her own country. The police sent for her from New Tredegar, over the ridge from where she grew up. Somebody had seen smoke going up from the bracken between the road and the railway, and a man’s body was found there.[[mun,ott]]",
    "Two men had been arrested. She looked at the pollen on their shoes, and at the pollen from the place, and they matched. But there was something wrong with both. She had known those hills all her life, and this was not what grew on them.[[mun]]",
    "She worked it out in the end from the lorries. They came along the road above with loads of compost from England, and little flies rose out of the loads and blew over the bank, with English pollen and spores on them. So that one patch of a Welsh hillside had a mixture that could hardly be found anywhere else, and the two men had it on their feet. They confessed.[[mun]]",
    "Near Bridgend it was a tree. She found walnut pollen in some wet, peaty ground, and on the shoes of the suspects as well. There was no walnut for miles. She went round asking, until a farmer remembered that there had been one. He had cut it down thirty years before.[[mun]] The tree was gone and its pollen was still there, and so was the evidence.",
    "Some policemen took to calling her the Welsh witch. She does not mind that very much, but she puts them right. There is no magic in it, she tells them. It is analysis.[[mun]]",
    "## Soham",
    "In August 2002 two girls of ten went missing at Soham in Cambridgeshire, and all Britain looked for them. They were found after thirteen days, in a ditch by an old drove road.[[times]] Patricia Wiltshire was brought to the place.",
    "She looked at the nettles. A plant that has been trodden down starts to grow again, and it does so at its own steady rate, so that somebody who knows nettles can tell how long ago the foot came down. She could say how long the girls had been there. She could also see the way that a man had walked in to the ditch, though nobody else could, and when the police searched along her line they found a hair of one of the girls on a twig.[[times,mun,inkl]]",
    "She went to the Old Bailey and gave her evidence. She is a little over five feet tall, and she says that she was nervous.[[times]] She set out what had been on the man’s shoes and on his car: the mugwort from the end of the track, the plantain and the woundwort. He had been there, and more than once. It was soon after she and a colleague had spoken that his story changed.[[times]]",
    "She does not talk of it as a triumph. ‘You do your best with the evidence you have,’ she said.[[times]]",
    "## Teaching the Rest",
    "One person cannot go to every ditch. In the years after that first case she worked out how the thing should be done: what to pick up, in what order, how to keep the soil of one shoe from getting on another. A good many of the rules for gathering such evidence in Britain are hers.[[mac]]",
    "She set up a master’s degree in forensic archaeology at University College London, and taught it for five years. She lectured to police colleges, and to students in Dundee, Bournemouth, Strathclyde and elsewhere, and she wrote her methods up so that others could test them.[[mac]] She is a fellow of the Linnean Society, of the Royal Society of Biology and of the Chartered Society of Forensic Sciences.[[prh]]",
    "Fungi leave spores as plants leave pollen, and they are harder still to tell apart. When she had one that she could not name, she asked Professor David Hawksworth, who knows as much about fungi as anybody alive. He is her husband, and they have worked on several cases together.[[times,did]]",
    "Then there were the books. Publishers had been asking for years, and when she did sit down to the first, it took her nine weeks. It came out in 2019. She dedicated it to Vera May.[[sur]]",
    "## Still at the Microscope",
    "In 2025, when she was eighty-two, a reporter from The Times went to see her at home in Surrey. There were two microscopes in the study and books on soils and bacteria up to the ceiling. She gave him tea and bara brith that she had made herself. Her accent, he wrote, was as strong as ever.[[times]] She has said that she has no plans to stop.[[sur]]",
    "Lauren Laverne had her on Desert Island Discs, on BBC Radio 4, and she talked about the village and the plants.[[did]]",
    "It is a very Welsh sort of story, when you look at it. There is the clever child kept home from school with a bad chest. There is the grandmother with no letters after her name who knew the use of every leaf on the hill, and the books read to pieces by the fire. There is the grammar school, and the train to London. Hundreds came out of the valleys that way and went on to teach and to heal. One of them went on looking at the ground.",
    "The hawthorn still comes into leaf on the banks above Blackwood about the end of March, and there is wild garlic in the wet places by the river. A child can be taught to know them both in one afternoon. All it needs is somebody to walk slowly.",
])

P_CY = _own([
    "Cae mawr iawn oedd hwn yn Swydd Hertford, a hen glawdd o’i amgylch i gyd. Gwyddai’r heddlu ymhle yn y cae hwnnw y cafwyd hyd i gorff. Ni wyddai’r wraig fach a gerddai wrth ochr y clawdd, ac roedd wedi gofyn iddynt beidio â dweud wrthi.[[cbc]]",
    "Ni fu yno erioed yn ei bywyd. Y cwbl a welsai oedd ychydig lwch o gar. Aeth yn ei blaen gan edrych ar y clawdd, ac nid yma yr oedd, nac yma chwaith. Yna safodd. Credai, meddai hi, mai dyma’r lle.[[cbc]]",
    "A dyna’r lle. Ni synnwyd neb yn fwy na hi ei hun, meddai Patricia Wiltshire.[[cbc]] Yn 1994 oedd hynny, ac roedd dros ei hanner cant. Ar deithiau cerdded gyda’i mam-gu, o gwmpas pentref glofaol uwchlaw’r Coed-duon, y dysgodd ei phlanhigion cyntaf.",
    "|| Pwy | Yr Athro Patricia Wiltshire, botanegydd, ecolegydd a phalynolegydd",
    "|| O ble | Cefn Fforest, ger y Coed-duon, yng Nghwm Sirhywi",
    "|| Enwog am | Dod â phaill, sborau a phlanhigion i mewn i waith yr heddlu",
    "|| Achos cyntaf | Swydd Hertford, 1994",
    "|| Ers hynny | Mwy na 300 o ymchwiliadau, gyda phob heddlu ym Mhrydain",
    "|| Llyfrau | Traces (2019) a The Natural History of Crime",
    "## Vera May",
    "Pentref glofaol bach oedd Cefn Fforest.[[did,mun]] Saif ar y tir uchel uwchben y Coed-duon, yn yr hen Sir Fynwy, ac mae wedi magu dau bencampwr byd mewn bocsio. Yn y 1940au a’r 1950au gallai plentyn gerdded allan o’r stryd a bod ar y mynydd mewn ychydig funudau, ac ni phoenai neb i ble’r oedd hi wedi mynd.[[ott]]",
    "-> town-blackwood.html | Y Coed-duon a Chwm Sirhywi",
    "Vera May Tiley oedd enw ei mam-gu. Garddwraig dda oedd hi, yn rhyfela â phob pla a ddôi’n agos at ei llysiau, a ganddi hi y dysgodd Patricia beth sy’n mynd o’i le ar blanhigion a sut i dyfu bwyd. Pan aent am dro, aent yn araf. Dangosai ei mam-gu nyth aderyn iddi, neu bryfyn. Dangosai iddi beth y gellid ei fwyta: dail ifanc y ddraenen wen, a chraf y geifr.[[mun,times]] Gwyddai pa blanhigion oedd yn wenwynig hefyd.[[sur]]",
    "Roedd digon o amser at ddysgu felly, gan nad oedd llawer o ysgol. Pan oedd Patricia yn saith oed llosgwyd hi’n ddrwg mewn damwain yn y gegin, a bu mewn rhwymynnau am ddwy flynedd. Yna daeth niwmonia, y frech goch, y pas a broncitis.[[mun]] Am ddwy o’r blynyddoedd hynny anfonwyd hi at ei mam-gu yn y Rhyl, yn y gobaith y gwnâi awyr y môr les i’w brest.[[sur]]",
    "Yr hyn a gafodd yn lle ysgol oedd set o wyddoniaduron i blant. Darllenodd hwy o glawr i glawr: trydan, Shakespeare, cyfansoddiad America, sut i wau. Maent ganddi o hyd.[[times,sur]]",
    "Ac roedd ganddi’r lawnt. Gorweddai arni â siswrn, a thorri, ac edrych ar yr hyn a gâi rhwng y gwelltglas. Nid oedd byth yr un fath ddwywaith. Droedfedd i’r chwith roedd coesynnau gwahanol a chreaduriaid bach gwahanol â choesau. Newidiai’r pridd ei hun, gwelodd, dros bellter byr iawn.[[sur]] Hanner canrif wedyn byddai hynny o bwys yn yr Old Bailey.",
    "## Y Ffordd Hir",
    "Aeth i Ysgol Lewis i Ferched yn Hengoed, ysgol ramadeg y cwm.[[times]] Yn ddwy ar bymtheg gadawodd am Lundain a swydd yn y gwasanaeth sifil.[[times,mun]]",
    "Nid oedd am fod yn fotanegydd. Nid oedd neb wedi awgrymu’r peth. Hyfforddodd yn dechnegydd labordy yn Ysbyty Charing Cross, a dysgu am feinweoedd, bacteria a chemeg y corff.[[mun,times]] Flynyddoedd yn ddiweddarach, yn wraig yn ei hoed a’i hamser, yr aeth i Goleg y Brenin, Llundain, i astudio planhigion. Yno’n dysgu roedd Maurice Wilkins, a oedd wedi rhannu Gwobr Nobel am ddarganfod adeiledd DNA, a gor-ŵyr i Charles Darwin. Cafodd radd dosbarth cyntaf, ac aros ymlaen i ddarlithio.[[times,sur,did]]",
    "Yna roedd ar Goleg y Brifysgol, Llundain, eisiau rhywun i’w harchaeolegwyr.[[times]] Math newydd o waith oedd hwn, ac fe’i siwtiai i’r dim. Pan fydd pobl yn cloddio hen anheddiad cânt waliau a photiau. Mae’r planhigion a dyfai o’i gwmpas wedi mynd. Ond nid y paill. Gronyn bach gwydn iawn yw hwnnw, ac yn y pridd iawn bydd yn para am filoedd o flynyddoedd.",
    "!! pw-pollen",
    "Mae gan bob planhigyn ei un ei hun. Edrychwch drwy ficrosgop ar lond llwy o fwd o waelod ffos Rufeinig a gallwch weld derw, a grug, a chwyn cae haidd. Gall y sawl sy’n medru darllen y rheini, ac sydd â’r amynedd i’w cyfrif fesul gronyn, ddweud wrthych beth a welai’r milwr pan edrychai dros y mur. Gwnaeth Patricia Wiltshire hynny ar Fur Hadrian, ac yn Pompeii.[[mun]]",
    "Dim ond enw’r wyddor sy’n anodd. Palynoleg ydyw, o air Groeg am ysgeintio blawd.",
    "## Llais o’r Alban ar y Ffôn",
    "Wrth ei microsgop yr oedd hi, yn cyfrif, pan ganodd y ffôn. Dywedodd llais o’r Alban fod ganddynt lofruddiaeth. Roedd heddlu Swydd Hertford wedi bod at Erddi Kew am gymorth. Ni fedrai Kew ei wneud, ond dywedasant eu bod yn gwybod am fenyw a allai.[[cbc]]",
    "Roedd corff dyn wedi’i adael mewn ffos wrth ymyl cae. Roedd olion teiars yno, ac roedd car. A fu’r car hwnnw yn y cae hwnnw? Sylwodd un o’r ditectifs fod indrawn wedi’i hau yn y cae, a holodd tybed a fyddai paill indrawn yn y car.[[cbc]] Syniad craff oedd hwn. Dywedodd hithau wrthynt na wnaethai ddim byd o’r fath erioed, ac y câi olwg.[[times]]",
    "Trefnodd i’r car gael ei dynnu’n ddarnau, a golchodd y llwch allan ohono i gyd.[[cbc,sur]] Nid oedd indrawn. Roedd hi’n wanwyn, ac nid yw indrawn yn blodeuo tan yr haf. Ond roedd llawer iawn o bethau eraill. Ar y pedalau ac o dan y traed roedd paill o ymyl cae, y math o ymyl na chyrhaedda’r aradr mohoni, a hen glawdd y tu ôl iddi. Gallai weld y ddraenen ddu a’r fasarnen fach, a marddanhadlen wen, briwlys, dail tafol a throed yr ŵydd.[[cbc,sur]] Nid cerdded yn y cnwd a wnaethai’r dynion. Sangu ym môn y clawdd a wnaethant.",
    "Felly gwyddai sut le ydoedd cyn iddi ei weld. Dyna sut y daeth i fod yn cerdded o gwmpas cae yn Swydd Hertford a chriw o blismyn ar ei hôl. Cafodd hyd i’r fan wrth y planhigion, ac roedd yn iawn i’r llathen. Fe’i hysgydwyd i’r byw, meddai.[[times]]",
    "Buasai archaeolegwyr yn defnyddio paill ers blynyddoedd i ddweud sut dirwedd oedd yma ddwy fil o flynyddoedd yn ôl. Os gellir gweld y gorffennol yn y planhigion, gofynnodd, pam nad y presennol?[[cbc]] Nid oedd neb ym Mhrydain wedi gwneud proffesiwn ohono. Hi a wnaeth.[[mac]]",
    "## Darllen Esgid",
    "Dyma sut y gwneir y gwaith. Mae pawb sy’n cerdded ar draws darn o dir yn mynd ag ychydig ohono i ffwrdd. Mae’r gronynnau’n rhy fach o lawer i’w gweld, ac maent yn gweithio’u ffordd i lawr i wead coes trowsus ac i bwythau esgid, ac yn dal yno drwy frwsio a golchi, am flynyddoedd weithiau. Ânt i’r gwallt.[[cbc,mun]]",
    "Bydd yn golchi’r peth, beth bynnag ydyw, ac yn troelli’r dŵr budr nes bod pelen o fwd ar waelod y tiwb. Mae asid cryf yn mynd â’r pridd ac yn gadael y paill. Lliwir y gronynnau’n goch, a’u gosod mewn jeli ar sleid. Yna mae’n eistedd i lawr ac yn eu cyfrif. Gall gymryd oriau, a gall gymryd wythnosau.[[sur]]",
    "Nid un planhigyn yw’r hyn y mae ar ei ôl byth. Awgrymodd bargyfreithiwr iddi mewn llys unwaith fod dant y llew yn tyfu ym mhobman, a dywedodd hithau wrtho nad yw.[[sur]] Ond y cwmni a gedwir sy’n cyfrif: hyn a hyn o fedw, tipyn o redyn, gronyn neu ddau o rywbeth nad oes ganddo hawl bod yno. Nid oes gan ddau le yn union yr un cymysgedd. Mae pob llecyn yn wahanol, meddai hi.[[times]] Gwyddai hynny ers dyddiau’r lawnt.",
    "Unwaith, merch ifanc oedd ar goll o’i chartref. Roedd paill bedw ar esgidiau dyn, a thros ddannedd ei fforch arddio i gyd. Dywedodd Wiltshire wrth yr heddlu am fynd ar hyd llwybr agored nes dod at hen fedw tal, ac am edrych mewn pant i ffwrdd o’r llwybr. Yno y cawsant hi. Ysgrifennodd y rhieni i ddiolch iddi am ddod â’u merch adref.[[sur]]",
    "Nid yw’n hawlio mwy nag y gall ei ddangos. Nid yw paill yn rhoi prawf sicr fod rhywun wedi bod mewn lle, meddai. Rhoi’r tebygolrwydd a wna, a dangos y ffordd.[[sur]] Galwyd hi gan yr amddiffyniad yn ogystal â’r erlyniad, a’r un wyddoniaeth sydd i’r ddau.[[prh]]",
    "## Yn Ôl yn y Cymoedd",
    "Aeth y gwaith â hi’n ôl i’w gwlad ei hun. Anfonodd yr heddlu amdani o Dredegar Newydd, dros y grib o’r lle y magwyd hi. Roedd rhywun wedi gweld mwg yn codi o’r rhedyn rhwng y ffordd a’r rheilffordd, a chafwyd hyd i gorff dyn yno.[[mun,ott]]",
    "Roedd dau ddyn wedi’u harestio. Edrychodd ar y paill ar eu hesgidiau, ac ar y paill o’r fan, ac roeddent yn cyfateb. Ond roedd rhywbeth o’i le ar y ddau. Gwyddai am y bryniau hynny ar hyd ei hoes, ac nid hyn a dyfai arnynt.[[mun]]",
    "Y lorïau a roddodd yr ateb iddi yn y diwedd. Deuent ar hyd y ffordd uwchben â llwythi o gompost o Loegr, a chodai gwybed bach o’r llwythi a chwythu dros y clawdd, a phaill a sborau o Loegr arnynt. Felly roedd gan yr un darn hwnnw o fryn yng Nghymru gymysgedd na cheid prin yn unman arall, ac roedd ar draed y ddau ddyn. Cyfaddefasant.[[mun]]",
    "Ger Pen-y-bont ar Ogwr, coeden oedd hi. Cafodd baill coeden cnau Ffrengig mewn tir gwlyb, mawnog, ac ar esgidiau’r rhai a ddrwgdybid hefyd. Nid oedd coeden o’r fath am filltiroedd. Aeth o gwmpas yn holi, nes i ffermwr gofio y bu un yno. Ef a’i torrodd i lawr ddeng mlynedd ar hugain ynghynt.[[mun]] Roedd y goeden wedi mynd a’i phaill yno o hyd, a’r dystiolaeth gydag ef.",
    "Dechreuodd ambell blismon ei galw’n wrach o Gymru. Nid yw’n malio rhyw lawer am hynny, ond bydd yn eu cywiro. Nid oes hud yn y peth, meddai wrthynt. Dadansoddi ydyw.[[mun]]",
    "## Soham",
    "Ym mis Awst 2002 aeth dwy ferch ddeg oed ar goll yn Soham yn Swydd Gaergrawnt, a bu Prydain gyfan yn chwilio amdanynt. Cafwyd hyd iddynt ar ôl tri diwrnod ar ddeg, mewn ffos wrth hen ffordd borthmyn.[[times]] Daethpwyd â Patricia Wiltshire i’r lle.",
    "Edrychodd ar y danadl poethion. Mae planhigyn a sathrwyd yn dechrau tyfu eto, a hynny ar ei gyflymder cyson ei hun, fel y gall rhywun sy’n adnabod danadl ddweud pa mor bell yn ôl y daeth y droed i lawr. Gallai ddweud ers pryd y bu’r merched yno. Gallai weld hefyd y ffordd y cerddodd dyn i mewn at y ffos, er na fedrai neb arall, a phan chwiliodd yr heddlu ar hyd ei llinell hi, cawsant flewyn o wallt un o’r merched ar frigyn.[[times,mun,inkl]]",
    "Aeth i’r Old Bailey a rhoi ei thystiolaeth. Mae hi ychydig dros bum troedfedd o daldra, ac mae’n dweud ei bod yn nerfus.[[times]] Eglurodd beth oedd ar esgidiau’r dyn ac ar ei gar: y feidiog lwyd o ben y lôn, y llyriad a’r briwlys. Bu yno, a mwy nag unwaith. Yn fuan ar ôl iddi hi a chydweithiwr siarad y newidiodd ei stori.[[times]]",
    "Nid yw’n sôn am y peth fel buddugoliaeth. Rydych yn gwneud eich gorau â’r dystiolaeth sydd gennych, meddai.[[times]]",
    "## Dysgu’r Lleill",
    "Ni all un person fynd at bob ffos. Yn y blynyddoedd ar ôl yr achos cyntaf hwnnw gweithiodd allan sut y dylid gwneud y peth: beth i’w godi, ym mha drefn, sut i gadw pridd y naill esgid rhag mynd ar y llall. Hi biau llawer o’r rheolau ar gyfer casglu tystiolaeth o’r fath ym Mhrydain.[[mac]]",
    "Sefydlodd radd meistr mewn archaeoleg fforensig yng Ngholeg y Brifysgol, Llundain, a’i dysgu am bum mlynedd. Darlithiodd i golegau’r heddlu, ac i fyfyrwyr yn Dundee, Bournemouth, Strathclyde a mannau eraill, ac ysgrifennodd ei dulliau er mwyn i eraill gael eu profi.[[mac]] Mae’n gymrawd o’r Gymdeithas Linneaidd, y Gymdeithas Fioleg Frenhinol a Chymdeithas Siartredig y Gwyddorau Fforensig.[[prh]]",
    "Mae ffyngau’n gadael sborau fel y mae planhigion yn gadael paill, ac mae’r rheini’n anos byth i’w hadnabod. Pan oedd ganddi un na fedrai ei enwi, gofynnodd i’r Athro David Hawksworth, a ŵyr gymaint am ffyngau â neb byw. Ef yw ei gŵr, a buont yn gweithio ar sawl achos gyda’i gilydd.[[times,did]]",
    "Yna daeth y llyfrau. Bu cyhoeddwyr yn gofyn ers blynyddoedd, a phan eisteddodd i lawr at y cyntaf, naw wythnos a gymerodd. Daeth allan yn 2019. Cyflwynodd ef i Vera May.[[sur]]",
    "## Wrth y Microsgop o Hyd",
    "Yn 2025, a hithau’n ddwy a phedwar ugain, aeth gohebydd o’r Times i’w gweld gartref yn Surrey. Roedd dau ficrosgop yn y stydi a llyfrau ar bridd a bacteria hyd y nenfwd. Cafodd de ganddi, a bara brith o’i gwaith ei hun. Roedd ei hacen, ysgrifennodd, mor gryf ag erioed.[[times]] Dywedodd nad oes ganddi fwriad rhoi’r gorau iddi.[[sur]]",
    "Cafodd Lauren Laverne hi ar Desert Island Discs, ar BBC Radio 4, a soniodd am y pentref a’r planhigion.[[did]]",
    "Stori Gymreig iawn ydyw, o edrych arni. Dyna’r plentyn galluog a gedwid gartref o’r ysgol â brest wan. Dyna’r fam-gu heb lythrennau ar ôl ei henw a wyddai ddefnydd pob deilen ar y bryn, a’r llyfrau a ddarllenwyd yn ddarnau wrth y tân. Dyna’r ysgol ramadeg, a’r trên i Lundain. Daeth cannoedd allan o’r cymoedd fel hyn a mynd ymlaen i ddysgu ac i iacháu. Aeth un ohonynt ymlaen i edrych ar y ddaear.",
    "Mae’r ddraenen wen yn dal i ddeilio ar y llethrau uwchlaw’r Coed-duon tua diwedd mis Mawrth, ac mae craf y geifr yn y mannau gwlyb wrth yr afon. Gellir dysgu plentyn i adnabod y ddau mewn un prynhawn. Y cwbl sydd ei angen yw rhywun i gerdded yn araf.",
])

STORY = dict(id="patricia-wiltshire", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-blackwood.html", "Blackwood", "Y Coed-duon"), ("town-rhyl.html", "Rhyl", "Y Rhyl")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Patricia Wiltshire learned her plants from her grandmother in the mining village of Cefn Fforest, near Blackwood. In 1994 the police asked her to look at the dust in a car. The story of the Welsh botanist who taught Britain’s detectives to read pollen.",
  sumCy="Gan ei mam-gu ym mhentref glofaol Cefn Fforest, ger y Coed-duon, y dysgodd Patricia Wiltshire am blanhigion. Yn 1994 gofynnodd yr heddlu iddi edrych ar y llwch mewn car. Hanes y fotanegydd o Gymru a ddysgodd dditectifs Prydain i ddarllen paill.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"patricia-wiltshire": dict(cy_slug="patricia-wiltshire", picture="c:Blackwood from the air.jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "David Collins", "At 82, Professor Patricia Wiltshire is the world’s leading ‘forensic ecologist’", "The Times, printed in the New Zealand Herald, 2025",
       "Her childhood, her schooling and her cases.", "Ei phlentyndod, ei haddysg a’i hachosion.", _NZ),
      (_O, "BBC News Mundo", "How pollen is a tool for solving crimes", "El Universal, 27 January 2020 (in Spanish)",
       "Vera May Tiley, and the two cases in south Wales.", "Vera May Tiley, a’r ddau achos yn ne Cymru.", _MUN),
      (_O, "Bob McDonald", "Tales of a forensic ecologist", "CBC Radio, Quirks & Quarks, December 2019",
       "The first case, in her own words.", "Yr achos cyntaf, yn ei geiriau ei hun.", _CBC),
      (_O, "Amanda Riley-Jones", "The Plant Detective", "Essential Surrey, 2019",
       "How the work is done.", "Sut y gwneir y gwaith.", _SUR),
      (_O, "The Macaulay Institute", "Patricia Wiltshire", "Aberdeen, archived staff page",
       "Her teaching and her papers.", "Ei dysgu a’i phapurau.", _MAC),
      (_O, "BBC Radio 4", "Desert Island Discs: Professor Patricia Wiltshire", "programme notes",
       "Cefn Fforest and King’s College.", "Cefn Fforest a Choleg y Brenin.", _DID),
      (_W, "Patricia Wiltshire", "Traces: The Memoir of a Forensic Scientist and Criminal Investigator", "Blink, London, 2019",
       "Her own account.", "Ei hanes ganddi hi ei hun.", None),
    ])}
