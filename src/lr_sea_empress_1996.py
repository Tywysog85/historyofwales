"""The Sea Empress oil spill, Milford Haven, 15 February 1996: a long read (story-sea-empress-oil-spill-1996.html,
/en/long-reads/sea-empress-oil-spill-1996, /cy/erthyglau/y-sea-empress-1996).

Every source cited here was opened and read; no Wikipedia, no archive copies. ITV Wales did not answer and Marine Link gave an error: not used.
Oil lost: 71,800 tonnes (the inspectors, 1997), about 72,000 (the environment committee, 1998): the page says about 72,000.
First night: 2,500 tonnes (the inspectors); ministers said 2,000, a member of Parliament less. The CMS note of August 1999 prints 7,200 tonnes for the week: a slip.
Coast oiled: 124 miles from the committee’s metric figure, 120 miles (Natural Resources Wales). Fishing closed over 811 square miles, from its metric figure of 2,100.
Birds: about 7,000 collected (6,935 of 28 species by 1 June 1996); the 25,000 in the CMS note is an estimate of all deaths and is left out.
The ship’s time is GMT. The pilot, the harbour master and the master are not named: living people, and the case is about the port.
"""
from lrkit import SA2, fig, sources

BY3_ = ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0/")
_O, _B, _W = "p", "b", "w"
_src, _own = sources("se-")

_MAIB = "https://www.gov.uk/maib-reports/grounding-of-oil-tanker-sea-empress-in-the-approaches-to-milford-haven-wales-and-the-subsequent-salvage-operation"
_SEEEC = "https://www.vliz.be/imisdocs/publications/390801.pdf"
_ITOPF = "https://www.itopf.org/fileadmin/uploads/itopf/data/Documents/Papers/seaemp.pdf"
_PARR = "https://typeset.io/pdf/the-impact-of-the-sea-empress-oil-spill-on-birds-of-the-2267zhb6yb.pdf"
_H = "https://api.parliament.uk/historic-hansard/"
_H19 = _H + "commons/1996/feb/19/oil-tanker-milford-haven"
_H11 = _H + "commons/1996/mar/11/oil-pollution-1"
_H97 = _H + "written-answers/1997/jul/16/sea-empress-incident"
_NRW = "https://www.naturalresourceswales.gov.uk/about-us/news-and-blogs/blogs/30-years-on-remembering-the-sea-empress-disaster/?lang=en"
_RSPCA = "https://www.cambrian-news.co.uk/news/rspca-looks-back-at-the-sea-empress-oil-tanker-disaster-30-years-on-877653"
_BEN = "https://www.rmg.co.uk/stories/ocean/remembering-sea-empress-oil-spill"
_RMG = "https://www.rmg.co.uk/stories/ocean/sea-empress-oil-spill-30-years-on"
_CMS = "https://cms.law/en/gbr/legal-updates/sea-empress-prosecution-the-case-against-the-milford-haven-port-authority"
_CMS2 = "https://cms.law/en/gbr/legal-updates/r-v-milford-haven-port-authority-15-january-1999-crown-court"
_APP = "https://documentservices.iopcfunds.org/wp-content/uploads/sites/2/2018/09/71FUND_EXC.63_5_Add.1.pdf"
_IOPC = "https://iopcfunds.org/news/thirty-years-since-the-sea-empress-incident/"

FIGS = {
    "se-milford": fig("Milford Haven town - geograph.org.uk - 3558574.jpg", "Jonathan Billinger", SA2,
        "Milford Haven from the water. The Sea Empress was on her way in to this harbour with 130,000 tonnes of oil",
        "Aberdaugleddau o’r dŵr. Ar ei ffordd i mewn i’r harbwr hwn yr oedd y Sea Empress, gyda 130,000 o dunelli o olew", 800, 451),
    "se-tenby": fig("The harbour, Tenby - geograph.org.uk - 1016019.jpg", "Humphrey Bolton", SA2,
        "The harbour at Tenby. In February 1996 the oil came in to Tenby’s North Beach",
        "Yr harbwr yn Ninbych-y-pysgod. Ym mis Chwefror 1996 daeth yr olew i mewn i Draeth y Gogledd yn y dref", 640, 480),
    "se-marloes": fig("Marloes peninsula, Pembrokeshire coast, Wales, UK.JPG", "Donar Reiskoffer", BY3_,
        "The Marloes peninsula. The people who came to help the birds were given beds in the youth hostel at Marloes",
        "Penrhyn Marloes. Cafodd y bobl a ddaeth i helpu’r adar welyau yn yr hostel ieuenctid ym Marloes", 750, 1000),
}

