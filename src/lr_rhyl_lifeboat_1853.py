"""The Rhyl lifeboat disaster, 22 January 1853: a long read
(story-rhyl-lifeboat-disaster-1853.html, /en/long-reads/rhyl-lifeboat-disaster-1853, /cy/erthyglau/trychineb-bad-achub-y-rhyl-1853).

No Wikipedia. Every source cited here was opened and read. rnli.org, Coflein, Geograph and Welsh Newspapers Online refused and are not used;
the Life-boat journal is read on the RNLI's open magazine archive, and the inquest in the North Wales Chronicle as printed by the University of Liverpool.
The boat lost in 1853 was NOT tubular: she was a self-righting boat by Beeching of Great Yarmouth. The tubular boat came to Rhyl in February 1856.
Sources that disagree, and what the page does:
- Launch: half past four (newspaper), about five (Owen Jones): between the two.
- Where she went over: half a mile (newspaper), "nearer" than a quarter of a mile (Owen Jones), three quarters (Rhyl Journal 2023): the coxswain's words are followed.
- An 1854 newspaper says seven were lost: six, as all the others.
- The end of the inquest was not found: the page says only that it was put off for a week.
- The third tubular boat came in 1896 or 1897: the page says that a new one was sent in 1896, the year in which she was built.
"""
from lrkit import SA2, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-rlb-")

FIGS = {
    "rlb-memorial": fig("Rhyl Lifeboat Memorial - geograph.org.uk - 4890523.jpg", "Gerald England", SA2,
        "The memorial on the promenade at Rhyl to the six men of the lifeboat Gwylan-y-Môr",
        "Y gofeb ar y promenâd yn y Rhyl i chwe dyn y bad achub Gwylan-y-Môr", 640, 481),
    "rlb-moelfre": fig("Moelfre Seawatch Centre and Lifeboat Station - geograph.org.uk - 8357.jpg", "Keith Williamson", SA2,
        "The lifeboat station at Moelfre in Anglesey. The Royal Charter was wrecked near here in the storm of 1859",
        "Gorsaf y bad achub ym Moelfre, Ynys Môn. Ger yma y drylliwyd y Royal Charter yn storm 1859", 500, 375),
}

_L = "https://www.liverpool.ac.uk/~cmi/"
_M = "https://lifeboatmagazinearchive.rnli.org/volume/"
_LIV = _L + "dee/wrecks/rhylLB.html"
_GOV = "https://liverpool.ac.uk/~cmi/books/miscWr/govanH.html"
_END = "https://liverpool.ac.uk/~cmi/books/miscWr/endeavour.html"
_ST1 = _M + "01/01/additional-life-boat-stations"
_CAU = _M + "01/07/lytham-and-rhyl-life-boats"
_S54 = _M + "02/15/services-of-life-boats"
_NEW = _M + "02/21/additional-stations-and-new-life-boats"
_MIN = _M + "03/23/abstract-from-the-meetings-of-the-committee-for-the-year-1855"
_TUB = _M + "18/202/sketch-of-the-progress-made-in-the-construction-of-coast-life-boats-1785-1900-no-6"
_SLO = _M + "04/29/a-small-sloop"
_ORI = _M + "04/35/orientan-of-lancaster"
_LAD = _M + "12/131/lady-stuart"
_LEG = _M + "16/185/additional-stations-and-new-life-boats"
_VAN = _M + "22/251/a-boat"
_CAR = _M + "31/340/a-tubular-life-boat"
_HOV = _M + "37/402/first-rescue-ever-from-a-hovercraft"
_PCW = "https://www.peoplescollection.wales/items/45157"
_HPM = "https://historypoints.org/index.php?page=1853-lifeboat-tragedy-memorial-rhyl"
_HPS = "https://historypoints.org/index.php?page=rhyl-lifeboat-station"
_RJ = "https://www.rhyljournal.co.uk/news/23269665.rhyl-lifeguards-mark-170th-anniversary-rhyl-lifeboat-disaster/"
_RMG = "https://www.rmg.co.uk/collections/objects/rmgc-object-68547"
_LB, _LBC = "The Life-boat, journal of the National Life-boat Institution", "The Life-boat, cylchgrawn y National Life-boat Institution"

