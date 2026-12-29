"""Britain's first Post Bus, Llanidloes and Llangurig, 20 February 1967: a long read (story-first-post-bus-llanidloes.html,
/en/long-reads/first-post-bus-llanidloes, /cy/erthyglau/bws-post-cyntaf-llanidloes). For 20 February.

Read for this page (no Wikipedia): Hansard 1956, 1962, 1964, 1966, 1967, 1968, 1969, 1972, 1973, 1975, 1977 and 1991 (api.parliament.uk),
The Postal Museum's own Flickr caption, transportticket.com, the Northern Times (27 July 2024), Spott in the East Lothian Fourth Statistical Account (el4.org.uk), Swiss Post,
the Dictionary of Welsh Biography (Emlyn Hooson), Victorian Llanidloes (Powys), bustimes.org, covercollecting.com, and the site's own cited
pages on the Mid-Wales Railway, Llangurig and Pryce Pryce-Jones.
Refused, so left alone: postalmuseum.org, Commercial Motor's archive, Museum Wales, RCHS, the Press and Journal, Rail Forums, Coflein, Scotsman.
What only those give (the make of the van, the driver's name, the fare, the seven seats, the last run of 2006) is left off the page.
Left off as slips in the sources: Tony Benn as Postmaster General in 1967 (Edward Short was, Hansard 30 November 1966); Lord Hooson's
"Lord Thomas was the Secretary of State at the time" (1991); a post bus "in Machynlleth" (Hansard, 27 November 1969).
"""
from lrkit import PD, SA2, SA4, fig, sources

_O, _B = "p", "b"
_src, _own = sources("pb-")
_A = "https://api.parliament.uk/historic-hansard/"
_H66 = _A + "written-answers/1966/nov/30/passenger-transport-rural-areas"
_H68 = _A + "written-answers/1968/jan/25/postal-minibus-service-mid-wales"
_H69 = _A + "written-answers/1969/jun/19/postal-buses-rural-wales"
_H73 = _A + "lords/1973/oct/18/postal-bus-services"
_H91 = _A + "lords/1991/mar/05/wales-the-social-infrastructure"
_FL = "https://www.flickr.com/photos/postalheritage/3417401061"
_TT = "https://transportticket.com/royalmail"
_DW = "https://biography.wales/article/s8-HOOS-EML-1925"
_SW = "https://www.post.ch/en/about-us/profile/the-history-of-swiss-post/1906-swiss-post-in-motion-the-first-postbus"


def _hz(key, en, cy, title, note, note_cy, path):
    return _src(key, "Hansard, " + en, "Hansard, " + cy, title, "Hansard, " + en, "Hansard, " + cy, note, note_cy, path if path.startswith("http") else _A + path)


FIGS = {
    "postbus-llanidloes": fig("Old Market Hall, Llanidloes, Powys.jpg", "Rosser1954", SA4,
        "The Old Market Hall in the middle of Llanidloes, the town where Britain’s Postbus service began on 20 February 1967",
        "Yr Hen Neuadd Farchnad yng nghanol Llanidloes, y dref lle dechreuodd gwasanaeth Bws Post Prydain ar 20 Chwefror 1967", 1280, 719),
    "postbus-train": fig("Rhayader station with local Mid-Wales line train geograph-2540449-by-Ben-Brooksbank.jpg", "Ben Brooksbank", SA2,
        "A local train of the Mid-Wales line at Rhayader station, on the railway that closed at the end of 1962",
        "Trên lleol lein Canolbarth Cymru yng ngorsaf Rhaeadr Gwy, ar y rheilffordd a gaewyd ddiwedd 1962", 1280, 731),
    "postbus-llangurig": fig("A view of Llangurig from Bryncylla NLW3361465.jpg", "John Thomas", PD,
        "Llangurig from Bryncylla, photographed by John Thomas in the 1880s: the village at the other end of the Post Bus route",
        "Llangurig o Fryncylla, llun gan John Thomas o’r 1880au: y pentref ym mhen arall taith y Bws Post", 500, 379),
}