CITES = dict([
    _src("maib", "Marine Accident Investigation Branch, 1997", "Y Gangen Ymchwilio i Ddamweiniau Morol, 1997", "Report into the grounding and subsequent salvage of the tanker Sea Empress at Milford Haven between 15 and 21 February 1996", "Marine Accident Investigation Branch, The Stationery Office, 1997", "Y Gangen Ymchwilio i Ddamweiniau Morol, The Stationery Office, 1997",
         "The six days hour by hour, and the inspectors’ findings.", "Y chwe diwrnod awr wrth awr, a chasgliadau’r arolygwyr.", _MAIB),
    _src("seeec", "Environment committee report, 1998", "Adroddiad y pwyllgor amgylcheddol, 1998", "The Environmental Impact of the Sea Empress Oil Spill", "Final report of the Sea Empress Environmental Evaluation Committee, The Stationery Office, 1998", "Adroddiad terfynol Pwyllgor Gwerthuso Amgylcheddol y Sea Empress, The Stationery Office, 1998",
         "Where the oil went, the clean-up, the birds and the rock pools.", "I ble yr aeth yr olew, y glanhau, yr adar a’r pyllau glan môr.", _SEEEC),
    _src("edwards", "Edwards and White, 1999", "Edwards a White, 1999", "The Sea Empress Oil Spill: Environmental Impact and Recovery", "Ron Edwards and Ian White, International Tanker Owners Pollution Federation, 1999", "Ron Edwards ac Ian White, International Tanker Owners Pollution Federation, 1999",
         "The committee’s chairman, three years on.", "Cadeirydd y pwyllgor, dair blynedd wedyn.", _ITOPF),
    _src("parr", "Parr, Haycock and Smith, 1997", "Parr, Haycock a Smith, 1997", "The Impact of the Sea Empress Oil Spill on Birds of the Pembrokeshire Coast and Islands", "Stephen J. Parr, Robert J. Haycock and Malcolm E. Smith, Countryside Council for Wales, 1997", "Stephen J. Parr, Robert J. Haycock a Malcolm E. Smith, Cyngor Cefn Gwlad Cymru, 1997",
         "The count of the birds, species by species.", "Cyfrif yr adar, rhywogaeth wrth rywogaeth.", _PARR),
    _src("young", "Hansard, 19 February 1996", "Hansard, 19 Chwefror 1996", "Oil Tanker (Milford Haven)", "House of Commons, vol 272 cc33-40", "Tŷ’r Cyffredin, cyf. 272 cc33-40",
         "The Transport Secretary’s statement while the ship was on the rocks.", "Datganiad yr Ysgrifennydd Trafnidiaeth a’r llong ar y creigiau.", _H19),
    _src("march", "Hansard, 11 March 1996", "Hansard, 11 Mawrth 1996", "Oil Pollution", "House of Commons, vol 273 cc638-40", "Tŷ’r Cyffredin, cyf. 273 cc638-40",
         "The birds and the seals of Skomer.", "Adar a morloi Sgomer.", _H11),
    _src("prescott", "Hansard, 16 July 1997", "Hansard, 16 Gorffennaf 1997", "Sea Empress Incident", "House of Commons, vol 298 cc225-6W", "Tŷ’r Cyffredin, cyf. 298 cc225-6W",
         "The report published, and Lord Donaldson asked to look at salvage.", "Cyhoeddi’r adroddiad, a gofyn i’r Arglwydd Donaldson edrych ar achub llongau.", _H97),
    _src("nrw", "Natural Resources Wales, 2026", "Cyfoeth Naturiol Cymru, 2026", "30 years on: remembering the Sea Empress disaster", "Natural Resources Wales, 12 February 2026", "Cyfoeth Naturiol Cymru, 12 Chwefror 2026",
         "The memories of the staff who were there.", "Atgofion y staff a oedd yno.", _NRW),
    _src("rspca", "Cambrian News, 2026", "Cambrian News, 2026", "RSPCA looks back at the Sea Empress oil tanker disaster 30 years on", "Cambrian News, February 2026", "Cambrian News, Chwefror 2026",
         "The bird hospital in Milford Haven and its volunteers.", "Yr ysbyty adar yn Aberdaugleddau a’i wirfoddolwyr.", _RSPCA),
    _src("benson", "Royal Museums Greenwich, Cliff Benson", "Amgueddfeydd Brenhinol Greenwich, Cliff Benson", "I never want to see something like that again", "James Gill, Royal Museums Greenwich, 2026", "James Gill, Amgueddfeydd Brenhinol Greenwich, 2026",
         "The volunteers at Marloes, and what came of them.", "Y gwirfoddolwyr ym Marloes, a’r hyn a ddaeth ohonynt.", _BEN),
    _src("hull", "Royal Museums Greenwich, 30 years on", "Amgueddfeydd Brenhinol Greenwich, 30 mlynedd wedyn", "Sea Empress oil spill: 30 years on", "Royal Museums Greenwich, 2026", "Amgueddfeydd Brenhinol Greenwich, 2026",
         "The piece of the hull, and the post created in 1999.", "Y darn o’r llong, a’r swydd a grëwyd yn 1999.", _RMG),
    _src("castle", "CMS, April 1999", "CMS, Ebrill 1999", "Sea Empress Prosecution: the case against the Milford Haven Port Authority", "Pamela Castle, CMS, 1 April 1999", "Pamela Castle, CMS, 1 Ebrill 1999",
         "The judge’s reasons, and what the spill cost.", "Rhesymau’r barnwr, a chost y gollyngiad.", _CMS),
    _src("court", "CMS, August 1999", "CMS, Awst 1999", "R v Milford Haven Port Authority (15 January 1999) Crown Court", "CMS, 16 August 1999, from an Environment Agency news release", "CMS, 16 Awst 1999, o ddatganiad gan Asiantaeth yr Amgylchedd",
         "The plea, the fine, and the new rules for pilots.", "Y ple, y ddirwy, a’r rheolau newydd i beilotiaid.", _CMS2),
    _src("appeal", "Oil Pollution Compensation Fund, March 2000", "Y Gronfa Iawndal Llygredd Olew, Mawrth 2000", "Sea Empress: note by the Director", "International Oil Pollution Compensation Fund 1971, 29 March 2000", "Cronfa Ryngwladol Iawndal Llygredd Olew 1971, 29 Mawrth 2000",
         "The Court of Appeal’s judgment of 16 March 2000.", "Dyfarniad y Llys Apêl ar 16 Mawrth 2000.", _APP),
    _src("fund", "Oil Pollution Compensation Funds, 2026", "Y Cronfeydd Iawndal Llygredd Olew, 2026", "Thirty years since the Sea Empress incident", "International Oil Pollution Compensation Funds, February 2026", "Cronfeydd Rhyngwladol Iawndal Llygredd Olew, Chwefror 2026",
         "The claims, and what was paid.", "Yr hawliadau, a’r hyn a dalwyd.", _IOPC),
])

TITLE = "The Sea Empress, 1996: The Week the Oil Came to Pembrokeshire"
TITLE_CY = "Y Sea Empress, 1996: Yr Wythnos y Daeth yr Olew i Sir Benfro"

