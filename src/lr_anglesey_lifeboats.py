"""The Lifeboats of Anglesey and the Nafsiporos, a ten-minute long read (story-anglesey-lifeboats-nafsiporos.html,
/en/long-reads/anglesey-lifeboats-nafsiporos, /cy/erthyglau/badau-achub-mon-a-r-nafsiporos). 14 December 2026, from
Ifan's own ready-written copy, fact-checked against its sources before it went on.

Read for this page (no Wikipedia): The Life-Boat, March 1967 ("Two Gold Medals", pp. 7-14), June 1967 (the annual
meeting and citations, pp. 82-89) and March 1960 ("First Gold Medal for Ten Years", the Hindlea); The Lifeboat, summer
1974 (Harold Harvey, "Looking back"); Lifeboat, winter 2016/17 ("The night of the Nafsiporos rescue"); the RNLI feature
of 1 December 2016 and 200 Voices, episode 109 (Graham Drinkwater); BBC North West Wales, Maritime Memories (David Evans;
Ray Kipling); Yachting and Boating World, 2 December 2016 (Anestis Rokopoulos's message); National Historic Ships UK,
Watkin Williams; People's Collection Wales, the St Cybi emblem; Amgueddfa Cymru blog, 11 May 2020; Hashemi et al.,
Renewable Energy 75 (2015) on the tide at the Skerries.
Corrected from the draft: Harvey wrote that the maroons went off after he had left a station "a few times", not "time
and again". The RNLI news release of 2 December 2016 no longer opens, so the closing words are cited to Yachting and
Boating World, which printed the same transcription that day.
Times follow the March 1967 report (Douglas launch 8.20, tow fast 6.56), not the rounded 2016 timeline.
House rules (EDITORIAL.md): voice "I", no feelings; English place names on English pages, Welsh forms on Welsh pages.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")

_LB67 = "https://rnliarchive.blob.core.windows.net/media/1406/0419.pdf"
_LB67J = "https://rnliarchive.blob.core.windows.net/media/1407/0420.pdf"
_LB60 = "https://rnliarchive.blob.core.windows.net/media/1395/0391.pdf"
_LB74 = "https://rnliarchive.blob.core.windows.net/media/1439/0448.pdf"
_LB16 = "https://rnliarchive.blob.core.windows.net/media/1737/lbwin17-01-lr.pdf"
_BBC = "https://downloads.bbc.co.uk/wales/archive/bbc-north-west-wales-history-maritime-memories.pdf"
_FEAT = ("https://rnli.org/magazine/magazine-featured-list/2016/december/"
         "saving-the-nafsiporos-50-years-on-from-one-of-the-most-epic-rescues-in-rnli-history")
_V200 = "https://rnli.org/magazine/magazine-featured-list/2023/december/200-voices-graham-drinkwater"
_YBW = "https://www.ybw.com/features/50-anniversary-nafsiporos-rescue-rnli-anglesey-wales-45135"
_NHS = "https://www.nationalhistoricships.org.uk/register/1575/watkin-williams"
_PCW = "https://www.peoplescollection.wales/items/1955896"
_BANGOR = "https://pure.bangor.ac.uk/ws/portalfiles/portal/7397886/PDB3548-00.pdf"

_K = "lr-naf-"


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "naf-station": _f("Moelfre Seawatch Centre and Lifeboat Station - geograph.org.uk - 8357.jpg", "Keith Williamson", _SA2,
        "The lifeboat station at Moelfre, with the statue of Coxswain Richard Evans looking out to sea",
        "Gorsaf y bad achub ym Moelfre, a cherflun y llywiwr Richard Evans yn edrych allan i’r môr", 500, 375),
    "naf-skerries": _f("The Skerries Lighthouse (Ynys Y Moelrhoniaid) off NW Anglesey. - geograph.org.uk - 96494.jpg", "Stephen Elwyn Roddick", _SA2,
        "The lighthouse on the Skerries, the little islands off the north-west corner of Anglesey",
        "Y goleudy ar Ynysoedd y Moelrhoniaid, yr ynysoedd bach oddi ar gornel ogledd-orllewinol Môn", 500, 326),
    "naf-anchor": _f("Hindlea Anchor, Moelfre - geograph.org.uk - 1738716.jpg", "Eirian Evans", _SA2,
        "The anchor of the Hindlea at Moelfre, kept in memory of the rescue of her eight men in 1959",
        "Angor yr Hindlea ym Moelfre, a gadwyd er cof am achub ei hwyth dyn yn 1959", 330, 440),
    "naf-westmouse": _f("West Mouse and the Skerries - geograph.org.uk - 1061889.jpg", "Ray West", _SA2,
        "West Mouse, Maen y Bugail, in the foreground, with the Skerries behind",
        "Maen y Bugail, West Mouse, yn y blaendir, ac Ynysoedd y Moelrhoniaid y tu ôl", 330, 247),
}


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_LB_BY = ("Royal National Life-boat Institution, The Life-Boat", "Sefydliad Cenedlaethol Brenhinol y Badau Achub, The Life-Boat")

CITES = dict([
    _src("david", "David Evans remembers (BBC)", "David Evans yn cofio (BBC)",
         "Rescues at sea", "David Evans, BBC North West Wales, Maritime Memories, 31 March 2006 (archive PDF, p. 11)",
         "David Evans, BBC Gogledd Orllewin Cymru, Maritime Memories, 31 Mawrth 2006 (PDF archif, t. 11)",
         "David Evans was staying with his parents at Moelfre, he and his wife moving from Liverpool to Holyhead a week later; whenever he was home and the lifeboat went out, he went with the crew; they had just changed into dry clothes after a long day on the lifeboat when the call came and they had to get back into their wet clothes; an air vent broke off and fell clean through the deck, and he and Murley Francis, the two youngest of the crew, crawled out and stuffed a pair of oilskin trousers into the hole; once their lifeboat landed on the deck of the Nafsiporos and another wave swept them off.",
         "Roedd David Evans yn aros gyda’i rieni ym Moelfre, ac yntau a’i wraig yn symud o Lerpwl i Gaergybi wythnos yn ddiweddarach; pan fyddai gartref ac y byddai’r bad achub yn mynd allan, âi gyda’r criw; roeddent newydd newid i ddillad sych ar ôl diwrnod hir ar y bad achub pan ddaeth yr alwad a bu raid iddynt fynd yn ôl i’w dillad gwlyb; torrodd fentigl aer a syrthio’n syth drwy’r dec, ac ymlusgodd ef a Murley Francis, y ddau ieuengaf o’r criw, allan a stwffio pâr o drowsus oelsgin i’r twll; unwaith glaniodd eu bad achub ar ddec y Nafsiporos a sgubodd ton arall hwy oddi arno.",
         _BBC + "#page=11"),
    _src("lb67a", "The Life-Boat, March 1967, pp. 7–10", "The Life-Boat, Mawrth 1967, tt. 7–10",
         "Two Gold Medals", "The Life-Boat, vol. XL, no. 419, March 1967, pp. 7–10", "The Life-Boat, cyf. XL, rhif 419, Mawrth 1967, tt. 7–10",
         "At 10.2 on 2 December 1966 the coastguard told T. B. Roberts, honorary secretary at Holyhead, of the Nafsiporos, 1,287 tons gross; the boathouse telephone line was down in the gale and he went to tell the coxswain; Lt-Cdr Harvey, on his way to a meeting at Trearddur Bay, called at his house, learnt from his son where he had gone, drove to the boathouse and with Coxswain Alcock’s agreement went in the boat; the 52-foot St Cybi launched at 10.30 and passed the breakwater ten minutes later; visibility 500 yards in flying spindrift; at 1.30 she was 14 miles NNE of the Skerries, a Shackleton directed her east and at 1.38 she found the ship; the Douglas lifeboat had launched at 8.20 and never met the Nafsiporos; the 42-foot Moelfre boat launched at 7.40 for the Vinland, the coastguard left it to Coxswain Evans, who stood by the Grit (less sea room, nearer) until about 12.15; Pacific Northwest stood by the Vinland and the Dutch tug Utrecht was on her way; Moelfre was back at 1.15, secured halfway up the slip at 1.40, called at 2.8 and launched at 2.22 in hurricane winds, passing north of Point Lynas at 2.50.",
         "Am 10.2 ar 2 Rhagfyr 1966 dywedodd gwylwyr y glannau wrth T. B. Roberts, ysgrifennydd mygedol Caergybi, am y Nafsiporos, 1,287 tunnell gros; roedd lein ffôn y cwt wedi’i chwythu i lawr ac aeth yno i ddweud wrth y llywiwr; galwodd yr Is-gomander Harvey, ar ei ffordd i gyfarfod ym Mae Trearddur, yn ei dŷ, cafodd wybod gan ei fab ble’r aeth, gyrrodd i’r cwt ac aeth yn y bad gyda chytundeb y llywiwr Alcock; lansiwyd y St Cybi 52 troedfedd am 10.30 a phasiodd y morglawdd ddeng munud yn ddiweddarach; gwelededd 500 llath yn y sbrei; am 1.30 roedd 14 milltir i’r GGDd o Ynysoedd y Moelrhoniaid, cyfeiriodd awyren Shackleton hi tua’r dwyrain ac am 1.38 cafodd hyd i’r llong; lansiodd bad Douglas am 8.20 ac ni welodd y Nafsiporos; lansiodd bad 42 troedfedd Moelfre am 7.40 at y Vinland, gadawodd gwylwyr y glannau’r dewis i’r llywiwr Evans, a safodd gyda’r Grit (llai o le, nes ato) hyd tua 12.15; safai’r Pacific Northwest gyda’r Vinland ac roedd y tynfad Iseldiraidd Utrecht ar ei ffordd; roedd Moelfre yn ôl am 1.15, wedi’i sicrhau hanner ffordd i fyny’r llithrfa am 1.40, galwyd am 2.8 a lansio am 2.22 mewn corwynt, gan basio i’r gogledd o Drwyn Eilian am 2.50.",
         _LB67 + "#page=7"),
    _src("lb67b", "The Life-Boat, March 1967, pp. 10–14", "The Life-Boat, Mawrth 1967, tt. 10–14",
         "Two Gold Medals", "The Life-Boat, vol. XL, no. 419, March 1967, pp. 10–14 (aerial photograph by courtesy of the Daily Express, p. 9)",
         "The Life-Boat, cyf. XL, rhif 419, Mawrth 1967, tt. 10–14 (llun o’r awyr drwy garedigrwydd y Daily Express, t. 9)",
         "The Nafsiporos rolled up to 35 degrees either side; the Kungurles got a tow aboard at 2.57, it parted at 3.16 and there was no sea room to reconnect; at 3.31 she dropped her port anchor, which dragged until she lay less than a quarter of a mile west of West Mouse in about six fathoms; the sun set at 3.52; at about 4 Alcock brought St Cybi round the stern and the ship’s counter crashed down on her port quarter; runs at 500 to 600 revolutions just stemmed the tide, put at five knots; the ship’s boat hung from its after davit with the jumping ladder half a boat’s length behind; the bowman was off sick and Alcock asked Harvey to take the wheel, which he did with the consent of the officers and mechanics; Evans sighted the ship at 3.31, made contact, sheered off from the hanging boat, and on another run no one would leave; between 4.30 and 5 Harvey came in from up tide on the starboard side and took off five men; the ship’s boat crashed down upside down, oars through the opened wheelhouse window, stanchions crushed; Moelfre then took off ten; the captain and three stayed; both boats reached Holyhead at 6.30, four injured went to hospital; after a cup of tea St Cybi went out again at the captain’s request, guided the Utrecht with the Shackletons’ light and her own flares, and the tow was fast at 6.56; she reached her station at 7.58; three silver and twelve bronze medals were also awarded.",
         "Rholiai’r Nafsiporos hyd at 35 gradd bob ochr; cafodd y Kungurles raff dynnu arni am 2.57, torrodd am 3.16 ac nid oedd lle i’w hailgysylltu; am 3.31 gollyngodd ei hangor chwith, a lusgodd nes iddi orwedd lai na chwarter milltir i’r gorllewin o Faen y Bugail mewn tua chwe gwryd; machludodd yr haul am 3.52; tua 4 daeth Alcock â’r St Cybi o amgylch y starn a chwympodd cownter y llong ar ei chwarter chwith; mewn rhediadau ar 500 i 600 tro y funud prin y safai yn erbyn y llanw, a amcangyfrifwyd yn bum not; crogai cwch y llong o’i dafod ôl, a’r ysgol hanner hyd cwch y tu ôl iddo; roedd y blaenwr yn sâl a gofynnodd Alcock i Harvey gymryd y llyw, a wnaeth gyda chaniatâd y swyddogion a’r peirianwyr; gwelodd Evans y llong am 3.31, cyffyrddodd â hi, troes ymaith rhag y cwch crog, ac ar rediad arall ni ddeuai neb; rhwng 4.30 a 5 daeth Harvey i mewn o fyny’r llanw ar yr ochr dde a chymryd pump; syrthiodd cwch y llong â’i wyneb i waered, rhwyfau drwy ffenest agored y tŷ olwyn, pyst wedi’u gwasgu; yna cymerodd Moelfre ddeg; arhosodd y capten a thri; cyrhaeddodd y ddau fad Gaergybi am 6.30, aeth pedwar a anafwyd i’r ysbyty; wedi paned aeth y St Cybi allan eto ar gais y capten, tywysodd yr Utrecht â golau’r Shackletons a’i fflerau ei hun, ac roedd y tynnu’n sownd am 6.56; cyrhaeddodd ei gorsaf am 7.58; dyfarnwyd tair medal arian a deuddeg efydd hefyd.",
         _LB67 + "#page=10"),
    _src("lb67j", "The Life-Boat, June 1967", "The Life-Boat, Mehefin 1967",
         "Chairman Praises All for Their Efforts", "The Life-Boat, vol. XL, no. 420, June 1967, pp. 82–89", "The Life-Boat, cyf. XL, rhif 420, Mehefin 1967, tt. 82–89",
         "At the annual meeting at Central Hall, Westminster, on 21 March 1967, Princess Marina presented the awards; the citation: on 2 December 1966 the Moelfre lifeboat Watkin Williams rescued 10 and the Holyhead lifeboat St Cybi five of the crew of the Nafsiporos, in distress 400 yards west of the West Mouse rock in a north-westerly hurricane; Coxswain R. M. Evans, bar to his gold medal; Lt-Cdr H. H. Harvey, gold medal; Coxswain T. Alcock and Motor Mechanic E. S. Jones of Holyhead, silver medals; Motor Mechanic E. Owens of Moelfre, bar to his silver medal; bronze medals and bars to the twelve others, among them D. Evans of Moelfre and Drinkwater of Holyhead.",
         "Yng nghyfarfod blynyddol y Central Hall, Westminster, ar 21 Mawrth 1967, cyflwynodd y Dywysoges Marina y gwobrau; y dyfyniad: ar 2 Rhagfyr 1966 achubodd bad Moelfre, y Watkin Williams, ddeg ac achubodd bad Caergybi, y St Cybi, bump o griw’r Nafsiporos, mewn trafferth 400 llath i’r gorllewin o graig Maen y Bugail mewn corwynt o’r gogledd-orllewin; y llywiwr R. M. Evans, bar i’w fedal aur; yr Is-gomander H. H. Harvey, medal aur; y llywiwr T. Alcock a’r peiriannydd E. S. Jones o Gaergybi, medalau arian; y peiriannydd E. Owens o Foelfre, bar i’w fedal arian; medalau efydd a barrau i’r deuddeg arall, yn eu plith D. Evans o Foelfre a Drinkwater o Gaergybi.",
         _LB67J + "#page=10"),
    _src("lb60", "The Life-Boat, March 1960", "The Life-Boat, Mawrth 1960",
         "First Gold Medal for Ten Years", "The Life-Boat, vol. XXXV, no. 391, March 1960, pp. 380–382", "The Life-Boat, cyf. XXXV, rhif 391, Mawrth 1960, tt. 380–382",
         "Coxswain Richard Evans of Moelfre won the gold medal for the rescue of the crew of eight of the 506-ton Cardiff coaster Hindlea on 27 October 1959 in hurricane winds; the reserve lifeboat went out with a crew of five: Coxswain Evans, Motor Mechanic Evan Owens, Second Coxswain Donald Francis, Hugh Owen and Hugh Jones, who was normally a helper on the slipway and had never been out on service before.",
         "Enillodd y llywiwr Richard Evans o Foelfre y fedal aur am achub criw o wyth yr Hindlea, llong arfordir 506 tunnell o Gaerdydd, ar 27 Hydref 1959 mewn corwynt; aeth y bad wrth gefn allan gyda chriw o bump: y llywiwr Evans, y peiriannydd Evan Owens, yr ail lywiwr Donald Francis, Hugh Owen a Hugh Jones, a fyddai fel arfer yn helpu ar y llithrfa ac nad oedd erioed wedi bod allan ar wasanaeth o’r blaen.",
         _LB60 + "#page=2"),
    _src("harvey", "Harold Harvey, The Lifeboat, 1974", "Harold Harvey, The Lifeboat, 1974",
         "Looking back… An open letter to the crews and members of the RNLI",
         "Lt-Cdr Harold H. Harvey, The Lifeboat, vol. XLIII, no. 448, summer 1974, pp. 176–177",
         "Yr Is-gomander Harold H. Harvey, The Lifeboat, cyf. XLIII, rhif 448, haf 1974, tt. 176–177",
         "An inspector is paid staff whereas the crews are volunteers, and he looks for the chance to get to sea on a service; sometimes the maroons go off after he has left a station, which happened to him a few times; on 2 December 1966 he got to sea with the Holyhead crew in winds well over 100 knots; the ship crashed down on their topsides while her propeller turned within feet of their rudder post, and later her lifeboat fell on them and rolled over their flattened guardrails.",
         "Staff cyflogedig yw arolygydd, a gwirfoddolwyr yw’r criwiau, ac mae’n chwilio am gyfle i fynd i’r môr ar wasanaeth; weithiau bydd y rocedi’n tanio wedi iddo adael gorsaf, a digwyddodd hynny iddo ychydig o weithiau; ar 2 Rhagfyr 1966 aeth i’r môr gyda chriw Caergybi mewn gwyntoedd ymhell dros 100 not; cwympodd y llong ar ochrau’r bad tra trôi ei sgriw o fewn troedfeddi i’w llyw, ac yn ddiweddarach syrthiodd ei bad achub arnynt a rholio dros eu canllawiau gwastad.",
         _LB74 + "#page=26"),
    _src("lb16", "Lifeboat, winter 2016/17", "Lifeboat, gaeaf 2016/17",
         "The night of the Nafsiporos rescue", "Vicki Lovegrove-Fray, Lifeboat, winter 2016/17, pp. 18–22",
         "Vicki Lovegrove-Fray, Lifeboat, gaeaf 2016/17, tt. 18–22",
         "Holyhead rescued 5 of the 19 crew and Moelfre 10 more; the captain and three stayed; no lives were lost; the bronze medallists of both crews by name, among them Crew Member David Evans (son of Coxswain Evans) and Graham Drinkwater of Holyhead; the Greek seamen spent Christmas in Liverpool, and Anestis Rokopoulos, Babis Lemperos and John Patsoulas never saw each other again after leaving the ship at Piraeus until they met in October 2014 and shared photographs of their families and grandchildren.",
         "Achubodd Caergybi 5 o’r 19 o griw a Moelfre 10 arall; arhosodd y capten a thri; ni chollwyd yr un bywyd; enwau enillwyr medalau efydd y ddau griw, yn eu plith David Evans (mab y llywiwr Evans) a Graham Drinkwater o Gaergybi; treuliodd y morwyr Groegaidd y Nadolig yn Lerpwl, ac ni welodd Anestis Rokopoulos, Babis Lemperos a John Patsoulas ei gilydd ar ôl gadael y llong yn Piraeus nes cyfarfod ym mis Hydref 2014 a rhannu lluniau o’u teuluoedd a’u hwyrion.",
         _LB16 + "#page=10"),
    _src("feat", "RNLI, Saving the Nafsiporos, 2016", "RNLI, Saving the Nafsiporos, 2016",
         "Saving the Nafsiporos: 50 years on from one of the most epic rescues in RNLI history", "RNLI, 1 December 2016", "RNLI, 1 Rhagfyr 2016",
         "The cargo of oranges, grapefruits, dried figs and nuts unloaded at Liverpool; next Belfast for potatoes for Cyprus, then Piraeus; she left on Thursday 1 December 1966 and Captain Angelo Katsoufis sheltered in Douglas Bay, where the starboard anchor was lost when a link of the chain broke; being unladen, her propellers and rudder were lifted clear of the water; Second Officer Anestis Rokopoulos was on the bridge with Able Seaman Haralambos (Babis) Lemperos, who with a shipmate lashed himself to him to hoist a signal flag 2 m high; the Douglas crew were out for over 10 hours; Anestis was put in charge of the evacuation, youngest first, himself last, the captain and three to stay; Chief Engineer John Patsoulas heard ‘You will see your ladies and babies at Christmas’ over the radio; ‘He was like a sea wolf,’ Anestis said of Dic Evans; Christmas was spent in Liverpool; the three met again in October 2014.",
         "Llwyth o orennau, grawnffrwyth, ffigys sych a chnau a ddadlwythwyd yn Lerpwl; nesaf Belffast am datws i Gyprus, yna Piraeus; gadawodd ddydd Iau 1 Rhagfyr 1966 a chysgododd y Capten Angelo Katsoufis ym Mae Douglas, lle collwyd yr angor dde pan dorrodd dolen o’r gadwyn; a hithau’n wag, codid ei sgriwiau a’i llyw o’r dŵr; roedd yr Ail Swyddog Anestis Rokopoulos ar y bont gyda’r morwr Haralambos (Babis) Lemperos, a glymodd ei hun wrth forwr arall i godi baner signal 2 fetr o uchder; bu criw Douglas allan dros 10 awr; rhoddwyd Anestis yng ngofal y gwacáu, yr ieuengaf gyntaf, ef ei hun olaf, y capten a thri i aros; clywodd y prif beiriannydd John Patsoulas ‘You will see your ladies and babies at Christmas’ ar y radio; ‘He was like a sea wolf,’ meddai Anestis am Dic Evans; treuliwyd y Nadolig yn Lerpwl; cyfarfu’r tri eto ym mis Hydref 2014.",
         _FEAT),
    _src("v200", "RNLI 200 Voices: Graham Drinkwater", "RNLI 200 Voices: Graham Drinkwater",
         "109. Baptism by Hurricane: Graham Drinkwater", "RNLI, 200 Voices podcast, 4 December 2023", "RNLI, podlediad 200 Voices, 4 Rhagfyr 2023",
         "‘It was the first time I’d ever been on a lifeboat at sea’: on 2 December 1966, at just 19, the Holyhead volunteer Graham Drinkwater went to the aid of the Nafsiporos on his first ever lifeboat rescue, and won a bronze medal.",
         "‘It was the first time I’d ever been on a lifeboat at sea’: ar 2 Rhagfyr 1966, yn ddim ond 19 oed, aeth y gwirfoddolwr o Gaergybi Graham Drinkwater i gymorth y Nafsiporos ar ei achubiad cyntaf erioed, ac enillodd fedal efydd.",
         _V200),
    _src("ybw", "Yachting and Boating World, 2016", "Yachting and Boating World, 2016",
         "Nafsiporos survivor gives moving message of thanks to rescuers 50 years on", "Katy Stickland, Yachting and Boating World, 2 December 2016",
         "Katy Stickland, Yachting and Boating World, 2 Rhagfyr 2016",
         "Anestis Rokopoulos’s filmed message to Holyhead: ‘My only message is thank you. I am alive only because of these people. I make a family and I make grandchildren only because of these people’; Graham Drinkwater, 19 at the time and on his first shout, was now Holyhead RNLI’s operations manager; Coxswain Evans, then 61, had been at an open wheel in the hurricane; the Moelfre boat landed her ten survivors at Holyhead.",
         "Neges ffilm Anestis Rokopoulos i Gaergybi: ‘My only message is thank you. I am alive only because of these people. I make a family and I make grandchildren only because of these people’; roedd Graham Drinkwater, 19 oed ar y pryd ac ar ei alwad gyntaf, bellach yn rheolwr gweithrediadau gorsaf Caergybi; bu’r llywiwr Evans, 61 oed, wrth olwyn agored yn y corwynt; glaniodd bad Moelfre ei deg goroeswr yng Nghaergybi.",
         _YBW),
    _src("kipling", "Ray Kipling (BBC)", "Ray Kipling (BBC)",
         "Lives on the line", "Ray Kipling, BBC North West Wales, Maritime Memories, 28 September 2006 (archive PDF, pp. 14–15)",
         "Ray Kipling, BBC Gogledd Orllewin Cymru, Maritime Memories, 28 Medi 2006 (PDF archif, tt. 14–15)",
         "From the memories of Holyhead’s second coxswain Wil Jones: the ship’s boat swung on one rope; Thomas Alcock gave the wheel to Harold Harvey to go up on deck, where he and Wil Jones worked in the path of the swinging boat; when it crashed down Harvey threw the lifeboat astern and it slid off into the sea, and he remembered the oars sticking through the wheelhouse window.",
         "O atgofion ail lywiwr Caergybi, Wil Jones: siglai cwch y llong ar un rhaff; rhoddodd Thomas Alcock y llyw i Harold Harvey er mwyn mynd ar y dec, lle gweithiodd ef a Wil Jones yn llwybr y cwch siglog; pan syrthiodd, rhoddodd Harvey y bad achub ar ôl a llithrodd y cwch i’r môr, a chofiai’r rhwyfau’n ymwthio drwy ffenest y tŷ olwyn.",
         _BBC + "#page=14"),
    _src("bangor", "Hashemi and others, Renewable Energy, 2015", "Hashemi ac eraill, Renewable Energy, 2015",
         "Effect of waves on the tidal energy resource at a planned tidal stream array",
         "M. R. Hashemi, S. P. Neill, P. E. Robins, A. G. Davies and M. J. Lewis, Renewable Energy 75 (2015), pp. 626–639 (Bangor University)",
         "M. R. Hashemi, S. P. Neill, P. E. Robins, A. G. Davies ac M. J. Lewis, Renewable Energy 75 (2015), tt. 626–639 (Prifysgol Bangor)",
         "Off the north-west coast of Anglesey the tidal flow is constricted by the Skerries and further accelerated; the sound between Anglesey and the Skerries has peak spring currents of more than 2.5 metres a second.",
         "Oddi ar arfordir gogledd-orllewin Môn mae llif y llanw’n cael ei gyfyngu gan Ynysoedd y Moelrhoniaid ac yn cyflymu fwy; yn y swnt rhwng Môn a’r ynysoedd mae cerrynt y llanw mawr yn fwy na 2.5 metr yr eiliad.",
         _BANGOR + "#page=3"),
    _src("nhs", "National Historic Ships UK", "National Historic Ships UK",
         "Watkin Williams (register no. 1575)", "National Register of Historic Vessels, National Historic Ships UK",
         "Cofrestr Genedlaethol y Llongau Hanesyddol, National Historic Ships UK",
         "Watkin Williams, ON 922, a twin-screw Watson class lifeboat built in 1956, 41.97 feet long, served Moelfre until 1977, launching 131 times and saving 143 lives; she rescued 10 of the crew of the Nafsiporos on 2/3 December 1966; she is now a museum exhibit at the National Museum Wales Collections Centre, Nantgarw.",
         "Watkin Williams, ON 922, bad achub dwy sgriw o ddosbarth Watson a adeiladwyd yn 1956, 41.97 troedfedd o hyd, a wasanaethodd Moelfre hyd 1977, gan lansio 131 o weithiau ac achub 143 o fywydau; achubodd ddeg o griw’r Nafsiporos ar 2/3 Rhagfyr 1966; mae bellach yn arddangosyn yng Nghanolfan Gasgliadau Amgueddfa Cymru, Nantgarw.",
         _NHS),
    _src("pcw", "People’s Collection Wales: St Cybi emblem", "Casgliad y Werin Cymru: arwyddlun y St Cybi",
         "RNLI Emblem from Lifeboat St. Cybi (Civil Service No.9)", "Holyhead Maritime Museum, People’s Collection Wales (HOHMM:2015.05.20)",
         "Amgueddfa Forwrol Caergybi, Casgliad y Werin Cymru (HOHMM:2015.05.20)",
         "The RNLI emblem from the St Cybi, the Holyhead lifeboat, presented in December 1966 after she joined the Moelfre lifeboat to rescue the crew of the Nafsiporos; fifteen Greek sailors were saved and medals went to every crew member.",
         "Arwyddlun yr RNLI o’r St Cybi, bad achub Caergybi, a gyflwynwyd ym mis Rhagfyr 1966 wedi iddi ymuno â bad Moelfre i achub criw’r Nafsiporos; achubwyd pymtheg o forwyr Groegaidd a rhoddwyd medalau i bob aelod o’r criwiau.",
         _PCW),
])


def c(*k):
    return "[[cite:" + ",".join(k if k[0].startswith("g25-") else [_K + x for x in k]) + "]]"


_MUS = "[[cite:g25-museum-revans]]"
TITLE = "The Lifeboats of Anglesey and the Nafsiporos"
TITLE_CY = "Badau Achub Môn a’r Nafsiporos"
_ME = "story-anglesey-lifeboats-nafsiporos.html"

P_EN = [
    "David Evans had just got into dry clothes at Moelfre on Friday 2 December 1966 when the call came to go out again. The lifeboat had first gone out at twenty minutes to eight that morning. Back he went into his wet things." + c("david", "lb67a"),
    "David was staying with his father and mother in the village. He and his wife were moving from Liverpool to Holyhead the following week and he had come over to Anglesey to make the arrangements. When he was home at Moelfre and the lifeboat went out, he went with her. His father, Richard Evans, was the coxswain, the man in charge of the boat. In Moelfre he was Dic Evans." + c("david", "lb16"),
    "The men had secured the lifeboat halfway up the slipway at 1.40 that afternoon. Twenty-eight minutes later, at 2.08, the coastguard wanted them again." + c("lb67a"),
    "The Holyhead lifeboat had found a Greek ship drifting towards Anglesey with nineteen men aboard. One of the Holyhead crew, Graham Drinkwater, was nineteen himself. It was his first time at sea in a lifeboat." + c("lb16", "v200", "lb67a"),
    "!! naf-station",
    "|| When | Friday 2 and Saturday 3 December 1966" + c("lb67a", "lb67b"),
    "|| The ship | The Nafsiporos, a Greek motor vessel of 1,287 tons, with nineteen men aboard" + c("lb67a", "lb16"),
    "|| The lifeboats | The St Cybi of Holyhead, 52 feet, and the Watkin Williams of Moelfre, 42 feet" + c("lb67a"),
    "|| Saved | Five men taken off by Holyhead and ten by Moelfre; the captain and three stayed aboard, and all nineteen lived" + c("lb67b", "lb16"),
    "|| Honours | Gold medals for Harold Harvey and Dic Evans, his second; silver and bronze for all the rest of the seventeen" + c("lb67j"),
    "|| How we know | Recorded: the lifeboat journal of March and June 1967, and the memories of the men from both lifeboats and from the ship" + c("lb67b", "lb67j", "feat"),
    "## The Ship from Liverpool",
    "The Nafsiporos had brought a cargo of oranges, grapefruit, dried figs and nuts to Liverpool in time for Christmas. From there she was to go across to Belfast for a cargo of potatoes, take them to Cyprus and go home to Piraeus." + c("feat"),
    "She left Liverpool on Thursday 1 December. The weather drove her into Douglas Bay in the Isle of Man, where Captain Angelo Katsoufis brought her to anchor. When the crew came to haul up the anchor on the right-hand side of the ship, a link in the chain broke. Down went the anchor. Before the day was out they would have great need of the other one." + c("feat", "lb67b"),
    "On the bridge with the second officer, Anestis Rokopoulos, was a seaman called Haralambos Lemperos, Babis to his shipmates. Anestis remembered how high the ship rode with her holds empty. At times both propeller and rudder were clear of the sea. How do you steer a ship with her rudder in the air?" + c("feat"),
    "They sent out a distress call. The north-westerly gale was driving them down towards the coast of Wales." + c("lb67a", "feat"),
    "The Douglas lifeboat set out after her at twenty past eight on the Friday morning. In the ten hours that followed, the men from the Isle of Man saw an aircraft, changed course to follow it and spoke to it by radio. They never saw the ship." + c("lb67a", "feat"),
    "## The Way Out of Holyhead",
    "At two minutes past ten the coastguard rang T. B. Roberts, honorary secretary of the lifeboat station at Holyhead. The gale had brought down the telephone line to the boathouse. Roberts set off to take the message himself." + c("lb67a"),
    "A caller came to his house just after he had left. Lieutenant-Commander Harold Harvey, the inspector of lifeboats for the north-west, was on his way to a meeting at Trearddur Bay. Roberts’s son told him where his father had gone. Harvey drove down to the boathouse and got there in time to ask Thomas Alcock, the Holyhead coxswain, if he could go too." + c("lb67a", "harvey"),
    "Harvey wrote afterwards of one difference between himself and the men he went to sea with. He drew a salary. The men whose boats he inspected were volunteers. More than once, he said, the call had come just after he had left a station. This time he was aboard the St Cybi." + c("harvey", "lb67a"),
    "She was a boat of fifty-two feet, ten feet longer than the lifeboat at Moelfre. At half past ten she was afloat and ten minutes later she passed the great breakwater at Holyhead. Beyond it the wind was stripping the tops off the waves and blowing the spray so thick that the men could see only five hundred yards ahead." + c("lb67a"),
    "-> town-holyhead.html#a-harbour-of-refuge | Holyhead: A Harbour of Refuge",
    "On the Nafsiporos, Babis and another seaman had tied themselves together to get along the deck. With a rope round the rail to hold on to, they got a signal flag some six feet up. It helped the airmen pick them out." + c("feat"),
    "!! naf-skerries",
    "By half past one the St Cybi was fourteen miles to the north-north-east of the Skerries, the little islands off the north-west corner of Anglesey. A Shackleton, one of the Royal Air Force aircraft searching the sea, flew over her and directed her east. At 1.38 the Holyhead men found the Nafsiporos." + c("lb67a", "bangor"),
    "Two minutes later, on the other side of Anglesey, David Evans and his father had their boat halfway up the slip at Moelfre." + c("lb67a"),
    "## The Second Call to Moelfre",
    "Dic Evans had already had two ships to look after that morning. The Vinland had engine trouble north of Point Lynas. On the way out to her he learnt that the steering had gone on another ship, the Grit. The coastguard left the choice to Dic." + c("lb67a"),
    "Dic chose the Grit. She was nearer him and, in a phrase that comes up time and again in the day’s work, she had less sea room. How far could she go on drifting before she came up against the land?" + c("lb67a"),
    "By a quarter past twelve her men had made a temporary repair. The Pacific Northwest was standing by the Vinland and a Dutch tug, the Utrecht, was on her way. The men of Moelfre could come home." + c("lb67a"),
    "At 2.22 they went down the slip a second time. Their boat was the Watkin Williams, a lifeboat of forty-two feet with two propellers. Dic Evans, now sixty-one, was out in the open at the wheel. Seven years before, on 27 October 1959, he had taken all eight men off the Cardiff coaster Hindlea in a hurricane off Moelfre." + c("lb67a", "nhs", "ybw", "lb60"),
    "!! naf-anchor",
    "On that occasion Hugh Jones, who usually helped on the slipway, had gone out to the Hindlea on his very first rescue. Now he was back at sea alongside Dic, Evan Owens, Donald Francis and Hugh Owen. All five who went to the Hindlea were aboard the Watkin Williams." + c("lb60", "lb16", "lb67j"),
    "-> town-moelfre.html#richard-evans | Moelfre: Richard Evans",
    "-> event-the-royal-charter-storm.html#a-hundred-years-on | The Royal Charter Storm: A Hundred Years On",
    "David remembered his father nursing the boat over the seas when an air vent broke away and went clean through the deck. Water began to come in. Out on to the deck crawled the two youngest aboard, David and the man he called Murley Francis. Between them they stopped it with a pair of oilskin trousers." + c("david"),
    "By ten minutes to three Dic had the Watkin Williams round Point Lynas. Ahead of him a Russian timber ship, the Kungurles, was trying to turn the Greek ship head on to the wind. At 2.57 she got a tow aboard. For nineteen minutes the two ships were joined. Then the line parted." + c("lb67a", "lb67b"),
    "There was too little sea room left to pass another line." + c("lb67b"),
    "## Four Hundred Yards from West Mouse",
    "At 3.31 Dic Evans saw the Nafsiporos against the setting sun. In that same minute the Greeks let go their remaining anchor. It dragged until the ship lay four hundred yards west of the rock called West Mouse, in some thirty-six feet of water." + c("lb67b", "lb67j"),
    "!! naf-westmouse",
    "In a photograph taken from the air that day, printed in the lifeboat journal the following March, you can pick out the letter M on the funnel. I would draw your eye to the bows. A great black triangle of the hull stands clear of the sea, and a little way back along the ship the water is pouring off her in sheets." + c("lb67b"),
    "At about four o’clock, with the sun gone down, Thomas Alcock brought the St Cybi round the stern of the Nafsiporos. The ship swung and rolled down on him. The overhang at the stern struck the lifeboat a heavy blow on the left side. Harvey remembered the ship’s propeller turning within a few feet of their own rudder. Alcock put the engines full ahead and got clear." + c("lb67b", "harvey"),
    "Before trying again the Holyhead men had to find out how fast the tide was carrying them. Off this corner of Wales the tide runs hard even in fine weather. The water coming round the headland has to squeeze past the Skerries. Where the passage narrows, the stream quickens. They pointed the St Cybi into the ebb, the tide running out, and tried the engines at different speeds until the boat was standing still." + c("lb67b", "bangor"),
    "It took between 500 and 600 revolutions a minute to keep them in the one place. They reckoned the tide at five knots, five sea miles in an hour. Across that tide lay the Nafsiporos, rolling at times thirty-five degrees each way." + c("lb67b"),
    "Then they saw what was hanging above them. The Greeks had swung one of their own boats out over the side. The rope at the forward end had been let go and the whole weight of the boat hung from the other end. Close behind it, down the side of the ship, hung the ladder." + c("lb67b"),
    "## The Man on the Ladder",
    "The task of getting the men down fell to Anestis Rokopoulos. They were to put on their lifejackets and go one at a time, the youngest first. He would go last. The captain and three of his men had decided to stay with the ship." + c("feat"),
    "Up on the bridge John Patsoulas, the chief engineer, heard a voice from Holyhead over the radio. He remembered the words half a century afterwards. ‘You will see your ladies and babies at Christmas.’" + c("feat"),
    "Thomas Alcock wanted to be out on the foredeck with his second coxswain, Will Jones, where he could get his hands on the men as they came down. The man who usually worked in the bows was off sick. Alcock asked Harvey to take the wheel. Harvey consulted the other officers and the mechanics. They agreed, and Alcock went forward." + c("lb67b", "kipling"),
    "Dic had already been in close enough to touch the ship. The hanging boat drove him off and on his next run nobody came down to him. Now there was a man on the ladder." + c("lb67b"),
    "Between half past four and five, Harvey came in on the sheltered side of the ship, from a little way up the tide. He meant to let the very stream the St Cybi had been labouring against carry her the last few feet to the ladder." + c("lb67b"),
    "One moment the man on the ladder was down below the level of the lifeboat’s rails. The next he was high above the heads of the men waiting to catch him. As the boat rose to meet him the Holyhead men pulled him aboard. Four more followed him." + c("lb67b"),
    "More than once the two boats struck one another, bow against bow. Just as the fifth man came aboard, the last rope went." + c("lb67b"),
    "Harvey had the engines running astern, ready to take the St Cybi backwards at full speed. At the shout the men on the foredeck jumped back. The boat landed upside down where they had been standing and flattened the supports of the guard chains. They had opened a window of the wheelhouse to see better. Through it came the oars." + c("harvey", "kipling", "lb67b"),
    "As the St Cybi backed away the wreckage slid off her bows and into the sea between her and the ship. The men were clearing the deck to go in again when the Watkin Williams came up." + c("lb67b"),
    "Dic Evans brought her alongside the ladder and held her there while the men of Moelfre took ten sailors off the Nafsiporos. Anestis had watched Dic at work. ‘He was like a sea wolf,’ he said. David Evans remembered a sea lifting their own lifeboat right up on to the deck of the Greek ship. Another sea carried them off again." + c("david", "feat", "lb67b"),
    "Both boats went back for a look. They could see nobody on deck. Of the nineteen Greeks, the St Cybi had five, the Watkin Williams ten. The other four had stayed with their ship." + c("lb67b"),
    "## The Four Who Stayed",
    "At half past six the two lifeboats came into Holyhead together. An ambulance took four of the Greeks to hospital. There was time for the Holyhead men to have a cup of tea. Then, at the request of Captain Katsoufis, they put out again." + c("lb67b"),
    "When they got back to the Nafsiporos the airmen were dropping lighted life rafts to her. Through the night the St Cybi kept watch. The tug that came to take the ship in tow was the Utrecht, the very one that had been on her way to the Vinland when Dic Evans finished his morning’s work." + c("lb67a", "lb67b"),
    "By the light the aircraft gave them and the light of their own flares, the Holyhead men guided the Dutchmen in. They showed the tug a way in to the Nafsiporos and a way out again with the ship behind her. At 6.56 on the morning of Saturday 3 December the tow was fast. At 7.58 the St Cybi was home. All nineteen men of the Nafsiporos had survived." + c("lb16", "lb67b"),
    "The maritime museum at Holyhead keeps an emblem from the St Cybi, presented that December. The Cymry have kept the Moelfre boat herself. The Watkin Williams, number 922, came into the national collection in 1983." + c("nhs", "pcw") + _MUS,
    "On 21 March 1967, all seventeen men of the two lifeboats were honoured for their part in the rescue. Harold Harvey received the gold medal of the Royal National Lifeboat Institution. For Dic Evans, who already had the gold, there was a bar to wear on its ribbon. Thomas Alcock and the two mechanics, Eric Jones of Holyhead and Evan Owens of Moelfre, took the silver honours. Among the twelve honoured in bronze were David Evans and Graham Drinkwater." + c("lb16", "lb67j"),
    "The Greeks did get home to their families, though Christmas found them still in Liverpool. After they finally got home to Piraeus, Anestis, Babis and John went their separate ways. When they met again in October 2014, for the first time since they had left the ship, they had photographs to show one another of their children and grandchildren." + c("lb16", "feat"),
    "Fifty years after the rescue, Anestis sent a message to Holyhead, where the lad of nineteen was now running the lifeboat station. The second officer, by then a captain, had his own way of counting the lives the men of Anglesey had saved. ‘I make a family and I make grandchildren only because of these people.’" + c("feat", "ybw"),
]

P_CY = [
    "Roedd David Evans newydd wisgo dillad sych ym Moelfre ddydd Gwener 2 Rhagfyr 1966 pan ddaeth yr alwad i fynd allan eto. Roedd y bad achub wedi mynd allan gyntaf am ugain munud i wyth y bore hwnnw. Yn ôl ag ef i’w ddillad gwlyb." + c("david", "lb67a"),
    "Roedd David yn aros gyda’i dad a’i fam yn y pentref. Roedd ef a’i wraig yn symud o Lerpwl i Gaergybi yr wythnos ganlynol, ac roedd wedi dod draw i Fôn i wneud y trefniadau. Pan fyddai gartref ym Moelfre ac y byddai’r bad achub yn mynd allan, âi gyda hi. Ei dad, Richard Evans, oedd y llywiwr, y dyn a oedd yng ngofal y bad. Ym Moelfre Dic Evans oedd ef." + c("david", "lb16"),
    "Roedd y dynion wedi sicrhau’r bad achub hanner ffordd i fyny’r llithrfa am 1.40 y prynhawn hwnnw. Wyth munud ar hugain yn ddiweddarach, am 2.08, roedd gwylwyr y glannau eu hangen eto." + c("lb67a"),
    "Roedd bad achub Caergybi wedi dod o hyd i long o Wlad Groeg yn drifftio tuag at Fôn a phedwar ar bymtheg o ddynion arni. Roedd un o griw Caergybi, Graham Drinkwater, yn bedair ar bymtheg ei hun. Dyma’r tro cyntaf iddo fod ar y môr mewn bad achub." + c("lb16", "v200", "lb67a"),
    "!! naf-station",
    "|| Pryd | Dydd Gwener 2 a dydd Sadwrn 3 Rhagfyr 1966" + c("lb67a", "lb67b"),
    "|| Y llong | Y Nafsiporos, llong fodur o Wlad Groeg, 1,287 tunnell, a phedwar ar bymtheg o ddynion arni" + c("lb67a", "lb16"),
    "|| Y badau achub | Y St Cybi o Gaergybi, 52 troedfedd, a’r Watkin Williams o Foelfre, 42 troedfedd" + c("lb67a"),
    "|| Achubwyd | Pump gan Gaergybi a deg gan Foelfre; arhosodd y capten a thri ar fwrdd y llong, a bu fyw’r pedwar ar bymtheg i gyd" + c("lb67b", "lb16"),
    "|| Anrhydeddau | Medalau aur i Harold Harvey ac i Dic Evans, ei ail; arian ac efydd i weddill yr ail ar bymtheg" + c("lb67j"),
    "|| Sut y gwyddom | Wedi’i gofnodi: cylchgrawn y badau achub, Mawrth a Mehefin 1967, ac atgofion dynion y ddau fad a’r llong" + c("lb67b", "lb67j", "feat"),
    "## Y Llong o Lerpwl",
    "Roedd y Nafsiporos wedi dod â llwyth o orennau, grawnffrwyth, ffigys sych a chnau i Lerpwl mewn pryd at y Nadolig. Oddi yno roedd hi i fynd draw i Felffast i godi llwyth o datws, mynd â hwy i Gyprus a dychwelyd adref i Piraeus." + c("feat"),
    "Gadawodd Lerpwl ddydd Iau 1 Rhagfyr. Gyrrodd y tywydd hi i Fae Douglas ar Ynys Manaw, lle bwriodd y Capten Angelo Katsoufis angor. Pan ddaeth y criw i godi’r angor ar ochr dde’r llong, torrodd dolen yn y gadwyn. I lawr â’r angor. Cyn diwedd y dydd byddai mawr angen yr un arall arnynt." + c("feat", "lb67b"),
    "Ar y bont gyda’r ail swyddog, Anestis Rokopoulos, roedd morwr o’r enw Haralambos Lemperos, Babis i’w gyd-forwyr. Cofiai Anestis mor uchel y nofiai’r llong a’i howldiau’n wag. Ar adegau roedd y sgriw a’r llyw ill dau allan o’r môr. Sut mae llywio llong a’i llyw yn yr awyr?" + c("feat"),
    "Anfonwyd galwad am help. Roedd y storm o’r gogledd-orllewin yn eu gyrru i lawr tuag at arfordir Cymru." + c("lb67a", "feat"),
    "Cychwynnodd bad achub Douglas ar ei hôl am ugain munud wedi wyth fore Gwener. Yn y deg awr a ddilynodd, gwelodd dynion Ynys Manaw awyren, newid cwrs i’w dilyn a siarad â hi ar y radio. Ni welsant y llong erioed." + c("lb67a", "feat"),
    "## Y Ffordd Allan o Gaergybi",
    "Am ddau funud wedi deg ffoniodd gwylwyr y glannau T. B. Roberts, ysgrifennydd mygedol gorsaf y bad achub yng Nghaergybi. Roedd y storm wedi chwythu lein y ffôn i’r cwt i lawr. Aeth Roberts â’r neges ei hun." + c("lb67a"),
    "Daeth ymwelydd i’w dŷ yn union wedi iddo adael. Roedd yr Is-gomander Harold Harvey, arolygydd y badau achub yn y gogledd-orllewin, ar ei ffordd i gyfarfod ym Mae Trearddur. Dywedodd mab Roberts wrtho ble’r aeth ei dad. Gyrrodd Harvey i lawr i’r cwt a chyrraedd mewn pryd i ofyn i Thomas Alcock, llywiwr Caergybi, a gâi ddod hefyd." + c("lb67a", "harvey"),
    "Ysgrifennodd Harvey wedyn am un gwahaniaeth rhyngddo ef a’r dynion yr âi i’r môr gyda hwy. Câi ef gyflog. Gwirfoddolwyr oedd y dynion yr arolygai eu badau. Fwy nag unwaith, meddai, roedd yr alwad wedi dod yn union wedi iddo adael gorsaf. Y tro hwn roedd ar fwrdd y St Cybi." + c("harvey", "lb67a"),
    "Bad deuddeg troedfedd a deugain oedd hi, ddeg troedfedd yn hwy na bad achub Moelfre. Am hanner awr wedi deg roedd hi ar y dŵr a deng munud yn ddiweddarach pasiodd forglawdd mawr Caergybi. Y tu hwnt iddo roedd y gwynt yn rhwygo pennau’r tonnau ac yn chwythu’r ewyn mor drwchus fel na welai’r dynion ond pum can llath o’u blaen." + c("lb67a"),
    "-> town-holyhead.html#harbwr-lloches | Caergybi: Harbwr Lloches",
    "Ar y Nafsiporos roedd Babis a morwr arall wedi clymu eu hunain wrth ei gilydd i fynd ar hyd y dec. Gyda rhaff am y canllaw i ddal gafael ynddi, codasant faner signal ryw chwe throedfedd. Helpodd hynny’r awyrenwyr i’w gweld." + c("feat"),
    "!! naf-skerries",
    "Erbyn hanner awr wedi un roedd y St Cybi bedair milltir ar ddeg i’r gogledd-gogledd-ddwyrain o Ynysoedd y Moelrhoniaid, yr ynysoedd bach oddi ar gornel ogledd-orllewinol Môn. Hedfanodd Shackleton, un o awyrennau’r Llu Awyr a oedd yn chwilio’r môr, drosti a’i chyfeirio tua’r dwyrain. Am 1.38 cafodd dynion Caergybi hyd i’r Nafsiporos." + c("lb67a", "bangor"),
    "Ddau funud yn ddiweddarach, ar ochr arall Môn, roedd David Evans a’i dad wedi cael eu bad hanner ffordd i fyny’r llithrfa ym Moelfre." + c("lb67a"),
    "## Yr Ail Alwad i Foelfre",
    "Roedd Dic Evans eisoes wedi cael dwy long i ofalu amdanynt y bore hwnnw. Roedd injan y Vinland mewn trafferth i’r gogledd o Drwyn Eilian. Ar y ffordd allan ati clywodd fod y llyw wedi torri ar long arall, y Grit. Gadawodd gwylwyr y glannau’r dewis i Dic." + c("lb67a"),
    "Dewisodd Dic y Grit. Roedd hi’n nes ato ac, mewn ymadrodd sy’n codi dro ar ôl tro yn hanes y dydd, roedd ganddi lai o le ar y môr. Pa mor bell y gallai ddrifftio cyn taro’r tir?" + c("lb67a"),
    "Erbyn chwarter wedi deuddeg roedd ei dynion wedi’i thrwsio dros dro. Roedd y Pacific Northwest yn sefyll gyda’r Vinland ac roedd tynfad o’r Iseldiroedd, yr Utrecht, ar ei ffordd. Câi dynion Moelfre ddod adref." + c("lb67a"),
    "Am 2.22 aethant i lawr y llithrfa am yr ail waith. Eu bad oedd y Watkin Williams, bad achub dwy droedfedd a deugain a dwy sgriw iddo. Roedd Dic Evans, yn un a thrigain oed bellach, allan yn yr awyr agored wrth y llyw. Saith mlynedd ynghynt, ar 27 Hydref 1959, roedd wedi achub pob un o wyth dyn yr Hindlea, llong arfordir o Gaerdydd, mewn corwynt oddi ar Foelfre." + c("lb67a", "nhs", "ybw", "lb60"),
    "!! naf-anchor",
    "Y tro hwnnw roedd Hugh Jones, a fyddai fel arfer yn helpu ar y llithrfa, wedi mynd allan at yr Hindlea ar ei achubiad cyntaf erioed. Nawr roedd yn ôl ar y môr gyda Dic, Evan Owens, Donald Francis a Hugh Owen. Roedd y pump a aeth at yr Hindlea ar fwrdd y Watkin Williams." + c("lb60", "lb16", "lb67j"),
    "-> town-moelfre.html#richard-evans | Moelfre: Richard Evans",
    "-> event-the-royal-charter-storm.html#a-hundred-years-on | Storm y Royal Charter: Ganrif yn Ddiweddarach",
    "Cofiai David ei dad yn tywys y bad yn ofalus dros y môr pan dorrodd fentigl aer a mynd yn syth drwy’r dec. Dechreuodd dŵr ddod i mewn. Allan ar y dec ymlusgodd y ddau ieuengaf ar y bad, David a’r dyn a alwai’n Murley Francis. Rhyngddynt fe’i stopiwyd â phâr o drowsus oelsgin." + c("david"),
    "Erbyn deng munud i dri roedd Dic wedi dod â’r Watkin Williams heibio Trwyn Eilian. O’i flaen roedd llong goed o Rwsia, y Kungurles, yn ceisio troi’r llong Roegaidd i wynebu’r gwynt. Am 2.57 cafodd raff dynnu arni. Am bedwar munud ar bymtheg roedd y ddwy long ynghlwm. Yna torrodd y rhaff." + c("lb67a", "lb67b"),
    "Nid oedd digon o le ar y môr ar ôl i basio rhaff arall." + c("lb67b"),
    "## Pedwar Can Llath o Faen y Bugail",
    "Am 3.31 gwelodd Dic Evans y Nafsiporos yn erbyn yr haul yn machlud. Yn yr un funud gollyngodd y Groegiaid eu hangor olaf. Llusgodd nes i’r llong orwedd bedwar can llath i’r gorllewin o’r graig a elwir Maen y Bugail, neu West Mouse, mewn rhyw dri deg chwe throedfedd o ddŵr." + c("lb67b", "lb67j"),
    "!! naf-westmouse",
    "Mewn llun a dynnwyd o’r awyr y diwrnod hwnnw, a argraffwyd yng nghylchgrawn y badau achub y mis Mawrth canlynol, gellir gweld y llythyren M ar y simnai. Tynnaf eich llygad at y blaen. Saif triongl mawr du o’r corff yn glir o’r môr, ac ychydig yn ôl ar hyd y llong mae’r dŵr yn tywallt oddi arni’n llenni." + c("lb67b"),
    "Tua phedwar o’r gloch, a’r haul wedi machlud, daeth Thomas Alcock â’r St Cybi o amgylch starn y Nafsiporos. Siglodd y llong a rholio i lawr arno. Trawodd bargod y starn ergyd drom ar ochr chwith y bad achub. Cofiai Harvey sgriw’r llong yn troi o fewn ychydig droedfeddi i’w llyw eu hunain. Rhoddodd Alcock yr injans yn llawn ymlaen a dod yn rhydd." + c("lb67b", "harvey"),
    "Cyn ceisio eto roedd yn rhaid i ddynion Caergybi weld pa mor gyflym yr oedd y llanw’n eu cario. Oddi ar y gornel hon o Gymru mae’r llanw’n rhedeg yn gryf hyd yn oed mewn tywydd teg. Rhaid i’r dŵr sy’n dod heibio’r penrhyn wasgu heibio Ynysoedd y Moelrhoniaid. Lle mae’r swnt yn culhau, mae’r llif yn cyflymu. Troesant y St Cybi i wynebu’r trai, y llanw’n rhedeg allan, a phrofi’r injans ar wahanol gyflymderau nes bod y bad yn sefyll yn ei unfan." + c("lb67b", "bangor"),
    "Roedd angen rhwng 500 a 600 tro y funud i’w cadw yn yr un lle. Amcangyfrifwyd bod y llanw’n rhedeg ar bum not, pum milltir fôr yr awr. Ar draws y llanw hwnnw gorweddai’r Nafsiporos, yn rholio ar adegau bymtheg gradd ar hugain bob ffordd." + c("lb67b"),
    "Yna gwelsant beth oedd yn crogi uwch eu pennau. Roedd y Groegiaid wedi troi un o’u cychod eu hunain allan dros yr ochr. Roedd y rhaff ar y pen blaen wedi’i gollwng a holl bwysau’r cwch yn crogi o’r pen arall. Yn union y tu ôl iddo, i lawr ochr y llong, crogai’r ysgol." + c("lb67b"),
    "## Y Dyn ar yr Ysgol",
    "Syrthiodd y gwaith o gael y dynion i lawr ar Anestis Rokopoulos. Roeddent i wisgo’u siacedi achub a mynd un ar y tro, yr ieuengaf gyntaf. Ef fyddai’r olaf. Roedd y capten a thri o’i ddynion wedi penderfynu aros gyda’r llong." + c("feat"),
    "I fyny ar y bont clywodd John Patsoulas, y prif beiriannydd, lais o Gaergybi ar y radio. Cofiai’r geiriau hanner canrif yn ddiweddarach: ‘You will see your ladies and babies at Christmas’, ‘Fe welwch eich gwragedd a’ch babanod adeg y Nadolig.’" + c("feat"),
    "Roedd Thomas Alcock am fod allan ar y dec blaen gyda’i ail lywiwr, Will Jones, lle gallai gael gafael yn y dynion wrth iddynt ddod i lawr. Roedd y dyn a weithiai fel arfer yn y blaen yn sâl. Gofynnodd Alcock i Harvey gymryd y llyw. Holodd Harvey farn y swyddogion eraill a’r peirianwyr. Cytunasant, ac aeth Alcock ymlaen." + c("lb67b", "kipling"),
    "Roedd Dic eisoes wedi dod yn ddigon agos i gyffwrdd â’r llong. Gyrrodd y cwch crog ef ymaith, ac ar ei rediad nesaf ni ddaeth neb i lawr ato. Nawr roedd dyn ar yr ysgol." + c("lb67b"),
    "Rhwng hanner awr wedi pedwar a phump, daeth Harvey i mewn ar ochr gysgodol y llong, o ychydig i fyny’r llanw. Ei fwriad oedd gadael i’r union lif y bu’r St Cybi yn llafurio yn ei erbyn ei chario’r ychydig droedfeddi olaf at yr ysgol." + c("lb67b"),
    "Un funud roedd y dyn ar yr ysgol islaw lefel canllawiau’r bad achub. Y funud nesaf roedd ymhell uwch pennau’r dynion a oedd yn aros i’w ddal. Wrth i’r bad godi i’w gyfarfod tynnodd dynion Caergybi ef i mewn. Dilynodd pedwar arall ef." + c("lb67b"),
    "Fwy nag unwaith trawodd y ddau gwch yn erbyn ei gilydd, blaen yn erbyn blaen. Yn union wrth i’r pumed dyn ddod i mewn, aeth y rhaff olaf." + c("lb67b"),
    "Roedd gan Harvey yr injans yn rhedeg yn ôl, yn barod i fynd â’r St Cybi tuag yn ôl ar gyflymder llawn. Wrth y waedd neidiodd y dynion ar y dec blaen yn ôl. Glaniodd y cwch â’i wyneb i waered lle buont yn sefyll a gwastatáu pyst y cadwyni canllaw. Roeddent wedi agor ffenest yn y tŷ olwyn i weld yn well. Drwyddi daeth y rhwyfau." + c("harvey", "kipling", "lb67b"),
    "Wrth i’r St Cybi fynd yn ôl llithrodd y llanastr oddi ar ei blaen ac i’r môr rhyngddi a’r llong. Roedd y dynion yn clirio’r dec i fynd i mewn eto pan ddaeth y Watkin Williams i fyny." + c("lb67b"),
    "Daeth Dic Evans â hi at yr ysgol a’i dal yno tra cymerodd dynion Moelfre ddeg morwr oddi ar y Nafsiporos. Roedd Anestis wedi gwylio Dic wrth ei waith. ‘He was like a sea wolf,’ meddai, ‘Roedd fel blaidd y môr.’ Cofiai David Evans don yn codi eu bad achub eu hunain i fyny ar ddec y llong Roegaidd. Cariodd ton arall hwy i ffwrdd eto." + c("david", "feat", "lb67b"),
    "Aeth y ddau fad yn ôl i gael golwg. Ni welent neb ar y dec. O’r pedwar ar bymtheg o Roegiaid, roedd gan y St Cybi bump, a chan y Watkin Williams ddeg. Roedd y pedwar arall wedi aros gyda’u llong." + c("lb67b"),
    "## Y Pedwar a Arhosodd",
    "Am hanner awr wedi chwech daeth y ddau fad achub i mewn i Gaergybi gyda’i gilydd. Aeth ambiwlans â phedwar o’r Groegiaid i’r ysbyty. Roedd amser i ddynion Caergybi gael paned o de. Yna, ar gais y Capten Katsoufis, aethant allan eto." + c("lb67b"),
    "Pan gyrhaeddasant y Nafsiporos eto roedd yr awyrenwyr yn gollwng rafftiau achub wedi’u goleuo iddi. Drwy’r nos cadwodd y St Cybi wyliadwriaeth. Y tynfad a ddaeth i dynnu’r llong oedd yr Utrecht, yr union un a fu ar ei ffordd at y Vinland pan orffennodd Dic Evans waith ei fore." + c("lb67a", "lb67b"),
    "Wrth y golau a roddai’r awyrennau iddynt a golau eu fflerau eu hunain, tywysodd dynion Caergybi yr Iseldirwyr i mewn. Dangosasant i’r tynfad ffordd i mewn at y Nafsiporos a ffordd allan eto â’r llong y tu ôl iddi. Am 6.56 fore Sadwrn 3 Rhagfyr roedd y rhaff dynnu’n sownd. Am 7.58 roedd y St Cybi gartref. Roedd pob un o bedwar ar bymtheg dyn y Nafsiporos wedi goroesi." + c("lb16", "lb67b"),
    "Mae’r amgueddfa forwrol yng Nghaergybi yn cadw arwyddlun o’r St Cybi, a gyflwynwyd y mis Rhagfyr hwnnw. Mae’r Cymry wedi cadw bad Moelfre ei hun. Daeth y Watkin Williams, rhif 922, i’r casgliad cenedlaethol yn 1983." + c("nhs", "pcw") + _MUS,
    "Ar 21 Mawrth 1967 anrhydeddwyd pob un o ddau ddyn ar bymtheg y ddau fad achub am eu rhan yn yr achub. Derbyniodd Harold Harvey fedal aur Sefydliad Cenedlaethol Brenhinol y Badau Achub. I Dic Evans, a oedd eisoes â’r aur, roedd bar i’w wisgo ar ei ruban. Cafodd Thomas Alcock a’r ddau beiriannydd, Eric Jones o Gaergybi ac Evan Owens o Foelfre, yr anrhydeddau arian. Ymhlith y deuddeg a anrhydeddwyd ag efydd roedd David Evans a Graham Drinkwater." + c("lb16", "lb67j"),
    "Fe aeth y Groegiaid adref at eu teuluoedd, er i’r Nadolig eu cael yn Lerpwl o hyd. Wedi iddynt gyrraedd Piraeus o’r diwedd, aeth Anestis, Babis a John eu ffyrdd eu hunain. Pan gyfarfuant eto ym mis Hydref 2014, am y tro cyntaf ers gadael y llong, roedd ganddynt luniau i’w dangos i’w gilydd o’u plant a’u hwyrion." + c("lb16", "feat"),
    "Hanner can mlynedd wedi’r achub, anfonodd Anestis neges i Gaergybi, lle’r oedd y llanc pedair ar bymtheg oed bellach yn rhedeg gorsaf y bad achub. Roedd gan yr ail swyddog, a oedd yn gapten erbyn hynny, ei ffordd ei hun o gyfrif y bywydau a achubodd dynion Môn: ‘I make a family and I make grandchildren only because of these people’, ‘Mae gen i deulu ac mae gen i wyrion dim ond oherwydd y bobl hyn.’" + c("feat", "ybw"),
]

STORY = dict(id="anglesey-lifeboats-nafsiporos", era="modern", art="ship", mins=11, figs=FIGS,
  people=[],
  places=[],
  links=[("town-moelfre.html", "Moelfre", "Moelfre"),
         ("town-holyhead.html", "Holyhead", "Caergybi"),
         ("event-the-royal-charter-storm.html", "The Royal Charter Storm", "Storm y Royal Charter"),
         ("trail-sea.html", "Wales and the Sea", "Cymru a’r Môr")],
  en=TITLE, cy=TITLE_CY,
  sumEn="David Evans had just changed into dry clothes when the call came to go out again. On 2 December 1966 the men of Holyhead and Moelfre took fifteen sailors off a Greek ship in a hurricane. Four stayed aboard, and the Holyhead boat went back for the night.",
  sumCy="Roedd David Evans newydd newid i ddillad sych pan ddaeth yr alwad i fynd allan eto. Ar 2 Rhagfyr 1966 cymerodd dynion Caergybi a Moelfre bymtheg morwr oddi ar long o Wlad Groeg mewn corwynt. Arhosodd pedwar ar ei bwrdd, ac aeth bad Caergybi yn ôl am y nos.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "anglesey-lifeboats-nafsiporos": dict(cy_slug="badau-achub-mon-a-r-nafsiporos",
        picture="c:Moelfre Seawatch Centre and Lifeboat Station - geograph.org.uk - 8357.jpg",
        related=["atlantic-sea-roads", "dolgarrog-1925", "aberfan"],
        subjects=["industry", "modern"], dwb=[],
        refs=[(_W, "Royal National Life-boat Institution", "Two Gold Medals", "The Life-Boat, vol. XL, no. 419, March 1967, pp. 7–14",
               "The full report of the rescue, with the times, the aerial photograph and the medals.",
               "Yr adroddiad llawn ar yr achub, gyda’r amseroedd, y llun o’r awyr a’r medalau.", _LB67),
              (_W, "Royal National Life-boat Institution", "Chairman Praises All for Their Efforts", "The Life-Boat, vol. XL, no. 420, June 1967",
               "The annual meeting of 21 March 1967 and the citations for all seventeen men.",
               "Cyfarfod blynyddol 21 Mawrth 1967 a’r dyfyniadau i’r dau ddyn ar bymtheg.", _LB67J),
              (_W, "Royal National Life-boat Institution", "First Gold Medal for Ten Years", "The Life-Boat, vol. XXXV, no. 391, March 1960",
               "Dic Evans and the five men of Moelfre who saved the crew of the Hindlea in 1959.",
               "Dic Evans a phump dyn Moelfre a achubodd griw’r Hindlea yn 1959.", _LB60),
              (_W, "Harold H. Harvey", "Looking back… An open letter to the crews and members of the RNLI", "The Lifeboat, vol. XLIII, no. 448, summer 1974",
               "The inspector who took the wheel of the St Cybi remembers the day.",
               "Yr arolygydd a gymerodd lyw’r St Cybi yn cofio’r diwrnod.", _LB74),
              (_W, "Vicki Lovegrove-Fray", "The night of the Nafsiporos rescue", "Lifeboat, winter 2016/17",
               "The fiftieth-anniversary story, with the timeline, the crews by name and the reunion of the Greek seamen.",
               "Stori’r hanner canmlwyddiant, gyda’r llinell amser, enwau’r criwiau ac aduniad y morwyr Groegaidd.", _LB16),
              (_W, "RNLI", "Saving the Nafsiporos: 50 years on", "rnli.org, 1 December 2016",
               "The voyage, the lost anchor and the rescue as the men of the Nafsiporos remember it, with filmed testimony.",
               "Y fordaith, yr angor a gollwyd a’r achub fel y cofia dynion y Nafsiporos, gyda thystiolaeth ar ffilm.", _FEAT),
              (_W, "BBC North West Wales", "Maritime Memories: Rescues at sea; Lives on the line", "BBC, 2006 (archive PDF)",
               "David Evans of Moelfre and Ray Kipling on the day of the Nafsiporos.",
               "David Evans o Foelfre a Ray Kipling ar ddiwrnod y Nafsiporos.", _BBC),
              (_W, "National Historic Ships UK", "Watkin Williams", "National Register of Historic Vessels, no. 1575",
               "The Moelfre lifeboat of 1956, now in the national collection at Nantgarw.",
               "Bad achub Moelfre o 1956, sydd bellach yn y casgliad cenedlaethol yn Nantgarw.", _NHS)]),
}