CITES = dict([
    _src("chron", "North Wales Chronicle, January 1853", "North Wales Chronicle, Ionawr 1853", "Rhyl lifeboat disaster 1853", "North Wales Chronicle, 28 January 1853, printed in full by the University of Liverpool", "North Wales Chronicle, 28 Ionawr 1853, a argraffwyd yn llawn gan Brifysgol Lerpwl",
         "The evidence of Owen Jones at the inquest, the names of the six, and the Lytham capsize of October 1852.", "Tystiolaeth Owen Jones yn y cwest, enwau’r chwech, a throi bad Lytham ym mis Hydref 1852.", _LIV),
    _src("govan", "University of Liverpool, Govan Hill", "Prifysgol Lerpwl, y Govan Hill", "Govan Hill 1853", "University of Liverpool, with Freeman’s Journal, 4 February 1853", "Prifysgol Lerpwl, gyda Freeman’s Journal, 4 Chwefror 1853",
         "The ship that the lifeboat went out to find.", "Y llong yr aeth y bad achub i chwilio amdani.", _GOV),
    _src("endeavour", "University of Liverpool, Endeavour", "Prifysgol Lerpwl, yr Endeavour", "Endeavour 1854", "University of Liverpool, with the North Wales Chronicle, 7 October 1854", "Prifysgol Lerpwl, gyda’r North Wales Chronicle, 7 Hydref 1854",
         "The three men saved by the same boat in October 1854.", "Y tri dyn a achubwyd gan yr un bad ym mis Hydref 1854.", _END),
    _src("first", "The Life-boat, no. 1", "The Life-boat, rhif 1", "Additional Life-boat Stations", _LB + ", no. 1", _LBC + ", rhif 1",
         "Rhyl’s first boat, of iron, and her coxswain, Owen Jones.", "Bad cyntaf y Rhyl, o haearn, a’i llywiwr, Owen Jones.", _ST1),
    _src("cause", "The Life-boat, no. 7", "The Life-boat, rhif 7", "Lytham and Rhyl Life-boats", _LB + ", no. 7", _LBC + ", rhif 7",
         "The Institution’s study of why both boats went over.", "Astudiaeth y Sefydliad o’r rheswm y trodd y ddau fad.", _CAU),
    _src("serve", "The Life-boat, no. 15", "The Life-boat, rhif 15", "Services of Life-boats", _LB + ", no. 15", _LBC + ", rhif 15",
         "The rescue of October 1854, and the credit due to the crew.", "Achubiaeth Hydref 1854, a’r clod oedd yn ddyledus i’r criw.", _S54),
    _src("tubular", "The Life-boat, no. 21", "The Life-boat, rhif 21", "Additional Stations and New Life-boats", _LB + ", no. 21", _LBC + ", rhif 21",
         "Why the people of Rhyl asked for a different boat, and how it was made.", "Pam y gofynnodd pobl y Rhyl am fad gwahanol, a sut y gwnaed ef.", _NEW),
    _src("minutes", "The Life-boat, no. 23", "The Life-boat, rhif 23", "Abstract from the Meetings of the Committee", _LB + ", no. 23", _LBC + ", rhif 23",
         "What the boat and the boathouse cost, and the thanks of the Reverend H. Morgan.", "Cost y bad a’r cwt, a diolch y Parchedig H. Morgan.", _MIN),
    _src("sketch", "The Life-boat, no. 202", "The Life-boat, rhif 202", "Sketch of the Progress Made in the Construction of Coast Life-boats, no. 6", _LB + ", no. 202", _LBC + ", rhif 202",
         "The Richardsons of Bala, the voyage of the Challenger, and the boat built for Rhyl in 1896.", "Teulu Richardson o’r Bala, mordaith y Challenger, a’r bad a wnaed i’r Rhyl yn 1896.", _TUB),
    _src("sloop", "The Life-boat, no. 29", "The Life-boat, rhif 29", "A Small Sloop", _LB + ", no. 29", _LBC + ", rhif 29",
         "The fishermen taken off on 7 March 1858.", "Y pysgotwyr a achubwyd ar 7 Mawrth 1858.", _SLO),
    _src("oriental", "The Life-boat, no. 35", "The Life-boat, rhif 35", "The Schooner Oriental, of Lancaster", _LB + ", no. 35", _LBC + ", rhif 35",
         "The rescue of 26 October 1859.", "Achubiaeth 26 Hydref 1859.", _ORI),
    _src("lady", "The Life-boat, no. 131", "The Life-boat, rhif 131", "Lady Stuart", _LB + ", no. 131", _LBC + ", rhif 131",
         "The schooner that went through the pier.", "Y sgwner a aeth drwy’r pier.", _LAD),
    _src("legacy", "The Life-boat, no. 185", "The Life-boat, rhif 185", "Additional Stations and New Life-boats", _LB + ", no. 185", _LBC + ", rhif 185",
         "Henry Thomas Richardson’s legacy, so that boats named after his mother and father would be kept on the coast.", "Cymynrodd Henry Thomas Richardson, fel y cedwid badau ag enwau ei fam a’i dad ar yr arfordir.", _LEG),
    _src("van", "The Life-boat, no. 251", "The Life-boat, rhif 251", "A Boat", _LB + ", no. 251", _LBC + ", rhif 251",
         "The bathing-van attendant who was carried out to sea.", "Gofalwr y cerbydau ymdrochi a gludwyd allan i’r môr.", _VAN),
    _src("caroline", "The Life-boat, no. 340", "The Life-boat, rhif 340", "A Tubular Life-boat", _LB + ", no. 340", _LBC + ", rhif 340",
         "The Caroline Richardson, the last of her kind.", "Y Caroline Richardson, yr olaf o’i bath.", _CAR),
    _src("hover", "The Life-boat, no. 402", "The Life-boat, rhif 402", "First Rescue Ever from a Hovercraft", _LB + ", no. 402", _LBC + ", rhif 402",
         "The night of 17 September 1962.", "Noson 17 Medi 1962.", _HOV),
    _src("pcw", "Royal Commission, People’s Collection Wales", "Y Comisiwn Brenhinol, Casgliad y Werin Cymru", "Rhyl lifeboat rescues Oriental’s crew, 26 Oct 1859", "Royal Commission on the Ancient and Historical Monuments of Wales, People’s Collection Wales", "Comisiwn Brenhinol Henebion Cymru, Casgliad y Werin Cymru",
         "The founding of the station, the tubular boat and her rescues.", "Sefydlu’r orsaf, y bad tiwbaidd a’i achubiadau.", _PCW),
    _src("memorial", "HistoryPoints, the memorial", "HistoryPoints, y gofeb", "1853 lifeboat tragedy memorial, Rhyl", "HistoryPoints.org", "HistoryPoints.org",
         "The memorial of 2013, the boat, and the words of Owen Jones.", "Cofeb 2013, y bad, a geiriau Owen Jones.", _HPM),
    _src("station", "HistoryPoints, the station", "HistoryPoints, yr orsaf", "Rhyl lifeboat station", "HistoryPoints.org", "HistoryPoints.org",
         "The lifeboat at Rhyl from 1852 to our own time.", "Y bad achub yn y Rhyl o 1852 hyd ein dyddiau ni.", _HPS),
    _src("journal", "Rhyl Journal, 2023", "Rhyl Journal, 2023", "The 170th anniversary of the Rhyl Lifeboat Disaster", "Rhyl Journal, January 2023", "Rhyl Journal, Ionawr 2023",
         "The families of the six, and the crew of today at the memorial.", "Teuluoedd y chwech, a chriw heddiw wrth y gofeb.", _RJ),
    _src("model", "National Maritime Museum", "Yr Amgueddfa Forwrol Genedlaethol", "Model of a tubular lifeboat", "Royal Museums Greenwich, SLR2588", "Royal Museums Greenwich, SLR2588",
         "How the tubular boats suited the sandbanks of the Dee.", "Sut yr oedd y badau tiwbaidd yn gweddu i fanciau tywod Dyfrdwy.", _RMG),
])

TITLE = "Rhyl, 1853: The Six Men of the Lifeboat Gwylan-y-Môr"
TITLE_CY = "Y Rhyl, 1853: Chwe Dyn y Bad Achub Gwylan-y-Môr"