P_EN = _own([
    "The ship gave a shudder. From the deck below came the sound of something being forced out under pressure, and then there was a strong smell of oil.[[maib]]",
    "It was seven minutes past eight in the evening, on Thursday 15 February 1996. The Sea Empress had touched the rocks at the mouth of Milford Haven, with 130,018 tonnes of crude oil on board.[[maib]] By the time she was got off, six days later, about 72,000 tonnes of it had gone into the sea.[[maib,edwards]]",
    "|| Date | 15 to 21 February 1996",
    "|| Place | First grounding off Middle Channel Rocks at the entrance to Milford Haven. Later grounding off St Ann’s Head.",
    "|| Oil lost | About 72,000 tonnes",
    "|| Coast oiled | About 120 miles",
    "|| Birds picked up | About 7,000",
    "|| Beaches clean | By Easter, for the visitors",
    "## The Deep Harbour",
    "Milford Haven is one of the few ports in Britain where the very largest tankers can come in with a full load.[[maib]] It has been an oil port since the 1950s, when it was chosen for its deep water.[[seeec,maib]] It also lies in the middle of a national park, the only one in Britain made for its coast. There were thirty-five protected sites in the country round about, and a marine reserve at Skomer, which was one of only three.[[edwards]]",
    "!! se-milford",
    "The Sea Empress was three years old, and three hundred yards long. She had been built in Spain, and she was registered in Liberia and managed from Glasgow. There were twenty-seven in her crew, all of them Russians.[[maib]] She had filled her tanks in the Firth of Forth on 13 February and had come round by the English Channel, with oil for the Texaco refinery.[[maib,seeec]]",
    "It was a clear night with a fresh wind. The harbour’s pilot came aboard at twenty to eight, four miles out. He was to take her in by the West Channel, which is the deep one, and not much more than four hundred yards wide between the buoys.[[maib]] The tide runs across the entrance there. It carried the ship to the east. The pilot saw it from the lights on the shore and ordered a turn, but by then she was too close to the Middle Channel Rocks.[[maib]]",
    "She went on for eight minutes, with both her anchors let go, before she stopped. Her starboard side was torn open, and she was leaning over so far that part of the deck was under water. The four harbour tugs that had been waiting for her came at full speed, in case the crew had to be taken off. The master looked at the state of the ship and decided that they would stay.[[maib]]",
    "## Six Days on the Rocks",
    "It could have ended there. About 2,500 tonnes of oil had been lost, and nobody was hurt.[[maib]] In the small hours of the Friday the tugs moved her into deeper water, in a wide part of the channel that they call the pool, and there she was held. The plan was to bring another tanker alongside, pump some of the oil across, and take the Sea Empress in to a jetty when she was lighter.[[maib]]",
    "But a gale was coming. So on the Saturday afternoon seven tugs turned her round to face it.[[maib]] The work was done by four. An hour later the tide began to run out, and it took hold of her. The tow ropes parted. She was carried across the channel with the tugs still pulling, and at about six o’clock she went aground beneath St Ann’s Head.[[maib]]",
    "There were fifty-four people aboard, and helicopters began to lift them off. By midnight it was blowing a full gale, and in the night the wind rose to nearly seventy miles an hour. The ship started to make noises like a hull that was breaking. The last fourteen were taken up at twenty to five in the morning, in the dark. Soon after six her lights were seen to go out.[[maib]]",
    "For three days more the sea had her. She floated off, and drifted over to the other side, and struck. She floated, and came back to St Ann’s Head, and struck again.[[maib]] The men went out to her each day and had to leave her each night. Every low tide let out more oil, and the worst was on the Monday.[[seeec]] A crowd of television cameras stood on the cliff above and showed it to the world.[[edwards]]",
    "On the Tuesday eight tugs could not shift her. The hull was so slippery with oil that those that were pushing skidded along her side. On the Wednesday there were thirteen. They pumped air into the broken tanks, to make her float higher, and at six in the evening she came away from the rocks. Before ten she was tied up at the Herbrandston jetty, inside the haven.[[maib]] No life had been lost.[[maib]]",
    "## The Oil Comes to Tenby",
    "The wind helped. It seldom blows from the north on that coast in February, but for most of that week it did, and it carried the greater part of the oil out to sea. About forty per cent went into the air. Aeroplanes sprayed the slicks to break them up. In the end between five and seven tonnes in every hundred came ashore.[[edwards]]",
    "That was enough. It was spread over 120 miles of coast, and it had mixed with sea water until there was three times as much of it.[[edwards,nrw]] West Angle Bay, across the water from St Ann’s Head, was one of the first places to be covered.[[seeec]] The shore from there to Linney Head was among the worst, and so were the south side of the haven and the western end of Carmarthen Bay.[[seeec]]",
    "You could smell it before you saw it. Jamie Bevan’s work was to walk the beaches and record where the oil had got to, and he remembered the smell as the first thing that hit him in Pembrokeshire.[[nrw]] Lyn Richards was on the North Beach at Tenby on the morning when it came in, thick and black. ‘Residents were standing there in tears,’ he said.[[nrw]]",
    "!! se-tenby",
    "## The Scoters",
    "Every winter a black sea duck called the common scoter comes to Carmarthen Bay in thousands. There is no better place for it in Britain. There were about eight thousand of them on the water when the oil arrived on 22 February.[[edwards]]",
    "Cliff Benson of Fishguard was a volunteer with the Dyfed Wildlife Trust. The telephone rang, and he was asked if he could get to Pendine. He found the sea there thick with oil, and hundreds and hundreds of scoters in the middle of it. People were bringing them in, in their ordinary clothes, with the oil all over them. A vet was at work by the pub at the top of the beach.[[benson]] ‘I don’t ever want to see anything like that again,’ he said.[[benson]]",
    "He was ready for it, as far as anybody could be. He and his partner had been round the supermarkets for empty wine boxes, which are the right size for a bird, and had got the ends of the paper rolls from the local newspaper to line them. The Youth Hostels Association let him have the hostel at Marloes. It was being painted at the time, and the paint got on everybody’s clothes. Students came, and old people, and people from France and Germany, until there were fifty or sixty.[[benson]]",
    "!! se-marloes",
    "The RSPCA had opened a bird hospital in an old industrial unit at Steynton, on the edge of Milford Haven. On 27 February more than 750 birds were brought there in one day.[[seeec,rspca]] More than four thousand people got in touch to offer help.[[seeec]] One of them did nothing all day but chop sprats into small pieces for the birds, and he had come from Germany. One was a military man who kept stores for his living. He saw the heaps of equipment, and put them in order, and made a list. ‘Those volunteers were like gold dust,’ said one of the inspectors.[[rspca]]",
    "It takes half an hour or more to wash one bird, with hot water and washing-up liquid.[[seeec]] About seven thousand were picked up, of twenty-eight different kinds. Two out of every three were scoters, and most of the rest were guillemots.[[edwards,parr]] Half of the seven thousand were still living, and most of those were cleaned and let go.[[edwards]] Most of the guillemots did not live long after that. But some of the birds from Marloes had rings put on their legs, and a few were seen again three, four and five years later.[[edwards,benson]]",
    "The great colonies on Skomer, Skokholm and Grassholm had the best of the luck. It was February. The puffins and the shearwaters were still away at sea, and had not come home to nest.[[seeec,benson]] About eighty of the seals on Skomer had oil on them, but only three to five of them badly.[[march]]",
    "## Pebble by Pebble",
    "While the ship was still on the rocks there were more than 150 people cleaning the beaches.[[young]] Before long there were about a thousand.[[edwards]] Farmers came with their tractors and slurry tankers. Climbers were let down the cliffs on ropes, to coves that could not be reached in any other way. There were beaches where the stones were cleaned one at a time.[[nrw]] And the next tide would come in and make everything black again.[[nrw]]",
    "On Caldey Island they filled sandbags with oily sand and carried them over the dunes to a boat. ‘Two days of that nearly killed me,’ said Alan Waters, who was nine weeks at the work. They had races to see who could carry the most.[[nrw]] The Women’s Royal Voluntary Service parked a van outside the control room in Milford Haven, and gave out free burgers. When local people started to join the queue, they took to carrying tea and sandwiches in to the workers.[[nrw]]",
    "Easter was coming, and there are many in Pembrokeshire who live by their visitors. In six weeks the main beaches were clean.[[edwards]] The visitors came back, and the summer was not nearly as bad as people had feared.[[edwards]] The fishermen had a longer wait. They had stopped of their own accord, and then the Government closed 800 square miles of sea. Fin fish could be caught again in about three months, and crabs and lobsters in eight.[[edwards]]",
    "Some of the clean-up went on for eighteen months.[[edwards]] There were people who had been fifteen months in the same control room. On their last day somebody from the National Trust brought a cake, and it was in the shape of an oil tanker.[[nrw]]",
    "## The Starfish of West Angle",
    "There is a small, dark cushion starfish that lives in the rock pools of West Angle Bay. It is rare, and it was from the pools of that one bay that science first described it. There had been about 150. After the oil there were thirteen.[[seeec,edwards]]",
    "They were a long way apart, and a starfish hardly moves about. It was thought that they could not breed alone. In June 1997 only five were found, and every one of the five had eggs. It appears that it can manage by itself after all. They were beginning again.[[edwards]]",
    "It was the same all along the shore. On the worst rocks the limpets had died, and with no limpets to graze them the rocks went bright green with weed. Then the young limpets settled, and ate it, and there were soon as many as four hundred to the square metre.[[edwards]] In the Burry Inlet, where the cockles are, the catch of 1997 was the best since the records began.[[edwards]] The scoters were slower. The next winter there were only 4,300 in Carmarthen Bay at the most, and 6,700 the winter after.[[edwards]] But when ten years had gone by the people who had been counting could find very little lasting harm.[[nrw]]",
    "## Who Would Answer for It",
    "The inspectors of marine accidents spoke to about a hundred people, and their report came out in July 1997.[[maib,prescott]] The pilot had made a mistake, it said, but he had not been given enough training or experience with large tankers. As for the six days, the tugs had not been powerful enough, and nobody had fully understood the tides in the pool.[[maib]] The Government asked Lord Donaldson, who had already written a report on safer ships, to look at how a ship in trouble is saved.[[young,prescott]] What came of it was a new post, in 1999. The Secretary of State’s Representative for Maritime Salvage and Intervention can direct salvage operations and intervene when safety or pollution risks require it.[[hull]]",
    "The Milford Haven Port Authority was taken to court. At Cardiff in January 1999 it pleaded guilty to causing pollution, and it was fined £4 million, with £825,000 in costs. No fine for polluting water had ever been so large.[[court]] The judge said that the port made ships take its pilots, and so it had to train them to the highest standard.[[court]] The port changed its rules for pilots and for large ships. In March 2000 the Court of Appeal took account of that, and of the guilty plea, and of the work that depended on the port, and brought the fine down to £750,000.[[court,appeal]]",
    "The clean-up had cost at least £60 million.[[castle]] There is an international fund for such days, and the ship’s insurers paid as well. Between them they paid £36.8 million, to about eight hundred of those who had claimed.[[fund]]",
    "## What Was Left",
    "The Sea Empress went to Belfast to be mended. She was turned round in the haven on 27 March, and a last pool of oil that had been trapped underneath her came out as she moved.[[seeec]] A piece of her hull is in the National Maritime Museum at Greenwich.[[hull]]",
    "Cliff Benson could not leave it there. So many had come to help, and had learned so much, and then had gone home and taken it with them. He started a charity, Sea Trust Wales, so that there would always be people in Pembrokeshire who knew. It counts the porpoises, teaches the children, and collects old nets from the harbours to be made into something new.[[benson]]",
    "‘We saved a few birds at the end of the day,’ he said.[[benson]] The seabirds of the islands grew in number again, and in a few years most of the coast was as it had been.[[nrw]] In West Angle Bay, where the oil had come in on the first day, there had been thirteen small dark starfish left in the pools. In June 1998 they were counted again, and there were forty-five.[[seeec,edwards]]",
    "-> town-milford-haven.html | Milford Haven and its story",
    "-> story-lifeboat-rescues.html | The lifeboats of Wales",
])

