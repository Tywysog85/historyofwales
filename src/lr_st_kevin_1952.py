"""The Aer Lingus Dakota St Kevin, lost in Cwm Edno, Eryri, on 10 January 1952: a long read
(story-aer-lingus-st-kevin-eryri-1952.html, /en/long-reads/aer-lingus-st-kevin-eryri-1952, /cy/erthyglau/aer-lingus-st-kevin-eryri-1952).

Everyone aboard died: plain and quiet, no detail of the bodies, no blame beyond the court's findings. The names are those printed by the Irish Times
and the Irish Independent. Read for this page (no Wikipedia): Travel Extra, 28 May 2024; Peak District Air Accident Research; Daily Post / Caernarfon
Herald, 2012, 2013, 2018, 2022, 2023; Irish Independent, 8 January 2012 (as kept by OrnaVerum); Irish Times, 29 November 2001; Sisters of Mercy, 2014;
grough, 18 July 2014; Britain from Above; FlyingInIreland, December 2023. The printed report of the court was not seen: its findings are given as those sources quote them.
Sources that disagree, and what the page does:
- "Moel Siabod" (first press reports) or Cwm Edno: Cwm Edno, with the correction by a local reader in the Herald.
- Bodies found and named (10, 8 or 12; "four never found", "six", "eleven"): no total is given, only the nine buried on 29 January and the twelve names on the stone.
- Off-duty captain: Richard Laker (Irish Times, Peak District) or Michael (Independent): "Captain Laker".
- The first telephone call at 7.10 (Independent) is before the last radio messages, so no minute is given for it.
Left out on purpose: the relics other than the doll and shoe, passengers' family griefs, the quarrels inside the airline, John Ellis Roberts's fall.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-sk-")
_TRA = "https://www.travelextra.ie/did-turbulence-cause-aer-linguss-first-air-tragedy-in-1952/"
_PEA = "https://www.peakdistrictaircrashes.co.uk/crash_sites/wales/douglas-dakota-ei-afl-cwm-edno/"
_H12 = "https://www.dailypost.co.uk/news/local-news/60th-anniversary-aer-lingus-disaster-2673600"
_MEM = "https://www.dailypost.co.uk/news/local-news/memories-of-air-disaster-2670014"
_D22 = "https://www.dailypost.co.uk/news/north-wales-news/deadly-plane-crash-snowdonia-killed-22732349"
_D23 = "https://www.dailypost.co.uk/news/north-wales-news/day-plane-crashed-snowdonia-hillside-26079323"
_IND = "https://www.ornaverum.org/family/good/william-marsh-air-crash.html"
_ITL = "https://www.irishtimes.com/opinion/letters/aer-lingus-crash-of-1952-1.339656"
_MER = "https://sistersofmercy.ie/2014/11/north-wales-pilgrims-way-a-pilgrimage-with-a-difference/"
_GRO = "https://www.grough.co.uk/magazine/2014/07/18/llanberis-team-founder-john-ellis-roberts-dies-in-climbing-fall"
_BFA = "https://www.britainfromabove.org.uk/en/image/WAW041516"
_FII = "https://flyinginireland.com/2023/12/shamrock-165-the-unknown-crash/"

FIGS = {
    "sk-gwynant": fig("Llyn Gwynant (21892925581).jpg", "Takver", SA2,
        "Llyn Gwynant, the lake in the valley below Cwm Edno",
        "Llyn Gwynant, y llyn yn y dyffryn islaw Cwm Edno", 4000, 2667),
    "sk-memorial": fig("Memorial to the Aer Lingus crash of January 1952 - 1784244.jpg", "Eric Jones", SA2,
        "The memorial to the passengers and crew of the St Kevin, near the place where they died",
        "Y gofeb i deithwyr a chriw’r St Kevin, ger y fan lle buont farw", 1024, 714),
}

CITES = dict([
    _src("travel", "Travel Extra, 28 May 2024", "Travel Extra, 28 Mai 2024", "Did turbulence cause Aer Lingus’s first air tragedy in 1952?", "Travel Extra, Dublin", "Travel Extra, Dulyn",
         "The flight message by message, Goronwy Williams of Nant Gwynant, Father Magee, and the court at Holborn.",
         "Yr hediad fesul neges, Goronwy Williams o Nant Gwynant, y Tad Magee, a’r llys yn Holborn.", _TRA),
    _src("peak", "Peak District Air Accident Research", "Peak District Air Accident Research", "Dakota EI-AFL, Cwm Edno, Conwy", "Alan Clark, 2016", "Alan Clark, 2016",
         "The times of the flight, the names, the inquest, the burial and the words on the plaque.",
         "Amserau’r hediad, yr enwau, y cwest, y gladdedigaeth a geiriau’r plac.", _PEA),
    _src("herald", "Daily Post, 26 January 2012", "Daily Post, 26 Ionawr 2012", "60th anniversary of Aer Lingus disaster", "Daily Post, quoting the Herald of 1952", "Daily Post, yn dyfynnu’r Herald yn 1952",
         "The fire service in the bog, five days of searching, and the airline’s thanks to the people of the area.",
         "Y gwasanaeth tân yn y gors, pum niwrnod o chwilio, a diolch y cwmni i bobl yr ardal.", _H12),
    _src("mem", "Daily Post, Memories of air disaster", "Daily Post, Memories of air disaster", "Memories of air disaster", "Daily Post, readers’ memories, first printed in the Herald, 2012", "Daily Post, atgofion darllenwyr, a argraffwyd gyntaf yn yr Herald, 2012",
         "The village square at Dolwyddelan, the mountain train from Llanberis, and why it was not Moel Siabod.",
         "Sgwâr y pentref yn Nolwyddelan, trên y mynydd o Lanberis, a pham nad Moel Siabod oedd y lle.", _MEM),
    _src("yard", "Daily Post, 16 January 2022", "Daily Post, 16 Ionawr 2022", "Deadly plane crash in Snowdonia that killed 23 but left child’s doll unscathed", "Andrew Forgrave, Daily Post", "Andrew Forgrave, Daily Post",
         "Pritchard Brothers of Caernarfon and the wreckage in their yard.",
         "Pritchard Brothers o Gaernarfon a’r darnau yn eu hiard.", _D22),
    _src("post", "Daily Post, 29 January 2023", "Daily Post, 29 Ionawr 2023", "The day a plane crashed into a Snowdonia hillside killing all 23 people on board", "David Powell, Daily Post", "David Powell, Daily Post",
         "The route, the climb from Llyn Gwynant, PC Jones of Deiniolen, and the words of the court.",
         "Y llwybr, y ddringfa o Lyn Gwynant, PC Jones o Ddeiniolen, a geiriau’r llys.", _D23),
    _src("ind", "Irish Independent, 8 January 2012", "Irish Independent, 8 Ionawr 2012", "Night 23 killed on a Welsh hillside", "Ray Cleere, Irish Independent, kept on the OrnaVerum family history site", "Ray Cleere, Irish Independent, a gedwir ar safle hanes teulu OrnaVerum",
         "The people aboard, and the two Irish airmen among the rescuers.",
         "Y bobl ar yr awyren, a’r ddau awyrennwr o Iwerddon ymhlith yr achubwyr.", _IND),
    _src("letter", "The Irish Times, 29 November 2001", "The Irish Times, 29 Tachwedd 2001", "Aer Lingus Crash of 1952", "Letter to The Irish Times", "Llythyr at The Irish Times",
         "The names, and the call to the families before the fiftieth anniversary.",
         "Yr enwau, a’r alwad ar y teuluoedd cyn yr hanner canmlwyddiant.", _ITL),
    _src("mercy", "Sisters of Mercy, 2014", "Chwiorydd Trugaredd, 2014", "North Wales Pilgrim’s Way: A Pilgrimage With A Difference", "Congregation of the Sisters of Mercy, Ireland", "Cynulleidfa Chwiorydd Trugaredd, Iwerddon",
         "The climb to Cwm Edno in July 2014, the tree, the stone, and John Roberts’s yearly walk.",
         "Y ddringfa i Gwm Edno ym mis Gorffennaf 2014, y goeden, y garreg, a thaith flynyddol John Roberts.", _MER),
    _src("grough", "grough, 18 July 2014", "grough, 18 Gorffennaf 2014", "Llanberis team founder John Ellis Roberts", "grough magazine", "Cylchgrawn grough",
         "The head warden of the National Park and the beginnings of the Llanberis Mountain Rescue Team.",
         "Prif warden y Parc Cenedlaethol a dechrau Tîm Achub Mynydd Llanberis.", _GRO),
    _src("bfa", "Britain from Above, WAW041516", "Britain from Above, WAW041516", "View of crash site of an Aer Lingus Dakota", "Aerofilms Collection, for the Ministry of Civil Aviation, 14 January 1952", "Casgliad Aerofilms, i’r Weinyddiaeth Hedfan Sifil, 14 Ionawr 1952",
         "One of a set of photographs taken from the air four days after the loss.",
         "Un o set o ffotograffau a dynnwyd o’r awyr bedwar diwrnod wedi’r golled.", _BFA),
    _src("fii", "FlyingInIreland.com, 29 December 2023", "FlyingInIreland.com, 29 Rhagfyr 2023", "Shamrock 165: The Unknown Crash", "FlyingInIreland.com", "FlyingInIreland.com",
         "Gavin Walsh’s three books, and the gathering of families and witnesses in Wales.",
         "Tri llyfr Gavin Walsh, a’r teuluoedd a’r tystion a ddaeth ynghyd yng Nghymru.", _FII),
])

TITLE = "The Night the St Kevin Was Lost in Eryri, 10 January 1952"
TITLE_CY = "Y Noson y Collwyd y St Kevin yn Eryri, 10 Ionawr 1952"

P_EN = _own([
    "About a quarter past seven on a Thursday night in January, Goronwy Williams, a farmer, was sitting in his kitchen in Nant Gwynant with the wireless on. A gale was blowing outside, and rain was coming with it. Through the noise of the wind he heard an aeroplane, and it was flying low above the house.[[travel]]",
    "The sound stopped. He heard no crash. He went out to look, and through the driving rain he saw a strange glow on the hillside.[[travel]]",
    "He called the farmhand who lived with him, and then he ran. The nearest public telephone was almost a mile away. When he had made his call he turned round and climbed the mountain, towards the glow.[[travel]]",
    "It was 10 January 1952. The aeroplane was the St Kevin, an Aer Lingus Dakota on its way from London to Dublin with twenty passengers and a crew of three. It had come down in Cwm Edno, a wet hollow in the hills between Nant Gwynant and Dolwyddelan, and nobody aboard had lived.[[peak,post]]",
    "|| What | Aer Lingus Dakota EI-AFL, named St Kevin",
    "|| When | Thursday, 10 January 1952, soon after 7.12 in the evening",
    "|| Where | Cwm Edno, between Nant Gwynant and Dolwyddelan, in Eryri",
    "|| Route | Northolt, London, to Dublin, by Daventry and Nefyn",
    "|| Lives lost | All 23 aboard: twenty passengers and a crew of three",
    "|| The court’s finding | A powerful down-current of air on the lee side of Yr Wyddfa, great turbulence, and loss of control",
    "|| Resting place | A shared grave at Llanbeblig, Caernarfon, with twelve names on the stone",
    "## A Young Airline",
    "Aer Lingus had been flying for fifteen years without a fatal accident.[[ind]] Ireland was proud of it. In 1950 the airline had been given the Cumberbatch Trophy for safety and reliability by the Guild of Air Pilots and Navigators in Britain. It had carried its millionth passenger. People went out to Collinstown, the airport at Dublin, only to watch the aeroplanes come and go.[[travel]]",
    "The aeroplane that did most of the work was the Dakota. The St Kevin had been built in America in the war for the military, and was converted afterwards to carry passengers. Aer Lingus bought it in 1950. It had flown 4,339 hours, which was nothing out of the way for a machine of its kind, and its certificate of airworthiness was in order.[[travel]]",
    "The captain was James Keohane of Whitehall, Dublin. His first officer was William Newman of Dundrum. The air hostess was Deirdre Sutton, who was twenty-three and had been with the airline since May 1950; her family kept a grocery business in Ranelagh.[[ind,travel]]",
    "Captain Keohane had been to Birmingham and back that morning. At 2.43 in the afternoon he took off again from Collinstown for London, and with a strong wind behind him he was there in an hour and thirty-six minutes. He would have the same wind against him all the way home.[[travel]]",
    "## Three Roads Home",
    "It was a day of gales, thunder and hail over Ireland and a good part of England. At Northolt the captain and first officer did not wait for the forecast to be passed on to them, as it usually was. They went to see the forecaster on duty, Joan McCay, and talked it over with her.[[travel]]",
    "The airline gave its captains three ways to choose from: by Bristol, by Wallasey, or straight across by Daventry and Nefyn, over the mountains of north Wales. Captain Keohane chose the third. Other Aer Lingus pilots told the inquiry afterwards that with that forecast in front of them they would have chosen it too, and the court agreed that it was a proper choice.[[travel]]",
    "A pilot in 1952 found his way for the most part by radio beacons on the ground. They were weak, so that one should not drown another, and he could not fully trust the needle until he was almost on top of the beacon.[[travel]] There was one at Daventry, in the English Midlands. The next that mattered was at Nefyn, on the north coast of Llŷn. After Nefyn there was only the sea between him and Dublin.[[peak]]",
    "The passengers were in their seats by a quarter past five. At 5.25 the St Kevin left the ground.[[travel,peak]]",
    "## ‘Rough Over the Hills’",
    "They passed Daventry at 5.56 and gave ten past seven as their time for Nefyn.[[peak]] The wind was straight ahead. Over Daventry they were making only a little more than a hundred miles an hour across the ground.[[travel]]",
    "Shortly before seven the captain asked the controllers at Preston if he could climb from 4,500 feet to 6,500. He gave no reason. They let him, and a few minutes later he reported that he was there.[[travel]]",
    "Another Aer Lingus Dakota, the St Aidan, was coming the other way, from Dublin to London, with Captain Pete Little in command. First Officer Newman called it up to warn them. ‘You’ll find it rough over the hills tonight,’ was the message. They had gone up to 6,500 feet, and it was no better there. The men in the St Aidan heard nothing in his voice to make them think that he was in trouble.[[travel]]",
    "At 7.12 the St Kevin reported that it was at Nefyn.[[peak]] It was not. The wind had held it back all the way from Daventry, more than anybody in the cockpit knew. They believed that they were out over the Irish Sea, with the mountains behind them. They were still among the mountains, on the side away from the wind.[[travel]]",
    "Just before a quarter past seven they spoke to Dublin and asked if they might start to come down. Dublin gave them leave. Nobody knows if they heard it, for nothing more came from the St Kevin.[[travel]]",
    "!! sk-gwynant",
    "On the ground it was heard coming over Llyn Gwynant from the south-west.[[peak,post]] In Dolwyddelan half a dozen people had just come out of a meeting in the chapel and were standing in the village square. One of them, E. G. Williams, remembered sixty years later that they saw the aeroplane go over. The engines were making a great deal of noise, and they knew at once that something was not right. They did not hear until the next day what had happened.[[mem]]",
    "It came over Bwlch y Rhediad, the pass above Nant Gwynant, and fell steeply into the bog on the Dolwyddelan side. On the way down a part of the right wing had broken off, and that was found some two hundred yards away.[[peak]] Death was instantaneous for everyone aboard, the inquest was told.[[herald]]",
    "## The Hill in the Dark",
    "Goronwy Williams was there first. The wet ground had put out most of the fire. He had only a torch. He went about the wreck with it for nearly half an hour, in case there was anybody he could help. There was nobody. Then he went down again to the road, to wait for the others.[[travel]]",
    "Two people had telephoned the police at Caernarfon to say that they had heard an aeroplane, and then a crash, and had seen a glow in the sky.[[ind,post]] Police, firemen, soldiers and airmen set out. It was after ten before the first of them reached the place, through sleet and marsh.[[travel]] From Llyn Gwynant it was the best part of an hour’s climb, said Police Constable Jones, who was stationed at Deiniolen.[[post]] The Herald, the newspaper of Caernarfon, wrote that the men of the Caernarfonshire fire service waded through the bog up to their thighs to do what they could.[[herald]]",
    "At Llanberis, on the far side of Yr Wyddfa, a young man called Ken Jones knew the mountains well, and he joined the police of the village when they set off. They took the mountain railway. It carried them as far as Clogwyn, and there the fog and the weather were so bad that they had to turn back.[[mem]]",
    "At Blaenau Ffestiniog the telephone rang for Father Thomas Magee, the Catholic priest. He put down his book and sent for a taxi. Near Capel Curig he met the ambulances coming away, and understood that there was nobody for him to go to.[[travel]]",
    "By midnight there were about a hundred people in Cwm Edno, working by the light of torches. Two of them were Irishmen serving in the RAF, Willie Redmond from Dublin and Christopher McCrann from Sligo.[[ind]]",
    "One of the passengers was a little girl of four. Not far from the wreck the police found a child’s shoe, and beside it her doll, quite whole. It upset everyone greatly, Constable Jones said.[[post,ind]]",
    "Mountain rescue workers with lanterns had led the way up for the stretcher-bearers.[[travel]] Llanberis had no rescue team of its own in those days; that was founded in 1968.[[grough]]",
    "## Five Days",
    "In the first reports the place was given as Moel Siabod, and that name has been given to it often since. Cwm Edno is a mile and a half from Moel Siabod, as E. G. Williams told the Herald, two mountains away, with the land of two farms between them.[[mem]]",
    "The bog was deep and the conditions were terrible.[[herald]] On the Monday, four days after, the Ministry of Civil Aviation had the place photographed from the air.[[bfa]] The search went on for five days before it was given up, and not all of the dead were found.[[herald]] On 17 January a funeral service was held in Cwm Edno itself, and the ground was consecrated, for it was a grave.[[peak]]",
    "Men from Aer Lingus had come over on the night of the crash. Captain Scott of the airline shook hands with every one of the party who had been searching. ‘You have done a splendid job under terrible conditions,’ he told them. Michael Dargan, who had to see to the families and the funerals, spoke of the people round about. ‘The people of the area have been wonderful,’ he said. ‘We were amazed by the cooperation received from everyone.’[[herald,travel]]",
    "The wreckage had to be brought down, and that was given to a Caernarfon firm, Pritchard Brothers, who moved furniture. They built their own lorries, narrow enough for the roads of the district, and in the war they had carried the pictures of the National Gallery to the quarry at Manod. One of the brothers had a son of six called Richard. He woke one morning to a smell of aviation fuel, looked out of his bedroom window, and saw two great wings standing in the yard, higher than the walls.[[yard]]",
    "## The Names",
    "Most of them were on their way home, and one was going to a new home. James Gaffney was a pathologist and had been to Cambridge to read a paper. Emil Stone, from South Africa, was a student at the Royal College of Surgeons in Dublin. John Benson was a student too, of music. Lily Wenman was sixteen. She came from Germany, and she was going to live with her grandmother in Mountjoy Street.[[travel,ind]]",
    "Thomas Carroll had left Cork for New York and was going back to see his mother. John Stackpool, a farmer from Kildorrery who bred greyhounds and ran a taxi, was there to drive him about the county. Joan Kiely was a dietician at St Bartholomew’s Hospital in London. Captain Laker flew for Aer Lingus himself, but he was off duty that evening, and was taking his wife Dorothy and their daughter Melody home.[[ind,travel,peak]]",
    "With them were Neville and Rosalind Aston, Evelyn Belton, Gerald Towney Fitzgerald, William Good, William Lynch, Phyllis Noakes, Daniel O’Donovan, Henry Richardson and Arthur Whiteside.[[peak,letter]]",
    "The inquest at Caernarfon closed on 28 January. Next day nine of the dead who could not be identified were buried together at Llanbeblig, the old burial ground on the edge of the town. One large stone was put over them. Because nobody could say which of the missing lay there, it bears twelve names.[[peak]] Others were taken home to Ireland.[[travel]]",
    "## The Court at Holborn",
    "The inquiry opened at Holborn Town Hall in London on 17 April 1952, under J. Ronald Adams QC, with two assessors beside him, one of them a pilot. It met ten times in public and nine in private, and it heard thirty-six witnesses.[[travel]]",
    "The aircraft had met ‘a powerful down-current of air on the lee side of Snowdon’, the court said, ‘which forced the aircraft down into an area of very great turbulence’.[[post,travel]] There the pilot or pilots lost control of it, through one or another of several possible causes. Which of them it was, the court could not say.[[travel]] Other crews had reported turbulence on the same route that day, and there had been reports of moderate icing at 6,500 feet over north Wales.[[peak]]",
    "On one thing the court was plain. No wrongful act or default by any person had caused the loss of the St Kevin, or contributed to it.[[travel]]",
    "R. W. O’Sullivan, who was inspector of accidents for the Irish government, wrote in his memoirs that he could not accept turbulence as the only cause, and that neither could the British inspector.[[travel]] The questions have been asked again since. Gavin Walsh of Sligo heard about the St Kevin from his teacher when he was about eight, and never put it down. He gave thirteen years to three books on the flight and its investigation. When the third was launched, in September 2023, it was in Wales, with families of the dead there, and people who had been witnesses that night.[[mercy,fii]]",
    "## The Stone and the Tree",
    "John Ellis Roberts was eight that winter, and lived at Blaenau Ffestiniog. He grew up to be head warden of the National Park, and he helped to give Llanberis a mountain rescue team and to find it a home at Nant Peris. The mountains were his life, and he helped to save a great many lives there.[[mercy,grough]]",
    "Every year, on 10 January, he climbed up to Cwm Edno. He took many others there too. It was mostly his doing that there is a stone.[[mercy]]",
    "!! sk-memorial",
    "It is on an outcrop of rock, a short way from the bog. The tail of the aeroplane could be seen there for years; the National Park has since taken away the fence and the wreckage.[[peak,yard]] The words on the plaque are few. ‘On the night of 10 January 1952 close to this vicinity a C-47 Dakota EI-AFL the St. Kevin crashed. All on board perished. R.I.P.’[[peak]]",
    "Nearby is one small tree. Several attempts had been made to grow something in that ground, and nothing lived. This one was planted by the captain’s widow, and it lived.[[mercy]]",
    "In November 2001 a relation of two of the passengers wrote to The Irish Times to find the other families, so that there could be a service on the fiftieth anniversary. It should be for all denominations, the letter said, because the people on the St Kevin had been of several.[[letter]] That same year Aer Lingus gave the name St Kevin to an aeroplane again.[[travel]]",
    "In July 2014 a Sister of Mercy from Ireland, Ena O’Donovan, came up through the woods from Nant Gwynant with two friends and Gavin Walsh. Daniel O’Donovan had been her uncle. They stood by the tree, and said a prayer for the twenty-three, and for the people who had tried to help. Then they went to call on a man who had raised the alarm that night. He gave them a warm welcome.[[mercy]]",
    "Dolwyddelan had its name from Ireland long before any aeroplane. Gwyddelan, who gave it, was a missionary who came over the sea about the year 600.[[cite:g24-hp-dolwyddelan]]",
    "-> town-dolwyddelan.html | Dolwyddelan and its castle",
    "Twenty-three people were on their way across that sea in 1952, and Wales was only to have been a few minutes of darkness under the wing. They have been remembered in Eryri ever since. A farmer ran the best part of a mile in the rain for them, and a hundred others came after him up the hill. A boy of eight kept their day all his life. The way up still goes from Nant Gwynant through the trees to the open mountain, and there are the stone and the little tree.",
])

P_CY = _own([
    "Tua chwarter wedi saith ar nos Iau ym mis Ionawr, roedd Goronwy Williams, ffermwr, yn eistedd yn ei gegin yn Nant Gwynant a’r radio ymlaen. Roedd hi’n chwythu’n storm y tu allan, a’r glaw yn dod gyda’r gwynt. Drwy sŵn y gwynt clywodd awyren, ac roedd yn hedfan yn isel uwchben y tŷ.[[travel]]",
    "Peidiodd y sŵn. Ni chlywodd ddim taro. Aeth allan i edrych, a thrwy’r glaw trwm gwelodd wawr ddieithr ar lethr y mynydd.[[travel]]",
    "Galwodd ar y gwas a oedd yn byw gydag ef, ac yna rhedodd. Roedd y ffôn cyhoeddus agosaf bron filltir i ffwrdd. Ar ôl gwneud ei alwad trodd yn ei ôl a dringo’r mynydd, tua’r wawr honno.[[travel]]",
    "10 Ionawr 1952 oedd hi. Y St Kevin oedd yr awyren, Dakota o eiddo Aer Lingus ar ei ffordd o Lundain i Ddulyn ag ugain o deithwyr a chriw o dri. Roedd wedi dod i lawr yng Nghwm Edno, pant gwlyb yn y bryniau rhwng Nant Gwynant a Dolwyddelan, ac nid oedd neb o’r rhai ar ei bwrdd wedi goroesi.[[peak,post]]",
    "|| Beth | Dakota EI-AFL Aer Lingus, o’r enw St Kevin",
    "|| Pryd | Nos Iau, 10 Ionawr 1952, yn fuan ar ôl 7.12",
    "|| Ble | Cwm Edno, rhwng Nant Gwynant a Dolwyddelan, yn Eryri",
    "|| Y daith | O Northolt, Llundain, i Ddulyn, heibio i Daventry a Nefyn",
    "|| Bywydau a gollwyd | Pob un o’r 23: ugain o deithwyr a chriw o dri",
    "|| Dyfarniad y llys | Cerrynt cryf o aer yn disgyn ar ochr gysgodol yr Wyddfa, cynnwrf mawr yn yr awyr, a cholli rheolaeth",
    "|| Gorffwysfa | Bedd ar y cyd yn Llanbeblig, Caernarfon, a deuddeg enw ar y garreg",
    "## Cwmni Hedfan Ifanc",
    "Buasai Aer Lingus yn hedfan ers pymtheng mlynedd heb ddamwain angheuol.[[ind]] Roedd Iwerddon yn falch ohono. Yn 1950 cawsai’r cwmni Dlws Cumberbatch am ddiogelwch a dibynadwyedd gan Urdd y Peilotiaid a’r Llywyr Awyr ym Mhrydain. Roedd wedi cludo’i filiynfed teithiwr. Âi pobl allan i Collinstown, y maes awyr yn Nulyn, dim ond i wylio’r awyrennau’n mynd a dod.[[travel]]",
    "Y Dakota oedd yr awyren a wnâi’r rhan fwyaf o’r gwaith. Adeiladwyd y St Kevin yn America adeg y rhyfel i’r lluoedd arfog, a’i haddasu wedyn i gludo teithwyr. Prynodd Aer Lingus hi yn 1950. Roedd wedi hedfan am 4,339 o oriau, nad oedd yn ddim anarferol i beiriant o’r fath, ac roedd ei thystysgrif addasrwydd i hedfan mewn trefn.[[travel]]",
    "James Keohane o Whitehall, Dulyn, oedd y capten. William Newman o Dundrum oedd ei swyddog cyntaf. Y stiwardes oedd Deirdre Sutton, a oedd yn dair ar hugain ac wedi bod gyda’r cwmni ers mis Mai 1950; roedd ei theulu’n cadw busnes groser yn Ranelagh.[[ind,travel]]",
    "Bu’r Capten Keohane yn Birmingham ac yn ôl y bore hwnnw. Am 2.43 y prynhawn cododd eto o Collinstown am Lundain, a chyda gwynt cryf y tu ôl iddo cyrhaeddodd mewn awr a thri deg chwech o funudau. Byddai’r un gwynt yn ei erbyn yr holl ffordd adref.[[travel]]",
    "## Tair Ffordd Adref",
    "Diwrnod o stormydd gwynt, mellt a chenllysg oedd hi dros Iwerddon a rhan dda o Loegr. Yn Northolt nid arhosodd y capten a’r swyddog cyntaf i’r rhagolygon gael eu hanfon atynt, fel y gwneid fel arfer. Aethant i weld y rhagolygydd ar ddyletswydd, Joan McCay, a thrafod y tywydd gyda hi.[[travel]]",
    "Rhoddai’r cwmni ddewis o dair ffordd i’w gapteiniaid: heibio i Fryste, heibio i Wallasey, neu’n syth ar draws heibio i Daventry a Nefyn, dros fynyddoedd gogledd Cymru. Y drydedd a ddewisodd y Capten Keohane. Dywedodd peilotiaid eraill Aer Lingus wrth yr ymchwiliad wedyn y buasent hwythau wedi’i dewis â’r rhagolygon hynny o’u blaen, a chytunodd y llys ei fod yn ddewis priodol.[[travel]]",
    "Wrth oleufeydd radio ar y ddaear, gan mwyaf, y câi peilot yn 1952 hyd i’w ffordd. Rhai gwan oeddent, rhag i un foddi’r llall, ac ni allai ymddiried yn llwyr yn y nodwydd nes ei fod bron uwchben y goleufa.[[travel]] Roedd un yn Daventry, yng nghanolbarth Lloegr. Yr un nesaf o bwys oedd honno yn Nefyn, ar arfordir gogleddol Llŷn. Ar ôl Nefyn nid oedd ond y môr rhyngddo a Dulyn.[[peak]]",
    "Roedd y teithwyr yn eu seddau erbyn chwarter wedi pump. Am 5.25 gadawodd y St Kevin y ddaear.[[travel,peak]]",
    "## Garw Dros y Bryniau",
    "Aethant heibio i Daventry am 5.56, a rhoi deng munud wedi saith yn amser iddynt gyrraedd Nefyn.[[peak]] Roedd y gwynt yn syth i’w hwynebau. Uwchben Daventry nid oeddent ond yn gwneud ychydig dros gan milltir yr awr ar draws y tir.[[travel]]",
    "Ychydig cyn saith gofynnodd y capten i’r rheolwyr yn Preston a gâi ddringo o 4,500 troedfedd i 6,500. Ni roddodd reswm. Cafodd ganiatâd, ac ychydig funudau wedyn dywedodd ei fod wedi cyrraedd yr uchder hwnnw.[[travel]]",
    "Roedd un arall o awyrennau Dakota Aer Lingus, y St Aidan, yn dod i’w cyfarfod, o Ddulyn i Lundain, a’r Capten Pete Little wrth y llyw. Galwodd y Swyddog Cyntaf Newman arni i’w rhybuddio. Byddai’n arw dros y bryniau heno, oedd y neges. Roeddent wedi codi i 6,500 troedfedd, ac nid oedd fymryn gwell yno. Ni chlywodd y dynion yn y St Aidan ddim yn ei lais i beri iddynt feddwl ei fod mewn trafferth.[[travel]]",
    "Am 7.12 dywedodd y St Kevin ei bod wrth Nefyn.[[peak]] Nid oedd. Roedd y gwynt wedi’i dal yn ôl yr holl ffordd o Daventry, yn fwy nag a wyddai neb yn y caban blaen. Credent eu bod allan uwchben Môr Iwerddon, a’r mynyddoedd y tu cefn iddynt. Yng nghanol y mynyddoedd yr oeddent o hyd, ar yr ochr gysgodol i’r gwynt.[[travel]]",
    "Ychydig cyn chwarter wedi saith siaradasant â Dulyn a gofyn a gaent ddechrau disgyn. Rhoddodd Dulyn ganiatâd. Ni ŵyr neb a glywsant hynny, gan na ddaeth dim mwy oddi wrth y St Kevin.[[travel]]",
    "!! sk-gwynant",
    "Ar y ddaear fe’i clywyd yn dod dros Lyn Gwynant o’r de-orllewin.[[peak,post]] Yn Nolwyddelan roedd rhyw hanner dwsin o bobl newydd ddod allan o gyfarfod yn y capel ac yn sefyll ar sgwâr y pentref. Cofiai un ohonynt, E. G. Williams, drigain mlynedd yn ddiweddarach iddynt weld yr awyren yn mynd drosodd. Roedd llawer iawn o sŵn yn dod o’r peiriannau, a gwyddent ar unwaith fod rhywbeth o’i le. Ni chlywsant tan drannoeth beth oedd wedi digwydd.[[mem]]",
    "Daeth dros Fwlch y Rhediad, y bwlch uwchben Nant Gwynant, a disgyn yn serth i’r gors ar ochr Dolwyddelan. Ar y ffordd i lawr roedd darn o’r adain dde wedi torri’n rhydd, a chafwyd hyd i hwnnw ryw ddau ganllath i ffwrdd.[[peak]] Bu farw pawb ar ei bwrdd ar amrantiad, clywodd y cwest.[[herald]]",
    "## Y Mynydd yn y Tywyllwch",
    "Goronwy Williams oedd yno gyntaf. Roedd y tir gwlyb wedi diffodd y rhan fwyaf o’r tân. Dim ond fflachlamp oedd ganddo. Aeth o gwmpas y darnau â hi am bron hanner awr, rhag ofn bod rhywun y gallai ei helpu. Nid oedd neb. Yna aeth i lawr yn ei ôl i’r ffordd, i ddisgwyl y lleill.[[travel]]",
    "Roedd dau berson wedi ffonio’r heddlu yng Nghaernarfon i ddweud iddynt glywed awyren, ac yna daro, a gweld gwawr yn yr awyr.[[ind,post]] Cychwynnodd plismyn, dynion tân, milwyr ac awyrenwyr. Roedd hi wedi deg cyn i’r cyntaf ohonynt gyrraedd y fan, drwy eirlaw a chors.[[travel]] O Lyn Gwynant roedd yn ddringfa o bron i awr, meddai’r Cwnstabl Jones, a oedd yn gwasanaethu yn Neiniolen.[[post]] Ysgrifennodd yr Herald, papur newydd Caernarfon, fod dynion gwasanaeth tân Sir Gaernarfon wedi cerdded drwy’r gors hyd at eu cluniau i wneud yr hyn a allent.[[herald]]",
    "Yn Llanberis, yr ochr draw i’r Wyddfa, roedd gŵr ifanc o’r enw Ken Jones yn adnabod y mynyddoedd yn dda, ac ymunodd â phlismyn y pentref pan gychwynasant. Aethant ar drên y mynydd. Aeth hwnnw â hwy cyn belled â Chlogwyn, ac yno roedd y niwl a’r tywydd mor ddrwg fel y bu’n rhaid iddynt droi’n ôl.[[mem]]",
    "Ym Mlaenau Ffestiniog canodd y ffôn i’r Tad Thomas Magee, yr offeiriad Catholig. Rhoddodd ei lyfr i lawr a galw am dacsi. Ger Capel Curig cyfarfu â’r ambiwlansys yn dod oddi yno, a deallodd nad oedd neb iddo fynd ato.[[travel]]",
    "Erbyn hanner nos roedd tua chant o bobl yng Nghwm Edno, yn gweithio wrth olau fflachlampau. Gwyddelod yn gwasanaethu yn yr RAF oedd dau ohonynt, Willie Redmond o Ddulyn a Christopher McCrann o Sligo.[[ind]]",
    "Merch fach bedair oed oedd un o’r teithwyr. Heb fod ymhell o’r darnau cafodd yr heddlu hyd i esgid plentyn, a’i dol wrth ei hochr, yn gyfan. Bu’n ergyd fawr i bawb, meddai’r Cwnstabl Jones.[[post,ind]]",
    "Gweithwyr achub mynydd â lanternau a arweiniodd y ffordd i fyny i’r rhai a gariai’r stretsieri.[[travel]] Nid oedd gan Lanberis ei thîm achub ei hun yn y dyddiau hynny; yn 1968 y sefydlwyd hwnnw.[[grough]]",
    "## Pum Niwrnod",
    "Moel Siabod a roddwyd yn enw ar y lle yn yr adroddiadau cyntaf, a rhoddwyd yr enw hwnnw arno’n aml wedyn. Mae Cwm Edno filltir a hanner o Foel Siabod, fel y dywedodd E. G. Williams wrth yr Herald, ddau fynydd i ffwrdd, a thir dwy fferm rhyngddynt.[[mem]]",
    "Roedd y gors yn ddofn a’r amodau’n ofnadwy.[[herald]] Ar y dydd Llun, bedwar diwrnod wedyn, trefnodd y Weinyddiaeth Hedfan Sifil i dynnu lluniau o’r lle o’r awyr.[[bfa]] Parhaodd y chwilio am bum niwrnod cyn rhoi’r gorau iddo, ac ni chafwyd hyd i bawb o’r meirw.[[herald]] Ar 17 Ionawr cynhaliwyd gwasanaeth angladd yng Nghwm Edno ei hun, a chysegrwyd y tir, gan mai bedd ydoedd.[[peak]]",
    "Roedd dynion o Aer Lingus wedi dod drosodd ar noson y ddamwain. Ysgydwodd y Capten Scott o’r cwmni law â phob un o’r criw a fu’n chwilio. Dywedodd wrthynt iddynt wneud gwaith ardderchog dan amodau ofnadwy. Soniodd Michael Dargan, a oedd yn gorfod gofalu am y teuluoedd a’r angladdau, am bobl y cylch. Bu pobl yr ardal yn wych, meddai, ac roeddent wedi’u syfrdanu gan y cydweithrediad a gawsant gan bawb.[[herald,travel]]",
    "Roedd yn rhaid dod â’r darnau i lawr, a rhoddwyd y gwaith i gwmni o Gaernarfon, Pritchard Brothers, a oedd yn cludo dodrefn. Byddent yn adeiladu eu lorïau eu hunain, yn ddigon cul i ffyrdd yr ardal, ac adeg y rhyfel hwy a gludodd luniau’r Oriel Genedlaethol i’r chwarel ym Manod. Roedd gan un o’r brodyr fab chwech oed o’r enw Richard. Deffrodd un bore i arogl tanwydd awyren, edrych allan drwy ffenestr ei ystafell wely, a gweld dwy adain fawr yn sefyll yn yr iard, yn uwch na’r waliau.[[yard]]",
    "## Yr Enwau",
    "Ar eu ffordd adref yr oedd y rhan fwyaf, ac roedd un yn mynd i gartref newydd. Patholegydd oedd James Gaffney, a bu yng Nghaergrawnt yn darllen papur. Myfyriwr yng Ngholeg Brenhinol y Llawfeddygon yn Nulyn oedd Emil Stone, o Dde Affrica. Myfyriwr oedd John Benson hefyd, mewn cerddoriaeth. Un ar bymtheg oed oedd Lily Wenman. O’r Almaen y deuai, ac roedd yn mynd i fyw at ei nain yn Mountjoy Street.[[travel,ind]]",
    "Roedd Thomas Carroll wedi gadael Corc am Efrog Newydd ac yn mynd yn ôl i weld ei fam. Roedd John Stackpool, ffermwr o Kildorrery a fagai filgwn ac a gadwai dacsi, yno i’w yrru o gwmpas y sir. Dietegydd yn Ysbyty Sant Bartholomew yn Llundain oedd Joan Kiely. Roedd y Capten Laker yn hedfan i Aer Lingus ei hun, ond nid oedd ar ddyletswydd y noson honno, ac roedd yn mynd â’i wraig Dorothy a’u merch Melody adref.[[ind,travel,peak]]",
    "Gyda hwy roedd Neville a Rosalind Aston, Evelyn Belton, Gerald Towney Fitzgerald, William Good, William Lynch, Phyllis Noakes, Daniel O’Donovan, Henry Richardson ac Arthur Whiteside.[[peak,letter]]",
    "Daeth y cwest yng Nghaernarfon i ben ar 28 Ionawr. Drannoeth claddwyd gyda’i gilydd naw o’r meirw na ellid eu hadnabod, yn Llanbeblig, yr hen gladdfa ar gyrion y dref. Rhoddwyd un garreg fawr drostynt. Gan na allai neb ddweud pwy o’r rhai coll oedd yn gorwedd yno, mae deuddeg enw arni.[[peak]] Aethpwyd ag eraill adref i Iwerddon.[[travel]]",
    "## Y Llys yn Holborn",
    "Agorodd yr ymchwiliad yn Neuadd y Dref, Holborn, yn Llundain ar 17 Ebrill 1952, dan J. Ronald Adams CF, a dau asesydd wrth ei ochr, un ohonynt yn beilot. Cyfarfu ddeg gwaith yn gyhoeddus a naw gwaith yn breifat, a chlywodd dri deg chwech o dystion.[[travel]]",
    "Roedd yr awyren wedi cwrdd â cherrynt cryf o aer yn disgyn ar ochr gysgodol yr Wyddfa, meddai’r llys, a’i gwthiodd i lawr i ardal o gynnwrf mawr iawn.[[post,travel]] Yno collodd y peilot neu’r peilotiaid reolaeth arni, drwy’r naill neu’r llall o amryw o achosion posibl. Pa un ohonynt ydoedd, ni allai’r llys ddweud.[[travel]] Roedd criwiau eraill wedi sôn am gynnwrf ar yr un llwybr y diwrnod hwnnw, a bu adroddiadau am rew cymedrol ar 6,500 troedfedd uwchben gogledd Cymru.[[peak]]",
    "Ar un peth roedd y llys yn eglur. Nid oedd gweithred ar fai nac esgeulustod gan neb wedi achosi colli’r St Kevin, na chyfrannu at hynny.[[travel]]",
    "Ysgrifennodd R. W. O’Sullivan, arolygydd damweiniau llywodraeth Iwerddon, yn ei atgofion na allai dderbyn mai’r cynnwrf yn yr awyr oedd yr unig achos, ac na allai’r arolygydd o Brydain ychwaith.[[travel]] Gofynnwyd y cwestiynau eto ers hynny. Gan ei athro, pan oedd tuag wyth oed, y clywodd Gavin Walsh o Sligo am y St Kevin, ac ni ollyngodd y peth byth. Rhoddodd dair blynedd ar ddeg i dri llyfr ar yr hediad a’r ymchwiliad iddo. Pan lansiwyd y trydydd, ym mis Medi 2023, yng Nghymru y bu hynny, a theuluoedd y meirw yno, a phobl a fu’n dystion y noson honno.[[mercy,fii]]",
    "## Y Garreg a’r Goeden",
    "Wyth oed oedd John Ellis Roberts y gaeaf hwnnw, ac ym Mlaenau Ffestiniog yr oedd yn byw. Tyfodd i fod yn brif warden y Parc Cenedlaethol, a helpodd i roi tîm achub mynydd i Lanberis ac i gael cartref iddo yn Nant Peris. Y mynyddoedd oedd ei fywyd, a helpodd i achub llawer iawn o fywydau yno.[[mercy,grough]]",
    "Bob blwyddyn, ar 10 Ionawr, dringai i Gwm Edno. Aeth â llawer o bobl eraill yno hefyd. Iddo ef yn bennaf y mae’r diolch fod yno garreg.[[mercy]]",
    "!! sk-memorial",
    "Ar frigiad o graig y mae, ychydig bellter o’r gors. Gellid gweld cynffon yr awyren yno am flynyddoedd; mae’r Parc Cenedlaethol ers hynny wedi mynd â’r ffens a’r darnau oddi yno.[[peak,yard]] Ychydig o eiriau sydd ar y plac, yn Saesneg: i Dakota C-47 EI-AFL, y St Kevin, ddisgyn ger y fan hon ar noson 10 Ionawr 1952, ac i bawb ar ei bwrdd golli eu bywydau. Heddwch i’w llwch.[[peak]]",
    "Gerllaw mae un goeden fach. Bu sawl ymgais i gael rhywbeth i dyfu yn y tir hwnnw, heb ddim yn byw. Gweddw’r capten a blannodd hon, a bu fyw.[[mercy]]",
    "Ym mis Tachwedd 2001 ysgrifennodd perthynas i ddau o’r teithwyr at The Irish Times i ddod o hyd i’r teuluoedd eraill, er mwyn cael gwasanaeth ar yr hanner canmlwyddiant. Dylai fod i bob enwad, meddai’r llythyr, gan fod pobl y St Kevin wedi perthyn i amryw.[[letter]] Yr un flwyddyn rhoddodd Aer Lingus yr enw St Kevin ar awyren eto.[[travel]]",
    "Ym mis Gorffennaf 2014 daeth un o Chwiorydd Trugaredd o Iwerddon, Ena O’Donovan, i fyny drwy’r coed o Nant Gwynant gyda dwy ffrind a Gavin Walsh. Daniel O’Donovan oedd ei hewythr. Safasant wrth y goeden, a dweud gweddi dros y tri ar hugain, a thros y bobl a geisiodd helpu. Yna aethant i alw ar ŵr a oedd wedi codi’r alarwm y noson honno. Cawsant groeso cynnes ganddo.[[mercy]]",
    "O Iwerddon y cafodd Dolwyddelan ei enw ymhell cyn bod awyren. Cenhadwr a ddaeth dros y môr tua’r flwyddyn 600 oedd Gwyddelan, a’i rhoddodd.[[cite:g24-hp-dolwyddelan]]",
    "-> town-dolwyddelan.html | Dolwyddelan a’i gastell",
    "Roedd tri ar hugain o bobl ar eu ffordd ar draws y môr hwnnw yn 1952, ac nid oedd Cymru i fod yn ddim ond ychydig funudau o dywyllwch o dan yr adain. Cofiwyd amdanynt yn Eryri byth oddi ar hynny. Rhedodd ffermwr yn agos i filltir yn y glaw er eu mwyn, a daeth cant arall ar ei ôl i fyny’r mynydd. Cadwodd bachgen wyth oed eu dydd ar hyd ei oes. Mae’r ffordd i fyny’n dal i fynd o Nant Gwynant drwy’r coed i’r mynydd agored, ac yno y mae’r garreg a’r goeden fach.",
])

STORY = dict(id="aer-lingus-st-kevin-eryri-1952", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-dolwyddelan.html", "Dolwyddelan", "Dolwyddelan"), ("town-beddgelert.html", "Beddgelert", "Beddgelert"), ("town-llanberis.html", "Llanberis", "Llanberis")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 10 January 1952 an Aer Lingus Dakota, the St Kevin, was lost in Cwm Edno with all 23 aboard. A farmer from Nant Gwynant ran almost a mile through a gale to raise the alarm. The story of that night in Eryri, and of the people in Wales who have remembered it.",
  sumCy="Ar 10 Ionawr 1952 collwyd Dakota Aer Lingus, y St Kevin, yng Nghwm Edno gyda phob un o’r 23 ar ei bwrdd. Rhedodd ffermwr o Nant Gwynant bron filltir drwy’r storm i godi’r alarwm. Hanes y noson honno yn Eryri, a’r bobl yng Nghymru sydd wedi cadw’r cof.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"aer-lingus-st-kevin-eryri-1952": dict(cy_slug="aer-lingus-st-kevin-eryri-1952", picture="c:Llyn Gwynant (21892925581).jpg",
    related=[], subjects=["modern"], dwb=[],
    refs=[
      (_O, "Travel Extra", "Did turbulence cause Aer Lingus’s first air tragedy in 1952?", "Dublin, 28 May 2024",
       "The flight, the farmer and the court.", "Yr hediad, y ffermwr a’r llys.", _TRA),
      (_O, "Alan Clark", "Dakota EI-AFL, Cwm Edno, Conwy", "Peak District Air Accident Research, 2016",
       "Times, names, inquest and burial.", "Amserau, enwau, cwest a chladdu.", _PEA),
      (_O, "Daily Post", "60th anniversary of Aer Lingus disaster", "26 January 2012, quoting the Herald of 1952",
       "The searchers in the bog.", "Y chwilwyr yn y gors.", _H12),
      (_O, "Daily Post", "Memories of air disaster", "readers’ memories, first printed in the Herald, 2012",
       "Dolwyddelan, Llanberis and Blaenau Ffestiniog.", "Dolwyddelan, Llanberis a Blaenau Ffestiniog.", _MEM),
      (_O, "Andrew Forgrave", "Deadly plane crash in Snowdonia that killed 23 but left child’s doll unscathed", "Daily Post, 16 January 2022",
       "The yard at Caernarfon.", "Yr iard yng Nghaernarfon.", _D22),
      (_O, "David Powell", "The day a plane crashed into a Snowdonia hillside killing all 23 people on board", "Daily Post, 29 January 2023",
       "The words of the court.", "Geiriau’r llys.", _D23),
      (_O, "Ray Cleere", "Night 23 killed on a Welsh hillside", "Irish Independent, 8 January 2012",
       "The passengers and crew.", "Y teithwyr a’r criw.", _IND),
      (_O, "The Irish Times", "Aer Lingus Crash of 1952", "letter, 29 November 2001",
       "The call to the families.", "Yr alwad ar y teuluoedd.", _ITL),
      (_O, "Congregation of the Sisters of Mercy", "North Wales Pilgrim’s Way: A Pilgrimage With A Difference", "November 2014",
       "The stone, the tree and John Roberts.", "Y garreg, y goeden a John Roberts.", _MER),
      (_O, "grough", "Llanberis team founder John Ellis Roberts", "18 July 2014",
       "The warden and the rescue team.", "Y warden a’r tîm achub.", _GRO),
      (_O, "Aerofilms, for the Ministry of Civil Aviation", "View of crash site of an Aer Lingus Dakota, WAW041516", "Britain from Above, 14 January 1952",
       "Cwm Edno from the air, four days after.", "Cwm Edno o’r awyr, bedwar diwrnod wedyn.", _BFA),
      (_O, "FlyingInIreland.com", "Shamrock 165: The Unknown Crash", "29 December 2023",
       "Gavin Walsh’s three books.", "Tri llyfr Gavin Walsh.", _FII),
    ])}
