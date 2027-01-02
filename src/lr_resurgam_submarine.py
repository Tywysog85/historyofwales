"""The submarine Resurgam, lost off Rhyl on 25 February 1880: a long read (story-resurgam-submarine-rhyl.html,
/en/long-reads/resurgam-submarine-rhyl, /cy/erthyglau/llong-danfor-resurgam-y-rhyl). For 25 February.

Read for this page (no Wikipedia): the front matter, timeline and list of figures of Peter Holt, The Resurgam Submarine (Archaeopress, 2017,
publisher's sample); 3H Consulting's site page; Chris Michael, Wrecks of Liverpool Bay (University of Liverpool); the Protection of Wrecks
(Designation No. 1) Order 1996; the Journal of Naval Engineering, June 1984; Fyfe, Submarine Warfare (1902); Grace's Guide; Welsh News Extra 2017;
the Daily Post 2005 and 2013; Heswall Nub News 2022; North East Wales; People's Collection Wales; and the site's own cited pages on Rhyl.
Refused, so left alone: Coflein (with the Wessex Archaeology report of 2007), RCAHMW, Wessex Archaeology, Welsh Newspapers, Papers Past, inkl.
What only those give (the Rhuddlan foundry propeller, Captain Jackson's initials, the new coat for the replica) is left off the page.
Left off as slips: sixteen weeks at Rhyl (12 December to 24 February is ten and a half); a launch on 10 December (26 November, Holt);
thirty-six hours under tow (the tow parted at 10 am on the 25th, Michael); "the world's first powered submarine" (Holt has Ictineo II, 1864).
"""
from lrkit import PD, SA2, fig, sources

_O, _B = "p", "b"
_src, _own = sources("rsg-")
_HO = "https://www.archaeopress.com/Archaeopress/Products/9781784915827"
_3H = "https://3hconsulting.com/sites/SitesResurgam.html"
_CM = "https://www.liverpool.ac.uk/~cmi/books/miscWr/lwsub.html"
_SI = "https://www.legislation.gov.uk/uksi/1996/1741/data.html"
_JN = "https://library.imarest.org/record/8945/files/v28b2p20a.pdf"
_FY = "https://www.gutenberg.org/ebooks/62908"
_GG = "https://www.gracesguide.co.uk/George_William_Littler_Garrett"
_WN = "https://www.welshnewsextra.com/?p=6015"

FIGS = {
    "resurgam-sketch": fig("Resurgam II sketch.jpg", "George Garrett", PD,
        "An early pencil sketch for the Resurgam, thirty feet long and six feet deep. The boat that was built was half as long again",
        "Braslun pensil cynnar ar gyfer y Resurgam, deg troedfedd ar hugain o hyd a chwe throedfedd o ddyfnder. Roedd y cwch a adeiladwyd hanner cymaint eto yn hwy", 1280, 694),
    "resurgam-orme": fig("GreatOrmePanorama.jpg", "Velela", PD,
        "The Great Orme above Llandudno. The Elphin got into trouble off this headland on the night of 24 February 1880",
        "Y Gogarth uwchben Llandudno. Aeth yr Elphin i drafferth gyferbyn â’r penrhyn hwn ar noson 24 Chwefror 1880", 1280, 413),
    "resurgam-dee": fig("Disused lighthouse at Talacre - geograph.org.uk - 4308580.jpg", "Gary Rogers", SA2,
        "The old lighthouse on the sands at Talacre, at the mouth of the Dee, the river where the Elphin ran for shelter",
        "Yr hen oleudy ar y tywod yn Nhalacre, wrth aber afon Dyfrdwy, yr afon lle ceisiodd yr Elphin gysgod", 960, 721),
}