P_CY = _own([
    "Rhoddodd y llong gryndod. O’r dec oddi tanodd daeth sŵn rhywbeth yn cael ei wthio allan dan bwysau, ac yna roedd arogl olew cryf.[[maib]]",
    "Saith munud wedi wyth yr hwyr oedd hi, nos Iau 15 Chwefror 1996. Roedd y Sea Empress wedi cyffwrdd â’r creigiau yng ngheg Aberdaugleddau, a 130,018 o dunelli o olew crai ar ei bwrdd.[[maib]] Erbyn ei chael yn rhydd, chwe diwrnod wedyn, roedd tua 72,000 o dunelli ohono wedi mynd i’r môr.[[maib,edwards]]",
    "|| Dyddiad | 15 hyd 21 Chwefror 1996",
    "|| Lle | Aeth ar y creigiau gyntaf oddi ar Middle Channel Rocks wrth fynedfa Aberdaugleddau. Aeth ar y creigiau eto oddi ar St Ann’s Head.",
    "|| Yr olew a gollwyd | Tua 72,000 o dunelli",
    "|| Yr arfordir a faeddwyd | Tua 120 milltir",
    "|| Yr adar a godwyd | Tua 7,000",
    "|| Y traethau’n lân | Erbyn y Pasg, i’r ymwelwyr",
    "## Yr Harbwr Dwfn",
    "Mae Aberdaugleddau yn un o’r ychydig borthladdoedd ym Mhrydain lle gall y tanceri mwyaf oll ddod i mewn dan lwyth llawn.[[maib]] Mae’n borthladd olew ers y 1950au, pan ddewiswyd ef am ei ddŵr dwfn.[[seeec,maib]] Mae hefyd yng nghanol parc cenedlaethol, yr unig un ym Mhrydain a grëwyd er mwyn ei arfordir. Roedd tri deg pump o safleoedd gwarchodedig yn y wlad o gwmpas, a gwarchodfa forol yn Sgomer, a oedd yn un o dair yn unig.[[edwards]]",
    "!! se-milford",
    "Tair oed oedd y Sea Empress, a thri chanllath o hyd. Yn Sbaen yr adeiladwyd hi, ac roedd wedi’i chofrestru yn Liberia ac yn cael ei rheoli o Glasgow. Roedd dau ddeg saith yn ei chriw, pob un yn Rwsiad.[[maib]] Roedd wedi llenwi ei thanciau yn aber afon Forth ar 13 Chwefror a dod o gwmpas drwy’r Sianel, gydag olew i burfa Texaco.[[maib,seeec]]",
    "Noson glir oedd hi, a gwynt ffres. Daeth peilot yr harbwr ar y bwrdd am ugain munud i wyth, bedair milltir allan. Ei waith oedd mynd â hi i mewn drwy Sianel y Gorllewin, yr un ddofn, nad yw fawr mwy na phedwar canllath o led rhwng y bwiau.[[maib]] Mae’r llanw’n rhedeg ar draws y fynedfa yno. Cariodd y llong tua’r dwyrain. Gwelodd y peilot hynny oddi wrth y goleuadau ar y lan a gorchymyn troi, ond erbyn hynny roedd hi’n rhy agos i’r Middle Channel Rocks.[[maib]]",
    "Aeth yn ei blaen am wyth munud, a’i dwy angor wedi’u gollwng, cyn stopio. Roedd ei hochr dde wedi’i rhwygo’n agored, ac roedd yn gwyro cymaint nes bod rhan o’r dec dan ddŵr. Daeth y pedwar tynfad a fu’n disgwyl amdani ar eu cyflymder llawn, rhag ofn y byddai’n rhaid tynnu’r criw oddi arni. Edrychodd y capten ar gyflwr y llong a phenderfynu yr arhosent.[[maib]]",
    "## Chwe Diwrnod ar y Creigiau",
    "Gallai fod wedi gorffen yno. Roedd tua 2,500 o dunelli o olew wedi’u colli, ac nid oedd neb wedi’i anafu.[[maib]] Yn oriau mân y dydd Gwener symudodd y tynfadau hi i ddŵr dyfnach, mewn rhan lydan o’r sianel a elwir yn bwll, ac yno y daliwyd hi. Y bwriad oedd dod â thancer arall wrth ei hochr, pwmpio peth o’r olew drosodd, a mynd â’r Sea Empress i mewn at lanfa pan fyddai’n ysgafnach.[[maib]]",
    "Ond roedd storm ar ei ffordd. Felly brynhawn Sadwrn trodd saith tynfad hi i’w hwynebu.[[maib]] Roedd y gwaith wedi’i wneud erbyn pedwar. Awr yn ddiweddarach dechreuodd y llanw redeg allan, a gafaelodd ynddi. Torrodd y rhaffau tynnu. Cariwyd hi ar draws y sianel a’r tynfadau’n dal i dynnu, ac am tua chwech o’r gloch aeth i’r lan dan St Ann’s Head.[[maib]]",
    "Roedd pum deg pedwar o bobl ar y bwrdd, a dechreuodd hofrenyddion eu codi oddi arni. Erbyn hanner nos roedd yn chwythu’n storm, ac yn y nos cododd y gwynt i bron saith deg milltir yr awr. Dechreuodd y llong wneud synau fel corff llong yn torri. Codwyd y pedwar ar ddeg olaf am ugain munud i bump y bore, yn y tywyllwch. Yn fuan wedi chwech gwelwyd ei goleuadau’n diffodd.[[maib]]",
    "Am dridiau eto y môr oedd piau hi. Nofiodd yn rhydd, a drifftio drosodd i’r ochr arall, a tharo. Nofiodd, a dod yn ôl i St Ann’s Head, a tharo eto.[[maib]] Âi’r dynion allan ati bob dydd a gorfod ei gadael bob nos. Gollyngai pob trai ragor o olew, ac ar y dydd Llun y bu’r gwaethaf.[[seeec]] Safai tyrfa o gamerâu teledu ar y clogwyn uwchben a’i ddangos i’r byd.[[edwards]]",
    "Ar y dydd Mawrth ni allai wyth tynfad ei symud. Roedd corff y llong mor llithrig gan olew nes bod y rhai a oedd yn gwthio yn sglefrio ar hyd ei hochr. Ar y dydd Mercher roedd tri ar ddeg. Pwmpiwyd awyr i’r tanciau drylliedig, i wneud iddi nofio’n uwch, ac am chwech yr hwyr daeth yn rhydd o’r creigiau. Cyn deg roedd wedi’i chlymu wrth lanfa Herbrandston, y tu mewn i’r hafan.[[maib]] Ni chollwyd yr un bywyd.[[maib]]",
    "## Yr Olew’n Dod i Ddinbych-y-pysgod",
    "Bu’r gwynt o gymorth. Anaml y mae’n chwythu o’r gogledd ar yr arfordir hwnnw ym mis Chwefror, ond dyna a wnaeth am y rhan fwyaf o’r wythnos honno, a chariodd y rhan fwyaf o’r olew allan i’r môr. Aeth tua deugain y cant i’r awyr. Bu awyrennau’n chwistrellu’r haenau o olew i’w chwalu. Yn y diwedd daeth rhwng pump a saith tunnell o bob cant i’r lan.[[edwards]]",
    "Roedd hynny’n ddigon. Roedd wedi’i daenu dros 120 milltir o arfordir, ac wedi cymysgu â dŵr y môr nes bod tair gwaith cymaint ohono.[[edwards,nrw]] West Angle Bay, dros y dŵr i St Ann’s Head, oedd un o’r lleoedd cyntaf i gael ei orchuddio.[[seeec]] Roedd y lan oddi yno i Linney Head ymhlith y gwaethaf, ac felly hefyd ochr ddeheuol yr hafan a phen gorllewinol Bae Caerfyrddin.[[seeec]]",
    "Gellid ei arogli cyn ei weld. Gwaith Jamie Bevan oedd cerdded y traethau a chofnodi i ble y cyrhaeddodd yr olew, a’r arogl a gofiai fel y peth cyntaf a’i trawodd yn Sir Benfro.[[nrw]] Roedd Lyn Richards ar Draeth y Gogledd yn Ninbych-y-pysgod y bore y daeth i mewn, yn drwchus ac yn ddu. Roedd y trigolion yn sefyll yno yn eu dagrau, meddai.[[nrw]]",
    "!! se-tenby",
    "## Y Môr-hwyaid Duon",
    "Bob gaeaf daw hwyaden fôr ddu, y fôr-hwyaden ddu, i Fae Caerfyrddin yn ei miloedd. Nid oes gwell lle iddi ym Mhrydain. Roedd tua wyth mil ohonynt ar y dŵr pan gyrhaeddodd yr olew ar 22 Chwefror.[[edwards]]",
    "Gwirfoddolwr gydag Ymddiriedolaeth Natur Dyfed oedd Cliff Benson o Abergwaun. Canodd y ffôn, a gofynnwyd iddo a allai gyrraedd Pentywyn. Cafodd y môr yno’n dew gan olew, a channoedd ar gannoedd o fôr-hwyaid duon yn ei ganol. Roedd pobl yn dod â nhw i mewn, yn eu dillad bob dydd, a’r olew drostynt i gyd. Roedd milfeddyg wrthi’n gweithio ger y dafarn ar ben y traeth.[[benson]] Nid oedd am weld dim byd fel hynny byth eto, meddai.[[benson]]",
    "Roedd yn barod amdano, hyd y gallai neb fod. Bu ef a’i bartner o gwmpas yr archfarchnadoedd yn chwilio am focsys gwin gwag, sydd o’r maint iawn i aderyn, ac roeddent wedi cael pennau’r rholiau papur gan y papur newydd lleol i’w leinio. Cafodd fenthyg yr hostel ym Marloes gan y Gymdeithas Hostelau Ieuenctid. Roedd yn cael ei pheintio ar y pryd, ac aeth y paent ar ddillad pawb. Daeth myfyrwyr, a hen bobl, a phobl o Ffrainc a’r Almaen, nes bod hanner cant neu drigain yno.[[benson]]",
    "!! se-marloes",
    "Roedd yr RSPCA wedi agor ysbyty adar mewn hen uned ddiwydiannol yn Steynton, ar gyrion Aberdaugleddau. Ar 27 Chwefror daethpwyd â mwy na 750 o adar yno mewn un diwrnod.[[seeec,rspca]] Cysylltodd mwy na phedair mil o bobl i gynnig help.[[seeec]] Ni wnâi un ohonynt ddim drwy’r dydd ond torri corbenwaig yn ddarnau mân i’r adar, ac o’r Almaen y daethai. Dyn milwrol a gadwai stôr wrth ei alwedigaeth oedd un arall. Gwelodd y pentyrrau o offer, a’u rhoi mewn trefn, a gwneud rhestr. Roedd y gwirfoddolwyr hynny fel llwch aur, meddai un o’r arolygwyr.[[rspca]]",
    "Mae’n cymryd hanner awr neu fwy i olchi un aderyn, gyda dŵr poeth a hylif golchi llestri.[[seeec]] Codwyd tua saith mil, o ddau ddeg wyth o wahanol fathau. Môr-hwyaid duon oedd dau o bob tri, a gwylogod oedd y rhan fwyaf o’r gweddill.[[edwards,parr]] Roedd hanner y saith mil yn dal yn fyw, a glanhawyd y rhan fwyaf o’r rheini a’u gollwng yn rhydd.[[edwards]] Ni fu’r rhan fwyaf o’r gwylogod fyw’n hir wedyn. Ond rhoddwyd modrwyau ar goesau rhai o adar Marloes, a gwelwyd ambell un eto ymhen tair, pedair a phum mlynedd.[[edwards,benson]]",
    "Y nythfeydd mawr ar Sgomer, Sgogwm a Gwales a gafodd y lwc orau. Mis Chwefror oedd hi. Roedd y palod ac adar drycin Manaw yn dal i ffwrdd ar y môr, heb ddod adref i nythu.[[seeec,benson]] Roedd olew ar tua phedwar ugain o forloi Sgomer, ond dim ond ar dri i bump ohonynt yn ddrwg.[[march]]",
    "## Fesul Carreg",
    "A’r llong yn dal ar y creigiau roedd mwy na 150 o bobl yn glanhau’r traethau.[[young]] Cyn hir roedd tua mil.[[edwards]] Daeth ffermwyr â’u tractorau a’u tanceri slyri. Gollyngwyd dringwyr i lawr y clogwyni ar raffau, i gilfachau na ellid eu cyrraedd mewn unrhyw ffordd arall. Roedd traethau lle glanhawyd y cerrig fesul un.[[nrw]] A deuai’r llanw nesaf i mewn a gwneud popeth yn ddu eto.[[nrw]]",
    "Ar Ynys Bŷr llenwent fagiau â thywod olewog a’u cario dros y twyni at gwch. Bu bron i ddau ddiwrnod o hynny ei ladd, meddai Alan Waters, a fu wrth y gwaith am naw wythnos. Caent rasys i weld pwy a allai gario’r nifer fwyaf.[[nrw]] Parciodd Gwasanaeth Gwirfoddol Brenhinol y Merched fan y tu allan i’r ystafell reoli yn Aberdaugleddau, a rhannu byrgyrs am ddim. Pan ddechreuodd pobl leol ymuno â’r ciw, aethant ati i gario te a brechdanau i mewn at y gweithwyr.[[nrw]]",
    "Roedd y Pasg yn dod, ac mae llawer yn Sir Benfro yn byw ar eu hymwelwyr. Ymhen chwe wythnos roedd y prif draethau’n lân.[[edwards]] Daeth yr ymwelwyr yn ôl, ac ni bu’r haf hanner cynddrwg ag yr ofnai pobl.[[edwards]] Bu’n rhaid i’r pysgotwyr aros yn hwy. Roeddent wedi rhoi’r gorau iddi o’u gwirfodd, ac yna caeodd y Llywodraeth 800 milltir sgwâr o fôr. Gellid dal pysgod esgyll eto ymhen tua thri mis, a chrancod a chimychiaid ymhen wyth.[[edwards]]",
    "Aeth peth o’r glanhau ymlaen am ddeunaw mis.[[edwards]] Roedd pobl a fu bymtheng mis yn yr un ystafell reoli. Ar eu diwrnod olaf daeth rhywun o’r Ymddiriedolaeth Genedlaethol â chacen, ac ar ffurf tancer olew yr oedd hi.[[nrw]]",
    "## Sêr Môr West Angle",
    "Mae seren glustog fach, dywyll yn byw ym mhyllau creigiog West Angle Bay. Mae’n brin, ac o byllau’r un bae hwnnw y disgrifiwyd hi gyntaf gan wyddonwyr. Bu tua 150 ohonynt. Ar ôl yr olew roedd tair ar ddeg.[[seeec,edwards]]",
    "Roeddent ymhell oddi wrth ei gilydd, a phrin y mae seren fôr yn symud o’i lle. Y gred oedd na allent fridio ar eu pennau eu hunain. Ym mis Mehefin 1997 pump yn unig a gafwyd, ac roedd wyau gan bob un o’r pump. Mae’n ymddangos y gall ymdopi ar ei phen ei hun wedi’r cyfan. Roeddent yn dechrau o’r newydd.[[edwards]]",
    "Yr un oedd yr hanes ar hyd y lan. Ar y creigiau gwaethaf roedd y llygaid meheryn wedi marw, a heb lygaid meheryn i’w pori aeth y creigiau’n wyrdd llachar gan wymon. Yna setlodd y llygaid meheryn ifanc, a’i fwyta, ac yn fuan roedd cynifer â phedwar cant ohonynt i’r metr sgwâr.[[edwards]] Ym Moryd Llwchwr, lle mae’r cocos, dalfa 1997 oedd yr orau ers dechrau’r cofnodion.[[edwards]] Bu’r môr-hwyaid duon yn arafach. Y gaeaf wedyn nid oedd ond 4,300 ym Mae Caerfyrddin ar y mwyaf, a 6,700 y gaeaf ar ôl hynny.[[edwards]] Ond wedi i ddeng mlynedd fynd heibio, ychydig iawn o niwed parhaol a welai’r rhai a fu’n cyfrif.[[nrw]]",
    "## Pwy a Fyddai’n Ateb Drosto",
    "Siaradodd yr arolygwyr damweiniau morol â thua chant o bobl, a daeth eu hadroddiad allan ym mis Gorffennaf 1997.[[maib,prescott]] Roedd y peilot wedi gwneud camgymeriad, meddai, ond ni chawsai ddigon o hyfforddiant na phrofiad gyda thanceri mawr. Am y chwe diwrnod, nid oedd y tynfadau’n ddigon pwerus, ac nid oedd neb wedi llwyr ddeall y llanw yn y pwll.[[maib]] Gofynnodd y Llywodraeth i’r Arglwydd Donaldson, a oedd eisoes wedi ysgrifennu adroddiad ar longau mwy diogel, edrych ar sut yr achubir llong mewn trafferth.[[young,prescott]] Yr hyn a ddaeth ohono oedd swydd newydd, yn 1999. Gall Cynrychiolydd yr Ysgrifennydd Gwladol ar gyfer Achub Morol ac Ymyrryd gyfarwyddo gwaith achub ac ymyrryd pan fo perygl i ddiogelwch neu risg llygredd.[[hull]]",
    "Aed ag Awdurdod Porthladd Aberdaugleddau i’r llys. Yng Nghaerdydd ym mis Ionawr 1999 plediodd yn euog i achosi llygredd, a chafodd ddirwy o £4 miliwn, gyda £825,000 o gostau. Ni fu erioed ddirwy mor fawr am lygru dŵr.[[court]] Dywedodd y barnwr fod y porthladd yn gorfodi llongau i gymryd ei beilotiaid, ac felly bod rhaid iddo eu hyfforddi i’r safon uchaf.[[court]] Newidiodd y porthladd ei reolau ar gyfer peilotiaid a llongau mawr. Ym mis Mawrth 2000 ystyriodd y Llys Apêl hynny, a’r ple euog, a’r gwaith a oedd yn dibynnu ar y porthladd, a gostwng y ddirwy i £750,000.[[court,appeal]]",
    "Roedd y glanhau wedi costio o leiaf £60 miliwn.[[castle]] Mae cronfa ryngwladol ar gyfer dyddiau o’r fath, a thalodd yswirwyr y llong hefyd. Rhyngddynt talasant £36.8 miliwn, i tuag wyth gant o’r rhai a hawliodd.[[fund]]",
    "## Yr Hyn a Arhosodd",
    "Aeth y Sea Empress i Belfast i’w thrwsio. Trowyd hi yn yr hafan ar 27 Mawrth, a daeth cronfa olaf o olew a fu’n gaeth oddi tani allan wrth iddi symud.[[seeec]] Mae darn o’i chorff yn yr Amgueddfa Forwrol Genedlaethol yn Greenwich.[[hull]]",
    "Ni allai Cliff Benson ei gadael hi yno. Roedd cynifer wedi dod i helpu, ac wedi dysgu cymaint, ac yna wedi mynd adref a mynd â’r cyfan gyda nhw. Sefydlodd elusen, Sea Trust Wales, fel y byddai pobl yn Sir Benfro bob amser a wyddai. Mae’n cyfrif y llamhidyddion, yn dysgu’r plant, ac yn casglu hen rwydi o’r harbyrau i’w troi’n rhywbeth newydd.[[benson]]",
    "Achub ychydig o adar a wnaethant yn y pen draw, meddai.[[benson]] Cynyddodd adar môr yr ynysoedd eto, ac ymhen ychydig flynyddoedd roedd y rhan fwyaf o’r arfordir fel y bu.[[nrw]] Yn West Angle Bay, lle daethai’r olew i mewn ar y diwrnod cyntaf, tair ar ddeg o sêr môr bach tywyll a adawyd yn y pyllau. Ym mis Mehefin 1998 cyfrifwyd hwy eto, ac roedd pedwar deg pump.[[seeec,edwards]]",
    "-> town-milford-haven.html | Aberdaugleddau a’i hanes",
    "-> story-lifeboat-rescues.html | Badau achub Cymru",
])