CITES = dict([
    _src("fl", "The Postal Museum", "Yr Amgueddfa Bost", "Postbus: Dodge Spacevan 2090P (1983)", "The Postal Museum, on Flickr, 2009", "Yr Amgueddfa Bost, ar Flickr, 2009",
         "‘On 20th February 1967 the first Royal Mail Postbus service commenced at Llanidloes, Mid Wales.’", "Dechrau gwasanaeth cyntaf Bws Post y Post Brenhinol yn Llanidloes ar 20 Chwefror 1967.", _FL),
    _src("tt", "Transport Ticket, Royal Mail Post Bus", "Transport Ticket, Bws Post y Post Brenhinol", "Royal Mail Post Bus", "transportticket.com", "transportticket.com",
         "The first route, the tickets made of stamps, more than 200 routes, and the last years.", "Y daith gyntaf, y tocynnau o stampiau, dros 200 o deithiau, a’r blynyddoedd olaf.", _TT),
    _src("nt", "The Northern Times, 27 July 2024", "The Northern Times, 27 Gorffennaf 2024", "Changing times reduces services communities have relied on for years", "Mark Gilbert, The Northern Times, 27 July 2024", "Mark Gilbert, The Northern Times, 27 Gorffennaf 2024",
         "A Bettyhill postman on Susan Macleod and the last bus from Lairg to Tongue.", "Postmon o Bettyhill ar Susan Macleod a’r bws olaf o Lairg i Tongue.", "https://www.northern-times.co.uk/news/mark-gilbert-royal-mail-is-axing-the-services-our-communiti-356168/"),
    _src("el", "East Lothian Fourth Statistical Account, Spott", "East Lothian Fourth Statistical Account, Spott", "Spott: Transport and police", "East Lothian Fourth Statistical Account, 1945–2000", "East Lothian Fourth Statistical Account, 1945–2000",
         "The Post Bus of 1968, the first in Scotland, and its times.", "Bws Post 1968, y cyntaf yn yr Alban, a’i amserau.", "https://el4.org.uk/parish/spott/spott-transport-police/"),
    _src("sw", "Swiss Post", "Post y Swistir", "1906: Swiss Post in motion, the first Postbus", "Swiss Post", "Post y Swistir",
         "Bern to Detligen in 1906, the army trucks, and the horn of the Alpine buses.", "Bern i Detligen yn 1906, lorïau’r fyddin, a chorn bysiau’r Alpau.", _SW),
    _src("dw", "Dictionary of Welsh Biography, Emlyn Hooson", "Y Bywgraffiadur Cymreig, Emlyn Hooson", "HOOSON, HUGH EMLYN (1925–2012), Liberal politician and public figure", "J. Graham Jones, Dictionary of Welsh Biography, 2013", "J. Graham Jones, Y Bywgraffiadur Cymreig, 2013",
         "The Member for Montgomeryshire, his farm at Llanidloes, and his Bill for a Welsh Parliament.", "Yr Aelod dros Sir Drefaldwyn, ei fferm yn Llanidloes, a’i Fesur dros Senedd i Gymru.", _DW),
    _src("vl", "Victorian Llanidloes", "Llanidloes Oes Victoria", "Map of Llangurig in 1903", "Powys Digital History Project", "Prosiect Hanes Digidol Powys",
         "By 1903 the railway and the tollgates had both gone from the village.", "Erbyn 1903 roedd y rheilffordd a’r tollbyrth ill dau wedi mynd o’r pentref.", "http://history.powys.org.uk/school1/llanidloes/6ingurig.shtml"),
    _src("bt", "Bus Times, Llangurig", "Bus Times, Llangurig", "Llangurig", "bustimes.org, December 2026", "bustimes.org, Rhagfyr 2026",
         "The buses that stop in the village today.", "Y bysiau sy’n aros yn y pentref heddiw.", "https://bustimes.org/localities/E0054613"),
    _src("cc", "Cover Collecting", "Cover Collecting", "1967 Britain’s First Mail Bus Llangurig to Llanidloes Commemorative Cover", "covercollecting.com", "covercollecting.com",
         "An envelope kept from the first year, with the Llanidloes date stamp.", "Amlen a gadwyd o’r flwyddyn gyntaf, a stamp dyddiad Llanidloes arni.", "https://www.covercollecting.com/thematic-covers/transport-travel/buses-coaches.html"),
    _hz("h56", "24 April 1956", "24 Ebrill 1956", "Transport (Rural Areas)", "A ride in a post van in the north of Scotland in about 1931.", "Taith mewn fan bost yng ngogledd yr Alban tua 1931.", "commons/1956/apr/24/transport-rural-areas"),
    _hz("h62", "5 June 1962", "5 Mehefin 1962", "Mid-Wales", "Three hundred Montgomeryshire families and the closing of the railways.", "Tri chant o deuluoedd Sir Drefaldwyn a chau’r rheilffyrdd.", "commons/1962/jun/05/mid-wales"),
    _hz("h64a", "7 February 1964", "7 Chwefror 1964", "Development in Rural Areas", "Hooson on Llanidloes, the hospital, the leather factory and the empty hills.", "Hooson ar Lanidloes, yr ysbyty, y ffatri ledr a’r bryniau gwag.", "commons/1964/feb/07/development-in-rural-areas"),
    _hz("h64b", "27 April 1964", "27 Ebrill 1964", "Postal Deliveries, Llanidloes", "Complaints of late letters and parcels.", "Cwynion am lythyrau a pharseli hwyr.", "written_answers/1964/apr/27/postal-deliveries-llanidloes"),
    _hz("h64c", "8 June 1964", "8 Mehefin 1964", "Post-Mark, Llanidloes", "The town’s postmark given up to save about £100 a year.", "Rhoi’r gorau i farc post y dref i arbed tua £100 y flwyddyn.", "written_answers/1964/jun/08/post-mark-llanidloes"),
    _hz("h66a", "25 January 1966", "25 Ionawr 1966", "Rural Bus Services", "Hooson asks that councils may help country buses.", "Hooson yn gofyn am hawl i gynghorau helpu bysiau’r wlad.", "written_answers/1966/jan/25/rural-bus-services"),
    _hz("h66b", "16 November 1966", "16 Tachwedd 1966", "Bus Services (Wales and Monmouthshire)", "226 bus services gone in Wales in under three years.", "Colli 226 o wasanaethau bws yng Nghymru mewn llai na thair blynedd.", "written_answers/1966/nov/16/bus-services-wales-and-monmouthshire"),
    _hz("h66c", "30 November 1966", "30 Tachwedd 1966", "Passenger Transport (Rural Areas)", "The Postmaster-General names the route.", "Y Postfeistr Cyffredinol yn enwi’r daith.", _H66),
    _hz("h67", "25 October 1967", "25 Hydref 1967", "Highland Transport Board", "Specially constructed mail vehicles, and no route yet in the Highlands.", "Cerbydau post wedi eu hadeiladu’n arbennig, a dim taith eto yn yr Ucheldiroedd.", "written-answers/1967/oct/25/highland-transport-board"),
    _hz("h68", "25 January 1968", "25 Ionawr 1968", "Postal Minibus Service (Mid-Wales)", "‘Still experimental’.", "Arbrawf o hyd.", _H68),
    _hz("h68b", "1 May 1968", "1 Mai 1968", "Experimental Mailbus Services", "Three trial services running, and one to come in East Lothian.", "Tri gwasanaeth prawf yn rhedeg, ac un i ddod yn Nwyrain Lothian.", "written-answers/1968/may/01/experimental-mailbus-services"),
    _hz("h72", "8 February 1972", "8 Chwefror 1972", "Postal/Passenger Services in Rural Scotland", "The bus between Dunbar and Innerwick, running since 1968.", "Y bws rhwng Dunbar ac Innerwick, yn rhedeg er 1968.", "lords/1972/feb/08/postalpassenger-services-in-rural"),
    _hz("h69a", "19 June 1969", "19 Mehefin 1969", "Postal Buses (Rural Wales)", "Hooson on the success of the Llanidloes bus.", "Hooson ar lwyddiant bws Llanidloes.", _H69),
    _hz("h69b", "27 November 1969", "27 Tachwedd 1969", "Rural Bus Services", "John Mackintosh on what a post bus can and cannot do.", "John Mackintosh ar yr hyn a all bws post ei wneud, a’r hyn na all.", "commons/1969/nov/27/rural-bus-services"),
    _hz("h73", "18 October 1973", "18 Hydref 1973", "Postal Bus Services", "Thirty-two services, one of them in Wales, and the four conditions.", "Deuddeg ar hugain o wasanaethau, un ohonynt yng Nghymru, a’r pedwar amod.", _H73),
    _hz("h75", "30 June 1975", "30 Mehefin 1975", "Western Isles (Postbuses)", "Four routes in the islands.", "Pedair taith yn yr ynysoedd.", "written-answers/1975/jun/30/western-isles-postbuses"),
    _hz("h77", "16 November 1977", "16 Tachwedd 1977", "The Post Office", "‘Postbuses?’", "Bysiau post?", "lords/1977/nov/16/the-post-office"),
    _hz("h91", "5 March 1991", "5 Mawrth 1991", "Wales: the Social Infrastructure", "Lord Hooson on the first post bus, still running.", "Yr Arglwydd Hooson ar y bws post cyntaf, yn rhedeg o hyd.", _H91),
])

