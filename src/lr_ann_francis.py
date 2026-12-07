"""The Ann Francis: Spanish Silver on Margam Sands, a ten-minute long read
(story-ann-francis.html, /en/long-reads/ann-francis, /cy/erthyglau/yr-ann-francis).
From the weekly Welsh discoveries check of 7 December 2026 (approved by Ifan the same morning): the brass combination
lock from the wreck, opened by micro-CT at Cardiff University and Amgueddfa Cymru (press release 4 November 2026).

Read for this page: Amgueddfa Cymru's press releases of 26 June 2026 (Tides of Treasure) and 4 November 2026 (the lock),
its article The wreck of the Ann Francis (2007), the Coflein record NPRN 300035 (seen through a search summary: the page
itself is blocked from the cloud), Nation.Cymru (Mark Mansfield, 26 June 2026) and Popular Science (Andrew Paul,
4 November 2026). Facts in my own words. Redknap and Besly (1997) is the scholarly account, listed for reading.
Not used: the coin count differs between reports (about 870 / "over 800"): the page says "more than eight hundred".
House rules (EDITORIAL.md): proud; voice "I"; English place names; nothing unkind about the people of Margam.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")
_BY2 = ("CC BY 2.0", _C + "licenses/by/2.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "af-sands": _f("Margam Sands at low tide - geograph.org.uk - 2313864.jpg", "Gareth James", _SA2,
        "Margam Sands at low tide: somewhere under this beach the Ann Francis broke up on the night of 28 December 1583",
        "Traeth Margam ar drai: rywle dan y traeth hwn y torrodd yr Ann Francis yn ddarnau ar noson 28 Rhagfyr 1583", 2816, 2112),
    "af-ship": _f("AnthonyRoll-2 Mary Rose.jpg", "Anthony Anthony, 1540s (scan by Gerry Bye)", _PD,
        "A Tudor ship in the Anthony Roll of the 1540s: the Ann Francis was a merchant ship of the same age, though smaller",
        "Llong o oes y Tuduriaid yn Rhòl Anthony o’r 1540au: llong fasnach o’r un oes oedd yr Ann Francis, er yn llai", 4013, 2757),
    "af-real": _f("Reyes Católicos real 22326.jpg", "Numismática Pliego", _SA3,
        "A silver real struck in the names of Ferdinand and Isabella of Spain: coins of this kind lay in the sand of Margam for more than four hundred years",
        "Real arian a drawyd yn enwau Ferdinand ac Isabella o Sbaen: bu darnau arian o’r math hwn yn nhywod Margam am fwy na phedwar can mlynedd", 1134, 567),
    "af-taler": _f("Joachimsthaler (19962171845).jpg", "NTNU Vitenskapsmuseet", _BY2,
        "A taler of Joachimsthal, the big silver coin of the German lands that gave the dollar its name: talers from Saxony, Stolberg, Cologne and Herford were among the Margam finds",
        "Taler o Joachimsthal, darn arian mawr tiroedd yr Almaen a roddodd ei enw i’r ddoler: roedd taleri o Sacsoni, Stolberg, Köln a Herford ymhlith darganfyddiadau Margam", 5442, 5144),
    "af-whistle": _f("An incomplete post medieval lead alloy boatswain's (bosun) whistle, dating to the 15th-16th century. (FindID 606163).jpg",
        "Portable Antiquities Scheme", _SA4,
        "A boatswain’s whistle of the fifteenth or sixteenth century, found in England: the whistle from the Ann Francis is of the same kind, and once called her crew to their work",
        "Chwiban bosn o’r bymthegfed neu’r unfed ganrif ar bymtheg, a gafwyd yn Lloegr: o’r un math yw’r chwiban o’r Ann Francis, a fu unwaith yn galw ei chriw at eu gwaith", 5040, 1656),
    "af-abbey": _f("Margam Abbey (St. Mary the Virgin) (18924987732).jpg", "Hugh Llewelyn", _SA2,
        "Margam Abbey church, the nave of the old Cistercian abbey: the Mansels of Margam, lords of the shore where the ship came in, lived beside it",
        "Eglwys Abaty Margam, corff yr hen abaty Sistersaidd: roedd Manseliaid Margam, arglwyddi’r traeth lle daeth y llong i mewn, yn byw wrth ei ymyl", 3056, 4592),
    "af-museum": _f("National Waterfront Museum, Swansea - geograph.org.uk - 3954481.jpg", "Jaggery", _SA2,
        "The National Waterfront Museum in Swansea, where the treasure of the Ann Francis and its lock are on show until June 2027",
        "Amgueddfa Genedlaethol y Glannau yn Abertawe, lle mae trysor yr Ann Francis a’i glo i’w gweld hyd Fehefin 2027", 800, 700),
}

_CT = "https://museum.wales/news/1461/CT-Scans-Help-Unlock-400-Year-Old-Mystery/"
_ART = "https://museum.wales/articles/1332/The-wreck-of-the-Ann-Francis"
_TIDES = "https://press.museum.wales/news/shipwrecked-treasures-displayed-in-new-exhibition-in-swansea"
_NAT = "https://nation.cymru/news/16th-century-shipwreck-treasure-goes-on-public-display-for-the-first-time/"
_COF = "https://coflein.gov.uk/en/site/300035"
_POP = "https://www.popsci.com/technology/shipwreck-combination-lock-ann-francis/"

_K = "lr-af-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(k if k in _OWN else _K + k for k in keys) + "]]"


_OWN = {"g08-blb-margamabbey", "g50-cardiff-mansel"}

CITES = dict([
    _src("ct", "Amgueddfa Cymru, the lock (2026)", "Amgueddfa Cymru, y clo (2026)",
         "CT Scans Help Unlock 400-Year-Old Mystery", "Amgueddfa Cymru – Museum Wales, press release, 4 November 2026",
         "Amgueddfa Cymru, datganiad i’r wasg, 4 Tachwedd 2026",
         "A brass combination lock from the Ann Francis, wrecked in a storm on Margam Beach on the evening of 28 December 1583 on her way home from Spain, was opened by micro-CT scanning by Dr David Williams of Cardiff University’s Musculoskeletal Biomechanics Research Facility, which showed how the notches lined up with the letters: the word is ANCE; the lock probably held shut a small chest of valuables, perhaps documents or textiles that have not survived; it was found near Spanish silver coins and two coin weights; Alastair Willis, Senior Curator for Numismatics and the Welsh Economy, says Elizabethan combination locks are known in Britain but this one is unusually well kept and tied to a dated wreck; Peter Hughes found most of the hoard over 21 years, 1996 to 2017, after dredging and storms stripped the sand; the acquisition was supported by the Welsh Government; on show in Tides of Treasure at the National Waterfront Museum until June 2027.",
         "Agorwyd clo cyfuniad pres o’r Ann Francis, a ddrylliwyd mewn storm ar Draeth Margam ar noson 28 Rhagfyr 1583 ar ei ffordd adref o Sbaen, drwy sganio micro-CT gan Dr David Williams o Gyfleuster Ymchwil Biomecaneg Gyhyrysgerbydol Prifysgol Caerdydd, a ddangosodd sut y llinellai’r rhiciau â’r llythrennau: y gair yw ANCE; mae’n debyg y cadwai’r clo gist fach o bethau gwerthfawr ynghau, dogfennau neu decstilau efallai na oroesodd; fe’i cafwyd ger darnau arian Sbaenaidd a dau bwysau arian; dywed Alastair Willis, Uwch Guradur Nwmismateg ac Economi Cymru, fod cloeon cyfuniad Elisabethaidd yn hysbys ym Mhrydain ond bod hwn mewn cyflwr anarferol o dda ac yn perthyn i longddrylliad â dyddiad iddo; cafodd Peter Hughes y rhan fwyaf o’r celc dros 21 mlynedd, 1996 hyd 2017, wedi i garthu a stormydd symud y tywod; cefnogwyd y caffael gan Lywodraeth Cymru; i’w weld yn Tides of Treasure yn Amgueddfa Genedlaethol y Glannau hyd Fehefin 2027.",
         _CT),
    _src("wreck", "Amgueddfa Cymru, Ann Francis blog (2026)", "Amgueddfa Cymru, blog yr Ann Francis (2026)",
         "Ann Francis", "Amgueddfa Cymru – Museum Wales, blog, 18 June 2026", "Amgueddfa Cymru, blog, 18 Mehefin 2026",
         "The Ann Francis finds count as wreck material washed ashore in tidal waters, so they come under wreck and salvage law: they were reported to the Receiver of Wreck, whose task it is to establish ownership and find a suitable museum to take the finds.",
         "Mae darganfyddiadau’r Ann Francis yn cyfrif fel deunydd llongddrylliad a olchwyd i’r lan mewn dyfroedd llanw, felly daw’r rhain dan gyfraith llongddrylliadau ac achub: rhoddwyd gwybod amdanynt i’r Derbynnydd Llongddrylliadau, a’i waith ef yw canfod pwy biau’r cyfan a chael amgueddfa addas i’w derbyn.",
         "https://museum.wales/blog/2912/Ann-Francis/"),
    _src("rowgov", "GOV.UK, Wreck and salvage law", "GOV.UK, cyfraith llongddrylliadau ac achub",
         "Wreck and salvage law", "Maritime and Coastguard Agency, GOV.UK guidance", "Asiantaeth Forol a Gwylwyr y Glannau, canllaw GOV.UK",
         "In the UK the Receiver of Wreck administers the Merchant Shipping Act 1995 in relation to wreck and salvage; anyone who recovers wreck material must report it.",
         "Yn y Deyrnas Unedig mae’r Derbynnydd Llongddrylliadau yn gweinyddu Deddf Llongau Masnach 1995 o ran llongddrylliadau ac achub; rhaid i bwy bynnag sy’n codi deunydd llongddrylliad roi gwybod amdano.",
         "https://www.gov.uk/guidance/wreck-and-salvage-law"),
    _src("art", "Amgueddfa Cymru, The wreck of the Ann Francis", "Amgueddfa Cymru, Llongddrylliad yr Ann Francis",
         "The wreck of the Ann Francis", "Amgueddfa Cymru – Museum Wales, article, 8 May 2007", "Amgueddfa Cymru, erthygl, 8 Mai 2007",
         "The Ann Francis, the newest and biggest ship of Francis Shaxton, merchant of King’s Lynn, ran aground on Margam Beach on 28 December 1583; she carried much money, probably from selling a cargo of grain in Spain or Portugal, in coins already out of date and so worth their weight as silver bullion for the Mint in London; the coins found on the beach are mostly of 1530 to 1557: silver of Ferdinand and Isabella of Spain (still struck in their names until the 1550s), silver talers of Saxony, Stolberg, Leuchtenberg, Cologne and Herford, a few copper coins of John III of Portugal, and two gold coins, one Spanish and one a São Vicente of John III with a ship on the reverse; also navigational dividers, lead sounding weights and a bosun’s call; agents of the landowners claimed the goods, and Shaxton won back anchors, cannon, cables and money only after long lawsuits; a French ship lost at Oxwich in 1557 was also weighed as the source, but no wreck is known at Margam that year.",
         "Aeth yr Ann Francis, llong fwyaf a mwyaf newydd Francis Shaxton, masnachwr o King’s Lynn, i’r lan ar Draeth Margam ar 28 Rhagfyr 1583; cariai lawer o arian, o werthu llwyth o rawn yn Sbaen neu Bortiwgal mae’n debyg, mewn darnau arian a oedd eisoes wedi darfod ac felly’n werth eu pwysau fel bwliwn arian i’r Bathdy yn Llundain; mae’r darnau a gafwyd ar y traeth gan mwyaf o 1530 hyd 1557: arian Ferdinand ac Isabella o Sbaen (a drawyd yn eu henwau hyd y 1550au), taleri arian Sacsoni, Stolberg, Leuchtenberg, Köln a Herford, ychydig ddarnau copr Ioan III o Bortiwgal, a dau ddarn aur, un Sbaenaidd ac un São Vicente Ioan III â llong ar ei gefn; hefyd cwmpawd mesur, pwysau plymio plwm a chwiban bosn; hawliodd asiantau’r tirfeddianwyr y nwyddau, ac enillodd Shaxton angorau, gynnau, rhaffau ac arian yn ôl dim ond wedi achosion cyfraith hir; ystyriwyd llong o Ffrainc a gollwyd yn Oxwich yn 1557 hefyd, ond nid oes llongddrylliad yn hysbys ym Margam y flwyddyn honno.",
         _ART),
    _src("tides", "Amgueddfa Cymru, Tides of Treasure (2026)", "Amgueddfa Cymru, Tides of Treasure (2026)",
         "Shipwrecked treasures displayed in new exhibition in Swansea", "Amgueddfa Cymru – Museum Wales, press release, 26 June 2026",
         "Amgueddfa Cymru, datganiad i’r wasg, 26 Mehefin 2026",
         "Tides of Treasure opened free at the National Waterfront Museum on 26 June 2026: gold coins of Ferdinand and Isabella, a boatswain’s whistle and the combination lock of one of the chests, whose word was then still unknown; Shaxton had sent a cargo of grain to Spain and lost both ship and payment; Peter Hughes recovered most of the hoard over 21 years; Alastair Willis says the records of the time tell of ‘sailors, looters, lords, a smuggler and even a woman accused of witchcraft’; Nicole Deufel, Head of the museum, and the Cabinet Secretary Heledd Fychan welcomed it.",
         "Agorodd Tides of Treasure yn rhad ac am ddim yn Amgueddfa Genedlaethol y Glannau ar 26 Mehefin 2026: darnau aur Ferdinand ac Isabella, chwiban bosn a chlo cyfuniad un o’r cistiau, nad oedd ei air yn hysbys bryd hynny; anfonasai Shaxton lwyth o rawn i Sbaen a cholli’r llong a’r tâl; adferodd Peter Hughes y rhan fwyaf o’r celc dros 21 mlynedd; dywed Alastair Willis fod cofnodion yr oes yn sôn am ‘forwyr, ysbeilwyr, arglwyddi, smyglwr a hyd yn oed wraig a gyhuddwyd o ddewiniaeth’; croesawyd yr arddangosfa gan Nicole Deufel, Pennaeth yr amgueddfa, a’r Ysgrifennydd Cabinet Heledd Fychan.",
         _TIDES),
    _src("nat", "Nation.Cymru, shipwreck treasure (2026)", "Nation.Cymru, trysor y llongddrylliad (2026)",
         "16th-century shipwreck treasure goes on public display for the first time", "Mark Mansfield, Nation.Cymru, 26 June 2026",
         "Mark Mansfield, Nation.Cymru, 26 Mehefin 2026",
         "The merchant ship was driven onto Margam beach in a storm on the evening of 28 December 1583 on her way home from Spain; Francis Shaxton of King’s Lynn lost the payment for a cargo of grain with her; Peter Hughes spent 21 years recovering the hoard after storms laid parts of the beach bare; the display at the National Waterfront Museum is part of its new focus on Wales and the sea.",
         "Gyrrwyd y llong fasnach i draeth Margam mewn storm ar noson 28 Rhagfyr 1583 ar ei ffordd adref o Sbaen; collodd Francis Shaxton o King’s Lynn y tâl am lwyth o rawn gyda hi; treuliodd Peter Hughes 21 mlynedd yn adfer y celc wedi i stormydd ddinoethi rhannau o’r traeth; mae’r arddangosfa yn Amgueddfa Genedlaethol y Glannau yn rhan o’i phwyslais newydd ar Gymru a’r môr.",
         _NAT),
    _src("cof", "Coflein, Ann Francis (NPRN 300035)", "Coflein, Ann Francis (NPRN 300035)",
         "Ann Francis, Margam Sands (NPRN 300035)", "RCAHMW, Coflein maritime record", "CBHC, cofnod morwrol Coflein",
         "Owned by Francis Shaxton of King’s Lynn; sailed from King’s Lynn on 2 October 1583, probably with wheat for Spain, and came home with about £400 in silver; went ashore on the night of 28 December 1583; George Williams and Anthony Mansel, brother of Sir Edward Mansel of Margam, came within hours and found more than a hundred people already on the shore, and much of the cargo was carried inland; no remains of the hull are confirmed at the place.",
         "Eiddo Francis Shaxton o King’s Lynn; hwyliodd o King’s Lynn ar 2 Hydref 1583, gyda gwenith i Sbaen mae’n debyg, a dychwelyd gyda thua £400 mewn arian; aeth i’r lan ar noson 28 Rhagfyr 1583; daeth George Williams ac Anthony Mansel, brawd Syr Edward Mansel o Fargam, o fewn oriau a chael mwy na chant o bobl eisoes ar y traeth, a chariwyd llawer o’r llwyth i’r tir; ni chadarnhawyd olion o’r corff yn y fan.",
         _COF),
    _src("pop", "Popular Science, the lock (2026)", "Popular Science, y clo (2026)",
         "Archaeologists crack a shipwreck’s 400-year-old combination lock", "Andrew Paul, Popular Science, 4 November 2026",
         "Andrew Paul, Popular Science, 4 Tachwedd 2026",
         "More than 800 gold and silver coins of Germany, Spain and Portugal had been recorded by 2017; about fourteen sailors are said to have drowned; a woman, Mother Gabley, was accused of raising the storm by witchcraft, and her fate is unknown; the lock still works, and its four letters were read from the micro-CT pictures.",
         "Roedd mwy nag 800 o ddarnau aur ac arian o’r Almaen, Sbaen a Phortiwgal wedi’u cofnodi erbyn 2017; dywedir i tua phedwar ar ddeg o forwyr foddi; cyhuddwyd gwraig, Mother Gabley, o godi’r storm drwy ddewiniaeth, ac ni wyddys ei thynged; mae’r clo’n gweithio o hyd, a darllenwyd ei bedair llythyren o’r lluniau micro-CT.",
         _POP),
])

TITLE = "The Ann Francis: Spanish Silver on Margam Sands"
TITLE_CY = "Yr Ann Francis: Arian Sbaen ar Draeth Margam"

P_EN = [
    "On a winter night four hundred and forty years ago, in the dark between Christmas and the New Year, a merchant ship came ashore in a storm on the long sands below Margam. She was the Ann Francis, coming home from Spain, and in her chests was a fortune in silver. By morning she was breaking up in the surf, and the treasure she carried went into the sand of the Glamorgan coast. There most of it stayed for more than four centuries, until the sea itself began to give it back.",
    "This is her story: the voyage, the storm, the people of Margam on the shore, the long search of one patient man with a metal detector, and the little brass lock that kept its secret until the autumn of 2026, when scientists in Cardiff read its letters without ever turning a dial. I tell it from the records of Amgueddfa Cymru – Museum Wales, which now keeps the treasure for the nation, from the Royal Commission’s Coflein, and from the news reports of this year.",
    "|| What | A Tudor merchant ship of King’s Lynn, wrecked with a cargo of silver",
    "|| When | The night of 28 December 1583",
    "|| Where | Margam Sands, between Port Talbot and Kenfig, on the coast of Glamorgan",
    "|| Found | By Peter Hughes, metal detectorist, between 1996 and 2017",
    "|| The treasure | More than 800 gold and silver coins, with the ship’s gear and the crew’s belongings",
    "|| Now | Amgueddfa Cymru; on show in Tides of Treasure at the National Waterfront Museum, Swansea, until June 2027",
    "|| How we know | Archaeology: the finds; recorded: Amgueddfa Cymru and Coflein",
    "!! af-sands",
    "## Grain for Spain, Silver for Home",
    "The Ann Francis belonged to Francis Shaxton, a merchant of King’s Lynn in Norfolk, and she was the newest and biggest ship he owned.[[cite:" + _K + "art]] She sailed from King’s Lynn on 2 October 1583, and her hold was most likely full of wheat.[[cite:" + _K + "cof]] Grain was a good trade in those years: Spain and Portugal needed bread for their towns and their great fleets, and paid well for it. Shaxton’s men sold the cargo in the Iberian ports and took the price in silver.[[cite:" + _K + "art," + _K + "tides]]",
    "The silver they were paid with was a strange mixture. Most of the coins were already old, struck between about 1530 and 1557. There were silver reales in the names of Ferdinand and Isabella, the Catholic Monarchs of Spain, who had died long before but whose names went on being struck on Spanish coins until the 1550s. There were big silver talers from the German lands, from Saxony, Stolberg, Leuchtenberg, Cologne and Herford, the coin whose name gave the world the word dollar. There were a few copper coins of King John III of Portugal, and among them two of gold: one Spanish, and one a São Vicente of John III, with a sailing ship on its reverse.[[cite:" + _K + "art]]",
    "!! af-real",
    "Coins like these could not be spent in an English market. That was not the point of them. Amgueddfa Cymru’s experts believe they were carried home as bullion, silver worth its weight, bound for the Mint in London to be melted down and struck again.[[cite:" + _K + "art]] The Coflein record puts the silver on board at about four hundred pounds,[[cite:" + _K + "cof]] a great sum in an age when a skilled craftsman might earn a few pounds in a year. One merchant’s whole season’s trade was locked in the chests of that ship.",
    "!! af-taler",
    "## The Storm of 28 December",
    "She never reached London. On her way home, somewhere off the coast of Wales, the weather turned. On the evening of 28 December 1583 a storm caught her and drove her off her course and into the bay of Swansea, where the long flat beach of Margam runs south towards Kenfig.[[cite:" + _K + "ct," + _K + "nat]] In the dark there was no way to claw off a lee shore. She struck the sands, and the surf began to pound her to pieces.",
    "About fourteen of her sailors are said to have drowned.[[cite:" + _K + "pop]] They were far from home, on a coast whose speech they did not know, in the last days of the year. No list of their names has come down to us, and I think of them every time I read of the treasure: the silver was Shaxton’s, but the lives lost on Margam Sands that night were theirs.",
    "!! af-ship",
    "A storm like that was a wonder and a terror to the people of the sixteenth century, and they looked for someone to blame. The records of the wreck include a woman called Mother Gabley, who was accused of raising the storm by witchcraft. What became of her is not known.[[cite:" + _K + "pop," + _K + "tides]] Alastair Willis of Amgueddfa Cymru sums up the people who fill the documents of the Ann Francis as ‘sailors, looters, lords, a smuggler and even a woman accused of witchcraft’.[[cite:" + _K + "tides]] It is a whole Tudor world in one shipwreck.",
    "## The Shore at Margam",
    "The coast where she came ashore had a long history of its own. Margam was one of the great holy places of Glamorgan. Its stones of the early Christian centuries, carved with crosses and the names of kings and saints, still stand in the museum by the abbey, and the Cistercian abbey founded there in 1147 had been one of the richest in Wales. When it was closed by Henry VIII, the abbey lands were bought in 1540 by Sir Rice Mansel, and his family made Margam their home.[[cite:g08-blb-margamabbey]]",
    "By 1583 the lord of Margam was Sir Edward Mansel, and he is a man the Cymry have reason to remember kindly. He loved the history of his country. In 1591 he wrote down the old Glamorgan account of the coming of the Normans, of Iestyn ap Gwrgant the last king of Morgannwg and the knights of Robert Fitzhamon, and his house at Margam was one where the poets and copyists of Glamorgan found a welcome.[[cite:g50-cardiff-mansel]]",
    "!! af-abbey",
    "The shore below the abbey was the Mansels’ shore, and by the old law of the sea, wreck of the sea, whatever came to land there was the lord’s to claim. But the people of the coast had their own old custom, older than any lord’s charter: what the sea gave, the shore took. Within hours of the wreck George Williams and Anthony Mansel, Sir Edward’s brother, came down to the beach, and they found more than a hundred people of the district there before them, and much of the cargo already gone inland.[[cite:" + _K + "cof]]",
    "The agents of the landowners claimed what remained, and Francis Shaxton, far away in Norfolk, had to go to law to win anything back. After long years of lawsuits he recovered some of his goods: the anchors, the cannon, the cables and some of the money.[[cite:" + _K + "art]] The rest, the coins that had spilled from broken chests into the surf, the sea kept. The sand closed over them, and the Ann Francis was forgotten.",
    "## Four Hundred Years Under the Sand",
    "The beach of Margam is never still. It moves with every storm and every great tide, and in the twentieth century it was changed again by the steelworks and the deep-water harbour at Port Talbot, and by dredging off the shore. In the 1990s the sand began to be stripped away in places, and old things began to show.[[cite:" + _K + "ct]]",
    "One man saw what that meant. Peter Hughes, a metal detectorist, began to find coins on Margam Sands in the 1990s, and he kept on finding them. Over twenty-one years, from 1996 to 2017, walking the beach after storms had laid it bare, he recovered most of the hoard.[[cite:" + _K + "ct," + _K + "nat]] By 2017 more than eight hundred gold and silver coins had been recorded, from Spain, Portugal and the German lands.[[cite:" + _K + "pop]] With them came the things of the ship and her crew: navigational dividers for pricking out a course on a chart, lead weights for sounding the depth, kitchen and drinking things, personal belongings, two coin weights, and a boatswain’s whistle, the call that once summoned the crew to their work.[[cite:" + _K + "art," + _K + "ct]]",
    "!! af-whistle",
    "## Which Ship Was It?",
    "Coins on a beach do not carry a ship’s name. The experts of Amgueddfa Cymru had to work out which wreck they came from, and they did it as a detective would. The coins were almost all of 1530 to 1557, so one idea was a French ship known to have been lost in December 1557 at Oxwich, fourteen miles to the west on Gower. But no wreck is known at Margam in that year, and coins can go on being carried and used long after they are struck.[[cite:" + _K + "art]]",
    "The documents of 1583 fitted far better. They told of a ship from Spain with a cargo of silver, wrecked on Margam beach on a known night, and of the claims and lawsuits that followed. The mixture of old Spanish and German silver was exactly what a merchant would bring home as bullion in the 1580s. The coins and the papers told the same story, and the treasure of Margam Sands was given back its name: the Ann Francis.[[cite:" + _K + "art," + _K + "cof]] The full account was written by Mark Redknap and Edward Besly of the museum in 1997, and it is still the place to begin.",
    "Finds from a wreck come under the law of wreck and salvage: whatever is recovered must be reported to the Receiver of Wreck, who looks into who owns it.[[cite:" + _K + "wreck," + _K + "rowgov]] Amgueddfa Cymru then acquired the hoard, with the help of the Welsh Government, so that the treasure of the Glamorgan coast stays in Wales.[[cite:" + _K + "ct]]",
    "## The Lock With a Secret Word",
    "On 26 June 2026 the treasure went on show to the public for the first time, in a free exhibition called Tides of Treasure at the National Waterfront Museum in Swansea, a few miles across the bay from where the ship was lost. Visitors could see the gold coins of Ferdinand and Isabella, the boatswain’s whistle, and one small object that had beaten everyone: a brass combination lock from one of the ship’s wooden chests.[[cite:" + _K + "tides," + _K + "nat]]",
    "The lock was made like a small barrel of rings, each ring marked with letters. Turn the rings until the right letters line up, and the lock opens; turn them wrong, and it stays shut. Its owner had set a secret word, and after more than four hundred years nobody knew what it was. Peter Hughes, who found it, said the rings still turned easily in his fingers.[[cite:" + _K + "ct]] Many people tried their luck. None of them found the word.",
    "The answer came from an unexpected place. Dr David Williams works at Cardiff University’s Musculoskeletal Biomechanics Research Facility, where micro-CT scanners are used to look inside bones and other living structures without cutting them. He put the lock in the scanner. The machine took thousands of X-ray pictures from every side and built them into a detailed three-dimensional image of the mechanism inside, so that he could see how the notches in each ring lined up with the letters on the outside. Read like that, the secret gave itself up.[[cite:" + _K + "ct]]",
    "The word was ANCE.[[cite:" + _K + "ct," + _K + "pop]] Amgueddfa Cymru announced it on 4 November 2026. Alastair Willis, the museum’s Senior Curator for Numismatics and the Welsh Economy, explained that Elizabethan combination locks are known in Britain, but this one is in unusually good condition and is tied to a wreck with a known date, which makes it precious. It was found close to Spanish silver coins and to two coin weights, and it probably held shut a small chest of valuables, perhaps papers or cloth that the sea has long since taken.[[cite:" + _K + "ct]]",
    "I like to imagine the merchant’s clerk on the quay in Spain, closing that little chest and spinning the rings on his secret word before the voyage home. He could not have guessed that it would be read, more than four centuries later, by a machine made for looking at bones, in the capital city of Wales.",
    "!! af-museum",
    "## Treasure of the Welsh Shore",
    "The Ann Francis is a story of the whole Tudor world in one place: Spanish silver and German talers, a Norfolk merchant and his drowned crew, the Mansels of Margam and the people of their shore, a woman blamed for the weather. But it is also a Welsh story. The ship came to grief on the coast of Morgannwg, the treasure lay for four centuries in Welsh sand, it was found by a patient searcher on a Welsh beach, saved for the nation by Amgueddfa Cymru with the help of the Welsh Government, and its last secret was read by scientists in Cardiff.",
    "Margam has given up a great deal in our own time. This same year the scientists of Swansea University found the largest Roman villa yet known in Wales beneath Margam Country Park, a short walk from the abbey. The long beach below it, where the Ann Francis broke up, has its own treasure story now, and it is one that anyone can go and see.",
    "The treasure is on show in Tides of Treasure at the National Waterfront Museum in Swansea until June 2027, free to everyone. If you go, look for the little brass lock, and spell out its word on the rings: A, N, C, E. Then go down to Margam Sands on a winter evening, when the tide is out and the wind is in the west, and think of the night of 28 December 1583.",
    "## Reading More",
    "Amgueddfa Cymru’s article The wreck of the Ann Francis, and its press releases on Tides of Treasure (26 June 2026) and on the lock (4 November 2026), are free to read online, and so is the Royal Commission’s Coflein record of the wreck. The scholarly account is Mark Redknap and Edward Besly, ‘Wreck de mer and dispersed wreck sites: the case of the Ann Francis (1583)’, in Artefacts from Wrecks, edited by Mark Redknap (Oxbow Books, 1997).",
]

P_CY = [
    "Ar noson o aeaf bedwar cant a deugain o flynyddoedd yn ôl, yn y tywyllwch rhwng y Nadolig a’r Calan, daeth llong fasnach i’r lan mewn storm ar y traeth hir islaw Margam. Yr Ann Francis oedd hi, ar ei ffordd adref o Sbaen, ac yn ei chistiau roedd ffortiwn o arian. Erbyn y bore roedd hi’n torri’n ddarnau yn y tonnau, ac aeth y trysor a gariai i dywod arfordir Morgannwg. Yno yr arhosodd y rhan fwyaf ohono am fwy na phedair canrif, nes i’r môr ei hun ddechrau ei roi’n ôl.",
    "Dyma ei hanes: y fordaith, y storm, pobl Margam ar y traeth, chwilio hir un dyn amyneddgar â’i synhwyrydd metel, a’r clo pres bach a gadwodd ei gyfrinach hyd hydref 2026, pan ddarllenodd gwyddonwyr yng Nghaerdydd ei lythrennau heb droi’r un deial. Rwy’n ei adrodd o gofnodion Amgueddfa Cymru, sy’n cadw’r trysor i’r genedl heddiw, o Coflein y Comisiwn Brenhinol, ac o adroddiadau newyddion eleni.",
    "|| Beth | Llong fasnach Duduraidd o King’s Lynn, a ddrylliwyd gyda llwyth o arian",
    "|| Pryd | Noson 28 Rhagfyr 1583",
    "|| Ble | Traeth Margam, rhwng Port Talbot a Chynffig, ar arfordir Morgannwg",
    "|| Darganfuwyd | Gan Peter Hughes, chwiliwr â synhwyrydd metel, rhwng 1996 a 2017",
    "|| Y trysor | Mwy nag 800 o ddarnau aur ac arian, gyda chyfarpar y llong a phethau’r criw",
    "|| Heddiw | Amgueddfa Cymru; i’w weld yn Tides of Treasure yn Amgueddfa Genedlaethol y Glannau, Abertawe, hyd Fehefin 2027",
    "|| Sut y gwyddom | Archaeoleg: y darganfyddiadau; wedi’i gofnodi: Amgueddfa Cymru a Coflein",
    "!! af-sands",
    "## Grawn i Sbaen, Arian Adref",
    "Eiddo Francis Shaxton, masnachwr o King’s Lynn yn Norfolk, oedd yr Ann Francis, a hi oedd y llong fwyaf a mwyaf newydd a feddai.[[cite:" + _K + "art]] Hwyliodd o King’s Lynn ar 2 Hydref 1583, a’i howld yn llawn o wenith yn fwy na thebyg.[[cite:" + _K + "cof]] Roedd grawn yn fasnach dda yn y blynyddoedd hynny: roedd ar Sbaen a Phortiwgal angen bara i’w trefi a’u llyngesau mawr, a thalent yn dda amdano. Gwerthodd gwŷr Shaxton y llwyth ym mhorthladdoedd Iberia a chymryd y pris mewn arian.[[cite:" + _K + "art," + _K + "tides]]",
    "Cymysgedd rhyfedd oedd yr arian y talwyd hwy ag ef. Roedd y rhan fwyaf o’r darnau eisoes yn hen, wedi’u taro rhwng tua 1530 a 1557. Roedd yno reales arian yn enwau Ferdinand ac Isabella, Brenhinoedd Catholig Sbaen, a fuasai farw ymhell cyn hynny ond y dalwyd i daro eu henwau ar ddarnau arian Sbaen hyd y 1550au. Roedd yno daleri arian mawr o diroedd yr Almaen, o Sacsoni, Stolberg, Leuchtenberg, Köln a Herford, y darn arian a roddodd y gair doler i’r byd. Roedd yno ychydig o ddarnau copr y Brenin Ioan III o Bortiwgal, ac yn eu plith ddau o aur: un Sbaenaidd, ac un São Vicente Ioan III, â llong hwyliau ar ei gefn.[[cite:" + _K + "art]]",
    "!! af-real",
    "Ni ellid gwario darnau fel y rhain mewn marchnad yn Lloegr. Nid dyna oedd eu diben. Cred arbenigwyr Amgueddfa Cymru mai fel bwliwn y’u cludid adref, arian yn werth ei bwysau, ar eu ffordd i’r Bathdy yn Llundain i’w toddi a’u taro o’r newydd.[[cite:" + _K + "art]] Mae cofnod Coflein yn rhoi’r arian ar fwrdd y llong ar tua phedwar can punt,[[cite:" + _K + "cof]] swm mawr mewn oes pan enillai crefftwr medrus ychydig bunnoedd mewn blwyddyn. Roedd masnach tymor cyfan un masnachwr wedi’i chloi yng nghistiau’r llong honno.",
    "!! af-taler",
    "## Storm 28 Rhagfyr",
    "Ni chyrhaeddodd hi Lundain erioed. Ar ei ffordd adref, rywle oddi ar arfordir Cymru, trodd y tywydd. Ar noson 28 Rhagfyr 1583 daliwyd hi gan storm a’i gyrru oddi ar ei chwrs ac i mewn i Fae Abertawe, lle mae traeth hir gwastad Margam yn rhedeg tua’r de at Gynffig.[[cite:" + _K + "ct," + _K + "nat]] Yn y tywyllwch nid oedd modd crafangu oddi wrth draeth dan y gwynt. Trawodd y tywod, a dechreuodd y tonnau ei dryllio’n ddarnau.",
    "Dywedir i tua phedwar ar ddeg o’i morwyr foddi.[[cite:" + _K + "pop]] Roeddent ymhell o’u cartref, ar arfordir nad adwaenent ei iaith, yn nyddiau olaf y flwyddyn. Ni ddaeth rhestr o’u henwau i lawr atom, ac rwy’n meddwl amdanynt bob tro y darllenaf am y trysor: eiddo Shaxton oedd yr arian, ond eu bywydau hwy a gollwyd ar Draeth Margam y noson honno.",
    "!! af-ship",
    "Roedd storm fel honno’n rhyfeddod ac yn arswyd i bobl yr unfed ganrif ar bymtheg, a chwilient am rywun i’w feio. Mae cofnodion y llongddrylliad yn cynnwys gwraig o’r enw Mother Gabley, a gyhuddwyd o godi’r storm drwy ddewiniaeth. Ni wyddys beth a ddaeth ohoni.[[cite:" + _K + "pop," + _K + "tides]] Mae Alastair Willis o Amgueddfa Cymru yn crynhoi’r bobl sy’n llenwi dogfennau’r Ann Francis fel ‘morwyr, ysbeilwyr, arglwyddi, smyglwr a hyd yn oed wraig a gyhuddwyd o ddewiniaeth’.[[cite:" + _K + "tides]] Mae’n fyd Tuduraidd cyfan mewn un llongddrylliad.",
    "## Y Traeth ym Margam",
    "Roedd gan yr arfordir lle daeth hi i’r lan hanes hir ei hun. Roedd Margam yn un o fannau sanctaidd mawr Morgannwg. Mae ei meini o ganrifoedd cynnar Cristnogaeth, wedi’u cerfio â chroesau ac enwau brenhinoedd a seintiau, yn dal i sefyll yn yr amgueddfa ger yr abaty, a bu’r abaty Sistersaidd a sefydlwyd yno yn 1147 yn un o’r cyfoethocaf yng Nghymru. Pan gaewyd ef gan Harri VIII, prynwyd tiroedd yr abaty yn 1540 gan Syr Rice Mansel, a gwnaeth ei deulu Fargam yn gartref iddynt.[[cite:g08-blb-margamabbey]]",
    "Erbyn 1583 Syr Edward Mansel oedd arglwydd Margam, ac mae’n ŵr y mae gan y Cymry achos i’w gofio’n garedig. Carai hanes ei wlad. Yn 1591 ysgrifennodd hen hanes Morgannwg am ddyfodiad y Normaniaid, am Iestyn ap Gwrgant, brenin olaf Morgannwg, a marchogion Robert Fitzhamon, ac roedd ei dŷ ym Margam yn un lle câi beirdd a chopïwyr Morgannwg groeso.[[cite:g50-cardiff-mansel]]",
    "!! af-abbey",
    "Traeth y Manseliaid oedd y traeth islaw’r abaty, ac yn ôl hen gyfraith y môr, broc môr, gallai’r arglwydd hawlio beth bynnag a ddôi i dir yno. Ond roedd gan bobl yr arfordir eu hen arfer eu hunain, hŷn nag unrhyw siarter arglwydd: yr hyn a roddai’r môr, fe’i cymerai’r traeth. O fewn oriau i’r llongddrylliad daeth George Williams ac Anthony Mansel, brawd Syr Edward, i lawr i’r traeth, a chawsant fwy na chant o bobl yr ardal yno o’u blaen, a llawer o’r llwyth eisoes wedi mynd i’r tir.[[cite:" + _K + "cof]]",
    "Hawliodd asiantau’r tirfeddianwyr yr hyn a oedd ar ôl, a bu rhaid i Francis Shaxton, ymhell yn Norfolk, fynd i gyfraith i ennill dim yn ôl. Wedi blynyddoedd hir o achosion cyfraith adferodd rai o’i nwyddau: yr angorau, y gynnau, y rhaffau a pheth o’r arian.[[cite:" + _K + "art]] Y gweddill, y darnau a lifodd o’r cistiau toredig i’r tonnau, a gadwodd y môr. Caeodd y tywod drostynt, ac anghofiwyd yr Ann Francis.",
    "## Pedwar Can Mlynedd Dan y Tywod",
    "Nid yw traeth Margam byth yn llonydd. Mae’n symud gyda phob storm a phob llanw mawr, ac yn yr ugeinfed ganrif fe’i newidiwyd eto gan y gwaith dur a’r harbwr dŵr dwfn ym Mhort Talbot, a chan garthu oddi ar y lan. Yn y 1990au dechreuodd y tywod gael ei symud ymaith mewn mannau, a dechreuodd hen bethau ddod i’r golwg.[[cite:" + _K + "ct]]",
    "Gwelodd un dyn beth a olygai hynny. Dechreuodd Peter Hughes, chwiliwr â synhwyrydd metel, gael darnau arian ar Draeth Margam yn y 1990au, a daliodd ati i’w cael. Dros un mlynedd ar hugain, o 1996 hyd 2017, gan gerdded y traeth wedi i stormydd ei ddinoethi, adferodd y rhan fwyaf o’r celc.[[cite:" + _K + "ct," + _K + "nat]] Erbyn 2017 roedd mwy nag wyth cant o ddarnau aur ac arian wedi’u cofnodi, o Sbaen, Portiwgal a thiroedd yr Almaen.[[cite:" + _K + "pop]] Gyda hwy daeth pethau’r llong a’i chriw: cwmpawd mesur i nodi cwrs ar siart, pwysau plwm i blymio’r dyfnder, llestri cegin ac yfed, eiddo personol, dau bwysau arian, a chwiban bosn, yr alwad a wysiai’r criw at eu gwaith gynt.[[cite:" + _K + "art," + _K + "ct]]",
    "!! af-whistle",
    "## Pa Long Oedd Hi?",
    "Nid yw darnau arian ar draeth yn cario enw llong. Bu rhaid i arbenigwyr Amgueddfa Cymru weithio allan o ba longddrylliad y daethant, a gwnaethant hynny fel ditectif. Roedd y darnau bron i gyd o 1530 hyd 1557, felly un syniad oedd llong o Ffrainc y gwyddys iddi gael ei cholli ym mis Rhagfyr 1557 yn Oxwich, bedair milltir ar ddeg i’r gorllewin ar Benrhyn Gŵyr. Ond nid oes llongddrylliad yn hysbys ym Margam y flwyddyn honno, a gall darnau arian gael eu cario a’u defnyddio am hir wedi eu taro.[[cite:" + _K + "art]]",
    "Roedd dogfennau 1583 yn ffitio’n llawer gwell. Soniant am long o Sbaen â llwyth o arian, a ddrylliwyd ar draeth Margam ar noson hysbys, ac am yr hawliau a’r achosion cyfraith a ddilynodd. Cymysgedd hen arian Sbaen a’r Almaen oedd yn union yr hyn a ddygai masnachwr adref fel bwliwn yn y 1580au. Adroddai’r darnau arian a’r papurau yr un stori, a rhoddwyd ei henw’n ôl i drysor Traeth Margam: yr Ann Francis.[[cite:" + _K + "art," + _K + "cof]] Ysgrifennwyd yr hanes llawn gan Mark Redknap ac Edward Besly o’r amgueddfa yn 1997, a dyna’r lle i ddechrau o hyd.",
    "Daw darganfyddiadau o longddrylliad dan gyfraith llongddrylliadau ac achub: rhaid rhoi gwybod am bopeth a godir i’r Derbynnydd Llongddrylliadau, sy’n ymchwilio i bwy biau ef.[[cite:" + _K + "wreck," + _K + "rowgov]] Yna caffaelodd Amgueddfa Cymru’r celc, gyda chymorth Llywodraeth Cymru, fel bod trysor arfordir Morgannwg yn aros yng Nghymru.[[cite:" + _K + "ct]]",
    "## Y Clo â Gair Cyfrinachol",
    "Ar 26 Mehefin 2026 aeth y trysor i’w weld gan y cyhoedd am y tro cyntaf, mewn arddangosfa rad ac am ddim o’r enw Tides of Treasure yn Amgueddfa Genedlaethol y Glannau yn Abertawe, ychydig filltiroedd ar draws y bae o’r fan lle collwyd y llong. Gallai ymwelwyr weld darnau aur Ferdinand ac Isabella, chwiban y bosn, ac un gwrthrych bach a drechodd bawb: clo cyfuniad pres o un o gistiau pren y llong.[[cite:" + _K + "tides," + _K + "nat]]",
    "Gwnaed y clo fel baril bach o gylchoedd, a llythrennau ar bob cylch. Troer y cylchoedd nes i’r llythrennau iawn ddod i linell, ac fe agorir y clo; troer hwy’n anghywir, ac fe erys ynghau. Gosodasai ei berchennog air cyfrinachol, ac wedi mwy na phedwar can mlynedd ni wyddai neb beth ydoedd. Dywedodd Peter Hughes, a’i cafodd, fod y cylchoedd yn dal i droi’n rhwydd rhwng ei fysedd.[[cite:" + _K + "ct]] Rhoddodd llawer gynnig arni. Ni chafodd yr un ohonynt y gair.",
    "Daeth yr ateb o le annisgwyl. Mae Dr David Williams yn gweithio yng Nghyfleuster Ymchwil Biomecaneg Gyhyrysgerbydol Prifysgol Caerdydd, lle defnyddir sganwyr micro-CT i edrych y tu mewn i esgyrn a strwythurau byw eraill heb eu torri. Rhoddodd y clo yn y sganiwr. Tynnodd y peiriant filoedd o luniau pelydr-X o bob ochr a’u gwneud yn ddelwedd dri dimensiwn fanwl o’r peirianwaith y tu mewn, fel y gallai weld sut y llinellai’r rhiciau ym mhob cylch â’r llythrennau ar y tu allan. O’i ddarllen felly, ildiodd y gyfrinach.[[cite:" + _K + "ct]]",
    "ANCE oedd y gair.[[cite:" + _K + "ct," + _K + "pop]] Cyhoeddodd Amgueddfa Cymru hynny ar 4 Tachwedd 2026. Eglurodd Alastair Willis, Uwch Guradur Nwmismateg ac Economi Cymru yr amgueddfa, fod cloeon cyfuniad Elisabethaidd yn hysbys ym Mhrydain, ond bod hwn mewn cyflwr anarferol o dda ac yn perthyn i longddrylliad â dyddiad hysbys, sy’n ei wneud yn werthfawr. Fe’i cafwyd yn agos at ddarnau arian Sbaenaidd a dau bwysau arian, ac mae’n debyg y cadwai gist fach o bethau gwerthfawr ynghau, papurau neu frethyn efallai a gymerwyd gan y môr ers talwm.[[cite:" + _K + "ct]]",
    "Hoffaf ddychmygu clerc y masnachwr ar y cei yn Sbaen, yn cau’r gist fach honno ac yn troi’r cylchoedd ar ei air cyfrinachol cyn y fordaith adref. Ni allai fod wedi dyfalu y câi ei ddarllen, fwy na phedair canrif yn ddiweddarach, gan beiriant a wnaed i edrych ar esgyrn, ym mhrifddinas Cymru.",
    "!! af-museum",
    "## Trysor y Glannau Cymreig",
    "Hanes yr holl fyd Tuduraidd mewn un lle yw’r Ann Francis: arian Sbaen a thaleri’r Almaen, masnachwr o Norfolk a’i griw a foddodd, Manseliaid Margam a phobl eu traeth, gwraig a feiwyd am y tywydd. Ond mae hefyd yn hanes Cymreig. Daeth y llong i’w diwedd ar arfordir Morgannwg, gorweddodd y trysor am bedair canrif yn nhywod Cymru, fe’i cafwyd gan chwiliwr amyneddgar ar draeth yng Nghymru, fe’i hachubwyd i’r genedl gan Amgueddfa Cymru gyda chymorth Llywodraeth Cymru, a darllenwyd ei gyfrinach olaf gan wyddonwyr yng Nghaerdydd.",
    "Mae Margam wedi ildio llawer yn ein hoes ni. Yr un flwyddyn hon cafodd gwyddonwyr Prifysgol Abertawe y fila Rufeinig fwyaf a wyddys yng Nghymru dan Barc Gwledig Margam, dafliad carreg o’r abaty. Mae gan y traeth hir islaw, lle torrodd yr Ann Francis yn ddarnau, ei stori drysor ei hun bellach, ac mae’n un y gall unrhyw un fynd i’w gweld.",
    "Mae’r trysor i’w weld yn Tides of Treasure yn Amgueddfa Genedlaethol y Glannau yn Abertawe hyd Fehefin 2027, yn rhad ac am ddim i bawb. Os ewch, chwiliwch am y clo pres bach, a sillafwch ei air ar y cylchoedd: A, N, C, E. Yna ewch i lawr i Draeth Margam ar noson o aeaf, pan fo’r llanw allan a’r gwynt o’r gorllewin, a meddyliwch am noson 28 Rhagfyr 1583.",
    "## Darllen Rhagor",
    "Mae erthygl Amgueddfa Cymru The wreck of the Ann Francis, a’i datganiadau i’r wasg am Tides of Treasure (26 Mehefin 2026) ac am y clo (4 Tachwedd 2026), i’w darllen am ddim ar-lein, ac felly hefyd gofnod Coflein y Comisiwn Brenhinol am y llongddrylliad. Yr hanes ysgolheigaidd yw Mark Redknap ac Edward Besly, ‘Wreck de mer and dispersed wreck sites: the case of the Ann Francis (1583)’, yn Artefacts from Wrecks, gol. Mark Redknap (Oxbow Books, 1997).",
]

STORY = dict(id="ann-francis", era="tudor", art="book", mins=11, figs=FIGS,
  people=[],
  places=["margam"],
  links=[("place-margam.html", "Margam Stones", "Meini Margam"),
         ("town-margam.html", "Margam", "Margam"),
         ("town-port-talbot.html", "Port Talbot", "Port Talbot"),
         ("town-swansea.html", "Swansea", "Abertawe")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On the night of 28 December 1583 the Ann Francis, coming home from Spain with a fortune in silver, was driven ashore in a storm on Margam Sands. Her coins lay in the sand for four centuries until Peter Hughes found them; in 2026 scientists in Cardiff read the secret word of her brass combination lock without turning a dial.",
  sumCy="Ar noson 28 Rhagfyr 1583 gyrrwyd yr Ann Francis, ar ei ffordd adref o Sbaen â ffortiwn o arian, i’r lan mewn storm ar Draeth Margam. Gorweddodd ei darnau arian yn y tywod am bedair canrif nes i Peter Hughes eu cael; yn 2026 darllenodd gwyddonwyr yng Nghaerdydd air cyfrinachol ei chlo cyfuniad pres heb droi deial.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "ann-francis": dict(cy_slug="yr-ann-francis", picture="c:Margam Sands at low tide - geograph.org.uk - 2313864.jpg",
        related=["copperopolis"],
        subjects=[], dwb=[],
        refs=[(_W, "Amgueddfa Cymru", "The wreck of the Ann Francis", "article, 2007",
               "The ship, the coins and how the wreck was identified.", "Y llong, y darnau arian a sut yr adnabuwyd y llongddrylliad.", _ART),
              (_W, "Amgueddfa Cymru", "CT Scans Help Unlock 400-Year-Old Mystery", "press release, 4 November 2026",
               "How micro-CT at Cardiff University read the word of the lock.", "Sut y darllenodd micro-CT ym Mhrifysgol Caerdydd air y clo.", _CT),
              (_W, "Amgueddfa Cymru", "Shipwrecked treasures displayed in new exhibition in Swansea", "press release, 26 June 2026",
               "Tides of Treasure at the National Waterfront Museum.", "Tides of Treasure yn Amgueddfa Genedlaethol y Glannau.", _TIDES),
              (_W, "RCAHMW", "Ann Francis, Margam Sands (NPRN 300035)", "Coflein",
               "The maritime record of the wreck.", "Cofnod morwrol y llongddrylliad.", _COF),
              (_B, "Mark Redknap and Edward Besly", "Wreck de mer and dispersed wreck sites: the case of the Ann Francis (1583)",
               "in Artefacts from Wrecks, ed. M. Redknap, Oxbow Books, 1997",
               "The scholarly account of the wreck and its coins.", "Yr hanes ysgolheigaidd am y llongddrylliad a’i ddarnau arian.", None)]),
}