CITES = dict([
    _src("holt", "Peter Holt, 2017", "Peter Holt, 2017", "The Resurgam Submarine: ‘A Project for Annoying the Enemy’", "Peter Holt, Archaeopress, 2017", "Peter Holt, Archaeopress, 2017",
         "The introduction, the timeline and the list of figures: the dates of the voyage, the crew, the searches and the finds.", "Y rhagymadrodd, y llinell amser a’r rhestr ffigurau: dyddiadau’r fordaith, y criw, y chwilio a’r darganfyddiadau.", _HO),
    _src("site", "3H Consulting", "3H Consulting", "Site: Resurgam Submarine", "3H Consulting", "3H Consulting",
         "How she was built, how she was lost and found, and the SubMap project of 1997 from Rhyl.", "Sut yr adeiladwyd hi, sut y’i collwyd ac y’i cafwyd, a phrosiect SubMap 1997 o’r Rhyl.", _3H),
    _src("mich", "Chris Michael, Wrecks of Liverpool Bay", "Chris Michael, Wrecks of Liverpool Bay", "Submarines: Resurgam 1880 and Thetis 1939", "C. Michael, Wrecks of Liverpool Bay, University of Liverpool", "C. Michael, Wrecks of Liverpool Bay, Prifysgol Lerpwl",
         "The night of the tow hour by hour, the loss of the yacht, and the Thetis.", "Noson y tynnu fesul awr, colli’r iot, a’r Thetis.", _CM),
    _src("order", "The 1996 Order", "Gorchymyn 1996", "The Protection of Wrecks (Designation No. 1) Order 1996", "Statutory Instrument 1996 no. 1741", "Offeryn Statudol 1996 rhif 1741",
         "The place of the wreck, five miles off Rhyl, and the circle of 300 metres round it.", "Safle’r llongddrylliad, bum milltir o’r Rhyl, a’r cylch o 300 metr o’i amgylch.", _SI),
    _src("jne", "Journal of Naval Engineering, 1984", "Journal of Naval Engineering, 1984", "Thorsten Nordenfelt’s Submarines", "Journal of Naval Engineering, vol. 28, no. 2, June 1984", "Journal of Naval Engineering, cyf. 28, rhif 2, Mehefin 1984",
         "The engine and the diving planes, the Scientific American of 1880, and the boats that came after.", "Y peiriant a’r esgyll plymio, y Scientific American yn 1880, a’r cychod a ddaeth wedyn.", _JN),
    _src("fyfe", "Herbert C. Fyfe, 1902", "Herbert C. Fyfe, 1902", "Submarine Warfare, Past, Present, and Future", "Herbert C. Fyfe, London, 1902, chapter 15", "Herbert C. Fyfe, Llundain, 1902, pennod 15",
         "‘Finally lost off the Welsh coast’, and the trials of the Turkish boat.", "Ei cholli oddi ar arfordir Cymru, a threialon y cwch Twrcaidd.", _FY),
    _src("grace", "Grace’s Guide, George Garrett", "Grace’s Guide, George Garrett", "George William Littler Garrett", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "The life of the inventor, from Moss Side to New York.", "Bywyd y dyfeisiwr, o Moss Side i Efrog Newydd.", _GG),
    _src("nord", "Grace’s Guide, Nordenfelt", "Grace’s Guide, Nordenfelt", "Nordenfelt Submarine Boat Co", "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "The four Nordenfelt boats, and the first torpedo fired under water.", "Pedwar cwch Nordenfelt, a’r torpedo cyntaf i’w danio dan y dŵr.", "https://www.gracesguide.co.uk/Nordenfelt_Submarine_Boat_Co"),
    _src("wne", "Welsh News Extra, 2017", "Welsh News Extra, 2017", "World’s first steam powered submarine to feature in TV documentary", "Welsh News Extra, 1 February 2017", "Welsh News Extra, 1 Chwefror 2017",
         "The divers who look after the wreck, the zinc blocks, and the sea life.", "Y deifwyr sy’n gofalu am y llongddrylliad, y blociau sinc, a bywyd y môr.", _WN),
    _src("nub", "Heswall Nub News, 2022", "Heswall Nub News, 2022", "New exhibit at the Williamson gallery prompts the story of how Wirral launched the world’s first powered submarine", "Mark Gorton, Heswall Nub News, 6 September 2022", "Mark Gorton, Heswall Nub News, 6 Medi 2022",
         "The first boat and its gloves, the candles, the lost propeller blade, and the model at the Williamson.", "Y cwch cyntaf a’i fenig, y canhwyllau, llafn coll y sgriw, a’r model yn y Williamson.", "https://heswall.nub.news/news/local-features/resurgam-how-wirral-launched-the-worlds-first-powered-submarine-1617272449"),
    _src("dpa", "Daily Post, 2005", "Daily Post, 2005", "Windfarm bid to save wreck", "Daily Post, 4 July 2005", "Daily Post, 4 Gorffennaf 2005",
         "Parts stolen from the wreck, and a wind farm laid out to keep clear of it.", "Dwyn darnau o’r llongddrylliad, a fferm wynt wedi’i chynllunio i gadw’n glir ohono.", "https://www.dailypost.co.uk/news/local-news/windfarm-bid-to-save-wreck-2908214"),
    _src("dpb", "Daily Post, 2013", "Daily Post, 2013", "Sunk sub replica may come home", "Daily Post, 19 April 2013", "Daily Post, 19 Ebrill 2013",
         "The propeller mended at Rhyl, and the plan to bring the replica to the town.", "Trwsio’r sgriw yn y Rhyl, a’r cynllun i ddod â’r copi i’r dref.", "https://www.dailypost.co.uk/news/north-wales-news/sunk-sub-replica-come-home-2859555"),
    _src("new", "North East Wales", "Gogledd Ddwyrain Cymru", "A trip to the coast with a difference", "North East Wales, 8 March 2023", "Gogledd Ddwyrain Cymru, 8 Mawrth 2023",
         "The Foryd harbour, the timbers of the City of Ottawa, and Pont y Ddraig.", "Harbwr y Foryd, coed y City of Ottawa, a Phont y Ddraig.", "https://www.northeastwales.wales/?p=3579"),
    _src("pcw", "People’s Collection Wales, Rhyl", "Casgliad y Werin Cymru, y Rhyl", "Rhyl", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "The seaside resort, its pier, and the steamers from Liverpool.", "Y dref wyliau, ei phier, a’r agerlongau o Lerpwl.", "https://www.peoplescollection.wales/collections/606486"),
])

TITLE = "Resurgam: The 1880 Submarine on the Seabed off Rhyl"
TITLE_CY = "Resurgam: Llong Danfor 1880 ar Wely’r Môr ger y Rhyl"

_T = [
    ("At ten o’clock on the night of Tuesday 24 February 1880, a small steam yacht went out from Rhyl into a high wind. Behind her came an iron boat, forty-five feet long and pointed at both ends. It was built to travel under the sea.[[mich,site,wne]]",
     "Am ddeg o’r gloch nos Fawrth 24 Chwefror 1880, aeth iot ager fach allan o’r Rhyl i wynt uchel. Y tu ôl iddi daeth cwch haearn, pum troedfedd a deugain o hyd ac yn bigfain yn y ddau ben. Fe’i hadeiladwyd i deithio dan y môr.[[mich,site,wne]]"),
    ("Her name was Resurgam, which is Latin for ‘I shall rise again’.[[nub]] A curate had designed her. By ten the next morning she had broken loose, and she sank with nobody in her.[[mich]] She lay lost for 115 years. She lies today on the bed of the sea five miles from Rhyl, in Welsh waters, and she is protected by law.[[wne,order]]",
     "Resurgam oedd ei henw, sef Lladin am ‘codaf drachefn’.[[nub]] Curad a’i cynlluniodd. Erbyn deg o’r gloch fore trannoeth roedd wedi torri’n rhydd, a suddodd heb neb ynddi.[[mich]] Bu ar goll am 115 mlynedd. Heddiw mae’n gorwedd ar wely’r môr bum milltir o’r Rhyl, yn nyfroedd Cymru, ac mae’r gyfraith yn ei gwarchod.[[wne,order]]"),
    ("|| Designed by | The Rev. George William Garrett, 1852–1902", "|| Cynlluniwyd gan | Y Parch. George William Garrett, 1852–1902"),
    ("|| Built by | Cochran and Co., Birkenhead, 1879", "|| Adeiladwyd gan | Cochran a’i Gwmni, Penbedw, 1879"),
    ("|| Size | 45 feet long, about 30 tons, a crew of three", "|| Maint | 45 troedfedd o hyd, tua 30 tunnell, criw o dri"),
    ("|| At Rhyl | 12 December 1879 to 24 February 1880", "|| Yn y Rhyl | 12 Rhagfyr 1879 hyd 24 Chwefror 1880"),
    ("|| Lost | 25 February 1880, under tow", "|| Collwyd | 25 Chwefror 1880, wrth gael ei thynnu"),
    ("|| Found | October 1995", "|| Cafwyd hyd iddi | Hydref 1995"),
    ("|| Protected | From 6 July 1996", "|| Gwarchodir | Er 6 Gorffennaf 1996"),

    ("## The Harbour at the Foryd", "## Yr Harbwr yn y Foryd"),
    ("Rhyl in 1880 was a holiday town that had grown up in one lifetime. Before 1826 there were only a few scattered houses on that shore.[[cite:t3a-lewis-rhyl]] Then came the sea bathing, and in 1848 the railway. By now there was a pier more than two thousand feet long, and steamers called from Liverpool.[[pcw]]",
     "Tref wyliau a dyfodd o fewn un oes oedd y Rhyl yn 1880. Cyn 1826 nid oedd ond ychydig o dai gwasgaredig ar y lan honno.[[cite:t3a-lewis-rhyl]] Yna daeth ymdrochi yn y môr, ac yn 1848 y rheilffordd. Erbyn hyn roedd yno bier dros ddwy fil o droedfeddi o hyd, a galwai agerlongau o Lerpwl.[[pcw]]"),
    ("The town had a working harbour as well. It is called the Foryd, and it lies where the river Clwyd runs into the sea. In the Middle Ages the ships had gone further up, to Rhuddlan, but the channel silted, and the Foryd took over.[[new]] For a boat in trouble between Liverpool and Anglesey, it was a place to run to.",
     "Roedd gan y dref harbwr gwaith hefyd. Y Foryd yw ei enw, a saif lle mae afon Clwyd yn rhedeg i’r môr. Yn yr Oesoedd Canol âi’r llongau ymhellach i fyny, i Ruddlan, ond llanwodd y sianel â llaid, a chymerodd y Foryd ei lle.[[new]] I gwch mewn trafferth rhwng Lerpwl ac Ynys Môn, roedd yn lle i droi iddo."),
    ("-> town-rhyl.html | Rhyl, the seaside town at the mouth of the Clwyd", "-> town-rhyl.html | Y Rhyl, y dref lan môr wrth aber afon Clwyd"),

    ("## The Curate from Moss Side", "## Y Curad o Moss Side"),
    ("George Garrett was born on 4 July 1852, the son of a clergyman of the Church of England who came from Ireland. He studied chemistry in Manchester and went on to Trinity College, Dublin. In 1873 he passed his examination in theology, and in 1877 he became curate to his own father, in Moss Side in Manchester.[[grace,holt]]",
     "Ganed George Garrett ar 4 Gorffennaf 1852, yn fab i glerigwr yn Eglwys Loegr a hanai o Iwerddon. Astudiodd gemeg ym Manceinion ac aeth ymlaen i Goleg y Drindod, Dulyn. Yn 1873 llwyddodd yn ei arholiad mewn diwinyddiaeth, ac yn 1877 daeth yn gurad i’w dad ei hun, ym Moss Side ym Manceinion.[[grace,holt]]"),
    ("What he cared to work at was breathing. How could a man be kept alive where there was no fresh air? He made a device that took the bad gas out of the air and called it the pneumatophore. He made a diving suit too, and showed it to the French in the river Seine.[[grace,holt]]",
     "Yr hyn y gweithiai arno oedd anadlu. Sut y gellid cadw dyn yn fyw lle nad oedd awyr iach? Gwnaeth ddyfais a dynnai’r nwy drwg o’r awyr a’i galw’n pneumatophore. Gwnaeth siwt blymio hefyd, a’i dangos i’r Ffrancwyr yn afon Seine.[[grace,holt]]"),
    ("If a man could breathe in a suit, he could breathe in a boat. Garrett thought that a boat under the water could guard the coast against the ironclad ships of Russia.[[nub]] On 8 May 1878 he applied for a patent for ‘Submarine Boats for Placing Torpedoes’.[[holt]] He formed a company, and raised ten thousand pounds from the business men of Manchester.[[grace]]",
     "Os gallai dyn anadlu mewn siwt, gallai anadlu mewn cwch. Credai Garrett y gallai cwch dan y dŵr warchod yr arfordir rhag llongau haearn Rwsia.[[nub]] Ar 8 Mai 1878 gwnaeth gais am batent ar gyfer ‘Submarine Boats for Placing Torpedoes’, sef cychod tanfor i osod torpidos.[[holt]] Ffurfiodd gwmni, a chododd ddeng mil o bunnoedd gan wŷr busnes Manceinion.[[grace]]"),
    ("His first boat was fourteen feet long and just big enough for one. The man inside turned the screw by hand. He was to creep up to an enemy ship, put his hands into a pair of leather gloves fixed through the side, and hang a mine on her. She was short and round, and from the shape of her she is often called the Curate’s Egg.[[grace,nub]]",
     "Pedair troedfedd ar ddeg o hyd oedd ei gwch cyntaf, a phrin digon o le i un oedd ynddo. Trôi’r dyn y tu mewn y sgriw â llaw. Roedd i fod i sleifio at long y gelyn, rhoi ei ddwylo mewn pâr o fenig lledr a oedd yn sownd drwy’r ochr, a chrogi ffrwydryn arni. Cwch byr a chrwn oedd ef, ac oherwydd ei siâp fe’i gelwir yn aml yn Curate’s Egg, wy’r curad.[[grace,nub]]"),

    ("## Iron, Timber and Steam", "## Haearn, Coed ac Ager"),
    ("The Egg was only for trying things out. In April 1879 the contract for a much bigger boat went to Cochran and Company, who made boilers at Birkenhead.[[holt,jne]] There is a page of pencil notes from the early days, with a hull drawn thirty feet long. She grew before she was built.[[holt]]",
     "Er mwyn rhoi cynnig ar bethau yn unig yr oedd yr Wy. Ym mis Ebrill 1879 aeth y contract am gwch llawer mwy i Cochran a’i Gwmni, gwneuthurwyr boeleri ym Mhenbedw.[[holt,jne]] Mae dalen o nodiadau pensil ar gael o’r dyddiau cynnar, a chorff cwch deg troedfedd ar hugain o hyd wedi ei dynnu arni. Tyfodd cyn cael ei hadeiladu.[[holt]]"),
    ("!! resurgam-sketch", "!! resurgam-sketch"),
    ("The Resurgam was forty-five feet long and ten feet through the middle. She was made of iron plates on iron frames, with thick timber strapped round the waist. She cost about fifteen hundred pounds.[[site]] The boiler took up most of the room in her. Three men had to find a place round it.[[jne]]",
     "Roedd y Resurgam yn bum troedfedd a deugain o hyd ac yn ddeg troedfedd drwy ei chanol. Fe’i gwnaed o blatiau haearn ar fframiau haearn, a choed trwchus wedi eu strapio am ei chanol. Costiodd tua phymtheg cant o bunnoedd.[[site]] Y boeler a gymerai’r rhan fwyaf o’r lle ynddi. Roedd yn rhaid i dri dyn gael lle o’i gwmpas.[[jne]]"),
    ("Steam is an awkward thing to use under water, for a fire eats air. Garrett took an answer from Eugene Lamm, an American who had made a tram that ran without smoke. On the surface the crew burned coal and raised a great pressure of steam. To dive, they sealed the furnace and shut off the chimney, and the heat stored in the boiler went on driving the engine.[[jne,mich]] It was reckoned to be good for up to four hours, and Garrett claimed twelve miles.[[site,mich]]",
     "Peth lletchwith yw ager dan y dŵr, gan fod tân yn bwyta awyr. Cafodd Garrett ateb gan Eugene Lamm, Americanwr a wnaethai dram a redai heb fwg. Ar yr wyneb llosgai’r criw lo a chodi pwysedd mawr o ager. Er mwyn plymio, seliai’r dynion y ffwrnais a chau’r simnai, a daliai’r gwres a oedd ynghadw yn y boeler i yrru’r peiriant.[[jne,mich]] Bernid y parhâi hyd at bedair awr, a hawliai Garrett ddeuddeng milltir.[[site,mich]]"),
    ("She did not fill herself with water and sink, as later submarines did. She always floated, just awash, and two flat fins at her sides pushed her under as she went along.[[jne,site]] There was no periscope.[[jne]] It was fiercely hot inside. The light came from candles, and when they burned low and went out, the men knew that it was time to go up and open the hatch.[[nub]]",
     "Nid oedd yn ei llenwi ei hun â dŵr a suddo, fel y gwnâi llongau tanfor diweddarach. Arnofiai bob amser, a’r dŵr bron drosti, a dwy asgell wastad wrth ei hochrau a’i gwthiai dan yr wyneb wrth iddi fynd.[[jne,site]] Nid oedd ganddi berisgop.[[jne]] Roedd yn chwilboeth y tu mewn. O ganhwyllau y deuai’r golau, a phan losgent yn isel a diffodd, gwyddai’r dynion ei bod yn bryd codi ac agor yr hatsh.[[nub]]"),
    ("A few inventors had been there before. A steam submarine called the Ictineo II had been launched in 1864, and hers may have been the first engine of the kind.[[holt]] But the Resurgam was among the very first in the world to go under water by the power of an engine.[[site]]",
     "Bu ambell ddyfeisiwr yno o’i flaen. Lansiwyd llong danfor ager o’r enw Ictineo II yn 1864, ac efallai mai ei pheiriant hi oedd y cyntaf o’i fath.[[holt]] Ond roedd y Resurgam ymhlith y rhai cyntaf un yn y byd i fynd dan y dŵr drwy nerth peiriant.[[site]]"),

    ("## Three Men in the Mersey", "## Tri Dyn yn Afon Merswy"),
    ("On 26 November 1879 a crane lowered her into the Great Float, the dock at Birkenhead.[[holt,jne]] A photograph was taken just before. Three men are standing on her: a man named Jackson forward, George Price the engineer aft, and Garrett with his two-year-old daughter Georgina in his arms.[[holt,mich]]",
     "Ar 26 Tachwedd 1879 gostyngodd craen hi i’r Great Float, y doc ym Mhenbedw.[[holt,jne]] Tynnwyd llun ychydig cyn hynny. Mae tri dyn yn sefyll arni: gŵr o’r enw Jackson yn y blaen, George Price y peiriannydd yn y cefn, a Garrett, a’i ferch ddwyflwydd oed Georgina yn ei freichiau.[[holt,mich]]"),
    ("The magazines heard about her. The Graphic printed a picture in January 1880.[[holt]] The Scientific American told its readers that she could stay under for ‘very many hours’ and slip into a blockaded port without being seen. The inventor said that she was ‘in every way a success’.[[jne]] The Admiralty kept a list of the inventions that people sent in, and there she was put down under ‘Projects for Annoying the Enemy’.[[holt]]",
     "Clywodd y cylchgronau amdani. Argraffodd y Graphic lun ohoni ym mis Ionawr 1880.[[holt]] Dywedodd y Scientific American wrth ei ddarllenwyr y gallai aros dan y dŵr am oriau lawer a llithro i borthladd dan warchae heb i neb ei gweld. Dywedai’r dyfeisiwr ei bod ‘in every way a success’, yn llwyddiant ym mhob ffordd.[[jne]] Cadwai’r Morlys restr o’r dyfeisiadau a anfonid ato, ac yno fe’i rhoddwyd dan y pennawd ‘Projects for Annoying the Enemy’, cynlluniau i boeni’r gelyn.[[holt]]"),
    ("It was the Navy that Garrett had to win, and the Navy was at Portsmouth. The builder begged him to send the boat there by rail. He would not hear of it. He meant to take her round by sea, under her own steam, past the whole coast of Wales.[[nub,jne]]",
     "Y Llynges yr oedd yn rhaid i Garrett ei hennill, ac yn Portsmouth yr oedd y Llynges. Erfyniodd yr adeiladydd arno i anfon y cwch yno ar y rheilffordd. Ni fynnai glywed am y peth. Bwriadai fynd â hi yno dros y môr, dan ei hager ei hun, heibio i holl arfordir Cymru.[[nub,jne]]"),

    ("## The First Voyage", "## Y Fordaith Gyntaf"),
    ("The three of them left on the evening of 10 December 1879.[[holt,jne]] They went down the Mersey and out into Liverpool Bay, trying the boat as they went. At one point they came up to find out where they were, close beside a sailing ship. They asked her captain the way, and they told him that they had been underneath him for some hours. ‘Well,’ he said, ‘you are the three biggest fools I have ever met.’[[mich]]",
     "Ymadawodd y tri gyda’r nos ar 10 Rhagfyr 1879.[[holt,jne]] Aethant i lawr afon Merswy ac allan i Fae Lerpwl, gan roi’r cwch ar brawf wrth fynd. Unwaith codasant i’r wyneb i weld ble’r oeddent, yn ymyl llong hwyliau. Holasant ei chapten am y ffordd, a dweud wrtho iddynt fod oddi tano ers oriau. ‘Wel,’ meddai, ‘chi yw’r tri ffŵl mwyaf a gyfarfûm erioed.’[[mich]]"),
    ("Then the propeller lost a blade.[[nub]] On 12 December 1879 the Resurgam came in to Rhyl.[[holt]]",
     "Yna collodd y sgriw un o’i llafnau.[[nub]] Ar 12 Rhagfyr 1879 daeth y Resurgam i mewn i’r Rhyl.[[holt]]"),
    ("It was a good piece of work all the same. She had come out of a dock on the Mersey and along the coast to a harbour in Wales, under her own power and partly under water.[[mich]]",
     "Roedd yn gamp dda er hynny. Daethai o ddoc ar afon Merswy ac ar hyd yr arfordir i harbwr yng Nghymru, dan ei nerth ei hun ac yn rhannol dan y dŵr.[[mich]]"),

    ("## Ten Weeks at Rhyl", "## Deng Wythnos yn y Rhyl"),
    ("She stayed for ten weeks. Rhyl became the base for the whole undertaking.[[holt,jne]] The propeller was put right, and other things in the boat were altered.[[dpb,jne]] Christmas came and went, and the New Year, and the submarine was still in the harbour.",
     "Arhosodd am ddeng wythnos. Daeth y Rhyl yn ganolfan i’r fenter gyfan.[[holt,jne]] Trwsiwyd y sgriw, a newidiwyd pethau eraill yn y cwch.[[dpb,jne]] Daeth y Nadolig ac aeth, a’r Calan, ac roedd y llong danfor yn yr harbwr o hyd."),
    ("Three men could not live for long in a space like that. Garrett took most of the money that he had left and bought a small steam yacht, the Elphin. The crew could sleep in her, and she could keep the submarine company on the long way south.[[jne,nub]]",
     "Ni allai tri dyn fyw’n hir mewn lle fel hwnnw. Cymerodd Garrett y rhan fwyaf o’r arian a oedd ganddo ar ôl a phrynu iot ager fach, yr Elphin. Gallai’r criw gysgu ynddi, a gallai gadw cwmni i’r llong danfor ar y ffordd hir tua’r de.[[jne,nub]]"),

    ("## The Night of 24 February", "## Noson 24 Chwefror"),
    ("They set off late, at ten at night, in a high wind, with the Elphin towing.[[mich,wne,jne]] They were heading west, and the weather got worse with every mile. The yacht was the first to give trouble. Off the Great Orme, the headland above Llandudno, her captain had to ask the men in the submarine to come over and help him.[[mich]]",
     "Cychwynasant yn hwyr, am ddeg y nos, mewn gwynt uchel, a’r Elphin yn tynnu.[[mich,wne,jne]] Tua’r gorllewin yr oeddent yn mynd, ac âi’r tywydd yn waeth gyda phob milltir. Yr iot a aeth i drafferth gyntaf. Gyferbyn â’r Gogarth, y penrhyn uwchben Llandudno, bu’n rhaid i’w chapten ofyn i’r dynion yn y llong danfor ddod drosodd i’w helpu.[[mich]]"),
    ("!! resurgam-orme", "!! resurgam-orme"),
    ("A small boat was sent across for them. Price went below in the Elphin to mend the pumps. By the time the work was done it was blowing a gale, and there was no getting back.[[mich]]",
     "Anfonwyd cwch bach drosodd i’w nôl. Aeth Price i lawr i grombil yr Elphin i drwsio’r pympiau. Erbyn i’r gwaith gael ei wneud roedd hi’n chwythu’n dymestl, ac nid oedd modd mynd yn ôl.[[mich]]"),
    ("So the Resurgam was left empty at the end of a rope. The hatch on top of her could not be shut from outside. The seas broke over her and ran down into her, and she grew heavier. All night the yacht held on. At ten o’clock in the morning, on Wednesday 25 February 1880, the rope parted.[[mich,site]]",
     "Felly gadawyd y Resurgam yn wag ar ben rhaff. Ni ellid cau’r hatsh ar ei phen o’r tu allan. Torrai’r môr drosti a rhedeg i lawr i mewn iddi, ac âi’n drymach. Daliodd yr iot ei gafael drwy’r nos. Am ddeg o’r gloch y bore, ddydd Mercher 25 Chwefror 1880, torrodd y rhaff.[[mich,site]]"),
    ("She drifted off, sinking, and was lost to sight.[[jne]] She was three months old.",
     "Ymaith â hi gyda’r llif, yn suddo, ac fe’i collwyd o’r golwg.[[jne]] Tri mis oed oedd hi."),
    ("The Elphin did not get home either. She ran for shelter into the Dee and anchored off Mostyn. The wind went round, her chains broke, and she was driven away. A vessel called the Iron King came to help and ran into her, and that was the end of the yacht. In all of this not one life was lost.[[mich]]",
     "Ni ddaeth yr Elphin adref chwaith. Rhedodd am gysgod i afon Dyfrdwy ac angori ger Mostyn. Trodd y gwynt, torrodd ei chadwyni, ac fe’i gyrrwyd ymaith. Daeth llong o’r enw Iron King i helpu a’i tharo, a dyna ddiwedd yr iot. Yn hyn i gyd ni chollwyd yr un bywyd.[[mich]]"),
    ("!! resurgam-dee", "!! resurgam-dee"),
    ("Garrett went to Liverpool to find a ship that would go out and look. It was still blowing, and nobody would go.[[mich]]",
     "Aeth Garrett i Lerpwl i chwilio am long a âi allan i edrych. Roedd hi’n dal i chwythu, ac nid âi neb.[[mich]]"),
    ("-> story-rhyl-lifeboat-disaster-1853.html | The six men of the Rhyl lifeboat, drowned near their own shore in 1853", "-> story-rhyl-lifeboat-disaster-1853.html | Chwe dyn bad achub y Rhyl, a foddodd ger eu glan eu hunain yn 1853"),

    ("## Commander Garrett", "## Y Comander Garrett"),
    ("He had lost his boat, his yacht and his money, and he did not give up. Thorsten Nordenfelt, a Swedish maker of guns, saw what could be done with a submarine, and in 1881 he took Garrett on.[[jne]] Fyfe’s history of submarines, printed in 1902, says that the boat ‘lost off the Welsh coast’ had taught Nordenfelt a good deal.[[fyfe]]",
     "Collasai ei gwch, ei iot a’i arian, ac ni roddodd y ffidil yn y to. Gwelodd Thorsten Nordenfelt, gwneuthurwr gynnau o Sweden, beth y gellid ei wneud â llong danfor, ac yn 1881 cyflogodd Garrett.[[jne]] Dywed hanes Fyfe am longau tanfor, a argraffwyd yn 1902, fod y cwch a gollwyd oddi ar arfordir Cymru wedi dysgu cryn dipyn i Nordenfelt.[[fyfe]]"),
    ("Their first submarine was tried in Sweden in September 1885, and Greece bought it. Two more went to Turkey.[[jne]] Garrett took one of them through her trials at Constantinople himself, and the Sultan’s navy made him a commander.[[jne,grace]] That boat was the first in history to fire a torpedo while she was under water.[[nord]] She was not easy to manage. When the torpedo left her, one account says, she ‘as nearly as possible stood up vertically on her tail’.[[fyfe]]",
     "Rhoddwyd eu llong danfor gyntaf ar brawf yn Sweden ym mis Medi 1885, a phrynodd Gwlad Groeg hi. Aeth dwy arall i Dwrci.[[jne]] Garrett ei hun a aeth ag un ohonynt drwy ei threialon yng Nghaergystennin, a gwnaeth llynges y Swltan ef yn gomander.[[jne,grace]] Y cwch hwnnw oedd y cyntaf mewn hanes i danio torpedo a hithau dan y dŵr.[[nord]] Nid un hawdd ei thrin oedd hi. Pan adawodd y torpedo, medd un adroddiad, bu bron iddi sefyll yn syth ar ei chynffon.[[fyfe]]"),
    ("One day in Turkey a passing boat sent a wave over her while the hatch was open, and she began to go down like a stone. Garrett was in the tower. He got the lid shut just in time.[[fyfe]]",
     "Un diwrnod yn Nhwrci gyrrodd cwch a âi heibio don drosti a’r hatsh ar agor, a dechreuodd fynd i lawr fel carreg. Yn y tŵr yr oedd Garrett. Cafodd y caead ynghau mewn pryd, o drwch blewyn.[[fyfe]]"),
    ("Later he went to America. He tried farming in Florida, joined the army, and fought in the Spanish-American War.[[grace,nub]] In December 1900 the Admiralty at last ordered submarines for the Royal Navy.[[holt]] Garrett was still alive. He died in New York on 26 February 1902, twenty-two years and a day after he lost the Resurgam.[[grace,holt]]",
     "Yn ddiweddarach aeth i America. Rhoddodd gynnig ar ffermio yn Florida, ymunodd â’r fyddin, ac ymladdodd yn y rhyfel rhwng Sbaen ac America.[[grace,nub]] Ym mis Rhagfyr 1900 archebodd y Morlys, o’r diwedd, longau tanfor i’r Llynges Frenhinol.[[holt]] Roedd Garrett yn fyw o hyd. Bu farw yn Efrog Newydd ar 26 Chwefror 1902, ddwy flynedd ar hugain a diwrnod wedi iddo golli’r Resurgam.[[grace,holt]]"),

    ("## The Search", "## Y Chwilio"),
    ("George Price told the story of that night in 1925, forty-five years on.[[holt]] After that it was fifty years before anybody went to look. A team from Oxford searched in 1975, and the Royal Navy in 1981. The Navy’s submarine museum tried in 1983. Later William Garrett, who bore the inventor’s name, spent his own time and money on it, season after season.[[holt]]",
     "Adroddodd George Price hanes y noson honno yn 1925, bum mlynedd a deugain yn ddiweddarach.[[holt]] Wedi hynny aeth hanner canrif heibio cyn i neb fynd i chwilio. Bu tîm o Rydychen yn chwilio yn 1975, a’r Llynges Frenhinol yn 1981. Rhoddodd amgueddfa llongau tanfor y Llynges gynnig arni yn 1983. Yn ddiweddarach treuliodd William Garrett, gŵr o’r un enw â’r dyfeisiwr, ei amser a’i arian ei hun ar y gwaith, dymor ar ôl tymor.[[holt]]"),
    ("One trouble was that nobody knew where to begin. She was a small thing in a wide sea. Garrett had reported her lost off the Great Orme. She was some twelve miles from there, off Rhyl.[[mich,holt]]",
     "Un anhawster oedd na wyddai neb ble i ddechrau. Peth bach oedd hi mewn môr llydan. Dywedasai Garrett iddi gael ei cholli gyferbyn â’r Gogarth. Roedd hi ryw ddeuddeng milltir oddi yno, ger y Rhyl.[[mich,holt]]"),
    ("In October 1995 a trawlerman from Colwyn Bay, Dennis Hunt, caught his nets on something on the seabed. Keith Hurley, a diver from Chester, went down to free them. There in front of him was an iron hull, pointed at both ends.[[site,holt,wne]]",
     "Ym mis Hydref 1995 aeth rhwydi Dennis Hunt, pysgotwr treillio o Fae Colwyn, yn sownd yn rhywbeth ar wely’r môr. Aeth Keith Hurley, deifiwr o Gaer, i lawr i’w rhyddhau. Yno o’i flaen roedd corff haearn, yn bigfain yn y ddau ben.[[site,holt,wne]]"),
    ("The Resurgam had been found off Rhyl. She may have been under the sand for most of the time. A gas pipe was laid along that part of the seabed in 1993, and a trawl or the digging may have brought her out.[[holt,wne]]",
     "Roedd y Resurgam wedi dod i’r golwg ger y Rhyl. Efallai iddi fod dan y tywod am y rhan fwyaf o’r amser. Gosodwyd pibell nwy ar hyd y rhan honno o wely’r môr yn 1993, ac efallai mai treillrwyd neu’r cloddio a’i cododd.[[holt,wne]]"),

    ("## The Divers of Rhyl", "## Deifwyr y Rhyl"),
    ("The law came to guard her the next summer. On 4 July 1996 a minister at the Welsh Office signed an order, ‘as a matter of immediate urgency’, and it came into force two days later.[[order]] The order was signed on what would have been George Garrett’s 144th birthday.[[grace]] Some sport divers took things from her that same year.[[holt]]",
     "Daeth y gyfraith i’w gwarchod yr haf wedyn. Ar 4 Gorffennaf 1996 llofnododd gweinidog yn y Swyddfa Gymreig orchymyn, gan ddweud bod y mater yn un brys, a daeth i rym ddeuddydd yn ddiweddarach.[[order]] Ar yr hyn a fyddai’n ben-blwydd George Garrett yn 144 oed y llofnodwyd y gorchymyn.[[grace]] Aeth rhai deifwyr hamdden â phethau oddi arni yr un flwyddyn.[[holt]]"),
    ("In June 1997 the divers came to Rhyl to do the thing properly. The project was called SubMap. It lasted for two weeks, and it was run ashore from Rhyl Yacht Club, with boats going out from the town every day. Professional archaeologists and amateurs worked side by side, many of them brought in by the Nautical Archaeology Society.[[site]]",
     "Ym mis Mehefin 1997 daeth y deifwyr i’r Rhyl i wneud y gwaith yn iawn. SubMap oedd enw’r prosiect. Parhaodd am bythefnos, ac fe’i rheolid ar y lan o Glwb Hwylio’r Rhyl, a chychod yn mynd allan o’r dref bob dydd. Gweithiai archaeolegwyr proffesiynol ac amaturiaid ochr yn ochr, a llawer ohonynt wedi eu denu gan y Nautical Archaeology Society, y gymdeithas archaeoleg fôr.[[site]]"),
    ("They found her lying hard over on her side.[[holt]] They measured the hull, dug a trench beside it, and drew what they saw. The things that they lifted were recorded and buried again.[[site,holt]] There was a dent in the conning tower, the little turret with the hatch.[[holt]]",
     "Cawsant hi’n gorwedd yn drwm ar ei hochr.[[holt]] Mesurasant y corff, cloddio ffos wrth ei ymyl, a thynnu llun o’r hyn a welsant. Cofnodwyd y pethau a godwyd, a’u claddu drachefn.[[site,holt]] Roedd tolc yn y tŵr llywio, y tŵr bach a’r hatsh arno.[[holt]]"),
    ("Peter Holt was one of the divers, and twenty years later he wrote the book on her. He says that the whole truth of that night in 1880 is not known, and that parts of the old account do not fit what the archaeologists found. Did the yacht strike her in the dark? Why did every man leave her, if the hatch could not be shut behind them? He asks the questions, and the sea has kept some of the answers.[[holt]]",
     "Roedd Peter Holt yn un o’r deifwyr, ac ugain mlynedd yn ddiweddarach ysgrifennodd y llyfr amdani. Dywed na wyddys yr holl wir am y noson honno yn 1880, ac nad yw rhannau o’r hen hanes yn cyd-fynd â’r hyn a gafodd yr archaeolegwyr. A drawodd yr iot hi yn y tywyllwch? Pam y gadawodd pob dyn hi, os na ellid cau’r hatsh ar eu hôl? Mae’n gofyn y cwestiynau, ac mae’r môr wedi cadw rhai o’r atebion.[[holt]]"),

    ("## Still There", "## Yno o Hyd"),
    ("There was talk of raising her. It has not been done. Iron that has been so long in salt water can fall to pieces in the air, and to save her would cost a fortune.[[nub]] So she is looked after where she is. The law draws a circle of 300 metres round her, and nobody may dive there without leave from Cadw.[[order,wne]] When a wind farm was planned for that sea, it was laid out to keep clear of her.[[dpa]]",
     "Bu sôn am ei chodi. Nis gwnaed. Gall haearn a fu gyhyd mewn dŵr hallt chwalu yn yr awyr, a byddai ei hachub yn costio ffortiwn.[[nub]] Felly gofelir amdani lle mae hi. Mae’r gyfraith yn tynnu cylch o 300 metr o’i hamgylch, ac ni chaiff neb blymio yno heb ganiatâd Cadw.[[order,wne]] Pan gynlluniwyd fferm wynt ar gyfer y môr hwnnw, fe’i trefnwyd i gadw’n glir ohoni.[[dpa]]"),
    ("Divers from the clubs of Chester, Rhyl, Wrexham and round about help to keep watch on her. In 2007 and 2012 they went down and fixed blocks of zinc to the hull, so that the rust would take the zinc and leave the iron. It is not an easy dive, with the tides and the murk. Crabs, lobsters and shoals of fish live round her now, and now and then a conger eel.[[wne]]",
     "Mae deifwyr o glybiau Caer, y Rhyl, Wrecsam a’r cylch yn helpu i gadw golwg arni. Yn 2007 a 2012 aeth deifwyr i lawr a gosod blociau o sinc ar y corff, er mwyn i’r rhwd gymryd y sinc a gadael yr haearn. Nid yw’n blymiad hawdd, rhwng y llanw a’r dŵr tywyll. Mae crancod, cimychiaid a heigiau o bysgod yn byw o’i chwmpas bellach, ac ambell fôr-lysywen.[[wne]]"),
    ("Ashore, there is a full-size copy beside the Mersey at Birkenhead, built by trainees in 1997, and a large model in the Williamson gallery.[[holt,nub]] In 2013 there was a plan to bring the copy to Rhyl.[[dpb]] The harbour that took her in is still at work. A bridge called Pont y Ddraig, the Dragon’s Bridge, opens there to let the tall boats through, and at low tide the timbers of an old sailing ship, the City of Ottawa, stand up out of the mud.[[new]]",
     "Ar y lan, mae copi maint llawn ger afon Merswy ym Mhenbedw, a wnaed gan hyfforddeion yn 1997, a model mawr yn oriel y Williamson.[[holt,nub]] Yn 2013 roedd cynllun i ddod â’r copi i’r Rhyl.[[dpb]] Mae’r harbwr a’i derbyniodd yn dal ar waith. Mae pont o’r enw Pont y Ddraig yn agor yno i adael y cychod tal drwodd, ac ar drai mae coed hen long hwyliau, y City of Ottawa, yn codi o’r llaid.[[new]]"),
    ("-> story-shipwrecks-wreckers-smugglers.html | Shipwrecks on the coast of Wales", "-> story-shipwrecks-wreckers-smugglers.html | Llongddrylliadau ar arfordir Cymru"),
    ("Garrett wanted the Navy to see his boat at Portsmouth, and it never did. Rhyl saw her. For ten weeks of a winter one of the first engine-driven submarines in the world lay in a harbour at the mouth of the Clwyd, and she has never gone far from it. She did not rise again, in spite of her name. She was found again, by a fisherman and a diver, and she lies five miles out from the promenade, where the law and the divers of that coast keep her safe.[[holt,site,order,wne]]",
     "Roedd Garrett am i’r Llynges weld ei gwch yn Portsmouth, ac ni welodd hi mohono erioed. Fe’i gwelodd y Rhyl. Am ddeng wythnos o aeaf bu un o’r llongau tanfor cyntaf yn y byd i’w gyrru gan beiriant yn gorwedd mewn harbwr wrth aber afon Clwyd, ac nid aeth erioed ymhell oddi yno. Ni chododd drachefn, er gwaethaf ei henw. Ond fe’i cafwyd drachefn, gan bysgotwr a deifiwr, ac mae’n gorwedd bum milltir allan o’r promenâd, lle mae’r gyfraith a deifwyr yr arfordir hwnnw yn ei chadw’n ddiogel.[[holt,site,order,wne]]"),
]

P_EN = _own([a for a, _ in _T])
P_CY = _own([b for _, b in _T])

STORY = dict(id="resurgam-submarine-rhyl", era="industrial", art="ship", mins=11, figs=FIGS, people=[], places=[],
  links=[("story-linton-vc-hms-turbulent.html", "Commander Linton VC and HMS Turbulent", "Y Comander Linton VC a HMS Turbulent"),
         ("town-rhyl.html", "Rhyl", "Y Rhyl"), ("story-rhyl-lifeboat-disaster-1853.html", "The Rhyl lifeboat disaster, 1853", "Trychineb bad achub y Rhyl, 1853"),
         ("story-point-of-ayr-talacre.html", "Point of Ayr and Talacre", "Y Parlwr Du a Thalacre")],
  en=TITLE, cy=TITLE_CY,
  sumEn="In December 1879 a steam submarine designed by a curate put in at Rhyl with a broken propeller. She stayed for ten weeks, went out into a gale on 24 February 1880, and was lost the next day. How the Resurgam was built, how a fisherman’s nets found her in 1995, and how she is guarded today, five miles off the coast.",
  sumCy="Ym mis Rhagfyr 1879 daeth llong danfor ager o waith curad i mewn i’r Rhyl a’i sgriw wedi torri. Arhosodd am ddeng wythnos, aeth allan i dymestl ar 24 Chwefror 1880, ac fe’i collwyd drannoeth. Sut yr adeiladwyd y Resurgam, sut y daliodd rhwydi pysgotwr hi yn 1995, a sut y gwarchodir hi heddiw, bum milltir o’r lan.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"resurgam-submarine-rhyl": dict(cy_slug="llong-danfor-resurgam-y-rhyl", picture="c:Resurgam II sketch.jpg",
    related=["rhyl-lifeboat-disaster-1853", "shipwrecks-wreckers-smugglers"], subjects=["industry"], dwb=[],
    refs=[
      (_B, "Peter Holt", "The Resurgam Submarine: ‘A Project for Annoying the Enemy’", "Archaeopress, 2017",
       "The full study of the boat, the loss and the wreck.", "Yr astudiaeth lawn o’r cwch, y golled a’r llongddrylliad.", _HO),
      (_O, "3H Consulting", "Site: Resurgam Submarine", "3hconsulting.com",
       "The wreck, the finding of it, and SubMap.", "Y llongddrylliad, ei ddarganfod, a SubMap.", _3H),
      (_O, "C. Michael", "Submarines: Resurgam 1880 and Thetis 1939", "Wrecks of Liverpool Bay, University of Liverpool",
       "The voyage and the night of the tow.", "Y fordaith a noson y tynnu.", _CM),
      (_O, "The Welsh Office", "The Protection of Wrecks (Designation No. 1) Order 1996", "Statutory Instrument 1996 no. 1741",
       "The law that protects her.", "Y gyfraith sy’n ei gwarchod.", _SI),
      (_O, "Journal of Naval Engineering", "Thorsten Nordenfelt’s Submarines", "Vol. 28, no. 2, June 1984",
       "How she worked, and what came after.", "Sut y gweithiai, a’r hyn a ddaeth wedyn.", _JN),
      (_B, "Herbert C. Fyfe", "Submarine Warfare, Past, Present, and Future", "London, 1902",
       "An early account of Garrett and Nordenfelt.", "Hanes cynnar am Garrett a Nordenfelt.", _FY),
      (_O, "Welsh News Extra", "World’s first steam powered submarine to feature in TV documentary", "1 February 2017",
       "The divers who care for the wreck.", "Y deifwyr sy’n gofalu am y llongddrylliad.", _WN),
    ])}