TITLE = "Britain’s First Post Bus Ran from Llanidloes to Llangurig"
TITLE_CY = "O Lanidloes i Langurig: Bws Post Cyntaf Prydain"

P_EN = _own([
    "On Monday 20 February 1967 the mail went from Llanidloes to Llangurig, as it always had. What was new was that people could go with it. The mail van on that road had been taken off, and a minibus had been put in its place. It carried the letters, and it carried anybody who wanted to go.[[fl,h66c]]",
    "It was the first Postbus service that Royal Mail ever ran.[[fl]] The routes that came after it numbered more than two hundred, in the countryside of Wales, England and Scotland, and out as far as the Western Isles.[[tt,h75]] They all go back to one short road in Montgomeryshire.",
    "|| Started | 20 February 1967",
    "|| Route | Llanidloes to Llangurig, Montgomeryshire",
    "|| Announced | 30 November 1966, by Edward Short, the Postmaster-General",
    "|| Pressed for by | Emlyn Hooson, Member of Parliament for Montgomeryshire",
    "|| Post buses in Britain in 1973 | 32, one of them in Wales",
    "|| At its height | More than 200 routes",
    "|| Last in Wales | 2009",
    "|| Last in Britain | Lairg to Tongue, Sutherland, 19 August 2017",
    "## Two Rivers and a Road",
    "Llanidloes stands on the Severn. The road south-west out of the town goes over to the Wye, and the first village it comes to there is Llangurig, with the church of Saint Curig above the river. Llangurig was one of the largest parishes in Wales. When it was measured in the nineteenth century it came to about fifty thousand acres, and thirty-seven thousand of them were common land.[[cite:lg-gurig-hamer]]",
    "!! postbus-llangurig",
    "A railway came to the village once. By the 1870s the Manchester and Milford company had built a line out to it from Llanidloes, on the way, as it hoped, to the sea.[[cite:lg-gurig-hamer,mwr-wrrc]] It never got over the mountains.[[cite:mwr-geo-llanidloes]] By 1903 the rails had gone from Llangurig, and so had the old tollgates. The people had better roads and no tolls to pay, but it was a long way to a train.[[vl]]",
    "-> story-llangurig.html | Llangurig, the story of a mountain parish",
    "The nearest station was in Llanidloes, and that was a fine one. Three railway companies were to have met there, and the building was made big enough for the offices of them all.[[cite:mwr-geo-llanidloes]] From there the trains ran north to Moat Lane, and south over the hills to Rhayader, Builth Wells and Brecon.[[cite:mwr-wrrc,mwr-closed]] As long as they ran, a Llangurig family who could get to Llanidloes could get to anywhere.",
    "## The Trains Go",
    "In 1962 the British Transport Commission proposed to close all four lines into Brecon. The Mid-Wales line, through Llanidloes, was one of them.[[cite:mwr-hansard62]]",
    "Nobody had to tell Parliament that trains carry more than people. Tudor Watkins, the Member for Breconshire and Radnorshire, asked in July of that year what was going to happen to the letters and parcels. He was told that the post would go on much as before, with a few changes to the times.[[cite:mwr-hansard62]]",
    "The last ordinary trains ran on Saturday 29 December 1962. Twenty-seven stations and halts were closed.[[cite:mwr-closed,mwr-hansard63]] Buses were to run instead of the trains. The Minister of Transport had made that a condition. But it was a hard winter, and within weeks the weather had stopped the bus from getting through to St Harmon. The parish council wrote to ask for the railway back.[[cite:mwr-hansard63]]",
    "!! postbus-train",
    "They did not get it. In 1964 the Minister had to agree that the buses between Brecon and Newtown were not enough, and that people were suffering by it. He told the railways to put on more.[[cite:mwr-hansard64]]",
    "-> story-mid-wales-railway.html | The Lost Line: the Mid-Wales Railway",
    "## The Member for Montgomeryshire",
    "In May 1962, in the middle of all this, the county elected a new Member of Parliament. Emlyn Hooson was thirty-seven, a barrister and a Liberal. He was a Denbighshire man, and Cymraeg (Welsh) was his first language. He had married Shirley Hamer of Llanidloes, and he made his home in the town and farmed there.[[dw]] He called it ‘my own town of Llanidloes’ in the House of Commons.[[h64a]]",
    "He was on his feet about the railways within a month. Three hundred families in Montgomeryshire got their living from them, he said, and something had to be done before those families moved away.[[h62]]",
    "The hills had been losing their people for sixty years. In February 1964 he gave the House the figures. There were more people in Wales as a whole than there had been in 1901, by a third. In the five counties of mid Wales there were seventeen in every hundred fewer. The best export of his constituency, he said, was its clever children.[[h64a]]",
    "He told the House about Llanidloes too. There had long been a good meat trade in the town, and a leather factory had been set up to use the hides. During the war refugees came there from Germany who knew how to make handbags. They were given the attic of the factory to work in. By 1964 they had a factory of their own, and there were about 120 people in it.[[h64a]]",
    "The town had work to offer, then. Getting about was another matter. There was a plan to close the hospital at Llanidloes and send the patients to Aberystwyth, thirty miles off across Plynlimon. There was no railway between the two. He believed there was a bus, on Saturdays.[[h64a]]",
    "-> town-llanidloes.html | Llanidloes, the first town on the Severn",
    "## Letters and Parcels",
    "Hooson kept a close eye on the post. This is a part of Wales that had done great things with it. Down the valley at Newtown, Pryce Pryce-Jones had started to sell Welsh flannel by post in 1861, and he became a pioneer of mail order for the whole world.[[cite:g33-bbc-ppj-2020,pryce-storipowys]]",
    "-> person-pryce-pryce-jones.html | Pryce Pryce-Jones, the mail-order pioneer of Newtown",
    "In April 1964 he complained to the Postmaster-General that letters and parcels were reaching the Llanidloes district late, time after time.[[h64b]] In June he asked about the postmark. Letters posted in the town were no longer stamped with its name, for the work had been moved to Newtown. He wanted to know how much the Post Office was saving by it. The answer was about a hundred pounds a year.[[h64c]]",
    "And there were the buses. In January 1966 he asked for councils to be given the right to help country buses with money, where people had to have a bus and it could never pay.[[h66a]] In November he asked how many bus services Wales had lost since the start of 1964. The answer covered 1 January 1964 to 31 October 1966 and included Monmouthshire. In that time 226 services were withdrawn and 117 new ones began.[[h66b]]",
    "But one thing on wheels still went to every village. It was the post van. It was out in the early morning, and often in the afternoon and the evening as well, and all it had in it was a driver and the mail. As one Member of Parliament put it a few years later, the man and the petrol were being paid for already.[[h69b]]",
    "## An Idea from the Alps",
    "In Switzerland the post had always carried passengers. The mail coaches took them over the mountain passes in the days of horses. In 1906 the Swiss post office put a motor bus with fourteen seats on the road between Bern and Detligen. The buses broke down, and they cost a great deal to run. Then, after the First World War, it bought forty army lorries and made buses of them, and from the 1920s the post bus went over the high Alps, sounding a horn with three notes at every blind corner.[[sw]]",
    "There had been something like it in Britain, here and there. A Member of Parliament remembered getting a lift in a post van in the far north of Scotland in about 1931. It had two or three seats in the front, and it was how people there got about.[[h56]] That was one van on one road. A service planned for passengers was still to come.",
    "Hooson wanted one. Many years afterwards he told the House of Lords how it came about. ‘When I was the Member of Parliament for Montgomeryshire years ago,’ he said, ‘I pressed in my early days for post buses on the lines of the Swiss.’[[h91]]",
    "On 30 November 1966 the Postmaster-General, Edward Short, was asked how the plan to use postal vans for passengers was coming on. He gave his answer in two sentences. ‘I hope to be able to start a service in the New Year, between Llanidloes and Llangurig in Montgomeryshire. A mail van used on this route will be replaced by a mini-bus.’[[h66c]]",
    "## 20 February 1967",
    "He kept to it. The service began at Llanidloes on 20 February.[[fl]]",
    "!! postbus-llanidloes",
    "It was a new thing, and people knew it. Special envelopes were printed for Britain’s First Mail Bus, Llangurig to Llanidloes, and stamped with the date at Llanidloes. Collectors still buy and sell them.[[cc]]",
    "The way the post buses worked was simple. They went where the mail went, when the mail went. As a rule there were two runs a day, out in the morning with the letters and round again in the afternoon to collect. There was no need to stand at a bus stop. Anybody on the road could put a hand out, and if it was safe to stop, the postman stopped. On some of the buses the tickets were made with postage stamps.[[tt]]",
    "It was called an experiment. In October Parliament was told that the Postmaster-General had agreed to carry passengers on a number of trial routes, in mail vehicles made for the job.[[h67]] In January 1968 Hooson asked if the rest of mid Wales could have the same. Not at present, he was told. The Llangurig bus was ‘still experimental’.[[h68]]",
    "He tried again in June 1969. This time he put the word ‘success’ into his question. Everybody could see that the bus from Llanidloes to Llangurig was a success, so would the Postmaster-General now give one to the rest of Montgomeryshire, and to the rest of rural Wales? The answer was five words long. ‘We have no immediate plans.’[[h69a]]",
    "## What the Scots Did",
    "In Scotland they took it up. By May 1968 there were three trial services running in Britain, and the Post Office was getting ready for one in East Lothian, on a route that the county council had suggested.[[h68b]] It ran between Innerwick, Spott and Dunbar, and it was the first post bus in Scotland. It left Spott at ten in the morning, Monday to Saturday, and came back from Dunbar at two.[[el,h72]]",
    "The local Member there was John Mackintosh. He was glad to have it, and he saw at once what was wrong with it. The bus went out in the morning at the pace of a postman, stopping all the way, and then it came quickly back. The villagers wanted it the other way about. They wanted to be in town early and home at night. He thought that a good many of them would not mind having their letters later, if they could have a bus when they needed one.[[h69b]]",
    "By October 1973 there were thirty-two post buses in Britain. Twenty-six were in Scotland and five were in England. Wales had one.[[h73]]",
    "The government explained in the House of Lords why there were not more. There were four conditions. The bus had to fit in with the work of the Post Office. The local council had to pay whatever extra it cost. There had to be a clear need for it. And it must not take passengers from any other bus.[[h73]]",
    "By 1975 there were four in the Western Isles alone. One of them ran to the airport on Benbecula, and another to the airport at the north end of Barra.[[h75]] Not everyone at Westminster had noticed. In November 1977, in a debate about the Post Office, Lord Trefgarne said that he wished to raise the question of postbuses. ‘Postbuses?’ said the minister. ‘Postbuses,’ said Lord Trefgarne. ‘I will explain what they are to the noble Lord.’[[h77]] The one at Llanidloes had been running for ten years.",
    "## Still Running",
    "It went on running. Emlyn Hooson lost his seat in 1979 and went to the House of Lords, and he kept his home and his farm at Llanidloes.[[dw]] On 5 March 1991 he stood up there to speak about the state of country buses in Wales. There were villages, he said, that children and old people could not get out of.[[h91]]",
    "‘We had the first post bus provided between Llanidloes and Llangurig,’ he told them. ‘That post bus still runs today. But how many more post buses have been run in Wales? Why were they not extended?’[[h91]] It had been on the road for twenty-four years.",
    "They were extended, in the end. In their best years there were more than two hundred routes in England, Scotland and Wales, and in many places the post bus was the only bus there was.[[tt]] The Postal Museum has one of the vehicles in its collection, a Dodge van of 1983 that worked in Kent, and it tells visitors that the story started at Llanidloes.[[fl]]",
    "Three things ended it. There was less mail to carry, there were few passengers, and there was not enough money.[[tt]] From 2005 the routes were given up one after another. The last three in Wales stopped in 2009. By 2016 there was one left in the whole of Britain, in the north of Scotland, from Lairg to Tongue. It was carrying about three passengers a week.[[tt]]",
    "It had carried local people and tourists, bicycles and farm supplies along with the mail. Susan Macleod was at the wheel when it ran for the last time, on 19 August 2017.[[nt,tt]] It was fifty years and six months since the first.",
    "Emlyn Hooson did not live to see that. He died in February 2012, one day after the forty-fifth birthday of the bus he had asked for. Hundreds of people stood along the streets of Llanidloes on the day of his funeral.[[dw]]",
    "There is a bus through Llangurig today, from Aberystwyth over the mountain to Llanidloes and Newtown, and another that comes up the Wye from Llandrindod Wells and Rhayader. One of the places where it stops in the village is the Post Office.[[bt]]",
    "The railway had gone, and the buses were going. What was left on the road was the postman, and a town and a village in Montgomeryshire were the first in Britain to have a service in which he took the people along with the letters. It was a good idea when it came to Llanidloes in 1967, and two hundred other routes followed it.[[fl,tt]]",
])