_T = [
    ("Owen Jones was told by his wife. It was about five o’clock on Saturday 22 January 1853, and a winter dusk was coming down on Rhyl. She said that there was a signal up at the telegraph, and that a ship was in distress.[[chron]]",
     "Ei wraig a ddywedodd wrth Owen Jones. Roedd hi tua phump o’r gloch ddydd Sadwrn, 22 Ionawr 1853, a’r cyfnos yn disgyn ar y Rhyl. Dywedodd fod arwydd i fyny wrth y telegraff, a bod llong mewn trybini.[[chron]]"),
    ("He was the coxswain of the lifeboat. He went out that evening with eight others in the Gwylan-y-Môr, the Seagull, to look for a ship on the sandbanks off the mouth of the Dee. Three of the nine came home alive.[[chron,memorial]]",
     "Ef oedd llywiwr y bad achub. Aeth allan y noson honno gydag wyth arall yn y Gwylan-y-Môr i chwilio am long ar y banciau tywod ger aber afon Dyfrdwy. Tri o’r naw a ddaeth adref yn fyw.[[chron,memorial]]"),
    ("|| Date | Saturday 22 January 1853", "|| Dyddiad | Dydd Sadwrn, 22 Ionawr 1853"),
    ("|| Boat | Gwylan-y-Môr, 26 feet long, eight oars and a sail", "|| Bad | Gwylan-y-Môr, 26 troedfedd o hyd, wyth rhwyf a hwyl"),
    ("|| Lost | David George, John Evans, Phillip Jones, Thomas Jones, John Edwards, William Parry", "|| Collwyd | David George, John Evans, Phillip Jones, Thomas Jones, John Edwards, William Parry"),
    ("|| Saved | Owen Jones, coxswain; Peter Edwards; John Williams", "|| Achubwyd | Owen Jones, llywiwr; Peter Edwards; John Williams"),
    ("|| Memorial | On the promenade at Rhyl, 2013", "|| Cofeb | Ar y promenâd yn y Rhyl, 2013"),

    ("## A New Town on the Sand", "## Tref Newydd ar y Tywod"),
    ("Rhyl was a young town then. Before 1826 there had been only a few scattered houses on that shore. Then people began to come for the bathing. By 1849 there were three hotels, new lodging houses, sea-water baths, and a station on the railway from Chester to Holyhead. Steamers from Liverpool landed visitors every day at the Foryd, the harbour at the mouth of the river Clwyd.[[cite:t3a-lewis-rhyl,g24-lewis-rhyl]]",
     "Tref ifanc oedd y Rhyl bryd hynny. Cyn 1826 nid oedd ond ychydig o dai gwasgaredig ar y lan honno. Yna dechreuodd pobl ddod i ymdrochi. Erbyn 1849 roedd yno dri gwesty, tai llety newydd, baddonau dŵr môr, a gorsaf ar y rheilffordd o Gaer i Gaergybi. Glaniai agerlongau o Lerpwl ymwelwyr bob dydd yn y Foryd, yr harbwr wrth aber afon Clwyd.[[cite:t3a-lewis-rhyl,g24-lewis-rhyl]]"),
    ("-> town-rhyl.html | Rhyl, from a few houses to a great seaside town", "-> town-rhyl.html | Y Rhyl, o ychydig dai i dref fawr ar lan y môr"),
    ("Rhyl lies in the track of every ship bound for Chester and the Dee, and of the ships that pass between the Menai Strait and Liverpool. Several bad wrecks had happened near by.[[first]] There are long banks of sand off the mouth of the Dee, and the tide goes back from them and comes in over them again. A ship that ran on to one of them at low water had only a few hours.",
     "Saif y Rhyl ar lwybr pob llong sy’n mynd i Gaer ac i afon Dyfrdwy, a’r llongau sy’n mynd rhwng y Fenai a Lerpwl. Bu sawl llongddrylliad drwg gerllaw.[[first]] Mae banciau hir o dywod ger aber afon Dyfrdwy, ac mae’r llanw’n cilio oddi arnynt ac yn dod i mewn drostynt drachefn. Ychydig oriau a oedd gan long a drawai un ohonynt ar drai."),
    ("In February 1850 the Shipwrecked Fishermen and Mariners’ Society called a public meeting to ask for help with a lifeboat at Rhyl. The boathouse was put up close to the beach, on Lord Dinorben’s land, between the river and the sea.[[pcw]] It had doors at both ends, so that the boat could be taken out to the one or to the other.[[station]]",
     "Ym mis Chwefror 1850 galwodd Cymdeithas y Pysgotwyr a’r Morwyr Drylliedig gyfarfod cyhoeddus i ofyn am gymorth i gael bad achub i’r Rhyl. Codwyd y cwt yn agos at y traeth, ar dir yr Arglwydd Dinorben, rhwng yr afon a’r môr.[[pcw]] Roedd iddo ddrysau yn y ddau ben, fel y gellid mynd â’r bad allan at y naill neu’r llall.[[station]]"),
    ("The first boat came from New York. Joseph Francis had built her out of corrugated iron, 27 feet long and nearly flat underneath, with six oars. The man chosen to be her coxswain was Owen Jones.[[first,pcw]] The iron boat did not suit the place, and the Society sent another.[[pcw]]",
     "O Efrog Newydd y daeth y bad cyntaf. Joseph Francis a’i gwnaeth, o haearn rhychiog, yn 27 troedfedd o hyd a bron yn wastad oddi tano, gyda chwe rhwyf. Y dyn a ddewiswyd yn llywiwr arno oedd Owen Jones.[[first,pcw]] Nid oedd y bad haearn yn addas i’r lle, ac anfonodd y Gymdeithas un arall.[[pcw]]"),

    ("## The Boat That Would Right Herself", "## Y Bad a Godai’n Ôl Ohono’i Hun"),
    ("In those years everybody who cared about ships was talking about lifeboats. The Duke of Northumberland had offered a hundred guineas for the best design, and the models had poured in. The prize went to James Beeching, a boatbuilder of Great Yarmouth. If his boat was thrown over by the sea, she would turn herself up the right way again.[[chron,cause]]",
     "Yn y blynyddoedd hynny roedd pawb a ofalai am longau yn siarad am fadau achub. Roedd Dug Northumberland wedi cynnig can gini am y cynllun gorau, ac roedd y modelau wedi llifo i mewn. Aeth y wobr i James Beeching, adeiladwr badau o Great Yarmouth. Pe bai’r môr yn taflu ei fad drosodd, codai’n ôl ohono’i hun.[[chron,cause]]"),
    ("The new boat at Rhyl came from Beeching’s yard. She was painted with a Welsh name, Gwylan-y-Môr, and she was smaller than the boat that had won the prize: 26 feet long and six and a half wide. She had eight oars, and a mast and a sail.[[memorial,chron]] There was water in her for ballast, about eighteen hundredweight of it.[[cause]]",
     "O iard Beeching y daeth bad newydd y Rhyl. Enw Cymraeg oedd arno, Gwylan-y-Môr, ac roedd yn llai na’r bad a enillodd y wobr: 26 troedfedd o hyd a chwech a hanner o led. Roedd ganddo wyth rhwyf, a mast a hwyl.[[memorial,chron]] Dŵr oedd ei falast, tua deunaw canpwys ohono.[[cause]]"),
    ("The Society put boats from the same yard at other places, and one of them was at Lytham, across the water in Lancashire. On 1 October 1852 the Lytham crew took theirs out to see what she could do. She went over with the sail up and did not come back. Eight of the eleven men who had set out in her were drowned.[[chron]]",
     "Gosododd y Gymdeithas fadau o’r un iard mewn lleoedd eraill, ac roedd un ohonynt yn Lytham, dros y dŵr yn sir Gaerhirfryn. Ar 1 Hydref 1852 aeth criw Lytham â’u bad allan i weld beth y gallai ei wneud. Trodd drosodd a’i hwyl i fyny, ac ni chododd yn ôl. Boddwyd wyth o’r un dyn ar ddeg a aethai allan ynddo.[[chron]]"),
    ("That was sixteen weeks before the Saturday when Owen Jones’s wife came to him with her news.",
     "Un wythnos ar bymtheg oedd hynny cyn y dydd Sadwrn y daeth gwraig Owen Jones ato â’i newydd."),

    ("## Three Miles Out", "## Tair Milltir Allan"),
    ("The message said that there was a vessel on the West Hoyle, and that her masts were gone.[[chron]] She was very probably the Govan Hill, a schooner of Ayr, carrying grain from Dundalk to Liverpool under a master called McAlister. She was lost on that bank with all her hands, and the lifeboat is recorded as having been launched to her.[[govan]]",
     "Dywedai’r neges fod llong ar fanc West Hoyle, a’i mastiau wedi mynd.[[chron]] Y Govan Hill oedd hi, yn ôl pob tebyg, sgwner o Ayr a gludai rawn o Dundalk i Lerpwl dan gapten o’r enw McAlister. Collwyd hi ar y banc hwnnw gyda phawb a oedd ynddi, a chofnodir mai ati hi y lansiwyd y bad achub.[[govan]]"),
    ("Owen Jones thought it over. He knew that the ship was on the bank already and that the tide was making, and he had seen a boat with sails going out to her. He said to the crew and to a Mr Wauklyn that it was hardly worth while to go. Mr Wauklyn answered that he had better make an attempt.[[chron]] So he asked his men. “The crew were all willing to go,” he said afterwards.[[chron]]",
     "Ystyriodd Owen Jones y peth. Gwyddai fod y llong eisoes ar y banc a bod y llanw’n codi, ac roedd wedi gweld bad hwyliau yn mynd allan ati. Dywedodd wrth y criw ac wrth Mr Wauklyn mai prin yr oedd yn werth mynd. Atebodd Mr Wauklyn y byddai’n well iddo roi cynnig arni.[[chron]] Felly gofynnodd i’w ddynion. “The crew were all willing to go,” meddai wedyn: roedd y criw i gyd yn fodlon mynd.[[chron]]"),
    ("They put on their lifebelts, all nine of them, and rowed out from the Foryd.[[chron,memorial]] They pulled for three miles to get clear of the land. Then they put up the sail with a reef in it and ran down towards the bank. It was blowing what Owen Jones called a moderate gale.[[chron]]",
     "Gwisgasant eu gwregysau achub, bob un o’r naw, a rhwyfo allan o’r Foryd.[[chron,memorial]] Rhwyfasant am dair milltir i fynd yn glir o’r tir. Yna codasant yr hwyl, wedi ei lleihau, a rhedeg i lawr tua’r banc. Roedd hi’n chwythu’n dymestl gymedrol, yng ngeiriau Owen Jones.[[chron]]"),
    ("They came to within half a mile of the place, and there was nothing there. The tide had covered the ship. They looked, and could not find her, and they turned the boat round for home.[[chron]]",
     "Daethant o fewn hanner milltir i’r lle, ac nid oedd dim yno. Roedd y llanw wedi gorchuddio’r llong. Buont yn chwilio, a methu â dod o hyd iddi, a throesant y bad tuag adref.[[chron]]"),

    ("## A Quarter of a Mile from Home", "## Chwarter Milltir o Gartref"),
    ("The wind was behind them now and to the side, from the north-north-east. They were about a quarter of a mile from the shore when a sea came in over the left side, and David George was carried overboard. They got hold of him and pulled him in again.[[chron]]",
     "Roedd y gwynt y tu ôl iddynt bellach ac o’r ochr, o’r gogledd-ogledd-ddwyrain. Roeddent tua chwarter milltir o’r lan pan ddaeth ton i mewn dros yr ochr chwith, a chludwyd David George dros y bwrdd. Cawsant afael ynddo a’i dynnu i mewn drachefn.[[chron]]"),
    ("They went on a little way. Then a heavy sea broke right over the boat. She gave a lurch and turned over, face down in the water, and there she stayed.[[chron]]",
     "Aethant ymlaen ychydig. Yna torrodd ton drom ar draws y bad. Rhoes ei ochr i lawr a throi drosodd, a’i wyneb yn y dŵr, ac felly yr arhosodd.[[chron]]"),
    ("She was the boat that would right herself, and she did not. Owen Jones climbed on to her bottom and pulled two of the men up after him. The three of them held on there. The newspaper says that it was ten minutes or more before she came up again, and when she did she threw them all back into the sea.[[chron]]",
     "Hwn oedd y bad a godai’n ôl ohono’i hun, ac ni wnaeth. Dringodd Owen Jones ar ei waelod a thynnu dau o’r dynion i fyny ar ei ôl. Daliodd y tri eu gafael yno. Dywed y papur newydd iddo fod yn ddeng munud neu fwy cyn codi, a phan gododd taflodd hwy i gyd yn ôl i’r môr.[[chron]]"),
    ("He was a good swimmer, and he made for the boat. Two of his crew had hold of him. He went on swimming with the two men clinging to him, until another heavy sea came down on them, and when it had passed they were gone from him.[[chron]]",
     "Roedd yn nofiwr da, a throdd am y bad. Roedd dau o’i griw yn dal ynddo. Daliodd i nofio a’r ddau ddyn yn glynu wrtho, nes i don drom arall ddisgyn arnynt, a phan aeth honno heibio nid oeddent yno mwyach.[[chron]]"),
    ("He got to the boat, rested, and climbed in. Peter Edwards was in her already. John Williams was in the water at her side. He was holding the rope in his teeth. Owen Jones pulled him in.[[chron]]",
     "Cyrhaeddodd y bad, gorffwys, a dringo i mewn. Roedd Peter Edwards ynddo eisoes. Roedd John Williams yn y dŵr wrth ei ochr, yn dal y rhaff â’i ddannedd. Tynnodd Owen Jones ef i mewn.[[chron]]"),
    ("From the boat he could see the others, about fifty yards away. Then he lost sight of them. The water was not more than five feet deep by that time. He took the boathook and pushed her in to the shore.[[chron]]",
     "O’r bad gallai weld y lleill, tua hanner canllath i ffwrdd. Yna collodd olwg arnynt. Nid oedd y dŵr yn fwy na phum troedfedd o ddyfnder erbyn hynny. Cymerodd y bachyn bad a gwthio’r bad i’r lan.[[chron]]"),
    ("The sea brought the six men in within the hour.[[chron]]", "Daeth y môr â’r chwe dyn i mewn o fewn yr awr.[[chron]]"),

    ("## The Six", "## Y Chwech"),
    ("Their names were David George, John Evans, Phillip Jones, Thomas Jones, John Edwards and William Parry. The first four were married.[[chron]] They left four widows and seven children.[[journal]]",
     "Eu henwau oedd David George, John Evans, Phillip Jones, Thomas Jones, John Edwards a William Parry. Roedd y pedwar cyntaf yn briod.[[chron]] Gadawsant bedair gweddw a saith o blant.[[journal]]"),
    ("!! rlb-memorial", "!! rlb-memorial"),
    ("The inquest was held on the Monday, before the coroner, E. Price. Owen Jones told all of it, and he answered for his crew. “The men were all perfectly sober, and no blame could be attached to any,” he said. There had not been too much sail on her. All of them had their lifebelts on, and the lifebelts were good. He had looked the boat over since, and she was sound.[[chron]]",
     "Cynhaliwyd y cwest ar y dydd Llun, gerbron y crwner, E. Price. Adroddodd Owen Jones y cyfan, ac atebodd dros ei griw. Dywedodd fod y dynion i gyd yn hollol sobr, ac nad oedd bai ar yr un ohonynt. Nid oedd gormod o hwyl arno. Roedd pob un yn gwisgo ei wregys achub, a’r rheini’n rhai da. Roedd wedi archwilio’r bad er hynny, ac roedd yn gyfan.[[chron]]"),
    ("But he did not like her. “I don’t approve of her model, being too round in the bottom,” he told the coroner. With a flatter floor, he said, she would have been less likely to go over.[[chron]] The coroner put off the inquest for a week, so that he could hear more about the boat.[[chron]]",
     "Ond nid oedd yn hoff ohono. “I don’t approve of her model, being too round in the bottom,” meddai wrth y crwner: roedd ei waelod yn rhy grwn. Pe bai ei lawr yn fwy gwastad, meddai, llai tebygol fuasai o droi drosodd.[[chron]] Gohiriodd y crwner y cwest am wythnos, er mwyn clywed mwy am y bad.[[chron]]"),

    ("## What Was Wrong with the Boat", "## Beth Oedd o’i Le ar y Bad"),
    ("The National Shipwreck Institution, which is the RNLI today, looked into it too. It had not built the boats at Lytham and Rhyl, but it was afraid that nobody would trust a lifeboat again. In its journal, The Life-boat, it set out what it had learned.[[cause]]",
     "Aeth y National Shipwreck Institution, sef yr RNLI heddiw, i mewn i’r mater hefyd. Nid hwy a wnaethai’r badau yn Lytham a’r Rhyl, ond ofnent na fyddai neb yn ymddiried mewn bad achub eto. Yn eu cylchgrawn, The Life-boat, nodasant yr hyn a ddysgwyd.[[cause]]"),
    ("The first thing was the sail. A crew who are rowing can stop when they see a big wave coming up behind, and hold the boat back, and let it pass. A boat under sail cannot be stopped. That was how the breaker had caught them, the journal said, as they ran in for the shore.[[cause]]",
     "Yr hwyl oedd y peth cyntaf. Gall criw sy’n rhwyfo aros pan welant don fawr yn dod o’r tu ôl, a dal y bad yn ôl, a gadael iddi fynd heibio. Ni ellir atal bad dan hwyl. Dyna sut y daliodd y don hwy, meddai’r cylchgrawn, wrth iddynt redeg i mewn am y lan.[[cause]]"),
    ("The rest of it was the boat, and the boat was not the fault of anyone at Rhyl. People supposed that she was the one that had won the Duke’s prize, but she was not. Beeching had changed the lines. The journal had the plans of a sister boat drawn out beside the prize model, and she was narrower, and leaner in the bow, with less to hold her steady.[[cause]] The water that she carried for ballast was not properly shut in.[[serve]] When such a boat rolled, the water ran out by the pump-hole, and what was left was free to run from side to side.[[cause]] Owen Jones had said nearly the same thing in fewer words.",
     "Y bad oedd y gweddill, ac nid ar neb yn y Rhyl yr oedd y bai am y bad. Tybiai pobl mai hwn a enillodd wobr y Dug, ond nid felly yr oedd. Roedd Beeching wedi newid y llinellau. Cafodd y cylchgrawn lunio cynllun bad arall o’r un iard wrth ochr y model a enillodd y wobr, ac roedd yn gulach, ac yn feinach yn y blaen, a llai i’w gadw’n sad.[[cause]] Nid oedd y dŵr a gludai’n falast wedi ei gau i mewn yn iawn.[[serve]] Pan siglai bad o’r fath, rhedai’r dŵr allan drwy dwll y pwmp, ac roedd yr hyn a oedd ar ôl yn rhydd i redeg o ochr i ochr.[[cause]] Roedd Owen Jones wedi dweud bron yr un peth mewn llai o eiriau."),
    ("The journal asked Beeching to do away with the water, lower the deck, and give his boats a fuller shape below. His model had won fairly, it said, and if he would build by it he need fear no weather.[[cause]]",
     "Gofynnodd y cylchgrawn i Beeching gael gwared ar y dŵr, gostwng y dec, a rhoi siâp llawnach i’w fadau oddi tanodd. Roedd ei fodel wedi ennill yn deg, meddai, a phe bai’n dilyn hwnnw ni byddai raid iddo ofni unrhyw dywydd.[[cause]]"),

    ("## The Same Boat Again", "## Yr Un Bad Eto"),
    ("The boat was put right in some ways and stayed at Rhyl.[[tubular]] In many places, once a lifeboat had gone over, the seamen would not set foot in her again.[[serve]] At Rhyl she had drowned six men a few hundred yards from the beach.",
     "Gwellwyd rhai pethau ar y bad, ac arhosodd yn y Rhyl.[[tubular]] Mewn llawer lle, unwaith y byddai bad achub wedi troi drosodd, ni roddai’r morwyr droed ynddo eto.[[serve]] Yn y Rhyl roedd wedi boddi chwe dyn ychydig gannoedd o lathenni o’r traeth."),
    ("On 3 October 1854 a gale came in from the north. The sloop Endeavour of Holyhead was driven ashore under Abergele with a load of pig iron, and sank, and three people were seen holding on to her mast. The Rhyl men put the boat on her carriage and took her along the shore. They had trouble getting her through the surf. When they came to the wreck they found two men and a boy, tied to the rigging, and they brought all three to land.[[serve,endeavour]]",
     "Ar 3 Hydref 1854 daeth tymestl i mewn o’r gogledd. Gyrrwyd y slŵp Endeavour o Gaergybi i’r lan islaw Abergele, a llwyth o haearn crai ynddi, a suddodd, a gwelwyd tri yn dal eu gafael yn ei mast. Rhoddodd dynion y Rhyl y bad ar ei gerbyd a mynd ag ef ar hyd y lan. Cawsant drafferth i’w gael drwy’r tonnau. Pan ddaethant at y llong cawsant ddau ddyn a bachgen, wedi eu clymu wrth y rigin, a daethant â’r tri i dir.[[serve,endeavour]]"),
    ("There were nine in the boat again. Robert Williams, a pilot of Rhyl, had charge of her, and John Foulks and his son John were in the crew. They said that they would go out in her in any weather.[[endeavour]] The journal knew what boat it was, and it asked its readers to remember that when they thought of the men who had gone.[[serve]]",
     "Naw oedd yn y bad eto. Robert Williams, peilot o’r Rhyl, oedd yn gofalu amdano, ac roedd John Foulks a’i fab John yn y criw. Dywedasant yr aent allan ynddo ym mhob tywydd.[[endeavour]] Gwyddai’r cylchgrawn pa fad oedd hwn, a gofynnodd i’w ddarllenwyr gofio hynny wrth feddwl am y dynion a aeth.[[serve]]"),

    ("## The Boat from Bala", "## Y Bad o’r Bala"),
    ("All the same, the people of Rhyl could not be reconciled to her. The local committee would not take it on themselves to send men out in her again. That year the station passed to the National Life-boat Institution, and the first thing that Rhyl asked for was another kind of boat altogether.[[tubular]]",
     "Er hynny ni allai pobl y Rhyl gymodi ag ef. Ni fynnai’r pwyllgor lleol fod yn gyfrifol am anfon dynion allan ynddo eto. Y flwyddyn honno aeth yr orsaf i ofal y National Life-boat Institution, a’r peth cyntaf y gofynnodd y Rhyl amdano oedd bad o fath hollol wahanol.[[tubular]]"),
    ("It was a Welsh invention. Henry Richardson of Aberhirnant, near Bala, and his son Henry Thomas Richardson had both been soldiers. They thought that a boat ought not to turn over in the first place. Theirs had no hull. She was made of two long iron tubes, side by side and shut up tight, with an open grating laid across them for the crew to sit on. Whatever sea came aboard went straight through and out again.[[sketch,tubular]]",
     "Dyfais o Gymru oedd hwnnw. Bu Henry Richardson o Aberhirnant, ger y Bala, a’i fab Henry Thomas Richardson ill dau yn filwyr. Eu barn hwy oedd na ddylai bad droi drosodd yn y lle cyntaf. Nid oedd corff i’w bad hwy. Dau diwb hir o haearn ydoedd, ochr yn ochr ac wedi eu cau’n dynn, a gratin agored ar eu traws i’r criw eistedd arno. Pa fôr bynnag a ddeuai arno, âi’n syth drwodd ac allan drachefn.[[sketch,tubular]]"),
    ("To show that she was safe they had one built in Manchester, called her the Challenger, and sailed her round the coast from Liverpool to London. They wrote a book about it, and fifty years later The Life-boat still called it worth reading for its humour. After the news from Lytham and Rhyl they challenged every lifeboat in the kingdom to a trial against her.[[sketch]]",
     "I ddangos ei fod yn ddiogel cawsant un wedi ei wneud ym Manceinion, ei alw’n Challenger, a’i hwylio o amgylch yr arfordir o Lerpwl i Lundain. Ysgrifenasant lyfr am y daith, a barnai’r Life-boat hanner canrif wedyn ei fod yn werth ei ddarllen am ei hiwmor. Wedi’r newydd o Lytham a’r Rhyl rhoesant her i bob bad achub yn y deyrnas gystadlu ag ef.[[sketch]]"),
    ("Rhyl got its tubular boat in February 1856. She cost £200, and a new boathouse cost £95. The secretary at Rhyl, the Reverend Hugh Morgan, wrote to give the thanks of the town.[[minutes,pcw]] She weighed only 31 hundredweight,[[tubular]] and boats like her could float in sixteen inches of water. Her crews were not comfortable, but she could not be swamped, and she was ideal for a shore full of sandbanks.[[model]]",
     "Cafodd y Rhyl ei fad tiwbaidd ym mis Chwefror 1856. £200 oedd ei gost, a £95 oedd cost y cwt newydd. Ysgrifennodd yr ysgrifennydd yn y Rhyl, y Parchedig Hugh Morgan, i gyfleu diolch y dref.[[minutes,pcw]] Dim ond 31 canpwys oedd ei bwysau,[[tubular]] a gallai badau tebyg iddo arnofio mewn un fodfedd ar bymtheg o ddŵr. Nid oedd yn gysurus i’r criw, ond ni ellid ei lenwi â dŵr, ac roedd yn ddelfrydol ar gyfer glan yn llawn banciau tywod.[[model]]"),

    ("## The Men Who Came After", "## Y Dynion a Ddaeth Wedyn"),
    ("In January 1857 she took four men off the schooner Temperance at Abergele. That June the station had a new coxswain, Robert Bethell, a fisherman from Hoylake who knew the mouth of the Dee.[[pcw]] In March 1858 some fishermen climbed aboard a stranded sloop to see what could be saved, and the tubular boat got them out of her just before she went to pieces.[[sloop]]",
     "Ym mis Ionawr 1857 achubodd bedwar dyn oddi ar y sgwner Temperance yn Abergele. Y mis Mehefin hwnnw cafodd yr orsaf lywiwr newydd, Robert Bethell, pysgotwr o Hoylake a adwaenai aber afon Dyfrdwy.[[pcw]] Ym mis Mawrth 1858 dringodd rhai pysgotwyr ar slŵp a aethai i’r lan i weld beth y gellid ei achub, a chafodd y bad tiwbaidd hwy oddi arni ychydig cyn iddi chwalu’n ddarnau.[[sloop]]"),
    ("Then came the great storm of October 1859, when the Royal Charter was lost on the rocks of Anglesey. The schooner Oriental of Lancaster was driven ashore near Rhyl on the same day, the 26th, with the sea sweeping her decks. The lifeboat went alongside and took off all six of her crew.[[oriental,pcw]] Her master, Robert Cuming, and the mate, John Currie, wrote a letter to the newspaper. They had never in their experience seen a better boat for saving life, they said, and “no lifeboat can equal her”.[[pcw]]",
     "Yna daeth storm fawr Hydref 1859, pan gollwyd y Royal Charter ar greigiau Môn. Gyrrwyd y sgwner Oriental o Gaerhirfryn i’r lan ger y Rhyl yr un diwrnod, y 26ain, a’r môr yn ysgubo ei deciau. Aeth y bad achub at ei hochr a chymryd pob un o’r chwe dyn oddi arni.[[oriental,pcw]] Ysgrifennodd ei chapten, Robert Cuming, a’r mêt, John Currie, lythyr i’r papur newydd. Ni welsant erioed well bad at achub bywyd, meddent, a “no lifeboat can equal her”: nid oedd bad achub i’w gymharu ag ef.[[pcw]]"),
    ("!! rlb-moelfre", "!! rlb-moelfre"),
    ("-> event-the-royal-charter-storm.html | The Royal Charter Storm of 1859", "-> event-the-royal-charter-storm.html | Storm y Royal Charter, 1859"),
    ("Later she was named the Morgan, after the secretary. She stayed until 1893, went out on service 26 times, and saved 32 lives.[[pcw]] There was a second boat at Rhyl by then, and in December 1883 she had strange work to do. The schooner Lady Stuart of Chester was thrown by a gale against the promenade pier. Three of the crew jumped on to it. The captain and his son stayed aboard, and she went right through the pier and sank on the other side, where the lifeboat Jane Dalton picked them up.[[lady,station]]",
     "Yn ddiweddarach cafodd yr enw Morgan, ar ôl yr ysgrifennydd. Arhosodd hyd 1893, aeth allan ar wasanaeth 26 o weithiau, ac achubodd 32 o fywydau.[[pcw]] Roedd ail fad yn y Rhyl erbyn hynny, ac ym mis Rhagfyr 1883 cafodd waith rhyfedd i’w wneud. Taflwyd y sgwner Lady Stuart o Gaer gan dymestl yn erbyn pier y promenâd. Neidiodd tri o’r criw arno. Arhosodd y capten a’i fab ar y llong, ac aeth hithau’n syth drwy’r pier a suddo yr ochr draw, lle cododd y bad achub Jane Dalton hwy.[[lady,station]]"),
    ("In later years crews were allowed to look at every kind of lifeboat before choosing a new one. All but Rhyl chose something else. Rhyl asked for the tubes again.[[sketch]] In 1896 it was given a third boat of the kind, made of mahogany this time and named the Caroline Richardson, for the inventor’s wife.[[sketch,legacy]] In one of her rescues she went out five miles after a bathing-van attendant who had been carried to sea in a boat without oars. A few minutes after they had pulled him in, his boat sank.[[van]] She was the last tubular lifeboat of all, and she served until 1939.[[caroline]]",
     "Yn ddiweddarach câi criwiau weld pob math o fad achub cyn dewis un newydd. Dewisodd pawb ond y Rhyl rywbeth arall. Y tiwbiau a fynnai’r Rhyl eto.[[sketch]] Yn 1896 cafodd drydydd bad o’r math, o bren mahogani y tro hwn, a’i enwi’n Caroline Richardson, ar ôl gwraig y dyfeisiwr.[[sketch,legacy]] Yn un o’i achubiadau aeth bum milltir allan ar ôl gofalwr cerbydau ymdrochi a gludwyd i’r môr mewn bad heb rwyfau. Ychydig funudau wedi iddynt ei dynnu i mewn, suddodd ei fad.[[van]] Hwn oedd y bad achub tiwbaidd olaf un, a bu’n gwasanaethu hyd 1939.[[caroline]]"),

    ("## The Hovercraft", "## Yr Hofrenfad"),
    ("In the summer of 1962 there was a new thing on the sands at Rhyl. The first hovercraft in Britain to carry the public ran from there across to the Wirral. In September, with the season over, she lay at her moorings, waiting for a tug.[[hover]]",
     "Yn haf 1962 roedd peth newydd ar draeth y Rhyl. Oddi yno, drosodd i Gilgwri, y rhedai’r hofrenfad cyntaf ym Mhrydain i gludo’r cyhoedd. Ym mis Medi, a’r tymor ar ben, gorweddai wrth ei hangorfa yn disgwyl am dynfad.[[hover]]"),
    ("At one in the morning on the 17th she broke loose in a gale with three men in her. The sea was coming over the promenade and into the boathouse. Coxswain Harold Campini looked at it and agreed to go. Three minutes after the signal was fired the lifeboat was in the water, and she stood up almost on end as she met the first sea. There was nothing on the hovercraft to tie a rope to. He took his boat along the weather side of her, and the three men jumped. Seven minutes later the hovercraft hit the promenade.[[hover]]",
     "Am un o’r gloch y bore ar yr 17eg torrodd yn rhydd mewn tymestl a thri dyn ynddi. Roedd y môr yn dod dros y promenâd ac i mewn i gwt y bad achub. Edrychodd y llywiwr Harold Campini arno a chytuno i fynd. Dri munud wedi tanio’r arwydd roedd y bad achub yn y dŵr, a safodd bron ar ei ben wrth gwrdd â’r don gyntaf. Nid oedd dim ar yr hofrenfad i glymu rhaff wrtho. Aeth â’i fad ar hyd ei hochr at y gwynt, a neidiodd y tri dyn. Saith munud yn ddiweddarach trawodd yr hofrenfad y promenâd.[[hover]]"),
    ("No lifeboat had ever before taken men off a hovercraft. Harold Campini was given the silver medal, and each of his six men and the head launcher had the thanks of the Institution on vellum.[[hover]] In the great floods at Towyn in 1990 the Rhyl crew helped more than two hundred people to safety, and since 2019 the town has had one of the newest lifeboats there are.[[station]]",
     "Nid oedd yr un bad achub erioed wedi cymryd dynion oddi ar hofrenfad o’r blaen. Cafodd Harold Campini y fedal arian, a chafodd pob un o’i chwe dyn a’r prif lansiwr ddiolch y Sefydliad ar femrwn.[[hover]] Yn y llifogydd mawr yn Nhywyn yn 1990 helpodd criw’r Rhyl fwy na dau gant o bobl i ddiogelwch, ac er 2019 mae gan y dref un o’r badau achub mwyaf newydd sydd.[[station]]"),
    ("-> story-lifeboat-rescues.html | The lifeboat crews of Wales", "-> story-lifeboat-rescues.html | Criwiau badau achub Cymru"),

    ("## The Stone on the Promenade", "## Y Garreg ar y Promenâd"),
    ("In 2013 a memorial was put up on the promenade, a hundred and sixty years after the disaster. Mike Owens made it, and students at Rhyl College helped him with ideas.[[memorial]] The six names are also on the memorial at the RNLI’s college in Dorset.[[memorial]] In January 2023 five of the Rhyl crew stood at the stone together to remember them.[[journal]]",
     "Yn 2013 codwyd cofeb ar y promenâd, gant chwe deg o flynyddoedd wedi’r trychineb. Mike Owens a’i gwnaeth, a chafodd syniadau gan fyfyrwyr Coleg y Rhyl.[[memorial]] Mae’r chwe enw hefyd ar y gofeb yng ngholeg yr RNLI yn Dorset.[[memorial]] Ym mis Ionawr 2023 safodd pump o griw’r Rhyl gyda’i gilydd wrth y garreg i’w cofio.[[journal]]"),
    ("The Gwylan-y-Môr saved nobody on 22 January 1853. The ship was under water before she came. But the men had been told that a ship was in distress, and when Owen Jones asked them, not one of the eight stayed behind.[[chron]] There has been a lifeboat at Rhyl ever since, and somebody from the town to go in her.",
     "Ni achubodd y Gwylan-y-Môr neb ar 22 Ionawr 1853. Roedd y llong dan y dŵr cyn iddo ddod. Ond roedd y dynion wedi clywed bod llong mewn trybini, a phan ofynnodd Owen Jones iddynt, nid arhosodd yr un o’r wyth ar ôl.[[chron]] Mae bad achub wedi bod yn y Rhyl byth er hynny, a rhywun o’r dref i fynd ynddo."),
]
P_EN = _own([a for a, b in _T])
P_CY = _own([b for a, b in _T])