STORY = dict(id="sea-empress-oil-spill-1996", era="modern", art="ship", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-milford-haven.html", "Milford Haven", "Aberdaugleddau"), ("town-tenby.html", "Tenby", "Dinbych-y-pysgod"),
         ("place-dale.html", "Dale", "Dale"), ("story-tudor-forts-milford-haven.html", "The Tudor Forts of Milford Haven", "Caerau Tuduraidd Aberdaugleddau"),
         ("story-lifeboat-rescues.html", "Lifeboat Rescues", "Achubiadau’r Badau Achub")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 15 February 1996 the tanker Sea Empress struck the rocks at Milford Haven, and about 72,000 tonnes of oil went into the sea. The story of the six days, the birds, the thousands who came to help, and how the coast came back.",
  sumCy="Ar 15 Chwefror 1996 trawodd y tancer Sea Empress y creigiau yn Aberdaugleddau, ac aeth tua 72,000 o dunelli o olew i’r môr. Hanes y chwe diwrnod, yr adar, y miloedd a ddaeth i helpu, a sut y daeth yr arfordir yn ôl.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"sea-empress-oil-spill-1996": dict(cy_slug="y-sea-empress-1996", picture="c:Milford Haven town - geograph.org.uk - 3558574.jpg",
    related=["tudor-forts-milford-haven", "lifeboat-rescues"], subjects=["industry", "modern"], dwb=[],
    refs=[
      (_O, "Marine Accident Investigation Branch", "Report into the grounding and subsequent salvage of the tanker Sea Empress", "The Stationery Office, 1997", "The official account of the six days.", "Yr hanes swyddogol am y chwe diwrnod.", _MAIB),
      (_O, "Sea Empress Environmental Evaluation Committee", "The Environmental Impact of the Sea Empress Oil Spill", "The Stationery Office, 1998", "The final report, on the coast, the fish and the birds.", "Yr adroddiad terfynol, ar yr arfordir, y pysgod a’r adar.", _SEEEC),
      (_O, "House of Commons", "Oil Tanker (Milford Haven); Oil Pollution; Sea Empress Incident", "Hansard, 19 February and 11 March 1996, and 16 July 1997", "The Government’s answers.", "Atebion y Llywodraeth.", _H19),
      (_O, "International Oil Pollution Compensation Fund 1971", "Sea Empress: note by the Director", "29 March 2000", "The appeal, and the fine of £750,000.", "Yr apêl, a’r ddirwy o £750,000.", _APP),
      (_W, "Ron Edwards and Ian White", "The Sea Empress Oil Spill: Environmental Impact and Recovery", "International Tanker Owners Pollution Federation, 1999", "The first three years, by the committee’s chairman.", "Y tair blynedd gyntaf, gan gadeirydd y pwyllgor.", _ITOPF),
      (_W, "Stephen J. Parr, Robert J. Haycock and Malcolm E. Smith", "The Impact of the Sea Empress Oil Spill on Birds", "Countryside Council for Wales, 1997", "The seven thousand birds.", "Y saith mil o adar.", _PARR),
      (_W, "Natural Resources Wales", "30 years on: remembering the Sea Empress disaster", "12 February 2026", "The people who cleaned the shore.", "Y bobl a lanhaodd y lan.", _NRW),
      (_W, "James Gill", "I never want to see something like that again", "Royal Museums Greenwich, 2026", "Cliff Benson and the volunteers.", "Cliff Benson a’r gwirfoddolwyr.", _BEN),
      (_W, "Pamela Castle", "Sea Empress Prosecution", "CMS, 1 April 1999", "The case in the Crown Court.", "Yr achos yn Llys y Goron.", _CMS),
      (_W, "International Oil Pollution Compensation Funds", "Thirty years since the Sea Empress incident", "February 2026", "The claims and the payments.", "Yr hawliadau a’r taliadau.", _IOPC),
    ])}