P_CY = _own([
    "Ddydd Llun 20 Chwefror 1967 aeth y post o Lanidloes i Langurig, fel y gwnâi erioed. Yr hyn oedd yn newydd oedd y gallai pobl fynd gydag ef. Roedd y fan bost ar y ffordd honno wedi ei thynnu oddi arni, a bws mini wedi ei roi yn ei lle. Cariai’r llythyrau, a chariai bwy bynnag a ddymunai fynd.[[fl,h66c]]",
    "Hwn oedd y gwasanaeth Bws Post cyntaf i’r Post Brenhinol ei redeg erioed.[[fl]] Daeth dros ddau gant o deithiau ar ei ôl, yng nghefn gwlad Cymru, Lloegr a’r Alban, ac allan cyn belled ag Ynysoedd y Gorllewin.[[tt,h75]] Mae pob un yn mynd yn ôl at un ffordd fer yn Sir Drefaldwyn.",
    "|| Dechrau | 20 Chwefror 1967",
    "|| Taith | Llanidloes i Langurig, Sir Drefaldwyn",
    "|| Cyhoeddi | 30 Tachwedd 1966, gan Edward Short, y Postfeistr Cyffredinol",
    "|| Pwy a bwysodd amdano | Emlyn Hooson, Aelod Seneddol Sir Drefaldwyn",
    "|| Bysiau post Prydain yn 1973 | 32, un ohonynt yng Nghymru",
    "|| Yn ei anterth | Dros 200 o deithiau",
    "|| Yr olaf yng Nghymru | 2009",
    "|| Yr olaf ym Mhrydain | Lairg i Tongue, Sutherland, 19 Awst 2017",
    "## Dwy Afon a Ffordd",
    "Ar lan Hafren y saif Llanidloes. Mae’r ffordd tua’r de-orllewin o’r dref yn croesi at afon Gwy, a’r pentref cyntaf a ddaw yno yw Llangurig, ac eglwys Sant Curig uwchben yr afon. Llangurig oedd un o blwyfi mwyaf Cymru. Pan fesurwyd ef yn y bedwaredd ganrif ar bymtheg roedd ynddo tua hanner can mil o aceri, a dwy fil ar bymtheg ar hugain ohonynt yn dir comin.[[cite:lg-gurig-hamer]]",
    "!! postbus-llangurig",
    "Daeth rheilffordd i’r pentref unwaith. Erbyn y 1870au roedd cwmni’r Manchester and Milford wedi adeiladu lein ato o Lanidloes, ar y ffordd, fel y gobeithiai, i’r môr.[[cite:lg-gurig-hamer,mwr-wrrc]] Ni chroesodd y mynyddoedd erioed.[[cite:mwr-geo-llanidloes]] Erbyn 1903 roedd y cledrau wedi mynd o Langurig, a’r hen dollbyrth hefyd. Roedd gan y bobl well ffyrdd a dim tollau i’w talu, ond roedd yn bell i drên.[[vl]]",
    "-> story-llangurig.html | Llangurig, hanes plwyf mynyddig",
    "Yn Llanidloes yr oedd yr orsaf agosaf, ac un wych oedd honno. Bwriadwyd i dri chwmni rheilffordd gyfarfod yno, a gwnaed yr adeilad yn ddigon mawr i swyddfeydd y tri.[[cite:mwr-geo-llanidloes]] Oddi yno rhedai’r trenau tua’r gogledd i Moat Lane, a thua’r de dros y bryniau i Raeadr Gwy, Llanfair-ym-Muallt ac Aberhonddu.[[cite:mwr-wrrc,mwr-closed]] Tra rhedent, gallai teulu o Langurig a gyrhaeddai Lanidloes gyrraedd unrhyw le.",
    "## Y Trenau’n Mynd",
    "Yn 1962 cynigiodd Comisiwn Trafnidiaeth Prydain gau’r pedair lein i Aberhonddu i gyd. Roedd lein Canolbarth Cymru, drwy Lanidloes, yn un ohonynt.[[cite:mwr-hansard62]]",
    "Nid oedd angen dweud wrth y Senedd fod trenau’n cario mwy na phobl. Gofynnodd Tudor Watkins, yr Aelod dros Frycheiniog a Maesyfed, ym mis Gorffennaf y flwyddyn honno beth a ddigwyddai i’r llythyrau a’r parseli. Dywedwyd wrtho yr âi’r post yn ei flaen yn debyg iawn i’r arfer, gydag ambell newid yn yr amserau.[[cite:mwr-hansard62]]",
    "Rhedodd y trenau cyffredin olaf ddydd Sadwrn 29 Rhagfyr 1962. Caewyd saith ar hugain o orsafoedd ac arosfannau.[[cite:mwr-closed,mwr-hansard63]] Bysiau oedd i redeg yn lle’r trenau. Gwnaethai’r Gweinidog Trafnidiaeth hynny’n amod. Ond gaeaf caled oedd ef, ac ymhen wythnosau roedd y tywydd wedi atal y bws rhag cyrraedd Saint Harmon. Ysgrifennodd y cyngor plwyf i ofyn am y rheilffordd yn ôl.[[cite:mwr-hansard63]]",
    "!! postbus-train",
    "Ni chawsant hi. Yn 1964 bu’n rhaid i’r Gweinidog gytuno nad oedd digon o fysiau rhwng Aberhonddu a’r Drenewydd, a bod pobl yn dioddef o’r herwydd. Dywedodd wrth y rheilffyrdd am roi rhagor.[[cite:mwr-hansard64]]",
    "-> story-mid-wales-railway.html | Y Lein a Gollwyd: Rheilffordd Canolbarth Cymru",
    "## Yr Aelod dros Sir Drefaldwyn",
    "Ym mis Mai 1962, yng nghanol hyn i gyd, etholodd y sir Aelod Seneddol newydd. Dwy ar bymtheg ar hugain oed oedd Emlyn Hooson, yn fargyfreithiwr ac yn Rhyddfrydwr. Gŵr o Sir Ddinbych oedd ef, a Chymraeg oedd ei iaith gyntaf. Roedd wedi priodi Shirley Hamer o Lanidloes, a gwnaeth ei gartref yn y dref a ffermio yno.[[dw]] Ei dref ef ei hun y galwai Lanidloes yn Nhŷ’r Cyffredin.[[h64a]]",
    "Roedd ar ei draed ynghylch y rheilffyrdd o fewn mis. Roedd tri chant o deuluoedd yn Sir Drefaldwyn yn byw arnynt, meddai, a rhaid oedd gwneud rhywbeth cyn i’r teuluoedd hynny symud i ffwrdd.[[h62]]",
    "Bu’r bryniau’n colli eu pobl ers trigain mlynedd. Ym mis Chwefror 1964 rhoddodd y ffigurau i’r Tŷ. Roedd traean yn fwy o bobl yng Nghymru gyfan nag yn 1901. Yn y pum sir yn y canolbarth roedd dau ar bymtheg ym mhob cant yn llai. Allforyn gorau ei etholaeth, meddai, oedd ei phlant galluog.[[h64a]]",
    "Soniodd wrth y Tŷ am Lanidloes hefyd. Bu masnach gig dda yn y dref ers amser maith, a sefydlwyd ffatri ledr i ddefnyddio’r crwyn. Yn ystod y rhyfel daeth ffoaduriaid yno o’r Almaen a wyddai sut i wneud bagiau llaw. Rhoddwyd atig y ffatri iddynt i weithio ynddi. Erbyn 1964 roedd ganddynt eu ffatri eu hunain, a thua 120 o bobl ynddi.[[h64a]]",
    "Roedd gan y dref waith i’w gynnig, felly. Mater arall oedd mynd o le i le. Roedd cynllun i gau’r ysbyty yn Llanidloes ac anfon y cleifion i Aberystwyth, ddeng milltir ar hugain i ffwrdd dros Bumlumon. Nid oedd rheilffordd rhwng y ddau le. Credai fod bws, ar ddydd Sadwrn.[[h64a]]",
    "-> town-llanidloes.html | Llanidloes, y dref gyntaf ar Hafren",
    "## Llythyrau a Pharseli",
    "Cadwai Hooson lygad barcud ar y post. Mae hon yn rhan o Gymru a wnaethai bethau mawr ag ef. I lawr y dyffryn yn y Drenewydd roedd Pryce Pryce-Jones wedi dechrau gwerthu gwlanen Cymru drwy’r post yn 1861, a daeth yn arloeswr archebu drwy’r post i’r byd i gyd.[[cite:g33-bbc-ppj-2020,pryce-storipowys]]",
    "-> person-pryce-pryce-jones.html | Pryce Pryce-Jones, arloeswr archebu drwy’r post o’r Drenewydd",
    "Ym mis Ebrill 1964 cwynodd wrth y Postfeistr Cyffredinol fod llythyrau a pharseli’n cyrraedd ardal Llanidloes yn hwyr, dro ar ôl tro.[[h64b]] Ym mis Mehefin holodd am y marc post. Ni roddid enw’r dref mwyach ar y llythyrau a bostid ynddi, gan fod y gwaith wedi ei symud i’r Drenewydd. Roedd am wybod faint yr oedd Swyddfa’r Post yn ei arbed. Tua chanpunt y flwyddyn oedd yr ateb.[[h64c]]",
    "A dyna’r bysiau wedyn. Ym mis Ionawr 1966 gofynnodd am roi hawl i gynghorau helpu bysiau’r wlad ag arian, lle’r oedd yn rhaid i bobl gael bws ac na allai byth dalu.[[h66a]] Ym mis Tachwedd gofynnodd faint o wasanaethau bws yr oedd Cymru wedi eu colli er dechrau 1964. Roedd yr ateb yn cynnwys Sir Fynwy ac yn cwmpasu’r cyfnod rhwng 1 Ionawr 1964 a 31 Hydref 1966. Yn y cyfnod hwnnw rhoddwyd y gorau i 226 o wasanaethau a dechreuwyd 117 o rai newydd.[[h66b]]",
    "Ond roedd un peth ar olwynion yn dal i fynd i bob pentref. Y fan bost oedd honno. Byddai allan yn y bore bach, ac yn aml yn y prynhawn a’r nos hefyd, a’r cyfan oedd ynddi oedd gyrrwr a’r post. Fel y dywedodd un Aelod Seneddol ychydig flynyddoedd wedyn, telid eisoes am y dyn a’r petrol.[[h69b]]",
    "## Syniad o’r Alpau",
    "Yn y Swistir bu’r post yn cario teithwyr erioed. Âi’r goets bost â hwy dros fylchau’r mynyddoedd yn nyddiau’r ceffylau. Yn 1906 rhoddodd post y Swistir fws modur ac iddo bedair sedd ar ddeg ar y ffordd rhwng Bern a Detligen. Torrai’r bysiau i lawr, a chostient lawer i’w rhedeg. Yna, ar ôl y Rhyfel Byd Cyntaf, trodd ddeugain o lorïau’r fyddin yn fysiau, ac o’r 1920au ymlaen âi’r bws post dros yr Alpau uchel, gan ganu corn tri nodyn ar bob tro dall.[[sw]]",
    "Bu rhywbeth tebyg ym Mhrydain, yma ac acw. Cofiai Aelod Seneddol iddo gael ei gario mewn fan bost yng ngogledd pell yr Alban tua 1931. Roedd dwy neu dair sedd yn y tu blaen, a dyna sut yr âi pobl o le i le yno.[[h56]] Un fan ar un ffordd oedd honno. Roedd gwasanaeth wedi ei gynllunio at deithwyr eto i ddod.",
    "Roedd Hooson am gael un. Flynyddoedd lawer wedyn dywedodd wrth Dŷ’r Arglwyddi sut y bu. Pan oedd yn Aelod Seneddol Sir Drefaldwyn, meddai, pwysodd yn ei ddyddiau cynnar am fysiau post yn null y Swistir.[[h91]]",
    "Ar 30 Tachwedd 1966 gofynnwyd i’r Postfeistr Cyffredinol, Edward Short, sut yr oedd y cynllun i ddefnyddio faniau post ar gyfer teithwyr yn dod yn ei flaen. Atebodd mewn dwy frawddeg. Gobeithiai allu dechrau gwasanaeth yn y Flwyddyn Newydd, rhwng Llanidloes a Llangurig yn Sir Drefaldwyn. Byddai bws mini’n cymryd lle fan bost a ddefnyddid ar y daith.[[h66c]]",
    "## 20 Chwefror 1967",
    "Cadwodd at ei air. Dechreuodd y gwasanaeth yn Llanidloes ar 20 Chwefror.[[fl]]",
    "!! postbus-llanidloes",
    "Peth newydd oedd ef, a gwyddai pobl hynny. Argraffwyd amlenni arbennig ar gyfer Bws Post Cyntaf Prydain, Llangurig i Lanidloes, a’u stampio â’r dyddiad yn Llanidloes. Mae casglwyr yn eu prynu a’u gwerthu o hyd.[[cc]]",
    "Syml oedd ffordd y bysiau post o weithio. Aent lle’r âi’r post, pan âi’r post. Fel rheol roedd dwy daith y dydd, allan yn y bore â’r llythyrau ac o gwmpas eto yn y prynhawn i gasglu. Nid oedd angen sefyll wrth arhosfan. Gallai unrhyw un ar y ffordd godi llaw, ac os oedd yn ddiogel aros, arhosai’r postmon. Ar rai o’r bysiau defnyddid stampiau post i wneud y tocynnau.[[tt]]",
    "Arbrawf y gelwid ef. Ym mis Hydref dywedwyd wrth y Senedd fod y Postfeistr Cyffredinol wedi cytuno i gario teithwyr ar nifer o deithiau prawf, mewn cerbydau post a wnaed at y gwaith.[[h67]] Ym mis Ionawr 1968 gofynnodd Hooson a gâi gweddill y canolbarth yr un peth. Nid ar hyn o bryd, meddid wrtho. Arbrawf oedd bws Llangurig o hyd.[[h68]]",
    "Rhoddodd gynnig arall arni ym mis Mehefin 1969. Y tro hwn rhoddodd y gair ‘llwyddiant’ yn ei gwestiwn. Gallai pawb weld bod y bws o Lanidloes i Langurig yn llwyddiant, felly a roddai’r Postfeistr Cyffredinol un yn awr i weddill Sir Drefaldwyn, ac i weddill cefn gwlad Cymru? Pum gair o Saesneg oedd yr ateb. Nid oedd cynlluniau ar y gweill.[[h69a]]",
    "## Yr Hyn a Wnaeth yr Albanwyr",
    "Yn yr Alban y cydiwyd ynddo. Erbyn mis Mai 1968 roedd tri gwasanaeth prawf yn rhedeg ym Mhrydain, ac roedd Swyddfa’r Post yn paratoi un yn Nwyrain Lothian, ar daith a awgrymwyd gan y cyngor sir.[[h68b]] Rhedai rhwng Innerwick, Spott a Dunbar, a hwn oedd bws post cyntaf yr Alban. Gadawai Spott am ddeg y bore, o ddydd Llun i ddydd Sadwrn, a deuai’n ôl o Dunbar am ddau.[[el,h72]]",
    "John Mackintosh oedd yr Aelod lleol yno. Roedd yn falch o’i gael, a gwelodd ar unwaith beth oedd o’i le arno. Âi’r bws allan yn y bore wrth bwysau postmon, gan aros yr holl ffordd, ac yna deuai’n ôl yn gyflym. Fel arall yr oedd y pentrefwyr am ei gael. Roeddent am fod yn y dref yn gynnar a gartref gyda’r nos. Tybiai na fyddai ots gan lawer ohonynt gael eu llythyrau’n hwyrach, pe caent fws pan oedd ei angen.[[h69b]]",
    "Erbyn mis Hydref 1973 roedd deuddeg ar hugain o fysiau post ym Mhrydain. Yn yr Alban yr oedd chwech ar hugain ohonynt, a phump yn Lloegr. Un oedd gan Gymru.[[h73]]",
    "Eglurodd y llywodraeth yn Nhŷ’r Arglwyddi pam nad oedd rhagor. Roedd pedwar amod. Rhaid oedd i’r bws gyd-fynd â gwaith Swyddfa’r Post. Rhaid oedd i’r cyngor lleol dalu beth bynnag a gostiai’n ychwanegol. Rhaid oedd bod angen amlwg amdano. Ac ni châi ddwyn teithwyr oddi ar unrhyw fws arall.[[h73]]",
    "Erbyn 1975 roedd pedwar yn Ynysoedd y Gorllewin yn unig. Âi un ohonynt i’r maes awyr ar Benbecula, ac un arall i’r maes awyr ym mhen gogleddol Barra.[[h75]] Nid pawb yn San Steffan oedd wedi sylwi. Ym mis Tachwedd 1977, mewn dadl am Swyddfa’r Post, dywedodd yr Arglwydd Trefgarne yr hoffai godi mater bysiau post. Bysiau post? meddai’r gweinidog. Bysiau post, meddai’r Arglwydd Trefgarne, ac fe eglurai iddo beth oeddent.[[h77]] Bu’r un yn Llanidloes yn rhedeg ers deng mlynedd.",
    "## Yn Rhedeg o Hyd",
    "Dal i redeg a wnaeth. Collodd Emlyn Hooson ei sedd yn 1979 ac aeth i Dŷ’r Arglwyddi, a chadwodd ei gartref a’i fferm yn Llanidloes.[[dw]] Ar 5 Mawrth 1991 cododd yno i siarad am gyflwr bysiau cefn gwlad Cymru. Roedd pentrefi, meddai, na allai plant a hen bobl fynd allan ohonynt.[[h91]]",
    "Rhwng Llanidloes a Llangurig, meddai wrthynt, y cafwyd y bws post cyntaf, ac roedd y bws hwnnw’n rhedeg o hyd. Ond faint yn rhagor o fysiau post a gafwyd yng Nghymru? Pam na chawsant eu hymestyn?[[h91]] Bu ar y ffordd ers pedair blynedd ar hugain.",
    "Eu hymestyn a gawsant, yn y diwedd. Yn eu blynyddoedd gorau roedd dros ddau gant o deithiau yng Nghymru, Lloegr a’r Alban, ac mewn llawer lle y bws post oedd yr unig fws.[[tt]] Mae un o’r cerbydau yng nghasgliad yr Amgueddfa Bost, fan Dodge o 1983 a fu’n gweithio yng Nghaint, ac mae’r amgueddfa’n dweud wrth ymwelwyr mai yn Llanidloes y dechreuodd yr hanes.[[fl]]",
    "Tri pheth a ddaeth â’r cyfan i ben. Roedd llai o bost i’w gario, ychydig oedd y teithwyr, ac nid oedd digon o arian.[[tt]] O 2005 ymlaen rhoddwyd y gorau i’r teithiau o un i un. Daeth y tair olaf yng Nghymru i ben yn 2009. Erbyn 2016 roedd un ar ôl ym Mhrydain gyfan, yng ngogledd yr Alban, o Lairg i Tongue. Tua thri theithiwr yr wythnos a gariai.[[tt]]",
    "Bu’n cario pobl leol a thwristiaid, beiciau a nwyddau fferm gyda’r post. Susan Macleod oedd wrth y llyw pan redodd am y tro olaf, ar 19 Awst 2017.[[nt,tt]] Roedd hanner canrif a chwe mis er y cyntaf.",
    "Ni fu Emlyn Hooson fyw i weld hynny. Bu farw ym mis Chwefror 2012, ddiwrnod ar ôl pen-blwydd y bws y gofynasai amdano yn bump a deugain. Safai cannoedd o bobl ar hyd strydoedd Llanidloes ar ddydd ei angladd.[[dw]]",
    "Mae bws drwy Langurig heddiw, o Aberystwyth dros y mynydd i Lanidloes a’r Drenewydd, ac un arall a ddaw i fyny dyffryn Gwy o Landrindod a Rhaeadr Gwy. Un o’r mannau lle mae’n aros yn y pentref yw Swyddfa’r Post.[[bt]]",
    "Roedd y rheilffordd wedi mynd, a’r bysiau’n mynd. Yr hyn oedd ar ôl ar y ffordd oedd y postmon, a thref a phentref yn Sir Drefaldwyn oedd y cyntaf ym Mhrydain i gael gwasanaeth lle’r âi ef â’r bobl gyda’r llythyrau. Syniad da oedd ef pan ddaeth i Lanidloes yn 1967, a dilynodd dau gant o deithiau eraill ef.[[fl,tt]]",
])