STORY = dict(id="rhyl-lifeboat-disaster-1853", era="industrial", art="ship", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-resurgam-submarine-rhyl.html", "The submarine Resurgam, lost off Rhyl in 1880", "Llong danfor y Resurgam, a gollwyd ger y Rhyl yn 1880"),
         ("town-rhyl.html", "Rhyl", "Y Rhyl"), ("story-lifeboat-rescues.html", "The Lifeboat Crews of Wales", "Criwiau Badau Achub Cymru"),
         ("event-the-royal-charter-storm.html", "The Royal Charter Storm", "Storm y Royal Charter")],
  en=TITLE, cy=TITLE_CY,
  sumEn="On 22 January 1853 nine men of Rhyl went out in the lifeboat Gwylan-y-Môr to a wreck on the sandbanks of the Dee. Six were drowned a quarter of a mile from the shore. The story of the crew, the boat that failed them, and the lifeboats that Rhyl has sent out since.",
  sumCy="Ar 22 Ionawr 1853 aeth naw o ddynion y Rhyl allan yn y bad achub Gwylan-y-Môr at long ar fanciau tywod afon Dyfrdwy. Boddwyd chwech chwarter milltir o’r lan. Hanes y criw, y bad a’u siomodd, a’r badau achub a anfonodd y Rhyl allan er hynny.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"rhyl-lifeboat-disaster-1853": dict(cy_slug="trychineb-bad-achub-y-rhyl-1853", picture="c:Rhyl Lifeboat Memorial - geograph.org.uk - 4890523.jpg",
    related=[], subjects=["industry"], dwb=[],
    refs=[
      (_O, "North Wales Chronicle", "Melancholy Catastrophe", "28 January 1853, printed by the University of Liverpool", "The evidence of Owen Jones, and the names of the six.", "Tystiolaeth Owen Jones, ac enwau’r chwech.", _LIV),
      (_O, "The Life-boat", "Lytham and Rhyl Life-boats", "No. 7", "Why both boats went over.", "Pam y trodd y ddau fad drosodd.", _CAU),
      (_O, "The Life-boat", "Services of Life-boats", "No. 15", "The rescue of October 1854.", "Achubiaeth Hydref 1854.", _S54),
      (_O, "The Life-boat", "Additional Stations and New Life-boats", "No. 21", "The tubular boat.", "Y bad tiwbaidd.", _NEW),
      (_O, "The Life-boat", "First Rescue Ever from a Hovercraft", "No. 402", "Harold Campini and his crew, 1962.", "Harold Campini a’i griw, 1962.", _HOV),
      (_O, "University of Liverpool", "Endeavour 1854", "With the North Wales Chronicle, 7 October 1854", "The three saved off Abergele.", "Y tri a achubwyd ger Abergele.", _END),
      (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "Rhyl lifeboat rescues Oriental’s crew, 26 Oct 1859", "People’s Collection Wales", "The station and its tubular boat.", "Yr orsaf a’i bad tiwbaidd.", _PCW),
      (_W, "HistoryPoints.org", "1853 lifeboat tragedy memorial, Rhyl", "HistoryPoints.org", "The memorial on the promenade.", "Y gofeb ar y promenâd.", _HPM),
      (_W, "HistoryPoints.org", "Rhyl lifeboat station", "HistoryPoints.org", "The station from 1852 to today.", "Yr orsaf o 1852 hyd heddiw.", _HPS),
      (_W, "Rhyl Journal", "The 170th anniversary of the Rhyl Lifeboat Disaster", "January 2023", "The families of the six.", "Teuluoedd y chwech.", _RJ),
    ])}