STORY = dict(id="first-post-bus-llanidloes", era="modern", art="book", mins=11, figs=FIGS, people=[], places=[],
  links=[("town-llanidloes.html", "Llanidloes", "Llanidloes"), ("story-mid-wales-railway.html", "The Mid-Wales Railway", "Rheilffordd Canolbarth Cymru"),
         ("story-llangurig.html", "Llangurig", "Llangurig")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 20 February 1967 a minibus took the mail from Llanidloes to Llangurig, and it took passengers too. It was the first of Royal Mail’s Postbuses. How the trains were lost, how the Member for Montgomeryshire pressed for a bus like the Swiss one, and how two hundred other routes followed.",
  sumCy="Ar 20 Chwefror 1967 aeth bws mini â’r post o Lanidloes i Langurig, ac aeth â theithwyr hefyd. Hwn oedd y cyntaf o Fysiau Post y Post Brenhinol. Sut y collwyd y trenau, sut y pwysodd Aelod Sir Drefaldwyn am fws fel un y Swistir, a sut y dilynodd dau gant o deithiau eraill.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"first-post-bus-llanidloes": dict(cy_slug="bws-post-cyntaf-llanidloes", picture="c:Old Market Hall, Llanidloes, Powys.jpg",
    related=["mid-wales-railway", "llangurig"], subjects=["modern"], dwb=[],
    refs=[
      (_O, "The Postal Museum", "Postbus: Dodge Spacevan 2090P (1983)", "Flickr, 2009",
       "The date of the first service, at Llanidloes.", "Dyddiad y gwasanaeth cyntaf, yn Llanidloes.", _FL),
      (_O, "Hansard", "Passenger Transport (Rural Areas)", "House of Commons, 30 November 1966, vol. 737",
       "The Postmaster-General names the route.", "Y Postfeistr Cyffredinol yn enwi’r daith.", _H66),
      (_O, "Hansard", "Postal Bus Services", "House of Lords, 18 October 1973",
       "How many there were, and the four conditions.", "Faint oedd ohonynt, a’r pedwar amod.", _H73),
      (_O, "Hansard", "Wales: the Social Infrastructure", "House of Lords, 5 March 1991",
       "Lord Hooson on the bus he pressed for.", "Yr Arglwydd Hooson ar y bws y pwysodd amdano.", _H91),
      (_O, "J. Graham Jones", "Hooson, Hugh Emlyn (1925–2012)", "Dictionary of Welsh Biography, 2013",
       "The life of the Member for Montgomeryshire.", "Hanes bywyd yr Aelod dros Sir Drefaldwyn.", _DW),
      (_O, "Transport Ticket", "Royal Mail Post Bus", "transportticket.com",
       "How the buses worked, and how they ended.", "Sut y gweithiai’r bysiau, a sut y daethant i ben.", _TT),
    ])}
